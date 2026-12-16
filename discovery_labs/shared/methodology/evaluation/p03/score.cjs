'use strict'
const assert=require('node:assert/strict')
const {packet,combine}=require('../../science/second-read.cjs')
const extra=process.argv[2]==='extra'
const items=extra?require('./extra.json'):require('./blind.json')
const truth=extra?Object.fromEntries(Object.entries(require('./labels.json')).map(([id,r])=>[id,[1,...r]])):require('./truth.json')
const {digest}=packet(items)
const votes=extra?require('./extra-votes.json'):require('./votes.json')
const reasons={C:'Atribuye un efecto',P:'Promete un resultado',N:'Descarta un efecto',L:'Presupone una causa',A:'Describe una relación o secuencia',H:'Hipótesis o cautela',Q:'Pregunta abierta',T:'Atribución ajena',U:'Lectura incierta'}
const rows=combine(items,votes.map(({reader,source,codes})=>{
 assert.equal(source,digest)
 assert.match(codes,/^[CPNLAHQTU]+$/)
 assert.equal(codes.length,items.length)
 return {reader,source,answers:items.map(({id,text},i)=>{
   const code=codes[i]
   return {id,quote:text,reason:reasons[code],label:'CPNL'.includes(code)?'claim':code==='U'?'unsure':'other'}
 })}
}))
assert.equal(rows.length,extra?120:360)
assert.equal(Object.keys(truth).length,extra?120:360)
assert.equal(new Set(items.map(r=>r.text.trim().toLowerCase())).size,extra?120:360)
const methods={legacy:r=>r.detector,expanded:r=>r.expanded,
 reader1:r=>r.votes[0].label!=='other',reader2:r=>r.votes[1].label!=='other',
 readers:r=>r.votes.some(v=>v.label!=='other'),union:r=>r.escalate}
function score(batch,fn){
 const fp=[],fnIds=[]
 let tp=0,tn=0
 for(const r of batch){
   const y=truth[r.id][2]
   assert.equal(typeof y,'boolean')
   assert(!r.publish&&r.status==='pending_review')
   if(y)fn(r)?tp++:fnIds.push(r.id)
   else fn(r)?fp.push(r.id):tn++
 }
 const precision=tp/(tp+fp.length||1),recall=tp/(tp+fnIds.length)
 return {tp,tn,fp:fp.length,fn:fnIds.length,precision,recall,f1:2*tp/(2*tp+fp.length+fnIds.length),falseAlarms:fp,missed:fnIds}
}
function evaluate(batch){
 const results=Object.fromEntries(Object.entries(methods).map(([name,f])=>[name,score(batch,f)]))
 const {union}=results
 return {...results,disagreements:batch.filter(r=>r.votes[0].label!==r.votes[1].label).map(r=>r.id),
   meets:union.precision>=.90&&union.recall>=.95}
}
const blocks=(extra?[1]:[1,2,3]).map(i=>{
 const batch=rows.filter(r=>truth[r.id][0]===i)
 assert.equal(batch.length,120)
 const domains=new Set(batch.map(r=>truth[r.id][1]))
 assert.equal(domains.size,6)
 for(const d of domains)for(const y of [true,false])assert.equal(batch.filter(r=>truth[r.id][1]===d&&truth[r.id][2]===y).length,10)
 return evaluate(batch)
})
const total=evaluate(rows)
const {expanded,legacy}=total
const report={digest,blocks,total,primary:total.meets&&blocks.every(b=>b.meets),
 secondary:expanded.recall>=.80&&expanded.precision>=.80&&expanded.f1-legacy.f1>=.10,publish:false}
if(extra){
 const priority=score(rows,r=>r.priority)
 const ruleOnly=rows.filter(r=>r.queue==='rule_only').map(r=>r.id)
 report.replication={priority,ruleOnly,pending:rows.length,pass:priority.precision>=.90&&priority.recall>=.95&&priority.fn===total.union.fn}
}
if(require.main===module)console.log(JSON.stringify(report,null,1))
module.exports=report
