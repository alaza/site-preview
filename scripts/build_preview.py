#!/usr/bin/env python3
"""Build the public, noindex project-site preview without changing source files."""
from pathlib import Path
import os
import re
import shutil

ROOT = Path.cwd()
SOURCE = ROOT / 'source'
DEST = ROOT / '_preview'
PREFIX = '/site-preview'

if DEST.exists():
    shutil.rmtree(DEST)
DEST.mkdir()

if os.environ.get('PR_STATE') != 'open':
    (DEST / 'index.html').write_text('''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow"><title>Preview retired</title></head>
<body><h1>This draft preview is no longer active.</h1><p><a href="https://github.com/alaza/alaza.github.io/pull/1">View pull request #1</a></p></body></html>\n''', encoding='utf-8')
else:
    if not (SOURCE / 'index.html').is_file():
        raise SystemExit('Source checkout is missing index.html')
    shutil.copytree(SOURCE, DEST, dirs_exist_ok=True,
                    ignore=shutil.ignore_patterns('.git', '.github', 'CNAME', '.DS_Store'))
    # Assets and navigation in the source assume a domain root, but Pages serves
    # this project below /site-preview/. Limit rewriting to local root paths.
    root_attr = re.compile(r'''(?i)(\b(?:href|src|action|poster)\s*=\s*["'])(/(?!/))''')
    root_css = re.compile(r'''(?i)(url\(\s*["']?)(/(?!/))''')
    for path in DEST.rglob('*'):
        if not path.is_file() or path.suffix.lower() not in ('.html', '.css'):
            continue
        text = path.read_text(encoding='utf-8')
        text = root_attr.sub(lambda m: m.group(1) + PREFIX + m.group(2), text)
        text = root_css.sub(lambda m: m.group(1) + PREFIX + m.group(2), text)
        if path.suffix.lower() == '.html':
            # Canonical links should not point this review copy at production.
            text = re.sub(r'''(?is)<link\b(?=[^>]*\brel\s*=\s*["']canonical["'])[^>]*>''', '', text)
            text = re.sub(r'(?i)<head(\s[^>]*)?>', lambda m: m.group(0) + '\n<meta name="robots" content="noindex, nofollow, noarchive">', text, count=1)
        path.write_text(text, encoding='utf-8')
    # The app bundle uses its base path as JavaScript string literals.
    for path in (DEST / 'intelligence-ladder' / 'assets').glob('*.js'):
        text = path.read_text(encoding='utf-8')
        text = re.sub(r'''(["'`])(/intelligence-ladder(?:/|(?=["'`])))(?!/)''', lambda m: m.group(1) + PREFIX + m.group(2), text)
        path.write_text(text, encoding='utf-8')
    (DEST / 'preview-commit.txt').write_text(os.environ.get('PR_SHA', '') + '\n', encoding='utf-8')

if os.environ.get('PR_STATE') != 'open':
    (DEST / 'preview-commit.txt').write_text('retired\n', encoding='utf-8')
(DEST / '.nojekyll').touch()
