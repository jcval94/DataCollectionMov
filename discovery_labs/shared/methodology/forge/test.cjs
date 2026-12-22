'use strict'
const assert=require('node:assert/strict')
const {demo,plan,draw,catalog,mobile}=require('./index.cjs')
const {validate}=require('../validate.cjs')
const registry=require('../contracts.json')
const d=demo()
const {profile,design}=d
assert.deepEqual(d,demo())
assert.deepEqual(validate([profile,...d.bank],registry),[])
assert.equal(d.bank.length,12)
assert.equal(d.questions.length,5)
assert.equal(new Set(d.questions.map(q=>q.payload.route)).size,3)
assert.equal(d.metro.length,5)
assert.equal(d.draw.pool.length,4)
assert.deepEqual(d.draw,draw(profile.artifact_id,1,d.draw.pool.slice().reverse()))
assert.equal(catalog.length,120)
assert.equal(new Set(catalog.map(a=>a.tag)).size,4)
catalog.forEach((a,i)=>{
  assert.equal(a.id,'ALG-'+String(i+1).padStart(2,'0'))
  assert(a.models.every(x=>/^M(0[1-9]|1\d|2[0-9])$/.test(x)))
})
const nlp=catalog.slice(112)
assert.deepEqual(nlp.map(a=>a.models),[['M25'],['M25'],['M26'],['M26'],['M27'],['M28'],['M29'],['M26']])
assert(nlp.every(a=>a.relation==='direct'&&a.needs&&a.prompt))
const hidden=d.bank.find(q=>q.payload.key==='hidden').payload.target
assert(!hidden.inputs.includes(hidden.label))
assert(d.bank.every(q=>q.payload.status==='PLAN_ONLY'&&q.payload.statistical_test!==q.payload.method))
assert(mobile(d).includes('Sin resultados'))
assert.equal(plan(profile,{...design,n:2}).questions.length,0)
assert.equal(plan(profile,{...design,binary:[]}).draw.first,null)
assert.equal(plan(profile,{...design,prior:['rare']}).excluded.length,1)
assert.throws(()=>plan(profile,{...design,clock:'unknown'}))
assert.throws(()=>plan(profile,{...design,binary:['casa','casa']}))
assert.equal(plan({...profile,status:'blocked',blocked_reason:'rights',payload:{...profile.payload,rights:'unknown'}},design).questions.length,0)
const sensor={...profile,artifact_id:'sensor:data',episode_id:'sensor',
  payload:{...profile.payload,unit:'lectura irregular',fields:['tiempo','nivel'],
    sample:[{tiempo:1,nivel:2},{tiempo:4,nivel:3},{tiempo:9,nivel:7}],limitations:['intervalos irregulares']}}
const series=plan(sensor,{version:'v2',n:100,clock:'tiempo',value:'nivel'})
assert.equal(series.draw.first,null)
assert.equal(series.questions.length,1)
assert.equal(series.questions[0].payload.algorithm,'ALG-99')
console.log('P02 OK · 120 methods, 12 designs, 5 options, irregular time, negative controls')
assert.throws(()=>plan(profile,{...design,exclude:['bosque']}),/prohibited/)
assert.throws(()=>plan(profile,{version:'1',n:400,binary:['serie']}),/non-binary/)
assert.throws(()=>plan(require('../fixtures.json')[2],{binary:['income','outcome','post_outcome_flag'],n:240,version:'1'}))

const {domainDemo}=require('./index.cjs')
const digest=require('node:crypto').createHash('sha256').update(JSON.stringify(demo())).digest('hex')
assert.equal(digest,'cb17a193246e4cbecd61bb93e008bac16b761cc5e438b4e3a64edbe2ab06b704')
for(const key of ['network','geo']){
  const run=domainDemo(key)
  const {profile:p,design:d}=run
  assert.deepEqual(validate([p,...run.bank],registry),[])
  assert.deepEqual(run,domainDemo(key))
  assert.equal(run.bank.length,8)
  assert.equal(run.questions.length,5)
  assert.equal(run.draw.pool.length,4)
  assert.equal(new Set(run.questions.map(q=>q.payload.route)).size,3)
  assert(run.bank.every(({payload:q})=>q.context===d[key].context&&q.domain===key&&q.status==='PLAN_ONLY'&&q.denominator&&q.validation))
  assert.equal(plan(p,{...d,n:15}).bank.length,0)
  assert.throws(()=>plan(p,{...d,binary:[]}))
  assert.throws(()=>plan(p,{...d,exclude:[p.payload.fields[0]]}))
  const reject=opts=>assert.throws(()=>plan(p,{...d,[key]:{...d[key],...opts}}))
  reject({context:' '})
  if(key==='network'){
    reject({directed:false})
    reject({from:d.network.to})
    p.payload.sample[0].min=-1
    assert.throws(()=>plan(p,d))
  }else{
    reject({crs:'EPSG:4326'})
    reject({synchronized:false})
    reject({distanceUnit:'degrees'})
    reject({reading:d.geo.y})
    assert(!run.bank[0].payload.target.inputs.includes(d.geo.reading))
  }
}
console.log('P02 domains OK · network + geo · 16 plans, 10 choices, default demo unchanged')
for(const name of ['network','geo']){
  const {profile,design}=domainDemo(name)
  design[name].context=name==='network'?'Salas de un museo':'Sensores del campus'
  const bank=plan(profile,design).bank
  assert(!/transbordo|cuadras|barrio|calle|estación|ciudad/i.test(JSON.stringify(bank.map(x=>x.payload.question))))
}
for(const q of domainDemo('network').bank){
 assert.doesNotMatch(q.payload.question,/a quién|quien tarda|viajeros|personas|pasajeros/i)
}
