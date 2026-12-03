# Auditoría archivística PCA · BR-09 · PR #20

**AUDIT_ONLY / NOT REVIEWED.** Base: main posterior a #29 (`77af440ab8efb83ef2e7fe7957412589c985b298`). Fuente histórica: [PR #20](https://github.com/jcval94/DataCollectionMov/pull/20), head `5b9af7aec4df4bc7802a95d07dcf9f9dd7b658cb`. No se fusiona, ejecuta ni acepta su registro alternativo. No se abre HF-02. El [visor PCA existente](../index.html) sigue PLAN_ONLY y el [atlas](../../atlas/index.html) no recibe scores.

## Respuesta provisional: qué dicen los archivos, no qué está aprobado

Ross sirvió veinte años en la Fuerza Aérea, pintó en Alaska y aprendió óleo húmedo sobre húmedo de William Alexander. Su programa de 1983 a 1994 tuvo 31 temporadas e invitados, como Steve. El Smithsonian distingue tres versiones de *On a Clear Day* (preparación, TV, libro); murió de linfoma en 1995. El catálogo observa episodios y motivos, no las pinturas físicas, salud, sitios ni emociones. Colección, exposición, titularidad y derecho de reproducción son distintos. [Contexto y fuentes archivadas](../../../CONTEXT_BRIEF.md).

El PR #20 **declara** ocho PCA exploratorios. Verificamos sus derivados incrustados, no su ejecución: 403 identidades/títulos/etiquetas/familias contra atlas; 381 anfitrión, sensibilidad 378 excluyendo los tres ceros registrados, sin equipararlos a lienzos vacíos. Cuatro ejes por variante tienen pesos dominantes y scores de cuatro decimales; el espectro completo está incrustado. El PR declara/exporta 43 ficheros, ninguno está versionado bajo continuation_results. Código, protocolo y dataset coinciden por SHA256 con el manifiesto. No hay bytes originales para cotejar los 43 hashes, ni resultados de cada permutación/bootstrap. No se certifica la ortonormalidad de todos los vectores ni la reconstrucción exacta de los scores.

### Lectura auditada de las cuatro primeras direcciones (381)

| Representación / escala | PC1 | PC2 | PC3 | PC4 |
|---|---|---|---|---|
| Familias, centrado | Montaña/nieve/lago ↔ río/roca/mar; 23.7%; codificación compartida | Río/montaña ↔ lago/estructura, 16.7%; inestable | Nubes ↔ árboles/estructura, 15.8%; inestable | Estructura ↔ lago/roca, 11.0%; no supera nulo |
| Familias, estandarizado | Costa ↔ árboles/montaña/nieve, 20.9%; candidato | Río/cascada ↔ lago/mar, 15.9%; candidato | Montaña/nubes ↔ estructuras, 12.0%; pasa control interno pero sensible a nieve | Lago/flor ↔ sol/nieve, 9.0%; inestable/nulo |
| 60 etiquetas, centrado | Montaña/conífera ↔ caducifolios/costa, 15.5%; cantidad de etiquetas como rival | Caducifolios/árboles ↔ nubes/olas, 11.9%; candidato | Río/pasto ↔ nieve/invierno/estructura, 10.4%; candidato | Lago ↔ río/conífera, 7.0%; inestable |
| 60 etiquetas, estandarizado | Océano/olas/playa ↔ árboles, 9.4%; candidato | Montaña ↔ estructura/cerca, 5.6%; inestable | Invierno/nieve ↔ río/vegetación, 5.1%; inestable | Marcos ↔ cascada/acantilado, 3.5%; no supera nulo |

