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

console.log(`\n${n} pruebas pasaron`)
