from pathlib import Path
import json,re,shutil
from PIL import Image
B=Path(__file__).resolve().parents[2]; A=B/'home-analysis'; D=Path(__file__).parent/'dist'; (D/'data').mkdir(exist_ok=True); (D/'sources').mkdir(exist_ok=True)
def read(n):return json.loads((A/n).read_text(encoding='utf8'))
photos=read('photos.json'); findings=read('photo-findings.json'); documents=read('documents-clean.json')
for p in photos:
 n=int(p['id'].split('-')[1]);p['category']='existing_home_photography'
 for c in findings['classifications']:
  if any(lo<=n<=hi for lo,hi in c['ranges']):p['category']=c['type']
 p['date']=(re.search(r'2026-\d\d-\d\d',p['path']) or ['Undated'])[0]
 p['features']=[f['name'] for r in findings['rooms'] for f in r['features'] if n in f['ids']]
sources=[]
for i,doc in enumerate(documents):
 ext=Path(doc['path']).suffix; dest=f'sources/document-{i+1:02}{ext}'
 shutil.copyfile(B/'Home_MR/Home_MR'/doc['path'],D/dest)
 r={**doc,'id':f'doc-{i+1:02}','url':dest,'name':doc['path']}
 if r.get('renders'):
  imgs=[]
  for f in r['renders']:
   name=f.replace('.png','.jpg')
   if (D/f).exists():
    img=Image.open(D/f).convert('RGB');img.save(D/name,quality=88)
   imgs.append(name)
  r['renders']=imgs
 sources.append(r)
for p in sorted((B/'chat-extractions').glob('0*.txt')):
 txt=p.read_text(encoding='utf8');name='sources/'+p.name;shutil.copyfile(p,D/name)
 sources.append(dict(id=p.stem,name=p.stem+' · shared conversation',type='chat',text=txt,url=name))
def poly(pts):return [[round((x-130)/70.7,3),round((y-230)/70.7,3)] for x,y in pts]
rooms=[]
def room(id,name,ar,area,dims,page,pts,kind='room',photoRoom=None,level=.25):
 r=dict(id=id,name=name,arabic=ar,sourceArea=area,sourceDimensions=dims,sourcePage=page,polygon=poly(pts),height=2.85,level=level,kind=kind,photoRoom=photoRoom or ar,wallColor='#e5dece',floorColor='#c5b18d',proposedWall='#f3efe6',proposedFloor='#b08d57',notes='',openings=[],proposals=[])
 rooms.append(r);return r
