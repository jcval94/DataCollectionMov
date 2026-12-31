'use strict'
// Pruebas de la skill capitulos. Ejecutar desde la raíz del repositorio o desde cualquier carpeta:
//   node discovery_labs/shared/methodology/capitulos/test.cjs
const assert = require('node:assert/strict')
const fs = require('node:fs')
const os = require('node:os')
const path = require('node:path')
const crypto = require('node:crypto')
const { execFileSync } = require('node:child_process')
const C = require('./index.cjs')

const aqui = __dirname
const leer = p => JSON.parse(fs.readFileSync(path.join(aqui, p), 'utf8'))
const copia = x => JSON.parse(JSON.stringify(x))
let n = 0
const prueba = (nombre, f) => { f(); n++; console.log(`ok ${n} · ${nombre}`) }

const sint = leer('ejemplos/sintetico/entrada.json')

prueba('la entrada sintética es válida y la elección es determinista', () => {
  assert.deepEqual(C.validarEntrada(sint).errores, [])
  assert.deepEqual(C.armar(sint), C.armar(sint))
})

prueba('investigación por partes admite 75 segundos sin reparto y pide conflicto', () => {
  const e = copia(sint)
  e.estilo = 'partes'
  e.apertura.segundos = 75
  e.apertura.conflicto = '¿Cómo puede vaciarse una estación que recibe más bicicletas?'
  const ctx = e.nodos.find(x => x.id === e.apertura.nodo)
  delete ctx.personas
  delete ctx.decision
  ctx.texto = 'La estación amanece vacía.'
  const a = C.armar(e)
  assert.equal(a.payload.apertura.segundos, 75)
  assert.match(C.aEscaleta(e, a), /hilo: 1/)
  const pasa = id => C.medir(e, C.armar(e)).criterios.find(c => c.id === id).pasa
  assert.ok(pasa('C5') && pasa('R1'))
  delete e.apertura.conflicto
  assert.equal(pasa('C5'), false)
})

const arq = C.armar(sint)
const caps = arq.payload.capitulos
prueba('arma la cadena que sigue las aristas registradas y empieza donde la apertura deja la pregunta', () => {
  assert.deepEqual(caps.map(c => c.pregunta.id), ['Q-HUECO', 'Q-LLUVIA', 'Q-ORIGEN'])
  assert.equal(caps[1].transicion.tipo, 'por_eso')
  assert.equal(caps[2].transicion.tipo, 'pero')
})

prueba('un resultado nulo motiva la pregunta siguiente y se rotula como nulo útil', () => {
  assert.match(caps[1].funcion, /nulo útil/)
  assert.equal(caps[2].transicion.bitacora, 'B2')
})

prueba('no usa preguntas descartadas ni resultados bloqueados; los explica como laterales', () => {
  const ids = caps.flatMap(c => [c.pregunta.id, c.resultado.id])
  assert.ok(!ids.includes('Q-CLIMA') && !ids.includes('R-PRECIO'))
  const lat = Object.fromEntries(arq.payload.laterales.map(l => [l.id, l.razon]))
  assert.match(lat['R-CLIMA'], /descartada/)
  assert.match(lat['R-PRECIO'], /bloqueado/)
})

prueba('lo provisional queda rotulado y el cierre responde con él sin presentarlo como confirmado', () => {
  assert.match(caps[2].rotulo, /provisional/)
  assert.equal(arq.payload.cierre.responde, 'R-ORIGEN')
  assert.equal(arq.payload.cierre.rotulo, 'provisional')
  assert.equal(arq.payload.cierre.vuelve_a, 'CTX')
})

