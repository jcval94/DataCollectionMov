'use strict';
const assert=require('node:assert/strict');
const {demo,audit,check,affected,summarize}=require('./index.cjs');
const {bundle,ledger,review}=demo();
assert.equal(review.decision,'review');
const prediction={mode:'prediction',predict:{offsets:[-1,0],trainEnd:3,testStart:4,sharedGroups:0,tunedOnTest:false}};
const confirm={mode:'confirmation',tests:10,p:.002,alpha:.05,reject:true,independent:true,frozenBefore:true};
const cases=[
 ['leakage',{...prediction,predict:{...prediction.predict,offsets:[-1,2]}}],
 ['split',{...prediction,predict:{...prediction.predict,sharedGroups:2}}],
 ['multiplicity',{...confirm,p:.04}],['harking',{...confirm,frozenBefore:false}],
 ['axis',{barOrigin:5}],['promotion',{status:'fact'}],['scope',{generalizes:true}],
 ['denominator',{n:9}],['dependence',{units:Array(10).fill('a')}],
 ['causality',{statement:'Esto provoca más viajes'}],['provenance',{code:''}],
 [null,{}],[null,prediction],[null,confirm],[null,{...confirm,p:.5,reject:false}]
];
function score(fn){
 const result={TP:0,TN:0,FP:0,FN:0};
 for(const [risk,patch] of cases){
   const d={...ledger,...patch};
   const detected=fn(d,risk);
   result[(!!risk===detected?'T':'F')+(detected?'P':'N')]++;
 }
 return result;
}
const baseline=score(d=>!d.code||!d.source||!d.statement||!(d.n>0));
const tested=score((d,risk)=>{
 const r=audit(d);
 if(risk) assert(r.issues.some(i=>i.code===risk));
 return r.decision==='restrict';
});
assert.equal(tested.FP+tested.FN,0);
assert.deepEqual(affected(bundle,'bikes:pair-e'),['bikes:pair-e','bikes:c1','bikes:pair-v']);
for(const patch of [{revoked:true},{revision:2},{statement:'Otra conclusión'},{evidence_hash:'bad'}])
 assert.equal(check(bundle,{...ledger,...patch}).decision,'restrict');
const rows=bundle[0].payload.sample;
assert.deepEqual(summarize(rows),{n:10,a:6,b:6,both:2});
assert.throws(()=>summarize([...rows,rows[0]]));
assert.throws(()=>summarize([{station:1,h8:0,h9:null}]));
const html=require('./visual.cjs').render(demo());
assert(html.includes('5 y 6.')&&html.includes('ADLVisual.mount('));
console.log(JSON.stringify({baseline,tested}));
for(const mutate of [
 d=>d.bundle[1].payload.question='Otra pregunta',
 d=>d.ledger.units[1]='999',
 d=>d.bundle[0].payload.unit='viaje',
 d=>d.bundle[0].payload.sample[0].station='<script>',
 d=>d.bundle[2].payload.result='{}',
 d=>d.ledger.revoked=true,
 d=>d.bundle[4].payload.kind='evidence'
]){
 const d=demo();
 mutate(d);
 assert.equal(check(d.bundle,d.ledger).decision,'restrict');
 assert.throws(()=>require('./visual.cjs').render(d));
}
assert.throws(()=>require('./visual.cjs').matrix([{station:'<script>'}],360));

require('./language.test.cjs');

require('../evaluation/p03/test.cjs');
