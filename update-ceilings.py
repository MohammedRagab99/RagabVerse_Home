from pathlib import Path
import json, shutil, math
root=Path(__file__).parent; dist=root/'dist'
f=dist/'data/project.json'; p=json.loads(f.read_text(encoding='utf-8-sig'))
p['revision']=5
for r in p['rooms']:
 rid=r['id']; typ='island' if rid in ['living','studio'] else 'tray' if rid in ['bed-small','bed-large'] else 'none' if rid in ['balcony','stairs'] else 'flat'
 r['ceiling']={'type':typ,'drop':0 if typ=='none' else .13,'inset':.15,'trayWidth':.4,'lip':.045,'recess':.09,'shadowGap':.01,'curtainPocket':.2 if typ=='island' else .18 if rid in ['master','bed-small','bed-large'] else 0,'boardThickness':.0125,'board':'Knauf MR Green' if rid in ['kitchen','bath','wc'] else 'Knauf Standard White' if typ!='none' else 'None','cornice':.15 if typ=='island' else 0,'cct':2700,'source':'ceiling-guide-v1','note':'Ceiling follows the confirmed plan outline. Report rectangle dimensions are reference values, not surveyed geometry.'}
 r['ceiling']['curtainEdge']=next((o['edge'] for o in r['openings'] if o['type'] in ['window','sliding']),-1)
 if rid in ['kitchen','bath','wc']:r['ceiling']['exhaustM3h']=100 if rid=='wc' else 150
distribution={'master':{'DL-1':3,'DL-2':1},'bed-small':{'DL-1':4},'bed-large':{'DL-1':4},'hall':{'DL-3':4,'DL-2':1,'ST-1':3},'kitchen':{'DL-K':5,'LED panel':1},'bath':{'DL-4W':3,'WL-2':2},'wc':{'DL-4W':2,'WL-2':1},'balcony':{'EXT-1':2},'stairs':{'DL-3':2}}
p['fixtures']=[q for q in p['fixtures'] if q['room'] not in distribution]
for rid,types in distribution.items():
 r=next(q for q in p['rooms'] if q['id']==rid); xs,zs=zip(*r['polygon']); x0,x1,z0,z1=min(xs),max(xs),min(zs),max(zs)
 n=sum(v for t,v in types.items() if not t.startswith(('WL','ST'))); i=0; wi=0
 for typ,count in types.items():
  for k in range(count):
   wall=typ.startswith(('WL','ST'))
   if wall:
    # Select a solid edge interval rather than mounting a sconce over a doorway.
    candidates=[]
    for ei,a in enumerate(r['polygon']):
     b=r['polygon'][(ei+1)%len(r['polygon'])]; length=math.dist(a,b)
     for t in [.25,.5,.75]:
      at=t*length
      if length>.6 and not any(o['edge']==ei and o['offset']-.15<at<o['offset']+o['width']+.15 for o in r['openings']):
       dx,dz=(b[0]-a[0])/length,(b[1]-a[1])/length
       candidates.append((a[0]+dx*at-dz*.09,a[1]+dz*at+dx*.09,math.atan2(-dz,dx)))
    x,z,rotation=candidates[wi%len(candidates)];wi+=1
   elif r['ceiling']['type']=='tray':
    x,z=[((x0+x1)/2,z0+.2),(x1-.2,(z0+z1)/2),((x0+x1)/2,z1-.2),(x0+.2,(z0+z1)/2)][i];i+=1
   elif rid=='hall':x=x0+(x1-x0)*(i+.5)/n;z=z0+.65;i+=1
   else:
    cols=max(1,round(math.sqrt(n*(x1-x0)/(z1-z0)))); rows=math.ceil(n/cols)
    x=x0+(x1-x0)*((i%cols)+.5)/cols;z=z0+(z1-z0)*(i//cols+.5)/rows;i+=1
   p['fixtures'].append({'id':f'ceiling-v5-{rid}-{typ}-{k}','room':rid,'type':typ,'x':round(x,3),'z':round(z,3),'cct':4000 if rid=='kitchen' else 3000,'mount':'wall' if wall else 'ceiling','y':.35 if typ=='ST-1' else 1.8,'rotation':rotation if wall else 0,'intensity':1,'confidence':'Editable proposed placement. Stair count uses 2 of the source range 2–3.','source':'ceiling-guide-v1'})
schedule={}
for q in p['fixtures']:schedule[q['type']]=schedule.get(q['type'],0)+1
p['designSpecification'].update({'source':'Ceiling guide v1; living/studio fixture counts retained from corrected report v2','fixtureSchedule':schedule,'listedFixtureTotal':len(p['fixtures']),'claimedFixtureTotal':None,'stripLengths':{'Floating island reference':33.82,'Bedroom trays including reserve':25.3,'Master shadow gap reference':15},'note':'59 fixtures: latest explicit room counts; living/studio counts retained from earlier report. Stair count is 2 of the stated 2–3. Strip lengths are source estimates, not measured from the traced model. Cellar excluded because it is absent from the confirmed plan. Source summary double-counts cellar; its total area is not adopted.'})
f.write_text(json.dumps(p,ensure_ascii=False),encoding='utf8')
src=Path('C:/Users/Mohammed Ragab/.codex/attachments/8001499f-f9c7-41ff-8bff-31265ce985e9/Pasted text.txt')
shutil.copy2(src,dist/'sources/ceiling-guide-v1.txt');f=dist/'data/sources.json';s=json.loads(f.read_text(encoding='utf8'));s=[x for x in s if x['id']!='ceiling-guide-v1'];s.append({'id':'ceiling-guide-v1','name':'دليل السقف الساقط الشامل — Ceiling guide v1','type':'txt','text':src.read_text(encoding='utf8'),'url':'sources/ceiling-guide-v1.txt'});f.write_text(json.dumps(s,ensure_ascii=False),encoding='utf8')
for name in ['index.html','app.js','enhancements.js']:
 f=dist/name;f.write_text(f.read_text(encoding='utf-8-sig').replace('?v=4','?v=5'),encoding='utf8')
print('Ceilings updated; fixtures:',len(p['fixtures']))
