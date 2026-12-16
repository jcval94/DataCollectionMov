'use strict'
const catalog = require('./catalog.json')
const registry = require('../contracts.json')
const {validate} = require('../validate.cjs')

function draw(dataset, round, ids) {
  const seed = dataset+'|0.3|'+round
  const pool = [...new Set(ids)].sort()
  let hash = 2166136261
  for (const byte of Buffer.from(seed)) hash = Math.imul(hash ^ byte, 16777619) >>> 0
  return {seed,pool,hash,first:pool.length ? pool[hash % pool.length] : null,reduced:pool.length < 4}
}

function plan(profile,design) {
  const errors=validate([profile],registry)
  if(errors.length || profile.artifact_type!=='dataset_profile') throw Error('profile: '+errors.join(','))
  const {episode_id,artifact_id:dataset_id,revision,synthetic,payload:p}=profile
  const {binary=[],n,version,round=1,clock,value,group,prior=[]}=design
  const scenario=require("./domains.cjs").domain(profile,design)
  const variables=scenario?.fields??[...binary,...[clock,value,group].filter(x=>x!=null)]
  if(!Array.isArray(binary)||!Number.isSafeInteger(n)||n<0||!Number.isSafeInteger(round)||round<1||
    typeof version!=='string'||!version.trim()||new Set(variables).size!==variables.length||
    variables.some(k=>!p.fields.includes(k))||!Array.isArray(prior)) throw Error('design')
  const forbidden=design.exclude||[]
  if(!Array.isArray(forbidden)||variables.some(k=>forbidden.includes(k)||/^(post_outcome|after_target|future_)/i.test(k))) throw Error("prohibited post-outcome feature")
  if(p.sample.some(row=>binary.some(k=>![0,1,null,true,false].includes(row[k])))) throw Error("non-binary field")
  const bank=[],excluded=[]
  const [a,b,c]=binary
  const gates=[]
  if(p.rights!=='usable'||!['draft','validated'].includes(profile.status)) gates.push('Revisar derechos y estado')
  if(n<40) gates.push('Menos de 40 unidades útiles, revisar precisión')
  const split=clock?'bloques cronológicos futuros, sin solapar ventanas':group?'reservar grupos completos':'reservar unidades independientes'
  const target = (label,inputs,window='al cierre del registro, ocultando la etiqueta')=>({
    population:p.unit,label,inputs,window,measurement:'auditar contra registro original y repetir anotación ciega',
    leakage:'quitar duplicados, derivados y proxies directos antes del ajuste. Preprocesar solo en train'
  })
  function add(key,alg,m,route,levels,question,why,metric,baseline,test,visual,nullValue,assumption,target=null) {
    if(prior.includes(key)){excluded.push({key,reason:'ya en banco'});return}
    const id='ALG-'+String(alg).padStart(2,'0')
    const method=catalog.find(x=>x.id===id)
    const [I,D,V,P]=levels.split('').map(Number)
    const score=15*I+15*D+10*V+10*P
    const model_id='M'+String(m).padStart(2,'0')
    const artifact_id=dataset_id+'-q-'+key
    bank.push({schema_version:registry.schema_version,artifact_type:'question',episode_id,artifact_id,
      revision:round,ref_revisions:{[dataset_id]:revision},owner:'P02',status:'draft',synthetic,
      payload:{dataset_id,question,model_id,statistical_test:test,baseline,stage:'O1',
        e1:{criteria:{I,D,V,P},score,reasons:[why,nullValue,visual,test],version:'1',review:'pending'},
        key,route,algorithm:id,method:method.name,assumption,target,
        model_why:why,model_where:'Research / '+key,model_data:{unit:p.unit,variables,n,version,source:p.source},
        metric,denominator:'unidades elegibles de '+p.unit+' con medición completa para este contraste',
        validation:split+'; replicar incluyendo faltantes como estrato. Ajustar por Holm la familia confirmatoria',
        bias:[...p.limitations,'dependencia entre registros, cobertura diferencial'],
        null_value:nullValue,visual:{main:visual,adversarial:'repetir con '+baseline+' y cambiar la partición',
          hover_card:'ID, fuente, denominador, versión, incertidumbre y derechos por foco o toque'},
        falsifier:'Si el límite superior del IC de mejora frente a '+baseline+' cae bajo el mínimo útil prefijado, descartar ventaja práctica. Si cruza el umbral, inconcluso.',
        stop:'Detener si falla: '+assumption+'. Fijar margen útil y potencia antes de congelar.',
        extension:'replicar con otro origen y auditar '+assumption,mode:m===17||m===21?'simulation':'exploratory',
        status:'PLAN_ONLY',interpretation:'Sin identificación causal. La rareza no mide importancia.'}})
  }
  if(!gates.length && binary.length>=2){
    add('pair',8,10,'natural','2122',`¿${a} y ${b} se encuentran más de lo que deberían?`,'Separar una pareja especial de dos rasgos comunes','exceso de coincidencias','producto de marginales','permutación dentro de estratos intercambiables, IC de diferencia','cuadrícula observada frente a barajada','Bastaría la frecuencia de cada rasgo','indicadores sin solapamiento lógico')
    add('count',82,24,'wild','1222','¿Hay más casos con todo o nada de lo esperable?','La suma podría ocultar extremos','frecuencia de extremos','Bernoulli independientes por campo','bootstrap paramétrico recalibrando probabilidades','histograma y banda nula','Los extremos serían compatibles con la composición marginal','ausencia distinguible de dato faltante')
  }
  if(!gates.length && binary.length>=3){
    add('rare',17,5,'surprise','2221','¿El caso más extraño solo tiene un ingrediente raro?','Separar combinación inusual de ingrediente infrecuente','rareza residual','ranking por atributo menos frecuente','permutar columnas preservando marginales y comparar máximo; variar contaminación','caso y vecino junto al representante de menor distancia Jaccard media','Buscar rareza marginal antes de interpretar combinaciones','distancia interpretable y filas vacías auditadas')
    add('axes',11,9,'surprise','2122','¿Qué pasaría si doblamos todos los rasgos sobre dos ejes?','Contrastar la intuición de PCA con MCA categórico como modelo principal','inercia de dos ejes MCA','columnas permutadas','permutación de inercia y bootstrap de cargas alineadas','mapa que alterna PCA centrado y MCA','Una proyección plana podría ocultar dimensiones necesarias','categorías con soporte y sin duplicación')
    add('hidden',19,11,'natural','2221',`Si tapo ${c}, ¿puedes recuperarlo con las demás pistas?`,'Medir información redundante con bosque aleatorio','reducción de Brier','prevalencia de train','IC bootstrap pareado de pérdida en reserva','revelar etiqueta después de apostar','La etiqueta aportaría información difícil de reconstruir','ambas clases con cobertura y sin variables derivadas',target(c,binary.filter(k=>k!==c)))
    add('typical',14,7,'natural','2122','¿Cuántos ejemplos reales hacen falta para representar el conjunto?','Representar por cercanía media, sin confundir con ausencia de anomalías','disminución de distancia Jaccard al medoide más cercano','un medoide global','bootstrap de estabilidad ARI y silhouette con misma distancia','galería de representantes y casos mal cubiertos','Una sola referencia podría bastar','perfiles no vacíos y k fijado sin test')
    add('cover',33,21,'wild','2222','¿Qué tres casos salvarías para conservar el mayor número de rasgos?','Asignar tres plazas ficticias como problema de cobertura máxima','rasgos distintos cubiertos','tres elegidos al azar','Monte Carlo de tríos y sensibilidad al presupuesto','tres casillas que encienden atributos','El azar podría conservar casi lo mismo','rasgos de igual valor bajo el escenario')
    add('noise',73,17,'wild','1222','¿Cuánto cambia el catálogo si se pierde una de cada diez etiquetas?','Simular borrado uniforme de unos para medir fragilidad','inversiones en ranking de prevalencia','sin pérdidas','IC bootstrap de inversiones y sensibilidad a borrado selectivo','orden original y trayectorias bajo borrado','La jerarquía resistiría ese error hipotético','borrado solo como escenario')
    add('density',15,8,'wild','1122','¿Hay islas de casos o un continuo?','Distinguir núcleos densos de una partición impuesta','persistencia de núcleos','marginales independientes','coasignación por submuestreo con ruido separado','islas contra nube nula','Evitar nombres de grupos artificiales','distancias no degeneradas y soporte suficiente')
    add('interaction',51,1,'natural','1222',`¿Cambia la relación de ${a} con ${b} cuando aparece ${c}?`,'Una asociación agregada podría esconder dos direcciones','diferencia absoluta de log odds ratios','logística sin interacción','IC estratificado bootstrap y sensibilidad a celdas escasas','pendientes por estrato','Una sola asociación sería más parsimoniosa','soporte en las ocho combinaciones',target(b,[a,c]))
    if(group)add('groups',3,4,'natural','1112',`¿Qué grupos destacan en ${a} al compensar tamaños pequeños?`,'Comparar tasas con contracción parcial','dispersión entre grupos','tasas crudas','intervalos predictivos y sensibilidad al prior','ranking antes y después de contracción','El volumen podría explicar parte de las diferencias','grupos comparables y suficientes')
    if(clock)add('change',18,3,'surprise','1122',`¿Cuándo cambió la frecuencia de ${a}, si es que cambió?`,'Distinguir salto localizado de oscilación','ganancia de log verosimilitud penalizada','tasa constante','bootstrap por bloques repitiendo búsqueda del quiebre','tasas por intervalo real con huecos','No justificar dividir en épocas','cronología verificable y cobertura comparable')
  }
  if(!gates.length && clock && value){
    add('time',99,15,'natural','2222',`¿Ayuda a anticipar ${value} saber cuánto tiempo pasó?`,'Kalman de nivel local con varianza proporcional al lapso real','reducción de MAE','último valor conocido','bootstrap de errores pareados por bloques temporales y autocorrelación residual','eje temporal real con bandas y huecos','La persistencia sería difícil de superar','intervalos positivos y muestreo no informativo',target(value,[clock,'rezagos de '+value],'siguiente medición con hora programada conocida'))
  }
  if(scenario && !gates.length){
    for(const [key,alg,m,route,levels,question,why,metric,baseline,test,visual,nullValue,assumption,denominator,response] of scenario.cards){
      const before=bank.length
      add(key,alg,m,route,levels,question,why,metric,baseline,test,visual,nullValue,assumption,response?{...response,inputs:scenario.fields.slice(0,2)}:null)
      if(bank.length===before)continue
      const q=bank.at(-1).payload
      Object.assign(q,{domain:scenario.name,context:scenario.context,denominator,
        validation:scenario.validation+' Ajustar por Holm si se confirma una familia de contrastes.',
        interpretation:scenario.limit+' Sin identificación causal.',
        falsifier:'Descartar la hipótesis de contraste útil si la diferencia con la referencia queda dentro del margen de equivalencia prefijado en todo el análisis de sensibilidad. Sin precisión suficiente, dejar inconcluso.'})
      q.visual.adversarial='Confrontar con '+baseline+'. '+test
    }
  }
  const wild=bank.filter(x=>x.payload.route==='wild')
  const lottery=draw(dataset_id,round,wild.map(x=>x.payload.algorithm))
  const ranked=[...bank].sort((x,y)=>y.payload.e1.score-x.payload.e1.score||x.artifact_id.localeCompare(y.artifact_id,'en'))
  const questions=['natural','surprise','wild'].map(r=>ranked.find(({payload:q})=>q.route===r&&(r!=='wild'||q.algorithm===lottery.first))).filter(Boolean)
  for(const x of ranked)if(questions.length<5&&!questions.includes(x)&&x.payload.route!=='wild')questions.push(x)
  if(questions.length<5)gates.push(scenario?'Revisar cobertura del dominio o preguntas previas. No rellenar con variantes.':'Faltan opciones. Verificar indicadores adicionales, fechas o grupos antes de ampliar.')
  return {profile,design,questions,bank,excluded,draw:lottery,gates,metro:questions.map(({artifact_id},i)=>({
    id:artifact_id,requires:[dataset_id],independent_O1:true,narrative_next:questions[i+1]?.artifact_id??null}))}
}

