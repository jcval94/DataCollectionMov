'use strict'
const assert=require('node:assert/strict')
const {createHash}=require('node:crypto')
const {screen}=require('./effect.cjs')
const nonempty=s=>typeof s==='string'&&s.trim().length>0
function packet(items){
  assert(Array.isArray(items)&&items.length>0)
  const ids=new Set()
  const rows=items.map(({id,text})=>{
    assert(nonempty(id)&&id===id.trim()&&nonempty(text)&&!ids.has(id))
    ids.add(id)
    return {id,text}
  })
  const digest=createHash('sha256').update(JSON.stringify(rows)).digest('hex')
  return {digest,rows}
}
function combine(items,reviews){
  const {digest,rows}=packet(items)
  assert(Array.isArray(reviews)&&reviews.length===2)
  const readers=new Set()
  const results=reviews.map(({reader,answers,source})=>{
    assert(nonempty(reader)&&source===digest&&Array.isArray(answers)&&answers.length===rows.length)
    const key=reader.normalize('NFKC').trim().toLowerCase()
    assert(!readers.has(key),'separate reviewers required')
    readers.add(key)
    return rows.map(({id,text},i)=>{
      const r=answers[i]
      assert(r.id===id&&['claim','other','unsure'].includes(r.label))
      assert(nonempty(r.quote)&&text.includes(r.quote)&&nonempty(r.reason),'missing anchor: '+id)
      return {reader:key,label:r.label,quote:r.quote,reason:r.reason}
    })
  })
  return rows.map(({id,text},i)=>{
    const automatic=screen({statement:text,causal:false})
    const votes=results.map(list=>list[i])
    const flags=[automatic.requires_identification,...votes.map(x=>x.label!=='other')]
    const priority=flags.slice(1).some(Boolean)
    const queue=priority?'reader_concern':flags[0]?'rule_only':automatic.verify_attribution?'attribution':'routine'
    return {id,digest,votes,queue,priority,detector:automatic.legacy,expanded:flags[0],signals:automatic.signals,escalate:flags.some(Boolean),
      verifyAttribution:automatic.verify_attribution,disagreement:new Set(flags).size>1||votes[0].label!==votes[1].label,
      status:'pending_review',publish:false}
  })
}
module.exports={packet,combine}
if(require.main===module){
  const load=file=>JSON.parse(require('node:fs').readFileSync(file,'utf8'))
  const items=load(process.argv[2])
  console.log(JSON.stringify(process.argv[3]?combine(items,load(process.argv[3])):packet(items),null,2))
}
