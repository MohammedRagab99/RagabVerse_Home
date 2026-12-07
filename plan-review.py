from pathlib import Path
from PIL import Image,ImageDraw
import zipfile,hashlib,json
b=Path('C:/Users/Mohammed Ragab/Documents/HOME');a=b/'sites/home-atlas/dist/assets';o=b/'home-analysis'
for start in range(1,31,6):
 sheet=Image.new('RGB',(1680,1800),'white');d=ImageDraw.Draw(sheet)
 for j,i in enumerate(range(start,min(start+6,31))):
  im=Image.open(a/f'plan-09-{i}.png');im.thumbnail((830,550));x=j%2*840;y=j//2*600;sheet.paste(im,(x,y));d.text((x+20,y+560),f'PAGE {i}',fill='black')
 sheet.save(o/f'plan-contact-{start:02}.jpg',quality=92)
files=json.loads((o/'files.json').read_text(encoding='utf8')); known={r['sha256'] for r in files};summary=[]
for zpath in [b/'Home_MR.zip',b/'Home_MR/Home_MR/منزل.zip']:
 with zipfile.ZipFile(zpath) as z:
  unknown=[]
  for entry in z.infolist():
   if entry.is_dir():continue
   digest=hashlib.sha256(z.read(entry)).hexdigest()
   if digest not in known:unknown.append({'name':entry.filename,'bytes':entry.file_size,'sha256':digest})
  summary.append({'archive':zpath.name,'entries':len(z.infolist()),'not_in_folder':unknown})
(o/'zip-comparison.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps(summary,ensure_ascii=True)[:5000])
