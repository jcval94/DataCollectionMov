'use strict'
const assert=require('node:assert/strict')
const fs=require('node:fs')
const {createHash}=require('node:crypto')
const {draw}=require('../index.cjs')
const hash=x=>createHash('sha256').update(JSON.stringify(x)).digest('hex')
const text=x=>typeof x==='string'&&x.trim().length>0
const norm=x=>x.normalize('NFKD').replace(/\p{M}/gu,'').toLowerCase().replace(/[^a-z0-9]+/g,' ').trim()
const distinct=a=>Array.isArray(a)&&a.length>0&&a.every(v=>text(v)&&norm(v))&&new Set(a.map(norm)).size===a.length
function keys(row,expected){
 assert(row&&typeof row==='object'&&!Array.isArray(row))
 assert.deepEqual(Object.keys(row).sort(),[...expected].sort())
}
const descriptions='question motivation estimand model_id method test baseline assumptions validation visual nullValue falsifier stop extension'.split(' ')
function prepare(brief,authors){
 keys(brief,['episode','dataset','synthetic','unit','context','coverage','fields','limits','instructions'])
 assert(brief.synthetic===true&&distinct(brief.fields))
 for(const k of ['episode','dataset'])assert(text(brief[k])&&/^[a-z][a-z0-9-]*$/.test(brief[k]))
 for(const k of ['unit','context','coverage','limits','instructions'])assert(text(brief[k]))
 keys(authors,['natural','surprise','wild'])
 const identities=Object.values(authors).map(a=>a.author)
 assert(distinct(identities))
 const lottery=draw(brief.episode+':'+brief.dataset,1,['ALG-17','ALG-41','ALG-65','ALG-73'])
 const owner={},cards=[]
 for(const [route,batch] of Object.entries(authors)){
   keys(batch,['author','cards'])
   assert(Array.isArray(batch.cards)&&batch.cards.length===3)
   for(const c of batch.cards){
     keys(c,[...descriptions,'fields','target'])
     assert(descriptions.every(k=>text(c[k]))&&distinct(c.fields)&&c.fields.every(k=>brief.fields.includes(k)))
     assert(/^M(0[1-9]|1[0-9]|2[0-4])$/.test(c.model_id)&&norm(c.test)!==norm(c.method))
     const predictive=['M01','M11','M12','M13','M16'].includes(c.model_id)||/\b(supervisad[oa]|predecir|prediccion|pronosticar)\b/.test(norm(c.method))
     assert(text(c.target)||(c.target===null&&!predictive))
     if(predictive)assert(/fuga|anterior|antes|al corte|disponible hasta|sin usar/.test(norm(c.target)),'document feature timing')
     const card=Object.fromEntries([...descriptions,'fields','target'].map(k=>[k,c[k]]))
     const id=hash(card).slice(0,16)
     owner[id]={route,author:batch.author}
     cards.push({id,...card})
   }
 }
 assert(distinct(cards.map(c=>c.question))&&Object.keys(owner).length===cards.length)
 cards.sort((x,y)=>x.id.localeCompare(y.id,'en'))
 const digest=hash({brief,cards})
 const first=authors.wild.cards[0]
 const validModel={'ALG-17':['M05','M06'],'ALG-41':['M21'],'ALG-65':['M21'],'ALG-73':['M17']}
 assert(first.method.includes(lottery.first)&&validModel[lottery.first].includes(first.model_id),'wrong wildcard')
 const commitment=hash({digest,lottery,assignments:Object.entries(owner)})
 return {blind:{brief,cards,digest,commitment},owner,identities,lottery}
}
module.exports={prepare}

