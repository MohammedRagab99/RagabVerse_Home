import assert from 'node:assert/strict';
import {HomeConnection} from './dist/iot.js';
globalThis.location={protocol:'http:'};
const d={id:'test',kind:'light',name:'Test light',entity:'light.test',stateTopic:'test/state',commandTopic:'test/set',onPayload:'ON',offPayload:'OFF'};
const c=new HomeConnection();c.demo([d]);await c.control(d,false,false);assert.equal(c.states.test.state,'off');
let sent=[];
class MockSocket {readyState=1; constructor(){MockSocket.last=this;} send(s){let m=JSON.parse(s);sent.push(m);if(m.id)queueMicrotask(()=>this.onmessage({data:JSON.stringify({type:'result',id:m.id,success:true,result:m.type==='get_states'?[{entity_id:'light.test',state:'off',attributes:{}}]:null})}));} close(){this.readyState=3;} receive(m){this.onmessage({data:JSON.stringify(m)});} }
globalThis.WebSocket=MockSocket;
await c.connect({provider:'ha',url:'ws://localhost/api/websocket'},[d],'test-only');MockSocket.last.receive({type:'auth_required'});assert.equal(sent[0].access_token,'test-only');MockSocket.last.receive({type:'auth_ok'});await new Promise(r=>setTimeout(r,10));assert.equal(c.states.test.state,'off');await assert.rejects(c.control(d,true,false));await c.control(d,true,true);assert.equal(sent.at(-1).service,'turn_on');assert.equal(c.states.test.state,'off');MockSocket.last.receive({type:'event',event:{data:{new_state:{entity_id:'light.test',state:'on',attributes:{}}}}});assert.equal(c.states.test.state,'on');c.disconnect();
let handlers={},published,subscribed;
const client={connected:true,on:(t,f)=>handlers[t]=f,subscribe:(t,o,f)=>{subscribed=t;f();},publish:(t,p,o,f)=>{published={t,p,o};f();},end:()=>{}};
globalThis.window={mqtt:{connect:()=>client}};
await c.connect({provider:'mqtt',url:'ws://localhost/mqtt'},[d],'test-only');handlers.connect();assert.deepEqual(subscribed,['test/state']);handlers.message('test/state',Buffer.from('{"state":"OFF"}'));await c.control(d,true,true);assert.equal(published.p,'ON');assert.equal(published.o.retain,false);assert.equal(c.states.test.state,'OFF');handlers.message('test/state',Buffer.from('ON'));assert.equal(c.states.test.state,'ON');c.disconnect();
console.log('PASS: demo, HA auth/subscription/commands/feedback, MQTT subscription/commands/feedback, command gate. Mock protocols; no physical hardware.');
