from pathlib import Path
import json
p=Path(__file__).parent/'dist';f=p/'data/project.json';j=json.loads(f.read_text(encoding='utf8'));j['revision']=6
for r in j['rooms']:
 if r['id']=='balcony':r['railEdges']=[4,5,6];r['notes']='Photographs confirm a low masonry curb with horizontal metal rails on the chamfered outer edge, a cupboard at one end and a studio window at the other. Rail and beam heights are visual approximations.'
 if r['id']=='stairs':r['proposedFloor']='#b7b3a8';r['notes']='Photo-based central mesh lift enclosure with red door and opposing stair flights. Shaft dimensions and stair rise/run are provisional; no elevator controls are connected.'
 if r['id']=='studio':
  r['proposedFloor']='#D9D2C4';r['notes']='Studio master file v2: oak #B08D57, charcoal #4A4947, walls #F3EFE6. Latest ceiling guide supersedes old no-drop instruction. Library height adapted from 285 to 270 cm below 272 cm island; width 240 and depth 20 cm retained. Plan compass controls placement.'
for o in j['objects']:
 if o['id']=='obj-7':o.update(x=3.10,z=6.20,rotation=90,color='#B08D57')
 if o['id']=='obj-8':o.update(x=3.85,z=6.20,rotation=90,color='#343532')
 if o['id']=='obj-9':o.update(kind='library',name='Studio library · height adapted',x=3.05,z=7.61,width=2.4,depth=.2,height=2.7,rotation=0,color='#4A4947')
 if o['id']=='obj-11':o.update(x=2.9,z=6.2,width=2,depth=2.5,color='#817d75')
 if o['id']=='obj-12':o.update(x=.8,z=6.2,color='#282a28')
 if o['id']=='obj-36':o.update(x=1.1,z=7.66,rotation=0)
j['objects']=[o for o in j['objects'] if o['id']!='obj-10']
j['objects'].append({'id':'balcony-existing-cupboard','room':'balcony','kind':'cabinet','name':'Existing balcony cupboard','x':1.03,'z':.49,'width':1.05,'depth':.42,'height':2.65,'rotation':0,'mode':'existing','color':'#8d5d35'})
f.write_text(json.dumps(j,ensure_ascii=False),encoding='utf8')
f=p/'scene.js';s=f.read_text(encoding='utf8').replace("import * as THREE from 'three';","import * as THREE from 'three';\nimport {buildStairCore,buildStudioDetails} from './architecture.js';")
s=s.replace('ground.position.y=-.2','ground.position.y=-1.8')
s=s.replace('shape.closePath();','shape.closePath();if(r.id===\'stairs\'){const hole=new THREE.Path([new THREE.Vector2(6.1,-4.77),new THREE.Vector2(9.5,-4.77),new THREE.Vector2(9.5,-7.69),new THREE.Vector2(6.1,-7.69)]);shape.holes.push(hole);}')
start=s.index("  if(r.id==='stairs')for");end=s.index('\n  if(this.ceilings',start)
s=s[:start]+"  if(r.id==='stairs')buildStairCore(this,group,r);\n  if(r.id==='studio'&&mode==='proposed')buildStudioDetails(this,group,r);"+s[end:]
key='    if(!p.opening){piece('
rail="""    if(r.id==='balcony'&&r.railEdges?.includes(owner.edge)){
     piece(p.lo,p.hi,base,base+.36,.14,'#c9bea7',r,extLeft,extRight);
     for(const y of [.49,.65,.82,1.03,1.22])piece(p.lo,p.hi,base+y-.015,base+y+.015,.045,'#66716d',r,extLeft,extRight);
     const count=Math.ceil((p.hi-p.lo)/.65);for(let i=0;i<=count;i++)this.box(root,.025,.9,.025,p.lo+(p.hi-p.lo)*i/count,base+.78,0,'#66716d');
     if(this.full)piece(p.lo,p.hi,base+2.35,base+r.height,.18,color,r,extLeft,extRight);
     continue;
    }
"""
s=s.replace(key,rail+key)
key="  else if(o.kind==='sink')"
library="""  else if(o.kind==='library'){
   box(w,.85,d,0,.425,0,c);box(w,Math.max(.1,h-1.3),d,0,1.3+Math.max(.1,h-1.3)/2,0,c);
   box(w,.035,d,0,.86,0,'#B08D57');box(w,.035,d,0,1.3,0,'#B08D57');
   for(let x=-w/2+.08;x<w/2;x+=.10)box(.012,.75,.015,x,.43,-d/2-.012,'#B08D57');
   for(let i=0;i<23;i++)box(.055,.22+(i%3)*.04,.13,-w/2+.12+i*.095,1.02,-.025,['#b39b6d','#647b72','#ba7256','#dad0b5'][i%4]);
   if(this.lightingVisible!==false)this.box(root,w-.06,.012,.018,0,1.27,-d/2,'#ffe0ab',{emissive:'#ffd18c',emissiveIntensity:1.5});
  }
"""
s=s.replace(key,library+key);f.write_text(s,encoding='utf8')
for name in ['index.html','app.js','enhancements.js']:
 f=p/name;f.write_text(f.read_text(encoding='utf8').replace('?v=5','?v=6').replace('<small>32</small>','<small>33</small>'),encoding='utf8')
