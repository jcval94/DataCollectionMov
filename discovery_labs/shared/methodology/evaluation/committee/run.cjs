'use strict'
// Replay the same P02 assessment on two equal-size sets per case.
// A uses three technical lane aliases for one real author. Never count these as independent.
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path')
const {prepare,assess}=require('../../forge/committee/index.cjs')
const cases=require('./cases.json')
const routes=['natural','surprise','wild']
const teams=[[4,2,3],[1,3,4],[4,1,2]]
const load=f=>JSON.parse(fs.readFileSync(path.join(__dirname,f+'.json'),'utf8'))
const dump=(name,data)=>fs.writeFileSync('/tmp/'+name+'.json',JSON.stringify(data,null,1)+'\n')
const files=[null,...[1,2,3,4].map(i=>load('autor'+i))]
const packets=[],all=[],cost=[]
for(const [i,b] of cases.entries()){
 const single=files[i+1][b.episode]
 assert.equal(single.length,9)
 for(const arm of ['A','B']){
   const authors={}
   routes.forEach((route,j)=>{
     const n=arm==='A'?i+1:teams[i][j]
     const cards=arm==='A'?single.slice(3*j,3*j+3):files[n][b.episode]
     authors[route]={author:'actor'+n+(arm==='A'?' lane'+j:''),cards}
   })
   const {blind}=prepare(b,authors)
   packets.push({b,arm,authors,blind})
   const words=blind.cards.map(c=>Object.entries(c).filter(([k])=>k!=='id').flatMap(([,v])=>v??[]).join(' ').trim().split(/\s+/).length)
   cost.push({case:b.episode,arm,words:words.reduce((x,y)=>x+y),over110:words.filter(n=>n>110).length})
   all.push(...blind.cards.map(c=>({episode:b.episode,...c})))
 }
}
assert.equal(new Set(all.map(c=>c.id)).size,54)
all.sort((a,b)=>a.id.localeCompare(b.id,'en'))
const labeled=all.map((c,i)=>({...c,id:'Q'+String(i+1).padStart(2,'0')}))
const idMap=new Map(all.map((c,i)=>[c.id,labeled[i].id]))
if(process.argv[2]==='blind'){
 dump('stage1',{cases,cards:labeled});console.log(cost);process.exit()
}
const readRows=(file,items)=>{
 const rows=load(file)
 assert.equal(rows.length,items.length)
 const byID=new Map(rows.map(row=>[row[0],row]))
 assert(items.every(c=>byID.has(c.id)))
 return byID
}
const red=readRows('veto',labeled),rank=readRows('rank',labeled)
const selected=[]
const runs=packets.map(({b,arm,authors,blind})=>{
 const review={digest:blind.digest,commitment:blind.commitment}
 const objections=blind.cards.map(({id})=>{
   const [,verdict,group,objection,stop]=red.get(idMap.get(id))
   return {id,verdict,group,objection,stop}
 })
 const scores=blind.cards.map(({id})=>{
    const [,I,D,V,P,reason]=rank.get(idMap.get(id))
    return {id,I,D,V,P,reason}
 }).sort((x,y)=>(3*y.I+3*y.D+2*y.V+2*y.P)-(3*x.I+3*x.D+2*x.V+2*x.P)||x.id.localeCompare(y.id,'en'))
 const r=assess(b,authors,{...review,reviewer:'red',rows:objections},{...review,reviewer:'selector',rows:scores})
 const ids=r.shortlist.map(c=>c.payload.id)
 selected.push(...all.filter(c=>ids.includes(c.id)))
 assert(!r.publish&&!r.researchApproved)
 const topics=new Set(r.decisions.map(d=>d.challenge.group.trim().toLowerCase())).size
 const selectedE1=r.shortlist.map(c=>c.payload.e1.score)
 return {episode:b.episode,arm,ids,topics,selectedE1,decisions:r.decisions.map(d=>[idMap.get(d.id),d.state,d.e1.score])}
})
const shuffled=selected.sort((a,b)=>a.id.slice(-8).localeCompare(b.id.slice(-8),'en'))
const finals=shuffled.map((c,i)=>({...c,id:'F'+String(i+1).padStart(2,'0')}))
const mapping=new Map(shuffled.map((c,i)=>[c.id,finals[i].id]))
if(process.argv[2]==='finals'){
 dump('stage2',{cases,cards:finals})
 console.log(finals.length);process.exit()
}
const judge=readRows('judge',finals)
for(const r of runs){
 r.finalists=r.ids.map(id=>mapping.get(id))
 delete r.ids
 const ratings=r.finalists.map(id=>judge.get(id))
 r.critical=ratings.filter(row=>row[5]).length
 r.points=ratings.reduce((s,[id,a,b,c,d,critical,note])=>{
   assert([a,b,c,d].every(x=>[0,1,2].includes(x))&&typeof critical==='boolean'&&typeof note==='string'&&note.trim())
   return s+(critical?0:a+b+c+d)
 },0)
 r.vetoes=r.decisions.filter(d=>d[1]==='veto').length
 r.words=cost.find(v=>v.case===r.episode&&v.arm===r.arm).words
}
const summary={}
for(const arm of ['A','B']){
 const rr=runs.filter(r=>r.arm===arm)
 const sum=k=>rr.reduce((s,r)=>s+r[k],0)
 const evaluated=rr.flatMap(r=>r.finalists.map(id=>judge.get(id)))
 const dimensions=Object.fromEntries(['clarity','novelty','rigor','story'].map((key,i)=>
    [key,evaluated.reduce((s,row)=>s+(row[5]?0:row[i+1]),0)]))
 summary[arm]={dimensions,points:sum('points'),possible:120,percent:100*sum('points')/120,critical:sum('critical'),vetoes:sum('vetoes'),words:sum('words'),over110:cost.filter(v=>v.arm===arm).reduce((s,v)=>s+v.over110,0)}
}
const wins=cases.filter(({episode:e})=>runs.find(r=>r.episode===e&&r.arm==='B').points>runs.find(r=>r.episode===e&&r.arm==='A').points).length
const expand=wins>=2&&summary.B.points-summary.A.points>=6&&!summary.B.critical&&runs.filter(r=>r.arm==='B').every(r=>r.points>=34)
const out={summary,wins,expand,publish:false,runs,finalKey:finals.map((f,i)=>[f.id,idMap.get(shuffled[i].id),f.question])}
if(process.argv[2]==='check')assert.deepEqual(out,load('results'))
console.log(JSON.stringify(out,null,2))
