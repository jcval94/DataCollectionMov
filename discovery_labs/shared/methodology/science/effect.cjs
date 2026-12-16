'use strict'
// Extra triage for implicit Spanish effects. Retain the historical rule as comparator.
const {diagnose}=require('./causality.cjs')
const implicit=/\b(?:hiz[oa] [a-z]+r|hace [a-z]+r|hicieron [a-z]+r|nacio de|fue (?:el motor|la clave|consecuencia|decisiv[oa])|marco la diferencia|paso factura|se tradujo en|se debe a|se llevo por delante|dio pie a|aumentaron (?:el|la|los|las)|transformo|convirtio|desato|atrajo|atraera|facilito|favorecio|empujo|disuadio|destrabo|salvo|compenso|prolongo|enfrio|calento|fomento|altero|anulo|elimino|modifico|desplazo|abarato|encarecio|multiplico|potencio|logro|ayudo a|permitio|impidio|recorto|acorto|ahorro|alargo|devolvio|mermo|acabo con|dejo de ser|responsable del?|gracias al?|a costa de|sin .{1,85} (?:no )?habria|de no ser por|por eso|basta (?:con )?.{1,65} para|se explica por|la culpa (?:es|fue) de|le dio|no (?:cambio|afecto|influyo|sirvio|tuvo impacto|altero|mejoro|modifico|hizo diferencia))\b/
const promise=/\b(?:vas a|van a|vamos a|conseguiras|lograras|ganaras|ahorraras|llegaras|tendras|veras|obtendras|reduciras|duplicaras|evitaras)\b|^(?:si |con |al ).{1,130}\b[a-z]+r(?:a|as|an|emos)\b/
const cautious=/\b(?:es posible|quiza|quizas|podria[n]?|tal vez|sin pruebas|se desconoce|hipotesis|no sabemos|no se sabe|no se (?:pudo|puede)|no (?:hay|tenemos) evidencia|no (?:demuestra|prueba|basta|implica)|se investiga|segun|asegura|dijo|afirmo|sugiere|creen que|se pregunta|se preguntan)\b/
function extra(statement){
 if(typeof statement!=='string')return []
 return statement.split(/(?<=[.!?;\n])\s*|\s+(?:pero|sin embargo|sino que)\s+/iu).flatMap(raw=>{
   const s=raw.toLowerCase().normalize('NFD').replace(/\p{M}/gu,'').replace(/\s+/g,' ').trim()
   if(cautious.test(s)||(/[¿?]/.test(s)&&!/^¿?(?:como|por que|cuanto|en que medida)\b/.test(s)))return []
   const rule=implicit.test(s)?'implicit':promise.test(s)?'promise':null
   return rule?[{rule,quote:raw.trim()}]:[]
 })
}
function screen(d){
 const initial=diagnose(d),signals=extra(d?.statement)
 const language=signals.length&&!initial.requires_identification?diagnose({...d,causal:true}):initial
 return {...language,signals,legacy:initial.requires_identification}
}
module.exports={screen}
