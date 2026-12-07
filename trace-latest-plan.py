from pathlib import Path
import json
p=Path(__file__).parent/'dist/data/project.json';j=json.loads(p.read_text(encoding='utf8'))
polygons={
'living':[(100,30),(405,30),(405,187),(405,253),(244,253),(244,240),(100,240)],
'studio':[(35,240),(100,240),(100,250),(123,250),(123,240),(215,240),(215,250),(244,250),(244,410),(112,410),(112,403),(105,403),(105,410),(35,410),(15,390),(15,260)],
'bed-small':[(405,30),(578,30),(578,187),(405,187)],
'bed-large':[(677,24),(886,24),(886,187),(677,187)],
'master':[(815,187),(970,187),(985,399),(964,402),(964,409),(815,409)],
'hall':[(405,187),(815,187),(815,273),(711,273),(711,253),(405,253)],
'kitchen':[(543,253),(711,253),(711,359),(543,362)],
'bath':[(711,273),(815,273),(815,409),(711,409)],
'wc':[(497,253),(543,253),(543,362),(497,362)],
'balcony':[(35,30),(100,30),(100,240),(35,240),(35,225),(20,207),(20,69),(35,50)],
'stairs':[(244,253),(497,253),(497,410),(244,410)]}
def bounds(poly):return min(v[0] for v in poly),max(v[0] for v in poly),min(v[1] for v in poly),max(v[1] for v in poly)
for r in j['rooms']:
 old=bounds(r['polygon']);r['polygon']=[[round((x-15)/50,3),round((z-20)/50,3)] for x,z in polygons[r['id']]];new=bounds(r['polygon']);r['openings']=[];r['geometrySource']='Latest attached plan image, manually traced at provisional 50 px/m scale. Source dimensions retained separately; relationships and chamfers follow image.'
 for o in [*j['objects'],*j['devices'],*j.get('fixtures',[])]:
  if o['room']==r['id']:o['x']=round(new[0]+(o['x']-old[0])/(old[1]-old[0])*(new[1]-new[0]),3);o['z']=round(new[2]+(o['z']-old[2])/(old[3]-old[2])*(new[3]-new[2]),3)
def opening(rid,edge,offset,width,kind='door',sill=0,height=2.04):
 r=next(r for r in j['rooms'] if r['id']==rid);r['openings'].append({'id':rid+'-o'+str(len(r['openings'])+1),'edge':edge,'offset':offset,'width':width,'type':kind,'sill':sill,'height':height,'confidence':'Position and wall from latest image; vertical dimensions provisional'})
opening('living',6,.2,1.93,'sliding');opening('living',5,.74,1.7,'sliding');opening('living',3,2.4,.7);opening('living',2,0,1.32,'passage')
opening('studio',14,.3,2,'window',.8,1.2);opening('studio',0,.05,.8,'window',.9,1.2);opening('studio',4,.04,1.7,'sliding')
opening('bed-small',1,.6,.76,'window',1.1,1.2);opening('bed-small',2,0,.84)
opening('bed-large',1,1.4,.92,'window',.9,1.5);opening('bed-large',3,1.88,.74,'window',1.1,1.2);opening('bed-large',2,2.86,.76)
opening('master',0,2.08,.76,'window',1.1,1.2);opening('master',4,.18,.74,'window',1.1,1.2);opening('master',5,3.52,.8)
for edge,offset,w,kind in [(0,2.58,.84,'door'),(0,4,.78,'window'),(0,6,.76,'door'),(1,.12,.8,'door'),(2,.08,.8,'door'),(4,2.6,.7,'door'),(4,3.48,.66,'door'),(5,0,1.32,'passage')]:opening('hall',edge,offset,w,kind,1.1 if kind=='window' else 0,1.2 if kind=='window' else 2.04)
opening('kitchen',0,.08,.7);opening('kitchen',2,1.46,.72,'window',1.1,1.2)
opening('bath',0,1.18,.8);opening('bath',3,.18,.55,'window',1.4,.8)
opening('wc',0,.14,.66);opening('wc',2,.1,.6,'window',1.2,1.2)
opening('balcony',1,1.9,1.93,'sliding');opening('balcony',2,.2,.8,'window',.9,1.2)
opening('stairs',0,.12,.7)
j['orientation']['reportConflict']='User confirmed attached plan controls geometry and orientation; written report applies to finishes and lighting only.'
j['revision']=3
p.write_text(json.dumps(j,ensure_ascii=False),encoding='utf8')
print('Traced all 11 spaces against latest plan. Retained original dimensions independently.')
