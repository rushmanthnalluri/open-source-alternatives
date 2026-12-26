#!/usr/bin/env python3
"""Validate the single source of truth; generate README and CSV; search locally."""
import argparse
import csv
import datetime
import io
import json
import re
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ('category','paid_alternative_to','name','source_url','license','license_evidence_url','scope','platform','tradeoff','checked_on')

def load():
    rows = json.loads((ROOT/'catalog.json').read_text(encoding='utf-8'))
    if not isinstance(rows, list) or not rows:
        raise ValueError('catalog must contain at least one entry')
    seen = set()
    for i, row in enumerate(rows, 1):
        if not isinstance(row, dict) or set(row) != set(FIELDS) or any(not isinstance(row[k], str) or not row[k].strip() for k in FIELDS):
            raise ValueError(f'entry {i}: missing/invalid field')
        if row['scope'] not in ('project','open-core'):
            raise ValueError(f'entry {i}: invalid scope')
        if row['license'].upper() in ('NOASSERTION','UNKNOWN','NONE','PROPRIETARY'):
            raise ValueError(f'entry {i}: license not established')
        day = datetime.date.fromisoformat(row['checked_on'])
        if day > datetime.date.today():
            raise ValueError(f'entry {i}: future verification date')
        for field in ('source_url','license_evidence_url'):
            u = urlparse(row[field])
            if u.scheme != 'https' or not u.hostname or u.username or u.password or any(c.isspace() or c in '<>"' for c in row[field]):
                raise ValueError(f'entry {i}: invalid public HTTPS URL')
        ident = row['name'].casefold()
        if ident in seen:
            raise ValueError(f'entry {i}: duplicate name: {row["name"]}')
        seen.add(ident)
    return sorted(rows, key=lambda r:(r['category'].casefold(), r['name'].casefold()))

def safe(v):
    return v.replace('|',r'\|').replace('\n',' ').replace('<','&lt;').replace('>','&gt;')

def anchor(v):
    return re.sub(r'[^a-z0-9 -]', '', v.lower()).replace(' ','-')

