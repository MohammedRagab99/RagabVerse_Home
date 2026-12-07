from pathlib import Path
import json
p=Path(__file__).parent
a=p/'dist/app.js'
s=a.read_text(encoding='utf-8-sig').replace("catch{localStorage.removeItem(STORAGE);}","catch{try{localStorage.removeItem(STORAGE);}catch{}}")
s=s.replace('<span class="status-pill">${sim?', '<span id="telemetryMode" class="status-pill">${sim?')
s=s.replace("const sim=connection.provider==='demo';$('#deviceGrid')", "const sim=connection.provider==='demo';if($('#telemetryMode'))$('#telemetryMode').textContent=sim?'DEMO VALUES':connection.connected()?'LIVE CONNECTION':'OFFLINE';$('#deviceGrid')")
s=s.replace('const ids=new Set();', "const safeId=v=>typeof v==='string'&&/^[a-zA-Z0-9_-]+$/.test(v);for(const list of [p.objects,p.devices]){const seen=new Set();for(const o of list){if(!safeId(o.id)||seen.has(o.id)||typeof o.name!=='string')throw new Error('Invalid or duplicate item ID.');seen.add(o.id);}}const ids=new Set();")
a.write_text(s,encoding='utf8')
a=p/'dist/scene.js';s=a.read_text(encoding='utf8').replace('y1-y0,.13,','y1-y0,r.wallThickness||.15,')
s=s.replace('point:hit.point.clone()',"point:this.ray.ray.intersectPlane(new THREE.Plane(new THREE.Vector3(0,1,0),-(this.project.rooms.find(r=>r.id===o.room)?.level||0)),new THREE.Vector3())||hit.point.clone()")
a.write_text(s,encoding='utf8')
a=p/'prepare.py';s=a.read_text(encoding='utf8');a.write_text(s,encoding='utf8')
a=p/'dist/data/project.json';j=json.loads(a.read_text(encoding='utf8'))
for r in j['rooms']:
 if r['id']=='studio':r['openings'][0]['edge']=14
for o in j['objects']:
 if o['room']=='master' and o['kind']=='bed':o['width']=1.8
 if o['room']=='living' and o['kind']=='dining':o['width']=1.6;o['depth']=.9
a.write_text(json.dumps(j,ensure_ascii=False),encoding='utf8')
print('Final corrections applied')
