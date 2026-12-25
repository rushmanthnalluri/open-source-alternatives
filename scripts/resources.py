#!/usr/bin/env python3
"""Read-only unified resource index: validate, search, summarize, regenerate."""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
RESOURCE = ROOT / 'resources'
API_SOURCE = 'https://github.com/public-apis/public-apis/blob/48c3fcfbfcac7558b000a2aa9588c491b510220d/README.md'
SERVICE_SOURCE = 'https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md'
FIELDS = {
    'api': ('category', 'name', 'url', 'description', 'auth', 'https', 'cors'),
    'service': ('category', 'name', 'url', 'use_case', 'status', 'caution', 'evidence'),
    'directory': ('category', 'name', 'url', 'note'),
}
NAMES = {'api': 'public-apis.csv', 'service': 'free-services.csv', 'directory': 'directories.csv'}
ENUM = {'auth': {'No','apiKey','OAuth','Yes','X-Mashape-Key','User-Agent','Unknown'},
        'https': {'Yes','No','Unknown'}, 'cors': {'Yes','No','Unknown'},
        'status': {'upstream-listed','provider-confirmed'}}

def valid_url(value):
    try:
        p = urlsplit(value)
        return p.scheme == 'https' and bool(p.hostname) and not p.username and not p.password and not any(c.isspace() or c in '<>"\\' for c in value)
    except ValueError:
        return False

def validate_rows(rows, kind):
    seen = set()
    for index, row in enumerate(rows, 2):
        if set(row) != set(FIELDS[kind]) or any(not isinstance(v, str) or not v.strip() for v in row.values()):
            raise ValueError(f'{kind} row {index}: missing or malformed field')
        for field in ('url','evidence'):
            if field in row and not valid_url(row[field]):
                raise ValueError(f'{kind} row {index}: invalid HTTPS {field}')
        for key, values in ENUM.items():
            if key in row and row[key] not in values:
                raise ValueError(f'{kind} row {index}: invalid {key}')
        identity = (row['category'].casefold(), row['name'].casefold(), row['url'])
        if identity in seen:
            raise ValueError(f'{kind} row {index}: duplicate listing')
        seen.add(identity)
    return rows

def read_kind(kind):
    with (RESOURCE/NAMES[kind]).open(encoding='utf-8', newline='') as file:
        reader = csv.DictReader(file, strict=True)
        if tuple(reader.fieldnames or []) != FIELDS[kind]:
            raise ValueError(f'{kind}: wrong CSV columns')
        return validate_rows(list(reader), kind)

def load_all():
    apps = json.loads((ROOT/'catalog.json').read_text(encoding='utf-8'))
    rows = [{'kind':'app', 'category':r['category'], 'name':r['name'], 'url':r['source_url'],
             'description':r['paid_alternative_to'], 'license':r['license'],
             'evidence':r['license_evidence_url'], 'caution':r['tradeoff'], 'platform':r['platform'],
             'status':r['scope']} for r in apps]
    auth_checks = json.loads((RESOURCE/'api-auth-checks.json').read_text(encoding='utf-8'))
    checks = {}
    for check in auth_checks:
        key = (check['category'], check['name'], check['url'])
        if key in checks or check['auth'] not in ENUM['auth'] or not valid_url(check['evidence']):
            raise ValueError('Invalid or duplicate provider auth check')
        checks[key] = check
    for kind in ('service','api','directory'):
        for r in read_kind(kind):
            data = {'kind':kind, **r}
            if kind == 'api':
                data.update(status='upstream snapshot', evidence=API_SOURCE, caution='Provider availability, pricing, data terms and auth need rechecking.')
                check = checks.pop((r['category'], r['name'], r['url']), None)
                if check:
                    if check['auth'] != r['auth']:
                        raise ValueError('Provider auth check disagrees with CSV')
                    data.update(status='provider auth docs checked', evidence=check['evidence'],
                                caution=check['caution'], auth_checked=check['checked'],
                                upstream_auth=check['upstream_auth'], upstream_source=API_SOURCE)
            elif kind == 'service':
                data['description'] = r['use_case']
            else:
                data.update(description=r['note'],status='linked directory')
            rows.append(data)
    if checks:
        raise ValueError('Provider auth check does not match a CSV entry')
    return rows

