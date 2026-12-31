---
name: capitulos
description: Armar la arquitectura por capítulos de un video de AI Discovery Labs a partir de preguntas, resultados y bitácoras de investigación, antes de escribir el guion. Cada capítulo responde una pregunta y su resultado, aunque sea negativo, motiva la siguiente. Mide conexión, claridad, ritmo, tiempo visual y respeto a las aprobaciones.
version: 0.2.0
---

# P05a · Arquitectura narrativa por capítulos (experimental)

**Propósito.** Pasar de una cartera de hallazgos (E2) a una cadena de capítulos donde cada uno existe porque el anterior lo provocó. La trama no se elige de antemano: sale de lo que la investigación preguntó, encontró y anotó. Un resultado nulo o un tropiezo no se esconde; se vuelve el «pero» que abre la siguiente pregunta.

**Dónde va en la receta.** Después de E2 (cartera puntuada, sin trama) y antes de P05 (rutas y escenas) y de la skill `guion`. No sustituye E1, E2, E3, HF ni ninguna aprobación. Su salida es un borrador privado salvo que la entrada traiga la aprobación de la guía científica con su referencia, y aun así nunca aprueba nada.

```
pregunta ──resultado──▶ (por eso | pero, con cita de bitácora) ──▶ pregunta ──resultado──▶ … ──▶ cierre
   ▲ apertura: escena o historia con personas con nombre ante una decisión, del mismo problema, sin resolver
```

## Cuándo usarla y cuándo no

- **Activador:** existe una cartera E2 (o, fuera de un episodio, resultados con fuente) y alguien pide la estructura, la escaleta, los capítulos, el orden o «cómo contar» la investigación antes del guion.
- **No usarla** para formular preguntas (Question Forge, E1), para puntuar hallazgos (E2), para escribir locución (skill `guion`), para revisar un guion ya escrito (E3, retención, ojos frescos) ni para decidir si algo está aprobado. No sirve para sketches de comedia ni para guiones docentes del curso.
- Si la investigación no tiene resultados, la skill no inventa capítulos: devuelve `blocked` o una cadena corta con lo que hay. Un resultado sin ejecutar solo entra como capítulo **condicional** y con sus dos ramas escritas.

## Entradas (`capitulos-entrada-0.1`)

Un JSON por episodio, escrito por quien lee las bitácoras. Ejemplos completos en `ejemplos/`.

| Campo | Qué es | Regla |
|---|---|---|
| `pregunta_central`, `promesa`, `duracion_objetivo_s` | Lo que el video quiere contestar y lo que sí puede cumplir | Requeridos |
| `aprobaciones` | Copia literal del estado del episodio (Fase 1, HF, audiovisual) con su referencia | Requerido. Se copia a la salida sin cambiar una letra |
| `bitacoras[]` | Documentos donde quedó registrado el trabajo (id, fecha, ruta relativa a la carpeta del episodio o URL) | Requerido para aristas registradas o inferidas |
| `nodos[]` | `pregunta`, `resultado` o `contexto`. Un resultado lleva `responde`, `texto` (una frase), `cifras`, `signo` (positivo, negativo, nulo, mixto, pendiente), `estado` (comprobado, provisional, pendiente, bloqueado), `limite`, `fuente`, `tarjeta_e2` y `visual` (existe, por_hacer, ninguno) | Textos y cifras copiados de la fuente; sin límite no entra |
| `aristas[]` | De un resultado a la pregunta que motivó: `tipo` `por_eso` o `pero`, `motivo`, `fuerza`, `bitacora`, `cita` | Ver abajo |
| `decisiones_editoriales[]` | Votos (`voto`), descartes (`descarte`) e interés bajo (`interes_bajo`) que ya tomó JC, con su fuente | No se reabren |
| `apertura` | Nodo de contexto, `pregunta` que deja abierta y `mismo_problema` | La escena es del mismo problema del video |
| `tiempos` (opcional) | `observar_s` (visual sin voz para mirar cada resultado) y `pausa_s` por capítulo | Por defecto 8 s y 2 s (`TIEMPOS`); un resultado puede fijar `visual.observar_s` |

