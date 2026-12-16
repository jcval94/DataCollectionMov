'use strict';
const assert = require('node:assert/strict');
const {schema_version} = require('../contracts.json');
const words = x => typeof x === 'string' && x.trim().length > 0;
const dimensions = ['curiosity','surprise','originality','visual','human','relevance','teaching'];
const routes = {
  outreach: ['intuition'],
  business: ['decisionMaker','options','metric'],
  mexico: ['beneficiary','place','actor']
};
const points = (scores,weights) =>
  Math.round(50*scores.reduce((s,x,i)=>s+x*weights[i],0)/weights.reduce((a,b)=>a+b));
function assess(x){
  assert(words(x.id) && /^[a-z][a-z0-9-]*$/.test(x.id));
  assert(typeof x.synthetic==='boolean' && Object.hasOwn(routes,x.route));
  assert([x.audience,x.context,x.risk,x.promise,...routes[x.route].map(k=>x[k])].every(words));
  assert(/^¿.+\?$/.test(x.promise) && Array.isArray(x.visuals) && x.visuals.length===2 &&
    x.visuals.every(words) && new Set(x.visuals.map(v=>v.trim())).size===2);
  assert(['low','medium','high','unknown'].includes(x.effort));
  const scores=dimensions.map(k=>{
    const {value,reason}=x.ratings[k];
    assert([0,1,2].includes(value)&&words(reason),k);
    return value;
  });
  const potential_score=points(scores,[2,1,1,1,2,1,1]);
  const equal=points(scores,scores.map(()=>1));
  const p=x.dataset;
  const blockers=[];
  if (!p) blockers.push('Documentar fuente y perfil antes de P02');
  else {
    assert(['usable','reference_only','prohibited','unknown'].includes(p.rights));
    assert([p.source,p.unit,p.coverage].every(words));
    for(const a of [p.fields,p.limitations]) assert(Array.isArray(a)&&a.length&&a.every(words));
    assert(new Set(p.fields).size===p.fields.length);
    assert(Array.isArray(p.sample) && p.sample.every(row=>row && !Array.isArray(row) &&
      Object.keys(row).length===p.fields.length && p.fields.every(k=>Object.hasOwn(row,k))));
    assert(p.size===null || Number.isSafeInteger(p.size)&&p.size>=p.sample.length);
    if(!words(p.access_ref)||!p.sample.length) blockers.push('Falta prueba de acceso');
    if(!words(p.rights_ref)||p.rights!=='usable') blockers.push('Derechos pendientes o insuficientes');
    if(p.complete!==true || !p.size) blockers.push('Cobertura o tamaño insuficiente');
  }
  if(x.effort==='unknown') blockers.push('Acotar esfuerzo');
  if(x.science!==true) blockers.push('Justificar contraste factible');
  if(x.audiovisual!==true) blockers.push('Falta alternativa audiovisual viable');
  const reject=p?.rights==='prohibited'||Math.max(equal,potential_score)<50||!scores[0]&&!scores[4];
  const feasibility=reject?'discarded':blockers.length||Math.min(equal,potential_score)<70?'conditional':'strong';
  const reasons=[...blockers];
  if(reject) reasons.push(p?.rights==='prohibited'?'Fuente prohibida':'Replantear el interés humano o la curiosidad');
  else if(Math.min(equal,potential_score)<70) reasons.push('Afinar promesa o verificar sensibilidad');
  if(!reasons.length) reasons.push('Promesa defendible con recursos declarados. Revisar fuentes manualmente');
  const {dataset,...card}=x;
  const result={...card,potential_score,equal,feasibility,reasons};
  const draft={episode_id:x.id,revision:1,owner:'P01',schema_version,synthetic:x.synthetic,status:'draft'};
  if(blockers.length||reject) Object.assign(draft,{status:"blocked",blocked_reason:reasons.join(". ")});
  const dataset_id=x.id+':dataset';
  const bundle=p?[
    {...draft,artifact_id:dataset_id,artifact_type:'dataset_profile',payload:p},
    {...draft,artifact_id:x.id+':candidate',artifact_type:'episode_candidate',
      payload:{dataset_id,promise:x.promise,potential_score,audience:x.audience,feasibility}}
  ]:[];
  return {result,bundle};
}
function rank(input){
  assert(input.version==='0.1.0'&&Array.isArray(input.cards)&&input.cards.length);
  assert(new Set(input.cards.map(x=>x.id)).size===input.cards.length);
  const rows=input.cards.map(assess);
  const order=['strong','conditional','discarded'];
  const sortBy=k=>rows.map(r=>r.result).sort((a,b)=>order.indexOf(a.feasibility)-
    order.indexOf(b.feasibility)||b[k]-a[k]||a.id.localeCompare(b.id,'en'));
  const ranking=sortBy('potential_score');
  return {version:input.version,ranking,equalOrder:sortBy('equal').map(x=>x.id),
    shortlist:ranking.filter(r=>r.feasibility==='strong').map(r=>r.id),
    bundle:rows.flatMap(r=>r.bundle)};
}
function demo(){return rank(require('./examples.json'));}
module.exports={rank,demo};
if(require.main===module) console.log(JSON.stringify(process.argv[2]?
  rank(JSON.parse(require('node:fs').readFileSync(process.argv[2],'utf8'))):demo(),null,2));
