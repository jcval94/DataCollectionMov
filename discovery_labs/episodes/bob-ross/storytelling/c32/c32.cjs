'use strict'
// C32 · comprobaciones locales de la escaleta de Bob Ross. Node 20+, sin dependencias ni red.
// Solo lee archivos versionados y escribe dentro de esta carpeta (o donde se le indique con --salida).
//   node c32.cjs comprobar            hechos de cada capítulo contra los archivos del episodio
//   node c32.cjs presupuesto          voz + visual exclusivo = segundos del bloque, sin doble conteo
//   node c32.cjs quitar [--salida F]  quita cada capítulo, vuelve a medir y dice qué se rompe
//   node c32.cjs variante [--salida D] arma la variante opcional con #89 (exploratoria)
//   node c32.cjs todo                 las cuatro anteriores; sale con 1 si algo falla
const fs = require('node:fs')
const path = require('node:path')

const aqui = __dirname
const raiz = path.resolve(aqui, '../..')                      // discovery_labs/episodes/bob-ross
const C = require(path.resolve(raiz, '../../shared/methodology/capitulos/index.cjs'))
const leer = p => JSON.parse(fs.readFileSync(path.resolve(raiz, p), 'utf8'))
const texto = p => fs.readFileSync(path.resolve(raiz, p), 'utf8')
const copia = x => JSON.parse(JSON.stringify(x))
const opt = (args, k) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : null }

function csv(p) {
  const s = texto(p).replace(/\r\n?/g, '\n'), filas = []
  let fila = [], campo = '', q = false
  for (let i = 0; i < s.length; i++) {
    const ch = s[i]
    if (q) { if (ch === '"') { if (s[i + 1] === '"') { campo += '"'; i++ } else q = false } else campo += ch }
    else if (ch === '"') q = true
    else if (ch === ',') { fila.push(campo); campo = '' }
    else if (ch === '\n') { fila.push(campo); filas.push(fila); fila = []; campo = '' }
    else campo += ch
  }
  if (campo || fila.length) { fila.push(campo); filas.push(fila) }
  const [cab, ...resto] = filas.filter(f => f.length > 1)
  return resto.map(f => Object.fromEntries(cab.map((c, k) => [c, f[k]])))
}

