'use strict'
// partes · agrupa los capítulos que ya armó `capitulos` y anuncia (o no) cada corte. No elige, reordena ni mide
// capítulos: eso sigue en ../index.cjs. Sin red, sin modelos, sin dependencias.
//   node capitulos/partes/index.cjs validar PLAN.json
//   node capitulos/partes/index.cjs construir PLAN.json --salida DIR
//   node capitulos/partes/index.cjs comprobar PLAN.json DIR      (¿las dos versiones difieren solo en el anuncio?)
const fs = require('node:fs')
const path = require('node:path')
const crypto = require('node:crypto')
const C = require('../index.cjs')

const VERSION = '0.1.0'
const NOMBRES = ['uno', 'dos', 'tres', 'cuatro', 'cinco', 'seis', 'siete', 'ocho', 'nueve']
const RELACIONES = ['responde', 'desplaza', 'complica']
const ENLACES = ['pregunta', 'promesa', 'afirmacion']
const UMBRALES = { partes_min: 3, partes_max: 5, parecido_max: 0.5, titulo_palabras: 7, velocidad: 2.5 }
const VACIAS = new Set(('a al ante bajo como con cual cuando de del desde donde el ella ellos en entre era eran es esa ese eso esta este esto ' +
  'fue ha hay la las le les lo los mas me mi muy ni no nos o para pero poco por porque que quien se ser si sin sobre son su sus tan te tiene ' +
  'todo todos tu un una uno unos y ya otra otro cada solo hasta hacia nadie alguien').split(' '))

const texto = p => fs.readFileSync(p, 'utf8').replace(/\r\n/g, '\n') // las huellas no dependen del sistema
const leer = p => JSON.parse(texto(p))
const sha = x => crypto.createHash('sha256').update(x).digest('hex')
const llano = s => String(s ?? '').normalize('NFD').replace(/\p{M}/gu, '').toLowerCase()
const palabras = s => llano(s).match(/[\p{L}\p{N}]+/gu) || []
const raices = s => new Set(palabras(s).filter(w => w.length > 3 && !VACIAS.has(w)).map(w => w.slice(0, 5)))
const numeros = s => (String(s ?? '').match(/\d+(?:[.,]\d+)*/g) || []).map(x => x.replace(',', '.'))
const comunes = (a, b) => [...raices(a)].filter(x => raices(b).has(x))
const parecido = (a, b) => { const A = raices(a), B = raices(b), n = [...A].filter(x => B.has(x)).length; return n / (new Set([...A, ...B]).size || 1) }
const mmss = s => `${String(Math.floor(s / 60)).padStart(2, '0')}:${String(Math.round(s % 60)).padStart(2, '0')}`

function cargar(rutaPlan) {
  const dir = path.dirname(path.resolve(rutaPlan)), plan = leer(rutaPlan)
  const abs = p => path.resolve(dir, p)
  const crudo = texto(abs(plan.fuente.entrada)), e = JSON.parse(crudo), arq = C.armar(e, { alternativa: plan.fuente.alternativa || 0 })
  const presupuesto = plan.fuente.presupuesto ? leer(abs(plan.fuente.presupuesto)) : null
  return { plan, e, arq, presupuesto, huellas: { entrada: sha(crudo), arquitectura: sha(JSON.stringify(arq)) } }
}

const rotulo = (p, k, n) => k === n - 1 ? 'Parte final' : `Parte ${NOMBRES[k]}`
const anuncio = (p, k, n) => `${rotulo(p, k, n)}. ${p.titulo.replace(/([^.?!])$/, '$1.')}`
const bloque = (plan, id) => plan.relato[id]
const todoElBloque = b => [b.entra, ...b.cuenta, b.deja].filter(Boolean).join(' ')

