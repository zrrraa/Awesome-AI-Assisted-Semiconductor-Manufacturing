"""Build the project-page reading catalogue from the repository's Markdown lists.

Run after editing paper membership, references.bib or the JSON and CSV indexes in data/.
--check verifies the browser data, Markdown entries and chart downloads.
"""
from pathlib import Path
import argparse
from datetime import date
import html
import json
import re
import csv
import io
from urllib.parse import quote
from paper_metadata import bibliography, author_names, venue_badge_parts, enrichment, text as bibtext
from reading_badges import Badges

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'docs/assets/catalogue.js'
SCOPES = ['artifacts', 'processes', 'equipment', 'production', 'fabs']


def plain(value):
    for _ in range(3):
        decoded = html.unescape(value)
        if decoded == value:
            break
        value = decoded
    return value.strip()


def add_reading_index(papers, bib):
    def index(name):
        with (ROOT / 'data' / name).open(encoding='utf-8-sig', newline='') as stream:
            entries = list(csv.DictReader(stream))
        keyed = {row['citation_key']: row for row in entries}
        assert len(entries) == len(keyed), f'Duplicate key in {name}'
        return keyed

    guide = index('reading-index.csv')
    timeline = index('figure4-index.csv')
    assert set(guide) == {p['id'] for p in papers}
    assert timeline.keys() <= guide.keys()
    assert len({r['figure_label'] for r in timeline.values()}) == len(timeline) == 114
    for p in papers:
        key = p['id']
        entry = guide[key]
        assert entry['focus'] and re.search(r'\(' + str(p['year']) + r'[a-z]?\)$', entry['citation']), key
        p['citation'] = entry['citation']
        p['figures'] = [int(x) for x in entry['task_figures'].split()]
        assert all(5 <= n <= 26 for n in p['figures'])
        p['focus'] = entry['focus']
        p['benchmarks'] = entry['resources'].split('|') if entry['resources'] else []
        p['doi'] = bib[key].get('doi', '')
        if key in timeline:
            p['figure4'] = timeline[key]['figure_label']
            p['firstYear'] = int(timeline[key]['first_public_year'])


