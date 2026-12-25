#!/usr/bin/env python3
"""Build a static, same-origin catalog search demo; never call catalog APIs."""
import argparse
import json
import shutil
from pathlib import Path

import resources

def build(output):
    output.mkdir(parents=True, exist_ok=True)
    for name in ('index.html', 'style.css', 'app.js'):
        shutil.copyfile(resources.ROOT/'site'/name, output/name)
    (output/'catalog.json').write_text(json.dumps(resources.load_all(), ensure_ascii=False), encoding='utf-8')
    shutil.copyfile(resources.RESOURCE/'THIRD_PARTY_NOTICES.md', output/'THIRD_PARTY_NOTICES.txt')
    shutil.copyfile(resources.ROOT/'LICENSE', output/'LICENSE.txt')
    (output/'.nojekyll').touch()

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    build(parser.parse_args().output)