// Bloques en orden: apertura, capítulos y cierre, con sus segundos y su tiempo de imagen sin voz.
function bloques({ plan, arq, presupuesto }) {
  const p = arq.payload, inicio = new Map(plan.partes.map((x, k) => [x.capitulos[0], k]))
  const sinVoz = (id, porDefecto) => presupuesto?.bloques.find(b => b.id === id)?.exclusivo_s ?? porDefecto
  const filas = [{ id: 'apertura', segundos: p.apertura.segundos, sin_voz_s: sinVoz('apertura', 0) }]
  p.capitulos.forEach(c => filas.push({ id: c.id, segundos: c.segundos, corte: inicio.get(c.id),
    sin_voz_s: sinVoz(`c${c.n}`, c.tiempos.visual_sin_voz_s + c.tiempos.pausa_s), capitulo: c }))
  filas.push({ id: 'cierre', segundos: p.cierre.segundos, sin_voz_s: sinVoz('cierre', 0) })
  let t = 0
  for (const f of filas) { f.inicio_s = t; t += f.segundos }
  return filas
}

function validar(x) {
  const { plan, e, arq } = x, errores = [], avisos = []
  if (plan.schema_version !== 'partes-0.1') errores.push('schema_version debe ser partes-0.1')
  if (arq.status === 'blocked') return { errores: [`capitulos bloqueó la entrada: ${arq.motivo.join('; ')}`], avisos, aplica: false }
  const caps = arq.payload.capitulos, ids = caps.map(c => c.id), n = plan.partes.length
  if (caps.length < UMBRALES.partes_min) {
    return { errores: [], avisos: [`solo hay ${caps.length} capítulos: dividir en partes no aporta; usa la escaleta sin partes`], aplica: false }
  }
  if (n < UMBRALES.partes_min || n > UMBRALES.partes_max + 1) errores.push(`${n} partes: usa de ${UMBRALES.partes_min} a ${UMBRALES.partes_max}, más la final`)
  if (plan.partes.flatMap(p => p.capitulos).join() !== ids.join()) errores.push('las partes deben cubrir cada capítulo una vez y en el orden de capitulos')
  const duras = C.violaciones(e, caps).duras
  if (duras.length) errores.push(`la arquitectura rompe dependencias: ${duras.length}`)
  for (const id of ['apertura', ...ids, 'cierre']) if (!plan.relato[id]?.cuenta?.length || !plan.relato[id]?.se_ve) errores.push(`falta el relato de ${id}`)
  if (errores.length) return { errores, avisos, aplica: true }
  const filas = bloques(x), s = plan.anuncio_s
  plan.partes.forEach((p, k) => {
    const quien = rotulo(p, k, n), i = filas.findIndex(f => f.id === p.capitulos[0])
    const antes = bloque(plan, filas[i - 1].id), entra = bloque(plan, filas[i].id)
    if (!antes.deja) errores.push(`${quien}: el bloque anterior no deja nada pendiente (FEC-R1)`)
    if (!ENLACES.includes(p.enlace) || !RELACIONES.includes(p.relacion)) errores.push(`${quien}: enlace o relación desconocidos`)
    if (palabras(p.titulo).length > UMBRALES.titulo_palabras) errores.push(`${quien}: título de más de ${UMBRALES.titulo_palabras} palabras`)
    if (parecido(p.titulo, antes.deja || '') >= UMBRALES.parecido_max) errores.push(`${quien}: el título repite la pregunta (FEC-R2)`)
    if (!p.primer_cambio) errores.push(`${quien}: falta decir qué cambia después del corte (FEC-R3)`)
    if (palabras(anuncio(p, k, n)).length / UMBRALES.velocidad > s) errores.push(`${quien}: el anuncio no cabe en ${s} s`)
    if (filas[i].sin_voz_s < s) errores.push(`${quien}: el bloque no tiene ${s} s sin voz que ceder al anuncio`)
    if (!p.capitulos.some(id => comunes(p.titulo, todoElBloque(bloque(plan, id))).length)) avisos.push(`${quien}: ninguna frase de la parte recoge el título`)
    if (!entra.entra) errores.push(`${quien}: falta la primera frase del bloque`)
  })
  // Lo reservado para un capítulo no puede salir antes, tampoco en un título (FEC-R5).
  for (const r of plan.reservado || []) {
    const hasta = filas.findIndex(f => f.id === r.hasta)
    const previo = [...filas.slice(0, hasta).map(f => [f.id, `${todoElBloque(bloque(plan, f.id))} ${bloque(plan, f.id).se_ve}`]),
      ...plan.partes.map((p, k) => [rotulo(p, k, n), p.titulo])]
    for (const [donde, t] of previo) for (const w of r.palabras) if (palabras(t).includes(llano(w))) errores.push(`${donde}: adelanta «${w}», reservado para ${r.hasta} (FEC-R5)`)
  }
  // El cierre retoma la apertura y dice qué hace con su pregunta (FEC-R6).
  if (arq.payload.cierre.vuelve_a !== arq.payload.apertura.nodo || !plan.cierre?.retoma || !['contesta', 'cambia', 'deja_abierta'].includes(plan.cierre?.pregunta)) errores.push('el cierre debe retomar la apertura y decir si contesta, cambia o deja abierta su pregunta (FEC-R6)')
  else if (!comunes(plan.cierre.retoma, todoElBloque(plan.relato.apertura)).length || !todoElBloque(plan.relato.cierre).includes(plan.cierre.retoma)) errores.push('la frase que retoma la apertura no está en el cierre o no comparte nada con ella (FEC-R6)')
  // Primero se entiende y luego se nombra (FEC-R7).
  for (const c of plan.conceptos || []) {
    const t = llano(filas.map(f => todoElBloque(bloque(plan, f.id))).join(' ')), a = t.indexOf(llano(c.explicacion)), b = t.indexOf(llano(c.termino))
    if (a < 0 || b < 0 || b < a) errores.push(`«${c.termino}» se nombra antes de explicarse (FEC-R7)`)
  }
  // Ninguna cifra nueva: cada número del relato está en la evidencia de su capítulo.
  const nodos = new Map(e.nodos.map(nd => [nd.id, nd]))
  const ap = nodos.get(arq.payload.apertura.nodo)
  for (const f of filas) {
    const fuente = f.capitulo ? [f.capitulo.pregunta.texto, JSON.stringify(nodos.get(f.capitulo.resultado.id))] : [JSON.stringify(ap), JSON.stringify(arq.payload.cierre), e.pregunta_central]
    const hay = new Set([...numeros(fuente.join(' ')), ...(bloque(plan, f.id).cifras_con_fuente || []).map(c => String(c.valor))])
    for (const z of numeros(todoElBloque(bloque(plan, f.id)))) if (!hay.has(z)) errores.push(`${f.id}: la cifra ${z} no está en su evidencia`)
    if (f.capitulo?.resultado.estado === 'provisional' && !/provisional/i.test(todoElBloque(bloque(plan, f.id)))) errores.push(`${f.id}: falta decir que es provisional`)
  }
  return { errores, avisos, aplica: true }
}

