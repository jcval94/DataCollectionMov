# AI Discovery Labs — instrucciones de alcance local

Estas instrucciones aplican exclusivamente a investigaciones y entregables científicos bajo `discovery_labs/` en este repositorio. Leer también el `AGENTS.md` específico del episodio y sus protocolos vigentes.

- Para diseñar preguntas, consultar [Question Forge](shared/skills/question-forge/SKILL.md).
- **Durante cada investigación**, antes de explorar, producir o auditar gráficas de resultados, sensibilidad, PCA, agrupamientos o informes HTML/Human Feedback, cargar [Scientific Visual Storytelling](shared/skills/scientific-visual-storytelling/SKILL.md). Aplicar sus criterios al análisis exploratorio, no únicamente a la entrega final; para tareas de planeación, diseñar figuras sin fingir resultados.
- Para un nuevo episodio o módulo visual, aplicar el [contrato de diseño reutilizable](shared/templates/VISUAL_DESIGN_TEMPLATE.md); preservar el banco canónico y separar cálculo, módulo y presentación. No imponer métodos de un episodio a otro.
- Para escribir, potenciar o revisar el guion hablado de un episodio (T19 y siguientes), cargar además la skill general [guion](../.claude/skills/guion/SKILL.md), copia fijada desde jcval94/harness-video. Las skills de video de `shared/skills/` (apertura, desenlace, retención, ojos frescos, primer espectador, lenguaje de los datos), los gates y las aprobaciones del episodio mandan sobre ella. Aporta `guion.py revisar` (reglas fijas, sin red ni modelos) y `importar`/`exportar` al mismo contrato T13 que el exportador T10, que sigue siendo el camino oficial para un guion STORY_APPROVED. No redactar el guion formal antes de la aprobación científica.
- Para ordenar un episodio en capítulos antes de escribir el guion (qué pregunta abre cada capítulo, qué resultado la contesta y qué pregunta deja), cargar [capitulos](shared/methodology/capitulos/SKILL.md). La skill `guion` parte de su mapa para un episodio de datos.
- Usar las rutas y contratos compartidos ya existentes. No introducir dependencias globales ni cambiar fuentes, datos, estados de aprobación o infraestructura sin autorización. No promover O2/O3 ni iniciar audiovisual saltando gates del episodio.

## Orientación para la metodología experimental

Al retomar Skills & Methodology o si no está claro qué módulo corresponde, leer [orientación de agentes](shared/methodology/router/SKILL.md). Desde la raíz, consultar por ejemplo `node discovery_labs/shared/methodology/router/index.cjs P02`. La salida propone lecturas y pruebas. Ninguna ruta autoriza acciones ni reemplaza guías, gates o decisiones del episodio.
