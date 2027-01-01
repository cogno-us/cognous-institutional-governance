"""Generate Alvorada's reverse indexes. Python 3.10+, standard library."""
import argparse
import csv
import io
from pathlib import Path
import re
import subprocess
from urllib.parse import urlsplit, unquote, parse_qs

HERE = Path(__file__).resolve().parent
R = HERE.parent
BASE = 'c436dbd72d7f2326d4e4fea2718fad0ed223c5a0'
RUN = 'ALVORADA_RUNNING_ANALYSIS.md'
CASE = 'ALVORADA_AUTHORITY_CASES.md'
REPO = 'https://github.com/cogno-us/cognous-institutional-governance/commit/'
read = lambda path: path.read_text(encoding='utf-8')

def require(ok, message):
    if not ok:
        raise ValueError(message)

def key(url):
    p = urlsplit(url)
    host = p.hostname.removeprefix('www.')
    path = unquote(p.path).rstrip('/')
    if host == 'arxiv.org':
        path = re.sub(r'^/(pdf|html)/', '/abs/', path).removesuffix('.pdf')
    if host == 'youtube.com' and path == '/watch':
        return host, path, parse_qs(p.query)['v'][0]
    return host, path, p.query

def sections(text, pattern):
    parts = re.split(pattern, text, flags=re.M)
    require(len(parts[1::2]) == len(set(parts[1::2])), 'Duplicate section')
    return dict(zip(parts[1::2], parts[2::2]))

def git(*args):
    return subprocess.check_output(['git', *args], cwd=R.parent).decode('utf-8')

def recent(known, links):
    """Use immutable commit IDs for new events. Do not generate causal summaries."""
    log = git('log','--first-parent','--reverse','--format=%H',BASE+'..HEAD','--',
              'research/'+RUN,'research/concepts','research/'+CASE)
    for sha in log.splitlines():
        if sha in known:
            continue
        patch = git('diff','--no-renames','--unified=0',sha+'^1',sha,'--','research/'+RUN)
        lines = [l[1:] for l in patch.splitlines() if l.startswith('+') and not l.startswith('+++')]
        paths = git('diff','--name-status','--no-renames',sha+'^1',sha,'--','research/concepts').splitlines()
        ids = {links[key(u)] for u in external('\n'.join(lines)) if key(u) in links}
        added, edited = [], []
        for line in paths:
            status, path = line.split('\t',1)
            if path.endswith('.md') and Path(path).stem != 'README' and status in ('A','M'):
                (added if status=='A' else edited).append(Path(path).stem)
        cp = git('diff','--unified=0',sha+'^1',sha,'--','research/'+CASE)
        affected = set()
        if cp:
            before, after = [sections(git('show',rev+':research/'+CASE), r'^### (C[0-9]+) · ')
                             for rev in (sha+'^1',sha)]
            affected = {c for c in after if before.get(c)!=after[c]}
        if not (patch or added or edited or affected):
            continue
        summary='Automatic diff. See commit for scope.'
        if patch:
            old, current = [sections(git('show',rev+':research/'+RUN),r'^## (.+)$')
                            for rev in (sha+'^1',sha)]
            affected_sections=[name for name in current if old.get(name)!=current[name]]
            if affected_sections:
                summary='Sections edited — '+', '.join(affected_sections).replace('|',' / ')
        yield ['G-'+sha[:12],sha,'',' '.join(sorted(ids)),' '.join(sorted(affected)),
               ' '.join(added),' '.join(edited),summary]

CASE_RE = r'^### (C\d+) · [^\n]+'
def external(text):
    return re.findall(r'\]\((https?://[^)\s]+)\)',text)

