'use strict'
const assert=require('node:assert/strict')
const {positive,negative}=require('./transfer.cjs'),science=require('./science/index.cjs')
const d=science.demo().ledger
const old=s=>/\b(causa|provoca|causes|caused|causó|provocó)/iu.test(s)
const current=statement=>science.audit({...d,statement,causal:false}).issues.some(i=>i.code==='causality')
function measure(test){
 const fn=positive.filter(s=>!test(s)),fp=negative.filter(test)
 const tp=positive.length-fn.length,tn=negative.length-fp.length
 return {tp,tn,fp,fn,precision:tp/(tp+fp.length),recall:tp/positive.length,f1:2*tp/(2*tp+fp.length+fn.length)}
}
assert.equal(new Set([...positive,...negative]).size,32)
const before=measure(old),after=measure(current)
console.log(JSON.stringify({before,after,threshold:after.precision>=.8&&after.recall>=.8&&after.f1-before.f1>=.1,promotion:false},null,2))