// ---------- 1. Hechos de cada capítulo
function comprobar() {
  const res = []
  const ok = (id, cond, detalle) => res.push({ id, pasa: !!cond, detalle })
  const e = leer('storytelling/c32/entrada.json')

  // Aprobaciones releídas del episodio, no copiadas del ejemplo de #91.
  const reg = leer('research/execution_registry.json')
  ok('aprobaciones-registro', reg.approval === e.aprobaciones.fase1 && reg.HF02 === e.aprobaciones.hf02 && reg.audiovisual === e.aprobaciones.audiovisual,
    `registro: approval ${reg.approval}, HF02 ${reg.HF02}, audiovisual ${reg.audiovisual}`)
  ok('aprobaciones-estado', /Fase 1 no aprobada/.test(texto('research/CURRENT_STATUS.md')) &&
    /HF-04 — Aprobación F1[^\n]*NOT_STARTED/.test(texto('human_feedback/README.md')), 'CURRENT_STATUS y human_feedback/README')

  // Apertura y capítulo 2: persona y fuego en la tabla.
  const filas = csv('data/elements-by-episode.csv')
  const con = col => filas.filter(r => r[col] === '1').map(r => r.EPISODE)
  ok('tabla-403', filas.length === 403, `${filas.length} filas`)
  ok('persona-1-de-403', JSON.stringify(con('PERSON')) === '["S03E10"]', `PERSON=1 en ${con('PERSON')}`)
  ok('persona-igual-fuego', JSON.stringify(con('FIRE')) === JSON.stringify(con('PERSON')), 'FIRE y PERSON marcan las mismas fichas')
  const mw = filas.find(r => r.EPISODE === 'S17E11')
  ok('morning-walk-0', mw && mw.PERSON === '0' && /MORNING WALK/.test(mw.TITLE), 'S17E11 Morning Walk con PERSON=0')
  ok('t27-respuesta', (a => a.person_count === 1 && a.episode === 'S03E10' && a.morning_walk_person === 0)(leer('research/t27/results/answer.json')), 'research/t27/results/answer.json')

  // Capítulo 1: contexto.
  const ctx = texto('research/CONTEXT_BRIEF.md')
  ok('alaska-y-oficio', /Veinte años de servicio total, destino en Eielson/.test(ctx) && /óleo húmedo sobre húmedo/.test(ctx) &&
    /tres versiones de On a Clear Day/i.test(ctx), 'CONTEXT_BRIEF: servicio, Alaska, técnica y tres versiones')

  // Capítulo 3: rareza frente a extremos del mapa.
  const t30 = leer('research/t30/results/report.json')
  const listas = Object.entries(t30.variants).flatMap(([v, d]) => Object.entries(d.tops).map(([m, t]) => [`${v}/${m}`, t.top10.map(x => x.episode)]))
  ok('campfire-fuera-de-16-listas', listas.length === 16 && listas.every(([, l]) => !l.includes('S03E10')), `${listas.length} listas de diez revisadas`)
  const pr = t30.variants.clean_reduced.tops
  ok('night-light-encabeza-dos', pr.tree.top10[0].episode === 'S03E08' && pr.jaccard5.top10[0].episode === 'S03E08' &&
    pr.independent.top10[0].episode === 'S24E10' && t30.tree_promoted === false, 'árbol y vecinos: Night Light; independiente: Rowboat; sin promoción')
  ok('persona-fuera-de-la-principal', !t30.variants.clean_reduced.variables.includes('PERSON') && t30.variants.clean_reduced.variables.includes('FIRE'),
    'la representación principal de T30 tiene FIRE y no PERSON')
  const pca = leer('research/visualization/pca/audit/audit.json').variants.familias_estandarizado_381.axes
  ok('extremos-del-mapa', pca[0].low[0] === 'S01E06' && pca[0].high[0] === 'S23E12' && pca[1].low[0] === 'S03E08' && pca[1].low.includes('S24E10'),
    'PC1: Winter Moon ↔ Crimson Tide; PC2 polo bajo: Night Light y Rowboat (auditoría archivada)')
  ok('campfire-no-es-extremo', !JSON.stringify(leer('research/visualization/pca/audit/audit.json')).includes('S03E10'), 'S03E10 no aparece en la auditoría PCA')

  // Capítulo 4: ordenar emisiones.
  const t28 = leer('research/t28/results/report.json').host
  const centro = t28.matrix.reduce((s, f) => s + f[1], 0)
  ok('orden-falla', Math.abs(t28.rank - 0.5024) < 5e-5 && t28.passed === false && t28.interior_n === 225 && centro === 217,
    `orden ${(100 * t28.rank).toFixed(2)} %, ${centro}/${t28.interior_n} al centro, MAE ${t28.mae.toFixed(2)} frente a ${t28.median_mae.toFixed(2)}`)
  ok('repertorio-cambia', /excede a la de temporadas adyacentes en 0.201 unidades estandarizadas/.test(texto('research/t28/README.md')), 'T28: centros por temporada')

  // Capítulo 5: la prueba propia de T26.
  const s = leer('research/t26/results/summary.json').aggregate
  const mejora = 1 - s.season.six.mae / s.season.historical.mae, previa = 1 - s.season.six.mae / s.season.previous.mae
  ok('t26-no-pasa', Math.abs(mejora - 0.0505) < 5e-4 && Math.abs(previa - 0.1205) < 5e-4 &&
    Math.abs(s.rollout.selected_combo.mae - 0.709795) < 1e-6 && Math.abs(s.rollout.season.mae - 0.68745) < 1e-6,
    `temporada ${(100 * mejora).toFixed(2)} % sobre histórico, ${(100 * previa).toFixed(2)} % sobre la anterior; combinado ${s.rollout.selected_combo.mae.toFixed(3)} frente a ${s.rollout.season.mae.toFixed(3)}`)

  // Capítulo 6: trece hipotéticos.
  const s32 = texto('research/season32/BITACORA.md')
  ok('trece-hipoteticos', /distribuimos 62 apariciones de 21 motivos en 13 escenas de 3 a 6/.test(s32) && /\|Distancia media\|0\.739\|0\.808\|0\.765\|/.test(s32) &&
    /No validamos la temporada como predicción/.test(s32), 'season32: cuotas, variedad y rótulo')

  // Capítulo 7: la pista de Hankins.
  const t31 = texto('research/t31/README.md')
  const siete = [...t31.matchAll(/^\| (10[1-7]) \| [^|]+ \| \[PBS/gm)].map(m => m[1])
  const plantilla = texto('research/t31/annotation_template.csv').trim().split('\n').length - 1
  ok('siete-disenos', siete.join() === '101,102,103,104,105,106,107' && /siete diseños preparados por Ross y seis propios de Hankins/.test(t31),
    `${siete.length} atribuciones directas en T31`)
  ok('contraste-pendiente', plantilla === 203, `${plantilla} filas de anotación vacías (7 × 29)`)

  // Citas y cifras de la entrada.
  const citas = C.verificarCitas(e, raiz)
  ok('citas', citas.length && citas.every(f => f.estado === 'encontrada'), `${citas.filter(f => f.estado === 'encontrada').length}/${citas.length} encontradas`)
  return res
}

// ---------- 2. Presupuesto de voz y visual
function presupuesto() {
  const p = leer('storytelling/c32/presupuesto.json')
  const arq = leer('storytelling/c32/salida/arquitectura.json').payload
  const segs = { apertura: arq.apertura.segundos, cierre: arq.cierre.segundos }
  arq.capitulos.forEach(c => { segs[`c${c.n}`] = c.segundos })
  const filas = p.bloques.map(b => {
    const seg = segs[b.id], suma = b.voz_s + b.exclusivo_s
    const problemas = []
    if (seg == null) problemas.push('bloque sin segundos en la arquitectura')
    if (suma !== seg) problemas.push(`voz + exclusivo = ${suma} s, la arquitectura asigna ${seg} s`)
    if (b.visual_simultaneo_s > b.voz_s) problemas.push('visual simultáneo mayor que la voz')
    if (b.visuales.length < Math.ceil(seg / 30)) problemas.push(`${b.visuales.length} visuales para ${seg} s (mínimo ${Math.ceil(seg / 30)})`)
    if (!b.algoritmo) problemas.push('falta cómo se ve el algoritmo')
    return { id: b.id, segundos: seg, voz_s: b.voz_s, visual_simultaneo_s: b.visual_simultaneo_s, exclusivo_s: b.exclusivo_s,
      palabras: Math.round(b.voz_s * p.velocidad_palabras_s), visuales: b.visuales.length, problemas }
  })
  const tot = k => filas.reduce((s, f) => s + f[k], 0)
  const total = { segundos: tot('segundos'), voz_s: tot('voz_s'), visual_simultaneo_s: tot('visual_simultaneo_s'), exclusivo_s: tot('exclusivo_s'), palabras: tot('palabras') }
  const faltan = Object.keys(segs).filter(k => !p.bloques.some(b => b.id === k))
  return { filas, total, ancla_s: p.ancla.audio_referencia_s, diferencia_voz_ancla_s: Math.round((total.voz_s - p.ancla.audio_referencia_s) * 100) / 100,
    pasa: !faltan.length && filas.every(f => !f.problemas.length) && total.segundos === total.voz_s + total.exclusivo_s, faltan }
}

// ---------- 3. Quitar un capítulo
function quitar() {
  const e = leer('storytelling/c32/entrada.json'), arq = leer('storytelling/c32/salida/arquitectura.json')
  const base = C.medir(e, arq, { raiz })
  const fallaBase = new Set(base.criterios.filter(c => c.pasa === false).map(c => c.id))
  const caps = arq.payload.capitulos
  return caps.map((c, k) => {
    const a = copia(arq), resto = a.payload.capitulos.filter((_, j) => j !== k)
    // Los segundos del capítulo quitado se reparten entre los demás (máximo 150 s) para medir la estructura y no la duración.
    let sobra = c.segundos
    for (let j = 0; sobra > 0 && j < 50; j++) for (const r of resto) { if (sobra > 0 && r.segundos < 150) { r.segundos += 1; sobra-- } }
    let t = a.payload.apertura.segundos
    resto.forEach((r, j) => { r.n = j + 1; r.inicio_s = t; t += r.segundos })
    a.payload.capitulos = resto
    const m = C.medir(e, a, { raiz })
    const val = id => m.criterios.find(x => x.id === id)
    return { quitado: c.n, pregunta: c.pregunta.id, c1: val('C1').valor, c2: val('C2').valor,
      se_rompen: m.criterios.filter(x => x.pasa === false && !fallaBase.has(x.id)).map(x => `${x.id}: ${x.detalle || x.valor}`),
      veredicto: m.resumen.veredicto, no_criticos: m.resumen.no_criticos }
  })
}

// ---------- 4. Variante opcional con #89
const SHA89 = 'c39264571b0ecd097acaee603108a8437bbd77f5'
function variante() {
  const e = leer('storytelling/c32/entrada.json')
  e.titulo += ' · variante exploratoria con #89'
  e.nota = `Variante opcional de C32. Igual que entrada.json salvo el capítulo de orden, que añade la red profunda de #89 (head ${SHA89}, sin fusionar, exploratoria). Se genera con node c32.cjs variante; no editar a mano.`
  e.bitacoras.push({ id: 'DEEP89', fecha: '2026-12-23', ruta: `https://github.com/jcval94/DataCollectionMov/blob/${SHA89}/discovery_labs/episodes/bob-ross/research/deep_order/BITACORA.md`,
    descripcion: 'PR #89: red de nueve capas con dropout para ordenar emisiones; 51.40 % frente a meta 60 %. Exploratoria, sin fusionar.' })
  const r = e.nodos.find(n => n.id === 'R-ORDEN')
  Object.assign(r, { estado: 'provisional',
    texto: 'Ni con una red de nueve capas: Ridge ordena 50.24 % de los pares de temporadas y la red 51.40 % (meta 60 %). El repertorio sí cambia entre temporadas.',
    cifras: [{ valor: 50.24, frente_a: 60, unidad: '% de pares bien ordenados, Ridge (T28)' }, { valor: 51.40, frente_a: 60, unidad: '% de pares, red profunda (#89, tres semillas)' }],
    limite: 'Exploratorio: #89 no está fusionado ni revisado, explora las mismas particiones varias veces y no aísla el efecto de la profundidad. Ordena emisiones, no fechas de creación; fallar al ordenar no prueba que sea imposible pronosticar.',
    fuente: `research/t28/README.md; https://github.com/jcval94/DataCollectionMov/blob/${SHA89}/discovery_labs/episodes/bob-ross/research/deep_order/metrics.json` })
  return e
}

// La variante usa la misma cadena que la propuesta (salida/), aunque la regla de pesos la ordene en otro lugar.
function armarMismaCadena(e) {
  const meta = leer('storytelling/c32/salida/arquitectura.json').payload.capitulos.map(c => c.pregunta.id).join()
  for (let k = 0; k < 10; k++) {
    const arq = C.armar(e, { alternativa: k })
    if (arq.payload.capitulos.map(c => c.pregunta.id).join() === meta) return arq
  }
  throw new Error(`la variante no contiene la cadena ${meta}`)
}

function escribirVariante(dir) {
  const e = variante(), arq = armarMismaCadena(e), med = C.medir(e, arq, { raiz })
  fs.mkdirSync(dir, { recursive: true })
  fs.writeFileSync(path.join(dir, 'entrada.json'), JSON.stringify(e, null, 1) + '\n')
  fs.writeFileSync(path.join(dir, 'arquitectura.json'), JSON.stringify(arq, null, 1) + '\n')
  fs.writeFileSync(path.join(dir, 'medicion.json'), JSON.stringify(med, null, 1) + '\n')
  fs.writeFileSync(path.join(dir, 'ARQUITECTURA.md'), C.aMarkdown(e, arq, med))
  fs.writeFileSync(path.join(dir, 'escaleta.md'), C.aEscaleta(e, arq))
  return { dir: path.relative(raiz, dir), veredicto: med.resumen.veredicto, no_criticos: med.resumen.no_criticos, criticos_ok: med.resumen.criticos_ok,
    cadena: arq.payload.capitulos.map(c => c.pregunta.id) }
}

if (require.main === module) {
  const [orden, ...args] = process.argv.slice(2)
  let fallo = false
  const imprime = (titulo, x) => console.log(`\n## ${titulo}\n${typeof x === 'string' ? x : JSON.stringify(x, null, 1)}`)
  if (orden === 'comprobar' || orden === 'todo') {
    const r = comprobar(); fallo = fallo || r.some(x => !x.pasa)
    imprime('comprobar', r.map(x => `${x.pasa ? 'ok  ' : 'FALLA'} ${x.id} · ${x.detalle}`).join('\n'))
  }
  if (orden === 'presupuesto' || orden === 'todo') {
    const p = presupuesto(); fallo = fallo || !p.pasa
    imprime('presupuesto', p)
  }
  if (orden === 'quitar' || orden === 'todo') {
    const q = quitar()
    const dest = opt(args, '--salida') || (orden === 'todo' ? path.join(aqui, 'medicion', 'quitar.json') : null)
    if (dest) { fs.mkdirSync(path.dirname(dest), { recursive: true }); fs.writeFileSync(dest, JSON.stringify(q, null, 1) + '\n') }
    imprime('quitar', q.map(x => `sin cap ${x.quitado} (${x.pregunta}): C1 ${x.c1}, «y luego» ${x.c2}, ${x.no_criticos} · se rompe: ${x.se_rompen.join(' | ') || 'nada medible'}`).join('\n'))
  }
  if (orden === 'variante' || orden === 'todo') {
    const v = escribirVariante(opt(args, '--salida') || path.join(aqui, 'variante-89'))
    fallo = fallo || !v.criticos_ok
    imprime('variante', v)
  }
  if (!['comprobar', 'presupuesto', 'quitar', 'variante', 'todo'].includes(orden))
    console.log('Uso: node c32.cjs comprobar | presupuesto | quitar [--salida F] | variante [--salida D] | todo')
  process.exit(fallo ? 1 : 0)
}

module.exports = { comprobar, presupuesto, quitar, variante }
