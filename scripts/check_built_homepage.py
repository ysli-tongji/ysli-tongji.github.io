"""Validate built pages against current public data; never derive biography totals."""
from pathlib import Path
import re,sys,yaml
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parent.parent

def check(page, data_root=ROOT/'_data'):
 def load(name):return yaml.safe_load((data_root/(name+'.yml')).read_text()) or []
 data={name:load(name) for name in ['publications','news','awards','patents','education','service','students']}
 ids=[]
 for category,records in data.items():
  for item in records:
   assert item.get('id'),f'{category}: missing id'
   ids.append(item['id'])
 assert len(ids)==len(set(ids)),'Duplicate record id'
 known=set(ids)
 for category in ['news','students']:
  for item in data[category]:
   for ref in item.get('related_ids' if category=='news' else 'achievement_refs',[]) or []:
    assert ref in known,f'{item["id"]}: unknown reference {ref}'
 dois=[p['doi'].lower().strip() for p in data['publications'] if p.get('doi')]
 assert len(dois)==len(set(dois)),'Duplicate DOI'
 numbers=[re.sub(r'\s+','',p['number']).upper() for p in data['patents']]
 assert len(numbers)==len(set(numbers)),'Duplicate patent number'
 for p in data['publications']:
  assert p.get('group') in ['primary','collaborative','chinese'],p['id']
  assert p.get('title_original') or p.get('citation_text'),p['id']+': missing title'
  if p['group']=='primary':
   required = ['doi','venue','authors','summary']
   required += ['accepted_date'] if p.get('status') == 'accepted' else ['issue_year','figure']
   for key in required:assert p.get(key),p['id']+': missing '+key
 for s in data['students']:
  assert s.get('status') in ['current','alumni'],s['id']
  if s.get('visible'):
   for key in ['name','degree','entry_year','mentoring_type','research']:assert s.get(key),s['id']+': missing '+key
 soup=BeautifulSoup(page.read_text(),'html.parser')
 def blocks(anchor):
  heading=soup.find(id=anchor);assert heading,anchor
  result=[]
  for el in heading.next_siblings:
   if getattr(el,'name',None)=='h1':break
   if getattr(el,'name',None):result.append(el)
  return result
 def tables(anchor):return [t for el in blocks(anchor) for t in el.select('table')]
 primary=[p for p in data['publications'] if p['group']=='primary']
 assert [c['id'] for c in soup.select('.pub-a-card')]==[p['id'] for p in primary]
 assert len(soup.select('.news-card'))==2*sum(bool(n.get('featured')) for n in data['news'])
 collab=[p for p in data['publications'] if p['group']=='collaborative']
 assert [len(t.select('tbody tr')) for t in tables('-publications')]==[len(collab)]*2,'Collaborative table rows differ from data'
 # Compare bilingual award/patent cell values directly to current data, not a frozen snapshot.
 for anchor,category,groups in [('-awards--honors','awards',[('science',['year','name','level','organization','role']),('competition',['year','name','level','role']),('honor',['year','name','organization'])]),('-patents','patents',[('international',['number','title','country','year','role']),('chinese',['number','title','year','role'])])]:
  expected=[]
  for group,fields in groups:
   records=list(reversed(sorted([x for x in data[category] if x['group']==group], key=lambda x:str(x['year']))))
   for lang in ['en','zh']:
    expected.append([[str(x[f][lang] if isinstance(x[f],dict) else x[f]) for f in fields] for x in records])
  actual=[[[c.get_text(' ',strip=True) for c in row.select('td')] for row in t.select('tbody tr')] for t in tables(anchor)]
  def normalized(rows):
   return [[[re.sub(r'\s+', ' ', str(c)).translate(str.maketrans({'“':'\"','”':'\"','‘':"'",'’':"'"})).strip() for c in row] for row in table] for table in rows]
  assert normalized(actual)==normalized(expected),category+': table content differs from data'
 for category,anchor in [('education','-education'),('service','-professional-service')]:
  divs=[el for el in blocks(anchor) if el.name=='div']
  assert len(divs)==2,anchor
  for div in divs:assert len(div.select('ul > li'))>=len(data[category]),anchor+': missing entries'
 visible=[s for s in data['students'] if s.get('visible') is True]
 assert len(soup.select('.student-card'))==len(visible)
 assert bool(soup.find(id='students'))==bool(visible)
 assert bool(soup.select_one('a[href="/#students"]'))==bool(visible)
 for target in ['about-me','-news','-publications','paper-figure','paper-figure-close']:assert soup.find(id=target),target
 for image in soup.select('.pub-a-card img,.student-card img'):
  src=image['src']
  if not src.startswith(('https://','http://')):assert (page.parent/src.lstrip('/')).exists(),src
 assert not soup.find(string=lambda s:s and '{% include' in s),'Unrendered template'
 assert not soup.find(id='-media-coverage')
 links=soup.select('.greedy-nav a')
 assert len([a for a in links if a.get('href','').endswith('#about-me')])==1,'Duplicate homepage navigation'
 print('PASS: counts and table contents match current data; IDs, DOI, patent numbers, references, sections and images checked')
if __name__=='__main__':check(Path(sys.argv[1]))
