"""Validate the core reading list against the source register and concept pages."""
import csv
from collections import defaultdict
from pathlib import Path

here = Path(__file__).resolve().parent
research = here.parent.parent

def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))

def check(ok, detail):
    if not ok:
        raise ValueError(detail)

register = {x['source_id']: x for x in rows(here.parent/'register/sources.csv')}
core = {x['concept_key'] for x in rows(research/'hierarchy/concepts.csv') if x['reading_level']=='Core framework'}
refs = rows(here/'references.csv')
audit = {x['source_id']: x for x in rows(here/'audit.csv')}
notes = (here/'sources.md').read_text(encoding='utf-8')
seen = defaultdict(set)
for x in refs:
    k, sid = x['concept_key'], x['source_id']
    src = register[sid]
    check(k in core and sid not in seen[k] and int(x['order'])==len(seen[k])+1, (k,sid))
    check(x['selected_url'] in [src['primary_url'], *src['related_urls'].split()], sid)
    check(src['review']!='Awaiting analysis' and audit[sid]['disposition']=='Selected', sid)
    check(audit[sid]['selected_or_repaired_url']==x['selected_url'], sid)
    check('## '+sid+'\n' in notes, sid)
    page = (research/'concepts'/(k+'.md')).read_text(encoding='utf-8').split('## Research foundations\n')[1]
    check('('+x['selected_url']+')' in page and sid in page and x['concept_standing'] in page, k)
    if x['related_public_case']:
        check('https://alvorada-ai.org/'+x['related_public_case']+'.html' in page,k)
    seen[k].add(sid)
check(set(seen)==core and all(3<=len(ids)<=5 for ids in seen.values()), 'Coverage')
used = set.union(*seen.values())
check(used=={i for i in audit if audit[i]['disposition']=='Selected'}, 'Audit')
print(len(core), 'core entries,',len(refs),'citations,',len(used),'distinct works')
