'use strict'
const assert=require('node:assert/strict')
const {execFileSync}=require('node:child_process')
require('./defects.cjs')
const main=require('./score.cjs')
assert.deepEqual(main,require('./report.json'))
const next=JSON.parse(execFileSync(process.execPath,[require.resolve('./score.cjs'),'extra'],{encoding:'utf8'}))
assert.deepEqual(next,require('./replication.json'))
assert.equal(new Set([...require('./blind.json'),...require('./extra.json')].map(x=>x.text.toLowerCase().trim())).size,480)
assert.equal(next.replication.pending,120)
assert.equal(next.total.union.tp+next.total.union.fp,next.replication.ruleOnly.length+next.replication.priority.tp+next.replication.priority.fp)
const {combine,packet}=require('../../science/second-read.cjs')
const items=[{id:'x',text:'El taller hizo subir la demanda.'}]
const reviews=['one','two'].map(reader=>({reader,source:packet(items).digest,answers:[{id:'x',quote:'taller',reason:'lectura simulada',label:'other'}]}))
const [r]=combine(items,reviews)
assert(r.queue==='rule_only'&&r.escalate&&!r.publish&&!r.priority)
reviews[0].answers[0].label='unsure'
const [s]=combine(items,reviews)
assert(s.queue==='reader_concern'&&s.escalate&&!s.publish&&s.priority)
console.log(JSON.stringify({sentences:480,primary:main.primary,secondary:main.secondary,priorityTrial:next.replication.pass,publish:false}))
for(const lot of ['D','E','F','G']){
 const transfer=JSON.parse(execFileSync(process.execPath,[require.resolve('./transfer/run.cjs'),lot,'check'],{encoding:'utf8'}))
 console.log(JSON.stringify({lot,unique:transfer.unique,meets:transfer.union.meets,pending:transfer.pending}))
}
JSON.parse(execFileSync(process.execPath,[require.resolve('./final-audit.cjs'),'check'],{encoding:'utf8'}))

