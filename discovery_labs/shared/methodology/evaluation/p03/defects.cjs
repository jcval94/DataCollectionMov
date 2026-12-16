'use strict'
const assert=require('node:assert/strict')
const {audit,demo}=require('../../science/index.cjs')
const data=demo().ledger
const predict={offsets:[0,-2],trainEnd:5,testStart:6,sharedGroups:0,tunedOnTest:false}
const designs=[
 {mode:'description'},
 {mode:'prediction',predict},
 {mode:'confirmation',independent:true,frozenBefore:true,tests:10,p:.005,alpha:.05,reject:true,correction:'bonferroni'}
]
const common=[
 ['revoked',{revoked:true}],['promotion',{synthetic:false,status:'fact'}],
 ['dependence',{units:['1',' 1 ',...data.units.slice(2)]}],
 ['causality',{statement:'La ciclovía hizo subir la demanda.'}],
 ['causality',{statement:'Usa este pase y ahorrarás dos horas.'}],
 ['axis',{barOrigin:4}],['scope',{generalizes:true}],
 ['denominator',{rate:.3}],['denominator',{hits:11,rate:1.1}],
 ['provenance',{limitations:[]}],['provenance',{falsifier:''}],
 ['provenance',{output:''}],['provenance',{revision:0}],['units',{units:[]}],
 ['promotion',{status:'approved'}]
]
const specific=[
 [['mode_prediction',{predict}],['mode_inference',{reject:true}],['mode_inference',{p:.1}],
  ['mode_inference',{tests:3}],['mode_inference',{alpha:.05}]],
 [['split',{sharedGroups:1}],['split',{tunedOnTest:true}],['split',{testStart:5}],
  ['leakage',{offsets:[1]}],['leakage',{offsets:[]}]].map(([name,patch])=>[name,{predict:{...predict,...patch}}]),
 [['correction',{correction:'unsupported'}],['harking',{independent:false}],['harking',{frozenBefore:false}],
  ['multiplicity',{p:.006}],['decision',{reject:false}]]
]
let count=0
const codes=new Set()
for(const [i,design] of designs.entries()){
 const clean={...data,...design}
 const result=audit(clean)
 assert.equal(result.decision,'review')
 assert.equal(result.publish,false)
 for(const [risk,change] of [...common,...specific[i]]){
   const r=audit({...clean,...change})
   assert(r.issues.some(x=>x.code===risk&&x.evidence===clean.evidence_id&&x.repair&&x.severity==='block'),risk)
   assert.equal(r.decision,'restrict')
   assert.equal(r.publish,false)
   codes.add(risk)
   count++
 }
}
assert.equal(count,60)
console.log(JSON.stringify({count,distinctCodes:codes.size,clean:3,publish:false}))
const {recount}=require('../../science/recount.cjs')
const {source,question_id,evidence_id,revision,unit,plan}=data
const rows=data.units.map(id=>({id,value:['5','6'].includes(id)}))
const extract={source,question_id,evidence_id,revision,unit,plan,rows}
assert.equal(recount(data,extract).decision,'review')
const altered=(index,patch)=>rows.map((r,i)=>i===index?{...r,...patch}:r)
for(const [risk,change] of [
 ['extract_version',{revision:2}],['extract_version',{unit:'otros'}],
 ['extract_cohort',{rows:altered(0,{id:'11'})}],
 ['extract_hits',{rows:altered(0,{value:true})}],
 ['extract_format',{rows:altered(0,{value:'false'})}],
 ['extract_duplicate',{rows:altered(0,{id:' 2 '})}],
 ['extract_missing',{rows:[...rows,{id:'11',value:null}]}]
]){
 const check=recount(data,{...extract,...change})
 assert(check.issues.some(x=>x.code===risk))
 assert.equal(check.decision,'restrict')
 assert(!check.publish)
 if(risk==='extract_missing')assert.deepEqual(check.stats,{eligible:11,observed:10,hits:2,missing:1,lower:2/11,upper:3/11})
}