prueba('nunca aprueba: copia las aprobaciones, queda en borrador y no abre la Fase 2', () => {
  assert.equal(arq.status, 'draft')
  assert.equal(arq.payload.fase2_abierta, false)
  assert.deepEqual(arq.payload.aprobaciones, sint.aprobaciones)
  const aprobada = copia(sint); aprobada.aprobaciones = { fase1: 'APPROVED', referencia: 'acta inventada v1' }
  const a2 = C.armar(aprobada)
  assert.equal(a2.status, 'draft'); assert.equal(a2.payload.fase2_abierta, false)
  assert.match(a2.payload.uso, /no aprueba el guion/)
})

prueba('la medición de la salida de la skill pasa todos los críticos', () => {
  const m = C.medir(sint, arq)
  assert.equal(m.resumen.criticos_ok, true)
  assert.equal(m.criterios.find(c => c.id === 'C2').valor, 0)
})

prueba('bloquea entradas mal formadas', () => {
  const casos = [
    [e => { e.aristas.push({ de: 'R-HUECO', a: 'Q-ORIGEN', tipo: 'y_luego', motivo: 'x', fuerza: 'editorial' }) }, /tipo y_luego/],
    [e => { e.aristas[0].cita = null }, /exige una cita/],
    [e => { e.aristas.push({ de: 'R-ORIGEN', a: 'Q-HUECO', tipo: 'pero', fuerza: 'editorial', motivo: 'vuelta' }) }, /ciclo/],
    [e => { e.nodos.find(x => x.id === 'R-LLUVIA').limite = '' }, /sin límite/],
    [e => { e.nodos.find(x => x.id === 'R-PRECIO').estado = 'pendiente'; e.aristas.push({ de: 'R-PRECIO', a: 'Q-LLUVIA', tipo: 'pero', fuerza: 'editorial', motivo: 'x' }) }, /pendiente no motiva/],
    [e => { e.apertura.nodo = 'R-HUECO' }, /apertura debe ser un nodo de contexto/],
    [e => { e.schema_version = 'otra' }, /schema_version/]
  ]
  for (const [cambia, error] of casos) {
    const e = copia(sint); cambia(e)
    const r = C.armar(e)
    assert.equal(r.status, 'blocked')
    assert.ok(r.motivo.some(m => error.test(m)), `esperaba ${error} en ${r.motivo}`)
  }
})

prueba('la medición detecta arquitecturas defectuosas hechas de otra forma', () => {
  const mala = copia(arq)
  mala.payload.capitulos[1].pregunta = { texto: '¿Y la PCA de los viajes?' }
  mala.payload.capitulos[2].rotulo = undefined
  mala.payload.cierre.rotulo = null
  mala.payload.aprobaciones = { fase1: 'APPROVED' }
  mala.payload.capitulos.push({ n: 4, pregunta: { id: 'Q-CLIMA' }, resultado: { id: 'R-CLIMA' }, segundos: 30, visuales: [] })
  const m = C.medir(sint, mala)
  const pasa = id => m.criterios.find(c => c.id === id).pasa
  assert.equal(pasa('C2'), false) // «y luego»
  assert.equal(pasa('L4'), false) // jerga en la pregunta
  assert.equal(pasa('R2'), false) // capítulo de 30 s
  assert.equal(pasa('A2'), false) // provisional sin rótulo
  assert.equal(pasa('A4'), false) // aprobaciones cambiadas
  assert.equal(pasa('A5'), false) // línea descartada
  assert.equal(m.resumen.criticos_ok, false)
})

prueba('un pendiente solo entra con sus dos ramas escritas y deja el cierre condicional', () => {
  const e = copia(sint)
  const precio = e.nodos.find(x => x.id === 'R-PRECIO')
  Object.assign(precio, { estado: 'pendiente', signo: 'pendiente' })
  e.aristas.find(a => a.a === 'Q-PRECIO').fuerza = 'registrada'
  Object.assign(e.aristas.find(a => a.a === 'Q-PRECIO'), { bitacora: 'B2', cita: 'probar tarifa' })
  let a = C.armar(e)
  assert.ok(!a.payload.capitulos.some(c => c.resultado.id === 'R-PRECIO'))
  precio.ramas = { si_positivo: { lleva_a: 'tarifa piloto', motivo: 'x' }, si_negativo: { lleva_a: 'mover bicicletas a mano', motivo: 'y' } }
  a = C.armar(e)
  const ult = a.payload.capitulos.at(-1)
  assert.equal(ult.resultado.id, 'R-PRECIO'); assert.equal(ult.funcion, 'condicional')
  assert.equal(a.payload.cierre.tipo, 'condicional')
  assert.equal(C.medir(e, a).criterios.find(c => c.id === 'A1').pasa, true)
})

