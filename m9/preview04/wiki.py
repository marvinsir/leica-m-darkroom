"""Publish localized guides into a local GitHub wiki checkout without deleting older pages."""
from pathlib import Path
import sys
root=Path(__file__).resolve().parent
wiki=Path(sys.argv[1])
repo='https://github.com/marvinsir/leica-m-darkroom'
tag='m9-v0.4-preview.1'
link=repo+'/releases/tag/'+tag
raw='https://raw.githubusercontent.com/marvinsir/leica-m-darkroom/'+tag+'/m9/preview04/'
def add(name,s):
    p=wiki/(name+'.md')
    if p.exists() and p.read_text()!=s:raise ValueError('Existing page '+name)
    p.write_text(s)
links=[]
for lang,label in [('zh-Hant','繁體中文'),('en','English'),('ja','日本語')]:
    key='M9-04-'+lang
    color='M9-04-Color-'+lang
    t=(root/('Guide-'+lang+'.md')).read_text().replace('(Color-'+lang+'.md)','('+repo+'/wiki/'+color+')').replace('(CREDITS.md)','('+repo+'/blob/'+tag+'/m9/preview04/CREDITS.md)')
    add(key,t+'\n![Poster]('+raw+'Poster-'+lang+'.jpg)\n')
    add(color,'['+label+']('+repo+'/wiki/'+key+') · [0.4 Preview 1]('+link+')\n\n'+(root/('Color-'+lang+'.md')).read_text())
    links.append('['+label+']('+repo+'/wiki/'+key+') · [40 LUTs]('+repo+'/wiki/'+color+')')
entry='## [M9 0.4 Preview 1]('+link+')\n\n'+'　/　'.join(links)+'\n\n'
for file in ['M9-Darkroom-Edition.md','Home.md']:
    p=wiki/file
    old=p.read_text()
    if link in old:continue
    part=entry
    if file.startswith('M9-'):
        part+=('7 款電腦選色及建置用色表，40 款 Android 色彩指南。機身無法直接讀卡選色。尚未真機驗證。\n\n'
        'Desktop and build-time selection only. No physical camera tests. The public kit contains no firmware image.\n\n'
        '色の選択はパソコンとビルド時のみ。カメラ本体での読込は未対応です。実機未検証。\n\n'
        '![BF547 simulation]('+raw+'About.png)\n\n[Credits · 致謝 · 謝辞]('+repo+'/blob/'+tag+'/m9/preview04/CREDITS.md) · LiJianle & contributors / ZexinLiu725 / Sora Sagano\n\n---\n\n')
    p.write_text(part+old if file.startswith('M9-') else old+'\n\n'+part)
