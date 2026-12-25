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

const guide='../../../.claude/skills/guion/SKILL.md'
const chapters='capitulos/SKILL.md', parts='capitulos/partes/SKILL.md'
for(const text of [
 'Revisa el guion de vídeo','Mejora el cierre del episodio','Revisa la locución',
 'Propón un gancho para este video','Cronometra el libreto','Prepara el teleprompter',
 'Ajusta la escaleta','Acorta la apertura del video','Reescribe los guiones'
]){
 const r=route(text)
 assert.equal(r.key,'P05',text)
 assert(!r.authorize&&!r.execute)
 assert(r.read.includes(chapters)&&r.read.indexOf(guide)>r.read.indexOf(chapters),text)
}
const divide=route('Divide el guion en partes')
assert.deepEqual(divide.read.filter(p=>[guide,chapters,parts].includes(p)),[chapters,parts,guide])
for(const item of [guide,chapters,parts])assert(fs.statSync(path.join(__dirname,'..',item)).isFile())
assert(route('Organiza los capítulos del episodio').read.includes(chapters))
assert(route('Divide el video en partes').read.includes(parts))
for(const text of [
 'Guion docente de una clase','Explícame el PCA','Publica el video','Revisa un script de Python',
 'Aprueba el guion','Revisa el guion con ojos frescos','Locución temporal del animatic',
 'Divide el video en partes','Haz el primer corte','Efectos para la escena','P05'
])assert(!(route(text).read||[]).includes(guide),text)
for(const text of ['Publica el video','Aprueba el guion'])assert.equal(route(text).key,'stop')
assert.equal(route('Escribe un guion docente para mi clase').key,'clarify')

const fec='../../../.claude/skills/guion/references/futuro-en-construccion.md'
const montage='../../../.claude/skills/planear-montaje/SKILL.md'
for(const item of [fec,montage])assert(fs.statSync(path.join(__dirname,'..',item)).isFile())
for(const text of ['Prepara el guion del episodio de bicicletas','Acorta el libreto de básquetbol',
 'Haz el siguiente episodio al estilo de Futuro en Construcción']){
 const r=route(text)
 assert(r.read.indexOf(fec)>r.read.indexOf(chapters)&&r.read.indexOf(guide)>r.read.indexOf(fec))
}
const media=route('Relaciona el guión con la multimedia necesaria')
assert(media.key==='P09'&&media.read.includes(montage)&&!media.execute&&!media.authorize)
for(const text of ['Guion docente de una clase','Aprueba el guion','P05','Revisa un script de Python']){
 assert(!(route(text).read||[]).includes(fec))
}
