from pathlib import Path
import json, hashlib, zipfile, re
from PIL import Image, ImageOps, ImageDraw
import pypdfium2 as pdfium
from pypdf import PdfReader
from docx import Document
import openpyxl
base=Path('C:/Users/Mohammed Ragab/Documents/HOME')
root=base/'Home_MR/Home_MR'
out=base/'home-analysis'; out.mkdir(exist_ok=True)
assets=base/'sites/home-atlas/dist/assets'; assets.mkdir(parents=True,exist_ok=True)
files=[]; photos=[]; docs=[]
for n,p in enumerate(sorted(root.rglob('*'))):
 if not p.is_file(): continue
 rel=str(p.relative_to(root)); ext=p.suffix.lower(); digest=hashlib.sha256(p.read_bytes()).hexdigest()
 item=dict(path=rel,bytes=p.stat().st_size,sha256=digest); files.append(item)
 if ext in ['.jpeg','.jpg','.png']:
  id=f'photo-{len(photos)+1:03}'
  im=ImageOps.exif_transpose(Image.open(p)).convert('RGB'); size=im.size
  im.thumbnail((1600,1600)); im.save(assets/(id+'.jpg'),quality=86)
  th=im.copy(); th.thumbnail((450,450)); th.save(assets/(id+'-thumb.jpg'),quality=80)
  photos.append(dict(id=id,path=rel,room=p.parent.name,size=size,sha256=digest,url='assets/'+id+'.jpg',thumb='assets/'+id+'-thumb.jpg'))
 elif ext=='.pdf':
  reader=PdfReader(p); pages=[]; pdf=pdfium.PdfDocument(str(p))
  for i,page in enumerate(reader.pages):
   text=page.extract_text() or ''; pages.append(text)
   im=pdf[i].render(scale=2).to_pil(); name=f'plan-{len(docs)+1:02}-{i+1}.png'; im.save(assets/name)
  docs.append(dict(path=rel,type='pdf',pages=len(pages),text='\n\n'.join(pages),renders=[f'assets/plan-{len(docs)+1:02}-{i+1}.png' for i in range(len(pages))]))
 elif ext=='.docx':
  doc=Document(p); content=[]
  for el in doc.element.body:
   if el.tag.endswith('}p'): content.append(''.join(el.itertext()))
   elif el.tag.endswith('}tbl'):
    from docx.table import Table
    content.extend(' | '.join(c.text for c in row.cells) for row in Table(el,doc).rows)
  docs.append(dict(path=rel,type='docx',text='\n'.join(content)))
 elif ext=='.xlsx':
  wb=openpyxl.load_workbook(p,data_only=True)
  docs.append(dict(path=rel,type='xlsx',sheets={s.title:list(s.values) for s in wb},text='\n'.join(s.title+'\n'+'\n'.join(' | '.join(str(v or '') for v in row) for row in s.values) for s in wb)))
 elif ext=='.zip':
  with zipfile.ZipFile(p) as z: item['entries']=[dict(name=x.filename,size=x.file_size) for x in z.infolist()]
for name,data in [('files',files),('photos',photos),('documents',docs)]: (out/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2,default=str),encoding='utf-8')
with zipfile.ZipFile(base/'Home_MR.zip') as z: (out/'outer-zip.json').write_text(json.dumps([dict(name=x.filename,size=x.file_size) for x in z.infolist()],ensure_ascii=False,indent=2),encoding='utf-8')
for i in range(0,len(photos),20):
 subset=photos[i:i+20]; sheet=Image.new('RGB',(1500,5*250),'#f4f1ea'); draw=ImageDraw.Draw(sheet)
 for j,r in enumerate(subset):
  im=Image.open(assets/(r['id']+'.jpg')); im.thumbnail((290,210)); x=(j%5)*300;y=(j//5)*250
  sheet.paste(im,(x+(300-im.width)//2,y));draw.text((x+10,y+213),r['id'],fill='black')
 sheet.save(out/f'contact-{i//20+1:02}.jpg',quality=88)
print(json.dumps({'files':len(files),'photos':len(photos),'documents':[{k:v for k,v in d.items() if k not in ['text','sheets']} for d in docs]},ensure_ascii=False))
