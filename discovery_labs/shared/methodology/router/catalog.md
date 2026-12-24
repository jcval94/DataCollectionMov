# A1 · Catálogo y bitácora de uso

Responsable del inventario: Astra. Piloto Bob Ross. [Tablero](https://github.com/jcval94/DataCollectionMov/issues/102) y [aprobaciones](https://github.com/jcval94/DataCollectionMov/issues/65). Python 3.11+, Git 2 y Node 20+ para el núcleo, sin paquetes adicionales. Desde la raíz, con clones hermanos autorizados y sus nombres canónicos:

```sh
R=discovery_labs/shared/methodology/router
python "$R/catalog.py" . > catalog-local.json
python "$R/catalog.py" --snapshots . ../AI-News-Daily ../mvp-ds-course ../narrative ../ADNarrativa ../ytb_history > catalog-all.json
python "$R/catalog_test.py" -v
node "$R/test.cjs"
node "$R/../bench.cjs"
```

Cada salida registra los HEAD consultados. Para reproducir un corte, fijar esos commits en clones limpios. Git lee blobs por revisión, incluso si el árbol de trabajo tiene ediciones. El código de confianza es el router local junto al catálogo. Compara index.cjs y registry.json con el núcleo inspeccionado y falla si difieren. Solo consulta route(), nunca ejecuta instrucciones de repos inventariados. Mantener fuera de Git los informes regenerables. Los archivos catalog* están aislados y se puede dejar de invocarlos sin cambiar el router ni los productos.

## Cómo leer el resultado

- Una fila por SKILL.md. Versión declarada o null, blob y huella del paquete por rutas y contenido, sin permisos. identical_skills compara la guía, identical_folders incluye auxiliares. functional_overlap agrupa por propósito del directorio según catalog_roles.json. Comparar entradas, salidas y pruebas antes de plantear sustituciones. Los paquetes sin SKILL.md, como narrative_dna, se tratan por separado.
- owner_repo identifica custodia lógica y consumers los repos observados, sin adjudicar autoría personal. La fuente de guion sigue siendo harness-video. Las copias se verifican archivo por archivo contra el corte fijado y sus SHA-256 en ORIGEN.md. Un cambio de origen exige cotejar el nuevo árbol. Las tres copias añaden ORIGEN.md. Las dos implementaciones de create-narrative-case coinciden, sin decidir aquí el dueño futuro.
- route indica una lectura directa. support identifica material auxiliar. reference y directory solo acreditan documentación. P05a figura en el README y antecede a P05 y al guion de datos. El router sigue sin cargarla y tampoco carga guion por P05. DataCollectionMov remite por discovery_labs/AGENTS.md, AI-News-Daily por AGENTS.md fuera del informativo y el curso por CLAUDE.md. La guía de harness-video tiene entrada por directorio. No se ha medido el autodescubrimiento en cada cliente.
- router.declared conserva dependencias del registro. scenarios separa P07 temprano y final según el router y da un orden posible. episode_order ordena únicamente restricciones explícitas entre habilidades del perfil de datos. Las órdenes de desarrollo, los requisitos editoriales y el orden observado se registran aparte. Un ciclo o dependencia ausente detiene la comprobación. Las dos guías históricas de preguntas quedan fuera del perfil. Ninguna ruta concede autorización.
- tests señala archivos locales relacionados por carpeta o asociación revisada en el editor. Los huecos de tests, referencias de activación y versión son límites de la inspección estática. El coste desconocido queda en null. Las pruebas específicas se ejecutan con el comando anterior, fuera del descubrimiento automático actual de CI.

## Bitácora por generación

El coordinador puede importar run de catalog_trace desde este directorio. El ejemplo ejecutable test_one_factor usa adaptadores sintéticos A y B, la misma entrada, configuración y presupuesto, y una línea base sin habilidades. Un intento por ruta nueva. Guardar la traza JSON versionada junto al experimento autorizado, con identificador único, controles sin secretos, referencias por ID y fuente, hashes y punteros a los artefactos permitidos. Los datos de evaluación y la clave ciega van aparte. Para comparar órdenes mantener también evidencia, duración, voz y tema constantes. Revisar que cambie solo la secuencia, que ambos estados sean complete y que la evaluación sea independiente.

planned describe el diseño. applied exige que el adaptador haya devuelto un artefacto serializable. Los eventos registran también omisión, bloqueo, error o interrupción. El registro acredita la llamada y la salida, sin probar que un modelo haya atendido una instrucción. Los adaptadores deben ser de confianza y respetar los gates externos. La conexión al productor pertenece a A4. El comando orden de guion.py sigue probando escenas. No se infiere el uso histórico desde los guiones o las calificaciones.

catalog_ross.json conserva punteros al índice de #101, el original de PCA separado de la reconstrucción, atribuciones pendientes, referencias externas, guiones generados y valoraciones. R0 y R1 carecen de trazas. Los localizadores de R1 son referencias lógicas del índice. La observación sobre Hankins es una pista editorial. No seleccionar una secuencia por esa nota. Sound queda como primera opción futura, desactivado.

## Bitácora técnica · 24 dic 2026

- Primer corte en 2e39839, seis clones, 37 guías. La conexión Git directa falló para dos repos. Se contrastaron los árboles Git recursivos completos por API de GitHub (truncated=false). catalog_remote.json retiene únicamente rutas y blobs útiles para el inventario. Para actualizar, leer git/trees/<commit>?recursive=1, comprobar integridad, conservar todos los blobs de carpetas de habilidades y pruebas relacionadas, y cotejar el árbol de guion del pin 1900650 con el de la revisión auditada. Sin contenido de memoria personal. Con --snapshots, un clon explícito tiene prioridad.
- Revisiones adicionales en catalog_remote.json. AI-News-Daily 477412c, ADNarrativa 7cfb0ff, mvp-ds-course 80d6640, narrative 904d027 y ytb_history 9301265. En ocho repos hay 43 guías, 39 blobs distintos, dos grupos de carpetas idénticas y ocho grupos con función compartida. Tres copias verificadas de 11 archivos cada una. 28 filas sin prueba asociada por esta regla, 32 sin versión declarada y dos históricas sin activación encontrada.
- La primera consulta literal context devolvió clarify. Se corrigió el sondeo a «dame contexto». En Linux con Python 3.12.16, Git 2.56.1 y Node 24.24.0 pasan nueve pruebas, 51 regresiones del router y bench.cjs. La prueba de orden usa listas sintéticas y conserva un intento fallido simulado. Ninguna API de generación, audio o publicación. La matriz de Actions comprueba la portabilidad general del proyecto y PDF, no las llamadas de un cliente de IA.
