# AI Discovery Labs · Bob Ross — índice de Human Feedback

> **Estado de integración del 28 de noviembre de 2026:** HF-00/HF-01 preparados retrospectivamente y HF-02 para revisión actual, todos **DRAFT / decisión PENDING**. HF-03/HF-04: **NO ejecutados**. No se infiere aprobación humana ni `RESEARCH_APPROVED:<commit>`.

El protocolo se fusionó en PR #17 mientras la investigación ya se ejecutaba con la base anterior. [Transición documentada](../research/PROTOCOL_TRANSITION.md). Los cálculos O2 previos se conservan; su promoción editorial está retenida hasta HF-02. Las versiones se prepararon con evidencia real y siguen DRAFT por QA visual pendiente.

**Protocolo obligatorio:** [HUMAN_FEEDBACK_CHECKPOINTS.md](../entry_pack/HUMAN_FEEDBACK_CHECKPOINTS.md). Plantillas compartidas: `discovery_labs/shared/templates/HUMAN_FEEDBACK_CHECKPOINT_TEMPLATE.md`, `HUMAN_FEEDBACK_REPORT_TEMPLATE.html` y `HUMAN_FEEDBACK_CHECKPOINT_SCHEMA.json`.

| ID | Disparador de publicación del primer reporte | Informe más reciente | Estado humano |
|---|---|---|---|
| **HF-00 — Brújula** | Auditoría y conciliación ya ejecutadas; paquete retrospectivo | [v02 · revisión](HF-00/v02/report.html) · [v01 · archivo](HF-00/v01/report.html) | `PENDING` |
| **HF-01 — Descubrimientos O1** | Tres O1 y replicación; paquete retrospectivo | [v02 · revisión](HF-01/v02/report.html) · [v01 · archivo](HF-01/v01/report.html) | `PENDING` |
| **HF-02 — Priorización O2** | DR-05a y controles previos; revisión humana actual | [v03 · revisión](HF-02/v03/report.html) · [v02 · archivo](HF-02/v02/report.html) · [v01 · archivo](HF-02/v01/report.html) | `PENDING` |
| **HF-03 — Robustez** | O2/O3 pertinentes + DR-04 con controles adversariales | Aún no existe | `NOT_STARTED` |
| **HF-04 — Aprobación F1** | DR-05b, HTML científico + pruebas y QA | Aún no existe | `NOT_STARTED` |

**Quality gate obligatorio para publicación:** `python discovery_labs/shared/validators/validate_human_feedback.py --checkpoint discovery_labs/episodes/bob-ross/human_feedback/HF-XX/vNN --ready`. Solo aplicable **cuando exista un informe real**. La validación estructural complementa —no reemplaza— la revisión de métodos, resultados y derechos. El primer reporte HF-00 sigue pendiente de auditar el dataset.

### Revisión visual v02 (DRAFT / PENDING)

No se modificaron los reportes v01 ni se abrió otro checkpoint. V02 contiene:
- HF-00: prevalencias n/N por autoría y cobertura de registros, no confirmación.
- HF-01: observado/esperado, intervalo existente, artefacto de tres registros de ceros y resultado nulo.
- HF-02: comparación de perturbaciones históricas, claramente retenidas. No se autoriza PCA ni otra O2/O3.

[Guía V5](../research_guide.html) · [Auditoría V4/v01](../research/visualization/hf-audit/README.md) · [integración](../research/visualization/integration/README.md). Los originales de HF-00/01/02 en main se conservan. QA completa de navegador y decisión humana siguen pendientes. No crear HF-03/HF-04 hasta sus disparadores.

### Qué debe ocurrir con cada publicación

Crear carpeta **nueva** `HF-XX/v01/` (o `v02` para una revisión), con:
- `report.html`: **Resumen ejecutivo en primera pantalla**, antes de gráficas; «qué aprendimos», «qué cambió», sorpresa validada o negativa explícita, sugerencia y limitación.
- `feedback.md`: hasta tres preguntas para la persona, recomendación y su respuesta **si la proporciona**.
- `checkpoint.json`: evidencia, estado y decisión según schema; `PENDING` por defecto.
- `charts/` y `data/`: figuras y derivados originales con fuente, muestra, denominador, incertidumbre, código y derechos.
- Actualizar este índice con enlace a la **última versión**, versión previa, cambios principales y decisión registrada, sin eliminar reportes anteriores.

**No publicar gráficas ficticias** ni «insights» imaginados. HF-00 puede enseñar gráficas de cobertura y calidad si sus conteos se comprobaron; HF-01…HF-04 necesitarán resultados científicos reales para visualizaciones de descubrimiento.

### HF-02 v03 (29-11-2026)

[Revisión v03](HF-02/v03/report.html) y [QA #28–29](../research/visualization/integration/qa/report.html). Incluye complemento O1 reconstruido, controles históricos retenidos y tres decisiones separadas. V01/v02 y registro científico intactos. DRAFT / PENDING para activación científica. **Decisiones de JC registradas:** [acta v03](HF-02/decisions/v03-2026-11-29.md). Prioridad y búsqueda documental aprobadas; sincronización condicional a QA de versión exacta. El paquete v03 permanece intacto; no activar O2/O3 automáticamente. [Auditoría documental y de representación](../research/experiments/br09/annotation_audit/README.md) · [informe visual](../research/experiments/br09/annotation_audit/report.html).
