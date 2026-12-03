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

# Migration regression: compare all award/patent cells with accepted preview.
import json
actual=[]
for target in ['-awards--honors','-patents']:
 for el in soup.find(id=target).next_siblings:
  if getattr(el,'name',None)=='h1':break
  if hasattr(el,'select'):
   for table in el.select('table'):
    actual.append([[c.get_text(' ',strip=True) for c in row.select('th,td')] for row in table.select('tr')])
expected=json.loads(Path(__file__).with_name('awards-patents-baseline.json').read_text())
assert actual==expected,'Award/patent migration altered visible table content'
print('PASS: all bilingual award/patent table cells match accepted preview')

import re
expected=json.loads(Path(__file__).with_name('profile-sections-baseline.json').read_text())
for anchor,blocks in expected.items():
 actual=[]
 for el in soup.find(id=anchor).next_siblings:
  if getattr(el,'name',None)=='h1':break
  if getattr(el,'name',None)=='div':actual.append(re.sub(r'\s+',' ',str(el)).strip())
 assert actual==blocks,anchor+' section markup changed'
print('PASS: education/service bilingual content, nesting and emphasis unchanged')

assert not soup.find(id="students"), "Empty student dataset must not show a section"
assert not soup.select_one('a[href="/#students"]'), "Empty student dataset must not show navigation"

assert not soup.find(id="-media-coverage"), "Media section should be removed"
