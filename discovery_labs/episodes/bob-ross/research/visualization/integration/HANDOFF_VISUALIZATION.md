# Cierre de tareas visuales paralelas · 29-11-2026

> **Bitácora histórica.** Para el estado posterior a esta integración, leer el [estado verificado y la ruta de cierre](../../CURRENT_STATUS.md). En particular, la revisión posterior en el PR #34 documentó QA real y la actualización del mismo lector privado; no cambió el gate científico.

Solicitud de JC: consolidar lo necesario y poder cerrar las conversaciones de trabajo sin perder avances. Esta bitácora de **integración técnica** no aprueba la investigación ni autoriza actualización del lector.

## Actualización posterior a #28 · complemento reconstruido

La búsqueda del parche original y de la rama local no produjo un artefacto
verificable. Se reconstruyeron solo funciones faltantes en
[clusters/](../clusters/README.md), con nuevo HTML, generador, manifiesto,
pruebas y diff archivado `ross-clusters.patch` respecto de main. La vista inicial
de #28 sigue siendo canónica para perfiles y coasignaciones. Esta recuperación
funcional no equivale a recuperar los bytes originales; no hay resultados nuevos
ni promoción científica. El registro histórico que sigue queda intacto.

## Fuente de cada línea

| Trabajo | PR y commit fuente | Archivos cotejados | Estado de recuperación |
|---|---|---:|---|
| Asociaciones | #23 · `b898a1c32685f2cbcc70c46801fe9670337b8c34` | 10 | Incorporado en #28; adaptación al CSV común, manifiesto y atlas |
| Auditoría HF | #24 · `d92f82b8b3327de4bb92cce9bac68fcf48761d91` | 26 | Incorporado; auditoría anclada al archivo V4/HF v01 |
| Núcleo reutilizable | #25 · `f7b48484fc3a521be3af23300a12b612ddb1ef49` | 16 | Incorporado; rango fijo de gráficos y adaptador común de informes |
| Atlas | #26 · `66d1a5089e5223cbfbb44be463dc7c5372b9b2c6` | 14 | Incorporado; `atlas/selection.js` trasladado sin cambiar sus bytes a `shared/visualization/observation-selection.js`, consumo y exportación integrados |
| PCA | #27 · `a91e57c49dcc513b64e772a527a2629f1fe314ae` | 11 | Incorporado exactamente, PLAN_ONLY |
| Agrupamientos | No existe PR ni rama remota de ese trabajo específico | — | Adaptador provisional de #28; original local no recuperado |

Comprobación de los 77 archivos fuente contra el head integrado `b9f3d85ed3793e9dd26b57a1e683428de563bd41`: **58 blobs idénticos** (incluye el traslado del selector) y **19 modificados por integración**. Ninguna ruta de los cinco trabajos desaparece sin sustitución. Los cambios de los otros 19 corresponden a generación HTML, manifiestos, integración de renderizador/exportación/enlaces y actualización de pruebas y documentación; no a nuevos experimentos. CI de ese head: [run 46343113614](https://github.com/jcval94/DataCollectionMov/actions/runs/46343113614), success. PR #28 también incorpora guía V5, checkpoints HF v02 sin sobrescribir v01, banco de 17 preguntas y [protocolos BR-15–17](../../PROTOCOL_BR15_BR17.md).

No fusionar #23–27 individualmente sobre #28: ya están incorporados con modificaciones coherentes y hacerlo podría reintroducir duplicidades. Sus commits/rutas permanecen como registro histórico. Los PR #21 y #22 (skills/contrato visual) ya habían sido fusionados. PR #20 es una **rama científica diferente**, con resultados nuevos de asociaciones, PCA y agrupamientos cuya promoción sigue retenida; debe continuar sin fusionarse hasta decisión de alcance y revisión de evidencia.

## Única conversación con código original por recuperar

La entrega correspondiente a agrupamientos declaró desarrollo local de `research/visualization/clusters/` en rama `viz/ross-clusters` y un parche `ross-clusters.patch` (HTML, README, código, pruebas; nueve pruebas nuevas reportadas). No se pudo verificar ese parche ni la rama remota; no se atribuye al integrador la ejecución de sus pruebas. El estado exacto del código original **no** está registrado en GitHub.

El [adaptador provisional](cluster_review.html) conserva tamaños, perfiles, coasignaciones, representantes, advertencias de ceros y estado PLAN_ONLY de mecanismos adicionales; [HF-02 v02](../../../human_feedback/HF-02/v02/report.html) conserva sensibilidad histórica retenida. No equivale al laboratorio independiente de agrupamientos, ni a autorización de resultados.

Antes de cerrar definitivamente esa tarea, recuperar desde la conversación original el parche o los archivos completos (idealmente, PR aislado bajo `research/visualization/clusters/`; si la subida sigue bloqueada, conservar un artefacto accesible), verificar SHA, inspeccionar diferencias contra el adaptador y reutilizar componentes comunes. Integrar mediante PR de seguimiento, no sobrescribir la guía ni los checkpoints actuales. Si no se puede recuperar, documentar la pérdida y reconstruir únicamente como un nuevo módulo, sin declarar equivalencia al original. Las otras cinco conversaciones ya tienen sus entregables trazables en Git; no requieren continuar para conservar avances.

## Pendientes al cierre de esta bitácora (históricos)

- QA real del HTML integrado en escritorio/móvil, teclado, tap, descargas y navegación; los flags reales siguen en false. Ejecutar los scripts de cada módulo y `integration/browser_qa.py` en Chromium disponible.
- HF-02 PENDING: decidir BR-09, revisión de anotaciones y alcance de PCA. O2 histórico retenido, O3 condicional, audiovisual BLOQUEADO. No interpretar el merge técnico como `RESEARCH_APPROVED`.
- Lector existente Bob Ross · Informes científicos v3: conservar sin cambios hasta autorización de su nueva versión y QA real. No crear otro lector.
- BR-15 IMDb: derechos/enlace/cobertura aún no verificados; regresión supervisada Elastic Net y Random Forest planificadas. BR-16/BR-17: protocolos listos, no ejecutados.
