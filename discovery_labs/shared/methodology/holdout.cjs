'use strict'
// Fixed Spanish decision: flag the speaker asserting a causal link, including
// a proposed intervention with a definite outcome. Exclude questions, hypotheses,
// attributed claims not endorsed, explicit denial and mere temporal association.
// Labels concern language only, never truth, identification or publication rights.
const positive=[
 'La huelga dejó sin servicio a seis colonias.',
 'El alza del boleto redujo el número de viajes.',
 'Gracias a la nueva ruta llegaron más visitantes.',
 'La subida de precios se debió al cierre del puerto.',
 'Los retrasos fueron consecuencia del apagón.',
 'El cambio de reglas hizo que cerraran tres talleres.',
 'La sequía provocó la pérdida de cosechas.',
 'El recorte presupuestal causó demoras.',
 'El ruido genera cansancio en los vecinos.',
 'El calor aumenta la demanda de agua.',
 'Cerrar la calle evitará los accidentes.',
 'Las ventas cayeron porque cambió el horario.',
 'La campaña dio lugar a más inscripciones.',
 'La sustitución de lámparas explica el ahorro.',
 'El tráfico empeoró por culpa de las obras.',
 'La causa de la demora fue una falla del sistema.'
]
const negative=[
 'Las causas posibles figuran en el anexo.',
 '¿La tarifa provocó la caída de los viajes?',
 'No sabemos si el cierre causó la caída.',
 'La cifra subió después de la campaña.',
 'No hay evidencia de que el ruido provoque fatiga.',
 'Se registró una asociación entre calor y ventas.',
 'La consulta preguntó por la causa de las ausencias.',
 'La frase «el impuesto causó desempleo» es una cita sin verificar.',
 'El jurado apoyó una causa benéfica.',
 'La tormenta no provocó el retraso.',
 'La demanda aumenta durante el verano.',
 'La razón entre solicitudes y plazas fue de dos a una.',
 'Tal vez el alza se deba al cierre del puerto.',
 'El informe no permite atribuir el cambio a la campaña.',
 'Hubo menos viajes y más bicicletas disponibles.',
 'Si el cambio generara más retrasos, revisaríamos el horario.'
]
const thresholds={precision:.80,recall:.80,minF1Gain:.10}

// P02: require 5 distinct valid O1 plans per eligible context, no plans for
// blocked or incompatible inputs. Quality and domain suitability need readers.
const scenarios=[
 ['network','pasillo dirigido entre salas del museo',[
   {origen:'Patio',destino:'Sala azul',duracion:3},{origen:'Sala azul',destino:'Taller',duracion:2}],
   {from:'origen',to:'destino',minutes:'duracion',directed:true,accessible:true,
    context:'Una visitante del museo tiene poco tiempo para llegar al taller y regresar al patio.'}],
 ['geo','sonómetro calibrado en un campus',[
   {u:47,v:700,nivel:62},{u:250,v:863,nivel:51}],
   {x:'u',y:'v',reading:'nivel',unit:'dBA',crs:'plano del campus ficticio',distanceUnit:'m',synchronized:true,
    context:'La biblioteca quiere conocer la cobertura del mapa de ruido alrededor de las salas de estudio.'}]
]
const registry=require('./contracts.json'),{validate}=require('./validate.cjs')
const path=require('node:path'),fs=require('node:fs'),assert=require('node:assert/strict')
const baseline=process.argv[2]&&path.resolve(process.argv[2])
const sha={science:'3a036c48c413ec3e01f04d7b8f180556999d93c02a7a6e6ef08ba8238ef8c4a1',forge:'9392f412b91a2972ffcb512232dff0b7979897bc5d0f0d4aa06e839a19e57e78'}
function previous(name){
 const f=path.join(baseline,name,'index.cjs')
 assert.equal(require('node:crypto').createHash('sha256').update(fs.readFileSync(f)).digest('hex'),sha[name])
 return require(f)
}
const ledger=require('./science/index.cjs').demo().ledger
const screen=module=>statement=>module.audit({...ledger,statement}).issues.some(x=>x.code==='causality')
function measure(test){
 const fp=negative.filter(test),fn=positive.filter(s=>!test(s))
 const tp=positive.length-fn.length,tn=negative.length-fp.length
 return {tp,tn,fp,fn,precision:tp/(tp+fp.length||1),recall:tp/positive.length,f1:2*tp/(2*tp+fp.length+fn.length)}
}
function evaluate(plan){
 const rows=[]
 for(const [key,unit,sample,config] of scenarios){
   for(const mode of ['eligible','blocked','incompatible']){
     const profile={schema_version:'1.0.0',artifact_id:key+':dataset',episode_id:key,revision:1,owner:'P01',artifact_type:'dataset_profile',
       synthetic:true,status:'draft',payload:{source:'synthetic-original',rights:'usable',unit,fields:Object.keys(sample[0]),
       sample:structuredClone(sample),limitations:['Dos filas de muestra ficticias. Sin inferencias.']}}
     const design={version:'reserved1',n:125,[key]:{...config}}
     if(mode==='blocked')Object.assign(profile,{status:'blocked',blocked_reason:'derechos pendientes',payload:{...profile.payload,rights:'unknown'}})
     if(mode==='incompatible'){
       if(key==='network')profile.payload.sample[1].duracion=-3
       else design.geo.synchronized=false
     }
     let result
     try {result=plan(profile,design)}
     catch(e){rows.push({key,mode,rejection:e.message,pass:mode!=='eligible'&&e.constructor===Error}); continue}
     const qs=result.questions
     const pass=mode==='eligible'?qs.length===5&&new Set(qs.map(q=>q.payload.question)).size===5&&
       qs.every(q=>q.payload.stage==='O1'&&q.payload.status==='PLAN_ONLY')&&validate([profile,...qs],registry).length===0:
       qs.length===0&&result.gates.length>0
     rows.push({key,mode,count:qs.length,pass})
   }
 }
 return rows
}
const old=measure(s=>/\b(causa|provoca|causes|caused|causó|provocó)/iu.test(s))
if(baseline)assert.deepEqual(measure(screen(previous('science'))),old)
const now=measure(screen(require('./science/index.cjs')))
console.log(JSON.stringify({sha,thresholds,P03:{old,now,met:now.precision>=thresholds.precision&&now.recall>=thresholds.recall&&now.f1-old.f1>=thresholds.minF1Gain},
 P02:{old:baseline?evaluate(previous('forge').plan):null,now:evaluate(require('./forge/index.cjs').plan)},promotion:false},null,2))

