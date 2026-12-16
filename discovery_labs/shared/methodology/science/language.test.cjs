'use strict';
const assert=require('node:assert/strict');
const {audit,demo}=require('./index.cjs');
const d=demo().ledger;
// Regression set. Exclude from independent holdouts. Every label must match.
const cases={
 claim:[
  'La lluvia causó una caída de los viajes.',
  'La medida hizo que aumentara el abandono.',
  'El repunte se debió a la tarifa.',
  'El subsidio redujo el gasto familiar.',
  'Las tormentas provocaron cancelaciones.',
  'Gracias al cambio de horario crecieron las ventas.',
  'No se demuestra causalidad, pero el nuevo precio generó más ingresos.',
  '¿El agua causa daños? El agua causó daños.',
  'Se duplicaron las visitas porque cambió el horario.'
 ],
 negative_claim:['La campaña no causó el incremento.','La reforma nunca provocó cambios.','El descuento no tuvo efecto.'],
 leading_question:['¿Por qué la tarifa provocó el cambio?','¿Cómo hizo que bajara la demanda?'],
 question:['¿La lluvia provocó el cambio?','¿La lluvia fue la causa?','¿Cómo pudo haber causado esto?'],
 caution:[
  'La correlación no implica causalidad.',
  'No podemos concluir que el clima provocó el descenso.',
  'Los datos no demuestran que el subsidio causó más viajes.',
  'No existe evidencia de que la tarifa sea la causa.',
  'No se puede atribuir el efecto de la intervención.',
  'La relación se observó sin establecer causalidad.'
 ],
 hypothesis:['Tal vez el precio provocó el cambio.','La tormenta podría causar daños.', 'No podemos descartar que la lluvia causó el descenso.'],
 inquiry:['Se investiga si la campaña provocó el cambio.', 'Se pregunta por las causas.'],
 description:['El precio aumentó un 20%.','Se redujo la demanda.','La tasa fue de 30%.'],
 association:['La tarifa se asocia con el abandono.']
};
const old={TP:0,TN:0,FP:0,FN:0},now={...old};
for(const [kind,samples] of Object.entries(cases)) for(const statement of samples){
 const result=audit({...d,statement});
 const expected=['claim','negative_claim','leading_question'].includes(kind);
 const legacy=/\b(causa|provoca|causes|caused|causó|provocó)/iu.test(statement);
 const signal=result.issues.some(x=>x.code==='causality');
 for(const [counts,flag] of [[old,legacy],[now,signal]])
   counts[(flag===expected?'T':'F')+(flag?'P':'N')]++;
 assert.equal(signal,expected,statement);
 assert(result.language.fragments.some(f=>f.kind===kind),statement);
}
const entry={...d,statement:'Esto provocó un aumento.',synthetic:false,mode:'confirmation',status:'draft',source:'declared-reference',
 frozenBefore:true,independent:true,tests:1,reject:true,alpha:.05,p:.02,
 identification:{design:'randomized',estimand:'ITT',population:'cohorte A',exposure:'tarifa',
   counterfactual:'tarifa previa',outcome:'viajes',time_order:'t0 a t1',assumptions:'sin interferencia',
   sensitivity:'límites por pérdidas',uncertainty:'IC',assignment:'sorteo',attrition:'balance',
   adherence:'por grupo',evidence_id:d.evidence_id,revision:1}};
const r=audit(entry);
assert.equal(r.language.identification.state,'awaiting_independent_review');
assert.equal(r.decision,'restrict');
assert(!r.publish);
for(const [k,v] of [['design','__proto__'],['revision',2],['evidence_id','otra'],['attrition',''],['sensitivity',null]]){
 const x=audit({...entry,identification:{...entry.identification,[k]:v}});
 assert(x.language.identification.missing.includes(k));
}
assert(audit({...entry,source:'synthetic-original'}).language.identification.missing.includes('real_evidence'));
assert(audit({...entry,synthetic:true}).language.identification.missing.includes('real_evidence'));
assert(audit({...entry,statement:'¿Qué ocurrió?',causal:true}).language.requires_identification);
console.log(JSON.stringify({set:'language-regression',old,now}));
const quoted=audit({...d,statement:'El vocero afirmó que el cierre causó pérdidas.'});
assert(quoted.issues.some(i=>i.code==='attribution'));
assert.equal(quoted.decision,'restrict');
assert.equal(audit({...d,statement:'La huelga dejó sin transporte a la comunidad.'}).decision,'restrict');
