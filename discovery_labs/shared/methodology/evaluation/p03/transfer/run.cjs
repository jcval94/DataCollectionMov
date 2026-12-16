'use strict'
const assert=require('node:assert/strict')
const {combine,packet}=require('../../../science/second-read.cjs')
const {createHash}=require('node:crypto')
const fs=require('node:fs')
const lot=process.argv[2]||'D'
assert(/^[DEFG]$/.test(lot))
const load=s=>require('./'+lot+s+'.json')
const items=load(''),key=load('-key')
const {digest}=packet(items)
const manifest={lot,digest,keyHash:createHash('sha256').update(JSON.stringify(key)).digest('hex'),
 engine:Object.fromEntries(['causality','effect','second-read'].map(f=>[f,createHash('sha256').update(fs.readFileSync(require.resolve('../../../science/'+f+'.cjs'))).digest('hex')])),
 minRecall:.95,minPrecision:.9,primary:'union',positive:'CPNL',alert:'CPNLU'}
assert.equal(items.length,130)
assert.equal(Object.keys(key).length,130)
const bank=[...require('../blind.json'),...require('../extra.json')]
for(const batch of 'DEFG'.slice(0,'DEFG'.indexOf(lot)+1))bank.push(...require('./'+batch+'.json'))
assert.equal(new Set(bank.map(x=>x.text.normalize('NFC').trim().toLowerCase())).size,bank.length)
const pairs=new Map()
for(const {id} of items){
 const [pair,y]=key[id]
 assert.equal(typeof y,'boolean')
 if(!pairs.has(pair))pairs.set(pair,new Set())
 pairs.get(pair).add(y)
}
assert.equal(pairs.size,65)
assert([...pairs.values()].every(p=>p.size===2))
if(process.argv[3]==='freeze'){console.log(JSON.stringify(manifest,null,2));process.exit()}
assert.deepEqual(manifest,load('-manifest'))
const descriptions={C:'efecto propio',P:'promesa',N:'negación de efecto',L:'presuposición',A:'asociación o descripción',H:'duda o cautela',Q:'pregunta abierta',T:'atribución sin adhesión',U:'indecisión'}
const rows=combine(items,load('-votes').map(({reader,source,codes})=>{
 assert.match(codes,/^[CPNLAHQTU]{130}$/)
 return {reader,source,answers:items.map(({id,text},i)=>({id,quote:text,reason:descriptions[codes[i]],label:codes[i]==='U'?'unsure':manifest.positive.includes(codes[i])?'claim':'other'}))}
}))
assert(rows.every(r=>!r.publish&&r.status==='pending_review'))
function score(select){
 const missed=[],falseAlarms=[],bad=new Set()
 for(const r of rows){
  const [pair,y]=key[r.id]
  if(select(r)!==y){bad.add(pair);(y?missed:falseAlarms).push(r.id)}
 }
 const tp=65-missed.length,recall=tp/65,precision=tp/(tp+falseAlarms.length||1)
 return {tp,missed,falseAlarms,precision,recall,correctPairs:65-bad.size,meets:precision>=manifest.minPrecision&&recall>=manifest.minRecall}
}
const result={unique:bank.length,legacy:score(r=>r.detector),expanded:score(r=>r.expanded),
 readers:[0,1].map(i=>score(r=>r.votes[i].label!=='other')),priority:score(r=>r.priority),union:score(r=>r.escalate),
 ruleOnly:rows.filter(r=>r.queue==='rule_only').map(r=>r.id),pending:rows.length,publish:false}
if(process.argv[3]==='check')assert.deepEqual(result,load('-results'))
console.log(JSON.stringify(result,null,1))