def select(rows, query='', kind=None, category=None, no_auth=False, https=False, cors=False):
    # API-only constraints never silently match other kinds.
    if (no_auth or https or cors) and kind not in (None,'api'):
        raise ValueError('Authentication, HTTPS and CORS filters apply only to API entries')
    terms = query.casefold().split()
    result=[]
    for r in rows:
        if kind and r['kind'] != kind: continue
        if category and category.casefold() not in r['category'].casefold(): continue
        if (no_auth or https or cors) and r['kind'] != 'api': continue
        if no_auth and r.get('auth')!='No': continue
        if https and r.get('https')!='Yes': continue
        if cors and r.get('cors')!='Yes': continue
        hay = ' '.join(str(v) for v in r.values()).casefold()
        if all(term in hay for term in terms): result.append(r)
    return result

def md(s):
    return s.replace('|',r'\|').replace('<','&lt;').replace('>','&gt;').replace('\n',' ')

def render(rows):
    counts = Counter(r['kind'] for r in rows)
    lines=['# Developer resource hub','',
           f"**{sum(counts.values()):,} listings**: {counts['app']} open-source alternatives, {counts['service']} service leads, {counts['api']:,} API records and {counts['directory']} reference directories.",'',
           'This is a discovery index, not a guarantee that each service remains free. Apps have license evidence; free-tier services may be proprietary or charge for exceeding limits; APIs are an attributed upstream snapshot, not independently tested. No API keys, paid accounts, credentials or network calls are needed to search.' ,'',
           '## Browse','','- [Open-source applications](../README.md#browse-by-domain) · [JSON](../catalog.json) · [CSV](../catalog.csv)',
           '- [Developer services](free-services.csv) · [Public APIs](public-apis.csv) · [Reference directories](directories.csv) · [License notices and provenance](THIRD_PARTY_NOTICES.md)','',
           '## Search all resources locally','','```sh','python scripts/resources.py search postgres',
           'python scripts/resources.py search open-meteo --kind api --category weather --no-auth --limit 5',
           'python scripts/resources.py search --kind service --category databases',
           'python scripts/resources.py search "learning" --kind directory --json',
           'python scripts/resources.py stats','python scripts/resources.py check','```','',
           'Python 3.10+. No packages or API keys. Search matches all words; API filters use source-reported values with documented auth corrections where available. Download CSV to use spreadsheet filters. Do not automatically execute listed endpoints, connect MCP servers, or send private data to them.','',
           '## Start without a subscription','','- **Static personal portfolio or docs:** [GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages). Read its commercial-use restrictions before deploying.','- **Prototype with a database:** [Supabase free plan](https://supabase.com/pricing); check project limits, idle behavior and backups. A local SQLite file is another option.','- **Learn and prototype AI:** search the model and notebook resources. Local inference avoids API bills but needs compatible hardware and separately licensed weights.','- **Build an API demo:** [Open-Meteo](https://open-meteo.com/en/pricing) documents a keyless noncommercial hosted forecast option with usage limits. Commercial hosted use requires a subscription. See the provider terms and attribution requirements before using it; other API metadata is source-reported unless individually documented.','','## Service leads','','A free option is upstream-listed unless marked provider-confirmed. Check pricing and overage before signing up; do not add billing details just to experiment.','']
    for cat,n in sorted(Counter(r['category'] for r in rows if r['kind']=='service').items()):
        lines += [f'### {cat} ({n})','','| Service | Use | Evidence status | Cost / usage caution |','| --- | --- | --- | --- |']
        for r in rows:
            if r['kind']=='service' and r['category']==cat:
                lines.append(f"| [{md(r['name'])}]({r['url']}) | {md(r['description'])} | [{r['status']}]({r['evidence']}) | {md(r['caution'])} |")
        lines.append('')
    apis=[r for r in rows if r['kind']=='api']
    lines+=['## Public API snapshot','','[Download / browse all records](public-apis.csv). The upstream-listed descriptions, auth, HTTPS, and CORS values are copied or normalized under MIT; individually checked auth entries have [provider documentation and dates](api-auth-checks.json). See [notices](THIRD_PARTY_NOTICES.md). Auth=No does not guarantee keyless access today, and HTTPS/CORS fields do not prove endpoint quality, security or pricing. Verify independently before calling.','',
            '| Domain | Listings | Reported no auth | Reported HTTPS | Reported CORS |','| --- | ---: | ---: | ---: | ---: |']
    for cat,n in sorted(Counter(r['category'] for r in apis).items()):
        items=[r for r in apis if r['category']==cat]
        lines.append(f"| {md(cat)} | {n} | {sum(r['auth']=='No' for r in items)} | {sum(r['https']=='Yes' for r in items)} | {sum(r['cors']=='Yes' for r in items)} |")
    lines+=['','## Other reference catalogs','','| Directory | Domain | Why use it |','| --- | --- | --- |']
    for r in rows:
        if r['kind']=='directory': lines.append(f"| [{md(r['name'])}]({r['url']}) | {md(r['category'])} | {md(r['description'])} |")
    lines+=['','## Sources and maintenance','','[Upstream attribution and licenses](THIRD_PARTY_NOTICES.md) · [Contributing](../CONTRIBUTING.md). Initial snapshot collected 2026-12-25. Each source maintains its own list, and linked services have independent terms. Avoid treating API entries as licensed data sets or free subscriptions. Report stale listings with evidence; never use this catalog to evade access controls.','']
    return '\n'.join(lines)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest='command',required=True)
    for command in ('check','build','stats'): sub.add_parser(command)
    s=sub.add_parser('search'); s.add_argument('query',nargs='?',default=''); s.add_argument('--kind',choices=('app','api','service','directory')); s.add_argument('--category')
    s.add_argument('--no-auth',action='store_true'); s.add_argument('--https',action='store_true'); s.add_argument('--cors',action='store_true'); s.add_argument('--limit',type=int,default=25); s.add_argument('--json',action='store_true')
    a=p.parse_args(); rows=load_all()
    counts = Counter(r['kind'] for r in rows)
    if a.command in ('check','build'):
        target=RESOURCE/'README.md'; content=render(rows)
        if a.command=='build': target.write_text(content,encoding='utf-8')
        elif not target.is_file() or target.read_text(encoding='utf-8')!=content: p.error('resources/README.md is stale; run build')
        print(f'Validated {len(rows)} listings ({dict(counts)}).')
    elif a.command=='stats': print(json.dumps({'total':len(rows),'types':dict(counts)},indent=2))
    else:
        if a.limit<1: p.error('--limit must be positive')
        try: matches=select(rows,a.query,a.kind,a.category,a.no_auth,a.https,a.cors)
        except ValueError as e: p.error(str(e))
        shown=matches[:a.limit]
        if a.json: print(json.dumps({'total_matches':len(matches),'results':shown},indent=2,ensure_ascii=False))
        else:
            for r in shown:
                print(f"{r['name']} | {r['kind']} | {r['category']} | {r.get('status','')}\n  {r['url']}\n  {r.get('description','')}")
                if r['kind']=='api': print(f"  Catalog reports: auth={r['auth']}, HTTPS={r['https']}, CORS={r['cors']}")
                if r.get('auth_checked'): print(f"  Auth documentation checked {r['auth_checked']}: {r['evidence']}")
                if r.get('caution'): print('  '+r['caution'])
            print(f'Showing {len(shown)} of {len(matches)} matching listings.')
if __name__=='__main__': main()
