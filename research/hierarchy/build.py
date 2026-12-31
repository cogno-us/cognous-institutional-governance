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
require(len(keys) == len(rows) and keys == set(titles) and keys == {p.stem for p in concepts.glob('*.md') if p != index}, 'Check for duplicate or missing concepts')
require(tests.keys() <= keys, 'Unmapped instrument concept')
levels = {'Foundational':'Core framework','Supporting':'Applied framework','Peripheral':'Research corpus'}
core = {int(r['foundation_number']):r for r in rows if r['tier']=='Foundational'}
public = sorted([r for r in rows if r['public_order']], key=lambda r:int(r['public_order']))
require(len(core)==sum(r['tier']=='Foundational' for r in rows) and sorted(core)==list(range(1,26)), 'Expected foundations 1–25')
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

out = {}
for r in rows:
    k, tier = r['concept_key'], r['tier']
    n = int(r['foundation_number'])
    f = core[n]
    require(r['title']==titles[k] and levels[tier]==r['reading_level'] and f['question']==r['question'], k)
    require(not r['public_order'] or f==r, k)
    path = concepts / (k+'.md')
    body = path.read_text(encoding='utf-8').split('\n<!-- reading path -->')[0].rstrip()
    parts = []
    if r['public_order']:
        parts.append(f"[Public introduction · {r['public_order']} of 7](../hierarchy/introduction.md)")
    parts.append(f"[{r['reading_level']}](../hierarchy/README.md#f{n:02})")
    parts.append(f"Foundation {n:02} · " + (f['question'] if r==f else link(f,'')))
    if k in tests:
        t = tests[k]
        parts.append(f"[Test {t}](../instruments/{t.split('.')[0]}.md)")
    out[path] = body+'\n\n<!-- reading path -->\n'+' · '.join(parts)+'\n'

guide = ['# The 25 foundations of Alvorada',
         '[Public introduction](introduction.md) · [Index by use](../concepts/README.md#browse-by-use) · [Classification register](concepts.csv) · [Governance instruments](../instruments/README.md)',
         'Read the numbered entries in sequence for the core framework. The applied framework supplies recurring distinctions and tests. The research corpus contains specialized applications, measures and open questions. Each concept has one primary home here. Its other connections remain in the individual entry.',
         'The checks illustrate how to investigate each question. The [eight propositions](../propositions/README.md) distinguish definitions and commitments from claims that require empirical support.']
for n,f in sorted(core.items()):
    if n%5==1:
        guide.append('## '+f['question'])
    require(f['discussion'] and f['practical_check'], f['title'])
    guide.extend([f'<a id="f{n:02}"></a>',f'### {n:02} · '+link(f),f['discussion'],'**Practical check.** '+f['practical_check']])
    for child in children:
        if child['parent_key']==f['concept_key']:
            guide.append('**Subordinate concept** · '+subordinate(child)+' — '+child['definition'])
    for tier in ('Supporting','Peripheral'):
        items = [link(r) for r in rows if r['tier']==tier and int(r['foundation_number'])==n]
        guide.append('**'+levels[tier]+'** · '+' · '.join(items))
guide.extend(['## Maintaining the hierarchy',
              'The [subordinate register](subordinate.csv) links a term to a section of its parent entry. These terms share their parent’s key and do not increase tier totals. Preserve existing file keys when a title changes.',
              'Edit [concepts.csv](concepts.csv) using the existing concept key. A public order selects a core entry for the introduction. For a new concept, add its page and its link under Browse by use in the concept index. Run `python3 research/hierarchy/build.py` from the repository root and repeat with `--check`. Review the introduction and manuscript notes whenever you change the selection. Instrument links come from the [test mapping](../instruments/mapping.csv).'])
out[here/'README.md']='\n\n'.join(guide)+'\n'
intro = (here/'introduction.md').read_text(encoding='utf-8')
for r in public:
    require(f"[{int(r['public_order']):02} · {r['title']}](../concepts/{r['concept_key']}.md)" in intro, r['title'])
    require(out[concepts/(r['concept_key']+'.md')].startswith('# '+r['title']+'\n\n'+r['discussion']+'\n'),r['title'])
require(re.findall(r'\]\(\.\./concepts/([\w-]+)\.md\)', intro.split("[Continue to")[0])==[r['concept_key'] for r in public], 'Update introduction order')
counts = [sum(r['tier']==t for r in rows) for t in levels]
groups = [f"| [{core[n]['question']}](../hierarchy/README.md#f{n:02}) | "+' · '.join(link(core[i],'') for i in range(n,n+5))+' |' for n in range(1,26,5)]
out[index]=f"""# Alvorada concept index

Who can still discover an error, challenge a decision and obtain a remedy in time as institutions delegate more work to AI?

## Four ways to read the framework

| Reading level | Concepts | Where to begin |
|---|---:|---|
| [Public introduction](../hierarchy/introduction.md) | 7 | Read the seven central questions about AI and institutional control. |
| [Core framework](../hierarchy/README.md) | {counts[0]} | Follow the five questions below through the foundational concepts. |
| [Applied framework](../hierarchy/README.md#f01) | {counts[1]} | Use the supporting concepts under each foundation to investigate a mechanism or design a check. |
| [Research corpus](../hierarchy/concepts.csv) | {counts[2]} | Filter by Peripheral for specialist applications and research questions, also grouped under each foundation. |

The [register](../hierarchy/concepts.csv) contains {len(rows)} distinct concepts. The seven introductory selections belong to the core. Reading level describes the role of a concept in the argument. [Provenance](../lineage/README.md), evidence and [instrument assignments](../instruments/mapping.csv) are separate.

## Core framework

| Governance question | Foundations in reading order |
|---|---|
{chr(10).join(groups)}

## Subordinate concepts

{chr(10).join('- '+link(next(r for r in public if r['concept_key']==c['parent_key']),'')+' → '+subordinate(c,'') for c in children)}

These distinctions are developed within their parent entries. The [register](../hierarchy/subordinate.csv) records each relationship.

## Browse by use

Each concept appears once in the subject guide below. Its original Foundations section groups principles by topic. Use the [numbered hierarchy](../hierarchy/README.md) for the 25 core selections.

"""+original[original.index('[1. Foundations]'):]
for p, text in out.items():
    if check:
        require(p.read_text(encoding='utf-8')==text, 'Stale file '+str(p))
    else:
        p.write_text(text,encoding='utf-8')
print(len(public), 'introductory selections, tier counts', counts, 'instrument mappings',len(tests))
