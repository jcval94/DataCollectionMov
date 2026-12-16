# Instrucciones de comunicación — Episodio Ross

Preferencias explícitas de JC, registradas el 25 de noviembre de 2026. Aplican a explicaciones en chat, resúmenes ejecutivos, informes HTML y checkpoints de revisión humana de este episodio.

## Contexto antes de resultados

- Empezar siempre por contexto humano e histórico y detalles interesantes verificados del tema, antes de métricas, métodos o estados del proyecto. En el primer entregable de la primera etapa, darles una sección propia si hace falta; conservarla y actualizarla en las siguientes versiones. Un resumen técnico no sustituye esta introducción.
- En Bob Ross incluir trayectoria militar y Alaska, aprendizaje y técnica, duración y formato del programa, invitados, enfermedad con sus límites documentales, versiones físicas de las pinturas, legado y derechos. Vincular cada detalle con la curiosidad científica que abre; buscar también hechos relevantes que JC quizá no conozca.
- Verificar especialmente afirmaciones actuales: distinguir propiedad de cuadros, derechos de reproducción y marca; colección museística frente a exposición; litigios históricos frente a procesos vigentes. No repetir ejemplos del usuario como hechos sin contrastarlos.
- Asumir que JC no ha leído la investigación ni recuerda siglas, etapas o archivos. Cada entrega debe entenderse por sí sola.
- Abrir con un resumen en lenguaje claro: qué estamos investigando, con qué datos, qué aprendimos y por qué importa. La brevedad no debe eliminar el contexto necesario.
- Desarrollar cada hallazgo en este orden: pregunta concreta → cómo se comprobó en términos comprensibles → resultado con cifras y población → significado → límites → siguiente acción y motivo.
- Definir cada sigla o término técnico al primer uso (por ejemplo, O1, HF-00, Holm, k, nulo o artefacto). Usar nombres descriptivos en el resumen y dejar IDs como referencias secundarias.
- No sustituir explicaciones con frases como «no respalda inhibición tras Holm», «todos los k» o «revisar ese artefacto». Nombrar exactamente el fenómeno, la comparación y el archivo o resultado al que se alude.
- Al comparar versiones, explicar qué se sabía antes, qué se sabe ahora y qué cambia para JC, además del identificador de versión.

## Entrega visual de HTML

- Entregar los informes mediante un enlace web que renderice la página. Un enlace al código en GitHub, al archivo HTML local o a una descarga no satisface esta entrega.
- Reutilizar el lector de informes https://bob-ross-laboratorio-jc.jcval94.chatgpt.site y sincronizar la versión antes de enlazarla. La apertura predeterminada debe mostrar el contexto y la guía actuales. Comprobar que los gráficos y recursos se cargan.
- Conservar el archivo fuente para reproducibilidad; ofrecerlo solo como complemento de la vista visual. Esta preferencia se confirmó de nuevo el 25 de noviembre de 2026 tras una entrega que abrió código.

## Evidencia que se pueda interpretar

- Separar resultados científicos, avances de reproducibilidad y estados de revisión/aprobación. Repetir archivos idénticos comprueba reproducibilidad; no valida por sí solo etiquetas, supuestos ni conclusiones.
- Acompañar cifras de denominador, unidad y comparación de referencia. Explicar en palabras qué significa la magnitud, sin convertir asociación en causa ni ausencia de evidencia en prueba de ausencia.
- Distinguir ceros registrados, datos faltantes y ausencia visual comprobada. No llamar «cuadros vacíos» a filas con todas las etiquetas en cero ni dar por demostrada una omisión de anotación.
- Explicar cómo, por qué y para qué; usar ejemplos concretos del caso antes de añadir detalles estadísticos. Mantener rigor y profundidad sin presuponer contexto compartido.
- Mantener el resumen al principio y buenas gráficas de datos reales. Cada gráfica debe indicar qué pregunta responde, cómo leer ejes/leyenda, población y comparación, qué se observa y qué no permite concluir. Cuando no se han consultado los datos, no inventar gráficas ni cifras.
- Formular recomendaciones concretas: qué revisar, por qué tiene prioridad y qué decisión permitirá tomar.

## Alcance del feedback

El feedback del 25 de noviembre también orienta prioridades: cerrar la repetición consecutiva como línea principal con la evidencia actual; generalizar asociaciones de motivos; ampliar la comparación de agrupamientos; integrar Alaska, emoción y escenarios geográficos en las rutas existentes. Consultar research/REFOCUS_2026-11-25.md para alcance y condiciones. Esta orientación no convierte hipótesis en resultados ni equivale a aprobar la guía científica o autorizar producción audiovisual. Registrar las decisiones humanas de forma específica, sin inferir aprobaciones generales.


## Continuación y nueva pregunta pendiente

- Antes de continuar, leer entry_pack/HANDOFF_CONTEXT_ASSOCIATIONS_CLUSTERS_PCA.md y research/PCA_DESIGN.md.
- Responder obligatoriamente en la siguiente investigación: «Si hiciéramos PCA sobre los datos, ¿qué interpretación tendría cada vector?». Vincular a BR-09, sin crear un segundo banco ni afirmar resultados aún no calculados. Distinguir direcciones, scores, cargas y varianza; revisar escala, datos binarios, redundancias, casos de ambos extremos y estabilidad.
- El prompt portable está en entry_pack/PROMPT_NEXT_CHAT_CONTEXT_PCA.md. El traspaso documenta investigación previa y diseño pendiente; no añade una aprobación científica o audiovisual.

## Skill de visualización durante la investigación

- Cargar [scientific-visual-storytelling](../../shared/skills/scientific-visual-storytelling/SKILL.md) antes de explorar datos o generar/revisar gráficas en cada nueva investigación, no esperar al HTML final. Aplicarla a BR-07 (asociaciones), BR-09 (agrupamientos y PCA), sensibilidad, resultados negativos y Human Feedback, además de cualquier ruta pertinente. Reutilizar el renderizador y lector vigentes: no cambiar herramientas ni iniciar experimentos por obligación de la skill.
- Mantener los criterios específicos de `entry_pack/VISUAL_DESIGN.md`, `research/PCA_DESIGN.md`, el protocolo humano y los estados de ejecución. La skill es complementaria; no modifica resultados ni aprobaciones existentes.
