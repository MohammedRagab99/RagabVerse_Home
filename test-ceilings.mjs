import assert from 'node:assert/strict';
import fs from 'node:fs';
import {insetPolygon} from './dist/ceiling-geometry.js';
const p=JSON.parse(fs.readFileSync(new URL('./dist/data/project.json',import.meta.url),'utf8'));
function inside(x,z,poly){let c=false;for(let i=0;i<poly.length;i++){const a=poly[i],b=poly[(i+1)%poly.length];if((a[1]>z)!=(b[1]>z)&&x<(b[0]-a[0])*(z-a[1])/(b[1]-a[1])+a[0])c=!c;}return c;}
assert.equal(p.rooms.length,11);assert.ok(!p.rooms.some(r=>r.id==='cellar'));
for(const r of p.rooms){const c=r.ceiling;assert.equal(r.height,2.85);assert.equal(c.drop,c.type==='none'?0:.13);if(c.type!=='none'){assert.ok(Math.abs(r.height-c.drop-2.72)<1e-8);const outline=insetPolygon(r.polygon,c.type==='tray'?.4:c.type==='island'?.15:.01);for(const pt of outline)assert.ok(pt.every(Number.isFinite)&&inside(...pt,r.polygon),r.id+' ceiling vertex must remain inside room');}}
for(const f of p.fixtures){const r=p.rooms.find(r=>r.id===f.room);assert.ok(inside(f.x,f.z,r.polygon),f.id+' outside room');if(r.ceiling.type==='tray'){const xs=r.polygon.map(p=>p[0]),zs=r.polygon.map(p=>p[1]);assert.ok(Math.min(f.x-Math.min(...xs),Math.max(...xs)-f.x,f.z-Math.min(...zs),Math.max(...zs)-f.z)<.4,'Tray downlights stay on band');}}
assert.equal(p.fixtures.length,59);assert.equal(p.rooms.find(r=>r.id==='balcony').railEdges.length,3);
const lib=p.objects.find(o=>o.kind==='library');assert.equal(lib.width,2.4);assert.equal(lib.depth,.2);assert.ok(lib.height<2.72);
console.log('PASS: 11 rooms, 59 fixtures, ceiling outlines contained, correct 272/285 cm datums, tray fixture band, library clearance, balcony rail edges.');
