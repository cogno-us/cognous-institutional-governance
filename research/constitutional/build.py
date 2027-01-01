"""Build the constitutional reading guide from recorded links and editorial comparisons."""
import argparse
import csv
import json
from pathlib import Path

here = Path(__file__).resolve().parent
research = here.parent
design = research.parent / 'constitutional-design'
layers = ['Descriptive', 'Explanatory', 'Normative', 'Prescriptive']

def load(path):
    return json.loads(path.read_text(encoding='utf-8'))

def index(rows, field):
    result = {row[field]: row for row in rows}
    if len(result) != len(rows):
        raise ValueError('Duplicate '+field)
    return result

def rows(path):
    with path.open(encoding='utf-8') as f:
        return list(csv.DictReader(f))

def check(ok, message):
    if not ok:
        raise ValueError(message)

def decisions(prefix):
    return index([load(p) for p in sorted((design/'decisions').glob(prefix+'-*.yaml'))], 'decision_id')

def decision_links(ids):
    return ' · '.join(f'[{i}](../../constitutional-design/decisions/{i}.yaml)' for i in sorted(ids))

def main():
    history = index(load(design/'sources/HISTORICAL_EVIDENCE_REGISTER.yaml')['entries'], 'evidence_id')
    issues = {load(p)['issue_id']:p for p in sorted((design/'issues').glob('IR-*.yaml'))}
    cdr, cdd = decisions('CDR'), decisions('CDD')
    requirements = index([load(p) for p in sorted((design/'requirements').glob('CR-*.yaml'))], 'requirement_id')
    groups = index(load(design/'CONSOLIDATED_REQUIREMENT_MAP.yaml')['consolidated_requirements'], 'consolidated_id')
    trace = load(design/'drafts/CONSTITUTION_v0.1_TRACEABILITY.yaml')
    sections = index(trace['sections'], 'section_id')
    check(trace['constitutional_effect']=='NONE' and trace['draft_status']=='PROPOSED_FOR_HUMAN_RATIFICATION_NOT_ADOPTED', 'Review proposal status')
    check([len(x) for x in (history,issues,cdr,cdd,requirements,groups,sections)]==[34,18,5,4,35,20,24], 'Review source inventory')
    check({s['article'] for s in sections.values()}=={g['primary_article'] for g in groups.values()}, 'Article coverage')
    check({g for s in sections.values() for g in s['consolidated_requirements']}==set(groups), 'Section coverage')
    check({i for d in cdr.values() for i in d['related_issues']}==set(issues), 'Issue coverage')
    check({q for g in groups.values() for q in g['source_requirements']}==set(requirements), 'Requirement coverage')
    check(all(r['status']=='ACCEPTED_FOR_DRAFTING' for r in requirements.values()), 'Review requirement status')
    concepts = index(rows(research/'hierarchy/concepts.csv'), 'concept_key')
    editorial = index(rows(here/'mapping.csv'), 'group')
    check(set(editorial)==set(groups), 'Mapping coverage')
    guide = ['# Twenty constitutional comparisons', '[Reading guide](README.md) · [Editorial mapping](mapping.csv) · [Original requirements](../../constitutional-design/requirements/README.md) · [Draft traceability](../../constitutional-design/drafts/CONSTITUTION_v0.1_TRACEABILITY.yaml)',
             'Each heading identifies an existing drafting group. The linked decisions and requirements come from the design records. The four readings below each heading are editorial interpretations. Explanations are questions to test. The final row suggests a way to examine the proposed design. The draft has no constitutional effect.']
    used = set()
    for key, group in groups.items():
        entry = editorial[key]
        sec = [i for i,s in sections.items() if key in s['consolidated_requirements']]
        ids = group['source_requirements']
        req = ' · '.join(f'[{i}](../../constitutional-design/requirements/{i}.yaml)' for i in ids)
        sources = {d for i in ids for d in requirements[i]['source_decisions']}
        controls = set(group['controlling_cdrs'])
        check(sources <= controls <= set(cdr), key)
        guide += ['## '+key, '**'+group['title']+'**', 'Requirement sources · '+decision_links(sources)+' · '+req+' · Draft sections '+', '.join(sec)]
        if controls-sources:
            guide.append('Additional decisions governing this group · '+decision_links(controls-sources))
        table = ['| Layer | Existing concept | Reading |','|---|---|---|']
        for label in layers:
            k = entry[label.lower()+'_key']
            title = concepts[k]['title']
            body = entry[label.lower()]
            check(concepts[k]['primary_layer']==label and body.strip() and '|' not in body, key+' '+k)
            used.add(k)
            table.append(f'| {label} | [{title}](../concepts/{k}.md) | {body} |')
        guide.append('\n'.join(table))
    check({k for k,c in concepts.items() if c['primary_layer']=='Normative'}<=used,'Normative coverage')
    guide += ['## Evidence and issues', 'These are recorded links to foundational decision files, including comparisons with options that were rejected. A citation here establishes neither adoption nor historical verification. The [comparative study](../history/COMPARATIVE_CONSTITUTIONAL_HISTORY.md) records separate checks for specific passages.']
    refs = {k:set() for k in history}
    for d,record in cdr.items():
        for item in record['historical_analogues']:
            for ref in item.get('mappings',[item]):
                refs[ref['evidence_id']].add(d)
    table = ['| Historical record | Subject | Register status | Considered in |','|---|---|---|---|']
    for k,v in history.items():
        table.append(f"| {k} | {v['subject']} | {v['source_status']} | {decision_links(refs[k]) or 'No direct mapping'} |")
    guide.append('\n'.join(table))
    table = ['| Issue | Listed under related issues in |','|---|---|']
    for k,p in issues.items():
        links = decision_links(d for d,v in cdr.items() if k in v['related_issues'])
        table.append(f"| [{k} · {load(p)['title']}](../../constitutional-design/issues/{p.name}) | {links} |")
    guide.append('\n'.join(table))
    guide += ['## Coordinated design decisions', 'The draft traceability record lists the following section links. The later Schedule O design is tracked separately.']
    for d,v in cdd.items():
        ids = [i for i,s in sections.items() if d in s['controlling_cdd']]
        check(ids or d=='CDD-004', d)
        guide.append(decision_links([d])+' · '+v['title']+' — '+('Draft §§ '+', '.join(ids) if ids else '[Initial Schedule O](../../constitutional-design/INITIAL_SCHEDULE_O.yaml), office design only.'))
    return '\n\n'.join(guide)+'\n'

if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--check',action='store_true')
    target = here/'comparisons.md'
    result = main()
    if parser.parse_args().check:
        check(target.read_text(encoding='utf-8')==result,'Regenerate comparisons.md')
    else:
        target.write_text(result, encoding='utf-8')
    print('34 historical records, 18 issues, 5 CDRs, 4 CDDs, 35 requirements, 20 groups, 24 sections')