// Toda transición, con y sin corte: qué queda en el aire, qué entra y qué palabra las une si nadie dice «parte».
function transiciones(x) {
  const { plan, arq } = x, filas = bloques(x)
  return filas.slice(1).map((f, k) => {
    const a = bloque(plan, filas[k].id), b = bloque(plan, f.id), t = f.capitulo?.transicion
    const entra = [b.entra, b.cuenta[0]].filter(Boolean).join(' ')
    return { de: filas[k].id, a: f.id, corte: f.corte ?? null, deja: a.deja || a.cuenta.at(-1), entra: b.entra || b.cuenta[0],
      palabras_en_comun: comunes(a.deja || a.cuenta.at(-1), entra), registro: t ? t.fuerza : k === 0 ? 'editorial' : 'cierre' }
  })
}

// Texto para leer. Solo cambia la línea del corte: con anuncio se oye el rótulo; sin él, el mismo tiempo es imagen.
function lectura(x, conAnuncio, codigo) {
  const { plan, e } = x, n = plan.partes.length, s = plan.anuncio_s
  const L = [`# ${plan.titulo_lectura} · ${codigo}`, '', plan.nota_lectura, '']
  for (const f of bloques(x)) {
    const b = bloque(plan, f.id), corta = f.corte !== undefined
    L.push(`**${mmss(f.inicio_s)}**`, '')
    if (corta) L.push(conAnuncio ? `Se oye: «${anuncio(plan.partes[f.corte], f.corte, n)}»` : `*${s} s de imagen, sin voz.*`, '')
    L.push(`Se ve: ${b.se_ve}`, '', `Se cuenta: ${todoElBloque(b)}`, '')
    const resto = f.sin_voz_s - (corta ? s : 0)
    if (resto > 0) L.push(`*${resto} s de imagen, sin voz${b.mirar ? `: ${b.mirar}` : ''}.*`, '')
  }
  L.push(`Duración: ${mmss(e.duracion_objetivo_s)}.`)
  if (plan.por_comprobar?.length) L.push('', 'Por comprobar antes de grabar:', '', ...plan.por_comprobar.map(t => `- ${t}`))
  return L.join('\n') + '\n'
}

