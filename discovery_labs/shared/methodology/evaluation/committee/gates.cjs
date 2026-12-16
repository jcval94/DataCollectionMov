'use strict'
// Smoke-test transfers and stopping conditions, never real approvals.
const assert=require('node:assert/strict')
const forge=require('../../forge/index.cjs'),science=require('../../science/index.cjs')
const story=require('../../story/index.cjs'),scout=require('../../scout/index.cjs')
const {validate}=require('../../validate.cjs'),registry=require('../../contracts.json')
const budget=require('../../optimizer/index.cjs'),cfg=require('../../optimizer/examples.json')[0]
const check=b=>assert.deepEqual(validate(b,registry),[])
const post=forge.demo()
check([post.profile,...post.questions])
assert.equal(post.questions.length,5)
const q=post.questions[0]
const card={id:q.artifact_id,question:q.payload.question,synthetic:true,source:'simulation',limit:'sin evidencia real',payoff:'No se detectó una diferencia en la simulación.',fit:['simple']}
assert.equal(budget.plan({...cfg,signal:'null'}).payload.decision,'REPORT_NULL')
const dry=story.routes({cards:[card],question:card.question})
assert.equal(dry.options.length,1)
assert.equal(dry.publication,false)
assert.equal(story.routes({cards:[{...card,synthetic:false}],question:card.question}).options.length,0)
const time=require('../../fixtures.json')[1]
const limited=forge.plan(time,{clock:'month',value:'count',n:time.payload.sample.length,version:'1'})
assert(!limited.questions.length&&limited.gates.length)
const denied=scout.demo().bundle.find(x=>x.artifact_id==='sky:dataset')
assert.equal(denied.status,'blocked')
assert.equal(forge.plan(denied,{n:100,version:'1',binary:[]}).questions.length,0)
assert.equal(budget.plan({...cfg,rights:denied.payload.rights}).payload.decision,'BLOCK_SOURCE')
const s=science.demo(),v=story.demo(),metrics=require('../../learning/index.cjs').demo(v.beats).metrics
const bundle=[...s.bundle,...v.beats,...metrics,...post.questions,post.profile]
check(bundle)
const ids=science.affected(bundle,'bikes:c1')
assert.deepEqual(ids.sort(),['bikes:c1','bikes:pair-v',...v.beats.map(x=>x.artifact_id),...metrics.map(x=>x.artifact_id)].sort())
const changed=structuredClone(bundle)
const claim=changed.find(b=>b.artifact_id==='bikes:c1')
claim.revision++
claim.payload.statement='Corrección sintética sin aprobación'
assert(validate(changed,registry).some(e=>e.includes('bad reference')))
assert.equal(science.check(changed.slice(0,s.bundle.length),s.ledger).decision,'restrict')
console.log(JSON.stringify({nullExample:dry.status,temporal:limited.gates,rights:'blocked',invalidationIncludingClaim:ids.length,unrelatedPreserved:true,publish:false}))