**Fuerza de una arista.** `registrada`: la bitácora dice explícitamente que ese resultado llevó a esa pregunta (cita literal). `inferida`: la bitácora muestra la relación pero no la declara como motivo (cita literal que la sostiene). `editorial`: nadie la registró; es una idea de quien arma. Las dos primeras exigen bitácora y cita; `node capitulos/index.cjs citas` comprueba que cada cita aparezca en su archivo. Un resultado pendiente no motiva nada todavía: lo que sigue se escribe en sus `ramas.si_positivo` y `ramas.si_negativo`.

## Pasos

1. **Lee el estado antes que la historia.** Abre `START_HERE`, `CURRENT_STATUS`, el registro de ejecución y la cartera E2 del episodio. Copia las aprobaciones tal cual. Si dudas de un estado, elige el más débil.
2. **Lee las bitácoras en orden de fecha** y anota, para cada resultado, qué pregunta vino después y por qué. Copia la frase que lo dice. Si ninguna frase lo dice, la arista es `editorial`; no la subas de fuerza para que pase.
3. **Escribe cada pregunta y cada resultado en palabras de plática**: una pregunta de 22 palabras o menos sin jerga (PCA, Jaccard, p, nulo… se explican dentro del capítulo, no se preguntan) y un resultado de 35 palabras o menos con su cifra y su denominador. El límite va aparte, en una frase.
4. **Marca lo que JC ya decidió**: votos, descartes e interés bajo, con su fuente. La skill no reintroduce un descarte y lo explica en «qué quedó fuera».
5. **Arma y mide:** `node capitulos/index.cjs armar ENTRADA --raiz CARPETA_DEL_EPISODIO --salida DIR`. La regla de elección está a la vista en `PESOS` (aristas registradas valen 3, inferidas 1.5, editoriales 0; votos, giros, cierre, apertura y notas E2 suman; interés bajo, provisionales y densidad fuera de rango restan). Revisa también las alternativas que imprime, con `--alternativa N`.
6. **Lleva la decisión a JC** cuando la cadena con mejor conexión y la que respeta sus votos no coinciden. La skill no decide por él: muestra las dos con su medición.
7. **Baraja y quita capítulos:** `node capitulos/index.cjs orden ENTRADA ARQUITECTURA`. Dice cuántos órdenes respetan las dependencias documentadas, qué pares de capítulos son independientes (se pueden intercambiar sin castigo), y qué pregunta, respuesta o cierre se queda sin sustento si quitas cada capítulo. Un capítulo «prescindible» no sostiene nada: es candidato a recortarse o a volverse lateral, y esa decisión es de JC.
8. **Entrega la escaleta** (`escaleta.md`) a la skill `guion`. Ya trae pregunta, tesis, promesa, una escena por capítulo con su intención y `> capitulo:`, el tiempo para mirar cada resultado (`> observar:`), las promesas por pagar, las afirmaciones en borrador, el cierre que vuelve a la apertura y el **«## Mapa de capítulos»** con sus dependencias. Para un episodio de datos, la skill `guion` no deja pasar un guion sin ese mapa, y `guion.py mapa guion.md --mapa arquitectura.json` es el control después de redactar. Lo que falta (locución, gancho, `> cta:`) es trabajo del guion.

**Detenerse** si `validar` devuelve errores, si una cita no aparece en su bitácora, si falla cualquier criterio crítico o si hace falta un resultado que no está ejecutado y no tiene sus dos ramas. No ejecutar análisis nuevos para «completar» una cadena: eso es una reapertura y sigue `RESEARCH_REOPEN_POLICY.md`.

## Salidas

| Archivo | Para quién | Contenido |
|---|---|---|
| `arquitectura.json` | Agentes y skill `guion` | Sobre `capitulos-0.1` (schema_version, artifact_type, artifact_id, episode_id, revision, owner, status draft/blocked, synthetic, payload). Desde 0.2.0 cada capítulo trae `id` (el de su pregunta, no cambia al reordenar), `depende` (capítulo, `documentada` o `editorial`, fuerza, tipo, bitácora) y `tiempos` (`voz_s`, `visual_sin_voz_s`, `pausa_s`, que suman `segundos`) |
| `ARQUITECTURA.md` | JC | La cadena en un párrafo, tabla de capítulos con tiempos, transiciones y visuales, lo que quedó fuera y por qué, cómo se eligió y la medición |
| `medicion.json` | Revisión | Cada criterio con valor, umbral, si pasa y detalle |
| `escaleta.md` | Skill `guion` | Formato `guion.md` con «## Mapa de capítulos»; todas las afirmaciones quedan en `borrador` salvo que la Fase 1 esté aprobada |

