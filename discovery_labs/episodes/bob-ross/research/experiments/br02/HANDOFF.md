# BR-02-GEO · Cierre de tarea y traspaso al integrador

Corte local de JC: 2 de diciembre de 2026. Bob Ross vivió y trabajó en Alaska durante parte de sus veinte años de servicio militar; el programa enseñaba cómo construir paisajes en aproximadamente media hora. La pregunta es si su repertorio se puede relacionar con lugares reales, no si una imagen atractiva demuestra que él estuvo allí.

**Dictamen:** cerrar esta ronda de búsqueda documental como resultado inicial exploratorio (O1) acotado y entregado en borrador. No cerrar la pregunta madre BR-02 (memoria de Alaska vs repertorio televisivo) como causalmente resuelta. El catálogo tiene 403 episodios (381 anfitrión, 22 invitados), 23 fichas intencionales del anfitrión: 8 referentes documentales (1 accidente nombrado, 7 referencias regionales), 12 analogías compatibles, 3 casos construidos/no identificados; 380 sin ficha, 0 puntos de vista verificados.

## Dónde está el trabajo

- [PR #35](https://github.com/jcval94/DataCollectionMov/pull/35), rama `research/ross-br02-geographic-provenance`; el commit de evidencia documental es `71b82a5d666443e4f66788b615b35a8da5126c31`. No depende de archivos de conversación ni scratch.
- [README](README.md), [seguimiento de tres casos](PROVENANCE_FOLLOWUP.md), [protocolo](PROTOCOL.md), [fichas](candidates.json), [fuentes](sources.json), [cobertura](coverage.csv), [vista HTML fuente](index.html), [manifiesto](manifest.json). Generadores y pruebas en el mismo directorio.
- [Estado transversal en main](https://github.com/jcval94/DataCollectionMov/blob/main/discovery_labs/episodes/bob-ross/research/CURRENT_STATUS.md) y [auditoría de preguntas](https://github.com/jcval94/DataCollectionMov/blob/main/discovery_labs/episodes/bob-ross/research/QUESTION_CLOSURE_AUDIT.md), incorporados en #38: BR-02 parcial, subpregunta BR-02-GEO recuperada como solicitud explícita, no crea BR-18. Al integrar, conciliar esa subpregunta una sola vez con el banco canónico; no duplicar registro ni modificar sus gates desde este PR.
- [Contrato científico](../../execution_registry.json): HF-02 PENDING; O2 BLOCKED_PENDING_HF02; O3 CONDITIONAL_ALL; audiovisual BLOCKED. Mantener el lector privado existente; el módulo no es una publicación aprobada ni forma parte de su vista verificada. La integración de todos los módulos compete al integrador.

## Hallazgo que merece la narrativa

- **Denali/Mt. McKinley (S01E02, A1):** el productor identifica el accidente geográfico; ninguna vista exacta. Wonder Lake, Reflection Pond, Byers Lake y otras perspectivas son controles, no atribuciones. El recuerdo de Ross en Early Autumn es biográfico, no prueba del punto de vista del cuadro de 1983.
- **Teton Winter (S24E03, B1):** título y entorno geográfico compatible, pero no nexo documental inequívoco con una vista o cabaña; no inferir por montañas y nieve.
- **View from Clear Creek (S31E06, B1 antes C2):** Ross al pintar verbalmente compara colinas de Carolina del Norte y Misuri; los arroyos homónimos en Tennessee/Colorado prueban ambigüedad del topónimo, no cuál pintó. Es evidencia de analogía e imaginación compositiva, no identificación de origen.

La conclusión didáctica es que recuerdo, lenguaje geográfico e imaginación pueden coexistir y no son etiquetas equivalentes. No asignar una coordenada a una pintura, ni convertir 23 fichas seleccionadas en prevalencia geográfica del catálogo.

## Última comprobación de vías documentales

Búsqueda adicional del 02-12-2026: búsquedas por los tres títulos y códigos de manual en Google Books / catálogos públicos de biblioteca (incluyendo WorldCat y Library of Congress indexados), PBS/canal oficial y colección Smithsonian. No apareció un interior de manual o una foto de origen consultable con procedencia y derecho verificables. Los manuales oficiales [R001](https://www.bobross.com/joy-of-painting-book-series-01/), [R024](https://www.bobross.com/joy-of-painting-book-series-24/), [R031](https://www.bobross.com/joy-of-painting-book-series-31/) confirman títulos y fotos paso a paso de instrucciones, no la existencia de fotografías de paisajes. [DVD TV1](https://www.bobross.com/joy-of-painting-tv-1/), [TV24](https://www.bobross.com/joy-of-painting-tv24/) y [TV31](https://www.bobross.com/joy-of-painting-tv31/) son rutas de acceso legítimo; no se adquirieron ni consultaron contenidos cerrados. Disponibilidad de subtítulos de un distribuidor tampoco equivale a una transcripción revisada. No se pretende haber agotado los archivos físicos.

**Control museístico adicional:** el Smithsonian identifica el [estudio previo de On A Clear Day](https://www.si.edu/object/painting-bob-ross-clear-day-study-version%3Anmah_1934706), su [versión para libro](https://www.si.edu/object/painting-bob-ross-clear-day-book-version%3Anmah_1934712) y una [versión para libro de Blue Ridge Falls (S30E13)](https://www.si.edu/object/painting-bob-ross-blue-ridge-falls%3Anmah_1934718). Estos registros son metadatos CC0, pero las imágenes tienen restricciones explícitas. Son evidencia de que hay distintas versiones y de la correspondencia editorial del último caso, no identificación geográfica adicional. El hallazgo no modifica ninguna ficha ni conteo. No se descargaron imágenes, libros, videos ni transcripciones.

## Reapertura con criterios concretos

| Pendiente científico | Cuándo merece reabrirse | Qué hacer / qué no hacer |
|---|---|---|
| Vista histórica de Denali, Teton o Clear Creek | Se obtiene una foto, nota, estudio o declaración inequívoca con enlace al episodio/versión y procedencia verificable. | Consultar legalmente manual y narración; registrar página o minuto y contexto; comprobar geometría independiente, rasgos de relieve, agua, vegetación, orientación y rival. No elevar por parecido. |
| Modelo de compatibilidad geográfica | Permiso aplicable de datos/imágenes, muestreo defendible y revisión de protocolo/gate. | Muestreo por sitio/proveedor con rivales, doble anotación ciega; comparación de distancia de Gower y regresión regularizada frente a baselines, abstención; no usar análogos como verdad de origen. |
| Pregunta madre de biografía y fórmula | Fechas de creación, cronología o anotación independiente suficiente. | Mantener diseño temporal separado y explicaciones rivales; no simular una fecha ni inferir emoción o causalidad de los códigos del catálogo. |

Cerrar la conversación no exige resolver estas preguntas con evidencia insuficiente, comprar material ni iniciar fases no autorizadas. Conservar el borrador y sus límites; únicamente el integrador revisa, concilia y promueve entregables cuando se satisfagan sus criterios científicos y de derechos.

## QA y continuación

Se corrigió la prueba del navegador que conservaba conteos antiguos (8/11/4); ahora lee el conjunto de fichas y concilia el manifiesto (8/12/3). Se explicitaron descargas CSV/JSON, sin alterar contenido científico. Las 15 pruebas y build determinista pasan además de CI de contratos. Chromium real pasó en cinco anchos de 360 a 1440 px; se revisaron cuatro capturas. [Registro de QA](qa/README.md), capturas y JSON originales conservados; [corrida](https://github.com/jcval94/DataCollectionMov/actions/runs/47045939921). El lector privado y el atlas completo no fueron probados en esta corrida. Ver [manifiesto](manifest.json).

Prompt portable:

> Continúa BR-02-GEO desde el PR #35 y el estado actual de main del repositorio jcval94/DataCollectionMov. Lee AGENTS.md, research/CURRENT_STATUS.md, research/QUESTION_CLOSURE_AUDIT.md, research/execution_registry.json y research/experiments/br02/HANDOFF.md en la rama del PR. Verifica qué pruebas se ejecutaron realmente, integra la subpregunta en BR-02 solo cuando corresponda, preserva el único banco, 23 fichas y límites; utiliza el contraste Denali–Teton–Clear Creek para enseñar referente, analogía e imaginación. No afirmes miradores identificados ni modifiques el lector/gates sin la autorización y QA aplicables. No reabras búsqueda ni ajuste de modelos sin nueva evidencia o alcance autorizado.
