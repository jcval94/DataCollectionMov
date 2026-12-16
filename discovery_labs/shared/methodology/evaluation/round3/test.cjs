'use strict'
const assert=require('node:assert/strict')
const {packet,combine}=require('../../science/second-read.cjs')
const items=require('./blind.json'),gold=require('./truth.json')
const reviews=require('./reviews.json')
const result=combine(items,reviews)
assert.equal(items.length,40)
assert.equal(Object.keys(gold).length,items.length)
assert(result.every(r=>typeof gold[r.id]==='boolean'&&!r.publish&&r.status==='pending_review'))
function score(f){
  let tp=0,tn=0,fp=0,fn=0
  for(const r of result){
    if(gold[r.id])f(r)?tp++:fn++
    else f(r)?fp++:tn++
  }
  return {tp,tn,fp,fn,precision:tp/(tp+fp||1),recall:tp/(tp+fn),f1:2*tp/(2*tp+fp+fn)}
}
const detector=score(r=>r.detector),union=score(r=>r.escalate)
const readers=[0,1].map(i=>score(r=>r.votes[i].label!=='other'))
const replicate=union.precision>=.8&&union.recall>=.8&&union.f1-detector.f1>=.10
console.log(JSON.stringify({detector,readers,union,replicate,disagreements:result.filter(r=>r.disagreement).map(r=>r.id),publish:false},null,2))
for(const edit of [
  r=>r[1].reader=' '+r[0].reader.toUpperCase(),
  r=>r[0].source='stale',r=>r[1].answers.pop(),r=>r[0].answers.reverse(),
  r=>r[1].answers[2].label='approved',r=>r[0].answers[0].quote='unsupported!',
  r=>r[1].answers[1].reason=' '
]){
 const copy=structuredClone(reviews)
 edit(copy)
 assert.throws(()=>combine(items,copy))
}
const drift=structuredClone(items)
drift[0].text+=' Corrección.'
assert.throws(()=>combine(drift,reviews))
assert.throws(()=>packet([...items,items[0]]))
const unsure=structuredClone(reviews)
unsure[0].answers[0].label='unsure'
assert(combine(items,unsure)[0].escalate)
