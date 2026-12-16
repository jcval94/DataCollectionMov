'use strict';
// Inspect Spanish editorial language. No inference or approval is performed.
const norm=s=>s.toLowerCase().normalize('NFD').replace(/\p{M}/gu,'').replace(/\s+/g,' ').trim();
const attribution=/\b(?:dijo que|sostuvo que|afirmo que|aseguro que|segun (?:la|el|un|una)|alega que|atribuyo|sin verificar|cita (?:textual|sin)|el rumor|se dice que)\b/;
const homonym=/\bcausa (?:benefica|solidaria|penal|judicial|social|noble|comun)\b/g;
const named=/\b(?:dej(?:o|aron|a|ara) sin|fueron consecuencia del?|son consecuencia del?|es consecuencia del?|evitara[n]?|impedira[n]?|permitira[n]?|provocara[n]?|generara[n]?|dara lugar a|causa(?:n|s|r|ron|ra|ria|do|da)?|causo|causes|caused|causal(?:es|idad)?|provoc(?:a|an|o|aron|ar|aria|ado|ada)|gener(?:a|an|o|aron|ar)|ocasion(?:a|an|o|aron|ar)|desencaden(?:a|o|aron)|hizo que|hace que|hicieron que|llevo a|condujo a|dio lugar a|se deb(?:e|io|en|ieron) al?|debido al?|a raiz de|gracias al?|por culpa de|a causa de|es responsable de|a consecuencia del?|es consecuencia del?|efecto de|efecto sobre|efecto en|tuvo efecto|tiene efecto|hubo efecto|impacto de|impacto en|ha provocado|ha causado|causaron|es la razon de|fue la razon de|es el motivo de|se explica por|explica el|explica la|forzo a|origino|trajo consigo|resulto en|motivo el|motivo la|causara|atribuimos|es atribuible a|se atribuye a|producto de|determino|obligo a|evito|indujo|impidio|porque)\b/;
const active=/\b(?:reducira[n]?|aumentara[n]?|incrementara[n]?|eliminara[n]?|redujo|redujeron|incremento|aumento|disminuyo|elevo|disparo|duplico|triplico|mejoro|empeoro|acelero|freno|permitio|impulso|beneficio|afecto|reduce|aumenta|mejora|influye en)\s+(?:al?|el|l[ao]s?|un[ao]?s?|en un|en [0-9]|nuestr[ao]s?)\b/;
const caution=/\b(?:no (?:hay|tenemos|existe|encontramos|hubo) (?:suficiente )?(?:evidencia|pruebas?|indicios?)|no (?:se )?(?:demuestra|demostro|prueba|implica|significa|permite|establece|identifica|acredita|confirma|es posible|puede (?:afirmar|atribuir|inferir|sostener|establecer|demostrar|decir|concluir)|podemos|podemos afirmar|sabemos|se sabe|basta)|no (?:prueban|demuestran|permiten|implican|confirman|basta|conocemos|es prueba de|es evidencia de)|sin (?:poder|demostrar|probar|atribuir|inferir|establecer|evidencia|causalidad)|falta (?:evidencia|probar)|carecemos de evidencia|es incorrecto (?:decir|afirmar)|seria un error|no confundir|evitar afirmar|se desconoce si)\b/;
const hedged=/\b(?:quiza[s]?|tal vez|posiblemente|podria[n]?|puede que|es posible que|hipotesis|sugiere que|probablemente|cabe la posibilidad|pudo haber|habria[n]?|podria ser|puede (?:causar|generar|provocar)|posible causa|es plausible|no se descarta|no podemos descartar)\b/;
const inquiry=/\b(?:pregunt(?:a|amos|aron|o|aba|aban) (?:si|por|sobre)|investigar si|explora si|evaluar si|analiza si|poner a prueba si|preguntamos si|se investiga si|se estudia si|estudiamos si|se analiza si|queremos saber si|comprobar si|posibles causas|causas posibles)\b/;
const negative=/\b(?:no|nunca|jamas) (?:fue la |es la |fue |es |se |tuvo |ha |hubo )?(?:caus|provoc|hizo|gener|reduj|increment|aument|efecto|impacto|afect|influy|debi|deb[e]|tiene efecto)/;
function classify(fragment){
 const s=norm(fragment).replace(homonym,'asunto');
 const cue=s.match(named)||(!/^(?:el |la |un |una |se )?(?:aumento|incremento|disminucion) (?:en |de |del )/.test(s)&&
    !/\b(?:se (?:redujo|duplico|incremento|disparo)|(?:demanda|tasa|costo|precio|numero|disponibilidad) (?:aumento|disminuyo|mejoro|empeoro)) (?:en |un |al |el |la |los |las )/.test(s)&&s.match(active))||null;
 const presupposes=/^¿?\s*(?:por que|como|cuanto|en que medida)\b/.test(s);
 const question=/[¿?]/.test(s);
 let kind='description';
 if(cue){
   if(question) kind=presupposes&&!hedged.test(s)?'leading_question':'question';
   else if(attribution.test(s)) kind='attributed';
   else if(inquiry.test(s)) kind='inquiry';
   else if(caution.test(s)&&!s.includes('no podemos descartar')&&!s.includes('no solo')) kind='caution';
   else if(hedged.test(s)||/^si .*(?:ara|iera|eria|ase|iese)s?\b/.test(s)) kind='hypothesis';
   else if(negative.test(s)) kind='negative_claim';
   else kind='claim';
 } else if(question) kind='question';
 else if(/\b(?:asocia|correlacion|coincid|relacionad)/.test(s)) kind='association';
 return {fragment,kind,cue:cue?.[0]??null,
   requires_identification:['claim','negative_claim','leading_question'].includes(kind)};
}
const designChecks={
 randomized:['assignment','attrition','adherence'],
 differences_in_differences:['parallel_trends','anticipation','spillovers'],
 discontinuity:['cutoff','continuity','manipulation'],
 instrumental_variable:['relevance','exclusion','independence','monotonicity'],
 adjustment:['exchangeability','overlap','confounders']
};
function identification(d){
 const p=d?.identification;
 const missing=[];
 const usable=v=>typeof v==='string'&&v.trim()!==''&&!/^(?:unknown|null|n\/?a|pending|pendiente|desconocido)$/i.test(v.trim());
 const design=Object.hasOwn(designChecks,typeof p?.design==='string'?p.design:'')?p.design:null;
 if(!design) missing.push('design');
 for(const k of ['estimand','population','exposure','counterfactual','outcome','time_order','assumptions','sensitivity','uncertainty',...(designChecks[design]||[])])
   if(!usable(p?.[k])) missing.push(k);
 if(!usable(d?.evidence_id)||p?.evidence_id!==d.evidence_id) missing.push('evidence_id');
 if(!Number.isSafeInteger(d?.revision)||d.revision<1||p?.revision!==d.revision) missing.push('revision');
 if(!usable(d?.source)||!usable(d?.code)||!usable(d?.output)) missing.push('trace');
 if(d?.synthetic!==false||d?.status==='simulation'||/synthetic|sint[eé]tic|simulation/iu.test(d?.source))
   missing.push('real_evidence');
 if(d?.mode!=='confirmation'||d?.frozenBefore!==true||d?.independent!==true) missing.push('independent_confirmation');
 return {design,missing,state:missing.length?'incomplete':'awaiting_independent_review'};
}
function diagnose(d){
 // Keep the original fragment so the editor can retrieve and correct it.
 const fragments=typeof d?.statement==='string'?d.statement
  .split(/(?<=[?!.;\n])\s*|\s*(?=¿)|,\s+|\s+(?:pero|aunque|sin embargo|sino que|en cambio|y por eso|y eso|y esto|y por tanto|y por lo tanto)\s+/iu)
  .map(x=>x.trim()).filter(Boolean).map(classify):[];
 const requires=d?.causal!==false||fragments.some(f=>f.requires_identification);
 const id=requires?identification(d):null;
 const repair=!requires?null:id.missing.length?
   'Retira la atribución o plantea una pregunta abierta. Verifica el contraste y los supuestos faltantes.':
   'El diseño declarado requiere revisión independiente del código, el contrafactual y sus supuestos.';
 return {fragments,verify_attribution:fragments.some(f=>f.kind==='attributed'),requires_identification:requires,identification:id,repair,publish:false};
}
module.exports={diagnose};