function assess(brief,authors,red,ranking){
 const {blind,owner,identities,lottery}=prepare(brief,authors)
 assert(distinct([...identities,red.reviewer,ranking.reviewer]),'independent readers required')
 const byId=new Map(blind.cards.map(c=>[c.id,c]))
 for(const review of [red,ranking]){
   keys(review,['digest','commitment','reviewer','rows'])
   assert(review.digest===blind.digest&&review.commitment===blind.commitment,'stale review')
   assert(Array.isArray(review.rows)&&review.rows.length===byId.size&&distinct(review.rows.map(x=>x.id)))
   assert(review.rows.every(x=>byId.has(x.id)))
 }
 const checks=new Map()
 for(const r of red.rows){
   keys(r,['id','verdict','objection','stop','group'])
   assert(['keep','reject'].includes(r.verdict)&&text(r.objection)&&text(r.stop)&&text(r.group)&&norm(r.group))
   checks.set(r.id,r)
 }
 const groups=new Set(),decisions=[],shortlist=[]
 for(const r of ranking.rows){
   keys(r,['id','I','D','V','P','reason'])
   const {id,I,D,V,P,reason}=r,criteria={I,D,V,P},levels=Object.values(criteria)
   assert(levels.every(n=>[0,1,2].includes(n))&&text(reason))
   const challenge=checks.get(id),group=norm(challenge.group)
   const state=challenge.verdict==='reject'?'veto':levels.includes(0)?'incomplete':
     groups.has(group)?'duplicate':shortlist.length>=5?'reserve':'candidate'
   const e1={criteria,score:15*I+15*D+10*V+10*P,reasons:[reason,challenge.objection],review:'pending'}
   decisions.push({id,state,e1,challenge})
   if(state!=='candidate')continue
   groups.add(group)
   const c=byId.get(id)
   shortlist.push({schema_version:'1.0.0',episode_id:brief.episode,artifact_type:'question',
     artifact_id:brief.episode+':committee-'+id,owner:'P02',status:'draft',revision:1,synthetic:true,
     payload:{...c,e1,challenge,stage:'O1',status:'PLAN_ONLY',statistical_test:c.test,
       dataset_id:brief.episode+':'+brief.dataset,brief_hash:hash(brief),packet_hash:blind.digest,
       route:owner[id].route}})
 }
 return {version:'0.1.0',synthetic:true,digest:blind.digest,commitment:blind.commitment,lottery,decisions,shortlist,
   next:shortlist.length===5?'HF-00: priorizar hasta tres':'revisar vacantes sin rellenar',
   researchApproved:false,publish:false}
}
function markdown(run){
 const lines=['# ¿Qué se pierde al contar solo préstamos?','','Bibliotecas ficticias · O1 · Preguntas sin investigar',
  '','Una copia puede salir en préstamo el mismo día que vuelve. Una foto del estante al abrir puede dejar fuera parte de la historia. Elige hasta tres preguntas para discutir.','','Los préstamos no acreditan lectura. El registro no identifica personas ni demanda insatisfecha.']
 for(const [i,{payload:c}] of run.shortlist.entries()){
   lines.push('', '## '+(i+1)+'. '+c.question,'',c.motivation,'','**En pantalla** — '+c.visual,'',
     '**Si no aparece el efecto** — '+c.nullValue,'','**Objeción del revisor** — '+c.challenge.objection,'',
     '<details><summary>Diseño y límites</summary>','',c.estimand,'',c.model_id+' · '+c.method,'',
     '**Contraste independiente** — '+c.test,'','**Referencia** — '+c.baseline,'',
     '**Validación** — '+c.validation,'','**Supuestos** — '+c.assumptions,'','**Qué lo refutaría** — '+c.falsifier,'','**Criterio del autor** — '+c.stop,'','**Condición adicional del revisor** — '+c.challenge.stop,'','</details>')
 }
 return lines.join('\n')+'\n'
}
function demo(){return assess(require('./brief.json'),require('./proposals.json'),require('./refute.json'),require('./ranking.json'))}
module.exports={prepare,assess,demo}
if(require.main===module){
 const args=process.argv.slice(2)
 const read=f=>JSON.parse(fs.readFileSync(f,'utf8'))
 let output
 if(args.length===1&&args[0]==='--md')output=markdown(demo())
 else if(!args.length)output=demo()
 else if(args.length===2)output=prepare(...args.map(read)).blind
 else if(args.length===4)output=assess(...args.map(read))
 else throw Error('Expected --md, no arguments, brief authors, or brief authors refutation ranking')
 console.log(typeof output==='string'?output:JSON.stringify(output,null,2))
}
