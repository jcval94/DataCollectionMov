'use strict'
//   node discovery_labs/shared/methodology/capitulos/partes/test.cjs
const assert = require('node:assert/strict')
const fs = require('node:fs')
const path = require('node:path')
const { execFileSync } = require('node:child_process')
const P = require('./index.cjs')
const C = require('../index.cjs')

const ruta = c => path.join(__dirname, 'ejemplos', c, 'plan.json')
const cargar = c => P.cargar(ruta(c))
let n = 0
const prueba = (nombre, f) => { f(); console.log(`ok ${++n} · ${nombre}`) }
const falla = (caso, cambia, patron) => {
  const x = cargar(caso); cambia(x.plan, x)
  assert.ok(P.validar(x).errores.some(e => patron.test(e)), `no detectó ${patron}: ${JSON.stringify(P.validar(x).errores)}`)
  assert.equal(P.construir(x).archivos, null, 'con errores no se entrega nada')
}

for (const caso of ['ross', 'sintetico']) {
  const x = cargar(caso), { plan } = x, r = P.construir(x)
  const [a, b] = ['con_anuncio', 'sin_anuncio'].map(v => r.archivos[`lectura/${P.codigoDe(plan, v)}.md`])
  const [ta, tb] = ['con_anuncio', 'sin_anuncio'].map(v => r.archivos[`tecnica/${P.codigoDe(plan, v)}.md`])
  prueba(`${caso}: válido, repetible y con las salidas versionadas al día`, () => {
    assert.deepEqual(P.validar(x).errores, [])
    assert.deepEqual(P.construir(cargar(caso)), r)
    for (const [k, t] of Object.entries(r.archivos)) assert.equal(fs.readFileSync(path.join(path.dirname(ruta(caso)), 'salida', k), 'utf8').replace(/\r\n/g, '\n'), t, k)
  })
  prueba(`${caso}: las dos lecturas difieren solo en una línea por corte`, () => {
    assert.ok(P.soloCambiaElAnuncio(a, b, plan))
    const A = a.split('\n'), B = b.split('\n'), d = A.map((l, i) => [l, B[i]]).filter(([p, q]) => p !== q)
    assert.equal(A.length, B.length)
    assert.equal(d.length, plan.partes.length + 1) // los cortes y el código del título
    for (const [p, q] of d.slice(1)) { assert.match(p, /^Se oye: «Parte /); assert.match(q, /^\*3 s de imagen, sin voz\.\*$/) }
    assert.doesNotMatch(b, /Parte (uno|dos|tres|cuatro|final)/)
  })
  prueba(`${caso}: un cambio fuera del anuncio se detecta`, () => {
    assert.equal(P.soloCambiaElAnuncio(a, b.replace('Se ve: ', 'Se ve: además, '), plan), false)
    assert.equal(P.soloCambiaElAnuncio(a, b.replace(/Duración: .*/, 'Duración: 11:00.'), plan), false)
    assert.equal(P.soloCambiaElAnuncio(a, a, plan), false)
    assert.equal(P.soloCambiaElAnuncio(a.replace(/^Se oye: .*$/m, `*${plan.anuncio_s} s de imagen, sin voz.*`), b, plan), false)
  })
  prueba(`${caso}: misma duración total y misma evidencia en la versión para guion`, () => {
    const escenas = t => t.split(/(?=^## )/m).filter(s => s.startsWith('## ['))
    const segundos = t => escenas(t).reduce((s, e) => { // mismos relojes que guion.py
      const voz = e.split('\n').filter(l => l && !/^(##|>|\|)/.test(l)).join(' ').match(/[\p{L}\p{N}]+/gu) || []
      const de = k => Number(e.match(new RegExp(`^> ${k}: ([\\d.]+)`, 'm'))?.[1] || 0)
      return s + voz.length / 2.5 + de('observar') + de('pausa')
    }, 0)
    assert.ok(Math.abs(segundos(ta) - segundos(tb)) < 0.3, `${segundos(ta)} contra ${segundos(tb)}`)
    assert.equal(escenas(ta).length - escenas(tb).length, plan.partes.length)
    const sin = t => t.split(/(?=^## )/m).filter(s => !s.startsWith('## [seccion]')).join('').replace(/^> pausa: .*\n/gm, '')
    assert.equal(sin(ta), sin(tb))
  })
  prueba(`${caso}: toda transición se une sin rótulo, no solo las de los cortes`, () => {
    const t = P.transiciones(x)
    assert.equal(t.length, x.arq.payload.capitulos.length + 1)
    for (const f of t) assert.ok(f.palabras_en_comun.length, `${f.de} → ${f.a}`)
  })
  prueba(`${caso}: no elige ni reordena capítulos y conserva las aprobaciones`, () => {
    const directa = C.armar(x.e, { alternativa: plan.fuente.alternativa || 0 })
    assert.deepEqual(x.arq, directa)
    assert.deepEqual(plan.partes.flatMap(p => p.capitulos), directa.payload.capitulos.map(c => c.id))
    const reg = JSON.parse(r.archivos['registro.json'])
    assert.deepEqual(reg.aprobaciones, x.e.aprobaciones)
    assert.equal(reg.fase2_abierta, false); assert.equal(reg.evaluacion, null)
    assert.equal(reg.pasos[1].lee.arquitectura, reg.pasos[0].entrega.arquitectura) // partes consume lo que entregó capitulos
  })
}

prueba('ross: es la misma cadena, con los mismos segundos, que entregó C32', () => {
  const x = cargar('ross'), c32 = JSON.parse(fs.readFileSync(path.resolve(__dirname, '../../../../episodes/bob-ross/storytelling/c32/salida/arquitectura.json'), 'utf8')).payload
  const v = p => [p.apertura.segundos, ...p.capitulos.map(c => [c.pregunta.id, c.segundos]), p.cierre.segundos]
  assert.deepEqual(v(x.arq.payload), v(c32))
})
prueba('ross: la mirada fuera de cámara va antes del nombre, en las dos, y queda por comprobar', () => {
  const x = cargar('ross'), r = P.construir(x)
  for (const v of ['con_anuncio', 'sin_anuncio']) {
    const t = r.archivos[`lectura/${P.codigoDe(x.plan, v)}.md`]
    assert.ok(t.indexOf('mira fuera de cámara') > 0 && t.indexOf('mira fuera de cámara') < t.indexOf('Hankins'))
    assert.match(t, /intención visual: falta confirmar el minuto y el permiso/)
  }
})
prueba('la clave no aparece en las lecturas', () => {
  const x = cargar('ross'), r = P.construir(x)
  for (const [k, t] of Object.entries(r.archivos)) if (k.startsWith('lectura/')) assert.doesNotMatch(k + t, /con_anuncio|sin_anuncio|variante|experimento/i)
})

prueba('R1: rechaza un corte que no deja nada pendiente', () => falla('ross', p => { delete p.relato.apertura.deja }, /FEC-R1/))
prueba('R2: rechaza un título que repite la pregunta', () => falla('sintetico', p => { p.partes[0].titulo = 'La estación se vacía' }, /FEC-R2/))
prueba('R3: rechaza un corte tras el que no cambia nada', () => falla('ross', p => { p.partes[1].primer_cambio = '' }, /FEC-R3/))
prueba('R4: rechaza dos partes y también siete', () => {
  falla('ross', p => { p.partes = [{ ...p.partes[0], capitulos: p.partes.slice(0, 2).flatMap(q => q.capitulos) }, { ...p.partes[3], capitulos: p.partes.slice(2).flatMap(q => q.capitulos) }] }, /2 partes/)
  falla('ross', p => { p.partes = p.partes.flatMap(q => q.capitulos.map(c => ({ ...q, capitulos: [c] }))) }, /7 partes/)
})
prueba('R5: rechaza adelantar el giro en el relato o en un título', () => {
  falla('ross', p => { p.relato['Q-TRECE'].deja = '¿Y Hankins?' }, /adelanta «Hankins»/)
  falla('ross', p => { p.partes[3].titulo = 'La mano de Hankins' }, /adelanta «Hankins»/)
})
prueba('R6: rechaza un cierre que no retoma la apertura', () => falla('ross', p => { p.cierre.retoma = 'Gracias por ver.' }, /FEC-R6/))
prueba('R7: rechaza nombrar el concepto antes de explicarlo', () => falla('ross', p => { p.relato['Q-RAREZA'].entra = 'Usamos componentes principales.' }, /FEC-R7/))
prueba('rechaza capítulos repetidos, omitidos o en otro orden', () => {
  falla('ross', p => { p.partes[0].capitulos.reverse() }, /en el orden de capitulos/)
  falla('ross', p => { p.partes[1].capitulos.pop() }, /en el orden de capitulos/)
})
prueba('rechaza una cifra que no está en la evidencia y un resultado provisional sin decirlo', () => {
  falla('ross', p => { p.relato['Q-ORDEN'].cuenta[0] = 'Acertó 62.5 %.' }, /cifra 62\.5/)
  falla('sintetico', p => { p.relato['Q-ORIGEN'].cuenta = ['El 70 % termina ahí.'] }, /provisional/)
})
prueba('rechaza un anuncio que no cabe en su tiempo', () => falla('ross', p => { p.anuncio_s = 1 }, /no cabe en 1 s/))
prueba('con dos capítulos dice que dividir no aporta y no entrega nada', () => {
  const x = cargar('sintetico'); x.arq.payload.capitulos.pop()
  const r = P.construir(x)
  assert.equal(r.validacion.aplica, false); assert.equal(r.archivos, null); assert.match(r.validacion.avisos[0], /no aporta/)
})
prueba('línea de órdenes: comprobar pasa con las salidas versionadas y validar funciona', () => {
  const run = (...a) => execFileSync(process.execPath, [path.join(__dirname, 'index.cjs'), ...a], { encoding: 'utf8' })
  assert.match(run('comprobar', ruta('ross'), path.join(path.dirname(ruta('ross')), 'salida')), /"solo_cambia_el_anuncio": true/)
  assert.match(run('validar', ruta('sintetico')), /"errores": \[\]/)
})
console.log(`${n} pruebas pasan`)
