"""Refresh the hierarchy and navigation. Run with --check to verify without writing."""
import argparse
import csv
import re
from pathlib import Path

here = Path(__file__).resolve().parent
concepts = here.parent / 'concepts'
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--check', action='store_true')
check = parser.parse_args().check

def read(path):
    with path.open(encoding='utf-8') as source:
        return list(csv.DictReader(source))

def require(ok, message):
    if not ok:
        raise ValueError(message)

rows = read(here / 'concepts.csv')
tests = {r['concept_key']:r['test_id'] for r in read(here.parent / 'instruments/mapping.csv')}
index = concepts / 'README.md'
original = index.read_text(encoding='utf-8')
by_use = original[original.index('## Foundations\n'):]
titles = {k:t for t,k in re.findall(r'\[([^\]]+)\]\(([\w-]+)\.md\)', by_use)}
keys = {r['concept_key'] for r in rows}
merged = read(here/'merged.csv')
support = read(here/'supporting.csv')
review = read(here/'overlap.csv') + support
promoted_checks = {x['concept_key']:x for x in support if x['decision']=='Apply'}
require(len(support)==50, 'Incomplete supporting review')
applications = [r for r in review if r['decision']=='Apply']
applied = {r['concept_key'] for r in applications}
former = {r['concept_key'] for r in merged}
require(len({r['concept_key'] for r in review}) == len(review) and not applied & (keys | former), 'Duplicate review key')
require(len(former)==len(merged) and not former & keys and not former & tests.keys(), 'Invalid consolidation')
require(len(keys) == len(rows) and keys == set(titles) and (keys | former | applied) == {p.stem for p in concepts.glob('*.md') if p != index}, 'Check for duplicate or missing concepts')
require(tests.keys() <= (keys | applied), 'Unmapped instrument concept')
levels = dict.fromkeys(['Foundational','Shared principle','Subordinate concept'], 'Core framework')
levels.update(Supporting='Applied framework', Peripheral='Research corpus')
by_key = {r['concept_key']:r for r in rows}
for item in review:
    k, target = item['concept_key'], item['target']
    parent = by_key.get(target) or promoted_checks.get(target)
    require(parent and parent.get('tier')!='Peripheral' and item['distinction'].strip(), k)
    if item in support:
        require(target in by_key and parent['reading_level']=='Core framework', k)
        if item['decision']=='Retain':
            require(by_key[k]['tier']=='Supporting' and by_key[k]['primary_parent']==target, k)
    require(item['target_title']==parent['title'], target)
    if k not in applied:
        require(item['decision']=='Retain' and k in keys and titles[k]==item['title'], k)
core = {int(r['core_id']):r for r in rows if r['tier'] in list(levels)[:3]}
audit = read(here/'core-review.csv')
require(len(audit)==len(core) and {a['concept_key'] for a in audit}=={c['concept_key'] for c in core.values()}, 'Core review coverage')
for a in audit:
    require(all(v.strip() for v in a.values()) and a['title']==titles[a['concept_key']], 'Incomplete core review')
    require(set(a['related_propositions'].split()) <= {f'P{i:02}' for i in range(1,9)}, 'Unknown proposition')
public = sorted([r for r in rows if r['public_order']], key=lambda r:int(r['public_order']))
principles = [r for r in rows if r['tier']=='Shared principle']
subs = [r for r in rows if r['tier']=='Subordinate concept']
require(len(core)==len(principles)+len(subs)+len(public)==25 and sorted(core)==list(range(1,26)), 'Check core IDs')
require(len(principles)==3 and len(subs)==15, 'Check core roles')
require([int(r['public_order']) for r in public]==list(range(1,8)), 'Expected seven public entries')
require(sum(r['tier']=='Supporting' for r in rows)<=50, 'Review applied framework limit')

def link(r, prefix='../concepts/'):
    return f"[{r['title']}]({prefix}{r['concept_key']}.md)"

children = read(here/'subordinate.csv')
public_keys = {r['concept_key'] for r in public}
require(len({r['anchor'] for r in children}) == len(children), 'Duplicate subordinate anchor')
for child in children:
    key = child['parent_key']
    require(key in public_keys and child['definition'].strip(), key)
    body = (concepts/(key+'.md')).read_text(encoding='utf-8')
    require('## '+child['title']+'\n' in body and child['anchor']==child['title'].lower().replace(' ','-'), key)

def subordinate(child, prefix='../concepts/'):
    return f"[{child['title']}]({prefix}{child['parent_key']}.md#{child['anchor']})"


def grouped(r):
    return [x for x in subs if x['primary_parent']==r['concept_key']]

def links(items, prefix=''):
    return ' · '.join(link(x,prefix) for x in items)

