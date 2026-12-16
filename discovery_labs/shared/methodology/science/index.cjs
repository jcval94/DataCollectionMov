'use strict';
const {diagnose}=require('./causality.cjs');
const {screen}=require('./effect.cjs');
const {createHash}=require('node:crypto');
const {validate}=require('../validate.cjs');
const registry=require('../contracts.json');
const hash=data=>createHash('sha256').update(JSON.stringify(data)).digest('hex');
const text=x=>typeof x==='string'&&x.trim().length>0;
const count=x=>Number.isSafeInteger(x)&&x>0;

// One dossier per assertion. Metadata are assertions to verify independently.
function audit(d){
 const issues=[];
 const flag=(code,repair)=>issues.push({code,repair,evidence:d?.evidence_id??null,severity:'block'});
 if(!d||!['question_id','evidence_id','source','plan','code','output','statement','falsifier','unit','baseline'].every(k=>text(d[k]))
    ||!count(d.revision)||!Array.isArray(d.limitations)||!d.limitations.length||!d.limitations.every(text))
    flag('provenance','Recover dated plan, unit, code, result and versioned source.');
 if(!d||!Array.isArray(d.units)||!d.units.length||!d.units.every(text)) flag('units','Supply effective units.');
 else {
   if(new Set(d.units.map(u=>u.normalize("NFC").trim())).size!==d.units.length) flag('dependence','Aggregate repeated units or model dependence.');
   if(d.n!==d.units.length||!Number.isSafeInteger(d.hits)||d.hits<0||d.hits>d.n||
       !Number.isFinite(d.rate)||Math.abs(d.rate-d.hits/d.n)>1e-9)
     flag('denominator','Rebuild the fraction after exclusions.');
 }
 if(d?.generalizes!==false) flag('scope','Restrict to observed frame pending coverage review.');
 if(d?.revoked!==undefined&&d.revoked!==false) flag('revoked','Resolve revocation against the original revision.');
 if(d?.synthetic===false&&/synthetic|sint[eé]tic|simula(?:tion|ci[oó]n)/iu.test(d.source)) flag('promotion','A synthetic source cannot support real claims.');
 const language=screen(d);
 if(language.verify_attribution) flag('attribution','Verify the original quotation, speaker and context. A citation alone cannot establish an effect.');
 if(language.requires_identification) flag('causality',language.repair);
 if(d?.synthetic!==false&&d?.status!=='simulation') flag('promotion','Label simulation explicitly.');
 if(d?.barOrigin!==undefined&&d.barOrigin!==0) flag('axis','Start lengths at zero.');
 if(!['description','prediction','confirmation'].includes(d?.mode)) flag('mode','Specify scope.');
 if(d?.mode!=='prediction'&&d?.predict!==undefined) flag('mode_prediction','Reconcile predictive fields with the declared scope.');
 if(d?.mode!=='confirmation'&&['p','reject','tests','alpha'].some(k=>Object.hasOwn(d??{},k))) flag('mode_inference','Separate exploratory estimates from confirmation.');
 if(d?.mode==='prediction'){
   const p=d.predict;
   if(!p||!Array.isArray(p.offsets)||!p.offsets.length||p.offsets.some(t=>!Number.isFinite(t)||t>0))
     flag('leakage','Require as-of availability for every feature.');
   if(!p||!Number.isFinite(p.trainEnd)||!Number.isFinite(p.testStart)||p.trainEnd>=p.testStart||
      p.sharedGroups!==0||p.tunedOnTest!==false) flag('split','Reserve later independent groups before tuning.');
 }
 if(d?.mode==='confirmation'){
   if(d.correction!==undefined&&d.correction!=='bonferroni') flag('correction','Only Bonferroni is supported by this adapter.');
   if(d.frozenBefore!==true||d.independent!==true) flag('harking','Retain as exploratory pending independent replication.');
   if(!count(d.tests)||!Number.isFinite(d.p)||d.p<0||d.p>1||!Number.isFinite(d.alpha)||d.alpha<=0||d.alpha>=1)
     flag('inference','Supply family size and prespecified alpha.');
   else if(d.reject!==false&&d.p>d.alpha/d.tests) flag('multiplicity','Withdraw rejection under Bonferroni.');
   else if(d.reject===false&&d.p<=d.alpha/d.tests) flag('decision','Resolve inconsistent test decision or document abstention separately.');
   else if(typeof d.reject!=='boolean') flag('decision','Declare rejection explicitly.');
 }
 return {decision:issues.length?'restrict':'review',issues,language,publish:false};
}
function affected(bundle,id){
 const ids=new Set([id]);
 for(let n=-1;n!==ids.size;){
   n=ids.size;
   for(const a of bundle) if(Object.keys(registry.references[a.artifact_type]||{})
     .some(k=>[a.payload[k]].flat().some(i=>ids.has(i)))) ids.add(a.artifact_id);
 }
 return [...ids];
}
function summarize(rows){
 const good=rows.length&&new Set(rows.map(r=>r.station)).size===rows.length&&
   rows.every(r=>count(r.station)&&[0,1].includes(r.h8)&&[0,1].includes(r.h9));
 if(!good) throw Error('incomplete or duplicate station');
 return {n:rows.length,a:rows.filter(r=>r.h8).length,b:rows.filter(r=>r.h9).length,
   both:rows.filter(r=>r.h8&&r.h9).length};
}
function claimFor({n,a,b,both}){
 return 'En la simulación hay bicis en '+a+' de '+n+' estaciones a las 8 y '+b+' de '+n+
   ' a las 9, pero solo '+both+' tienen bicis a ambas horas.';
}
function fixture(){
 const sample=Array.from({length:10},(_,i)=>({station:i+1,h8:Number(i<6),h9:Number(i>=4)}));
 const stats=summarize(sample), statement=claimFor(stats);
 const source='synthetic-original',limitations=['Dos cortes ficticios. No conocemos viajes ni demanda.'];
 const make=(artifact_type,id,owner,payload)=>({schema_version:'1.0.0',episode_id:'bikes',artifact_type,
   artifact_id:'bikes:'+id,revision:1,owner,status:'draft',synthetic:true,payload});
 const dossier={question_id:'bikes:pairq',evidence_id:'bikes:pair-e',revision:1,source,plan:'paired v1',
   code:'science/index.cjs#summarize',output:hash(stats),statement,falsifier:'Recontar estaciones emparejadas',
   unit:'estación',baseline:'08 h',limitations,units:sample.map(r=>String(r.station)),n:10,hits:2,rate:.2,
   generalizes:false,causal:false,synthetic:true,status:'simulation',mode:'description',barOrigin:0};
 const bundle=[
   make('dataset_profile','paired','P01',{sample,unit:dossier.unit,fields:Object.keys(sample[0]),source,limitations,rights:'usable'}),
   make('question','pairq','P02',{question:'¿El mismo total significa que puedes volver al mismo lugar?',dataset_id:'bikes:paired',
     model_id:'M01',statistical_test:'McNemar exacto para pares discordantes (solo plan)',baseline:'08 h',stage:'O1',
     e1:{criteria:{contrast:1,human:1,visual:1,null:1},reasons:['Fixture de pares, sin inferencia ni entrenamiento']}}),
   make('evidence','pair-e','P03',{question_id:dossier.question_id,source,result:JSON.stringify(stats),limitations,
     evidence_state:'provisional'}),
   make('claim','c1','P03',{evidence_id:dossier.evidence_id,statement,epistemic_status:'hypothesis',allowed_use:'internal'}),
   make('visual','pair-v','P04',{claim_id:'bikes:c1',kind:'simulation',purpose:'Contrastar totales con pares',source})
 ];
 const ledger={...dossier,claim_id:'bikes:c1',question_hash:hash(bundle[1]),dataset_hash:hash(sample),evidence_hash:hash(bundle[2]),scenes:[]};
 return {bundle,ledger};
}
function demo(){
 const {bundle,ledger}=fixture();
 return {bundle,ledger,review:check(bundle,ledger),concepts:require('./visual.cjs').concepts(ledger)};
}
function check(bundle,l){
 const errors=validate(bundle,registry);
 if(errors.length) return {decision:'restrict',errors,publish:false};
 const get=id=>bundle.find(x=>x.artifact_id===id);
 // Regenerate trusted synthetic inputs. Never trust a caller-supplied hash alone.
 const expected=fixture();
 if(!l||expected.bundle.some(a=>!get(a.artifact_id)||hash(a)!==hash(get(a.artifact_id)))||
    Object.keys(expected.ledger).some(k=>k!=='scenes'&&
      (!Object.hasOwn(l,k)||JSON.stringify(l[k])!==JSON.stringify(expected.ledger[k]))))
   return {decision:'restrict',errors:['fixture pin mismatch'],publish:false};
 const c=get(l.claim_id),e=get(l.evidence_id),q=get(l.question_id),p=get(q?.payload.dataset_id);
 if(!c||!e||!q||!p||c.payload.evidence_id!==l.evidence_id||e.payload.question_id!==l.question_id||
   e.revision!==l.revision||hash(e)!==l.evidence_hash||e.payload.source!==l.source||
   hash(e.payload.limitations)!==hash(l.limitations)||c.payload.statement!==l.statement||l.synthetic!==c.synthetic||
   hash(p.payload.sample)!==l.dataset_hash||[c,e,q,p].some(a=>a.status!=='draft')||l.revoked)
   return {decision:'restrict',errors:['stale or revoked chain'],publish:false};
 try {
   const stats=summarize(p.payload.sample);
   if(!c.synthetic||claimFor(stats)!==l.statement||JSON.stringify(stats)!==e.payload.result||
      stats.both!==l.hits||stats.n!==l.n||hash(stats)!==l.output) throw Error();
 } catch {return {decision:'restrict',errors:['unsupported or inconsistent paired fixture'],publish:false};}
 return audit(l);
}
module.exports={diagnose,audit,demo,check,affected,summarize};
if(require.main===module){
 const arg=process.argv[2];
 if(arg==='--html') console.log(require('./visual.cjs').render(demo()));
 else {
   const result=arg?audit(JSON.parse(require('node:fs').readFileSync(arg,'utf8'))):demo();
   console.log(JSON.stringify(result,null,2));
   if((result.review??result).decision!=='review') process.exitCode=1;
 }
}