living=room('living','Reception','ريسيبشن',26.16,[6.226,4.415],27,[(270,245),(709,245),(709,459),(699,459),(699,471),(709,471),(709,558),(541,558),(541,550),(441,550),(441,545),(270,545)],level=0)
study=room('studio','RagabVerse studio','مكتب',14.71,[4.46,3.411],29,[(170,559),(250,559),(250,570),(280,570),(280,559),(435,559),(435,575),(465,575),(465,800),(326,800),(326,790),(305,790),(305,800),(167,800),(145,775),(145,588)],level=0)
b1=room('bed-small','Bedroom · 9.95 m²','غرفة نوم صغيرة',9.95,[3.366,2.998],26,[(732,250),(968,250),(968,462),(732,462)],photoRoom='غرفة رقم اتنين')
b2=room('bed-large','Bedroom · 13.22 m²','غرفة نوم كبيرة',13.22,[4.228,3.197],21,[(1138,245),(1433,245),(1433,462),(1180,462),(1180,445),(1138,445)],photoRoom='غرفة نوم واحد')
master=room('master','Main bedroom','غرفة النوم الرئيسية',13.77,[3.289,4.332],20,[(1345,483),(1560,483),(1577,777),(1558,788),(1345,788)])
hall=room('hall','Hallway','الممر',10.65,[8.20,1.612],23,[(710,480),(1560,480),(1560,535),(1330,535),(1330,588),(1190,588),(1190,558),(710,558)])
kitchen=room('kitchen','Kitchen','مطبخ',6.76,[3.331,2.125],25,[(940,580),(1170,580),(1170,715),(940,722)])
bath=room('bath','Main bathroom','الحمام الرئيسي',5.20,[2.004,2.60],22,[(1187,607),(1320,607),(1320,788),(1187,788)])
wc=room('wc','Guest bathroom','الحمام الصغير',1.92,[.90,2.13],24,[(872,580),(920,580),(920,722),(872,722)])
balcony=room('balcony','Balcony','بلكونة',6.22,[1.556,4.216],28,[(163,244),(253,244),(253,544),(167,544),(167,527),(142,500),(142,293),(163,272)],kind='balcony',level=0)
stairs=room('stairs','Shared stairwell','السلم و الباب',15.73,[5.059,3.139],30,[(484,580),(852,580),(852,800),(484,800)],kind='common',level=0)
shaft1=room('shaft-1','Light well 01','منور ١',5.93,[1.864,3.18],11,[(986,245),(1118,245),(1118,462),(986,462)],kind='void')
shaft2=room('shaft-2','Light well 02','منور ٢',5.17,[1.642,3.158],15,[(1455,245),(1567,245),(1567,462),(1455,462)],kind='void')
shaft3=room('shaft-3','Service light well','منور الخدمات',3.68,[4.339,.89],16,[(870,739),(1170,732),(1170,790),(870,790)],kind='void')
def opening(r,edge,offset,width,typ='door',sill=0,height=2.04):r['openings'].append(dict(id=r['id']+'-o'+str(len(r['openings'])+1),edge=edge,offset=offset,width=width,type=typ,sill=sill,height=height,confidence='width from plan; position traced; vertical dimensions provisional'))
opening(living,11,1.1,1.93,'sliding');opening(living,8,.2,1.7,'sliding');opening(living,6,2.4,.8);opening(living,5,0,1.19,'passage')
opening(study,14,.2,2,'window',.8,1.2);opening(study,0,.08,.807,'window',.9,1.2);opening(study,4,.1,1.7,'sliding')
opening(b1,1,.35,.8,'window',1.1,1.2);opening(b1,2,.05,.8)
opening(b2,1,1.0,1.2,'window',.9,1.5);opening(b2,5,.3,.8,'window',1.3,1.2);opening(b2,2,2.1,.8)
opening(master,0,.1,.8);opening(master,0,1.95,.8,'window',1.1,1.2);opening(master,3,.25,.8,'window',1.1,1.2)
opening(kitchen,0,.1,.7);opening(kitchen,2,1.3,.8,'window',1.1,1.2)
opening(bath,0,.7,.8);opening(bath,3,.1,.6,'window',1.4,.8)
opening(wc,0,.02,.6);opening(wc,2,.02,.6,'window',1.2,1.2)
# Hall boundaries are perforated opposite the adjoining rooms; secondary traces are approximations.
for edge,offset,width,typ in [(0,2.6,.8,'door'),(0,4.4,.8,'window'),(0,6.5,.8,'door'),(2,.0,.8,'door'),(3,.1,.8,'door'),(6,3.4,.7,'door'),(6,4.5,.6,'door'),(7,0,1.1,'passage')]:
 opening(hall,edge,offset,width,typ,1.1 if typ=='window' else 0,1.2 if typ=='window' else 2.04)
opening(balcony,1,1.1,1.93,'sliding');opening(balcony,2,.05,.807,'window',.9,1.2);opening(stairs,0,.1,.8)
for r in rooms:
 if r['kind']=='void':r['floorColor']='#9da8a0';r['proposedFloor']='#bdc7b9'
 if r['id'] in ['living','studio','hall','balcony']:r['proposedFloor']='#d5c4a6'
 if r['id'] in ['kitchen','bath','wc']:r['proposedFloor']='#c7b8a1';r['wallColor']='#e7ded5'
 if r['id']=='bed-small':r['wallColor']='#e3b5c5'
 if r['id']=='bed-large':r['wallColor']='#bb9bc4'
 if r['id']=='stairs':r['floorColor']='#94908a'