prueba('la escaleta sigue el formato guion.md y nunca marca como verificado algo sin aprobación', () => {
  const md = C.aEscaleta(sint, arq)
  assert.match(md, /^---\nepisodio: demo-bicis/)
  assert.match(md, /\n## \[apertura\] /); assert.match(md, /\n## \[cierre\] /)
  assert.match(md, /\n## Afirmaciones\n- c1: /)
  assert.ok(!/estado: verificado/.test(md))
})

// Ejemplos reales: regresión de las salidas versionadas y protección de las aprobaciones del episodio.
const raizRoss = path.resolve(aqui, '../../../episodes/bob-ross')
const sha = p => crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex')
const protegidos = ['research/execution_registry.json', 'research/CURRENT_STATUS.md', 'storytelling/research_candidates_v2.json',
  'human_feedback/README.md', 'entry_pack/questions_master.json', 'data/elements-by-episode.csv'].map(p => path.join(raizRoss, p))

for (const [ep, raiz] of [['ross', raizRoss], ['mano-caliente', aqui]]) {
  prueba(`${ep}: la salida versionada se reproduce byte a byte`, () => {
    const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'capitulos-'))
    const antes = ep === 'ross' ? protegidos.map(sha) : []
    execFileSync(process.execPath, [path.join(aqui, 'index.cjs'), 'armar', path.join(aqui, 'ejemplos', ep, 'entrada.json'),
      '--salida', tmp, '--raiz', raiz], { stdio: 'pipe' })
    for (const f of ['arquitectura.json', 'medicion.json', 'ARQUITECTURA.md', 'escaleta.md'])
      assert.equal(fs.readFileSync(path.join(tmp, f), 'utf8'), fs.readFileSync(path.join(aqui, 'ejemplos', ep, 'salida', f), 'utf8'), `${ep}/${f}`)
    if (ep === 'ross') assert.deepEqual(protegidos.map(sha), antes)
    fs.rmSync(tmp, { recursive: true })
  })
}

prueba('ross: cada cita de una transición aparece en su bitácora', () => {
  const filas = C.verificarCitas(leer('ejemplos/ross/entrada.json'), raizRoss)
  assert.ok(filas.length >= 9)
  assert.deepEqual(filas.filter(f => f.estado !== 'encontrada'), [])
})

prueba('ross: las aprobaciones de la entrada coinciden con el estado del episodio en el repositorio', () => {
  const e = leer('ejemplos/ross/entrada.json')
  const reg = JSON.parse(fs.readFileSync(path.join(raizRoss, 'research/execution_registry.json'), 'utf8'))
  assert.equal(reg.approval, e.aprobaciones.fase1)
  assert.equal(reg.HF02, e.aprobaciones.hf02)
  assert.equal(reg.audiovisual, e.aprobaciones.audiovisual)
  assert.match(fs.readFileSync(path.join(raizRoss, 'research/CURRENT_STATUS.md'), 'utf8'), /Fase 1 no aprobada/)
})

