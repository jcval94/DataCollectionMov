# Plan paralelo de visualización científica · Bob Ross como piloto de AI Discovery Labs

Objetivo: recuperar valor visual de la investigación existente y construir componentes realmente transferibles a los demás datasets. Bob Ross es el primer episodio formal; no asumir que el resto de fuentes ya está ingerido. La skill vive en `discovery_labs/shared/skills/scientific-visual-storytelling/SKILL.md` y el contrato visual en `discovery_labs/shared/templates/VISUAL_DESIGN_TEMPLATE.md`.

## Cómo lanzar el trabajo

Copiar **el bloque común + un prompt numerado** en cada conversación independiente. Lanzar P1–P6 en paralelo; P7 es integrador (su alcance específico de escritura sustituye las prohibiciones de edición del bloque común) y se ejecuta solo después de disponer de los PRs/artefactos revisados. P4 no tiene permiso implícito de activar una nueva investigación O2; respetar el gate. Si falta una autorización o un dato, completar el trabajo reversible y preparar el contrato con estado PLAN_ONLY/BLOCKED. No esperar a otro PR para empezar: respetar la interfaz mínima común y permitir una vista standalone.

| Prompt | Rama sugerida | Escrituras exclusivas |
|---|---|---|
| P1 · Núcleo reusable | `viz/shared-core` | `discovery_labs/shared/visualization/` |
| P2 · Asociaciones | `viz/ross-associations` | `discovery_labs/episodes/bob-ross/research/visualization/associations/` |
| P3 · Agrupamientos | `viz/ross-clusters` | `discovery_labs/episodes/bob-ross/research/visualization/clusters/` |
| P4 · PCA | `viz/ross-pca` | `discovery_labs/episodes/bob-ross/research/visualization/pca/` |
| P5 · Atlas/inspector | `viz/ross-atlas` | `discovery_labs/episodes/bob-ross/research/visualization/atlas/` |
| P6 · Auditoría HF | `viz/ross-hf-audit` | `discovery_labs/episodes/bob-ross/research/visualization/hf-audit/` |
| P7 · Integración secuencial | `viz/ross-integration` | Solo tras P1–6: integración en el episodio y lector autorizado |

No hay seis copias de la skill ni seis renderizadores generales. Priorizar el valor de los datos sobre el aspecto. La visualización debe ser una herramienta de investigación y no un dashboard decorativo.

## Bloque común (anteponer a cada prompt)

```text
Trabaja en https://github.com/jcval94/DataCollectionMov, dentro de AI Discovery Labs. Inspecciona main y PRs recientes antes de escribir; usa rama propia, entrega PR con pruebas y no lo fusiones sin revisión. Lee discovery_labs/AGENTS.md, discovery_labs/shared/skills/scientific-visual-storytelling/SKILL.md, discovery_labs/shared/templates/VISUAL_DESIGN_TEMPLATE.md y el contrato de Human Feedback. Si trabajas en Ross, lee además discovery_labs/episodes/bob-ross/AGENTS.md, entry_pack/VISUAL_DESIGN.md, entry_pack/HANDOFF_CONTEXT_ASSOCIATIONS_CLUSTERS_PCA.md, research/README.md, research/REFOCUS_2026-11-25.md, research/PCA_DESIGN.md, research/execution_registry.json, el banco canónico y entry_pack/HUMAN_FEEDBACK_CHECKPOINTS.md.

Objetivo: gráficas científicas memorables, reproducibles y verificables durante la investigación, no solamente bonitas. Reutiliza datos existentes por SHA, identifica unidad, n, denominador, referencia, filtros, incertidumbre, derechos, fuente y límite. No inventes datos o insights; un plan no es un resultado. Respeta O1/O2/O3 y estados humanos: no promover O2 con HF-02 pendiente ni activar O3 sin sus condiciones. Conserva CSV, resultados, versiones HF y banco canónico. No usar imágenes sin permiso. No inicies audiovisual, no publiques ni cambies accesos al lector por tu cuenta.

Trabaja SOLO en la ruta asignada al prompt. Entrega vista HTML local funcional y reproducible cuando existan resultados, tabla/CSV derivado, manifest.json con charts compatibles con el schema HF, scripts, pruebas, README con comandos y un resumen con hallazgos y límites. Si falta evidencia, entrega diseño explícitamente PLAN_ONLY/BLOCKED y manifest, no gráfica simulada. Registra QA real a 360px/1280px, teclado/tap, n y cifras contra fuente, errores, filtros y referencias; documenta checks no disponibles. No edites research_guide.html, research/render_guide.py, research/build_feedback.py, execution_registry.json, questions_master.json, HF publicados ni módulos ajenos: P7 integra. No añadas dependencias globales ni CDN obligatorio.
```

## P1 — Núcleo compartido y validación transferible

