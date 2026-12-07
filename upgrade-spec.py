from pathlib import Path
import json,shutil
p=Path(__file__).parent;d=p/'dist';f=d/'data/project.json';j=json.loads(f.read_text(encoding='utf8'));j['revision']=2
j['designSpecification']={'source':'Corrected master report v2 supplied 16 October 2026','slabHeight':2.85,'ceilingDrop':.13,'finishedHeight':2.72,'fixtureSchedule':{'DL-1':23,'DL-2':7,'DL-3':4,'DL-4W':5,'DL-K':5,'LED panel':1,'WL-1':6,'WL-2':3,'ST-1':3,'EXT-1':2,'Entrance':1},'listedFixtureTotal':60,'claimedFixtureTotal':65,'stripLengths':{'CCT':55,'Warm':27,'4000K':3,'RGB':16},'note':'Report fixture rows sum to 60, not 65. Positions are editable design proposals. Driver and dimmer compatibility is not established by the report.'}
for r in j['rooms']:
 r['ceiling']={'type':'island' if r['id'] in ['living','studio'] else 'tray' if r['id'] in ['bed-small','bed-large'] else 'flat','drop':.13,'inset':.15,'trayWidth':.4}
 if r['kind'] in ['void','common','balcony']:r['ceiling']['type']='none'
j['fixtures']=[]
distribution={'living':{'DL-1':8,'DL-2':2,'WL-1':2},'studio':{'DL-1':4,'DL-2':3,'WL-2':2},'master':{'DL-1':5,'DL-2':2,'WL-1':2},'bed-small':{'DL-1':3,'WL-1':1},'bed-large':{'DL-1':3,'WL-1':1},'hall':{'DL-3':4,'ST-1':3,'Entrance':1},'kitchen':{'DL-K':5,'LED panel':1},'bath':{'DL-4W':3},'wc':{'DL-4W':2},'balcony':{'EXT-1':2},'stairs':{'WL-2':1}}
def inside(x,z,poly):
 c=False
 for i,a in enumerate(poly):
  b=poly[(i+1)%len(poly)]
  if (a[1]>z)!=(b[1]>z) and x<(b[0]-a[0])*(z-a[1])/(b[1]-a[1])+a[0]:c=not c
 return c
for rid,types in distribution.items():
 r=next(r for r in j['rooms'] if r['id']==rid);xs=[v[0] for v in r['polygon']];zs=[v[1] for v in r['polygon']];n=sum(types.values());cols=max(1,round((n*(max(xs)-min(xs))/(max(zs)-min(zs)))**.5));rows=(n+cols-1)//cols;points=[]
 for row in range(rows):
  for col in range(cols):
   x=min(xs)+(max(xs)-min(xs))*(col+.5)/cols;z=min(zs)+(max(zs)-min(zs))*(row+.5)/rows
   if inside(x,z,r['polygon']):points.append((x,z))
 for typ,count in types.items():
  for _ in range(count):
   index=len([q for q in j['fixtures'] if q['room']==rid]);x,z=points[index%len(points)];j['fixtures'].append({'id':'fixture-'+str(len(j['fixtures'])+1),'room':rid,'type':typ,'x':round(x,3),'z':round(z,3),'cct':4000 if rid=='kitchen' else 3000,'intensity':1,'mount':'wall' if typ.startswith(('WL','ST')) else 'ceiling','y':.35 if typ=='ST-1' else 1.8,'confidence':'Proposed placement; verify against reflected ceiling plan and furniture'})
f.write_text(json.dumps(j,ensure_ascii=False),encoding='utf8')
src=Path('C:/Users/Mohammed Ragab/.codex/attachments/b74c4b43-d7e9-42e3-94cf-ba0b88b35a28/Pasted text.txt');text=src.read_text(encoding='utf8');shutil.copy2(src,d/'sources/corrected-report-v2.txt')
shutil.copy2(Path('C:/Users/MOHAMM~1/AppData/Local/Temp/codex-clipboard-77b9ea58-944b-406e-9499-70b11c2574ee.png'),d/'assets/latest-floor-plan.png')
f=d/'data/sources.json';sources=json.loads(f.read_text(encoding='utf8'));sources=[s for s in sources if s['id']!='corrected-report-v2'];sources.append({'id':'corrected-report-v2','name':'Corrected master report v2 · supplied 16 October 2026','type':'txt','text':text,'url':'sources/corrected-report-v2.txt'});f.write_text(json.dumps(sources,ensure_ascii=False),encoding='utf8')
print('Added revision 2, ceiling parameters, 60 proposed fixture placements, latest plan and report.')