// La misma escaleta de `capitulos` para la skill guion. El anuncio es una escena [seccion]; sin él, una pausa igual de larga.
function tecnica(x, conAnuncio) {
  const { plan, e, arq } = x, n = plan.partes.length, s = plan.anuncio_s
  const trozos = C.aEscaleta(e, arq).split(/(?=^## )/m)
  plan.partes.forEach((p, k) => {
    const previo = k ? `> depende: ${plan.partes[k - 1].capitulos.at(-1)}\n` : ''
    const i = trozos.findIndex(t => t.includes(`\n> capitulo: ${p.capitulos[0]}\n`))
    if (conAnuncio) {
      const voz = anuncio(p, k, n), resto = Math.round((s - Math.round(palabras(voz).length / UMBRALES.velocidad * 10) / 10) * 10) / 10
      trozos.splice(i, 0, `## [seccion] ${p.titulo}\n> visual: La imagen sigue\n> titulo: ${p.titulo}\n${previo}> pausa: ${resto}\n\n${voz}\n\n`)
    } else {
      const con = trozos[i - 1].match(/\n> pausa: ([\d.]+)\n/)
      trozos[i - 1] = con ? trozos[i - 1].replace(con[0], `\n> pausa: ${Number(con[1]) + s}\n`) : trozos[i - 1].replace(/\n\n/, `\n> pausa: ${s}\n\n`)
    }
  })
  return trozos.join('')
}

const quitarCorte = (t, s) => t.split('\n').filter(l => !/^Se oye: «Parte /.test(l) && l !== `*${s} s de imagen, sin voz.*`).join('\n')
const sinCodigo = t => t.replace(/^(# .*) · \S+$/m, '$1')
function soloCambiaElAnuncio(a, b, plan) {
  const cuenta = t => t.split('\n').filter(l => /^Se oye: «Parte /.test(l)).length
  const k = [cuenta(a), cuenta(b)].sort((p, q) => p - q)
  return a !== b && k[0] === 0 && k[1] === plan.partes.length && sinCodigo(quitarCorte(a, plan.anuncio_s)) === sinCodigo(quitarCorte(b, plan.anuncio_s))
}

const codigoDe = (plan, v) => sha(`${plan.semilla}:${v}`).slice(0, 4).toUpperCase()

function construir(x) {
  const v = validar(x)
  if (!v.aplica || v.errores.length) return { validacion: v, archivos: null }
  const { plan, huellas } = x, archivos = {}, clave = {}
  for (const [nombre, con] of [['con_anuncio', true], ['sin_anuncio', false]]) {
    const codigo = codigoDe(plan, nombre)
    clave[codigo] = nombre
    archivos[`lectura/${codigo}.md`] = lectura(x, con, codigo)
    archivos[`tecnica/${codigo}.md`] = tecnica(x, con)
  }
  const ordenados = o => Object.fromEntries(Object.entries(o).sort(([a], [b]) => a.localeCompare(b)))
  const salidas = ordenados(Object.fromEntries(Object.entries(archivos).map(([k, t]) => [k, sha(t)])))
  const tr = transiciones(x)
  archivos['TRANSICIONES.md'] = ['# Transiciones sin rótulos', '', 'Cada fila junta el final de un bloque con el principio del siguiente. Ninguna usa la palabra «parte».', '',
    '| De → a | Queda en el aire | Entra | Une | Apoyo |', '|---|---|---|---|---|',
    ...tr.map(t => `| ${t.de} → ${t.a}${t.corte !== null ? ' **(corte)**' : ''} | ${t.deja} | ${t.entra} | ${t.palabras_en_comun.map(w => `${w}…`).join(', ') || '**nada: revisar**'} | ${t.registro} |`), '',
    'La columna «Une» compara raíces de palabras. Ayuda a encontrar saltos; no demuestra que alguien los entienda.'].join('\n') + '\n'
  archivos['arquitectura.json'] = JSON.stringify(x.arq, null, 1) + '\n' // para «guion.py mapa»; la escribe `capitulos`
  archivos['clave.json'] = JSON.stringify({ aviso: 'No abrir antes de terminar las lecturas.', clave: ordenados(clave) }, null, 1) + '\n'
  const pasos = [
    { habilidad: 'capitulos', version: C.VERSION, lee: { entrada: huellas.entrada }, entrega: { arquitectura: huellas.arquitectura } },
    { habilidad: 'partes', version: VERSION, lee: { arquitectura: huellas.arquitectura, plan: sha(JSON.stringify(plan)) }, entrega: salidas }]
  archivos['registro.json'] = JSON.stringify({ schema_version: 'partes-registro-0.1', artifact_type: 'parts_experiment', artifact_id: `${x.e.episode_id}:partes`, episode_id: x.e.episode_id,
    revision: plan.revision, owner: 'partes-skill', status: 'draft', synthetic: !!x.e.synthetic,
    factor: 'anuncio explícito: rótulo numerado y título dichos en voz alta', fijo: plan.fijo, ejemplos: plan.ejemplos,
    planeado: ['capitulos', 'partes', 'lectura independiente', 'abrir la clave'], aplicado: pasos.map(p => p.habilidad), pasos,
    evaluacion: null, costo_usd: 0, aprobaciones: x.arq.payload.aprobaciones, fase2_abierta: false }, null, 1) + '\n'
  return { validacion: v, archivos }
}

module.exports = { VERSION, UMBRALES, cargar, bloques, validar, transiciones, lectura, tecnica, soloCambiaElAnuncio, codigoDe, construir, anuncio }

if (require.main === module) {
  const [orden, ruta, ...args] = process.argv.slice(2)
  const salida = args.includes('--salida') ? args[args.indexOf('--salida') + 1] : args[0]
  try {
    if (orden === 'validar' && ruta) {
      const v = validar(cargar(ruta)); console.log(JSON.stringify(v, null, 1)); process.exitCode = v.errores.length ? 2 : 0
    } else if (orden === 'construir' && ruta && salida) {
      const r = construir(cargar(ruta))
      if (!r.archivos) { console.error(JSON.stringify(r.validacion, null, 1)); process.exitCode = 2 } else {
        for (const [k, t] of Object.entries(r.archivos)) { fs.mkdirSync(path.dirname(path.join(salida, k)), { recursive: true }); fs.writeFileSync(path.join(salida, k), t) }
        console.log(`Escrito en ${salida}: ${Object.keys(r.archivos).length} archivos.${r.validacion.avisos.map(a => `\nAviso: ${a}`).join('')}`)
      }
    } else if (orden === 'comprobar' && ruta && salida) {
      const x = cargar(ruta), r = construir(x)
      const distintos = r.archivos ? Object.entries(r.archivos).filter(([k, t]) => !fs.existsSync(path.join(salida, k)) || texto(path.join(salida, k)) !== t).map(([k]) => k) : ['todo']
      const [a, b] = ['con_anuncio', 'sin_anuncio'].map(v => texto(path.join(salida, 'lectura', `${codigoDe(x.plan, v)}.md`)))
      const ok = soloCambiaElAnuncio(a, b, x.plan)
      console.log(JSON.stringify({ solo_cambia_el_anuncio: ok, archivos_distintos: distintos }, null, 1)); process.exitCode = ok && !distintos.length ? 0 : 2
    } else console.log('Uso (desde discovery_labs/shared/methodology):\n  node capitulos/partes/index.cjs validar PLAN.json\n  node capitulos/partes/index.cjs construir PLAN.json --salida DIR\n  node capitulos/partes/index.cjs comprobar PLAN.json DIR')
  } catch (err) { console.error(err.message); process.exitCode = 1 }
}
