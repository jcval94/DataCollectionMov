# QA de BR-09

- **Aprobada comprobación técnica local:** 14 pruebas Python con las entradas fijadas (4 blobs del PR20, O1 y registro de main); no se ajustaron nuevos modelos. Incluye 40 acuerdos ARI ya existentes recalculados únicamente para cotejo, integridad de universos y rejilla, pruebas sintéticas sobre ruido/IDs/ARI/consenso/posterior y rechazo de activación, HTML determinista, rechazo de modificación de gate y estructura de la página (sin scripts, embeds, imágenes, ni duplicación del inspector). `python -m compileall -q` pasó. Las pruebas no validan ciencia ni derechos de la pintura.
- **Fuentes y enlaces:** seis blob hashes de entradas cotejados con bytes recuperados por GitHub; consultas de lectura en main fijado verificaron que existen el contexto, handoff, laboratorio, integración, atlas, HF-02 v02 y PCA_DESIGN. La tabla HTML tiene denominador 381, cinco k y un único SVG proporcional; 378+3=381. Se comprobó que los enlaces llevan a rutas repo-locales; no se navegó en el lector.
- **QA de navegador pendiente:** se intentó ejecutar `python browser_qa.py --chromium /usr/bin/chromium`; Playwright falló al lanzar, exit 127: wrapper sin binario en `/usr/lib/chromium/chromium` (enlace a `/opt/codex/browsers/chromium` ausente). No se certificaron 360/1280, render, teclado, tap ni contraste real; no hay capturas. `browser_qa.py` queda listo para una ejecución real. No se usan flags de QA visual PASS.
- **Publicación:** borrador técnico en PR independiente. No se actualiza el lector privado, ni se exponen nuevos resultados O2/O3, ni se promocionan los controles de HF-02. Los enlaces al HTML en GitHub son fuente, no una vista renderizada del lector. No se crean checkpoints nuevos.

## Criterios previos a integración

1. Completar QA de navegador real 360/1280 (marcas, overflow, tabla, navegación con teclado; enlaces, destinos del sitio y tap), guardar observaciones.
2. Revisar HF-02 con evidencia, decisión y alcance explícitos antes de recuperar/prometer O2. Aprobación científica y técnica son independientes.
3. Solo entonces considerar adaptación/sincronía del lector existente con informe autorizado; verificar sesión y rutas. No publicar derivado del PR #20 sin revisión.

## Continuación del 29-11-2026

- La CI compartida en el [primer commit del PR31](https://github.com/jcval94/DataCollectionMov/actions/runs/46348962254) terminó con éxito; el run del PR20 falló en una comprobación de huellas y no ofrece artefactos. [Detalles](RECOVERY.md).
- Ocho pruebas nuevas de diagnóstico: incluyen fuentes reales fijadas cuando se entrega BR09_AUDIT_SOURCE, además de casos sintéticos que verifican las fórmulas. El análisis local sólo reutiliza asignaciones/PC scores del borrador. No hay ajuste ni nueva ejecución científica, publicación ni resultado incorporado a la guía.

## Estudio autorizado · verificación local

- Siete pruebas adicionales PASS con fuentes reales fijadas (invariantes de las dos representaciones y patrones de bloques por temporada, ruido, pares, omisiones, semilla, dropout y alcance). Comprobaciones de integridad del resultado PASS: cardinalidades, celdas, denominadores, tasas, correspondencia con el criterio fijado. Total acumulado: 29 pruebas locales, 22 de auditoría anterior y 7 de esta ejecución.
- Informe PDF privado: siete páginas renderizadas con Poppler y revisadas visualmente; HTML privado: estructura comprobada (cuatro figuras con alt, cuatro tablas, sin scripts), navegador real aún pendiente por ausencia de Chromium. No se promocionan resultados, se conservan exclusivamente en entregables privados. Las huellas están en `study/execution_manifest.json`; no se versionan cifras retenidas. La CI compartida no ejecuta el estudio científico.

## Cierre técnico · 02-12-2026 (CDMX)

- El intento previo sin Chromium se conserva como historial. [Run 47046111868](https://github.com/jcval94/DataCollectionMov/actions/runs/47046111868), head `02df6dfbfc61c1d280916ce7529b42186e8c0b8a`: **PASS para el HTML de auditoría O1** a 360 y 1280 px. Marca SVG proporcional, tabla, atributo del enlace al atlas, primera pulsación Tab y foco visible, sin desbordamiento global ni errores. Las capturas se inspeccionaron. [Checks](qa/browser_checks_47046111868.json); [evidencia temporal](https://github.com/jcval94/DataCollectionMov/actions/runs/47046111868/artifacts/15690547439). Sin prueba de tap de enlaces, lector de pantalla ni certificación WCAG.
- La comprobación no abarca el informe privado. Se recuperaron HTML y JSON con hashes idénticos y un PDF con SHA diferente al original; tablas decisivas, cuatro figuras pixel a pixel y siete páginas revisadas. [Verificación de recuperación](qa/closure_verification.json), [script](study/verify_delivery.py). No se modifica el manifiesto original ni se publica evidencia privada. No hay ajuste nuevo de modelos.
- [Cierre y condiciones de reapertura](CLOSURE.md). Continúa DRAFT; HF-02 global, promoción científica, lector y audiovisual no cambian.
