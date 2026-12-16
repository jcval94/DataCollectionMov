'use strict'
// Optional audit of one binary observation per eligible unit. No imputation.
const {audit}=require('./index.cjs')
const text=x=>typeof x==='string'&&x.trim().length>0
const key=x=>x.normalize('NFC').trim()
function recount(d,extract){
 const base=audit(d)
 const issues=[...base.issues]
 function block(code,repair){
   issues.push({code,repair,severity:'block',evidence:d?.evidence_id??null})
 }
 const result=stats=>({...base,issues,stats,decision:issues.length?'restrict':'review',publish:false})
 if(!extract||!['source','question_id','evidence_id','revision','unit','plan'].every(k=>extract[k]===d?.[k])){
   block('extract_version','Match source, unit, frozen plan, question and evidence revision.')
   return result(null)
 }
 const {rows}=extract
 if(!Array.isArray(rows)||!rows.length||!rows.every(r=>text(r?.id)&&[true,false,null].includes(r.value))){
   block('extract_format','Provide all eligible IDs with true, false or null.')
   return result(null)
 }
 const ids=new Set(rows.map(r=>key(r.id)))
 if(ids.size!==rows.length){
   block('extract_duplicate','Resolve repeated observations before counting.')
   return result(null)
 }
 const observed=rows.filter(r=>r.value!==null)
 const missing=rows.length-observed.length,hits=observed.filter(r=>r.value).length
 const stats={eligible:rows.length,observed:observed.length,hits,missing,
   lower:hits/rows.length,upper:(hits+missing)/rows.length}
 const reported=new Set(Array.isArray(d?.units)?d.units.filter(text).map(key):[])
 if(d?.n!==observed.length||reported.size!==observed.length||observed.some(r=>!reported.has(key(r.id))))
   block('extract_cohort','Reconcile observed IDs and the analysis denominator.')
 if(d?.hits!==hits)block('extract_hits','Recompute positive observations from the extract.')
 if(missing)block('extract_missing','Report both extreme bounds and assess selection before interpreting the full frame.')
 return result(stats)
}
module.exports={recount}
