from pathlib import Path
from docx import Document
from docx.text.paragraph import Paragraph
from docx.table import Table
import json
from PIL import Image,ImageDraw
b=Path.cwd(); out=b/'home-analysis'; ds=json.loads((out/'documents.json').read_text(encoding='utf8'))
for i,d in enumerate(ds):
 if d['type']=='docx':
  doc=Document(b/'Home_MR/Home_MR'/d['path']); a=[]
  for e in doc.element.body:
   if e.tag.endswith('}p'):a.append(Paragraph(e,doc).text)
   elif e.tag.endswith('}tbl'):a.extend(' | '.join(c.text for c in r.cells) for r in Table(e,doc).rows)
  d['text']='\n'.join(a)
 if d['type']=='pdf' and i!=8:
  sheet=Image.new('RGB',(1600,((len(d['renders'])+3)//4)*520),'white'); dr=ImageDraw.Draw(sheet)
  for j,r in enumerate(d['renders']):
   im=Image.open(b/'sites/home-atlas/dist'/r).convert('RGB'); im.thumbnail((395,485)); x=j%4*400;y=j//4*520;sheet.paste(im,(x,y));dr.text((x,y+490),r,fill='black')
  sheet.save(out/f'doc-contact-{i+1}.jpg')
(out/'documents-clean.json').write_text(json.dumps(ds,ensure_ascii=False,indent=2),encoding='utf8')
for i,d in enumerate(ds):
 if d['type']!='pdf':(out/f'doc-{i+1}.txt').write_text(d['text'],encoding='utf8')
print([(i+1,d['path'],len(d.get('text',''))) for i,d in enumerate(ds)])
