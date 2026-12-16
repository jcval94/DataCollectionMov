# Integración visual V5 · propuesta de revisión (28-11-2026)

**DRAFT / PENDING.** Base de evidencia: `ed37bcbda1b8d98003fb0b9c4f5488b35e9cb9e9`.
No se reajustan modelos, se conservan BR-01…BR-14 y, por petición posterior de JC, se añaden BR-15…BR-17 como diseños PLAN_ONLY;
no se autoriza otra ejecución ni se publica contenido audiovisual.

## Seguimiento del agrupamiento

Tras la fusión de #28, el [complemento reconstruido](../clusters/index.html) añade
silhouette O1, tamaños y representantes para k=2–6, acceso a perfiles únicos y
catálogo de métodos PLAN_ONLY. Reutiliza esta vista y el atlas; no se recuperó
el parche original y no se modifica ninguna decisión científica. Véase la
[reproducción y procedencia](../clusters/README.md).

## Seis líneas de trabajo

| Línea | Procedencia | Integración |
|---|---|---|
| Asociaciones | PR #23 | Matriz/inspector y exportación; 66 pares archivados, denominador visible. |
| Auditoría de diseño | PR #24 | Evidencia y QA vinculadas a V4 y HF v01, no se reescribe la evaluación histórica. |
| Núcleo ADL | PR #25 | Renderizador, validación, fixtures sintéticos de movilidad y comercio, tablas, exportación e inspector. |
| Atlas | PR #26 | 403 IDs estables, selección persistente compartida, CSV y enlaces desde asociaciones. |
| PCA | PR #27 | Laboratorio PLAN_ONLY; sin scores, varianza, biplot ni cifras de PR #20. |
| Agrupamiento | Adaptador provisional | No se localizó el sexto PR independiente al corte; vista derivada de asignaciones O1. No equivale a incorporar o aprobar ese trabajo. |

Los cinco PR fuente estaban abiertos, cuatro en borrador. Se usan sus archivos
comprobables y no se presume aprobación por su existencia. La fusión técnica de #28 fue solicitada por JC; no fusionar los PR fuente por separado. Consultar [cierre y procedencia de los trabajos paralelos](HANDOFF_VISUALIZATION.md). Se conservan los recursos históricos de V4 y los
checkpoints v01; la auditoría continúa referida a esas versiones. El adaptador
provisional se puede reemplazar por el sexto trabajo tras cotejar datos,
contratos, trazabilidad y gates.

## Lectura científica y decisiones

- [Guía V5](../../../research_guide.html): contexto histórico primero, resumen
  y cinco figuras principales; fichas canónicas, detalles y límites después.
- [Asociaciones](../associations/index.html): cabaña–invierno 28 vs 11.96
  esperadas en 381; lift 2.34 y su intervalo archivado. Lago–río 3 vs 42.64
  esperadas bajo independencia global; no traslado automático del control
  intratemporada de otro par.
- [Agrupamiento](cluster_review.html): k=4 con tamaños 236, 106, 36 y 3;
  perfiles de 12 familias, coasignaciones sin alinear etiquetas y representantes
  del atlas. Tres registros de 67 ceros son una advertencia de medición, no
  tres cuadros vacíos. Las coasignaciones son descriptivas, no porcentajes
  de reasignación alineada ni nueva inferencia.
- [Atlas](../atlas/index.html): 381 GUEST=0, 22 GUEST=1; no inferir autoría
  individual por el flag. Sin imágenes ni PCA inventado.
- [PCA](../pca/index.html): método planificado, no resultados.
- [HF-00 v02](../../../human_feedback/HF-00/v02/report.html),
  [HF-01 v02](../../../human_feedback/HF-01/v02/report.html),
  [HF-02 v02](../../../human_feedback/HF-02/v02/report.html): resumen ejecutivo,
  delta desde v01, trazabilidad, preguntas y decisión nula. HF-02 mantiene
  visible solo para revisión el O2 histórico retenido; el control de métrica,
  retirada de árbol y LOSO no son pruebas equivalentes ni validación de estilos.
- Resultado secuencial conservado como nulo, no como descubrimiento positivo.

## Reproducibilidad y QA

Desde la carpeta del episodio:

```sh
python research/visualization/associations/build.py
python research/visualization/atlas/build.py
python research/render_guide.py
python research/visualization/integration/test_integration.py
node research/qa_guide.cjs
node --test research/visualization/integration/test_configs.cjs
python research/visualization/integration/browser_qa.py --chromium /ruta/a/chromium
```

Los derivados registran SHA-256 de su fuente y del código; `research/guide_build.json`
incluye los insumos y salidas de la guía, el panel de agrupamiento y HF v02.
`report_views.py` genera tablas estáticas exactas y el payload; el único
renderizador interactivo de estas figuras es `adl-visual.js`. Los HTML
autocontenidos incluyen una copia generada del recurso, no otra implementación.
Las vistas especializadas de asociaciones/atlas conservan su interacción
específica y comparten CSV/selección cuando corresponde.

QA: 98 pruebas Python aprobadas (19 núcleo, 7 asociaciones, 8 atlas, 13 PCA, 4 auditoría, 42 episodio, 5 integración); una prueba PCA de navegador omitida. 23 tests Node (18 núcleo, 3 atlas, 2 integración) y dos harnesses JS (asociaciones/PCA) aprobados. Siete manifiestos y tres HF v02 validados en modo draft. QA estático de guía: 14 fichas en la revisión del 28-11; el 29-11 se amplía a 17, con 5 figuras archivadas sin cambios..
Se comprobó una representación de lectura estática con LibreOffice (PDF de
control interno) de guía, tres checkpoints y revisión de agrupamiento.
Esto **no** sustituye Chromium, móvil, foco/teclado real, SVG interactivo,
descarga o comprobación de desbordamiento. El entorno no dispone de un binario
Chromium funcional; los flags de QA real quedan falsos. Véase también el QA
de cada módulo. No afirmar listo para publicación.

## Lector y decisiones pendientes

El lector existente **Bob Ross · Informes científicos**, v3, permanece intacto.
No crear un lector alternativo ni cambiar permisos. Tras revisar este PR,
incorporar el sexto trabajo si está disponible, obtener decisión explícita
de HF-02 sobre profundización de BR-09/PCA, ejecutar QA real en navegador y
autorizar la actualización del lector. Empaquetar ese commit exacto y sus
rutas relativas (guía, módulos, checkpoints, archivos de evidencia), verificar
el lector existente en escritorio/móvil/teclado y mantener sus restricciones
de acceso. El CSV CC BY 4.0 no resuelve derechos de imágenes, paletas ni video.
Fase 1 PENDING; O2 WITHHELD_PENDING_HF02; O3 y audiovisual no activados.

## Auditoría posterior a #29 (29-11-2026)

[Informe de QA integrado](qa/report.html) · [evidencias y reproducción](qa/README.md) · [HF-02 v03](../../../human_feedback/HF-02/v03/report.html). Se corrige la referencia histórica V4 sin cambiar los archivos ya publicados. Los gates y el lector siguen intactos; no se certifica QA interactiva hasta observar la ejecución real.
