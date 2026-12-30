"""Check the external source register. Run with Python 3.10+."""
import csv
import re
from pathlib import Path
from urllib.parse import urlsplit, unquote

base = Path(__file__).resolve().parent
source = base / 'sources.csv'
ids, links, titles, cases = {}, {}, {}, set()

def check(condition, message):
    if not condition:
        raise ValueError(message)

def key(url):
    p = urlsplit(url)
    check(p.scheme == 'https' and p.hostname and not p.username, url)
    check(not re.search(r'(?i)chatgpt\.com|localhost|cogno\.us|cogno-us/|alvorada-ai\.org|[?&](token|utm_\w+|signature|rcm)=', url), url)
    path = unquote(p.path).lower().rstrip('/')
    if p.hostname == 'arxiv.org':
        path = re.sub(r'v\d+$', '', path.replace('/html/', '/abs/').replace('/pdf/', '/abs/').removesuffix('.pdf'))
    return (p.hostname.removeprefix('www.'), path, p.query)

with source.open(encoding='utf-8', newline='') as stream:
    for row in csv.DictReader(stream):
        sid = row['source_id']
        check(re.fullmatch('AS-[0-9]{4,}', sid) and sid not in ids, sid)
        check(None not in row and None not in row.values(), sid)
        title = re.sub(r'\W+', '', row['citation_or_description'].casefold())
        check(title and title not in titles, (sid, titles.get(title)))
        titles[title] = sid
        ids[sid] = row
        check(row['primary_url'] or row['qualification'], sid)
        for url in (row['primary_url'] + ' ' + row['related_urls']).split():
            k = key(url)
            check(k not in links, (sid, links.get(k), url))
            links[k] = sid
        cases.update(row['cases'].split())

for name in ('cases','studies','pending'):
    page = (base.parent / (name + '.md')).read_text(encoding='utf8')
    for line in page.splitlines():
        if not line.startswith('- '):
            continue
        refs = re.findall(r'AS-\d{4,}', line)
        check(refs and set(refs) <= ids.keys(), line)
        if name == 'cases':
            case = re.search(r'C\d{2,}', line)[0]
            check(all(case in ids[s]['cases'].split() for s in refs), line)
        else:
            check(all(ids[s]['review'] in (['Awaiting analysis'] if name == 'pending' else ['Analyzed','Targeted review']) for s in refs), line)
print(f'{len(ids)} IDs, {len(links)} distinct locators, {len(cases)} cases')
