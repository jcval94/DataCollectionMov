# Episodio Ross · cierre acotado de las prioridades · 05-12-2026

**Resumen ejecutivo.** El repertorio de un pintor que vivió en Alaska y llevó la técnica húmedo sobre húmedo a la televisión se observa aquí a través de 403 episodios etiquetados, no de un inventario validado de lienzos. La conclusión útil para una clase de 45 min es que las combinaciones no son completamente independientes, pero la codificación y la autoría pueden cambiar la interpretación. Cerramos descriptivamente tres líneas (BR-14 previamente, BR-16 y BR-17 ahora) y completamos el primer orden de BR-03. BR-07 queda acotada al catálogo; BR-09/PCA conserva una respuesta archivística provisional, no una validación completa. Este cierre de prioridades solicitado por JC no es aprobación científica global (HF-02 PENDING), no activa O2/O3 y no autoriza audiovisual ni publicación.

## Decisiones y evidencia

| Línea | Decisión para el relato de esta ronda | Evidencia / reapertura |
|---|---|---|
| BR-16 — arquetipo | **O1 cerrado, excepcionalidad no respaldada** | [Módulo](experiments/br16/README.md), fuente #36. 10/381 con perfil marginal de árboles, 20/381 con moda conjunta; p=.294 frente al nulo principal; sensibilidad 41 etiquetas sin soporte del marginal. Log-lineal predice mejor, pero no prueba restricción compositiva. No O2. |
| BR-17 — cuadros hermanos | **O1 cerrado como hallazgo dependiente de representación** | [Módulo](experiments/br17/README.md), fuente #37. 340/381 a distancia uno (29 categorías) vs 238.499 esperados con márgenes fijos; 186/381 en 48 etiquetas y 380/381 en familias. El exceso de magnitud no resiste todas las representaciones. No equivalencia visual; no O2. |
| BR-03 — repertorio por era | **O1 completado en esta ronda** | [Módulo](experiments/br03/README.md), [HTML fuente](experiments/br03/index.html). Nubes 64/119 (53.8%) → 38/137 (27.7%); distancia media Jaccard dentro de la era .649 → .697, aun con menos familias por episodio. Persisten al retirar tres ceros, al cambiar a 64 etiquetas y excluir el caso de autoría disputada. Sin prueba de quiebre/artística. No O2. |
| BR-07 — gramática | **O1 descriptivo suficiente para relato; no afirmar gramática visual** | [Módulo](experiments/br07/README.md), fuente #33. Mantener cabaña–invierno 28 vs 11.96; lago–río 3 vs 37.53 con márgenes intratemporada, luego 2 vs 36.91 al poner en cuarentena S29E06. Auditoría semántica/visual más amplia condicionada a fuentes autorizadas; no activar modelos de segundo orden. |
| BR-02-GEO — paisaje real | **Cerrar búsqueda documental de esta ronda, conservar pregunta madre parcial** | [Módulo](experiments/br02/README.md), fuente #35 (23 fichas, 8 referentes, 12 analogías, 3 compuestos; 0 vistas exactas). Denali no implica un mirador identificado. No agregar otro ID principal. |
| BR-09/PCA — significado | **Respuesta provisional de archivo, no cierre confirmatorio** | [Auditoría](visualization/pca/audit/README.md), fuente #30. PC1 de familias estandarizadas separa costa de bosque/montaña/nieve (20.9%), PC2 agua en movimiento de lago/mar (15.9%); PC3 montaña/nubes frente a estructuras (12.0%, sensible a nieve), PC4 lago/flor frente a sol/nieve (9.0%, no estable). En 60 etiquetas estandarizadas PC1 mar/olas/playa frente a árboles (9.4%); las restantes no justifican un nombre definitivo. Las direcciones y su signo son de la codificación, no estilos; PC5+ sin pesos suficientes. Faltan 43 artefactos originales; no se recalcula ni publica estudio privado #31. |
| BR-18 — comparación interartista | **Factibilidad preliminar, mantener bloqueada** | Fuentes candidatas institucionales abajo. No corpus homologado ni comparación ejecutada. |
| BR-15 — calificaciones | **Congelada** | TVmaze 0 ratings; IMDb sin fuente autorizada compatible. No sustituir la variable objetivo. |

### Hallazgo adversarial nuevo: ¿quién pintó Mountain Lake Falls?