function demo(){
  const binary=['bosque','luna','río','casa']
  const profile={schema_version:registry.schema_version,artifact_type:'dataset_profile',artifact_id:'postcards:dataset',
    episode_id:'postcards',revision:1,owner:'P01',status:'draft',synthetic:true,
    payload:{source:'synthetic-original',unit:'postal imaginaria',fields:[...binary,'serie','día'],
      sample:[{bosque:0,luna:1,río:0,casa:1,serie:'A',día:1}],rights:'usable',
      limitations:['Diseño hipotético de 400 postales. Una fila de ejemplo, ningún resultado observado.']}}
  return plan(profile,{binary,clock:'día',group:'serie',n:400,version:'v1'})
}
function mobile(result){
  return ['# O1 · Propuestas para JC · Sin resultados',...(result.bank[0]?.payload.context?[result.bank[0].payload.context,result.bank[0].payload.interpretation]:[]),...result.gates,...result.questions.map(({payload:q})=>
    ['## '+q.question,q.route+' · '+q.algorithm+' / '+q.model_id+' · E1 provisional '+q.e1.score+'/100',
      q.model_why,q.visual.main,'Comparar con '+q.baseline+'. '+q.statistical_test,q.null_value,q.stop].join('\n\n'))].join('\n\n')
}
function domainDemo(name){
  const examples=require('./contexts.json')
  if(!Object.hasOwn(examples,name))throw Error('unknown domain')
  const {profile,design}=structuredClone(examples[name])
  return plan(profile,design)
}
module.exports={demo,domainDemo,plan,draw,mobile,catalog}
if(require.main===module){
  const args=process.argv.slice(2).filter(x=>x!=='--md')
  if(args.length>1)throw Error('node index.cjs [input.json] [--md]')
  if(['--geo','--network'].includes(args[0])){
    const result=domainDemo(args[0].slice(2))
    console.log(process.argv.includes('--md')?mobile(result):JSON.stringify(result,null,2))
  }else{
  const input=args.length?JSON.parse(require('node:fs').readFileSync(args[0],'utf8')):null
  const result=args.length?plan(input.profile,input.design):demo()
  console.log(process.argv.includes('--md')?mobile(result):JSON.stringify(result,null,2))
}
}
