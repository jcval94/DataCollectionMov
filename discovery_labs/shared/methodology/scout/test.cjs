'use strict';
const assert=require('node:assert/strict');
const {rank,demo}=require('./index.cjs');
const input=require('./examples.json');
const expected={bikes:'strong',sky:'discarded',stock:'discarded',water:'conditional'};
const out=demo();
for(const c of out.ranking) assert.equal(c.feasibility,expected[c.id]);
assert.deepEqual(out.shortlist,['bikes']);
assert.deepEqual(out,demo());
const baseline=[...out.ranking].sort((a,b)=>b.equal-a.equal)[0];
assert.equal(baseline.id,'sky');
for(const change of [x=>delete x.dataset,x=>x.dataset.rights_ref=' ',x=>x.dataset.access_ref=null,
  x=>x.dataset.complete=false,x=>x.audiovisual=false,x=>x.science=false]){
  const i=structuredClone(input);change(i.cards[0]);assert.deepEqual(rank(i).shortlist,[]);
}
for(const bad of [x=>x.id='water',x=>x.promise='Hecho',x=>x.ratings.visual.value=3,
  x=>x.dataset.sample=[{}],x=>x.dataset.size=-1]){
  const i=structuredClone(input);bad(i.cards[0]);assert.throws(()=>rank(i));
}
console.log(JSON.stringify({expected,baselineTop:baseline.id,shortlist:out.shortlist}));
const {validate}=require('../validate.cjs');
assert.deepEqual(validate(out.bundle,require('../contracts.json')),[]);
for(const a of out.bundle.filter(a=>a.episode_id!=='bikes')){
  assert.equal(a.status,'blocked');
  assert(a.blocked_reason.trim());
}
