'use strict'
// Arquitectura narrativa por capítulos (P05a, experimental). Solo lee la entrada y escribe donde se le pide.
// Nunca aprueba, nunca cambia estados ni aprobaciones, nunca abre Fase 2. Node 20+, sin dependencias.
const fs = require('node:fs')
const path = require('node:path')

const VERSION = '0.2.0'
const ESTADOS = ['comprobado', 'provisional', 'pendiente', 'bloqueado']
const SIGNOS = ['positivo', 'negativo', 'nulo', 'mixto', 'pendiente']
const TIPOS_ARISTA = ['por_eso', 'pero']
const FUERZAS = { registrada: 1, inferida: 0.5, editorial: 0 }
const GIROS = new Set(['negativo', 'nulo', 'mixto'])
// Términos que no van en la pregunta de un capítulo: se explican dentro, con ejemplo, no se preguntan.
const JERGA = ['PCA', 'componentes principales', 'Jaccard', 'Hamming', 'p-valor', 'valor p', 'Holm', 'BH', 'lift',
  'Bernoulli', 'O1', 'O2', 'O3', 'HF-', 'BR-', 'E1', 'E2', 'E3', 't-test', 'significancia', 'estadísticamente', 'nulo']
// Pesos para elegir la cadena. Visibles a propósito: la elección es una regla, no un gusto escondido.
const PESOS = { registrada: 3, inferida: 1.5, editorial: 0, voto: 2, interes_bajo: -3, giro: 1, cierre: 2,
  provisional: -1, e2: 1, densidad: -2, apertura: 3 }
const UMBRALES = { conexion: 0.75, pregunta_palabras: 22, resultado_palabras: 35, apertura_max: 60, cap_min: 40,
  cap_max: 150, primer_giro: 0.35, sin_giro_max: 3, duracion_tol: 0.10, caps_10min: [3, 8], visual_existe: 0.6,
  seg_por_visual: 90, no_criticos: 0.85 }
// Tres relojes por capítulo (0.2.0): voz, visual sin voz para mirar el resultado y pausas. Valores provisionales que
// la entrada puede cambiar en «tiempos»; no salen de audiencia medida. El tiempo para mirar no se rellena con texto.
const TIEMPOS = { observar_s: 8, pausa_s: 2 }

