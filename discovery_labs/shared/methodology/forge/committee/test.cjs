'use strict'
const assert=require('node:assert/strict')
const fs=require('node:fs')
const {prepare,assess,demo}=require('./index.cjs')
const inputs=['brief','proposals','refute','ranking'].map(n=>require('./'+n+'.json'))
const run=demo(),profile=inputs[0]
assert.equal(run.shortlist.length,5)
assert.equal(run.decisions.filter(x=>x.state==='veto').length,2)
assert(!run.publish&&!run.researchApproved)
assert(run.shortlist.every(q=>q.payload.stage==='O1'&&q.payload.status==='PLAN_ONLY'&&q.synthetic&&q.status==='draft'))
assert.equal(run.lottery.first,'ALG-17')
const {blind}=prepare(...inputs)
assert.equal(blind.cards.length,9)
assert(blind.cards.every(c=>!('author' in c)&&!('route' in c)))
// Structural integration only. This dummy row is never given to E1 or investigators.
const dataset={schema_version:'1.0.0',episode_id:profile.episode,artifact_type:'dataset_profile',
 artifact_id:profile.episode+':'+profile.dataset,revision:1,status:'draft',synthetic:true,owner:'P01',
 payload:{unit:profile.unit,source:'synthetic-original',rights:'usable',fields:profile.fields,
 sample:[Object.fromEntries(profile.fields.map(f=>[f,null]))],limitations:[profile.limits]}}
assert.deepEqual(require('../../validate.cjs').validate([dataset,...run.shortlist],require('../../contracts.json')),[])
for(const edit of [
 ([b])=>b.synthetic=false,([b])=>b.unit='otra unidad',
 ([,a])=>a.natural.author=' STORY ',([,a])=>a.wild.cards.pop(),
 ([,a])=>a.natural.cards[1].question=a.wild.cards[1].question,
 ([,a])=>a.surprise.cards[0].approval_ref='fake',
 ([,a])=>a.wild.cards[0].fields.push('personas'),
 ([,a])=>a.wild.cards[1].method='modelo nuevo',
 ([,,r])=>r.rows[0].verdict='approved',([,,r])=>r.rows[0].objection=' ',
 ([,,r])=>r.reviewer='forge',([,,r,s])=>s.reviewer=r.reviewer,
 ([,,,s])=>s.rows[0].I=3,([,,,s])=>s.rows[0].id=s.rows[1].id,
 ([,,,s])=>s.digest='obsolete',([,,,s])=>s.rows.pop()
]){
 const args=structuredClone(inputs);edit(args);assert.throws(()=>assess(...args))
}
const dup=structuredClone(inputs)
for(const row of dup[2].rows)row.group='misma pregunta'
assert.equal(assess(...dup).shortlist.length,1)
for(const row of dup[2].rows)row.verdict='reject'
assert.equal(assess(...dup).shortlist.length,0)
const zero=structuredClone(inputs)
zero[3].rows[0].P=0
assert.equal(assess(...zero).decisions[0].state,'incomplete')
const md=require('node:child_process').execFileSync(process.execPath,[require.resolve('./index.cjs'),'--md'],{encoding:'utf8'})
assert.equal(md,fs.readFileSync(__dirname+'/QUESTIONS.md','utf8'))
for(const edit of [
 a=>a.natural.cards.reverse(),
 a=>{[a.wild,a.natural]=[a.natural,a.wild]},
 a=>a.surprise.author='different'
]){
 const args=structuredClone(inputs);edit(args[1]);assert.throws(()=>assess(...args))
}
const supervised=structuredClone(inputs[1])
supervised.natural.cards[0].model_id='M01'
assert.throws(()=>prepare(profile,supervised))
for(const {payload:c} of run.shortlist){
 for(const k of [c.stop,c.falsifier,c.assumptions,c.challenge.stop])assert(md.includes(k))
}
console.log('Committee: 9 proposals, 2 vetoes, 5 draft candidates, 2 reserves. Structural checks passed.')
