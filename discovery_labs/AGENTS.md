# AI Discovery Labs — instrucciones de alcance local

Estas instrucciones aplican exclusivamente a investigaciones y entregables científicos bajo `discovery_labs/` en este repositorio. Leer también el `AGENTS.md` específico del episodio y sus protocolos vigentes.

- Para diseñar preguntas, consultar [Question Forge](shared/skills/question-forge/SKILL.md).
- **Durante cada investigación**, antes de explorar, producir o auditar gráficas de resultados, sensibilidad, PCA, agrupamientos o informes HTML/Human Feedback, cargar [Scientific Visual Storytelling](shared/skills/scientific-visual-storytelling/SKILL.md). Aplicar sus criterios al análisis exploratorio, no únicamente a la entrega final; para tareas de planeación, diseñar figuras sin fingir resultados.
- Para un nuevo episodio o módulo visual, aplicar el [contrato de diseño reutilizable](shared/templates/VISUAL_DESIGN_TEMPLATE.md); preservar el banco canónico y separar cálculo, módulo y presentación. No imponer métodos de un episodio a otro.
- Antes de seleccionar la trama, escribir o revisar locución, consultar el [índice de ejemplos de JC](shared/editorial/README.md). Distinguir citas, preferencias y reconstrucciones. Registrar referencias y orden real de aplicación en la bitácora de la prueba. En pruebas ciegas, reservar la clave hasta después de la valoración.
- Para escribir, potenciar o revisar el guion hablado de un episodio (T19 y siguientes), cargar además la skill general [guion](../.claude/skills/guion/SKILL.md), instalación compatible de la [fuente canónica de guion](packages/guion/skill/SKILL.md) en este repositorio (A4, #108); no editar la copia a mano. Las skills de video de `shared/skills/` (apertura, desenlace, retención, ojos frescos, primer espectador, lenguaje de los datos), los gates y las aprobaciones del episodio mandan sobre ella. Aporta `guion.py revisar` (reglas fijas, sin red ni modelos) y `importar`/`exportar` al mismo contrato T13 que el exportador T10, que sigue siendo el camino oficial para un guion STORY_APPROVED. No redactar el guion formal antes de la aprobación científica.
- Para preparar una revisión privada de Bob Ross, ejecutar desde la raíz `python discovery_labs/packages/guion/preparar.py borrador.md intento.json` (ruta de traza nueva). El coordinador consulta automáticamente los originales verificados del índice de JC y conserva la traza; si falta el índice, detenerse. No usar la CLI genérica como sustituto del pedido instrumentado. Reservar `--control` para comparaciones explícitas y no entregar referencias de JC, trazas ni clave al lector ciego (P06). La consulta no acredita aplicación creativa ni aprobación científica.
- Al juntar multimedia para un episodio, aplicar [obtención de multimedia](shared/multimedia/OBTENCION.md): si el original no se puede usar, buscar alternativas (recreación con IA muy parecida, fan art con licencia, otras opciones) rotuladas como tales y nunca como evidencia.
- Usar las rutas y contratos compartidos ya existentes. No introducir dependencias globales ni cambiar fuentes, datos, estados de aprobación o infraestructura sin autorización. No promover O2/O3 ni iniciar audiovisual saltando gates del episodio.

Para nuevos guiones, hooks, estructuras y revisiones aplica [hilo](packages/guion/skill/references/hilo.md).
Al redactar por partes usa `estilo: partes` en la entrada y el conflicto de la apertura. Antes del desarrollo,
conserva el plan privado, marca `hilo: 1` y ejecuta `revisar guion.md --hilo plan.json` además de las auditorías vigentes.
Respeta el modo de corrección por defecto en texto del autor. No añadas metadatos a originales aprobados.

## Guiones y entregables

Un paso no está terminado hasta que su resultado está en el repositorio, en la carpeta del episodio o del paquete. Aplica a guiones completos (también borradores), planes, informes y el borrador de voz sintética que JC pida. Junto a cada archivo generado va la receta para rehacerlo. No dejar la única copia en un chat, un documento externo o el espacio de trabajo de una IA.

Si un modelo sencillo va a escribir, usa [fichas por escena](packages/guion/FICHAS.md): el hilo y los datos se deciden antes, y él redacta una escena cada vez.

Cada guion lleva un `cadena.json` con lo que entró y salió en cada paso. Sigue el [ejemplo de Bob Ross](episodes/bob-ross/storytelling/fec01/RECETA.md). Al cambiar un entregable registrado, repite los pasos que dependen de él y regístralo con `packages/guion/cadena.py CADENA.json --sellar "motivo"`.

Fuera de Git siguen: audio o video con la voz o la cara de JC, material de terceros sin permiso, modelos pesados, secretos y datos personales. El repositorio es público.

## Orientación para la metodología experimental

Al retomar Skills & Methodology o si no está claro qué módulo corresponde, leer [orientación de agentes](shared/methodology/router/SKILL.md). Desde la raíz, consultar por ejemplo `node discovery_labs/shared/methodology/router/index.cjs P02`. La salida propone lecturas y pruebas. Ninguna ruta autoriza acciones ni reemplaza guías, gates o decisiones del episodio.