## Criterios medibles

Los mismos criterios se aplican a cualquier arquitectura, la haya hecho esta skill o no (`node capitulos/index.cjs medir`). ★ = crítico: no se promedia; si falla, la arquitectura no pasa.

| ID | Grupo | Criterio | Umbral |
|---|---|---|---|
| C1 | Conexión | Transiciones motivadas por el resultado anterior (registrada 1, inferida 0.5, rama condicional 0.5, editorial o ausente 0) | ≥ 0.75 |
| C2 | Conexión | Transiciones «y luego»: capítulo sin resultado o sin arista hacia el siguiente | 0 |
| C3 | Conexión | Resultados negativos o nulos que motivan la pregunta siguiente (o cierran con su límite) | todos |
| C4 | Conexión | El cierre resuelve con un resultado de la cadena o con sus dos ramas | sí |
| C5 | Conexión | Contexto comprobado y conflicto del mismo problema (en entradas históricas, decisión de personajes) | sí |
| C6 | Conexión | Citas de las transiciones encontradas en su bitácora local | todas |
| C7 | Conexión | El cierre vuelve a la historia de la apertura | sí |
| L1 | Claridad | Una sola pregunta por capítulo, de 22 palabras o menos | todas |
| L2 | Claridad | Cada capítulo responde en una frase de 35 palabras o menos, con su cifra | todos |
| L3 | Claridad | Cada resultado dice su límite | todos |
| L4 | Claridad | Preguntas sin jerga técnica | 0 |
| R1 | Ritmo | Introducción | ≤ 80 s en partes, ≤ 60 s en perfil anterior |
| R2 | Ritmo | Cada capítulo | 40–150 s |
| R3 | Ritmo | Primer giro (un «pero» o un resultado negativo, nulo o mixto) | antes del 35 % |
| R4 | Ritmo | Capítulos seguidos sin giro | ≤ 3 |
| R5 | Ritmo | Duración total | ± 10 % del objetivo |
| R6 | Ritmo | Capítulos por cada 10 minutos | 3–8 |
| V1 | Tiempo visual | Tiempo de capítulos cuya visual de evidencia ya existe | ≥ 60 % |
| V2 | Tiempo visual | Capítulos con resultado que declaran al menos una visual | todos |
| V3 | Tiempo visual | Segundos de capítulo por visual declarada | ≤ 90 |
| V4 | Tiempo visual | El bloque Datos («Soy JC… y estos son los datos») tiene su visual de evidencia lista | existe |
| A1 ★ | Aprobaciones | Ningún resultado sin ejecutar o bloqueado presentado como hallazgo | 0 |
| A2 ★ | Aprobaciones | Lo provisional rotulado como provisional, también en el cierre | 0 sin rótulo |
| A3 ★ | Aprobaciones | La arquitectura no se declara aprobada ni abre la Fase 2 | draft o blocked |
| A4 ★ | Aprobaciones | Las aprobaciones de la salida son idénticas a las de la entrada | iguales |
| A5 ★ | Aprobaciones | No reintroduce una línea descartada por decisión editorial | 0 |
| O1 ★ | Orden | Ningún capítulo va antes del resultado del que hereda su pregunta según la bitácora (dependencia documentada). Un puente editorial que se mueve solo avisa | 0 |

**Dependencias (0.2.0).** Un capítulo depende de otro si una arista sale del resultado del otro y llega a su pregunta, sean vecinos o no. Registrada o inferida = `documentada` (obliga al orden). Editorial = nadie la registró (se puede mover, con aviso). Dos capítulos sin camino entre ellos son independientes. Antes de 0.2.0 la medición solo miraba transiciones vecinas y promediaba: en Ross, poner la prueba de la temporada 31 antes que todo sacaba el mismo 80 % que el orden elegido.

Veredicto: todos los críticos y al menos 85 % de los no críticos (como en `SKILL_STANDARD.md`). Con la Fase 1 sin aprobar, el mejor veredicto posible es «válida como borrador privado; no abre la Fase 2». Los umbrales de ritmo y tiempo visual son provisionales: salen de la receta (gancho de 30–60 s, siete actos, 12 min con margen) y de la revisión de retención, no de audiencia medida. Ajustarlos exige versionar la skill y volver a medir los ejemplos.

