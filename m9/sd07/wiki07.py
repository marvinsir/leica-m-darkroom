"""Publish 0.7 guides without replacing user edits to existing wiki pages."""
from pathlib import Path
import sys
wiki = Path(sys.argv[1])
here = Path(__file__).resolve().parent
base = 'https://github.com/marvinsir/leica-m-darkroom'
release = base+'/releases/tag/m9-v0.7-test.1'
target = base+'/wiki/M9-07-'
src = base+'/blob/main/m9/sd07/'
langs = [('zh-Hant','繁體中文'),('en','English'),('ja','日本語')]
entry = f'## [M9 0.7 Test 1 + Android 1.6.1]({release})\n\n'
entry += ' · '.join(f'[{label}]({target}{key})' for key,label in langs)+'\n\n'
entry += '七款色彩與開機記憶，實機未驗證 · Seven looks with recall, hardware untested · 7 種類の色と設定の記憶、実機未検証\n\n'
for key,_ in langs:
    p = wiki / f'M9-07-{key}.md'
    body = (here / f'Guide-{key}.md').read_text()
    for other,_ in langs:
        body = body.replace(src+'Guide-'+other+'.md',target+other)
    if p.exists() and p.read_text()!=body:
        raise ValueError(p)
    p.write_text(body)
for name in ('Home.md','M9-Darkroom-Edition.md','v1.6.1-Guide.md'):
    p = wiki/name
    if not p.exists() and name.startswith('v1.6.1'):
        continue
    old = p.read_text()
    if release in old:
        continue
    marker = '## [M9 0.6'
    if marker in old:
        p.write_text(old.replace(marker,entry+marker,1))
    else:
        p.write_text(old.rstrip()+'\n\n'+entry.rstrip()+'\n')