props={
 'living':['Restore the existing floor after inspection.','Warm off-white walls, oak TV joinery and matte black details.','Lounge and dining zones are editable design proposals.','September photos show boarded ceiling; its exact drop is not measured.'],
 'studio':['Preserve the chamfered envelope and both windows.','180 × 80 cm oak desk; charcoal recording background.','Separate ambient, task and video lighting; subtle RGB accents.','CAT6 ×2 and an accessible media conduit are proposed.'],
 'master':['Warm oak floor finish, upholstered bed and storage.','Layered curtains and warm indirect lighting.','Keep both plan windows and access clear.'],
 'bed-small':['Neutral paint over pink finish; compact bed and desk.','Room-to-photo association is provisional; verify against plan.'],
 'bed-large':['Neutral paint over purple finish; bed, desk and wardrobe.','Room-to-photo association is provisional; verify against plan.'],
 'kitchen':['L-shaped oak cabinetry is a proposal.','Keep window and visible service access.','Sink, cooker and cabinet locations need site verification.'],
 'bath':['Retain the plan bathtub arrangement in this model.','Floating vanity and glazing are design options.','Other supplied renders replace the bath; variant not adopted.'],
 'wc':['Compact basin and toilet within 90 cm plan envelope.','Pale tile, timber vanity and accessible service routes.'],
 'hall':['Preserve circulation and the reception level transition.','Warm linear lighting and repaired floor finish.'],
 'balcony':['Restore existing finish and railing.','Compact planting and seating are optional.'],
 'stairs':['Common building space, not included in apartment fit-out.','Stair flights are schematic; rise and run not surveyed.']}
for r in rooms:r['proposals']=props.get(r['id'],['Ventilation void; keep unobstructed.'])
objects=[]
def obj(roomid,kind,x,z,w,d,h=.8,rot=0,name=None,mode='proposed',color=None):
 r=next(r for r in rooms if r['id']==roomid); px=min(v[0] for v in r['polygon'])+x;pz=min(v[1] for v in r['polygon'])+z
 objects.append(dict(id='obj-'+str(len(objects)+1),room=roomid,kind=kind,name=name or kind.title(),x=round(px,3),z=round(pz,3),width=w,depth=d,height=h,rotation=rot,mode=mode,color=color or '#b69a73'))
obj('living','sofa',1.4,3.0,2.7,.95,.85);obj('living','sofa',.6,2.15,.95,1.8,.85,name='Chaise')
obj('living','table',1.9,2.1,1.15,.65,.42,name='Coffee table');obj('living','tv',2.0,.25,2.1,.35,1.6)
obj('living','dining',4.6,2.2,1.5,.85,.75);obj('living','rug',1.6,2.6,2.7,1.9,.02,color='#c6bbaa')
obj('studio','desk',2.4,2.15,1.8,.8,.75);obj('studio','chair',2.4,2.75,.6,.6,1.05)
obj('studio','cabinet',3.95,1.7,.45,2.0,2.2,color='#4a4947');obj('studio','shelf',2.4,3.08,1.7,.25,1.9)
obj('studio','rug',2.2,2.1,2.4,1.7,.02,color='#817d75');obj('studio','tripod',1.7,.7,.45,.45,1.55)
for rid,w,d in [('master',1.6,2),('bed-large',1.4,2),('bed-small',1.0,2)]:
 obj(rid,'bed',1.3,1.6,w,d,.6);obj(rid,'wardrobe',2.55,1.5,.6,1.7,2.4);obj(rid,'desk',1.3,.4,1.1,.5,.75)
