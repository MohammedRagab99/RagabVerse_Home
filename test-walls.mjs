import assert from 'node:assert/strict';
import fs from 'node:fs';
import {buildWallNetwork} from './dist/wall-network.js';
const project=JSON.parse(fs.readFileSync(new URL('./dist/data/project.json',import.meta.url),'utf8'));
const network=buildWallNetwork(project.rooms),openings=network.flatMap(l=>l.openings);
const counts=Object.fromEntries(['door','sliding','window','passage'].map(t=>[t,openings.filter(o=>o.type===t).length]));
assert.equal(counts.door,7,'Exactly one leaf at each of the 7 physical hinged doors');
assert.equal(counts.sliding,2,'Exactly two physical sliding openings');
assert.equal(counts.passage,1,'Reception/hall connection is one opening');
for(const line of network){for(let i=0;i<line.pieces.length;i++)for(let k=i+1;k<line.pieces.length;k++)assert.ok(Math.min(line.pieces[i].hi,line.pieces[k].hi)-Math.max(line.pieces[i].lo,line.pieces[k].lo)<.001,'Wall pieces cannot overlap along a line');for(const o of line.openings)assert.ok(o.hi>o.lo,'Opening has positive width');}
const sharedDoors=openings.filter(o=>o.type==='door'&&o.roomIds.length===2);assert.equal(sharedDoors.length,7,'Every interior door matches both rooms');
console.log('PASS unified wall network:',counts,';',sharedDoors.length,'paired doors produce only one leaf each.');