Los nombres son **glosas de pesos archivados**, no nombres revisados de componentes. El signo es arbitrario. No hay una PC1 universal: las PC1 estandarizadas de familias y etiquetas correlacionan +.924 en los scores comunes, pero la PC1 centrada de etiquetas vs estandarizada correlaciona −.680 antes de alinear. La eliminación de tres ceros preserva |r| > .998 en los primeros cuatro ejes emparejados, incluso cuando PC2 de etiquetas centradas invierte signo. El problema principal es representación/escala, no esas tres filas. El control de nieve del #20 da coseno mismo rango .526 para PC3 estandarizada de familias y .314 para PC3 centrada; no asegura matching ni subespacio. La PC1 centrada de etiquetas correlaciona .566 con cantidad total de 64 etiquetas (r a partir de scores redondeados); explica parte, no toda, de la señal.

Polo marino no equivale a exclusión absoluta de árboles: S21E08 aparece en el decil alto del PC1 estandarizado en ambas representaciones y tiene árboles anotados. En PC2 estandarizado de familias, S25E04 combina río y lago; en el polo bajo S03E08 carece de lago registrado. En el HTML y JSON se conservan los tres extremos por polo, dos centrales y contraejemplos de las 32 combinaciones; se enlaza cada ID con el atlas. No hay imágenes.

El criterio de #20 exige varianza de ese rango > P95 de 99 nulos, coseno bootstrap P10 ≥ .80 en 199 remuestreos y brecha relativa ≥ .10, no significación confirmatoria. En familias centradas PC2/PC3 tienen brechas cercanas a 5–6% y cosenos P10 < .80; no separarlas por nombre. El único control de subespacio archivado compara top2, no el bloque PC2–PC3. Los criterios de paso **no** incluyen solapamiento de variables dominantes ni sensibilidad al diccionario, pese a que se describen. El campo `loadings` contiene pesos de dirección, no cargas; `count_corr` usa número de columnas positivas de la representación ajustada, no necesariamente las 64 etiquetas. Se verificó la discrepancia de definición y se calculó aparte la correlación con las 64 etiquetas desde los scores redondeados.

### Dictamen

Hay señales compatibles con contrastes compositivos descriptivos, sobre todo costa/vegetación y agua interior en movimiento/lago, pero la estructura de codificación y las decisiones analíticas contribuyen. Las 60 etiquetas **no son no redundantes en sentido semántico**: BUILDING=APPLE_FRAME y PERSON=FIRE son duplicados exactos del snapshot de anfitriones (no sinónimos); LAKES/PORTRAIT son constantes 0. Persisten subtipos y flags de marcos; SNOWY_MOUNTAIN se cuenta en dos familias. El nulo agrupa dependencias candidatas, lo que conserva varias correlaciones de interés y puede omitir otras dependencias lógicas. Los resultados PC5+ tienen solo varianza en el HTML, sin pesos/scores/estabilidad completos: sin interpretación. No puede aceptarse ni bautizarse ningún eje definitivo. [Protocolo de continuación](PROTOCOL.md).

## Reproducción de la auditoría (no experimento)

Desde esta carpeta en el clon de este repositorio, si no existe el objeto histórico:
```sh
git fetch origin research/bob-ross-associations-pca-clustering
python audit_pr20.py
python audit_pr20.py --check
python -m unittest -v test_audit
```

Solo Python estándar y git. Relee los dos commits fijados (no la rama flotante); escribe audit.json, index.html y manifest.json exclusivamente aquí. El informe HTML es una revisión documental, no un bundle MEASURED_REVIEWED. No usar como entrada de build.py ni del importador del atlas. Comparaciones de scores son aritmética sobre el archivo redondeado: Pearson en IDs comunes, asignación uno a uno óptima restringida a PC1–4 y orientación por signo; no son una prueba de estabilidad ni ajustan componentes. Empates del decil ordenados por ID sobre scores redondeados; se excluyen ceros de los ejemplos rivales, no del denominador del decil. Las selecciones originales se verifican hasta tolerancia de redondeo. El navegador revisado y la integración con el lector privado siguen requisitos de entrega separados; no activar la guía científica o audiovisual.