prueba('ross: las notas E2 copiadas son las de la cartera vigente', () => {
  const cartera = JSON.parse(fs.readFileSync(path.join(raizRoss, 'storytelling/research_candidates_v2.json'), 'utf8')).cards
  const peso = { E: 30, N: 24, V: 20, A: 16, B: 10 }
  for (const nodo of leer('ejemplos/ross/entrada.json').nodos.filter(x => x.tarjeta_e2)) {
    const t = cartera.find(c => c.id === nodo.tarjeta_e2.id)
    assert.ok(t, `tarjeta ${nodo.tarjeta_e2.id}`)
    assert.deepEqual(nodo.tarjeta_e2.criterios, t.criteria)
    const nota = Math.round(Object.entries(t.criteria).reduce((s, [k, v]) => s + peso[k] * v / 2, 0))
    assert.equal(nodo.tarjeta_e2.nota, nota, nodo.tarjeta_e2.id)
  }
})

// ---------- 0.2.0: orden, ablación y tiempos (revisión de Jake, 23 dic 2026: barajar capítulos no cambiaba nada).
const ross = leer('ejemplos/ross/entrada.json'), rossArq = leer('ejemplos/ross/salida/arquitectura.json')
const mano = leer('ejemplos/mano-caliente/entrada.json'), manoArq = leer('ejemplos/mano-caliente/salida/arquitectura.json')
const barajada = (a, orden) => { const b = copia(a); b.payload.capitulos = orden.map((k, i) => ({ ...a.payload.capitulos[k], n: i + 1 })); return b }

prueba('ross: de 24 órdenes solo pasa el elegido; antes empataba con tres que rompen dependencias', () => {
  const p = C.permutar(ross, rossArq)
  assert.equal(p.ordenes_probados, 24); assert.equal(p.ordenes_validos, 1); assert.equal(p.original_valido, true)
  assert.deepEqual(p.intercambiables, [])
  // 3012 (la prueba de la temporada 31 antes de todo) sacaba el mismo 80 % de no críticos que el orden elegido.
  const m = C.medir(ross, barajada(rossArq, [3, 0, 1, 2]))
  assert.equal(m.resumen.porcentaje, C.medir(ross, rossArq).resumen.porcentaje)
  assert.equal(m.criterios.find(c => c.id === 'O1').pasa, false)
  assert.equal(m.resumen.criticos_ok, false)
})

prueba('mano caliente: un puente editorial deja intercambiar dos capítulos y el orden elegido pasa', () => {
  const p = C.permutar(mano, manoArq)
  assert.equal(p.ordenes_probados, 120); assert.equal(p.ordenes_validos, 10); assert.equal(p.original_valido, true)
  assert.deepEqual(p.intercambiables, [['Q-CORREGIDO', 'Q-PARTIDO']])
  const dep = manoArq.payload.capitulos.find(c => c.id === 'Q-PARTIDO').depende
  assert.deepEqual(dep.map(d => [d.capitulo, d.relacion]), [['Q-CORREGIDO', 'editorial']])
  const m = C.medir(mano, barajada(manoArq, [0, 1, 3, 2, 4]))
  assert.equal(m.criterios.find(c => c.id === 'O1').pasa, true)          // mover lo editorial no castiga
  assert.match(m.criterios.find(c => c.id === 'O1').detalle, /aviso: .*editorial/)
})

prueba('dos capítulos genuinamente independientes se pueden intercambiar sin castigo', () => {
  // Lluvia y clima salen los dos del hueco y no dependen entre sí (aristas registradas en el ejemplo sintético).
  const e = copia(sint); e.decisiones_editoriales = []
  const cap = (q, r, k) => ({ id: q, n: k, pregunta: { id: q }, resultado: { id: r }, segundos: 60, visuales: [] })
  const arqI = copia(arq); arqI.payload.capitulos = [cap('Q-HUECO', 'R-HUECO', 1), cap('Q-LLUVIA', 'R-LLUVIA', 2), cap('Q-CLIMA', 'R-CLIMA', 3)]
  const p = C.permutar(e, arqI)
  assert.equal(p.ordenes_validos, 2)
  assert.deepEqual(p.intercambiables, [['Q-LLUVIA', 'Q-CLIMA']])
  assert.equal(C.violaciones(e, [arqI.payload.capitulos[1], arqI.payload.capitulos[0], arqI.payload.capitulos[2]]).duras.length, 1)
})

