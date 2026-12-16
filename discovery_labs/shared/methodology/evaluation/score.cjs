'use strict'
const assert=require('node:assert/strict')
const items=require('./panel.json'),key=require('./key.json')
assert.equal(new Set(items.map(([id])=>id)).size,20)
for(const n of [1,2]){
 const reviews=require('./reader'+n+'.json')
 assert.equal(reviews.length,20)
 for(const domain of ['geo','network'])for(const arm of ['A','B']){
   const ids=items.filter(([i,d])=>d===domain&&key[i]===arm).map(([i])=>i)
   const rows=reviews.filter(([i])=>ids.includes(i))
   assert(ids.length===5&&rows.length===5&&new Set(rows.map(r=>r[0])).size===5)
   assert(rows.every(r=>r.slice(1,5).every(x=>[0,1,2].includes(x))&&typeof r[5]==='boolean'&&r[6].length))
   const points=rows.reduce((t,r)=>t+r.slice(1,5).reduce((a,b)=>a+b),0)
   console.log({n,domain,arm,points,outOf:40,critical:rows.filter(r=>r[5]).map(r=>r[0])})
 }
}
