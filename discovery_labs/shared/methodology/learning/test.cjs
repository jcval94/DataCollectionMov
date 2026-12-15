const assert=require('node:assert/strict')
const {learn,demo}=require('./index.cjs'),beats=require('../story/index.cjs').demo().beats
const d=demo(beats)
assert.equal(d.ctr,.05);assert.equal(d.mean_s,40);assert.equal(d.missing.length,2)
assert.equal(d.metrics[9].payload.value,1.2)
for(const edit of [l=>l.synthetic=false,l=>l.segments.push(l.segments[0]),l=>l.segments[0].cut='old',
 l=>l.segments[0].revision++, l=>l.segments[0].starts=0,l=>l.segments[0].present=11,
 l=>l.counts.clicks=201,l=>l.counts.cost=-1]){
 const l=structuredClone(d.log);edit(l);assert.throws(()=>learn(beats,l))
}
const l=structuredClone(d.log);l.counts.impressions=l.counts.clicks=0
assert.equal(learn(beats,l).ctr,null)
console.log('8 malformed logs rejected, missing, repeat and zero controls passed')