```text
Crea el núcleo reusable en discovery_labs/shared/visualization/, sin código específico de Bob Ross. Implementa componentes mínimos para figuras científicas, contrato común de metadatos/evidencia (reutiliza properties.charts.items del schema HF, no otro schema), validación offline de manifests, tabla alternativa/exportación y accesibilidad (foco, tap, contraste, estados vacío/error). La capa de render consume datos ya calculados, no calcula hipótesis ni añade un framework. Diseña interfaz de inspector configurable por ID, campos permitidos y datos derivados; nunca expongas filas sensibles de forma automática.

Prueba con al menos dos dominios distintos a Ross: series/eventos comerciales/deportivos y territorio/cohortes (usa fixtures sintéticos claramente etiquetados como QA, no hallazgos; si hay un dataset real autorizado y disponible, una prueba pequeña adicional). Incluye casos de cero vs faltante, lift cero, valores negativos, IC y filtros que alteran denominador. Prueba que una métrica no tenga unidades o baselines inventados. No toques los módulos del episodio ni las plantillas/skill ya integradas, y no impongas una librería a los otros PRs. Documenta interfaz, comandos, límites y estrategia de adopción incremental.
```

## P2 — La gramática del paisaje: asociaciones

```text
Trabaja exclusivamente en discovery_labs/episodes/bob-ross/research/visualization/associations/. Lee research/results/associations.csv (66 parejas de 12 familias, n=381), research/results/o1_results.json, audit.py y los resultados del contraste estacional existente de cabaña–invierno. Crea heatmap interactivo divergente con referencia lift=1, casos lift=0 claramente representados (sin log(0) oculto), soporte, esperado, observado, OR cuando exista, q ajustada y tabla 2×2. Incluye filtro por soporte y afinidad/exclusión, señal de variables compartidas (montaña–nieve), ejemplos reales identificados por EPISODE y vista de excepciones. Muestra mar–rocas, ríos–cascadas, lagos–ríos y lagos–mar como candidatos/descripciones de resultados ya medidos; verifica los valores, no declares causalidad ni robustez estacional no calculada.

Deriva únicamente agregados trazables y no repitas cálculos cerrados. Contrasta los 66 pares, incluidos los negativos y no significativos. Si una nueva prueba es necesaria, separa propuesta de confirmación por temporada y ajuste múltiple; ejecuta solo el alcance autorizado y entrega resultados nuevos separados si procede. Criterios: las 66 parejas son consultables, la tabla reproduce la evidencia fuente, cada celda muestra población y limitaciones, las exclusiones no se llaman reglas intencionales, filtro de cero y dependencia lógica distintos. Entrega módulo standalone.
```

## P3 — ¿Existen grupos? Estabilidad y familias de algoritmos

```text
Trabaja exclusivamente en discovery_labs/episodes/bob-ross/research/visualization/clusters/. Usa research/results/cluster_assignments.csv, o1_results.json, research/progressive_results/br09_o2.json y leave_one_season_out.csv. Construye vistas coordinadas: matriz de transición/contingencia con matching explícito de etiquetas, perfiles de grupos y episodios representantes, curvas silhouette por k (381/378), comparación ARI y proporción de cambios. Informa 179/381 cambios al cambiar métrica, 75/381 al retirar árbol, grupo de tres registros de etiquetas cero y 31 omisiones de temporada según los artefactos realmente comprobados. No denomines los grupos estilos ni los tres registros pinturas vacías. Explica por qué las omisiones de temporada y los cambios de métrica responden cosas distintas.

Prepara un adaptador de comparación de algoritmos (k-medoids con múltiples inicializaciones, jerárquico Jaccard, clases latentes Bernoulli, densidad) que consuma resultados reales de cada método sin simular asignaciones. No ejecutes O2 nuevas retenidas por HF-02; usa las sensibilidades previas solo para la vista interna de revisión DRAFT con la retención editorial vigente. Si hay autorización documentada para nuevos métodos, conserva resultados separados, presupuesto y parámetros y reporta cobertura/ruido/estabilidad. Criterios: reproduce conteos, grupos, alineación y límites; no confunde separación 2D con validación artística.
```

## P4 — PCA interpretable

```text
Trabaja exclusivamente en discovery_labs/episodes/bob-ross/research/visualization/pca/. Lee research/PCA_DESIGN.md y la pregunta BR-09. Inspecciona si existen resultados nuevos válidos de PCA o autorización concreta dentro del protocolo. Si no existen, prepara la ejecución reproducible/diseño, y deja visuales PLAN_ONLY; no inventes componentes ni nombres, no actives O2/O3 sin gate. Cuando exista autorización concreta para ejecutar, realiza PCA centrado vs estandarizado, 64 etiquetas auditadas (excluye constantes y autoría) vs 12 familias, 381 vs 378; contraste de varianza frente a nulo y remuestreo por temporadas con alineación o subespacios si autovalores cercanos. No transformes el diseño pendiente en aprobación ni mezcles PCA y MCA como misma escala.

Entrega código, tablas separadas de direcciones/pesos, scores, varianza explicada y cargas si se calculan; scree plot con referencia nula, pesos divergentes por eje, plano de scores e inspector de episodios de extremos y centro, sensibilidad frente a codificación/frecuencia y cantidad de rasgos. Explica qué significa cada eje interpretable, cuándo su signo es arbitrario, cuándo no hay interpretación estable y capacidad de explicar gradientes frente a grupos. Si no hay resultado medido, documenta el contrato de datos y la decisión exacta pendiente; no produzcas gráficos con datos inventados.
```

