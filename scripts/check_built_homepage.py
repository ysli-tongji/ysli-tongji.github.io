"""Run with a Python environment containing beautifulsoup4; pass built index.html."""
from pathlib import Path
import sys
from bs4 import BeautifulSoup
page=Path(sys.argv[1]); soup=BeautifulSoup(page.read_text(),'html.parser')
assert len(soup.select('.pub-a-card'))==14
assert len(soup.select('.news-card'))==4
section=soup.find(id='-publications')
tables=[]
for sibling in section.next_siblings:
 if getattr(sibling,'name',None)=='h1':break
 if hasattr(sibling,'select'):tables.extend(sibling.select('table'))
assert [len(t.select('tbody tr')) for t in tables]==[12,12], '合作论文必须为中英文各一张12行表格'
for target in ['about-me','-news','-publications','paper-figure','paper-figure-close']:
 assert soup.find(id=target),target
for image in soup.select('.pub-a-card img'):
 src=image['src']
 if not src.startswith('https://'):assert (page.parent/src.lstrip('/')).exists(),src
assert not soup.find(string=lambda s:s and '{% include' in s)
print('PASS: 14论文卡片、4新闻卡片、双语合作表格各12行、关键锚点、本地图片、模板无残留')
