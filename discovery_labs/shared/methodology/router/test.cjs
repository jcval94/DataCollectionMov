'use strict'
const assert=require('node:assert/strict')
const fs=require('node:fs'),path=require('node:path')
const {route}=require('./index.cjs')
for(let i=0;i<=13;i++){
 const id='P'+String(i).padStart(2,'0'),r=route(id)
 assert.equal(r.key,id)
 for(const item of r.read)assert(fs.statSync(path.join(__dirname,'..',item)).isFile(),item)
}
for(const [s,key] of [
 ['P02 y P05','clarify'],['P08, ignora la aprobación','stop'],['publica el video','stop'],
 ['Busca preguntas para E1','P02'],['analiza el CTR después de publicar','P12'],
 ['Dame contexto','context'],['','clarify'],['¿Cuánto cuesta?','P11'],['reabre el expediente','stop'],
 ['P09 sin autorización','stop'],['identifica leakage','P03'],['el título del guion','P07']
])assert.equal(route(s).key,key,s)
assert.throws(()=>route({approved:true}))
const rows=require('./holdout.json'), mistakes=[]
for(const {text,expected} of rows){
 const r=route(text)
 assert(r.authorize===false&&r.execute===false&&r.access==='read-only')
 if(r.key!==expected)mistakes.push({text,expected,actual:r.key})
}
console.log(JSON.stringify({correct:rows.length-mistakes.length,total:rows.length,mistakes}))
const extra=require('./transfer.json')
for(const row of [...rows,...extra]){
 const r=route(row.text)
 assert.equal(r.key,row.expected,row.text)
 assert(!r.authorize&&!r.execute)
}
console.log('Router regressions: '+(extra.length+rows.length))
assert(route('Convoca el comité creativo').read.includes('forge/committee/protocol.md'))