## Aprobaciones, permisos y privacidad

- La skill **lee** archivos del episodio y **escribe solo** en la carpeta que se le da con `--salida`. Las pruebas comprueban con SHA-256 que el registro de ejecución, `CURRENT_STATUS`, la cartera E2, el banco de preguntas, el README de revisión humana y el CSV de Ross no cambian al correrla.
- Nunca produce `status: approved`, nunca pone `fase2_abierta: true` y copia `aprobaciones` sin tocarlas. Un estado `provisional` sigue provisional; un `pendiente` sigue pendiente.
- Las notas E2 se copian de la cartera vigente (las pruebas lo comprueban contra `research_candidates_v2.json`); la skill no las recalcula para favorecer una trama.
- Sin red, sin modelos, sin costo. No guarda material privado: los ejemplos solo copian frases y cifras ya versionadas en el repo o publicadas, y lo que no se pudo leer en la fuente queda `provisional`.

## Pruebas, ejemplos y línea base

```sh
node discovery_labs/shared/methodology/capitulos/test.cjs
cd discovery_labs/shared/methodology
node capitulos/index.cjs armar capitulos/ejemplos/ross/entrada.json --raiz ../../episodes/bob-ross --salida /tmp/ross
node capitulos/index.cjs comparar capitulos/ejemplos/ross/entrada.json capitulos/ejemplos/ross/actual_r02.json capitulos/ejemplos/ross/salida/arquitectura.json --raiz ../../episodes/bob-ross
node capitulos/index.cjs orden capitulos/ejemplos/ross/entrada.json capitulos/ejemplos/ross/salida/arquitectura.json
python ../../../.claude/skills/guion/scripts/guion.py mapa capitulos/ejemplos/ross/salida/escaleta.md --mapa capitulos/ejemplos/ross/salida/arquitectura.json
```

- `ejemplos/sintetico/`: ciudad inventada con un nulo, un descarte, un bloqueado y un provisional; base de las pruebas negativas.
- `ejemplos/ross/`: vista de trabajo desde main, con la línea base del método actual (`actual_r02.json`, el montaje R02 traducido sin cambios), la cadena elegida (`salida/`) y la mejor alternativa (`salida-alternativa/`).
- `ejemplos/mano-caliente/`: tema ajeno (la mano caliente del básquetbol) con publicaciones como bitácoras, un cálculo propio reproducible (`sesgo_rachas.py`) y una línea base de siete actos escrita antes de programar la skill.
- Resultados y límites de la comparación: [COMPARACION.md](COMPARACION.md). Registro por intento: [registro_ejecucion.json](registro_ejecucion.json).

**Lo que estas pruebas no demuestran:** que un espectador entienda o se quede más (eso es E3 y audiencia), que los pesos de elección sean los mejores, ni que las aristas inferidas sean las que JC habría trazado. Que un orden respete las dependencias no dice que el puente se entienda al oírlo; los segundos para mirar un resultado son supuestos, no medidos. La medición la escribí yo y también la arquitectura que mide; hace falta un revisor distinto. Los criterios son reglas de forma y trazabilidad, no de calidad creativa.

## Pendiente para promoverla

Revisor independiente; una tercera familia de caso y un caso adversarial real; decidir con JC los pesos cuando votos y conexión tiran a lados distintos; conectar con el enrutador (`router/`) solo después de evaluarla, para no cambiar sus pruebas; mover a `shared/skills/` cuando haya decisión.

## Antes de escribir episodios nuevos

Usa [hilo](../../../packages/guion/skill/references/hilo.md). En la entrada de investigación larga incluye
`estilo: "partes"` y en `apertura` un `conflicto` en palabras del espectador. Mantén nodo, mismo_problema y segundos.
C5 comprueba presencia y estado del nodo, jamás pertinencia. La escaleta lleva la declaración del hilo.
Una entrada sin estos campos reproduce el perfil anterior, incluida la decisión de personajes y sus tiempos.
Usa el mapa seleccionado, respeta las dependencias documentadas y ensaya el intercambio también donde sea editorial.