out = {}
constitutional = {}
for item in read(here.parent/'constitutional/mapping.csv'):
    for layer in ('descriptive','explanatory','normative','prescriptive'):
        key = item[layer+'_key']
        require(by_key[key]['primary_layer'].lower()==layer, key)
        group = item['group']
        constitutional.setdefault(key, []).append(f'[{group}](../constitutional/comparisons.md#{group.lower()})')

layer_questions = {
    'Descriptive': 'What is happening?',
    'Explanatory': 'Why is it happening, and what is likely to happen next?',
    'Normative': 'What should be happening?',
    'Prescriptive': 'What should we do, and how will we know it worked?',
}
def layer_table(prefix):
    result = ['| Layer | Question | Core | Supporting | Peripheral | Total |',
              '|---|---|---:|---:|---:|---:|']
    for layer, question in layer_questions.items():
        group = [x for x in rows if x['primary_layer']==layer]
        values = [sum(x['reading_level']==level for x in group) for level in dict.fromkeys(levels.values())]
        result.append(f'| [{layer}]({prefix}#{layer.lower()}) | {question} | ' +
                      ' | '.join(map(str, values+[len(group)]))+' |')
    return '\n'.join(result)

layer_guide = [(here/'layers-intro.md').read_text(encoding='utf-8').strip(), layer_table('')]
for layer, question in layer_questions.items():
    table = ['| Concept | Primary use | Question for another layer |', '|---|---|---|']
    for x in rows:
        if x['primary_layer']==layer:
            table.append(f"| {link(x)} | {x['primary_use']} | **{x['secondary_layer']}** · {x['secondary_question']} |")
    layer_guide.extend(['## '+layer, '**'+question+'**', '\n'.join(table)])
out[here/'layers.md'] = '\n\n'.join(layer_guide)+'\n'

for r in rows:
    k, tier = r['concept_key'], r['tier']
    n = int(r['core_id'])
    f = core[n]
    parent, other = r['primary_parent'], r['secondary_link']
    require(r['title']==titles[k] and levels[tier]==r['reading_level'] and f['question']==r['question'], k)
    require((tier=='Foundational') == bool(r['public_order']), k)
    if tier=='Subordinate concept':
        require(parent in public_keys and other in public_keys and other!=parent and r['placement'], k)
    elif tier in ('Supporting','Peripheral'):
        require(parent==f['concept_key'] and not other, k)
    else:
        require(not parent and not other and (r in public or r['placement']), k)
    path = concepts / (k+'.md')
    body = path.read_text(encoding='utf-8').split('\n<!-- reading path -->')[0].rstrip()
    parts = []
    if r['public_order']:
        parts.append(f"[Public introduction · {r['public_order']} of 7](../hierarchy/introduction.md)")
    parts.append(f"[{r['reading_level']}](../hierarchy/README.md#f{n:02})")
    parts.append('Foundation' if tier=='Foundational' else tier)
    if parent:
        parts.append('Under '+link(by_key[parent],''))
    if f!=r and f['primary_parent']:
        parts.append('Within '+link(by_key[f['primary_parent']],''))
    if other:
        parts.append('Also informs '+link(by_key[other],''))
    if k in tests:
        t = tests[k]
        parts.append(f"[Test {t}](../instruments/{t.split('.')[0]}.md)")
    primary, secondary = r['primary_layer'], r['secondary_layer']
    require(primary in layer_questions and secondary in layer_questions and primary!=secondary, k)
    require(r['primary_use'].strip() and r['secondary_question'].endswith('?') and
            '|' not in r['primary_use']+r['secondary_question'], k)
    notes = [f"**[{primary}](../hierarchy/layers.md#{primary.lower()})** · {r['primary_use']}",
             f"[{secondary} question](../hierarchy/layers.md#{secondary.lower()}) · {r['secondary_question']}",
             ' · '.join(parts)]
    if k in constitutional:
        notes.append('[Constitutional comparisons](../constitutional/README.md) · '+' · '.join(constitutional[k]))
    if r['placement']:
        notes.append(r['placement'])
    if r in public:
        items = [subordinate(c,'') for c in children if c['parent_key']==k] + [link(x,'') for x in grouped(r)]
        if items:
            notes.append('**Subordinate concepts** · '+' · '.join(items))
        related = [x for x in subs if x['secondary_link']==k]
        if related:
            notes.append('**Related concepts** · '+links(related))
    uses = [x for x in applications if x['target']==k]
    if uses:
        examples = ['- '+link(x,'')+' — '+x['distinction'] for x in uses]
        notes.append('<details><summary>Applications and checks ('+str(len(uses))+')</summary>\n\n'+'\n'.join(examples)+'\n\n</details>')
    cross_refs = [link(item,'') for item in merged if item['target']==k]
    if cross_refs:
        notes.append('<details><summary>Former terms and source notes</summary>\n\n'+' · '.join(cross_refs)+'\n\n</details>')
    out[path] = body+'\n\n<!-- reading path -->\n'+'\n\n'.join(notes)+'\n'

