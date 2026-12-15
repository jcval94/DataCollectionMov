'use strict'
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path')
const {validate}=require('./validate.cjs'), registry=require('./registry.json')
const completed=new Set(['P00']), results={}
for(const [dir,orders,trigger,deps] of registry.modules){
  assert(deps.every(d=>completed.has(d))&&trigger)
  const instructions=fs.readFileSync(path.join(__dirname,dir,'SKILL.md'),'utf8')
  assert(instructions.includes('version: '+registry.version))
  for(const order of orders.split(' ')){assert(!completed.has(order));completed.add(order)}
  if(dir!=='production')results[dir]=require('./'+dir+'/index.cjs').demo()
}
const {scout,science,story,optimizer,learning}=results
const b=scout.bundle.find(x=>x.artifact_id===scout.shortlist[0]+':dataset')
assert.equal(b.episode_id,'bikes')
const plans=require('./forge/index.cjs').plan(b,{binary:['rain','empty','weekday'],group:'station',version:'v1',n:b.payload.size})
assert.equal(plans.questions.length,5)
assert.equal(science.review.decision,'review')
const bundle=[...scout.bundle,...optimizer,...plans.questions,...science.bundle,...story.beats,...learning.metrics]
assert.deepEqual(validate(bundle,require('./contracts.json')),[])
assert(bundle.every(x=>x.synthetic===true&&['draft','blocked'].includes(x.status)))
assert.deepEqual(story.scenes.map(x=>x.id),story.beats.map(x=>x.artifact_id))
let verified=false
if(process.argv[2]){
 const file=process.argv[2], manifest=JSON.parse(fs.readFileSync(process.argv[3],'utf8'))
 assert.equal(require('node:crypto').createHash('sha256').update(fs.readFileSync(process.argv[3])).digest('hex'),'147cb14aa5a8b7aab009c21adb7eeeb0fef10d42aa06c93a5edd87669481ac3d','unexpected timeline version')
 const sha=require('node:crypto').createHash('sha256').update(fs.readFileSync(file)).digest('hex')
 assert.equal(sha,manifest.qa.sha256)
 assert.equal(sha,learning.cut,'new encode requires independent versioned fixture')
 assert(manifest.publish===false&&manifest.synthetic===true&&manifest.qa.technical_errors.length===0)
 assert.equal(manifest.scenes.length,story.scenes.length)
 story.scenes.forEach((s,i)=>{for(const k of ['id','start_s','end_s','text','claim_ids'])assert.deepEqual(manifest.scenes[i][k],s[k])})
 assert.deepEqual(manifest.station_rows,science.bundle[0].payload.sample.map(r=>[String(r.station),r.h8,r.h9]))
 verified=true
}
console.log(JSON.stringify({version:registry.version,synthetic:true,verified,publication:false,
  artifacts:bundle.length,planned:plans.questions.map(q=>q.payload.question),
  independent_example:science.bundle[1].payload.question,scenes:story.scenes.length,
  simulated_metrics:learning.metrics.length,missing:learning.missing},null,2))
