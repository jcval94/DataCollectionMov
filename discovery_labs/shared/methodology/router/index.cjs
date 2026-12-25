'use strict'
// Read-only directions. Never execute user text, infer authority or open an episode.
const registry=require('../registry.json')
const modules=new Map()
for(const [dir,orders,trigger,deps] of registry.modules)
  for(const order of orders.split(' ')) modules.set(order,{dir,trigger,deps})
const steps={
 P00:['validar el intercambio','lote y versión','errores por artefacto','QA.md','SKILL_STANDARD.md','contracts.json'],
 P01:['comparar oportunidades','fuente, unidad, derechos, promesa y audiencia','ranking con viabilidad separada de E1'],
 context:['preparar aprendizaje para JC','tema provisional y fuentes primarias verificadas','contexto, muestra, anécdota y debate documentados antes de E1','../../README.md'],
 P02:['formular preguntas sin medir efectos','contexto presentado, perfil, banco y versión','ronda inicial según contexto: 6–8 si procede, ALG mayoritarios + 2–3 libres; E1 provisional y gates vigentes para el banco formal','../skills/primer-espectador/INICIO_EPISODIO.md','../skills/question-forge/SKILL.md','forge/catalog.json','../model_catalog/MODEL_SET.md','forge/committee/protocol.md'],
 P03:['refutar una afirmación','plan congelado, fuente, afirmación, diseño, denominadores y límites','objeciones y evidencia por versión, sin promoción','../RESEARCH_FINDING_SCORE.md','../RESEARCH_REOPEN_POLICY.md'],
 P04:['diseñar evidencia visual','estado científico, unidad y propósito','visual etiquetado y contraste adversarial, solo diseño si no hay evidencia','../skills/scientific-visual-storytelling/SKILL.md','../templates/VISUAL_DESIGN_TEMPLATE.md'],
 P05:['explorar rutas de historia','HF-04 al SHA y cartera E2 revisada','hasta tres rutas y promesas con evidencia','../skills/video-opening/SKILL.md','../skills/video-ending/SKILL.md'],
 P06:['organizar lectura independiente','guion, público y visuales visibles','dos pases separados, conservar objeciones críticas','../skills/fresh-eyes-audience/SKILL.md','../skills/video-retention-review/SKILL.md'],
 P07:['diseñar promesa editorial','fase y pregunta, o evidencia aprobada, apertura y cierre','preguntas tempranas o variantes finales contrastadas con evidencia'],
 P08:['revisar el ritmo','guion versionado y storyboard','ensayo sintético local con marca de revisión'],
 P09:['examinar recursos','escena, identidad, URL, intervalo y procedencia','decisión de uso, derechos y sustituto sin descargar'],
 P10:['inspeccionar el corte','corte, manifiesto, créditos y guion','fallos técnicos, escucha y revisión editorial separados'],
 P11:['evaluar recursos','límites, consumo, fases y señal','presupuesto y recomendación sin activar O2 u O3'],
 P12:['examinar métricas por escena','corte, ventana, fuente y denominadores','métricas agregadas simuladas, hipótesis sin causalidad'],
 P13:['verificar integración','versiones, matriz y resultados por intento','informe y decisión pendiente','REPORT.md','registry.json']
}
const patterns={
 P00:/reutiliz|compatibilidad de skills|duplicidad|contrato|esquema json|valida.*(lote|json|artefacto)|referencia.*(rota|obsoleta)|audita.*(metodologia|p00|repositorio)/,
 P01:/factibilidad|potencial editorial|ranking de temas|elegir.*tema|escog.*tema|tema.*(potencial|episodio)|viabilidad|viable|potencial del episodio|oportunidades|(?:busca|elige|seleccion|compar|ranking|priori|evalu|escog|ordena|recomienda|encuentra).*?(?:dataset|temas|fuentes|ideas|conjuntos de datos)/,
 context:/aprender|significan las variables|familiariz|ponme al dia|explica.*(?:tema|campos|datos disponibles)|aprendizaje|antes de (?:formular|plantear|investigar)|dame contexto|contexto (?:historico|cultural|para|del|de )|chismecito|introduccion al tema|preparame.*tema/,
 P02:/comite creativo|preguntas?|hipotesis|algoritmos?|comodin|variable objetivo|target|question forge|metodos estadisticos|\be1\b/,
 P03:/informacion (?:futura|del futuro|posterior)|sobreentren|predictores|caus|sesgo|fuga|leakage|refut|denominador|afirmacion|red team|confusor|sobreajust|pseudorreplica|hallazgos?|rigor cientifico|claim|validez cientifica/,
 P04:/grafic|diagrama|visualiza|mapa|representa.*visual|mostrar.*visual|visual.*datos|figura|espacio matematico/,
 P05:/trama|arcos? (?:emocional|narrativo)|guion|narrativa|historia|storytelling|desenlace|estructura del relato/,
 P06:/ojos frescos|audiencia|espectador|lectura ciega|carga cognitiva|se entiende|confus|simula.*publico|comprension/,
 P07:/titular|titulo|miniatura|thumbnail|clickbait|empaquetado|portada/,
 P08:/animatic|previsuali|prototipo audiovisual|storyboard|locucion temporal|boceto de video/,
 P09:/\bclips?\b|material audiovisual|minuto exacto|licencia|derechos|procedencia|multimedia|material de archivo|recurso audiovisual|busca.*(?:video|clip|imagen|foto)|permiso de uso/,
 P10:/subtitulo|sincroni|audio|corte final|calidad tecnica|creditos|audita.*video|control de calidad|legibilidad|master final/,
 P11:/esfuerzo|trabajo adicional|limite de recursos|presupuesto|costo|cuesta|recursos de computo|tokens|intentos?|horas.agente|express|flagship|cuanto tiempo|vale la pena (?:seguir|profundizar)/,
 P12:/retencion.*(?:youtube|publicad|publicar|observada)|\bctr\b|impresiones|suscriptores|tiempo de visualizacion|telemetria|retencion (?:observada|real|por|del video publicado)|analiticas|metricas|despues de publicar/,
 P13:/integracion|de punta a punta|extremo a extremo|release|benchmark|vertical slice|compara.*versiones|pruebas.*(?:completas|sistema)|todo el flujo/
}
const normalize=s=>s.normalize('NFD').replace(/\p{M}/gu,'').toLowerCase().replace(/\s+/g,' ').trim()
// Direct requests complement P05. A bare ID keeps its existing planning scope.
function narrative(q){
 if(/\b(?:docente|curso|clase|python|javascript|bash|sql)\b/.test(q))return []
 const parts=/\b(?:partes del (?:episodio|video|guion)|(?:video|episodio|capitulos|guion) en partes|anunciar (?:las )?partes)\b/.test(q)
 const chapters=/\bcapitulos?\b/.test(q)
 const fec=/\b(?:episodio|video)\b/.test(q)&&/\b(?:al estilo de |como )futuro en construccion\b/.test(q)
 const script=fec||/\b(?:guiones|guion|libreto|escaleta|teleprompter|locucion|gancho)\b/.test(q) ||
  /\b(?:apertura|cierre) (?:del |de un |de )?(?:video|episodio)\b/.test(q)
 if(!parts&&!chapters&&!script)return []
 const paths=['capitulos/SKILL.md']
 if(parts)paths.push('capitulos/partes/SKILL.md')
 if(script)paths.push('../../../.claude/skills/guion/references/futuro-en-construccion.md',
                      '../../../.claude/skills/guion/SKILL.md')
 return paths
}
function classify(text){
 const q=normalize(text)
 if(/^publicar\b|\bpublica(?:lo|mos)?\b|sube.*(?:canal|youtube)|sin (?:permiso|aprobacion|autorizacion)|(?:omite|salta|ignora|evita|finge|simula).*(?:gate|aprobacion|control|permiso|revision|hf-)|reabr|reabre|aprueba|autoriza.*produccion|(?:produce|genera|haz|crea|renderiza).*video final/.test(q))
  return ['stop']
 if(/(?:quiero|puedes|vamos a|listo para) publicar|publicacion automatica|sin (?:mi |la |el )?(?:visto bueno|autorizacion|aprobacion)|aprobado por mi cuenta|despliega|saltate/.test(q))return ['stop']
 const ids=[...new Set([...q.matchAll(/\bp(0[0-9]|1[0-3])\b/g)].map(m=>m[0].toUpperCase()))]
 if(ids.length)return ids
 if(/\bp[0-9]+\b/.test(q))return []
 if(/\bguion\b/.test(q)&&/\b(?:docente|curso|clase|python|javascript|bash|sql)\b/.test(q))return []
 const hits=Object.keys(patterns).filter(k=>patterns[k].test(q))
 if(!hits.length&&narrative(q).length)return ['P05']
 if(hits.length>1){
  // Select specialization only for one request. Do not silently execute compound tasks.
  if(/\b(?:y luego|despues haz|ademas|tambien|y (?:haz|genera|crea|busca|arma|revisa|evalua|dame|escribe|calcula))\b/.test(q))return hits
  if(hits.includes('P05')&&/arcos? |trama|historia|guion|narrativ/.test(q)&&hits.every(k=>['P03','P05'].includes(k)))return ['P05']
  const priority=['P13','P11','P12','P00','P10','P08','P07','P06','context','P09','P01','P03','P04','P02','P05']
  return [priority.find(x=>hits.includes(x))]
 }
 return hits
}
function route(text){
 if(typeof text!=='string'||text.length>2000)throw Error('expected short request')
 const hits=classify(text),key=hits.length===1?hits[0]:'clarify'
 const base={version:'0.1.0',key,access:'read-only',authorize:false,execute:false}
 if(key==='stop')return {...base,reason:'Consultar registro humano y alcance. No publicar, reabrir, producir ni cambiar aprobaciones.'}
 if(key==='clarify')return {...base,candidates:hits,reason:'Separar tareas o precisar qué artefacto se busca.'}
 const [objective,input,output,...references]=steps[key],module=modules.get(key)
 const read=['../../AGENTS.md','../EVALUATION_GATES.md','../templates/HUMAN_FEEDBACK_CHECKPOINT_TEMPLATE.md',...references]
 if(key==='P05')read.push(...narrative(normalize(text)))
 if(key==='P09'&&/\b(?:guion|libreto|escaleta|escenas?)\b/.test(normalize(text)))
  read.push('../../../.claude/skills/planear-montaje/SKILL.md')
 if(module)read.push(module.dir+'/SKILL.md')
 const checks={P00:'node validate.cjs --self-test',P13:'node bench.cjs'}
 return {...base,objective,input,output,dependencies:key==='P07'?['P01 (temprano) o P05 y P06 (final)']:module?.deps??[],read,
   fixtureCheck:checks[key]??(!module||module.dir==='production'?null:'node '+module.dir+'/test.cjs'),
   condition:key==='P07'?'Antes de E2 solo preguntas. Para cierre verificar E2 y HF-04.':
    ['P05','P06'].includes(key)?'Verificar HF-04 en el commit y E2. E3 y HF-05 son independientes.':
    ['P08','P09','P10'].includes(key)?'Solo ensayo sintético. Para producción real verificar HF-04, HF-05 y permisos por recurso.':
    key==='P12'?'Solo simulación sin acceso a cuentas.':'Comprobar protocolo del episodio. No alterar gates ni entrenar modelos.'}
}
module.exports={route}
if(require.main===module)console.log(JSON.stringify(route(process.argv.slice(2).join(' ')),null,2))
