from pathlib import Path
p=Path(__file__).parent/'dist';f=p/'enhancements.js';s=f.read_text(encoding='utf-8-sig')
s=s.replace("import * as THREE from 'three';","import * as THREE from 'three';\nimport {buildCeiling} from './ceilings.js';")
s=s.replace('this.ceilings=false;originalRoom.call(this,g,r,mode);','this.ceilings=mode===\'proposed\'?false:ceilingVisible;originalRoom.call(this,g,r,mode);')
start=s.index(" if(ceilingVisible&&c.type!=='none'){");end=s.index(' if(this.lightingVisible!==false){',start)
s=s[:start]+' buildCeiling(this,g,r);\n'+s[end:]
start=s.index("  if(['island','tray'].includes(c.type))");end=s.index('\n }\n};',start);s=s[:start]+s[end:]
s=s.replace("fixture.material.emissive=new THREE.Color(color);","if(f.mount==='wall')fixture.rotation.z=Math.PI/2;fixture.material.emissive=new THREE.Color(color);")
s=s.replace('const ceiling={type:form.elements.type.value,','const ceiling={...c,type:form.elements.type.value,')
s=s.replace("host.appendChild(details);const form=", "host.appendChild(details);const extra=document.createElement('p');extra.textContent=`${r.ceiling?.board||'Concrete'} · board ${(r.ceiling?.boardThickness||0)*1000} mm · lip ${(r.ceiling?.lip||0)*1000} mm · recess ${(r.ceiling?.recess||0)*1000} mm · shadow gap ${(r.ceiling?.shadowGap||0)*1000} mm · curtain pocket ${(r.ceiling?.curtainPocket||0)*1000} mm. Tray centre remains at 285 cm. Curtain side follows the opening in the confirmed plan.`;details.appendChild(extra);const form=")
s=s.replace('Verify the height datum before construction.','The new ceiling guide confirms the 285 cm slab datum. Tray centre remains at 285 cm; its 40 cm perimeter band is at 272 cm. Balcony and stairs have no suspended ceiling.')
f.write_text(s,encoding='utf8')
f=p/'scene.js';s=f.read_text(encoding='utf-8-sig');s=s.replace("if(this.full)piece(p.lo,p.hi,top-.09,top,thickness+.035,'#f5f2e9',r,extLeft,extRight);","if(this.full&&(mode==='existing'||r.ceiling?.type==='island'))piece(p.lo,p.hi,top-.15,top,thickness+.035,'#f5f2e9',r,extLeft,extRight);")
f.write_text(s,encoding='utf8')
