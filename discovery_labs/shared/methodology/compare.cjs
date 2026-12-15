'use strict'
// Summarize only after independent blind grading. No model or provider required.
const assert=require('node:assert/strict')
function compare(rows){
  assert(Array.isArray(rows)&&rows.length)
  const pairs=new Map(), arms=['A','B','C'],summary={}
  const dims=['quality','originality','validity','utility','narrative']
  for(const x of rows){
    assert(arms.includes(x.arm)&&Number.isSafeInteger(x.trial)&&x.trial>0)
    for(const key of ['case','model','config','context','tools','judge','author','version','outputHash'])
      assert(typeof x[key]==='string'&&x[key].trim())
    assert(x.blind===true&&x.judge!==x.author&&typeof x.critical==='boolean')
    assert(dims.every(k=>[0,1,2].includes(x[k])))
    for(const v of [x.seconds,x.cost])assert(v===null||Number.isFinite(v)&&v>=0)
    const key=JSON.stringify([x.case,x.trial])
    if(!pairs.has(key))pairs.set(key,new Map())
    const m=pairs.get(key)
    assert(!m.has(x.arm));m.set(x.arm,x)
  }
  const cases=[...new Set(rows.map(x=>x.case))]
  for(const id of cases)assert(rows.filter(x=>x.case===id&&x.arm==='A').length>=3)
  const enabled=rows.some(x=>x.arm==='C')?arms:arms.slice(0,2)
  for(const m of pairs.values()){
    assert(enabled.every(a=>m.has(a)))
    for(const x of m.values())for(const k of ['model','config','context','judge','tools'])
      if(k!=='tools'||x.arm!=='C')assert.equal(x[k],m.get('A')[k])
  }
  for(const arm of enabled){
    const r=rows.filter(x=>x.arm===arm)
    const score=x=>dims.reduce((n,k)=>n+x[k],0)/10
    const mean=r=>r.reduce((n,x)=>n+score(x),0)/r.length
    const byCase=cases.map(id=>r.filter(x=>x.case===id))
    const sum=k=>r.some(x=>x[k]===null)?null:r.reduce((n,x)=>n+x[k],0)
    summary[arm]={n:r.length,critical:r.filter(x=>x.critical).length,macro:byCase.reduce((n,v)=>n+mean(v),0)/cases.length,
      worst:Math.min(...byCase.map(mean)),maxRange:Math.max(...byCase.map(v=>Math.max(...v.map(score))-Math.min(...v.map(score)))),
      cost:sum('cost'),seconds:sum('seconds')}
  }
  return {summary,eligibleForReview:enabled.slice(1).filter(a=>summary[a].critical===0&&summary[a].worst>=.85&&summary[a].macro>summary.A.macro),promotion:false}
}
if(require.main===module){
 if(process.argv[2])console.log(JSON.stringify(compare(JSON.parse(require('node:fs').readFileSync(process.argv[2],'utf8')))))
 else{
  const rows=[1,2,3].flatMap(trial=>['A','B','C'].map(arm=>({case:'demo',trial,arm,author:'generator',judge:'other',blind:true,
    config:'fixed',model:'fixture',context:'one',tools:'none',cost:null,seconds:1,version:'test',outputHash:'fixture',
    critical:arm==='C',quality:arm==='A'?1:2,originality:2,validity:2,utility:2,narrative:2})))
  assert.deepEqual(compare(rows).eligibleForReview,['B'])
  assert.throws(()=>compare(rows.slice(1)))
  rows[1].judge='generator';assert.throws(()=>compare(rows))
  console.log('Scoring controls only. No real A/B/C trials.')
 }
}
module.exports={compare}