def build():
    coding = json.loads((ROOT / 'data/ai-stages.json').read_text(encoding='utf-8'))
    bib = bibliography()
    extra = enrichment()
    resource_file = ROOT/'data/paper-resources.json'
    venue_overrides = json.loads(resource_file.read_text(encoding='utf-8')).get('venues', {}) if resource_file.exists() else {}
    selection = json.loads((ROOT/'data/research-groups.json').read_text(encoding='utf-8'))
    updated = date.fromisoformat(selection['updated']).isoformat()
    history = json.loads((ROOT/'data/publication-history.json').read_text(encoding='utf-8'))
    research_keys = set(selection['researchKeys'])
    counted_with = selection['countedWith']
    assert len(research_keys) == len(selection['researchKeys']), 'Duplicate study representative'
    stages = coding['stages']
    tasks = []
    papers = []
    venue_badges = {}
    for scope in SCOPES:
        lines = (ROOT / 'papers' / f'{scope}.md').read_text(encoding='utf-8').splitlines()
        task = None
        for i, line in enumerate(lines):
            heading = re.match(r'^## ([APERF]\d) · (.+)$', line)
            if heading:
                task = {'id': heading[1], 'title': plain(heading[2]), 'scope': scope, 'question': ''}
                tasks.append(task)
            elif line.startswith('> ') and task and not task['question']:
                task['question'] = plain(line[2:])
            elif line.startswith('- <a id='):
                match = re.fullmatch(r'- <a id="([^"]+)"></a>(?P<emphasis>\*{2,3})(?P<title>.*?)(?P=emphasis)(?: <code[^>]*>.*?</code>| <img[^>]*>| <a[^>]*><img[^>]*></a>)*(?:<br>)?', line)
                if not match or not task:
                    raise ValueError(f'Unrecognized paper entry: {scope}:{i+1}')
                record = bib[match[1]]
                url = quote(plain(record['url']), safe=':/?=&%#;,+@!~*-_.')
                if not url.startswith(('https://', 'http://')):
                    raise ValueError(f'Unsupported paper URL: {url}')
                code = coding['papers'][match[1]]
                assert code['scope'] in SCOPES and len(code['stages']) == len(set(code['stages']))
                assert all(s in stages for s in code['stages'])
                assert code['stages'] or code.get('role') == 'Research testbed'
                authors = author_names(record['author'])
                venue_override = venue_overrides.get(match[1], {})
                venue = venue_override.get('name') or bibtext(record.get('journal', record.get('booktitle', '')))
                year = int(record['year'])
                venue_name, badge_year = venue_badge_parts(venue, year,
                    conference=record['type'].lower() in ('inproceedings', 'proceedings'),
                    conference_year=venue_override.get('conference_year'))
                venue_badges[match[1]] = (venue_name, badge_year)
                venue_badge = venue_name+str(badge_year)[-2:] if venue_name else str(badge_year)
                resources = extra.get(match[1], [])
                papers.append({'id': match[1], 'title': plain(match['title']), 'url': url,
                               'year': year, 'authors': ', '.join(authors), 'authorList': authors,
                               'venue': venue, 'venueBadge': venue_badge, 'task': task['id'], 'scope': scope,
                               'stages': code['stages'], 'catalogueScope': code['scope'],
                               'role': code.get('role', ''),
                               'isStudyRepresentative': match[1] in research_keys,
                               'studyId': counted_with.get(match[1], match[1]),
                               'countedWith': counted_with.get(match[1]),
                               'publicationHistory': history.get(match[1], []),
                               'resources': [{'label':r['label'],'url':r['url']} for r in resources]})
    assert len(tasks) == 19 and len({t['id'] for t in tasks}) == 19
    assert len(papers) == len({p['id'] for p in papers})
    assert all(t['question'] for t in tasks)
    bibkeys = set(re.findall(r'^@\w+\{([^,\s]+),', (ROOT/'references.bib').read_text(encoding='utf-8'), re.M))
    assert {p['id'] for p in papers} == bibkeys, 'Reading list and BibTeX coverage differ'
    assert set(coding['papers']) == bibkeys, 'AI-stage coding and BibTeX coverage differ'
    assert research_keys | set(counted_with) == bibkeys, 'Unassigned publication or missing study representative'
    assert not research_keys & set(counted_with), 'A grouped publication cannot also be counted independently'
    assert all(v in research_keys and k != v for k,v in counted_with.items()), 'Invalid counting representative'
    assert {p['studyId'] for p in papers} == research_keys, 'Each study must have exactly one representative'
    assert set(history) <= bibkeys, 'Unknown journal in publication history'
    for key, predecessors in history.items():
        assert bib[key]['type'].lower() == 'article' and predecessors, key
        assert len({r['url'] for r in predecessors}) == len(predecessors), key
        for r in predecessors:
            assert r['venue'] and r['title'] and r['url'].startswith('https://') and r['source'].startswith('https://'), key
            assert r['relationship'] == 'conference_predecessor' and r['year'] <= int(bib[key]['year']), key
            assert r.get('key') and r['key'] != key and 1900 <= r['year'], key
            for resource in r.get('resources', []):
                assert resource['label'] and resource['url'].startswith('https://') and resource['source'].startswith('https://'), key
            if r['key'] not in bibkeys:
                continue
            assert bib[r['key']]['type'].lower() == 'inproceedings', 'Expected a conference publication'
            assert int(bib[r['key']]['year']) == r['year'], 'Version year differs from bibliography'
            assert bibtext(bib[r['key']]['title']).casefold() == r['title'].casefold(), 'History title differs from conference entry'
    assert set(extra) <= bibkeys and set(venue_overrides) <= bibkeys, 'Unknown paper in resource metadata'
    for key, override in venue_overrides.items():
        assert override['name'] and override['source'].startswith('https://'), f'Invalid venue source: {key}'
        if 'conference_year' in override:
            assert type(override['conference_year']) is int and 1900 <= override['conference_year'] <= 2099, f'Invalid conference year: {key}'
    for key, resources in extra.items():
        assert len({r['url'].rstrip('/').lower() for r in resources}) == len(resources), f'Duplicate resource: {key}'
        assert all(r['url'].startswith('https://') and r['source'].startswith('https://') and r['label'] for r in resources), f'Invalid resource or source: {key}'
    add_reading_index(papers, bib)
    by_id = {p['id']: p for p in papers}
    for p in papers:
        p['relatedPublications'] = []
    # Publication relationships describe provenance; they do not select chart records.
    for journal, predecessors in history.items():
        assert len({item['key'] for item in predecessors}) == len(predecessors), journal
        for predecessor in predecessors:
            conference = predecessor['key']
            if conference not in by_id:
                by_id[journal]['relatedPublications'].append({
                    'kind': 'Conference', 'title': predecessor['title'], 'url': predecessor['url'],
                    'year': predecessor['year'], 'venueBadge': f"{predecessor['venue']} {predecessor['year']}",
                    'resources': predecessor.get('resources', [])})
                continue
            for source, target, kind in [(conference, journal, 'Journal'), (journal, conference, 'Conference')]:
                other = by_id[target]
                by_id[source]['relatedPublications'].append({
                    'id': target, 'kind': kind, 'title': other['title'], 'year': other['year'],
                    'venueBadge': other['venueBadge'], 'scope': other['scope']})
    counted_papers = [p for p in papers if p['isStudyRepresentative']]
    assert len(counted_papers) == len(research_keys)
    coverage = [{'scope': scope, 'total': sum(p['catalogueScope']==scope for p in counted_papers),
                 'counts': {s:sum(p['catalogueScope']==scope and s in p['stages'] for p in counted_papers) for s in stages}}
                for scope in SCOPES]
    content = '// Generated by scripts/build_catalogue.py from papers/*.md, references.bib and data/.\nwindow.MANUFACTURING_CATALOGUE = '+json.dumps({'tasks':tasks,'papers':papers,'stages':stages,'coverage':coverage,'statisticsPopulation':'collection studies','updated':updated,'studyCount':len(research_keys)}, ensure_ascii=False,separators=(',',':'))+';\n'
    buffer = io.StringIO(newline='')
    writer = csv.writer(buffer, lineterminator='\n')
    writer.writerow(['scope','stage','studies','scope_total','share_percent'])
    for row in coverage:
        for stage, count in row['counts'].items():
            writer.writerow([row['scope'], stages[stage], count, row['total'], f"{count/row['total']*100:.4f}"])
    outputs={OUTPUT:content, ROOT/'docs/assets/coverage.csv':buffer.getvalue()}
    records = io.StringIO(newline='')
    writer = csv.writer(records, lineterminator='\n')
    writer.writerow(['citation_key', 'title', 'year', 'task', 'task_scope', 'figure3_scope',
                     *stages, 'study_role', 'publication_url'])
    for paper in counted_papers:
        writer.writerow([paper['id'], paper['title'], paper['year'], paper['task'],
                         paper['scope'], paper['catalogueScope'],
                         *(int(stage in paper['stages']) for stage in stages),
                         paper['role'], paper['url']])
    outputs[ROOT/'docs/assets/reviewed-studies.csv'] = records.getvalue()
    timeline=io.StringIO(newline='')
    writer=csv.writer(timeline,lineterminator='\n')
    writer.writerow(['year','dimension','category','studies'])
    for year in range(min(p['year'] for p in counted_papers),max(p['year'] for p in counted_papers)+1):
        subset=[p for p in counted_papers if p['year']==year]
        writer.writerow([year,'total','all',len(subset)])
        for scope in SCOPES: writer.writerow([year,'scope',scope,sum(p['catalogueScope']==scope for p in subset)])
        for stage in stages: writer.writerow([year,'stage',stage,sum(stage in p['stages'] for p in subset)])
    outputs[ROOT/'docs/assets/timeline.csv']=timeline.getvalue()
    badges = Badges()
    scope_colors = ['69528e','527545','af6535','347d94','5963a0']
    stage_colors = ['387288','705697','926b2f','965d72','507b5e']
    def markdown_entry(p):
        venue_name, badge_year = venue_badges[p['id']]
        title='- <a id="'+p['id']+'"></a>***'+html.escape(p['title'],quote=False)+'*** '+badges.image(p['venueBadge'],kind='venue',year=badge_year,title=p['venue'] or str(p['year']),venue_name=venue_name)+'<br>\n'
        names=p['authorList']
        if len(names)>8:
            author_line='  <sub>'+html.escape(', '.join(names[:5]))+', …</sub>\n\n  <details><summary>Show all '+str(len(names))+' authors</summary>\n\n  <sub>'+html.escape(p['authors'])+'</sub>\n\n  </details>\n\n'
        else: author_line='  <sub>'+html.escape(p['authors'])+'</sub>\n\n'
        links=paper_links(p)
        resource_badges = [badges.link(r['label'],r['url'],icon=r['label'].split(' · ')[0]) for r in links]
        for version in p['relatedPublications']:
            href = version['url'] if 'url' in version else version['scope']+'.md#'+version['id']
            resource_badges.append(badges.link(version['venueBadge'], href, kind='version',
                relation=version['kind'], title='Related '+version['kind'].lower()+': '+version['title']))
            for resource in version.get('resources', []):
                resource_badges.append(badges.link(version['venueBadge']+' · '+resource['label'],
                    resource['url'], icon=resource['label']))
        if p['countedWith']:
            representative = by_id[p['countedWith']]
            resource_badges.append(badges.link('Counted with '+representative['venueBadge'],
                representative['scope']+'.md#'+representative['id'], kind='counting',
                title='Research trends count this study under '+representative['title']))
        link_line='  '+' &nbsp; '.join(resource_badges)+'<br>\n'
        scope_index = SCOPES.index(p['catalogueScope'])
        category=[badges.image('M'+str(scope_index+1)+' '+p['catalogueScope'].capitalize(),kind='scope',color=scope_colors[scope_index]),
                  badges.link(p['task'],'#'+p['task'].lower(),kind='task',color='706779')]
        category += [badges.link(s+' '+stages[s],'https://zrrraa.github.io/Awesome-AI-Assisted-Semiconductor-Manufacturing/explore.html?stage='+s,kind='stage',color=stage_colors[int(s[1])-1]) for s in p['stages']] or [badges.image(p['role'],kind='stage')]
        return title+author_line+link_line+'  '+' '.join(category)+'\n'
    by_id={p['id']:p for p in papers}
    for scope in SCOPES:
        path=ROOT/'papers'/f'{scope}.md'
        original=path.read_text(encoding='utf-8')
        pattern=r'^- <a id="([^"]+)"></a>\*\*.*?(?=\n- <a id=|\n<a id=|\n## |\Z)'
        updated=re.sub(pattern,lambda m:markdown_entry(by_id[m[1]])+'\n',original,flags=re.M|re.S)
        updated=re.sub(r'\n{3,}','\n\n',updated)
        outputs[path]=updated.rstrip()+'\n'
    return outputs, len(papers)


def paper_links(p):
    """Use a distinct chip for each destination; arXiv-only papers need no duplicate Paper link."""
    primary=p['url']
    arxiv=re.search(r'(?:arxiv\.(?:org/(?:abs|pdf)/)|arxiv[.:/])(\d{4}\.\d{4,5})',primary,re.I)
    links=[] if arxiv else [{'label':'Paper','url':primary}]
    if arxiv: links.append({'label':'arXiv','url':'https://arxiv.org/abs/'+arxiv[1]})
    seen={r['url'].rstrip('/').lower() for r in links}
    for r in p['resources']:
        if r['url'].rstrip('/').lower() not in seen:
            links.append(r);seen.add(r['url'].rstrip('/').lower())
    return links


if __name__ == '__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--check',action='store_true');args=parser.parse_args()
    outputs,count=build()
    for output,content in outputs.items():
        if args.check:
            if not output.exists() or output.read_text(encoding='utf-8') != content:
                raise SystemExit(str(output.relative_to(ROOT))+': generated catalogue is stale. Run python scripts/build_catalogue.py')
        else:
            output.parent.mkdir(parents=True,exist_ok=True);output.write_text(content,encoding='utf-8')
    print(f'19 tasks / {count} paper entries match the repository bibliography.')
