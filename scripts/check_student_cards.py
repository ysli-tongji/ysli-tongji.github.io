"""Cloud-only smoke test: synthetic records never enter the review artifact."""
import json, subprocess, tempfile
from pathlib import Path
from bs4 import BeautifulSoup
source=Path('_data/students.yml'); original=source.read_bytes()
fixtures=[]
for i,status in enumerate(['current','alumni']):
 fixtures.append({'id':'qa-student-'+str(i),'name':{'zh':'测试样例'+str(i),'en':'QA fixture '+str(i)},'status':status,'degree':'master','entry_year':'2024','graduation_year':'2026' if status=='alumni' else None,'mentoring_type':'co_supervised','research':{'zh':'仅供自动检查','en':'Automated checks only'},'achievement_refs':['publication-hyperspectral'],'visible':True,'links':[{'label':'Example','url':'https://example.com'}]})
fixtures.append(dict(fixtures[0],id='qa-hidden',visible=False))
try:
 source.write_text(json.dumps(fixtures,ensure_ascii=False))
 with tempfile.TemporaryDirectory() as destination:
  subprocess.run(['bundle','exec','jekyll','build','--destination',destination],check=True)
  b=BeautifulSoup((Path(destination)/'index.html').read_text(),'html.parser')
  assert len(b.select('.student-card'))==2
  assert not b.find(id='qa-hidden')
  assert b.find(id='students') and b.select_one('a[href="/#students"]')
  assert len(b.select('.student-card__initial'))==2
  assert b.find(id='qa-student-0').select_one('.student-card__achievements a')['href'].startswith('https://doi.org/')
  assert 'QA fixture' in b.get_text()
finally:source.write_bytes(original)
print('PASS: current/alumni, hidden record, bilingual text, name placeholder and achievement link')