def readme(rows):
    groups = defaultdict(list)
    for row in rows: groups[row['category']].append(row)
    sections = ['# Open Source Alternatives', '', '### Own your tools. Spend less. Keep your options open.', '',
        f'**{len(rows)} alternatives across {len(groups)} domains** • Community editions and upstream software • License evidence per entry', '',
        'A community-maintained starting point for replacing expensive software and subscriptions with open-source tools. This directory maps **jobs you need to do**, not promises of identical features. It does not contain cracked apps, license keys, pirated content, or subscription bypasses.', '',
        '[Search live catalog](https://rushmanthnalluri.github.io/open-source-alternatives/) · [Browse apps](#browse-by-domain) · [Developer resource hub](resources/README.md) · [JSON](catalog.json) · [CSV](catalog.csv) · [Contribute](CONTRIBUTING.md)', '',
        '## Developer resource hub', '',
        'The application catalog is only one part of this project. Browse the [expanded resource hub](resources/README.md) for free-tier developer services, an attributed public API snapshot with authentication/HTTPS/CORS metadata, and curated references for open datasets, learning, self-hosting and agent integrations.', '',
        '- [Free services](resources/free-services.csv): hosted developer plans may be proprietary; check current terms and costs.',
        '- [Public APIs](resources/public-apis.csv): source-reported metadata with [selected provider auth checks](resources/api-auth-checks.json); not verified live or guaranteed free.',
        '- [Other directories](resources/directories.csv) and [upstream license notes](resources/THIRD_PARTY_NOTICES.md).',
        '- [Search the catalog in your browser](https://rushmanthnalluri.github.io/open-source-alternatives/) (no sign-in).',
        '- Unified offline search: `python scripts/resources.py search open-meteo --kind api --category weather --no-auth`.','',
        '## Start here: five practical switches', '',
        '- Microsoft Office → **LibreOffice** for local documents and spreadsheets.',
        '- Adobe Photoshop → **GIMP** or **Krita** for image editing or illustration.',
        '- ChatGPT/Claude-style chat → **LibreChat**, connected to a compatible local model or an API; the model is a separate cost and license.',
        '- Google Drive-style self-hosted file sync → **Nextcloud**; storage and backups need planning.',
        '- 1Password-style local vault → **KeePassXC**; secure vault backups and sync are your responsibility.', '',
        '## What the labels mean', '',
        '- **Project:** a repository or documented project with an identified open-source software license. Dependencies, branding, binaries and hosted services may have other terms.',
        '- **Open core:** only the explicitly open-source edition or components are included. Commercial extensions, managed service, and enterprise features may be separate.',
        '- **License evidence:** click the displayed license to inspect upstream repository metadata, a license file, or official licensing documentation. Review the exact version and distribution before commercial use. The catalog is not legal advice.',
        '- **Cost:** open source does not guarantee free hosting, compute, model weights, content, storage, support or optional mobile apps. Back up your data before migrating.',
        '- **Verification:** initial evidence checked on 2026-12-25 using GitHub public repository metadata and official project sources. Software was not installed or benchmarked; platforms are indicative. GitHub-detected license IDs are shorthand, not full SPDX license expressions for all files. This is a growing list, not an exhaustive inventory.', '',
        '## Browse by domain', '']
    sections.extend(f'- [{name}](#{anchor(name)}) ({len(items)})' for name,items in groups.items())
    for cat,items in groups.items():
        sections += ['',f'## {cat}','','| Paid product / workflow | Open-source option | License & scope | Platform | Important difference |','| --- | --- | --- | --- | --- |']
        for r in items:
            sections.append(f'| {safe(r["paid_alternative_to"])} | [{safe(r["name"])}]({r["source_url"]}) | [{safe(r["license"])}]({r["license_evidence_url"]}) · {r["scope"]} | {safe(r["platform"])} | {safe(r["tradeoff"])} |')
    sections += ['', '## Search offline', '', '```sh', 'python scripts/catalog.py search "photoshop"', 'python scripts/catalog.py search "AI" --category "AI & LLMs"', 'python scripts/catalog.py check', '```', '', 'The authoritative data is `catalog.json`. Run `python scripts/catalog.py build` to regenerate the README and CSV. No external dependencies are required.', '', '## Contributing and maintenance', '', 'PRs that add useful, legally licensed software or correct stale facts are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Do not submit paid-service bypasses, referral links, duplicate entries, unsupported claims or apps with only source-available/noncommercial licenses. Open-source software can still have security bugs: download from upstream and review permissions.', '', 'The original directory content and helper code are licensed under [MIT](LICENSE); listed projects keep their own licenses, rights and trademarks. No endorsement or affiliation is implied.', '']
    return '\n'.join(sections)

def csv_text(rows):
    f=io.StringIO(newline=''); w=csv.DictWriter(f, fieldnames=FIELDS, lineterminator='\n'); w.writeheader(); w.writerows(rows); return f.getvalue()

def main():
    p=argparse.ArgumentParser(description=__doc__); sub=p.add_subparsers(dest='command',required=True)
    sub.add_parser('build'); sub.add_parser('check'); s=sub.add_parser('search'); s.add_argument('query'); s.add_argument('--category'); args=p.parse_args()
    rows=load(); files={'README.md':readme(rows),'catalog.csv':csv_text(rows)}
    if args.command=='build':
        for name,content in files.items(): (ROOT/name).write_text(content,encoding='utf-8')
        print(f'Generated {len(rows)} entries in {len(set(r["category"] for r in rows))} domains.')
    elif args.command=='check':
        for name,content in files.items():
            if not (ROOT/name).is_file() or (ROOT/name).read_text(encoding='utf-8') != content:
                raise SystemExit(f'{name} stale; run build')
        print(f'Validated {len(rows)} entries; README and CSV match.')
    else:
        matches=[r for r in rows if args.query.casefold() in ' '.join(r.values()).casefold() and (not args.category or args.category.casefold()==r['category'].casefold())]
        for r in matches: print(f'{r["name"]} | {r["paid_alternative_to"]} | {r["license"]} | {r["platform"]}\n  {r["source_url"]}\n  {r["tradeoff"]}')
        print(f'{len(matches)} matching entries.')

if __name__=='__main__': main()
