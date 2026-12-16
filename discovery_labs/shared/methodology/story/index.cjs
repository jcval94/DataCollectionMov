'use strict';
const {createHash}=require('node:crypto');
const hash=x=>createHash('sha256').update(JSON.stringify(x)).digest('hex');
const version='0.1.0';
// fit is a declared affordance of an E2 card. Never infer truth from wording.
const catalog=[
 ['Misterio','hidden','pista → contraste → respuesta','Sin respuesta, la intriga sería artificial','curiosidad → alivio'],
 ['Mito desmontado','myth','creencia documentada → prueba → alcance','Una ausencia de significación no refuta un mito','duda → cautela'],
 ['Búsqueda','search','objeto → caminos → desenlace','Sin huellas se inventaría el recorrido','deseo → orientación'],
 ['Experimento','trial','regla → apuesta → medición','Sin control confundiríamos asociación y efecto','expectativa → ajuste'],
 ['Mundo invisible','layers','vista general → detalle → regreso','Sin escalas comparables se fabrica el giro','familiaridad → extrañeza'],
 ['Competencia','race','reglas → rivales → resultado','Sin exposición comparable el podio sería injusto','anticipación → resolución'],
 ['Simulación','sim','supuesto → ensayo → límite','Sin supuestos explícitos parece una predicción','juego → prudencia'],
 ['Investigación detectivesca','clues','versiones → descarte → pista decisiva','Una coincidencia no identifica responsables','sospecha → revisión'],
 ['Predicción','forecast','corte → pronóstico → error','Sin futuro reservado hay riesgo de fuga','confianza → calibración'],
 ['Viaje humano','consent','situación → decisión → consecuencia','Sin consentimiento expone a personas','cercanía → reflexión'],
 ['Siete actos','long','escena → apuesta → método → prueba → giro → límite → regreso','Un solo indicio no sostiene siete actos','curiosidad → tensión → eco'],
 ['Express','simple','pregunta → prueba → límite','Una disputa abierta requiere más contexto','duda → claridad']
].map(([name,fit,beats,risk,arc])=>({name,fit,beats,risk,arc}));
const string=x=>typeof x==='string' && !!x.trim();
function routes({question,cards,express=false,sensitive=false},verified=()=>false) {
 const connected=cards.filter(c=>c && c.status!=="blocked" && (c.synthetic===true||verified(hash(c))===true) && Array.isArray(c.fit) && c.fit.every(f=>catalog.some(a=>a.fit===f)) && c.question===question && string(c.id) && string(c.limit) && string(c.source) && string(c.payoff));
 const options=catalog.flatMap(a=>{
   if(express && a.fit!=='simple' || sensitive && ['race','clues','myth','hidden'].includes(a.fit)) return [];
   const c=connected.find(x=>x.fit.includes(a.fit));
   if(!c) return [];
   return [{...a,question,claim:c.id,promise:c.promise||question,limit:c.limit,source:c.source,
     plan:a.beats.split(' → ').map((role,i,list)=>({role,claim:c.id,close:i===list.length-1?c.payoff:null}))}];
 });
 return {version,status:options.length?'internal-outline':'reformular o archivar',
   excluded:cards.filter(c=>!connected.includes(c)).map(c=>c?.id??null),options:options.slice(0,3),publication:false};
}
const profiles=['curioso sin estadística','general','técnico escéptico'];
function blind(scenes,profile) {
 if(!profiles.includes(profile)) throw Error('profile');
 return {profile,screen:scenes.map(({text,visual})=>{
   if(!string(text)||!string(visual)) throw Error('visible fields must be strings');
   return {text,visual};
 })};
}
function diagnose(scenes,ids) {
 const findings=[],seen=new Set(),open=new Map();
 const flag=(s,code,fix,critical=true)=>findings.push({id:s.id,at:s.start_s,quote:s.text,code,fix,critical});
 if(!scenes.length) throw Error('empty cut');
 for(const s of scenes){
  if(!s.claim_ids?.length || s.claim_ids.some(id=>!ids.includes(id))) flag(s,'trace','vincular evidencia o cortar');
  if(!string(s.visual)) flag(s,'visual','mostrar la prueba en pantalla');
  if(seen.has(s.text)) flag(s,'repeat','unir o explicar qué cambió',false);
  seen.add(s.text);
  if(/demuestra que|provoc[óao]|caus[óao](?!\p{L})|garantiza|sin duda|nadie te cuenta|destino inevitable/iu.test(s.text)) flag(s,'certainty','revisar causalidad y certeza con P03');
  if(/p-valor|heterocedasticidad|estimador|logit|odds ratio/iu.test(s.text) || s.text.split(/\s+/).length>2.8*(s.end_s-s.start_s))
    flag(s,'load','separar la frase y mostrar una unidad concreta',false);
  if(s.close && !open.delete(s.close)) flag(s,'premature','plantear la apuesta antes de resolver');
  if(s.open){
    if(open.has(s.open)) flag(s,'duplicate','distinguir las dos promesas');
    open.set(s.open,s);
  }
 }
 for(const s of open.values()) flag(s,'unpaid','pagar en una escena identificable o retirar');
 if(!scenes[0].open) flag(scenes[0],'hook','plantear la pregunta');
 if(scenes.filter(s=>s.cta).length!==1) flag(scenes.at(-1),'cta','una acción relacionada con el cierre');
 return {findings,hold:findings.some(f=>f.critical),retention:'hipótesis sin medición',humanReview:'pending'};
}
// This method only triages objections. It cannot certify independence or E3.
function arbitrate(reports,scenes) {
 const pending=profiles.filter(p=>!reports.some(r=>r.profile===p));
 for(const r of reports) {
  if(!profiles.includes(r.profile) || !['critical','minor','clear'].includes(r.severity) ||
    !string(r.quote)||!string(r.reason)||!string(r.fix)||!scenes.some(s=>s.id===r.id&&s.text.includes(r.quote))) throw Error('review without anchor');
 }
 return {pending,escalate:reports.filter(r=>r.severity==='critical'),dispute:new Set(reports.map(r=>r.severity)).size>1,
   decision:'pendiente de revisión independiente y E3'};
}
function thumbnail(label,i) {
 if(!/^[\p{L}¿? 0-9]{1,11}$/u.test(label)) throw Error('label');
 const colors=['#94f7c7','#ffc570','#aadaff'];
 // Abstract illustration, never used as a chart.
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 180"><rect width="320" height="180" fill="#101c31"/><g stroke="'+colors[i]+'" fill="none" stroke-width="5">'+
 ['<circle cx="73" cy="90" r="40"/><path d="M102 119L136 153"/>','<path d="M25 60H120L100 40M120 118H25L45 138"/>','<circle cx="74" cy="91" r="51"/><path d="M74 50V91L104 104"/>'][i]+
 '</g><text x="226" y="100" font-family="sans-serif" font-weight="bold" font-size="24" text-anchor="middle" fill="white">'+label+'</text></svg>';
}
function pack(mode,items,scenes=[],authorized=()=>false){
 if(!['early','final'].includes(mode)||items.length<3||items.length>5||new Set(items.map(x=>x.title)).size!==items.length) throw Error('alternatives');
 return items.map(({title,label,promise,risk,audience},i)=>{
   if(![title,label,promise,risk,audience].every(string)||title.length>65||/siempre|nunca|provoca|causó|garantiza|todos|secreto|demuestra/iu.test(title+' '+label)) throw Error('unsupported promise');
   const payoff=scenes.find(s=>s.close===promise);
   const svg=thumbnail(label,i%3);
   const digest=hash({title,svg,scenes,promise});
   if(mode==='early' && (!/^¿.+\?$/u.test(title)||!label.endsWith('?'))) throw Error('question only');
   if(mode==='final' && (!payoff||scenes[0]?.open!==promise||authorized(digest)!==true)) throw Error('pending evidence or cut');
   return {title,label,svg,risk,audience,digest,promise,payoff:payoff?.id||null,mode,mobile:'revisar a 160 px',publication:false};
 });
}
const question='¿Seguirá habiendo bici en tu estación?';
const items=[
 ['¿Quedará una bici para mí?','¿AQUÍ?','Puede sugerir rastreo individual. Aclarar disponibilidad.','usuarios'],
 ['¿Mismo total, mismas estaciones?','¿IGUAL?','No contar bicis individuales.','curiosos'],
 ['¿Qué cambia en una hora?','¿AHORA?','Una hora ficticia no representa todo el día.','general']
].map(([title,label,risk,audience])=>({title,label,risk,audience,promise:'station'}));
function demo(){
 const scenes=[
  ['En esta ciudad inventada viste una bici. ¿Seguirá habiendo una cuando llegues?','Estación marcada en un mapa ficticio',{open:'station'}],
  ['Soy JC, maestro en ciencia de datos, y estos son los datos… Diez estaciones simuladas.','Diez puntos numerados'],
  ['A las ocho hay bicis en seis estaciones. Una de ellas es la tuya.','Iluminar seis estaciones a las ocho'],
  ['A las nueve volvemos a contar. Seis otra vez. ¿Entonces todo sigue igual?','Mostrar seis a las nueve',{open:'same'}],
  ['Vamos a hacer trampa con los ojos. Tapa los totales y compara cada estación.','Alinear estaciones por número'],
  ['¡Solo dos tenían bici en ambas fotos! El total escondía el cambio.','Destacar las dos coincidencias',{close:'same'}],
  ['Tu estación pudo quedar vacía. Estas fotos tampoco dicen adónde se fue cada bici.','Volver a la estación inicial',{close:'station'}],
  ['Antes de caminar, revisa tu estación. Ese seis tan tranquilizador no te lleva a casa.','Regreso al punto marcado',{cta:true}]
 ].map(([text,visual,links],i)=>({id:'bikes:s'+(i+1),start_s:i*8,end_s:i*8+8,text,visual,timing:'estimated',claim_ids:['bikes:c1'],...links}));
 const cards=[{synthetic:true,question,id:'bikes:c1',source:'science/demo@1',fit:['hidden','layers','sim','simple'],limit:'Dos cortes ficticios sin trayectorias',payoff:scenes[5].text}];
 const outline=routes({question,cards});
 const beats=scenes.map(s=>({schema_version:'1.0.0',artifact_type:'beat',artifact_id:s.id,episode_id:'bikes',owner:'P05',revision:1,status:'draft',synthetic:true,
   payload:{claim_ids:s.claim_ids,promise:s.open||question,payoff:s.text,start_s:s.start_s,end_s:s.end_s,timing:s.timing}}));
 return {synthetic:true,outline,scenes,beats,review:diagnose(scenes,['bikes:c1']),early:pack('early',items),
   finalPreview:pack('final',items,scenes,d=>fixtureDigests.includes(d)),status:'internal synthetic preview only'};
}
const fixtureDigests=['a51c580932d39b6f1ea27be9e8af8af52dd51627dab6d10b5fdcb1997456356b','12ab9181ef7a3a555263a533c9367bb72d3cdd6204d08c88e0d6d1b629314782','92996dee28db70e8426ec353cc03357dbd160bd28856d99a9df0ac9fc0da7816'];
module.exports={version,demo,catalog,routes,profiles,blind,arbitrate,diagnose,pack,items};
if(require.main===module) console.log(JSON.stringify(process.argv[2]?routes(JSON.parse(require('node:fs').readFileSync(process.argv[2]))):demo(),null,2));
