# BR-17 · Cuadros hermanos: un solo motivo
**O1 EXECUTED / DRAFT para revisión · HF-02 PENDING · O2/O3 no activados · audiovisual BLOCKED.**

Bob Ross pudo terminar paisajes en una sesión televisiva gracias a la técnica húmedo sobre húmedo aprendida de William Alexander, tras su etapa militar y la experiencia en Alaska. El Smithsonian conserva un caso documentado con tres versiones físicas de una composición: S14E08, *On a Clear Day*. Eso motiva preguntar por variaciones locales, pero no autoriza equiparar dos episodios anotados con dos lienzos semejantes. [Contexto verificado y fuentes](../../CONTEXT_BRIEF.md); enfermedad, invitados, propiedad y derechos se explican en el HTML. La unidad de medida es una fila de episodio, nunca un objeto físico.

## Resumen de resultados O1
La petición explícita de JC del 29-11-2026 define la fuente (CSV fijado en main posterior a #29) y autoriza BR-17 O1, incluido el contraste nulo prescrito. No modifica aprobaciones ni habilita seguimiento de segundo/tercer orden. Código y definición congelados antes de enumerar pares en `freeze.sha256`. Revisión de alcance en `design.json` y `DESIGN.md`; base `77af440ab8efb83ef2e7fe7957412589c985b298`.

| Población/representación | N | Dimensiones | Con H1 | Cobertura | Aristas H1 | Pares H0 |
|---|---:|---:|---:|---:|---:|---:|
| Anfitrión, contenido OR primario | 381 | 29 | 340 | 89.24% | 1,384 | 275 |
| Anfitrión, contenido sin tres ceros | 378 | 29 | 340 | 89.95% | 1,384 | 272 |
| Invitados, separado | 22 | 29 | 9 | 40.91% | 13 | 7 |
| Anfitrión, 12 familias canónicas | 381 | 12 | 380 | 99.74% | 4,837 | 1,164 |
| Anfitrión, familias sin tres ceros | 378 | 12 | 377 | 99.74% | 4,801 | 1,161 |
| Anfitrión, etiquetas crudas sin marco/autoría | 381 | 48 | 186 | 48.82% | 263 | 40 |
| Anfitrión, crudas sin tres ceros | 378 | 48 | 186 | 49.21% | 263 | 37 |

**Hallazgo:** hay más episodios con un vecino de diferencia mínima que lo esperado si se conservaran exclusivamente carga y prevalencias por temporada en la codificación primaria. Nulo: media 238.499 de 381 (62.60%); cuantiles 222–254 episodios; exceso 26.64 pp; p bilateral add-one 0.00019998. Cuatro cadenas, 2,500 muestras/cadena, ESS C 9,798, R̂ 1.00008. Aceptación ~95%; todas las matrices conservan márgenes por temporada y fila. Estas son sensibilidades de geometría del catálogo, no incertidumbre de una muestra de toda la obra de Ross.

Sin los tres ceros registrados persiste el exceso (+26.85 pp). Nulo solo columnas por temporada: +27.44 pp (381) y +28.46 pp (378). Sin embargo, las 12 familias saturan la cobertura, y su exceso nulo es solo +3.13 pp (+3.15 al retirar ceros), inferior al umbral pedagógico predefinido de 5 pp aun con p pequeña. Las etiquetas crudas redundantes reducen mucho la cobertura. No se aplica un nulo ingenuo a raw porque rompería dependencias de codificación. **No se cumple robustez de magnitud entre representaciones**. Mantener ejemplos, no promover conclusión general de «familias hermanas» ni estilos artísticos. La medición de Hamming=1 es dependiente del diccionario.

## Red, ejemplos y temporadas
- Primaria: 1,384 de 72,390 pares posibles tienen d_H=1 (1.91%); 275 pares H0, con 200/381 episodios que tienen al menos un perfil idéntico. H0 nunca es H1. 41 aislados; 48 componentes incluyendo aislados; mayor componente 242 nodos. Componentes no son clusters de estilos.
- Cambios más frecuentes: nubes 248 (17.9%), montaña 200 (14.5%), arbustos 198 (14.3%), pasto 181 (13.1%), rocas 98 (7.1%). Denominador 1,384 aristas; no episodios independientes. Nulo secundario por motivo con BH en `null_diagnostics.json` y traza por motivo (configuración primaria solamente); mar y olas tienen 0 aristas observadas aunque el nulo predice ~10 cada uno. Esa ausencia de cambio mínimo no significa que el motivo no exista. PORTRAIT es constante en anfitrión: estadístico inmóvil, p/q suprimidos.
- Episodios de mayor grado (24 vecinos cada uno): S01E12 *Snowfall*, S20E01 *Mystic Mountain*, S26E12 *Sunset Aglow*. Los tres tienen perfil primario de árbol/montaña/lago/nube, pero no son lienzos idénticos. Sus títulos no se usan como predictores.
- Ejemplo auditable: S01E01 *A Walk in the Woods* y S02E10 *Lazy River*, diferencia BUSHES (arbustos), Hamming 1, Jaccard .25, también H1 en crudas. [A](../../visualization/atlas/index.html#observation=S01E01) · [B](../../visualization/atlas/index.html#observation=S02E10). S01E04 *Winter Mist* vs S01E12 *Snowfall* cambia BUSHES en la representación OR; consultar etiquetas crudas antes de interpretar visualmente.
- Temporadas 4,5,7,17,27,28,30,31: todos los elegibles tienen H1 en el catálogo, no necesariamente dentro de la temporada; temporada 9: 9/13. 58/1384 aristas dentro de temporada; esa proporción no es una prueba de concentración. Omisión de cada temporada recalcula red; cobertura 87.80–89.95%. Un contraste de estacionalidad condicional a carga de motivos sería O2 y sigue bloqueado.
- Jaccard incluye ceros idénticos con distancia 0 matemática. 148/381 episodios tienen un H1 entre vecinos Jaccard más próximos (de todos los vecinos, también idénticos). `nearest_hamming.json` guarda todas las distancias mínimas/empates Hamming (con y sin H0), y si hay intersección con mínimo Jaccard; `results.json` guarda todos los empates Jaccard (con y sin H0). La intersección de rankings primarios mínimos positivos es 381/381, no significa que los conjuntos empatados sean idénticos ni que todos tengan H1.

## Auditoría del contenido
`content_dictionary.csv` explica las 69 columnas: EPISODE/TITLE metadatos, tres flags de autoría, 16 marcos/formato; los 48 restantes se conservan de forma cruda para sensibilidad y se asignan sin solapar a 29 bins. Se colapsan OR árboles y subtipos, montañas, lagos, nubes, estructuras artificiales. Con `SNOWY_MOUNTAIN` asignado únicamente a montañas y `SNOW` literal, nieve de las montañas no se cuenta dos veces; se pierde especificidad. Cabaña es parte de estructuras en la primaria, diferencia deliberada frente a tags crudos. El motivo diferencial es una dimensión codificada, no un elemento físico. `redundancy_audit.csv` enumera implicaciones observadas y coincidencias ≥0.9 (intersección/máximo soporte) con soportes. Ejemplo documentado TREES→TREE, MOUNTAINS→MOUNTAIN excepto S29E02; discrepancias de tipos de nubes/marcos conservadas en fuente. Igualdad empírica de etiquetas raras no certifica sinonimia. No se recodificó nada en Bronze. No se impusieron combinaciones imposibles a los 29 bins disjuntos; el nulo rompe otras dependencias potencialmente sustantivas, incluida estructura de la anotación.

## Artefactos, reproducibilidad y pruebas
- `index.html` autocontenido (datos tabulares, no pinturas): gráficos compartidos ADL, histograma del nulo, mosaico y red ego por episodio (máximo 32 nodos dibujados y lista completa), inspección de pares, CSV de la vista, enlaces al atlas por EPISODE. Filtros recalculan denominador de vista; gráficos científicos fijos identifican población. `manifest.json` usa esquema compartido de figuras y hashes de todos los artefactos. No abrir como si fuera una guía aprobada.
- `results.json`: escenarios completos, aristas, grados, componentes, clases H0, temporadas, Jaccard con empates (incluidos no idénticos); `unique_edges.csv`, `nodes.csv`, `identical_profiles.json` son vistas primarias; `nearest_hamming.json` verificación independiente; `null_*.csv` trazas del contraste, `null_diagnostics.json` resultados y cuantiles, `null_primary_motif_edges.csv` traza por motivo replicada y reconciliada con C.
- `analyze.py` usa cargador y SHA canónico de `run.py`; C++17 para intercambios simétricos y verificación de márgenes en cada muestra. Propuestas seleccionan una temporada y par de filas distintas, dos columnas de diferencias opuestas (inverso igual probabilidad); si no hay ambas diferencias, rechazar. Cuatro cadenas desde matriz observada; semilla independiente por escenario y cadena; diagnóstico de ESS/cadenas y aceptación según diseño; no extrapolar p al azar de intenciones artísticas.
- Entorno verificado: Python 3.12.14, NumPy 2.3.5, g++ 14.2.0, Node 24.22.3; sin dependencias nuevas globales del repo. Reproducción desde carpeta BR17:
```sh
sha256sum -c freeze.sha256
python analyze.py --authorize-o1   # solo alcance autorizado; fail closed si estados cambian
python validate.py                 # enumera con conjuntos, contraste independiente
python replay_secondary.py         # replay exacto de los 10,000 valores de C primario
python build.py
python tests/test_br17.py
node --test tests/test_inspector.cjs
python ../../../../../shared/visualization/validate_manifest.py --manifest manifest.json --repo-root ../../../../../..
# QA visual real pendiente; requiere Chromium funcional
python tests/browser_qa.py --chromium /ruta/a/chromium --screenshots /tmp/br17-qa
```
**QA verificado:** siete unit tests Python (matrices de prueba, integridad del freeze, enumeración independiente por conjuntos de siete escenarios y empates, LOSO, trazas, diagnósticos y HTML determinista); dos tests Node del JS exacto con DOM no renderizante (siete vistas, H0/H1, ceros, invitados, Jaccard, vínculos ID y CSV); validador de manifiesto PASS estructural. **QA visual pendiente:** /usr/bin/chromium es un wrapper sin binario subyacente; instalación Playwright cdn devolvió 403. No se marcaron desktop/mobile, no se declaran capturas ni pruebas táctiles. El lector privado central se sincronizará por el integrador al revisar el PR (el contrato visual exige un único integrador; no se altera guía, HF, registro o sitio compartido en BR17).

Fuente: FiveThirtyEight/data, edición 4c1ff5e3aef1816ae04af63218015066e186c147, CC BY 4.0 para CSV, no pinturas/videos. Código y datos derivados de este PR; no se descargan pinturas, no se modifica banco canónico o archivos de otras preguntas.
