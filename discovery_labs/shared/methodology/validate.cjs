"use strict";
const {isDeepStrictEqual}=require("node:util");
const {summarize}=require("./optimizer/ledger.cjs");
// P00 boundary validation; zero external dependencies.
function validate(bundle, registry) {
 const nonblank=v=>typeof v==="string"&&!!v.trim();
 const names=a=>Array.isArray(a)&&a.length>0&&a.every(nonblank)&&new Set(a.map(x=>x.trim())).size===a.length;
 const scores=o=>typeOK(o,"object")&&Object.keys(o).length>0&&Object.keys(o).every(nonblank)&&Object.values(o).every(Number.isFinite);
 const errors=[]; const byId=new Map();
 const typeOK=(v,t)=>t==="string"?nonblank(v):t==="array"?Array.isArray(v):t==="object"?v!==null&&typeof v==="object"&&!Array.isArray(v):t==="integer"?Number.isSafeInteger(v):t==="number"?typeof v==="number"&&Number.isFinite(v):t==="nullable_number"?v===null||(typeof v==="number"&&Number.isFinite(v)):typeof v===t;
 if(!Array.isArray(bundle))return ["bundle: expected array"];
 if(!bundle.length)return ["empty bundle"];
 for(const x of bundle){
  if(!x||typeof x!=="object"||Array.isArray(x)){errors.push("invalid artifact");continue;}
  const p=x.payload;const id=nonblank(x.artifact_id)?x.artifact_id:"?";const err=m=>errors.push(id+": "+m);
  for(const [k,t] of Object.entries(registry.envelope))if(!typeOK(x[k],t))err("invalid "+k);
  if(x.schema_version!==registry.schema_version)err("unsupported schema version");
  if(typeof x.episode_id!=="string"||! /^[a-z][a-z0-9-]*$/.test(x.episode_id)||typeof x.artifact_id!=="string"||!x.artifact_id.startsWith(x.episode_id+":")||! /^[a-z][a-z0-9-]*:[a-z0-9][a-z0-9-]*$/.test(x.artifact_id))err("invalid scoped id");
  if(byId.has(id))err("duplicate id");else byId.set(id,x);
  if(!Number.isSafeInteger(x.revision)||x.revision<1)err("invalid revision");
  if(!registry.input_statuses.includes(x.status)||Object.hasOwn(x,"approval_ref"))err("approval authority external; invalid status");
  if(!nonblank(x.artifact_type)) {err("invalid artifact type");continue;}
  if(x.status==="blocked"&&!nonblank(x.blocked_reason))err("missing blocked reason");
  if(x.status==="approved"&&(x.synthetic||typeof x.approval_ref!=="string"||!x.approval_ref.trim()))err("approval authority missing or synthetic");
  const def=Object.hasOwn(registry.types,x.artifact_type)?registry.types[x.artifact_type]:null;if(!def){err("unknown artifact type");continue;}
  if(!def.owner.split("/").includes(x.owner))err("invalid owner");
  if(!typeOK(p,"object"))continue;
  for(const [k,t] of Object.entries(def.required))if(!typeOK(p[k],t))err("invalid payload."+k);
  if(Object.entries(def.required).some(([k,t])=>!typeOK(p[k],t)))continue;
  if("limitations" in p&&!names(p.limitations))err("invalid limitations");
  if(x.artifact_type==="dataset_profile"){
   if(!names(p.fields)||(!p.sample.length&&x.status!=="blocked")||p.sample.some(row=>
    !typeOK(row,"object")||Object.keys(row).length!==p.fields.length||
    !p.fields.every(f=>Object.hasOwn(row,f)&&(row[f]===null||nonblank(row[f])||Number.isFinite(row[f])||typeof row[f]==="boolean"))
   ))err("invalid sample or fields");
   if(p.rights!=="usable"&&x.status!=="blocked")err("dataset rights unresolved");
  }
  if(x.artifact_type==="question"&&(!scores(p.e1.criteria)||Object.keys(p.e1.criteria).length!==4||!names(p.e1.reasons)))err("invalid E1");
  if(x.artifact_type==="evaluation"&&(!scores(p.criteria)||p.independent))err("invalid criteria or self-certified independence");
  if(x.artifact_type==="beat"&&!names(p.claim_ids))err("invalid claims");
  if(x.artifact_type==="evidence"&&!["provisional","insufficient","disputed"].includes(p.evidence_state))err("external evidence review required");
  if(x.artifact_type==="claim"&&(!["hypothesis","interpretation","uncertainty","preliminary","prohibited"].includes(p.epistemic_status)||p.allowed_use!=="internal"))err("invalid claim authority");
  if(x.artifact_type==="visual"&&!["evidence","illustration","simulation","reconstruction"].includes(p.kind))err("invalid visual kind");
  if(x.artifact_type==="media"&&p.automatic_use)err("automatic media use requires external review");
  const rights=["usable","reference_only","unknown","prohibited"];
  if(["media","dataset_profile"].includes(x.artifact_type)&&!rights.includes(p.rights))err("invalid rights status");
  if(x.artifact_type==="media"&&p.automatic_use&&(p.rights!=="usable"||typeof p.rights_ref!=="string"||!p.rights_ref.trim()))err("automatic media without rights evidence");
  if(x.artifact_type==="question"){
   if(!["O1","O2","O3"].includes(p.stage))err("invalid research stage");
   if(["O2","O3"].includes(p.stage)&&!nonblank(p.trigger))err("missing conditional trigger");
  }
  if(x.artifact_type==="beat"&&(!(p.start_s>=0&&p.end_s>p.start_s)||!["estimated","recorded"].includes(p.timing)))err("invalid beat timing");
  if(x.artifact_type==="metric"&&!(p.denominator>0))err("invalid denominator");
  if(x.artifact_type==="metric"&&x.synthetic&&p.observed)err("synthetic metric marked observed");
  if(x.artifact_type==="budget_usage"){
   try{
    if(p.ledger_version!=="1.0.0"||p.policy.episode_id!==x.episode_id||
      !isDeepStrictEqual(JSON.parse(JSON.stringify(summarize(p.policy,p.events))),p.totals))
      err("invalid budget usage binding or totals");
   }catch{err("invalid budget usage ledger");}
  }
  if(x.artifact_type==="budget"&&(!(p.max_attempts>0)||(p.cost_actual!==null&&p.cost_actual<0)))err("invalid budget");
  if(x.artifact_type==="episode_candidate"&&!(p.potential_score>=0&&p.potential_score<=100))err("invalid score");
 }
 for(const x of bundle){
  if(!x||!typeOK(x.payload,"object")||!nonblank(x.artifact_type))continue;
  const refs=Object.hasOwn(registry.references,x.artifact_type)?registry.references[x.artifact_type]:{};
  const pins=x.ref_revisions===undefined?{}:x.ref_revisions;
  if(!typeOK(pins,"object")){errors.push("invalid pins");continue;}
  const seen=new Set();
  for(const [key,targetType] of Object.entries(refs)){
   const ids=Array.isArray(x.payload[key])?x.payload[key]:[x.payload[key]];
   for(const id of ids){
    seen.add(id);
    const y=byId.get(id);
    if(!nonblank(id)||!y||y===x||y.synthetic!==x.synthetic||y.episode_id!==x.episode_id||
       (y.status==="blocked"&&x.status!=="blocked")||
       (targetType!=="*"&&y.artifact_type!==targetType)||
       (targetType==="*"&&y.artifact_type==="evaluation")||
       y.revision!==(Object.hasOwn(pins,id)?pins[id]:1))
       errors.push("bad reference "+key);
   }
  }
  if(Object.keys(pins).some(k=>!seen.has(k)))errors.push("unused reference pin");
 }
 return errors;
}
function selfTest(registry,fixtures,onBundle) {
 const checks=[];const clone=x=>JSON.parse(JSON.stringify(x));const check=(label,condition)=>{checks.push({label,pass:!!condition});};
 check("six valid fixture profiles",fixtures.length===6&&validate(fixtures,registry).length===0);
 const mutate=(label,fn,needle)=>{const b=clone(fixtures);fn(b);check(label,validate(b,registry).some(e=>e.includes(needle)));};
 mutate("duplicate ID",b=>b.push(clone(b[0])),"duplicate id");
 mutate("wrong version",b=>b[0].schema_version="2.0.0","unsupported schema version");
 mutate("wrong type",b=>b[0].payload.fields="bad","invalid payload.fields");
 mutate("synthetic approval",b=>{b[0].status="approved";b[0].approval_ref="fiction";},"approval authority");
 mutate("blocked reason required",b=>delete b[4].blocked_reason,"missing blocked reason");
 mutate("wrong owner",b=>b[0].owner="P09","invalid owner");
 mutate("wrong scoped ID",b=>b[0].artifact_id="other:dataset","invalid scoped id");
 mutate("bad rights",b=>b[0].payload.rights="maybe","invalid rights");
 mutate("prototype-name artifact type rejected",b=>b[0].artifact_type="__proto__","unknown artifact type");
 mutate("null artifact rejected",b=>b.push(null),"invalid artifact");
 check("non-array bundle rejected",validate({},registry).includes("bundle: expected array"));
 const item=(type,id,owner,payload)=>({schema_version:"1.0.0",artifact_type:type,artifact_id:"paint:"+id,episode_id:"paint",revision:1,owner,status:"draft",synthetic:true,payload});
 const q=item("question","q1","P02",{dataset_id:"paint:dataset",question:"synthetic test",model_id:"M01",statistical_test:"permutation",baseline:"frequency",stage:"O1",e1:{criteria:{clarity:1,interest:1,contrast:1,null_value:1},reasons:["fixture"]}});
 const ev=item("evidence","e1","P03",{question_id:"paint:q1",source:"synthetic-original",result:"fixture only",limitations:["no science"],evidence_state:"provisional"});
 const cl=item("claim","c1","P03",{evidence_id:"paint:e1",statement:"fixture statement",epistemic_status:"hypothesis",allowed_use:"internal"});
 const vis=item("visual","v1","P04",{claim_id:"paint:c1",kind:"illustration",purpose:"explain",source:"synthetic-original"});
 const beat=item("beat","b1","P05",{claim_ids:["paint:c1"],promise:"question",payoff:"fixture",start_s:0,end_s:10,timing:"estimated"});
 const candidate=item("episode_candidate","ep1","P01",{dataset_id:"paint:dataset",audience:"general",promise:"test",potential_score:80,feasibility:"conditional"});
 const evaluation=item("evaluation","eval1","P06",{target_id:"paint:b1",criteria:{clarity:1},critical_pass:false,independent:false,baseline:"not_run"});
 const pack=item("packaging","pack1","P07",{beat_id:"paint:b1",mode:"early",title:"What if?",thumbnail_concept:"original illustration"});
 const media=item("media","m1","P09",{beat_id:"paint:b1",source:"fictional-reference",rights:"reference_only",automatic_use:false});
 const budget=item("budget","budget1","P11",{mode:"express",max_attempts:2,cost_actual:null,stop_rule:"stop if blocked"});
 const metric=item("metric","metric1","P12",{beat_id:"paint:b1",metric:"fixture_retention",value:10,unit:"percent",denominator:20,window:"synthetic",source:"fixture",observed:false});
 const full=[...fixtures,q,ev,cl,vis,beat,candidate,evaluation,pack,media,budget,metric];
 onBundle?.(full);
 check("complete 12-type synthetic exchange",validate(full,registry).length===0);
 const negative=(label,id,fn,needle)=>{const b=clone(full);fn(b.find(x=>x.artifact_id===id));check(label,validate(b,registry).some(e=>e.includes(needle)));};
 negative("unknown reference","paint:q1",x=>x.payload.dataset_id="paint:missing","bad reference");
 negative("cross episode reference","paint:q1",x=>x.payload.dataset_id="time:dataset","bad reference");
 negative("O2 without trigger","paint:q1",x=>x.payload.stage="O2","missing conditional trigger");
 negative("reference-only cannot auto-mount","paint:m1",x=>x.payload.automatic_use=true,"automatic media");
 negative("usable needs provenance","paint:m1",x=>{x.payload.rights="usable";x.payload.automatic_use=true;},"automatic media");
 negative("invalid timing","paint:b1",x=>x.payload.end_s=-1,"invalid beat timing");
 negative("metric needs denominator","paint:metric1",x=>x.payload.denominator=0,"invalid denominator");
 negative("synthetic metric is not observed","paint:metric1",x=>x.payload.observed=true,"synthetic metric marked observed");
 negative("negative resource budget","paint:budget1",x=>x.payload.cost_actual=-1,"invalid budget");
 return checks;
}
module.exports={validate,selfTest};
if(require.main===module){const fs=require("node:fs");const path=require("node:path");const load=p=>{try{return JSON.parse(fs.readFileSync(p,"utf8"))}catch{console.error(JSON.stringify({errors:["unreadable or invalid JSON"]}));process.exit(2)}};const registry=load(path.join(__dirname,"contracts.json"));const args=process.argv.slice(2);if(args[0]==="--self-test"&&args.length===1){const result=selfTest(registry,load(path.join(__dirname,"fixtures.json")));console.log(JSON.stringify(result,null,2));process.exitCode=result.every(x=>x.pass)?0:1;}else if(args[0]==="--validate"&&args.length===2){const errors=validate(load(args[1]),registry);console.log(JSON.stringify({errors},null,2));process.exitCode=errors.length?1:0;}else{console.error("Usage: node validate.cjs --self-test | --validate BUNDLE.json");process.exitCode=2;}}
