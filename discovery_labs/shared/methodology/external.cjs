'use strict';
// Independent probes from 2026-12-15. These cases became public after the first run.
// Do not treat subsequent improvements on this set as fresh holdout performance.
const assert=require('node:assert/strict')
const {audit,demo}=require('./science/index.cjs')
const {learn}=require('./learning/index.cjs')
const ledger=demo().ledger
const cases=[
  ['El clima hizo que faltaran bicicletas.',true],
  ['La tarifa causó el cambio.',true],
  ['La encuesta pregunta por causas posibles.',false],
  ['La disponibilidad fue del veinte por ciento.',false]
]
const confusion={TP:0,FP:0,TN:0,FN:0}
const statements=cases.map(([statement,causal])=>{
  const signal=audit({...ledger,statement}).issues.some(x=>x.code==='causality')
  const result=(signal===causal?'T':'F')+(signal?'P':'N')
  confusion[result]++
  return {statement,causal,signal,result}
})
// Diagnostic only. Text screening is separate from checking the chain of evidence.
console.log(JSON.stringify({order:'P03',statements,confusion}))

const episode='tides',cut='a'.repeat(64)
const beats=[0,3.5,12].map((start_s,i)=>({
  schema_version:'1.0.0',artifact_type:'beat',episode_id:episode,artifact_id:'tides:b'+i,
  status:'draft',owner:'P05',synthetic:true,revision:3,
  payload:{claim_ids:['tides:c1'],promise:'¿Dónde se esconde la playa?',payoff:'Compara alturas.',
    start_s,end_s:[3.5,12,16][i],timing:'estimated'}
}))
const log={
  episode,cut,version:'0.1.0',synthetic:true,window:'day-7',traffic:'simulated-search',source:'fixture-b',
  context:{opening:'pista',ending:'volver a la playa',edit:'tres duraciones',archetype:'viaje',algorithms:'armónicos',visual:'perfil de costa'},
  counts:{impressions:80,clicks:4,views:5,watch_s:96,comments:null,subscribers:0,cost:null,rework:0,production_s:90},
  segments:[2,0].map(i=>({cut,id:beats[i].artifact_id,revision:3,starts:5,present:i===2?0:5,replays:i===2?13:0}))
}
const p=learn(beats,log)
assert.deepEqual(p.missing,['tides:b1'])
assert.equal(p.mean_fraction,1.2)
assert.equal(p.ctr,.05)
assert.equal(p.counts.cost,null)
assert.equal(p.promotion,false)
assert.deepEqual(p.metrics.map(a=>a.payload.value),[0,2.6,1,0])
assert.ok(p.metrics.every(a=>a.synthetic===true&&a.payload.observed===false))
const empty=learn(beats,{...log,segments:[],counts:{...log.counts,watch_s:null,clicks:null}})
assert.equal(empty.mean_fraction,null)
assert.equal(empty.ctr,null)
assert.equal(empty.missing.length,3)
const invalid=[
  (b,l)=>b[1].synthetic='false',
  (b,l)=>b[1].revision=0,
  (b,l)=>b[2].payload.end_s='16',
  (b,l)=>b[1].payload.start_s=3,
  (b,l)=>b[0].episode_id='wrong',
  (b,l)=>l.segments[0].id='tides:b9',
  (b,l)=>l.counts.views=-1,
  (b,l)=>l.counts.impressions=null,
  (b,l)=>l.segments[1].replays=1.5
]
for(const change of invalid){
  const [b,l]=structuredClone([beats,log])
  change(b,l)
  assert.throws(()=>learn(b,l))
}
const ids=new Set(p.metrics.map(m=>m.artifact_id))
for(const change of [{cut:'b'.repeat(64)},{window:'day-8'},{source:'fixture-c'},{traffic:'simulated-feed'}]){
  const l={...log,...change}
  l.segments=log.segments.map(s=>({...s,cut:l.cut}))
  const next=learn(beats,l)
  assert.equal(next.metrics.length,p.metrics.length)
  for(const m of next.metrics){
    assert.ok(!ids.has(m.artifact_id),'metric collision: '+Object.keys(change)[0])
    ids.add(m.artifact_id)
  }
}
console.log(JSON.stringify({order:'P12',distinct_ids:ids.size,rejected:invalid.length,ctr:p.ctr,mean_fraction:p.mean_fraction,
  missing:p.missing,ratios:p.metrics.map(a=>a.payload.value),promotion:p.promotion}))
