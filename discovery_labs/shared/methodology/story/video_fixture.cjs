'use strict';
// Reuse the P05 draft and P03 simulation; this fixture never issues real approvals.
const {createHash}=require('node:crypto');
const {mkdirSync,writeFileSync}=require('node:fs');
const {join}=require('node:path');
const story=require('./index.cjs');
const science=require('../science/index.cjs');
const bytes=x=>JSON.stringify(x,null,2)+'\n';
const hash=x=>createHash('sha256').update(bytes(x)).digest('hex');
const fromStory=story.demo();
const {bundle,ledger,review}=science.demo();
if(fromStory.review.hold || review.decision!=='review') throw Error('fixture regression');
const sample=bundle.find(x=>x.artifact_type==='dataset_profile').payload.sample;
const id=ledger.claim_id;
const refs=[{id,revision:1}];
const cue=(sceneId,suffix,role,claims,purpose,hint,required,alt=null)=>({
 id:sceneId+':'+suffix,role,claims,purpose,resource_hint:hint,required,alternative_cue_id:alt
});
const dataIndex=1;
const reveals=new Set([2,3,5,6]);
const scenes=fromStory.scenes.map((beat,i)=>{
 const claims=i===dataIndex||reveals.has(i)?beat.claim_ids.map(id=>({id,revision:1})):[];
 const hasChart=i===5;
 const cues=hasChart?[
   cue(beat.id,'chart','chart',claims,'Destacar el cruce de estaciones','Gráfica de barras propia a generar desde la tabla ficticia',true,beat.id+':table'),
   cue(beat.id,'table','chart',claims,'Mostrar la comparación sin animación','Tarjeta estática propia con las mismas columnas',false)
 ]:[cue(beat.id,'screen',claims.length?'evidence':'context',claims,beat.visual,
    claims.length?'Ficha propia derivada de ciencia P03; pendiente de preparar':'Ilustración original de estación; pendiente de preparar',
    i===dataIndex)];
 return {id:beat.id,anchor:beat.text.split(' ').slice(0,4).join(' '),
   intention:i===0?'apertura':i===7?'cierre':i===5?'revelacion':i===dataIndex?'seccion':'explicacion',
   visual_purpose:beat.visual,estimated_s:[beat.start_s,beat.end_s],claims,cues,
   roles:i===0?['contexto','pregunta']:i===dataIndex?['datos']:i===7?['cierre']:[],
   ...(hasChart?{chart:{tipo:'barras',titulo:'Estaciones ficticias con bici a ambas horas',
     tabla:[['Estación','8 h','9 h'],...sample.map(row=>[row.station,row.h8,row.h9])]}}:{})};
});
const scope={episode_id:'bikes-t10',synthetic:true};
const source={...scope,revision:1,language:'es-MX',status:'reviewed',
 narration:fromStory.scenes.map(beat=>beat.text).join('\n\n'),scenes};
const claims={...scope,revision:1,claims:[{...refs[0],text:ledger.statement,evidence_id:ledger.evidence_id,
 evidence_revision:ledger.revision,source:'discovery_labs/shared/methodology/science/index.cjs#fixture',
 limitations:ledger.limitations,status:'verified',allowed_use:'editorial'}]};
const pin={revision:1,approved_commit:'0'.repeat(40),ledger_sha256:hash(claims)};
const approvals={...scope,
 research:{...pin,state:'FIXTURE_RESEARCH_APPROVED',decision_ref:'fixture:T10/verify-synthetic-counts'},
 story:{...pin,state:'FIXTURE_STORY_APPROVED',decision_ref:'fixture:T10/pin-synthetic-locution',source_sha256:hash(source)}};
const destination=process.argv[2];
if(!destination||process.argv.length!==3) throw Error('usage: node video_fixture.cjs NEW_INPUT_DIR');
mkdirSync(destination);
for(const [name,data] of Object.entries({source,ledger:claims,approvals})) writeFileSync(join(destination,name+'.json'),bytes(data),{flag:'wx'});