# Keep the original evidence, anchors and test keys available below the short check.
for item in applications:
    k, target = item['concept_key'], item['target']
    path = concepts / (k+'.md')
    title = '# '+item['title']
    raw = path.read_text(encoding='utf-8').split('\n<!-- reading path -->')[0].rstrip()
    require(raw.startswith(title+'\n\n'), k)
    marker = '<!-- application evidence -->'
    if marker in raw:
        require(raw.endswith('</details>'), k)
        evidence = raw.split(marker,1)[1].removesuffix('</details>').strip()
    else:
        evidence = raw[len(title):].strip()
    require(evidence and marker not in evidence, k)
    nav = 'Application of '+link(by_key.get(target) or promoted_checks[target],'')
    if target in promoted_checks:
        nav += ' · Within '+link(by_key[promoted_checks[target]['target']],'')
    if k in tests:
        t = tests[k]
        nav += f" · [Test {t}](../instruments/{t.split('.')[0]}.md)"
    related = [x for x in applications if x['target']==k]
    more = ''
    if related:
        more = '**Further checks**\n\n' + ''.join('- '+link(x,'')+' — '+x['distinction']+'\n' for x in related)+'\n'
    out[path] = (title+'\n\n'+nav+'\n\n'+item['distinction']+'\n\n'
                 +more+'<details><summary>Evidence, examples and limits</summary>\n\n'
                 +marker+'\n\n'+evidence+'\n\n</details>\n')

# Preserve citations on the original keys so a narrower source is never
# silently credited with the broader conclusion.
for item in merged:
    k, target = item['concept_key'], item['target']
    path = concepts / (k+'.md')
    heading = item['heading']
    require(target in keys and '## '+heading+'\n' in out[concepts/(target+'.md')], k)
    anchor = heading.lower().replace(' ','-').rstrip('?')
    refs = item['source_context']
    entry = f"# {item['title']}\n\nConsolidated under [{by_key[target]['title']}]({target}.md#{anchor}). {item['distinction']}"
    out[path] = entry + ('\n\n'+refs if refs else '')+'\n'

guide = ['# The Alvorada framework',
         'Start with the [four analytical layers](layers.md). Each concept has a primary use and a question that requires another kind of judgment. Use the tiers below to choose how far to read.',
         layer_table('layers.md'),
         'The [constitutional research](../constitutional/README.md) connects historical comparisons, human design choices and proposed safeguards across all four layers. See the [twenty comparisons](../constitutional/comparisons.md).',
         '[Public introduction](introduction.md) · [Concept index](../concepts/README.md) · [Classification register](concepts.csv) · [Governance instruments](../instruments/README.md)',
         'The seven foundations organize the inquiry. Three principles apply to every foundation. Fifteen subordinate concepts explain specific mechanisms, conditions and choices. Together these form the 25 entries of the core framework.',
         'The [fourth consolidation](fourth-pass.md) distinguishes the seven public questions from the premises behind them. See the [logical role and separation test for each core entry](core-review.csv).',
         'Use the practical checks to investigate a decision. Follow the applied links for supporting distinctions and the research links for specialized work. The [eight propositions](../propositions/README.md) separate commitments from empirical claims.',
         links(public,'../concepts/'), '## Shared principles']
for f in principles + public:
    if f==public[0]:
        guide.append('## Seven foundations')
    for r in [f]+grouped(f):
        n = int(r['core_id'])
        require(r['discussion'] and r['practical_check'], r['title'])
        heading = '#### ' if r in subs else '### '
        guide.extend([f'<a id="f{n:02}"></a>',heading+link(r),r['discussion'],'**Practical check.** '+r['practical_check']])
        if r in subs:
            guide.append('Under '+link(f)+' · Also informs '+link(by_key[r['secondary_link']]))
        for child in children:
            if child['parent_key']==r['concept_key']:
                guide.append('**Within this entry** · '+subordinate(child)+' — '+child['definition'])
        checks = [x for x in support if x['decision']=='Apply' and x['target']==r['concept_key']]
        if checks:
            guide.append('**Practical applications** · '+links(checks,'../concepts/'))
        for tier in ('Supporting','Peripheral'):
            items = [x for x in rows if x['tier']==tier and x['primary_parent']==r['concept_key']]
            if items:
                guide.append('**'+levels[tier]+'** · '+links(items,'../concepts/'))
