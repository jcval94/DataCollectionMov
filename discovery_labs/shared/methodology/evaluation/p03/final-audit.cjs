'use strict'
const assert=require('node:assert/strict')
const {createHash}=require('node:crypto')
const fs=require('node:fs')
const path=require('node:path')
const {demo}=require('../../science/index.cjs')
const {recount}=require('../../science/recount.cjs')

const here=__dirname
const transfer=path.join(here,'transfer')
const lots='DEFG'.split('')
const results=Object.fromEntries(lots.map(l=>[l,require(path.join(transfer,l+'-results.json'))]))
const manifests=Object.fromEntries(lots.map(l=>[l,require(path.join(transfer,l+'-manifest.json'))]))
const historical={
 initial360:require('./report.json').total,
 replication120:require('./replication.json').total
}
const inputs=[
 ...require('./blind.json'),...require('./extra.json'),
 ...lots.flatMap(l=>require(path.join(transfer,l+'.json')))
]
const normalize=x=>x.normalize('NFC').trim().toLowerCase()
assert.equal(inputs.length,1000)
assert.equal(new Set(inputs.map(x=>normalize(x.text))).size,1000)
assert.equal(new Set(lots.map(l=>JSON.stringify(manifests[l].engine))).size,1)

function metric(rows){
 const tp=rows.reduce((n,r)=>n+r.tp,0)
 const fn=rows.reduce((n,r)=>n+r.missed.length,0)
 const fp=rows.reduce((n,r)=>n+r.falseAlarms.length,0)
 const recall=tp/(tp+fn||1),precision=tp/(tp+fp||1)
 return {tp,fn,fp,alerts:tp+fp,recall,precision,
  f1:2*precision*recall/(precision+recall||1),
  meets:recall>=.95&&precision>=.9}
}
const methods={
 legacy:metric(lots.map(l=>results[l].legacy)),
 expanded:metric(lots.map(l=>results[l].expanded)),
 reader1:metric(lots.map(l=>results[l].readers[0])),
 reader2:metric(lots.map(l=>results[l].readers[1])),
 readersUnion:metric(lots.map(l=>results[l].priority)),
 conservativeUnion:metric(lots.map(l=>results[l].union))
}
const perLot=Object.fromEntries(lots.map(l=>[l,{
 unique:results[l].unique,legacy:results[l].legacy,expanded:results[l].expanded,
 reader1:results[l].readers[0],reader2:results[l].readers[1],
 readersUnion:results[l].priority,conservativeUnion:results[l].union,
 ruleOnly:results[l].ruleOnly,pending:results[l].pending
}]))

function trace(name,ids,values,statement,unit){
 const base=demo().ledger,hits=values.filter(Boolean).length
 const dossier={...base,question_id:`audit:${name}:q`,evidence_id:`audit:${name}:e`,
  revision:1,source:`synthetic-${name}-v1`,plan:`binary-${name}-v1`,
  code:'evaluation/p03/final-audit.cjs#trace',output:`${name}:${hits}/${ids.length}`,
  statement,falsifier:'Recontar todas las unidades del extracto congelado.',unit,
  baseline:'fixture sin promoción',limitations:['Fixture sintético; no generaliza.'],
  units:ids,n:ids.length,hits,rate:hits/ids.length,generalizes:false,causal:false,
  synthetic:true,status:'simulation',mode:'description',barOrigin:0}
 const extract={source:dossier.source,question_id:dossier.question_id,evidence_id:dossier.evidence_id,
  revision:dossier.revision,unit:dossier.unit,plan:dossier.plan,
  rows:ids.map((id,i)=>({id,value:values[i]}))}
 const result=recount(dossier,extract)
 assert.equal(result.decision,'review')
 assert.equal(result.issues.length,0)
 assert.equal(result.publish,false)
 return {name,decision:result.decision,stats:result.stats,publish:result.publish}
}
const evidenceTraces=[
 trace('categorical',['C1','C2','C3','C4','C5','C6'],[true,false,true,false,true,false],
  'En la simulación, tres de seis categorías registran el indicador.','categoría'),
 trace('temporal',['W1','W2','W3','W4','W5','W6','W7','W8'],[false,true,true,false,true,false,true,false],
  'En la simulación, cuatro de ocho cortes semanales registran el indicador.','semana'),
 trace('business',['O1','O2','O3','O4','O5','O6','O7','O8','O9','O10'],
  [true,true,false,true,false,false,true,false,true,false],
  'En la simulación, cinco de diez pedidos cumplen el indicador.','pedido')
]
const ruleOnly=[...new Set(lots.flatMap(l=>results[l].ruleOnly))]
const report={
 auditedAt:'2026-12-19',
 corpus:{total:inputs.length,historical:480,transfer:520,
  digest:createHash('sha256').update(JSON.stringify(inputs)).digest('hex'),
  unique:true,humanCertified:0,transferPending:lots.reduce((n,l)=>n+results[l].pending,0)},
 targets:{recall:.95,precision:.9},
 historical:{
  initial360:{union:historical.initial360.union,meets:historical.initial360.meets},
  replication120:{union:historical.replication120.union,meets:historical.replication120.meets},
  pooled:false
 },
 transfer:{perLot,aggregate:methods,lotsMeetingUnion:lots.filter(l=>results[l].union.meets),
  lotsFailingUnion:lots.filter(l=>!results[l].union.meets),
  ruleOnlyCount:ruleOnly.length,ruleOnly},
 secondary:{expandedF1Gain:methods.expanded.f1-methods.legacy.f1,
  requiresF1Gain:.1,requiresRecall:.8,requiresPrecision:.8,
  passesF1Gain:methods.expanded.f1-methods.legacy.f1>=.1,
  passesRecall:methods.expanded.recall>=.8,passesPrecision:methods.expanded.precision>=.8},
 evidenceTraces,
 defectHarness:{auditPerturbations:60,distinctAuditCodes:17,recountPerturbations:7,
  cleanDossiers:3,publication:false},
 reviewSample:[
  {id:'D001',reason:'regla confunde examinar un efecto con afirmarlo'},
  {id:'D024',reason:'atribución y compromiso de la voz'},
  {id:'E020',reason:'afirmación atribuida a un vecino'},
  {id:'F078',reason:'lector confunde pregunta rival con afirmación'},
  {id:'G073',reason:'asociación en tutorías sin atribución causal'},
  {id:'G086',reason:'cambio temporal débil tras una intervención'}
 ],
 conclusion:{decision:'restrict',publication:false,
  reasons:['D y F incumplen precisión por lote','la unión transfer global queda por debajo de 90% de precisión',
   'las reglas ampliadas incumplen 80% de sensibilidad','no existe validación humana']}
}
assert.equal(report.corpus.transferPending,520)
assert.deepEqual(report.transfer.lotsMeetingUnion,['E','G'])
assert.deepEqual(report.transfer.lotsFailingUnion,['D','F'])
assert.equal(report.evidenceTraces.length,3)
if(process.argv[2]==='check')assert.deepEqual(report,require('./FINAL_AUDIT.json'))
if(process.argv[2]==='write')fs.writeFileSync(path.join(here,'FINAL_AUDIT.json'),JSON.stringify(report,null,2)+'\n')
console.log(JSON.stringify(report,null,2))