obj('kitchen','cabinet',1.65,1.65,2.8,.55,.85);obj('kitchen','cabinet',2.95,.9,.5,.9,.85);obj('kitchen','fridge',2.9,.35,.6,.6,1.85)
obj('kitchen','sink',1.25,1.64,.55,.42,.9,mode='both');obj('kitchen','hob',2.3,1.65,.55,.45,.9)
obj('bath','bath',1.32,1.7,.7,1.7,.55,mode='both');obj('bath','toilet',.4,2.05,.42,.65,.75,mode='both');obj('bath','sink',.4,.65,.55,.45,.85,mode='both')
obj('wc','toilet',.34,1.65,.4,.6,.75,mode='both');obj('wc','sink',.48,.65,.3,.3,.8,mode='both')
obj('balcony','plant',.55,.6,.4,.4,.8);obj('balcony','chair',.6,2.8,.5,.5,.8)
for rid in ['living','master','studio']:obj(rid,'ac',1.0,.16,.85,.2,2.5)
devices=[]
for r in rooms:
 if r['kind']!='room':continue
 x=sum(p[0] for p in r['polygon'])/len(r['polygon']);z=sum(p[1] for p in r['polygon'])/len(r['polygon'])
 for typ,suffix in [('light','ceiling'),('sensor','temperature')]:
  id=r['id']+'-'+suffix;devices.append(dict(id=id,name=r['name']+' '+suffix,room=r['id'],kind=typ,x=round(x,2),z=round(z,2),entity=f'{typ}.{r["id"].replace("-","_")}_{suffix}',stateTopic='ragab/home/'+r['id']+'/'+suffix+'/state',commandTopic='ragab/home/'+r['id']+'/'+suffix+'/set' if typ=='light' else '',unit='°C' if typ=='sensor' else '',onPayload='ON',offPayload='OFF'))
living['polygon']=poly([(270,245),(709,245),(709,459),(699,459),(699,471),(709,471),(709,558),(270,558)])
living['openings']=[]
opening(living,7,.54,1.93,'sliding');opening(living,6,4.05,1.7,'sliding');opening(living,6,2.40,.8);opening(living,5,0,1.19,'passage')
hall['polygon']=poly([(710,480),(1330,480),(1330,588),(1190,588),(1190,558),(710,558)])
hall['openings']=[]
for edge,offset,width,typ in [(0,2.85,.8,'door'),(0,4.32,.8,'window'),(0,7.3,.8,'door'),(1,.04,.8,'door'),(2,.1,.8,'door'),(4,2.74,.7,'door'),(4,3.87,.6,'door'),(5,0,1.1,'passage')]:
 opening(hall,edge,offset,width,typ,1.1 if typ=='window' else 0,1.2 if typ=='window' else 2.04)
master['openings']=[o for o in master['openings'] if o['type']=='window'];opening(master,4,3.45,.8)
for r in rooms:r['wallThickness']=.15
# Follow furniture sizes documented in the room reports; positions remain proposals.
for o in objects:
 if o['room']=='master' and o['kind']=='bed':o['width']=1.8
 if o['room']=='living' and o['kind']=='dining':o['width']=1.6;o['depth']=.9
project=dict(schemaVersion=1,name='Ragab Home Atlas',height=2.85,rooms=rooms,objects=objects,devices=devices,notes='Plan-based reconstruction. Heights follow the user’s 285 cm instruction. Corner locations are traced, vertical openings and level changes provisional. Furniture is proposed.',integration={'provider':'demo','url':'','username':''})
for name,data in [('project',project),('photos',photos),('sources',sources),('photo-findings',findings),('chat-findings',read('chat-findings.json')),('document-findings',read('document-findings.json')),('inventory',read('files.json'))]:
 (D/'data'/f'{name}.json').write_text(json.dumps(data,ensure_ascii=False,default=str),encoding='utf8')
for img in (D/'assets').glob('plan-*.png'):
 # Only remove generated PNG duplicates after their JPEG representation exists.
 if img.with_suffix('.jpg').exists():img.unlink()
(Path(__file__).parent/'.openai/hosting.json').write_text(json.dumps({'project_id':'appgprj_6ad0879248748191a71252b3a21526fe','static':{'directory':'dist'}},indent=2))
print('Prepared',len(rooms),'rooms',len(objects),'objects',len(photos),'images',len(sources),'sources')
