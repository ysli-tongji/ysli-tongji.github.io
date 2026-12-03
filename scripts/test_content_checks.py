"""Check normal additions and accidental missing rendering without changing real data."""
from pathlib import Path
import copy,shutil,tempfile,sys
import yaml
from bs4 import BeautifulSoup
from check_built_homepage import check,ROOT
page=Path(sys.argv[1])
with tempfile.TemporaryDirectory() as folder:
 data=Path(folder)/'data';shutil.copytree(ROOT/'_data',data)
 records=yaml.safe_load((data/'publications.yml').read_text());new=copy.deepcopy(next(x for x in records if x['group']=='primary'));new['id']='qa-extra-paper';new['doi']='10.0000/qa-only';records.append(new);(data/'publications.yml').write_text(yaml.safe_dump(records,allow_unicode=True))
 # Use same image root, but a distinct temporary HTML file.
 out=page.parent/'qa-addition-check.html'
 try:
  b=BeautifulSoup(page.read_text(),'html.parser');card=copy.copy(b.select('.pub-a-card')[-1]);card['id']=new['id'];b.select_one('.pub-a-list').append(card);out.write_text(str(b));check(out,data)
  try:check(page,data)
  except AssertionError:pass
  else:raise AssertionError('Missing new paper was not detected')
  records[-1]['id']=records[0]['id'];(data/'publications.yml').write_text(yaml.safe_dump(records))
  try:check(out,data)
  except AssertionError:pass
  else:raise AssertionError('Duplicate ID was not detected')
 finally:out.unlink(missing_ok=True)
print('PASS: normal paper addition accepted; missing rendering and duplicate ID rejected')
