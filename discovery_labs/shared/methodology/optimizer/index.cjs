'use strict';
const assert=require('node:assert/strict');
const {schema_version}=require('../contracts.json');
const {summarize,runAttempt}=require('./ledger.cjs');
const modes={
  Express:{questions:[1,1],minutes:[3,5],goal:'Una comparación reproducible'},
  Discovery:{questions:[2,3],minutes:[8,12],goal:'Contrastar explicaciones'},
  Flagship:{questions:[3,5],minutes:[15,25],goal:'Triangular fuentes y sensibilidad'}
};
const units=['agent_h','jc_h','cpu_h','tokens','media_count','usd'];
const check=x=>assert(x===null||Number.isFinite(x)&&x>=0,'invalid resource');
function total(values){
  const sum=values.reduce((a,b)=>a+b,0);
  assert(Number.isFinite(sum));
  return values.includes(null)?null:sum;
}
function plan(x){
  assert(x.version==='0.1.0'&&Object.hasOwn(modes,x.mode));
  assert(typeof x.id==='string'&&/^[a-z][a-z0-9-]*$/.test(x.id)&&typeof x.synthetic==='boolean');
  const {max_attempts,attempts,stage,signal,phases}=x;
  assert(Number.isSafeInteger(max_attempts)&&max_attempts>0&&Number.isSafeInteger(attempts)&&attempts>=0);
  assert(['O1','O2','O3'].includes(stage)&&['null','pending','promising','error'].includes(signal));
  assert([x.source_ok,x.material_gain].every(b=>typeof b==='boolean'));
  assert(Array.isArray(phases)&&phases.length);
  const paths=new Map();
  const totals={},excess=[],unknown=[];
  for(const p of phases){
    assert(typeof p.name==='string'&&p.name.trim()&&!paths.has(p.name));
    assert(Array.isArray(p.after)&&p.after.every(k=>paths.has(k)),'order, cycle or missing phase');
    assert(['low','medium','high'].includes(p.confidence)&&typeof p.tools==='string'&&p.tools.trim());
    assert(Number.isFinite(p.elapsed_est_h)&&p.elapsed_est_h>=0);
    const prior=p.after.map(k=>paths.get(k)).sort((a,b)=>b.h-a.h)[0]||{h:0,path:[]};
    paths.set(p.name,{h:total([prior.h,p.elapsed_est_h]),path:[...prior.path,p.name]});
  }
  for(const k of ['science','rights','qa']) assert(paths.has(k));
  const critical=[...paths.values()].sort((a,b)=>b.h-a.h)[0];
  for(const u of units){
    check(x.cap[u]);
    for(const p of phases) for(const key of ['initial','actual','remaining']) check(p[key][u]);
    const sum=key=>total(phases.map(p=>p[key][u]));
    const initial=sum('initial'),actual=sum('actual'),remaining=sum('remaining');
    const projected=total([actual,remaining]);
    const lowerBound=total(phases.flatMap(p=>[p.actual[u]??0,p.remaining[u]??0]));
    totals[u]={initial,actual,remaining,projected,lowerBound,cap:x.cap[u],
      variance:initial===null||projected===null?null:projected-initial};
    if(x.cap[u]!==null && lowerBound>x.cap[u]) excess.push(u);
    if(projected===null || x.cap[u]===null) unknown.push(u);
  }
  let decision;
  if(!x.source_ok || ('rights' in x && x.rights!=='usable')) decision='BLOCK_SOURCE';
  else if(signal==='null') decision='REPORT_NULL';
  else if(excess.length) decision='REDUCE_SCOPE';
  else if(attempts>=max_attempts) decision='STOP_RETRIES';
  else if(unknown.includes('usd')||unknown.some(k=>x.cap[k]!==null)) decision='MEASURE_FIRST';
  else if(signal==='error') decision='DIAGNOSE';
  else if(signal==='promising'&&x.material_gain&&stage!=='O3') decision='REQUEST_'+(stage==='O1'?'O2':'O3');
  else decision=signal==='pending'?'REVIEW_PLAN':'DOCUMENT_LIMITS';
  const scope=x.scope??modes[x.mode];
  for(const range of [scope.questions,scope.minutes]) assert(Array.isArray(range)&&range.length===2&&
    range.every(n=>Number.isSafeInteger(n)&&n>0)&&range[1]>=range[0]);
  assert(typeof scope.goal==='string'&&scope.goal.trim());
  return {schema_version,episode_id:x.id,artifact_type:'budget',artifact_id:x.id+':budget-'+x.mode.toLowerCase(),
    revision:1,status:'draft',synthetic:x.synthetic,owner:'P11',
    payload:{mode:x.mode,max_attempts,cost_actual:totals.usd.actual,scope,stage,signal,attempts,decision,
      stop_rule:'Detener ante bloqueo, techo, nulo o falta de beneficio material. Conservar ciencia, derechos y QA.',
      totals,critical,unknown,excess,phases}};
}
function demo(){return require('./examples.json').map(plan);}
function usageBudget({policy,events,revision,synthetic}){
  assert(Number.isSafeInteger(revision)&&revision>0&&typeof synthetic==='boolean','invalid budget metadata');
  const totals=summarize(policy,events);
  return {schema_version,episode_id:policy.episode_id,artifact_type:'budget_usage',
    artifact_id:policy.episode_id+':budget-usage',revision,status:'draft',synthetic,owner:'P11',
    payload:{ledger_version:'1.0.0',policy:structuredClone(policy),events:structuredClone(events),
      totals:structuredClone(totals)}};
}
module.exports={demo,plan,runAttempt,usageBudget};
if(require.main===module) console.log(JSON.stringify(process.argv[2]?
  plan(JSON.parse(require('node:fs').readFileSync(process.argv[2],'utf8'))):demo(),null,2));
