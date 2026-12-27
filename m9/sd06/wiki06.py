"""Add the release to the two existing wiki indexes and install its user guides."""
from pathlib import Path
import sys
root = Path(__file__).resolve().parent
wiki = Path(sys.argv[1])
repo = 'https://github.com/marvinsir/leica-m-darkroom'
tag = 'm9-v0.6-test.1'
url = repo + '/releases/tag/' + tag
langs = [('zh-Hant','繁體中文'),('en','English'),('ja','日本語')]
entry = f'## [M9 0.6 · SD Only · Test 1]({url})\n\n'
entry += '7 款外置色表，實機未驗證 · 7 SD looks, hardware untested · 7 種類の色設定、実機未検証\n\n'
entry += ' · '.join(f'[{label}]({repo}/wiki/M9-06-{code})' for code,label in langs) + '\n\n'
for code,_ in langs:
    p = wiki / f'M9-06-{code}.md'
    body = entry + (root / f'Guide-{code}.md').read_text()
    body += f'\n![Simulator](https://raw.githubusercontent.com/marvinsir/leica-m-darkroom/{tag}/m9/sd06/MENU/2-MENU.png)\n'
    body += f'\n[Credits]({repo}/blob/{tag}/m9/sd06/CREDITS.md)\n'
    if p.exists() and p.read_text() != body:
        raise ValueError(p)
    p.write_text(body)
for name in ('Home.md','M9-Darkroom-Edition.md'):
    p = wiki / name
    old = p.read_text()
    if url in old:
        continue
    marker = '## [M9 0.5'
    if marker in old:
        p.write_text(old.replace(marker,entry+marker,1))
    else:
        p.write_text(old+'\n\n'+entry)