prueba('ablación: quitar un capítulo dice qué pregunta o cierre se queda sin sustento, y cuál es prescindible', () => {
  const a = Object.fromEntries(C.ablacion(ross, rossArq).map(x => [x.id, x]))
  assert.equal(a['Q-FOGATA'].pierde.length, 4)                          // tres preguntas en cadena y la apertura
  assert.ok(a['Q-T31'].pierde.some(x => /cierre/.test(x)))
  const m = Object.fromEntries(C.ablacion(mano, manoArq).map(x => [x.id, x]))
  assert.equal(m['Q-CONCURSO'].prescindible, true)
  assert.deepEqual(m['Q-CORREGIDO'].puentes_editoriales, ['Q-PARTIDO'])
})

prueba('tres relojes: voz, visual sin voz y pausa suman el capítulo; un pendiente no tiene nada que mirar todavía', () => {
  for (const c of rossArq.payload.capitulos) {
    const t = c.tiempos
    assert.equal(t.voz_s + t.visual_sin_voz_s + t.pausa_s, c.segundos)
    if (c.resultado.estado === 'pendiente') assert.equal(t.visual_sin_voz_s, 0)
  }
  const e = copia(ross); e.tiempos = { observar_s: 20, pausa_s: 0 }
  const a2 = C.armar(e)
  assert.equal(a2.payload.capitulos[0].tiempos.visual_sin_voz_s, 20)
  assert.equal(a2.payload.capitulos[0].tiempos.pausa_s, 0)
})

prueba('la escaleta trae el mapa de capítulos y la skill guion lo acepta y detecta un capítulo fuera de orden', () => {
  const md = C.aEscaleta(ross, rossArq)
  assert.match(md, /\n## Mapa de capítulos\n/)
  assert.match(md, /- Q-CREDITOS: .*\| depende: Q-FOGATA \|/)
  assert.match(md, /> capitulo: Q-ERAS\n> observar: 8\n/)
  const guion = path.resolve(aqui, '../../../../.claude/skills/guion/scripts/guion.py')
  const py = ['python3', 'python'].find(x => { try { execFileSync(x, ['--version'], { stdio: 'pipe' }); return true } catch { return false } })
  if (!py || !fs.existsSync(guion)) { console.log('   (sin Python o sin la copia de la skill guion: parte omitida)'); return }
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'capitulos-guion-'))
  const f = path.join(tmp, 'escaleta.md'), arqF = path.join(tmp, 'arquitectura.json')
  fs.writeFileSync(f, md); fs.writeFileSync(arqF, JSON.stringify(rossArq))
  const corre = (...a) => { try { return { codigo: 0, out: execFileSync(py, [guion, ...a], { encoding: 'utf8', stdio: 'pipe' }) } }
    catch (err) { return { codigo: err.status, out: String(err.stdout) } } }
  assert.equal(corre('mapa', f, '--mapa', arqF).codigo, 0)
  // Mover la prueba de la temporada 31 antes de las eras: el guion ya no respeta el mapa.
  const partes = md.split(/(?=^## )/m)
  const i31 = partes.findIndex(x => /capitulo: Q-T31/.test(x)), iEras = partes.findIndex(x => /capitulo: Q-ERAS/.test(x))
  ;[partes[i31], partes[iEras]] = [partes[iEras], partes[i31]]
  fs.writeFileSync(f, partes.join(''))
  const r = corre('mapa', f, '--json')
  assert.equal(r.codigo, 2)
  assert.ok(JSON.parse(r.out).bloqueos.some(b => /Q-T31/.test(b) && /bitácora/.test(b)))
  fs.rmSync(tmp, { recursive: true })
})

console.log(`\n${n} pruebas pasaron`)
