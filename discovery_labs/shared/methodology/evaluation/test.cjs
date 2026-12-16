'use strict'
const {execFileSync}=require('node:child_process')
const assert=require('node:assert/strict')
const read=file=>JSON.parse(execFileSync(process.execPath,[require.resolve('../'+file)],{encoding:'utf8'}))
const study=read('holdout.cjs'),transfer=read('transfer-test.cjs')
assert.equal(study.P02.now.length,6)
assert(study.P02.now.every(r=>r.pass))
assert(!study.promotion&&!transfer.promotion)
assert(study.P03.now.f1>=.9 && transfer.after.f1>=.72,'regression: inspect individual errors')
console.log(JSON.stringify({domainChecks:6,firstSetAfterTuning:study.P03.now.f1,transfer:transfer.after.f1,
  transferThresholdMet:transfer.threshold,publication:false}))
require('./score.cjs')
