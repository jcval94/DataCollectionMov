'use strict';
const assert=require('node:assert/strict');
const {plan,demo}=require('./index.cjs');
const sample=()=>structuredClone(require('./examples.json')[0]);
const scenarios={
  REQUEST_O2:x=>x, REQUEST_O3:x=>x.stage='O2', BLOCK_SOURCE:x=>x.source_ok=false,
  REPORT_NULL:x=>x.signal='null', REDUCE_SCOPE:x=>x.phases[2].remaining.usd=500,
  MEASURE_FIRST:x=>x.phases[1].actual.usd=null, STOP_RETRIES:x=>x.attempts=2,
  DOCUMENT_LIMITS:x=>x.material_gain=false
};
let baseline=0;
for(const [key,change] of Object.entries(scenarios)){
  const x=sample();change(x);
  const p=plan(x).payload;
  assert.equal(p.decision,key);
  assert.deepEqual(p.critical.path,['science','visual','qa']);
  if(key==='MEASURE_FIRST') assert.equal(p.cost_actual,null);
  if((x.signal==='promising'?'REQUEST_O2':'REPORT_NULL')===key) baseline++;
}
for(const change of [x=>x.phases.pop(),x=>x.cap.usd=-1,x=>x.phases[0].after=['visual'],
 x=>x.max_attempts=0,x=>delete x.phases[1].remaining.usd]){
 const x=sample();change(x);assert.throws(()=>plan(x));
}
assert.deepEqual(demo().map(x=>x.payload.totals.agent_h.initial),[6,12,18]);
console.log({cases:Object.keys(scenarios).length,baseline});
assert.equal(plan({...sample(),rights:'unknown'}).payload.decision,'BLOCK_SOURCE')