def build(use_git):
    sources = {r['source_id']:r for r in csv.DictReader(read(R/'bibliography/register/sources.csv').splitlines())}
    links = {}
    for sid,r in sources.items():
        for url in (r['primary_url']+' '+r['related_urls']).split():
            require(key(url) not in links, 'Ambiguous URL '+url)
            links[key(url)] = sid
    concepts = {f:t for t,f in re.findall(r'\[([^\]]+)\]\(([\w-]+)\.md\)',read(R/'concepts/README.md'))}
    # Preserve former keys as historical evidence records.
    with (R/'hierarchy/merged.csv').open(encoding='utf-8') as stream:
        merged = list(csv.DictReader(stream))
    with (R/'hierarchy/overlap.csv').open(encoding='utf-8') as stream:
        merged.extend(row for row in csv.DictReader(stream) if row['decision']=='Apply')
    with (R/'hierarchy/supporting.csv').open(encoding='utf-8') as stream:
        checks = [row for row in csv.DictReader(stream) if row['decision']=='Apply']
    require(all(row['target'] in concepts for row in checks), 'Missing core parent')
    merged.extend(checks)
    active = set(concepts) | {row['concept_key'] for row in checks}
    for row in merged:
        slug = row['concept_key']
        require(slug not in concepts and row['target'] in active, slug)
        concepts[slug] = row['title']
    articles = sections(read(R/RUN),r'^## (.+)$')
    raw = read(R/CASE)
    cases = sections(raw,CASE_RE)
    require(cases and articles and concepts,'Index headings missing')
    edges = set()
    gaps = set()
    def edge(a,rel,b):
        edges.add((a,rel,b))
    def cite(node,text):
        for url in external(text):
            published = re.fullmatch(r'https://alvorada-ai[.]org/(AC-[0-9]{4})[.]html', url)
            if published:
                edge(node,'illustrated_by_public_case',published[1])
                continue
            sid = links.get(key(url))
            if sid:
                edge(node,'cites',sid)
            else:
                gaps.add(node)
    def references(node,text):
        cite(node,text)
        for concept in re.findall(r'\]\(concepts/([\w-]+)\.md',text):
            if concept!='README':
                require(concept in concepts,concept)
                edge(node,'links_concept',concept)
    for sid,r in sources.items():
        for cid in r['cases'].split():
            require(cid in cases,cid)
            edge(cid,'bibliography',sid)
    for slug in concepts:
        cite(slug,read(R/'concepts'/(slug+'.md')))
    for name,body in articles.items():
        references(name,body)
        for num in re.findall(r'(?<![\w/])(?:Case |C)(\d{2})\b',body):
            if 'C'+num in cases:
                edge(name,'mentions','C'+num)
    for cid,body in cases.items():
        references(cid,body.split('\n## ')[0])
    for line in raw.split('## Case register')[0].splitlines():
        if line.startswith('| ['):
            for slug in re.findall(r'\]\(concepts/([\w-]+)\.md\)',line):
                require(slug in concepts,slug)
                for num in re.findall(r'\]\(#c(\d+)\)',line):
                    require('C'+num in cases,num)
                    edge('C'+num,'comparison_lens',slug)
    origins = {}
    ranks = set()
    with (HERE/'provenance.csv').open(encoding='utf-8', newline='') as stream:
        for item in csv.DictReader(stream):
            slug = item['concept_key']
            kind = item['classification']
            refs = item['formative_sources'].split()
            require(slug in concepts and slug not in origins, 'Invalid or duplicate origin '+slug)
            development = item['development_classification']
            compared = item['comparison_sources'].split()
            rank = item['practical_rank']
            credit = item['literature_assessment'].strip()
            if kind in {'Distinctive formulation', 'Adaptation', 'Established precedent'}:
                require(development == 'Alvorada formulation' and not refs, slug)
                require(len(compared) >= 2 and compared == sorted(set(compared)) and credit, slug)
                require(rank.isdigit() and int(rank) > 0 and int(rank) not in ranks, slug)
                ranks.add(int(rank))
                for sid in compared:
                    require(sid in sources, 'Unknown comparison work '+sid)
                    edge(sid, 'compared_with', slug)
            else:
                require(kind == development and kind in {'Research-derived', 'Synthesis', 'Unresolved', 'Alvorada formulation'}, slug)
                require(not (rank or compared or credit), slug)
            require(item['confidence'] in {'High', 'Moderate', 'Limited'} and item['rationale'].strip(), slug)
            require(kind != 'Research-derived' or refs, 'Missing formative work '+slug)
            require(kind not in {'Unresolved', 'Alvorada formulation'} or not refs, 'Unexpected attribution '+slug)
            require(refs == sorted(set(refs)), 'Sort and deduplicate sources for '+slug)
            origins[slug] = item
            for sid in refs:
                require(sid in sources, 'Unknown formative work '+sid)
                edge(sid, 'informed_formulation', slug)
    synthesis = {}
    for row in csv.DictReader(read(HERE/'syntheses.csv').splitlines()):
        k = row['concept_key']
        require(k in concepts and k not in synthesis and row['title'] == concepts[k], k)
        require(all(row[c] in ('S1','S2','S3','S4','S5') for c in ('initial_level','contribution_level')), k)
        require(row['initial_reason'].strip(), k)
        ids = row['challenge_sources'].split()
        require(ids == sorted(set(ids)), k)
        fields = [row[c].strip() for c in ('prior_work','retained_contribution','discriminating_test')]
        if ids:
            require(all(fields) and row['review_status'] == 'Targeted comparison', k)
        else:
            require(not any(fields) and row['review_status'] == 'Not individually compared' and row['initial_level'] == row['contribution_level'], k)
        synthesis[k] = row
        for sid in ids:
            require(sid in sources, sid)
            edge(sid, 'tested_against', k)
    require(set(synthesis) == {k for k,v in origins.items() if v['classification']=='Synthesis'}, 'Synthesis coverage mismatch')
    uses=list(csv.DictReader(read(HERE/'applications.csv').splitlines()))
    for item in uses:
        cid,sid=item['case'],item['source']
        require((cid,'bibliography',sid) in edges, 'Missing case source '+cid+' '+sid)
        require(item['analytical_use'].strip() and item['concepts'].strip(),cid)
        for slug in item['concepts'].split():
            require(slug in concepts,slug)
            edge(cid,'applies',slug)
            edge(sid,'interpreted_through',slug)
    for item in csv.DictReader(read(HERE/'comparisons.csv').splitlines()):
        sid=item['source']
        require(sid in sources and item['analytical_use'].strip(),sid)
        for slug in item['concepts'].split():
            require(slug in concepts,slug)
            edge(sid,'interpreted_through',slug)
    for cid in cases:
        require(any(a==cid and r=='bibliography' for a,r,b in edges),cid+' missing bibliography')
    with (HERE/'changes.csv').open(encoding='utf-8') as f:
        header,*events = list(csv.reader(f))
    if use_git:
        events.extend(recent({e[1] for e in events},links))
    seen=set()
    for eid,sha,section,refs,focus,new,updated,summary in events:
        require(eid not in seen and re.fullmatch('[0-9a-f]{40}',sha),eid)
        seen.add(eid)
        if section:
            require(section in articles,section)
            edge(eid,'analysis_section',section)
        for rel,values,pool in [('added_citation',refs,sources),('case_focus' if eid.startswith('AR') else 'case_edited',focus,cases),('created_file',new,concepts),('edited_file',updated,concepts)]:
            for k in values.split():
                require(k in pool,'Unknown reference '+k)
                edge(eid,rel,k)
    require(not gaps,'Register unrecognized URLs before publishing. Check '+', '.join(sorted(gaps)))
    require(len({e[1] for e in events})==len(events),'Duplicate event commit')
    def targets(a,rels):
        return ' '.join(sorted({b for x,r,b in edges if x==a and r in rels.split()}))
    def reverse(b,rels):
        return ' '.join(sorted({x for x,r,y in edges if b==y and r in rels.split()}))
    def table(head,rows):
        stream=io.StringIO()
        w=csv.writer(stream,lineterminator='\n')
        w.writerow(head.split())
        w.writerows(rows)
        return stream.getvalue()
    files={'changes.csv':table(' '.join(header),events),
           'relationships.csv':table('from relation to',sorted(edges))}
    def scopes(b):
        return ' | '.join(sorted({x for x,r,y in edges if x in articles and y==b}))
    files['concepts.csv']=table('concept_key title cited_sources interpretive_sources applied_cases case_links comparison_cases analysis_sections file_added file_revised origin_classification origin_confidence formative_sources development_classification comparison_sources practical_rank contribution_level challenge_sources',
        ([k,t,targets(k,'cites'),reverse(k,'interpreted_through'),reverse(k,'applies'),' '.join(sorted(x for x in cases if (x,'links_concept',k) in edges)),reverse(k,'comparison_lens'),scopes(k),reverse(k,'created_file'),reverse(k,'edited_file'),
          origins.get(k,{}).get('classification',''),origins.get(k,{}).get('confidence',''),reverse(k,'informed_formulation'),origins.get(k,{}).get('development_classification',''),reverse(k,'compared_with'),origins.get(k,{}).get('practical_rank',''),synthesis.get(k,{}).get('contribution_level',''),reverse(k,'tested_against')] for k,t in sorted(concepts.items())))
    files['sources.csv']=table('source_id review cases citing_concepts interpretive_concepts analysis_sections citation_added informed_formulation compared_concepts challenged_concepts',
        ([sid,r['review'],r['cases'],' '.join(sorted(x for x in concepts if (x,'cites',sid) in edges)),targets(sid,'interpreted_through'),scopes(sid),reverse(sid,'added_citation'),targets(sid,'informed_formulation'),targets(sid,'compared_with'),targets(sid,'tested_against')] for sid,r in sorted(sources.items())))
    files['cases.csv']=table('case bibliography cited_in_case concept_links applied_concepts comparison_lens analysis_sections focused_changes',
        ([cid,targets(cid,'bibliography'),targets(cid,'cites'),targets(cid,'links_concept'),targets(cid,'applies'),targets(cid,'comparison_lens'),scopes(cid),reverse(cid,'case_focus case_edited')] for cid in sorted(cases)))
    use_lines=['# Case applications','','[Reading guide](README.md) · [Source register](../bibliography/register/sources.csv) · [All case evidence](../bibliography/cases.md)','',
               'Each row selects one evidentiary starting point for an analytical question. The concepts are interpretive lenses. The cited work need not endorse them.','',
               '| Case | Source | Concepts | What to examine |','|---|---|---|---|']
    for item in uses:
        cid,sid=item['case'],item['source']
        title=re.search(r'^### '+cid+r' · (.+)$',raw,re.M)[1]
        url=sources[sid]['primary_url']
        anchor=f'[{sid}]({url})' if url else sid
        refs=' · '.join(f'[{concepts[k]}](../concepts/{k}.md)' for k in item['concepts'].split())
        use_lines.append(f"| [{cid} · {title}](../{CASE}#{cid.lower()}) | {anchor} | {refs} | {item['analytical_use']} |")
    files['applications.md']='\n'.join(use_lines)+'\n'
    lines=['# How the analysis changed','','[Reading guide](README.md) · [Full change register](changes.csv) · [Running analysis](../'+RUN+')','',
           'Each row describes a selected revision. A source ID marks a link in added lines. The same citation may recur after a rewrite. Case numbers indicate the focus of the comparison. The commit records the actual edits.','',
           '| Change | Sources | Cases | Analytical change |','|---|---|---|---|']
    for eid,sha,sec,refs,focus,new,edited,summary in reversed(events):
        anchor=re.sub(r'[^\w -]','',sec.lower()).replace(' ','-')
        title=f'[{sec}](../{RUN}#{anchor}) — ' if sec else ''
        lines.append(f'| [{eid}]({REPO}{sha}) | {refs or "—"} | {focus or "—"} | {title}{summary} |')
    files['timeline.md']='\n'.join(lines)+'\n'
    return files

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--git',action='store_true',help='Add later first-parent commits from a full checkout')
    parser.add_argument('--check',action='store_true',help='Check generated outputs without writing')
    opt=parser.parse_args()
    for name,content in build(opt.git).items():
        path=HERE/name
        if opt.check:
            require(read(path)==content,'Stale '+name)
        else:
            path.write_bytes(content.encode('utf-8'))
        print(name, len(content.splitlines())-1)