## P5 — Atlas e inspector de observaciones

```text
Trabaja exclusivamente en discovery_labs/episodes/bob-ross/research/visualization/atlas/. Construye un atlas navegable de 403 episodios identificados por EPISODE (31 temporadas × 13), no por título; 381 anfitrión y 22 invitados. Usa CSV congelado y research/evidence/episode_audit.csv. Incluye filtros por motivo, temporada, autoría y registros de todas etiquetas cero, cobertura real, tabla y tarjeta persistente por ID con etiquetas verificadas. Soporta selección con teclado/tap y estado vacío. Permite enlace o interfaz de selección por ID para que asociaciones, clustering y PCA puedan coordinarse cuando se integren; PCA solo aparece si existen scores reales. Crea pequeño adaptador específico de Ross, no un inspector común duplicado ni un backend nuevo. Si no hay derechos, usar diagramas de atributos rotulados, no miniaturas de cuadros ajenos.

Añade un heatmap temporal descriptivo de prevalencias si puede obtenerse de agregados trazables, con denominador por temporada, misma representación y separación de invitados; aclarar que temporada ordinal no es fecha de creación. Criterios: todos los 403 IDs únicos, ningún filtro falsea n, se distingue cero/no medido/invitado, el inspector no depende de hover, y se puede reutilizar el patrón con otro identificador y otro dominio. Entrega módulo standalone.
```

## P6 — QA visual y revisión humana

```text
Trabaja exclusivamente en discovery_labs/episodes/bob-ross/research/visualization/hf-audit/. Audita lo que ya existe en human_feedback/HF-00/v01, HF-01/v01 y HF-02/v01 y research_guide.html; NO sobrescribas versiones ni cambies decisiones. Inspecciona render móvil y escritorio si hay acceso al lector autorizado, las figuras actuales, números contra evidencia, leyendas, denominadores, metadatos de incertidumbre, texto alternativo, tabla accesible y navegación. Distingue claramente estadísticas de prueba nula vs IC de efecto; corrige recomendaciones sobre etiquetas de cero sin declarar ausencia visual, y evita que conteos crudos entre 381/22 sugieran una comparación de prevalencia. Verifica que el resumen esté primero y que se distingan avances y sorpresas comprobadas (o ausencia).

Entrega un informe de auditoría por gráfico, evidencia del problema, severidad, sugerencia concreta y criterio de aceptación; lista por HF qué gráfico actual conservar, revisar, sustituir o añadir (en vNN nueva tras integración). No marcar mobile_checked, desktop_checked, keyboard_checked ni READY/APPROVED sin comprobación real o respuesta humana. No publicar sitio ni editar versiones existentes; P7 aplica correcciones sustentadas.
```

## P7 — Integración final (solo después de revisar P1–P6)

```text
Integra únicamente los módulos revisados y compatibles de P1–P6 en DataCollectionMov. Antes de integrar, leer los PRs, ver diffs, resultados/pruebas y estados científicos actuales. Resuelve conflictos de modo que haya un único renderizador/contrato, reutiliza el núcleo común cuando aporte valor y conserva renderers legacy necesarios. Actualiza research/render_guide.py y research_guide.html, manifests, índice y, donde proceda, research/build_feedback.py y nuevas versiones human_feedback/HF-XX/vNN/ sin sobrescribir v01. Preserva las 14 preguntas canónicas, evolución O1/O2/O3, registros/estados reales, permisos y los resultados anteriores. No fusiones PRs sin revisión/permiso. Mantén explícitamente retenida la publicación O2 sin decisión HF-02, sin autorizar Fase 2.

La guía debe empezar por contexto humano/histórico verificado y resumen claro; integrar hallazgos medidos de asociaciones, atlas y módulos de robustez que se puedan mostrar bajo el gate. PCA y nuevos algoritmos solo si están realmente medidos y autorizados. La repetición consecutiva queda como breve ejercicio de resultado negativo, no foco. Checkpoints empiezan por resumen, cambio/sorpresa sustentada/límite/recomendación y hasta tres preguntas; prioriza 2–4 gráficas honestas, no una cuota. Ejecuta pruebas unitarias, validadores, reproducción de cifras, QA real en pantalla y navegación; registra pendientes. Reutiliza https://bob-ross-laboratorio-jc.jcval94.chatgpt.site solo cuando la publicación esté autorizada; conserva acceso privado y verifica visualización y versión. Entrega PR y resumen con resultados, diferencias, decisiones y siguiente trabajo. No presentar el código fuente como sustituto del HTML que se pueda ver.
```

## Criterio de cierre del piloto

- Un único núcleo visual documentado, validado con dominios distintos, componentes extraídos solo donde son reutilizables.
- Gráficas reales de los resultados existentes, nuevas investigaciones separadas y estados honestos.
- HTML y datos de revisión accesibles, IDs y procedencia, filtros y denominadores consistentes, QA sin falsos positivos.
- Los módulos y sus PRs pueden evolucionar sin reescribir la investigación, sin dependencia de Bob Ross para otros datasets y sin abrir audiovisuales.