La [guía oficial de American Public Television (APT), descripción 2906](https://cdn.aptonline.org/Sites/APTWW/LIVE/Joy_of_Painting_with_Bob_Ross_The/The_Joy_of_Painting_with_Bob_Ross_-_Episode_Descriptions_-_Seasons_2_-_31_20241209100000.pdf) atribuye S29E06 a Steve Ross. El CSV original dice GUEST=0, STEVE_ROSS=0. Las descripciones APT de 706 y 2504 corresponden a los otros dos casos: arroyo/cascada y cascada otoñal, respectivamente, no corroboran simultáneamente todos los motivos. No son observación del lienzo ni un libro de códigos. La discrepancia de autoría se confirma documentalmente, no se repara Bronze; se pone el ID en cuarentena en una sensibilidad específica.

| Población por flag / sensibilidad | n | Lago + río | Esperado global | Esperado estratificado | Todos los casos tienen cascada |
|---|---:|---:|---:|---:|---|
| Original GUEST=0 | 381 | 3 | 42.64 | 37.53 | 3/3 |
| Excluyendo S29E06 | 380 | 2 | 42.08 | 36.91 | 2/2 |

[Script](experiments/br03/author_sensitivity.py) y [JSON](experiments/br03/author_sensitivity.json) también demuestran que BR-03 permanece: en la última era 37/136 nubes y Jaccard .698. No se cambia la población histórica, los p anteriores ni los resultados de otros módulos; en adelante denominar 381 **episodios con GUEST=0** y no «381 pinturas verificadas de Bob». Antes de cualquier análisis que atribuya patrones a individuos, reconciliar créditos completos y revisar las fronteras agua en movimiento/agua estancada mediante protocolo independiente. No afirmar que esta es la única discrepancia.

### BR-18: fuentes candidatas verificadas (no ingesta, no cobertura garantizada)

- [Met Collection API](https://metmuseum.github.io/): datos abiertos CC0, identificadores, artista, clasificación y metadatos, imágenes de dominio público cuando disponibles. No todos los objetos son pinturas ni tienen etiquetas de motivos completas.
- [Art Institute of Chicago API](https://api.artic.edu/docs/): identificadores de artista/obra, clasificación, temas y flag de dominio público; imágenes IIIF no siempre son de dominio público. El conjunto museístico no mide la producción televisiva.
- [Smithsonian Open Access](https://www.si.edu/openaccess/devtools) / [FAQ](https://www.si.edu/openaccess/faq): metadata CC0 de ciertos registros incluso con medio restringido; API requiere clave o dumps. Filtrar y comprobar cada medio.

Viabilidad documental sí, comparabilidad aún no: seleccionar paisajistas de óleo de tradición y periodo comparables sin seleccionar por sus motivos; dentro de cada artista muestrear obras elegibles de forma ciega; usar misma ontología de 12 familias con doble anotación independiente y abstención, no confundir ausencia de tag de museo con ausencia de elemento. Cohorte primaria museal solo contextual; una cohorte de paisajistas didácticos sería más adecuada para controlar formato. Sin imágenes de Ross autorizadas para recodificación y sin cobertura comparable por artista, mantener BR-18 BLOCKED. No entrenar ni estimar percentiles ficticios.

## Conservar, no promover

Este informe concilia resultados de O1 y auditorías que ya estaban en GitHub; no equivale al gate humano. La selección recomendada para el cuerpo de la clase es BR-07 → BR-17 → BR-03, con BR-16 como nulo útil y BR-02 como historia de procedencia. BR-09/PCA como apéndice provisional; BR-18 y BR-15 como extensiones bloqueadas. Registro histórico, HF-02, dibujos, datos fuente y lector privado intactos. No fusionar #20 ni publicar los resultados privados de #31; no fusionar #40 (arnés temporal).

QA: el entorno actual tiene un lanzador Chromium sin binario real; la descarga Playwright devuelve 403. La corrida #40 47240571032 falló antes de probar los módulos; pendientes navegador real de BR-07/16/17/nuevo BR-03. [BR-02 #35](https://github.com/jcval94/DataCollectionMov/actions/runs/47045939921) y la QA integrada #34 son evidencia específica de versiones anteriores, no de esta integración. No declarar QA completa ni sincronizar lector.

**QA local de esta consolidación:** 101 pruebas Python (BR-02: 15; BR-03: 4; BR-07: 10; BR-16: 8; BR-17: 7; PCA archivístico: 13; episodio: 44) y 4 pruebas Node pasaron. Pack: PASS 18 preguntas/18 modelos/18 contrastes, snapshot congelado PASS. Se conservan los árboles fuente de los cinco módulos previos byte a byte; dos espacios finales en Markdown histórico (#35 y #33) permanecen por procedencia. Estas pruebas no certifican el contenido pictórico ni el render real.