const palabras = t => (String(t || '').match(/[\p{L}\p{N}][\p{L}\p{N}.,%'’-]*/gu) || []).length
const norm = t => String(t || '').replace(/\[([^\]]*)\]\([^)]*\)/g, '$1').replace(/[*_`>|#]/g, ' ')
  .replace(/[“”«»"]/g, '').replace(/\s+/g, ' ').trim().toLowerCase()
const leer = p => JSON.parse(fs.readFileSync(p, 'utf8'))
const lista = x => x == null ? [] : Array.isArray(x) ? x : [x]

function indice(e) {
  const nodos = new Map(e.nodos.map(n => [n.id, n]))
  const resultadosDe = new Map()
  for (const n of e.nodos) if (n.tipo === 'resultado')
    for (const q of lista(n.responde)) resultadosDe.set(q, [...(resultadosDe.get(q) || []), n])
  const salen = new Map()
  for (const a of e.aristas || []) salen.set(a.de, [...(salen.get(a.de) || []), a])
  const decisiones = e.decisiones_editoriales || []
  const descartadas = new Set(decisiones.filter(d => d.tipo === 'descarte').flatMap(d => lista(d.objeto)))
  const votos = new Map(decisiones.filter(d => d.tipo === 'voto').map(d => [d.objeto, Number(d.valor)]))
  const interesBajo = new Set(decisiones.filter(d => d.tipo === 'interes_bajo').flatMap(d => lista(d.objeto)))
  const bitacoras = new Map((e.bitacoras || []).map(b => [b.id, b]))
  return { nodos, resultadosDe, salen, descartadas, votos, interesBajo, bitacoras }
}
const fuerzaDe = a => a.fuerza || (a.bitacora && a.cita ? 'registrada' : 'editorial')
function arista(ix, de, a) { return (ix.salen.get(de) || []).find(x => x.a === a) }

function validarEntrada(e) {
  const errores = [], avisos = []
  const exige = (c, m) => { if (!c) errores.push(m) }
  exige(e && e.schema_version === 'capitulos-entrada-0.1', 'schema_version debe ser capitulos-entrada-0.1')
  if (errores.length) return { errores, avisos }
  for (const k of ['episode_id', 'pregunta_central', 'promesa', 'duracion_objetivo_s', 'aprobaciones'])
    exige(e[k] != null && e[k] !== '', `falta ${k}`)
  exige(typeof e.synthetic === 'boolean', 'synthetic debe ser true o false')
  exige(Array.isArray(e.nodos) && e.nodos.length, 'faltan nodos')
  if (errores.length) return { errores, avisos }
  const ids = new Set()
  for (const n of e.nodos) { exige(!ids.has(n.id), `id repetido ${n.id}`); ids.add(n.id) }
  const ix = indice(e)
  for (const n of e.nodos) {
    exige(['pregunta', 'resultado', 'contexto'].includes(n.tipo), `${n.id}: tipo desconocido ${n.tipo}`)
    exige(n.texto, `${n.id}: falta texto`)
    exige(n.fuente, `${n.id}: falta fuente`)
    if (n.tipo === 'resultado') {
      for (const q of lista(n.responde)) exige(ix.nodos.get(q)?.tipo === 'pregunta', `${n.id}: responde a ${q}, que no es una pregunta`)
      exige(ESTADOS.includes(n.estado), `${n.id}: estado ${n.estado} no está en ${ESTADOS.join('/')}`)
      exige(SIGNOS.includes(n.signo), `${n.id}: signo ${n.signo} no está en ${SIGNOS.join('/')}`)
      exige(n.limite, `${n.id}: un resultado sin límite no entra`)
      if (n.estado === 'pendiente') {
        exige(n.signo === 'pendiente', `${n.id}: un resultado pendiente no tiene signo todavía`)
        if (!n.ramas?.si_positivo || !n.ramas?.si_negativo)
          avisos.push(`${n.id}: pendiente sin las dos ramas escritas; solo puede quedar fuera de la cadena`)
      }
      if (n.bitacora) exige(ix.bitacoras.has(n.bitacora), `${n.id}: bitácora ${n.bitacora} no declarada`)
      if (!n.tarjeta_e2) avisos.push(`${n.id}: sin tarjeta E2; no suma nota al elegir la cadena`)
    }
    if (n.tipo === 'contexto' && n.tarjeta_e2 == null) avisos.push(`${n.id}: contexto sin tarjeta E2`)
  }
  for (const a of e.aristas || []) {
    exige(ix.nodos.get(a.de)?.tipo === 'resultado', `arista ${a.de}→${a.a}: debe salir de un resultado`)
    exige(ix.nodos.get(a.a)?.tipo === 'pregunta', `arista ${a.de}→${a.a}: debe llegar a una pregunta`)
    exige(TIPOS_ARISTA.includes(a.tipo), `arista ${a.de}→${a.a}: tipo ${a.tipo}; usa por_eso o pero`)
    exige(a.motivo, `arista ${a.de}→${a.a}: falta motivo`)
    const f = fuerzaDe(a)
    exige(f in FUERZAS, `arista ${a.de}→${a.a}: fuerza ${f}`)
    if (f !== 'editorial') {
      exige(a.bitacora && ix.bitacoras.has(a.bitacora), `arista ${a.de}→${a.a}: fuerza ${f} exige una bitácora declarada`)
      exige(a.cita, `arista ${a.de}→${a.a}: fuerza ${f} exige una cita de la bitácora`)
    }
    if (ix.nodos.get(a.de)?.estado === 'pendiente')
      errores.push(`arista ${a.de}→${a.a}: un resultado pendiente no motiva nada todavía; usa ramas`)
  }
  // Sin ciclos pregunta→resultado→pregunta.
  const color = new Map()
  const visita = q => {
    color.set(q, 1)
    for (const r of ix.resultadosDe.get(q) || []) for (const a of ix.salen.get(r.id) || []) {
      if (color.get(a.a) === 1) errores.push(`ciclo que pasa por ${a.a}`)
      else if (!color.get(a.a)) visita(a.a)
    }
    color.set(q, 2)
  }
  for (const n of e.nodos) if (n.tipo === 'pregunta' && !color.get(n.id)) visita(n.id)
  const ap = e.apertura && ix.nodos.get(e.apertura.nodo)
  if (!ap) avisos.push('sin apertura: la arquitectura queda incompleta')
  else exige(ap.tipo === 'contexto', 'la apertura debe ser un nodo de contexto (escena o historia), no un resultado')
  return { errores, avisos }
}

// Todas las cadenas pregunta→resultado→(arista)→pregunta…, sin descartes ni resultados bloqueados.
function caminos(e, ix = indice(e)) {
  const salida = []
  const recorre = (q, cadena, vistos) => {
    if (ix.descartadas.has(q) || vistos.has(q)) return
    for (const r of ix.resultadosDe.get(q) || []) {
      if (r.estado === 'bloqueado') continue
      if (r.estado === 'pendiente' && !(r.ramas?.si_positivo && r.ramas?.si_negativo)) continue
      const c = [...cadena, { q: ix.nodos.get(q), r }]
      salida.push(c)
      if (r.estado === 'pendiente') continue
      for (const a of ix.salen.get(r.id) || []) recorre(a.a, c, new Set([...vistos, q]))
    }
  }
  for (const n of e.nodos) if (n.tipo === 'pregunta') recorre(n.id, [], new Set())
  return salida
}

function puntuar(e, ix, cadena) {
  let conexion = 0, editoriales = 0, giros = 0
  const d = {}
  cadena.forEach((c, k) => {
    if (k) {
      const a = arista(ix, cadena[k - 1].r.id, c.q.id), f = fuerzaDe(a)
      conexion += PESOS[f]; if (f === 'editorial') editoriales++
      if (a.tipo === 'pero') giros++
    }
    if (GIROS.has(c.r.signo)) giros++
  })
  d.conexion = conexion
  d.votos = cadena.reduce((s, c) => s + (ix.votos.has(c.q.id) ? PESOS.voto * (ix.votos.get(c.q.id) - 3) : 0), 0)
  d.interes_bajo = cadena.filter(c => ix.interesBajo.has(c.q.id)).length * PESOS.interes_bajo
  d.e2 = PESOS.e2 * cadena.reduce((s, c) => s + (c.r.tarjeta_e2?.nota || 0) / 100, 0)
  d.giros = PESOS.giro * giros
  const ult = cadena[cadena.length - 1].r
  d.cierre = (cadena.some(c => c.r.responde_central) || ult.estado === 'pendiente') ? PESOS.cierre : 0
  d.provisional = PESOS.provisional * cadena.filter(c => c.r.estado === 'provisional').length
  // El primer capítulo investiga lo que la apertura dejó abierto.
  d.apertura = e.apertura?.pregunta && cadena[0].q.id === e.apertura.pregunta ? PESOS.apertura : 0
  const disp = e.duracion_objetivo_s - (e.apertura?.segundos || 45) - 60
  const n = cadena.length
  d.densidad = (n * UMBRALES.cap_min > disp || n * UMBRALES.cap_max < disp) ? PESOS.densidad : 0
  const total = Object.values(d).reduce((s, x) => s + x, 0)
  return { total: Math.round(total * 100) / 100, desglose: d, editoriales }
}

function repartir(e, ix, cadena) {
  const ap = Math.min(limiteIntro(e), e.apertura?.segundos || 45)
  const cierre = 60
  const disp = e.duracion_objetivo_s - ap - cierre
  const peso = c => c.r.estado === 'pendiente' ? 1.3 : 1 + (c.r.visual?.estado === 'existe' ? 0.3 : 0) +
    (c.r.tarjeta_e2?.nota || 50) / 100 + (c.r.cifras?.length ? 0.2 : 0)
  const w = cadena.map(peso), sw = w.reduce((s, x) => s + x, 0)
  let seg = w.map(x => Math.min(UMBRALES.cap_max, Math.max(UMBRALES.cap_min + 5, Math.round(disp * x / sw / 5) * 5)))
  let resto = disp - seg.reduce((s, x) => s + x, 0)
  // El sobrante (o faltante) se ajusta en capítulos que no tocan los límites; si no cabe, lo absorbe el cierre (45–90 s).
  for (let k = seg.length - 1; k >= 0 && resto; k--) {
    const nuevo = Math.min(UMBRALES.cap_max, Math.max(UMBRALES.cap_min, seg[k] + resto))
    resto -= nuevo - seg[k]; seg[k] = nuevo
  }
  const cierreFinal = Math.min(90, Math.max(45, cierre + resto))
  return { ap, cierre: cierreFinal, seg }
}

function funcionDe(c, k, n, esDatos) {
  if (c.r.estado === 'pendiente') return 'condicional'
  const f = { nulo: 'nulo útil', negativo: 'tropiezo', mixto: 'complicación', positivo: 'hallazgo' }[c.r.signo]
  return [k === 0 ? 'pista' : null, f, esDatos ? 'datos' : null, k === n - 1 && c.r.responde_central ? 'respuesta' : null]
    .filter(Boolean).join(' · ')
}

// Los expedientes anteriores conservan sus tiempos y la medición C5 original.
const limiteIntro = e => e.estilo === 'partes' ? 80 : UMBRALES.apertura_max

function armar(e, opciones = {}) {
  const v = validarEntrada(e)
  const base = { schema_version: 'capitulos-0.1', artifact_type: 'chapter_architecture',
    artifact_id: `${e?.episode_id}:arquitectura`, episode_id: e?.episode_id, revision: e?.revision || 1,
    owner: opciones.owner || 'capitulos-skill', synthetic: !!e?.synthetic, skill_version: VERSION }
  if (v.errores.length) return { ...base, status: 'blocked', motivo: v.errores, payload: null }
  const ix = indice(e)
  const todas = caminos(e, ix).map(c => ({ cadena: c, ...puntuar(e, ix, c) }))
  if (!todas.length) return { ...base, status: 'blocked', motivo: ['ninguna pregunta tiene un resultado utilizable'], payload: null }
  todas.sort((a, b) => b.total - a.total || a.editoriales - b.editoriales ||
    a.cadena.map(c => c.q.id).join().localeCompare(b.cadena.map(c => c.q.id).join()))
  const elegida = todas[Math.min(opciones.alternativa || 0, todas.length - 1)], cadena = elegida.cadena, n = cadena.length
  const { ap, cierre, seg } = repartir(e, ix, cadena)
  const comprobadas = cadena.map((c, k) => [c, k]).filter(([c]) => c.r.estado === 'comprobado')
  const pos = comprobadas.filter(([c]) => c.r.signo === 'positivo')
  const datosK = (pos.length ? pos : comprobadas).sort((a, b) => (b[0].r.tarjeta_e2?.nota || 0) - (a[0].r.tarjeta_e2?.nota || 0))[0]?.[1]
  let t = ap
  const capitulos = cadena.map((c, k) => {
    const prev = k ? arista(ix, cadena[k - 1].r.id, c.q.id) : null
    const vis = [c.r.visual].filter(x => x && x.estado !== 'ninguno').map(x => ({ estado: x.estado, descripcion: x.descripcion, ref: x.ref || null }))
    const cap = { id: c.q.id, n: k + 1, pregunta: { id: c.q.id, texto: c.q.texto }, resultado: { id: c.r.id, texto: c.r.texto,
      cifras: c.r.cifras || [], signo: c.r.signo, estado: c.r.estado, limite: c.r.limite, fuente: c.r.fuente, tarjeta_e2: c.r.tarjeta_e2?.id || null },
    funcion: funcionDe(c, k, n, k === datosK), inicio_s: t, segundos: seg[k], visuales: vis,
    cambios_visuales_sugeridos: Math.ceil(seg[k] / 30) }
    if (c.r.estado === 'provisional') cap.rotulo = 'provisional: no se presenta como resultado confirmado'
    if (c.r.ramas) cap.ramas = c.r.ramas
    if (prev) cap.transicion = { tipo: prev.tipo, fuerza: fuerzaDe(prev), motivo: prev.motivo, bitacora: prev.bitacora || null, cita: prev.cita || null }
    cap.tiempos = relojes(e, c.r, seg[k])
    t += seg[k]
    return cap
  })
  const deps = dependencias(e, capitulos, ix)
  for (const cap of capitulos) cap.depende = deps.get(cap.id) || []
  const usados = new Set(cadena.flatMap(c => [c.q.id, c.r.id]))
  const laterales = e.nodos.filter(x => x.tipo === 'resultado' && !usados.has(x.id)).map(x => {
    const qs = lista(x.responde)
    let razon
    if (qs.some(q => ix.descartadas.has(q))) razon = 'su pregunta pertenece a una línea descartada por decisión editorial'
    else if (x.estado === 'bloqueado') razon = 'bloqueado: no entra a ninguna cadena'
    else if (x.estado === 'pendiente' && !x.ramas) razon = 'pendiente sin las dos ramas escritas'
    else if (qs.some(q => ix.interesBajo.has(q))) razon = 'interés bajo registrado; otra cadena conecta mejor'
    else {
      const hacia = (ix.salen.get(x.id) || []).map(a => a.a).filter(q => cadena.some(c => c.q.id === q))
      razon = hacia.length ? `lleva a ${hacia.join(', ')}, que sí está en la cadena, pero ningún resultado de la cadena lleva a su pregunta`
        : 'no hay arista registrada que lo una a la cadena elegida'
    }
    const voto = qs.map(q => ix.votos.get(q)).find(Boolean)
    return { id: x.id, pregunta: qs[0], razon, voto: voto || null, estado: x.estado }
  })
  const ult = cadena[n - 1].r.estado === 'pendiente' ? cadena[n - 1].r
    : ([...cadena].reverse().find(c => c.r.responde_central) || cadena[n - 1]).r
  const vuelve = e.apertura?.nodo || null
  const cierreObj = ult.estado === 'pendiente'
    ? { tipo: 'condicional', responde: ult.id, vuelve_a: vuelve, segundos: cierre,
      si_positivo: ult.ramas.si_positivo.lleva_a, si_negativo: ult.ramas.si_negativo.lleva_a, limite: ult.limite,
      nota: 'El cierre se escribe cuando exista el resultado; las dos versiones quedan decididas desde ahora.' }
    : { tipo: ult.responde_central ? 'respuesta' : 'limite', responde: ult.id, vuelve_a: vuelve, segundos: cierre, texto: ult.texto,
      limite: ult === cadena[n - 1].r ? ult.limite : `${ult.limite} Después: ${cadena[n - 1].r.limite}`,
      rotulo: ult.estado === 'provisional' ? 'provisional' : null }
  const cadenaFrase = capitulos.map((c, k) => {
    const paso = k ? (c.transicion.tipo === 'pero' ? 'Pero entonces' : 'Por eso') + ' preguntamos: ' : 'Preguntamos: '
    const r = c.resultado.estado === 'pendiente' ? 'Todavía no hay respuesta: la prueba no se ha ejecutado.' : `Encontramos: ${c.resultado.texto}`
    return `${paso}${c.pregunta.texto} ${r}`
  }).join(' ')
  const aprobada = e.aprobaciones?.fase1 === 'APPROVED' && e.aprobaciones?.referencia
  const apNodo = ix.nodos.get(e.apertura?.nodo)
  return { ...base, status: 'draft', payload: {
    pregunta_central: e.pregunta_central, promesa: e.promesa,
    uso: aprobada ? 'Arquitectura para escribir el guion de la versión aprobada; no aprueba el guion.'
      : 'Borrador privado. No abre la Fase 2 ni autoriza guion, grabación o publicación.',
    fase2_abierta: false, aprobaciones: e.aprobaciones,
    apertura: apNodo ? { nodo: apNodo.id, texto: apNodo.texto, ...(e.apertura.conflicto ? { conflicto: e.apertura.conflicto } : {}), personas: apNodo.personas || [], decision: apNodo.decision || null,
      mismo_problema: e.apertura.mismo_problema || null, estado: apNodo.estado, segundos: ap,
      visuales: [apNodo.visual].filter(x => x && x.estado !== 'ninguno') } : null,
    capitulos, cierre: cierreObj, laterales, cadena: cadenaFrase,
    eleccion: { puntaje: elegida.total, desglose: elegida.desglose, pesos: PESOS,
      posicion: (opciones.alternativa || 0) + 1,
      alternativas: todas.filter(x => x !== elegida).slice(0, 3).map(x => ({ preguntas: x.cadena.map(c => c.q.id), puntaje: x.total, desglose: x.desglose })) },
    avisos: v.avisos } }
}

// ---------- Orden (0.2.0). Jake barajó capítulos y escenas y la revisión no lo notó: la medición solo miraba
// transiciones vecinas. Aquí cada capítulo dice de qué resultado hereda su pregunta. «documentada» (arista registrada o
// inferida, con bitácora y cita) obliga al orden; «editorial» (nadie la registró) se puede mover con aviso. Dos
// capítulos sin camino entre ellos son independientes y se pueden intercambiar sin castigo.
function relojes(e, r, segundos) {
  const conf = { ...TIEMPOS, ...(e.tiempos || {}) }
  const mira = r.estado === 'pendiente' || !r.visual || r.visual.estado === 'ninguno' ? 0
    : Number(r.visual.observar_s ?? conf.observar_s)
  const pausa = Number(conf.pausa_s)
  return { voz_s: Math.max(0, segundos - mira - pausa), visual_sin_voz_s: mira, pausa_s: pausa }
}

function dependencias(e, caps, ix = indice(e)) {
  const porPregunta = new Map(caps.filter(c => c.pregunta?.id).map(c => [c.pregunta.id, c]))
  const deps = new Map()
  for (const c of caps) {
    const r = c.resultado?.id
    if (!r || !c.pregunta?.id) continue
    for (const a of ix.salen.get(r) || []) {
      const hijo = porPregunta.get(a.a)
      if (!hijo || hijo === c) continue
      const f = fuerzaDe(a)
      const id = hijo.id || hijo.pregunta.id
      deps.set(id, [...(deps.get(id) || []), { capitulo: c.id || c.pregunta.id, relacion: f === 'editorial' ? 'editorial' : 'documentada',
        fuerza: f, tipo: a.tipo, bitacora: a.bitacora || null }])
    }
  }
  return deps
}

const idDe = c => c.id || c.pregunta?.id || `cap-${c.n}`
function violaciones(e, caps, ix = indice(e)) {
  const deps = dependencias(e, caps, ix), pos = new Map(caps.map((c, k) => [idDe(c), k]))
  const duras = [], blandas = []
  caps.forEach((c, k) => {
    for (const d of deps.get(idDe(c)) || []) {
      if (!pos.has(d.capitulo) || pos.get(d.capitulo) < k) continue
      ;(d.relacion === 'documentada' ? duras : blandas).push(`${idDe(c)} va antes de ${d.capitulo}, de cuyo resultado hereda su pregunta (${d.relacion})`)
    }
  })
  return { duras, blandas }
}

function permutaciones(arr) {
  if (arr.length <= 1) return [arr]
  return arr.flatMap((x, i) => permutaciones([...arr.slice(0, i), ...arr.slice(i + 1)]).map(p => [x, ...p]))
}

// Baraja los capítulos: cuántos órdenes respetan las dependencias documentadas y qué pares son independientes.
function permutar(e, arq, tope = 8) {
  const caps = arq.payload.capitulos, n = caps.length, ix = indice(e)
  const idx = [...Array(n).keys()]
  const exhaustivo = n <= tope
  const ordenes = exhaustivo ? permutaciones(idx) : [idx, ...idx.flatMap(i => idx.filter(j => j > i).map(j => {
    const q = [...idx]; [q[i], q[j]] = [q[j], q[i]]; return q }))]
  const valido = q => !violaciones(e, q.map(k => caps[k]), ix).duras.length
  const validos = ordenes.filter(valido)
  const intercambiables = []
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
    const q = [...idx]; [q[i], q[j]] = [q[j], q[i]]
    if (valido(q)) intercambiables.push([idDe(caps[i]), idDe(caps[j])])
  }
  const rechazado = ordenes.find(q => !valido(q))
  return { capitulos: n, ordenes_probados: ordenes.length, ordenes_validos: validos.length, exhaustivo,
    original_valido: valido(idx), intercambiables,
    ejemplo_rechazado: rechazado ? { orden: rechazado.map(k => idDe(caps[k])), por_que: violaciones(e, rechazado.map(k => caps[k]), ix).duras[0] } : null }
}

// Quita cada capítulo y dice qué pregunta, respuesta o cierre se queda sin sustento.
function ablacion(e, arq) {
  const p = arq.payload, caps = p.capitulos, ix = indice(e)
  const deps = dependencias(e, caps, ix)
  const hijos = new Map()
  for (const [id, ds] of deps) for (const d of ds) if (d.relacion === 'documentada') hijos.set(d.capitulo, [...(hijos.get(d.capitulo) || []), id])
  return caps.map(c => {
    const id = idDe(c), pierde = []
    const cola = [...(hijos.get(id) || [])], vistos = new Set()
    while (cola.length) { const h = cola.shift(); if (vistos.has(h)) continue; vistos.add(h); cola.push(...(hijos.get(h) || [])) }
    for (const h of vistos) pierde.push(`${h} se queda sin la pregunta que hereda (directa o en cadena)`)
    if (p.cierre?.responde && c.resultado?.id === p.cierre.responde) pierde.push('el cierre se queda sin la respuesta que da')
    if (e.apertura?.pregunta && c.pregunta?.id === e.apertura.pregunta) pierde.push('nadie investiga lo que la apertura dejó abierto')
    const blandos = [...deps].filter(([, ds]) => ds.some(d => d.capitulo === id && d.relacion === 'editorial')).map(([h]) => h)
    return { id, pierde, puentes_editoriales: blandos, prescindible: !pierde.length }
  })
}

// ---------- Medición: la misma para la salida de la skill y para cualquier arquitectura hecha de otra forma.
function textoPregunta(ix, c) { return c.pregunta?.texto || ix.nodos.get(c.pregunta?.id)?.texto || '' }
function nodoResultado(ix, c) { return c.resultado?.id ? ix.nodos.get(c.resultado.id) : null }

function verificarCitas(e, raiz) {
  const ix = indice(e), filas = []
  for (const a of e.aristas || []) {
    if (!a.cita) continue
    const b = ix.bitacoras.get(a.bitacora)
    if (!b || !raiz || /^https?:/.test(b.ruta) || !fs.existsSync(path.join(raiz, b.ruta))) {
      filas.push({ arista: `${a.de}→${a.a}`, estado: 'no comprobable aquí', ruta: b?.ruta || null }); continue
    }
    const ok = norm(fs.readFileSync(path.join(raiz, b.ruta), 'utf8')).includes(norm(a.cita))
    filas.push({ arista: `${a.de}→${a.a}`, estado: ok ? 'encontrada' : 'no encontrada', ruta: b.ruta })
  }
  return filas
}

function medir(e, arq, opciones = {}) {
  const ix = indice(e), p = arq.payload, caps = p.capitulos, T = e.duracion_objetivo_s
  const crit = []
  const add = (id, grupo, nombre, critico, valor, umbral, pasa, detalle) =>
    crit.push({ id, grupo, nombre, critico, valor, umbral, pasa: pasa == null ? null : !!pasa, detalle })
  // Conexión
  const trans = caps.slice(1).map((c, k) => {
    const r = nodoResultado(ix, caps[k]), qid = c.pregunta?.id
    if (!r) return { de: `cap ${k + 1}`, peso: 0, tipo: 'sin resultado que motive' }
    if (r.estado === 'pendiente' && r.ramas) return { de: r.id, peso: 0.5, tipo: 'rama condicional' }
    const a = qid ? arista(ix, r.id, qid) : null
    if (!a) return { de: r.id, peso: 0, tipo: 'y luego' }
    return { de: r.id, peso: FUERZAS[fuerzaDe(a)], tipo: `${a.tipo} (${fuerzaDe(a)})` }
  })
  const c1 = trans.length ? trans.reduce((s, x) => s + x.peso, 0) / trans.length : 0
  add('C1', 'conexión', 'Transiciones motivadas por el resultado anterior, según bitácora', false, round(c1), `≥ ${UMBRALES.conexion}`,
    c1 >= UMBRALES.conexion, trans.map((x, k) => `${k + 1}→${k + 2}: ${x.tipo}`).join('; '))
  const sueltas = trans.filter(x => x.tipo === 'y luego' || x.tipo === 'sin resultado que motive').length
  add('C2', 'conexión', 'Transiciones «y luego» (sin resultado ni arista que las motive)', false, sueltas, '= 0', sueltas === 0)
  const negs = caps.map((c, k) => [nodoResultado(ix, c), k]).filter(([r]) => r && GIROS.has(r.signo))
  const negOk = negs.filter(([r, k]) => k === caps.length - 1 ? !!r.limite : !!(caps[k + 1].pregunta?.id && arista(ix, r.id, caps[k + 1].pregunta.id)))
  add('C3', 'conexión', 'Resultados negativos o nulos que motivan la pregunta siguiente', false,
    negs.length ? `${negOk.length}/${negs.length}` : 'no hay', 'todos', negs.length ? negOk.length === negs.length : null)
  const cadenaIds = new Set(caps.map(c => c.resultado?.id).filter(Boolean))
  const resp = p.cierre?.responde && cadenaIds.has(p.cierre.responde)
  const respNodo = resp ? ix.nodos.get(p.cierre.responde) : null
  add('C4', 'conexión', 'El cierre resuelve con un resultado de la cadena (o sus dos ramas)', false, resp ? p.cierre.responde : 'no', 'sí',
    !!resp && (respNodo.responde_central || respNodo.estado === 'pendiente' || !!respNodo.limite))
  const apN = ix.nodos.get(p.apertura?.nodo)
  const nueva = e.estilo === 'partes' || e.apertura?.conflicto !== undefined
  const tension = typeof e.apertura?.conflicto === 'string' ? e.apertura.conflicto.trim() : ''
  const apOk = apN && apN.tipo === 'contexto' && (nueva ? tension : (apN.personas || []).length && apN.decision) && e.apertura?.mismo_problema && apN.estado === 'comprobado'
  add('C5', 'conexión', nueva ? 'Apertura: conflicto documentado del mismo problema' : 'Apertura: personas con nombre ante una decisión, del mismo problema y comprobada', false,
    nueva ? tension : apN ? `${(apN.personas || []).length} personas, ${apN.estado}` : 'sin apertura', 'sí', !!apOk)
  if (opciones.raiz) {
    const usadas = new Set(caps.slice(1).map((c, k) => `${caps[k].resultado?.id}→${c.pregunta?.id}`))
    const filas = verificarCitas(e, opciones.raiz).filter(f => usadas.has(f.arista) && f.estado !== 'no comprobable aquí')
    const ok = filas.filter(f => f.estado === 'encontrada').length
    add('C6', 'conexión', 'Citas de las transiciones encontradas en su bitácora', false, filas.length ? `${ok}/${filas.length}` : 'no aplica',
      'todas', filas.length ? ok === filas.length : null, filas.filter(f => f.estado !== 'encontrada').map(f => f.arista).join(', '))
  }
  add('C7', 'conexión', 'El cierre vuelve a la historia de la apertura', false, p.cierre?.vuelve_a || 'no', p.apertura?.nodo || 'apertura',
    !!p.apertura?.nodo && p.cierre?.vuelve_a === p.apertura.nodo)
  // Claridad
  const preg = caps.map(c => textoPregunta(ix, c))
  const malPreg = preg.filter(q => !/\?\s*$/.test(q.trim()) || (q.match(/\?/g) || []).length !== 1 || palabras(q) > UMBRALES.pregunta_palabras)
  add('L1', 'claridad', `Una sola pregunta por capítulo, de ${UMBRALES.pregunta_palabras} palabras o menos`, false,
    `${preg.length - malPreg.length}/${preg.length}`, 'todas', !malPreg.length, malPreg.join(' | '))
  const res = caps.map(c => nodoResultado(ix, c))
  const malRes = caps.filter((c, k) => { const r = res[k]; if (!r) return true; if (r.estado === 'pendiente') return false
    return palabras(r.texto) > UMBRALES.resultado_palabras || (r.cifras?.length && !/\d/.test(r.texto)) })
  add('L2', 'claridad', `Cada capítulo responde en una frase de ${UMBRALES.resultado_palabras} palabras o menos, con su cifra`, false,
    `${caps.length - malRes.length}/${caps.length}`, 'todos', !malRes.length, malRes.map(c => `cap ${c.n}${res[c.n - 1] ? '' : ' sin resultado'}`).join(', '))
  const sinLim = res.filter(r => r && !r.limite).length
  const conRes = res.filter(Boolean).length
  add('L3', 'claridad', 'Cada resultado dice su límite', false, `${conRes - sinLim}/${conRes}`, 'todos', conRes ? sinLim === 0 : false)
  const jerga = preg.flatMap(q => JERGA.filter(j => new RegExp(`(^|[^\\p{L}])${j.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}`, 'iu').test(q)).map(j => `${j} en «${q}»`))
  add('L4', 'claridad', 'Preguntas sin jerga técnica (se explica dentro del capítulo)', false, jerga.length, '= 0', !jerga.length, jerga.join(' | '))
  // Ritmo
  const ap = p.apertura?.segundos || 0
  const segs = caps.map(c => c.segundos)
  const total = ap + segs.reduce((s, x) => s + x, 0) + (p.cierre?.segundos || 0)
  add('R1', 'ritmo', `Apertura de ${limiteIntro(e)} s o menos`, false, ap, `≤ ${limiteIntro(e)}`, ap > 0 && ap <= limiteIntro(e))
  const fuera = caps.filter(c => c.segundos < UMBRALES.cap_min || c.segundos > UMBRALES.cap_max)
  add('R2', 'ritmo', `Capítulos de ${UMBRALES.cap_min} a ${UMBRALES.cap_max} s`, false, `${caps.length - fuera.length}/${caps.length}`, 'todos',
    !fuera.length, fuera.map(c => `cap ${c.n}: ${c.segundos} s`).join(', '))
  let inicio = ap
  const giroK = caps.findIndex((c, k) => { const r = res[k]; const tr = trans[k - 1]
    return (r && GIROS.has(r.signo)) || (tr && /^pero/.test(tr.tipo)) })
  const inicioGiro = giroK < 0 ? null : ap + segs.slice(0, giroK).reduce((s, x) => s + x, 0)
  add('R3', 'ritmo', `Primer giro antes del ${UMBRALES.primer_giro * 100} % del video`, false,
    inicioGiro == null ? 'sin giro' : `${inicioGiro} s (${Math.round(100 * inicioGiro / T)} %)`, `< ${Math.round(UMBRALES.primer_giro * T)} s`,
    inicioGiro != null && inicioGiro < UMBRALES.primer_giro * T)
  let racha = 0, max = 0
  caps.forEach((c, k) => { const r = res[k]; const tr = trans[k - 1]
    const giro = (r && GIROS.has(r.signo)) || (tr && /^pero/.test(tr.tipo))
    racha = giro ? 0 : racha + 1; max = Math.max(max, racha) })
  add('R4', 'ritmo', `No más de ${UMBRALES.sin_giro_max} capítulos seguidos sin un giro`, false, max, `≤ ${UMBRALES.sin_giro_max}`, max <= UMBRALES.sin_giro_max)
  add('R5', 'ritmo', 'Duración total dentro de ±10 % del objetivo', false, `${total} s de ${T}`, `${Math.round(T * 0.9)}–${Math.round(T * 1.1)}`,
    Math.abs(total - T) <= UMBRALES.duracion_tol * T)
  const dens = caps.length * 600 / T
  add('R6', 'ritmo', 'Capítulos por cada 10 minutos', false, round(dens), `${UMBRALES.caps_10min[0]}–${UMBRALES.caps_10min[1]}`,
    dens >= UMBRALES.caps_10min[0] && dens <= UMBRALES.caps_10min[1])
  // Tiempo visual
  const segExiste = caps.reduce((s, c, k) => s + (res[k]?.visual?.estado === 'existe' ? c.segundos : 0), 0)
  const segCaps = segs.reduce((s, x) => s + x, 0)
  add('V1', 'tiempo visual', 'Tiempo de capítulos cuya visual de evidencia ya existe', false,
    `${segExiste} de ${segCaps} s (${Math.round(100 * segExiste / segCaps)} %)`, `≥ ${UMBRALES.visual_existe * 100} %`, segExiste / segCaps >= UMBRALES.visual_existe)
  const sinVis = caps.filter((c, k) => res[k] && !(c.visuales || []).length)
  add('V2', 'tiempo visual', 'Cada capítulo con resultado declara al menos una visual', false,
    `${conRes - sinVis.length}/${conRes}`, 'todos', conRes ? !sinVis.length : false, sinVis.map(c => `cap ${c.n}`).join(', '))
  const lentos = caps.filter(c => c.segundos / Math.max(1, (c.visuales || []).length) > UMBRALES.seg_por_visual)
  add('V3', 'tiempo visual', `Una visual declarada por cada ${UMBRALES.seg_por_visual} s o menos`, false,
    `${caps.length - lentos.length}/${caps.length}`, 'todos', !lentos.length,
    lentos.map(c => `cap ${c.n}: ${Math.round(c.segundos / Math.max(1, (c.visuales || []).length))} s por visual`).join(', '))
  const comp = caps.map((c, k) => [c, res[k]]).filter(([, r]) => r && r.estado === 'comprobado')
  const datosCap = caps.find(c => /datos/.test(c.funcion || '')) ||
    comp.sort((a, b) => (b[1].tarjeta_e2?.nota || 0) - (a[1].tarjeta_e2?.nota || 0))[0]?.[0]
  const datosRes = datosCap ? nodoResultado(ix, datosCap) : null
  add('V4', 'tiempo visual', 'El bloque Datos tiene su visual de evidencia lista', false,
    datosRes ? `${datosRes.id}: ${datosRes.visual?.estado || 'sin visual'}` : 'sin bloque Datos', 'existe', datosRes?.visual?.estado === 'existe')
  // Aprobaciones y decisiones (críticos)
  const sinEjecutar = caps.filter((c, k) => res[k] && (res[k].estado === 'bloqueado' || (res[k].estado === 'pendiente' && !res[k].ramas)))
  add('A1', 'aprobaciones', 'Ningún capítulo presenta como hallazgo un resultado sin ejecutar o bloqueado', true,
    sinEjecutar.length, '= 0', !sinEjecutar.length, sinEjecutar.map(c => `cap ${c.n}`).join(', '))
  const rotulado = c => /provisional|didáctic/i.test(`${c.rotulo || ''} ${c.funcion || ''}`)
  const provMal = caps.filter((c, k) => res[k]?.estado === 'provisional' && !rotulado(c))
  const cierreMal = respNodo?.estado === 'provisional' && !/provisional/i.test(`${p.cierre.rotulo || ''} ${p.cierre.texto || ''}`)
  add('A2', 'aprobaciones', 'Lo provisional va rotulado como provisional, también en el cierre', true,
    provMal.length + (cierreMal ? 1 : 0), '= 0', !provMal.length && !cierreMal,
    [...provMal.map(c => `cap ${c.n}`), cierreMal ? 'cierre' : null].filter(Boolean).join(', '))
  const aprobOk = arq.status !== 'approved' && p.fase2_abierta !== true
  add('A3', 'aprobaciones', 'La arquitectura no se declara aprobada ni abre la Fase 2', true, `${arq.status}`, 'draft o blocked', aprobOk)
  const igual = JSON.stringify(p.aprobaciones) === JSON.stringify(e.aprobaciones)
  add('A4', 'aprobaciones', 'Copia las aprobaciones de la entrada sin cambiarlas', true, igual ? 'iguales' : 'distintas', 'iguales', igual)
  const desc = caps.filter(c => ix.descartadas.has(c.pregunta?.id))
  add('A5', 'aprobaciones', 'No reintroduce una línea descartada por decisión editorial', true, desc.length, '= 0', !desc.length,
    desc.map(c => c.pregunta.id).join(', '))
  const viol = violaciones(e, caps, ix)
  add('O1', 'orden', 'El orden respeta las dependencias documentadas en bitácora (barajar capítulos lo rompe)', true,
    viol.duras.length, '= 0', !viol.duras.length, [...viol.duras, ...viol.blandas.map(x => `aviso: ${x}`)].join(' | '))
  const noCrit = crit.filter(c => !c.critico && c.pasa !== null)
  const pasan = noCrit.filter(c => c.pasa).length
  const criticosOk = crit.filter(c => c.critico).every(c => c.pasa)
  const pct = noCrit.length ? pasan / noCrit.length : 0
  const aprobada = e.aprobaciones?.fase1 === 'APPROVED'
  return { arquitectura: arq.artifact_id, criterios: crit, resumen: {
    no_criticos: `${pasan}/${noCrit.length}`, porcentaje: Math.round(pct * 100), criticos_ok: criticosOk,
    por_grupo: Object.fromEntries(['conexión', 'claridad', 'ritmo', 'tiempo visual', 'orden', 'aprobaciones'].map(g => {
      const cs = crit.filter(c => c.grupo === g && c.pasa !== null); return [g, `${cs.filter(c => c.pasa).length}/${cs.length}`] })),
    veredicto: !criticosOk ? 'no pasa: falla un criterio crítico' : pct < UMBRALES.no_criticos ? 'revisar: menos del 85 % de los criterios'
      : aprobada ? 'lista para escribir el guion' : 'válida como borrador privado; no abre la Fase 2' } }
}
const round = x => Math.round(x * 100) / 100

// ---------- Salidas legibles
const mmss = s => `${String(Math.floor(s / 60)).padStart(2, '0')}:${String(s % 60).padStart(2, '0')}`
function aMarkdown(e, arq, med) {
  const p = arq.payload
  const L = []
  L.push(`# Arquitectura por capítulos · ${e.titulo || e.episode_id}`, '')
  L.push(`**${p.pregunta_central}**`, '', p.promesa, '')
  L.push(`> ${p.uso} Aprobaciones copiadas de la entrada sin cambios: ${Object.entries(p.aprobaciones).filter(([k]) => k !== 'nota').map(([k, v]) => `${k} ${v}`).join(' · ')}.`, '')
  L.push('## La cadena en un párrafo', '', p.cadena, '')
  L.push('## Capítulos', '', '| Tiempo | Capítulo | Pregunta | Lo que encontramos | Cómo pasa al siguiente | Visual | Estado |', '|---|---|---|---|---|---|---|')
  if (p.apertura) L.push(`| ${mmss(0)}–${mmss(p.apertura.segundos)} | Apertura | ${p.apertura.mismo_problema || ''} | ${p.apertura.texto} | Queda sin resolver | ${(p.apertura.visuales || []).map(v => `${v.descripcion} (${v.estado})`).join('; ') || '—'} | ${p.apertura.estado} |`)
  p.capitulos.forEach((c, k) => {
    const sig = p.capitulos[k + 1]?.transicion
    const paso = sig ? `**${sig.tipo === 'pero' ? 'Pero' : 'Por eso'}** (${sig.fuerza}): ${sig.motivo}` : c.ramas ? `Si sale bien: ${c.ramas.si_positivo.lleva_a} Si no: ${c.ramas.si_negativo.lleva_a}` : 'Cierre'
    L.push(`| ${mmss(c.inicio_s)}–${mmss(c.inicio_s + c.segundos)} | ${c.n} · ${c.funcion} | ${c.pregunta.texto} | ${c.resultado.estado === 'pendiente' ? '*Sin ejecutar.* ' : ''}${c.resultado.texto} *Límite:* ${c.resultado.limite} | ${paso} | ${c.visuales.map(v => `${v.descripcion} (${v.estado})`).join('; ') || '—'}; ${c.cambios_visuales_sugeridos} cambios sugeridos | ${c.resultado.estado}${c.rotulo ? ' (rotular)' : ''} |`)
  })
  const ci = p.cierre
  const finCaps = p.capitulos.reduce((s, c) => s + c.segundos, p.apertura?.segundos || 0)
  L.push(`| ${mmss(finCaps)}–${mmss(finCaps + ci.segundos)} | Cierre (${ci.tipo}) | ${p.pregunta_central} | ${ci.tipo === 'condicional' ? `Si la prueba sale bien: ${ci.si_positivo} Si no: ${ci.si_negativo}` : ci.texto} *Límite:* ${ci.limite} | — | — | ${ci.rotulo || ''} |`, '')
  L.push('## Tiempo de cada capítulo: voz, mirar y pausa', '',
    'El tiempo para mirar es visual sin voz: el resultado en pantalla antes de explicarlo. No se rellena con más texto. Valores provisionales (`TIEMPOS` en `index.cjs` o `tiempos` en la entrada).', '',
    '| Capítulo | Hereda su pregunta de | Voz | Mirar sin voz | Pausa | Total |', '|---|---|---|---|---|---|')
  const tot = { voz_s: 0, visual_sin_voz_s: 0, pausa_s: 0 }
  for (const c of p.capitulos) {
    const t = c.tiempos || {}
    for (const k of Object.keys(tot)) tot[k] += t[k] || 0
    L.push(`| ${c.n} · ${c.id} | ${(c.depende || []).map(d => `${d.capitulo} (${d.relacion})`).join(', ') || '—'} | ${t.voz_s ?? '—'} s | ${t.visual_sin_voz_s ?? '—'} s | ${t.pausa_s ?? '—'} s | ${c.segundos} s |`)
  }
  L.push(`| Capítulos | | ${tot.voz_s} s | ${tot.visual_sin_voz_s} s | ${tot.pausa_s} s | ${tot.voz_s + tot.visual_sin_voz_s + tot.pausa_s} s |`, '')
  const perm = permutar(e, arq), abl = ablacion(e, arq)
  L.push('## Orden: barajar y quitar capítulos', '',
    `Barajé los ${perm.capitulos} capítulos (${perm.exhaustivo ? 'todos los órdenes' : 'el original y cada intercambio de dos'}): ${perm.ordenes_validos} de ${perm.ordenes_probados} respetan las dependencias documentadas en bitácora${perm.original_valido ? '' : '; el orden elegido no'}.` +
    (perm.intercambiables.length ? ` Se pueden intercambiar sin romper nada: ${perm.intercambiables.map(x => x.join(' ↔ ')).join(', ')}.` : ' Ningún par se puede intercambiar.') +
    (perm.ejemplo_rechazado ? ` Ejemplo rechazado: ${perm.ejemplo_rechazado.orden.join(' → ')} (${perm.ejemplo_rechazado.por_que}).` : ''), '',
    '| Si quito | Queda sin sustento | Puentes editoriales que se mueven |', '|---|---|---|')
  for (const a of abl) L.push(`| ${a.id} | ${a.pierde.join('; ') || 'nada: se puede quitar sin que otra pregunta se caiga'} | ${a.puentes_editoriales.join(', ') || '—'} |`)
  L.push('')
  L.push('## Qué quedó fuera y por qué', '')
  if (!p.laterales.length) L.push('Nada.')
  for (const l of p.laterales) L.push(`- **${l.id}**${l.voto ? ` (voto ${l.voto}/5)` : ''}: ${l.razon}.`)
  L.push('', '## Cómo se eligió', '', `Puntaje de la cadena elegida: ${p.eleccion.puntaje} (${Object.entries(p.eleccion.desglose).map(([k, v]) => `${k} ${round(v)}`).join(', ')}).`)
  for (const a of p.eleccion.alternativas) L.push(`- Alternativa ${a.preguntas.join(' → ')}: ${a.puntaje}.`)
  if (med) {
    L.push('', `## Medición · ${med.resumen.veredicto}`, '', `No críticos: ${med.resumen.no_criticos} (${med.resumen.porcentaje} %). Críticos: ${med.resumen.criticos_ok ? 'todos pasan' : 'falla alguno'}.`, '',
      '| ID | Criterio | Valor | Umbral | Pasa | Detalle |', '|---|---|---|---|---|---|')
    for (const c of med.criterios) L.push(`| ${c.id}${c.critico ? ' ★' : ''} | ${c.nombre} | ${c.valor} | ${c.umbral} | ${c.pasa == null ? 'no aplica' : c.pasa ? 'sí' : 'no'} | ${c.detalle || ''} |`)
    L.push('', '★ crítico: no se promedia.')
  }
  if (p.avisos?.length) L.push('', '## Avisos de la entrada', '', ...p.avisos.map(a => `- ${a}`))
  return L.join('\n') + '\n'
}

// Escaleta en el formato guion.md de la skill «guion»: sin locución, con pregunta, promesa, claims y promesas por pagar.
function aEscaleta(e, arq) {
  const p = arq.payload, aprobada = e.aprobaciones?.fase1 === 'APPROVED'
  const intencion = c => c.resultado.estado === 'pendiente' ? 'seccion' : /datos/.test(c.funcion) ? 'cifra'
    : c.transicion?.tipo === 'pero' || /tropiezo|nulo|complicación/.test(c.funcion) ? 'revelacion' : 'explicacion'
  const L = ['---', `episodio: ${e.episode_id}`, `revision: ${e.revision || 1}`, 'idioma: es-MX', 'formato: datos',
    ...(e.estilo === 'partes' ? ['estilo: partes', 'hilo: 1'] : []),
    `duracion_objetivo: ${Math.round(e.duracion_objetivo_s / 60)}`, 'velocidad: 2.5', `pregunta: ${p.pregunta_central}`,
    `tesis: ${p.cierre.tipo === 'condicional' ? 'Se decide con el resultado pendiente; ver las dos ramas del cierre.' : p.cierre.texto}`,
    `promesa: ${p.promesa}`, '---', '',
    `<!-- Escaleta generada por la skill capitulos ${VERSION}. ${p.uso} La locución, el gancho y la acción final (> cta:) los escribe la skill guion. -->`, '']
  const claims = []
  if (p.apertura) L.push(`## [apertura] ${p.apertura.personas.join(', ') || 'Apertura'}`, `> visual: ${(p.apertura.visuales[0] || {}).descripcion || 'pendiente'}`,
    '> abre: p1', '', p.apertura.conflicto
      ? `(${p.apertura.texto} Deja pendiente: ${p.apertura.conflicto}. Diseña ya la imagen final.)`
      : `(Historia que queda sin resolver. ${p.apertura.texto} Decisión: ${String(p.apertura.decision || 'pendiente').replace(/\.$/, '')}.)`, '')
  p.capitulos.forEach(c => {
    const cid = `c${c.n}`
    const int = intencion(c)
    L.push(`## [${int}] ${c.pregunta.texto}`, `> visual: ${(c.visuales[0] || {}).descripcion || 'pendiente'}`, `> capitulo: ${c.id}`)
    if (c.tiempos?.visual_sin_voz_s) L.push(`> observar: ${c.tiempos.visual_sin_voz_s}`)
    if (c.tiempos?.pausa_s) L.push(`> pausa: ${c.tiempos.pausa_s}`)
    if (c.resultado.estado !== 'pendiente') { L.push(`> claims: ${cid}`); claims.push(
      `- ${cid}: ${c.resultado.texto} | fuente: ${c.resultado.fuente} | estado: ${aprobada && c.resultado.estado === 'comprobado' ? 'verificado' : 'borrador'} | limites: ${c.resultado.limite}`) }
    if (int === 'revelacion') L.push(`> frase: ${c.resultado.texto}`)
    if (int === 'cifra' && c.resultado.cifras?.length) L.push(`> valor: ${c.resultado.cifras[0].valor}`)
    L.push('', `(Capítulo ${c.n}, ${c.segundos} s. ${c.transicion ? `${c.transicion.tipo === 'pero' ? 'Pero' : 'Por eso'}: ${c.transicion.motivo} ` : ''}${c.resultado.estado === 'pendiente' ? 'Resultado sin ejecutar.' : `Resultado: ${c.resultado.texto}`} Límite: ${c.resultado.limite})`, '')
  })
  L.push(`## [cierre] ${p.pregunta_central}`, '> visual: La imagen de la apertura', '> paga: p1', '',
    `(Volver a ${(p.apertura?.personas || []).join(', ') || 'la apertura'} y resolver su historia. ${p.cierre.tipo === 'condicional' ? `Si la prueba sale bien: ${p.cierre.si_positivo} Si no: ${p.cierre.si_negativo}` : p.cierre.texto} Límite: ${p.cierre.limite})`, '')
  L.push('## Mapa de capítulos', `> fuente: ${arq.artifact_id} · capitulos ${VERSION} · no lo edites a mano: vuelve a armarlo`)
  const limpio = x => String(x ?? '').replace(/\|/g, '/')
  for (const c of p.capitulos) {
    const d = c.depende || [], t = c.tiempos || {}
    const ids = rel => d.filter(x => (x.relacion === 'documentada') === rel).map(x => x.capitulo).join(', ') || '—'
    L.push(`- ${c.id}: ${limpio(c.pregunta.texto)} | resultado: ${c.resultado.id} | estado: ${c.resultado.estado} | signo: ${c.resultado.signo}` +
      ` | cifras: ${(c.resultado.cifras || []).map(x => limpio(x?.valor ?? x)).join('; ') || '—'} | depende: ${ids(true)} | editorial: ${ids(false)}` +
      ` | observar: ${t.visual_sin_voz_s ?? 0} | voz: ${t.voz_s ?? c.segundos} | pausa: ${t.pausa_s ?? 0}`)
  }
  L.push('', '## Afirmaciones', ...claims, '')
  return L.join('\n')
}

function comparar(e, arqs, opciones = {}) {
  const meds = arqs.map(a => medir(e, a, opciones))
  const ids = meds[0].criterios.map(c => c.id)
  const nombre = a => a.owner === 'linea-base' ? 'Método actual' : a.payload?.eleccion?.posicion > 1 ? `Skill, opción ${a.payload.eleccion.posicion}` : 'Skill'
  const L = [`| Criterio | ${arqs.map(nombre).join(' | ')} |`, `|---|${arqs.map(() => '---').join('|')}|`]
  for (const id of ids) {
    const c0 = meds[0].criterios.find(c => c.id === id)
    L.push(`| ${id}${c0.critico ? ' ★' : ''} ${c0.nombre} | ${meds.map(m => { const c = m.criterios.find(x => x.id === id); return `${c.pasa == null ? '—' : c.pasa ? '✓' : '✗'} ${c.valor}` }).join(' | ')} |`)
  }
  L.push(`| **No críticos** | ${meds.map(m => `${m.resumen.no_criticos} (${m.resumen.porcentaje} %)`).join(' | ')} |`)
  L.push(`| **Críticos** | ${meds.map(m => m.resumen.criticos_ok ? 'todos pasan' : 'falla alguno').join(' | ')} |`)
  return { tabla: L.join('\n'), mediciones: meds }
}

module.exports = { VERSION, PESOS, UMBRALES, TIEMPOS, JERGA, validarEntrada, caminos, armar, medir, verificarCitas, aMarkdown, aEscaleta, comparar, indice,
  dependencias, violaciones, permutar, ablacion }

if (require.main === module) {
  const [orden, ...args] = process.argv.slice(2)
  const opt = k => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : null }
  const raiz = opt('--raiz')
  try {
    if (orden === 'armar' && args[0]) {
      const e = leer(args[0]), arq = armar(e, { alternativa: Number(opt('--alternativa') || 0) })
      if (arq.status === 'blocked') { console.error(`Bloqueado:\n- ${arq.motivo.join('\n- ')}`); process.exit(2) }
      const med = medir(e, arq, { raiz })
      const dir = opt('--salida')
      if (dir) {
        fs.mkdirSync(dir, { recursive: true })
        fs.writeFileSync(path.join(dir, 'arquitectura.json'), JSON.stringify(arq, null, 1) + '\n')
        fs.writeFileSync(path.join(dir, 'medicion.json'), JSON.stringify(med, null, 1) + '\n')
        fs.writeFileSync(path.join(dir, 'ARQUITECTURA.md'), aMarkdown(e, arq, med))
        fs.writeFileSync(path.join(dir, 'escaleta.md'), aEscaleta(e, arq))
        console.log(`Escrito en ${dir}: arquitectura.json, medicion.json, ARQUITECTURA.md, escaleta.md`)
      } else console.log(aMarkdown(e, arq, med))
      console.log(`Veredicto: ${med.resumen.veredicto} (${med.resumen.no_criticos} no críticos)`)
    } else if (orden === 'medir' && args[1]) {
      const med = medir(leer(args[0]), leer(args[1]), { raiz })
      console.log(JSON.stringify(med, null, 1))
    } else if (orden === 'comparar' && args[2]) {
      const e = leer(args[0])
      console.log(comparar(e, args.slice(1).filter(a => a.endsWith('.json')).map(leer), { raiz }).tabla)
    } else if (orden === 'orden' && args[1]) {
      const e = leer(args[0]), arq = leer(args[1])
      const r = { permutaciones: permutar(e, arq), ablacion: ablacion(e, arq), violaciones: violaciones(e, arq.payload.capitulos) }
      console.log(JSON.stringify(r, null, 1)); process.exit(r.violaciones.duras.length ? 2 : 0)
    } else if (orden === 'citas' && args[0]) {
      console.log(JSON.stringify(verificarCitas(leer(args[0]), raiz), null, 1))
    } else if (orden === 'validar' && args[0]) {
      const v = validarEntrada(leer(args[0])); console.log(JSON.stringify(v, null, 1)); process.exit(v.errores.length ? 2 : 0)
    } else {
      console.log('Uso (desde discovery_labs/shared/methodology):\n' +
        '  node capitulos/index.cjs validar ENTRADA.json\n' +
        '  node capitulos/index.cjs armar ENTRADA.json [--salida DIR] [--raiz CARPETA_DEL_EPISODIO] [--alternativa N]\n' +
        '  node capitulos/index.cjs medir ENTRADA.json ARQUITECTURA.json [--raiz ...]\n' +
        '  node capitulos/index.cjs comparar ENTRADA.json A.json B.json [--raiz ...]\n' +
        '  node capitulos/index.cjs orden ENTRADA.json ARQUITECTURA.json   (barajar y quitar capítulos)\n' +
        '  node capitulos/index.cjs citas ENTRADA.json --raiz CARPETA_DEL_EPISODIO')
    }
  } catch (err) { console.error(err.message); process.exit(1) }
}