guide.extend(['## Maintaining the hierarchy',
              'For each active concept record primary_layer, primary_use, secondary_layer and secondary_question in [concepts.csv](concepts.csv). Edit the opening of the layer guide in layers-intro.md. The build regenerates layers.md, the tier guide and concept navigation.',
              'See the [supporting review](third-pass.md), [50 decisions](supporting.csv) and [earlier review](review.md). Keep applications under their existing keys, with evidence below the application marker. The register supplies their short checks and parent links.',
              'Use an existing concept whenever it can express the same decision or test. The [consolidation register](merged.csv) maps former names to active entries. Each old link retains its narrower distinction and sources. Historical classifications stay with the original key.',
              'The December 2026 review selected peripheral entries without recorded case applications, comparison cases, case links, running analysis links or instrument assignments. Direct uses in the propositions, synthesis and Governability Index were retained. This measures recorded use only.',
              'In [concepts.csv](concepts.csv), core_id preserves the original group and its f01–f25 anchor. The question column retains the thematic grouping. Follow primary_parent for the hierarchy and secondary_link for an additional application. Only the seven foundations have public_order.',
              'The [embedded terms](subordinate.csv) share their parent’s page and key. The 15 separately registered subordinate concepts retain their own keys. Preserve keys when titles change.',
              'For a new concept add its entry and subject link under Browse by use. Run `python3 research/hierarchy/build.py` from the repository root and repeat with `--check`. Review the introduction and manuscript notes whenever the selection changes. Instrument links come from the [test mapping](../instruments/mapping.csv).'])
out[here/'README.md']='\n\n'.join(guide)+'\n'
intro = (here/'introduction.md').read_text(encoding='utf-8')
for r in public:
    require(f"[{int(r['public_order']):02} · {r['title']}](../concepts/{r['concept_key']}.md)" in intro, r['title'])
    require(out[concepts/(r['concept_key']+'.md')].startswith('# '+r['title']+'\n\n'+r['discussion']+'\n'),r['title'])
require(re.findall(r'\]\(\.\./concepts/([\w-]+)\.md\)', intro.split("[Continue to")[0])==[r['concept_key'] for r in public], 'Update introduction order')

counts = [sum(r['reading_level']==level for r in rows) for level in ('Core framework','Applied framework','Research corpus')]
groups = ['| '+link(f,'')+' | '+(links(grouped(f)) or 'See the three orders within the entry.')+' |' for f in public]
out[index]=f"""# Alvorada concept index

Who can still discover an error, challenge a decision and obtain a remedy in time as institutions delegate more work to AI?

## Four analytical layers

[Browse all concepts by layer](../hierarchy/layers.md). Each entry counts once, by the question it primarily answers. A second question shows what additional reasoning a reader would need.

{layer_table('../hierarchy/layers.md')}

[Constitutional research](../constitutional/README.md) connects the existing concepts to historical evidence and proposed limits on institutional power. The [twenty comparisons](../constitutional/comparisons.md) preserve the four layers for each drafting group.

## Reading levels

| Reading level | Concepts | Where to begin |
|---|---:|---|
| [Public introduction](../hierarchy/introduction.md) | 7 | Read the seven central questions about AI and institutional control. |
| [Core framework](../hierarchy/README.md) | {counts[0]} | Seven foundations, three shared principles and 15 subordinate concepts. |
| [Applied framework](../hierarchy/README.md#f01) | {counts[1]} | Use the supporting concepts under each core entry to investigate a mechanism or design a check. |
| [Research corpus](../hierarchy/concepts.csv) | {counts[2]} | Filter by Peripheral for specialist applications and research questions, also grouped under each core entry. |

The [register](../hierarchy/concepts.csv) contains {len(rows)} active concepts. Browse the [core review](../hierarchy/fourth-pass.md), [supporting review](../hierarchy/third-pass.md), [earlier applications](../hierarchy/review.md) or [former names](../hierarchy/merged.csv). These historical keys count separately from active concepts only in the lineage records. The seven introductory selections belong to the core. Reading level describes the role of a concept in the argument. [Provenance](../lineage/README.md), evidence and [instrument assignments](../instruments/mapping.csv) are separate.

## Core framework

Apply these three [shared principles](../hierarchy/README.md#shared-principles) throughout the assessment.

{links(principles)}

| Foundation | Subordinate entries |
|---|---|
{chr(10).join(groups)}

## Terms developed within existing entries

{chr(10).join('- '+link(next(r for r in public if r['concept_key']==c['parent_key']),'')+' → '+subordinate(c,'') for c in children)}

These distinctions are developed within their parent entries. The [register](../hierarchy/subordinate.csv) records each relationship.

## Browse by use

Each concept appears once in the subject guide below. Its original Foundations section groups principles by topic. Use the [hierarchy](../hierarchy/README.md) for the 25 core entries.

"""+original[original.index('[1. Foundations]'):]
for p, text in out.items():
    if check:
        require(p.read_text(encoding='utf-8')==text, 'Stale file '+str(p))
    else:
        p.write_text(text,encoding='utf-8')
print(len(public), 'introductory selections, reading level counts', counts, 'instrument mappings',len(tests))
