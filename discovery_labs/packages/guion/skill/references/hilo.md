# Del gancho al desenlace

**Antes de intervenir, identifica el encargo.** En un borrador de JC, por defecto haz **corrección** de ortografía, claridad, errores materiales y marcadores sustentados. Conserva estructura, referencias, exageraciones intencionales y chistes. En **mejora editorial**, propone también cambios de gancho, ritmo y puentes con línea y motivo. Separa los cambios grandes. **Reescritura** solo con autorización expresa. En un aprobado, entrega observaciones aparte. Jamás inventes una experiencia ni conviertas un chiste en una explicación. Ante un error material, marca el riesgo y ofrece una alternativa en el mismo registro.

## Orden de trabajo

Retoma el último paso documentado. Conserva en la bitácora la revisión de insumos, IDs consultados, orden realmente aplicado, decisiones y frases donde se pierde interés. Nunca deduzcas permiso de producción de un voto.

1. Reúne investigación y respuestas. Revisa población, evidencia, anomalías, negativos y límites. Aplica lenguaje de los datos y primer espectador. Propón cinco preguntas humanas y espera que JC elija una o dos, o descarte todas.
2. Para cada finalista, cinco ganchos con mecanismos distintos del [catálogo](aperturas.md). Misma duración objetivo, voz y tema. Entrega únicamente la lectura numerada. Espera valoración de 1 a 5. Conserva el motivo literal si lo hay y los descartes en la bitácora de la ronda. Solo ejemplos autorizados al índice positivo.
3. Propón tres arquitecturas que cambien el recorrido, por ejemplo seguir una pista, enfrentar hipótesis o reconstruir desde una excepción. Explica qué revelaría antes cada una. Espera elección de JC. Tras E2 usa capítulos y partes, conserva dependencias, mapa y relojes.
4. **Antes del desarrollo**, diseña juntos primera y última frase narrativa, primera y última imagen, pregunta central, respuesta, sentido inicial y sentido final. Construye el mapa de conflictos y preguntas. Comprueba los permisos científicos antes del guion completo.
5. Escribe por escenas. Audita narrativa y ciencia por separado. En borrador de JC usa el modo acordado. Revisa con retención y ojos frescos sin darles la solución. Tras aprobación editorial pasa el plan visual y los cambios de escena a multimedia y montaje, respetando los demás permisos.

## Qué aprende el generador

Entra en una situación específica sin saludos, currículum, definiciones ni jerga. Una imagen, una anomalía o una creencia pueden bastar. Deja que el oyente formule qué falta y por qué importa. Guarda la respuesta mientras mantienes las precisiones que cambiarían la verdad del relato. Lleva detalles secundarios a notas. En español de México léelo en voz alta. Usa ironía o humor si cambian la expectativa. Si el chiste cuenta la solución, muévelo.

El primer gancho actúa desde la primera frase. Prueba en frío qué se entiende a los 25 s y si se reconoce la promesa del título en 30 s. Una introducción completa de investigación larga por partes puede necesitar 60–80 s. Otras piezas largas conservan 60 s como referencia. Short conserva su gancho de 2–3 s e intro de curso su propio formato. Ningún reloj acredita interés.

- [R2-03 y R2-04 del #126](https://github.com/jcval94/DataCollectionMov/blob/2eea5c89bc2e76d25b22ba4799fc086992259803/discovery_labs/shared/editorial/README.md) son propuestas de IA valoradas por JC. Consulta allí textos y comentarios íntegros. **5/5** por querer saber qué ocurrió entre dos fechas. Prueba reservar el acontecimiento y exponer la pregunta humana. **4/5** por provocar desacuerdo. Invita a tomar postura antes de mostrar pruebas. Son interpretaciones para generar variantes, sin convertirlas en hechos, reglas universales ni estimaciones de audiencia.
- En [#127, texto de JC](https://github.com/jcval94/DataCollectionMov/blob/72ad434b96f0976062ccdda3f5ab444f3d9bb7db/discovery_labs/episodes/bob-ross/storytelling/antefuturo/guion.md), observa el discurso solemne cortado por Peapod, la ambición de predecir la creatividad y el regreso de los cinco años a través de los caminantes. Lectura editorial propia. No trasplantes anécdotas. La formulación sobre 2024 del guion difiere de R2-03.
- JC-001 y JC-002 conservan la voz directa en el índice local. Mantén su texto. En la adaptación de JC-002 pregunta qué cuadro **salió primero en televisión**. Trata JC-003/004 como atribuciones pendientes de cotejo. [Futuro en Construcción](https://github.com/jcval94/ytb_history/tree/main/docs/editorial/fec) es referencia externa de estructura. Contrasta transcripciones con los segmentos.

## Construcción y prueba de cada puente

Contexto directo → conflicto → contexto ampliado que ahora interesa → nuevo conflicto o consecuencia. Repite cuando cambie la apuesta. Para cada par de pasos guarda la oración completa «resultado PERO acción.» o «resultado POR LO TANTO acción.». PERO rompe una expectativa o revela un obstáculo. POR LO TANTO motiva una decisión o conclusión. En voz, usa el equivalente natural. Explica la respuesta parcial, lo que todavía falta, qué perderíamos al detenernos y el cambio de plano, ambiente, ritmo o título.

Prueba «Y ENTONCES». Si solo hay cronología, vuelve al pendiente y al resultado que motivó avanzar. Recupera el conflicto real, explica el costo de no seguir y reescribe. Si no existe, reordena, mueve al bonus o corta. Intercambia capítulos y escribe qué se rompe. Si son paralelos, documenta bifurcación y reencuentro. Un montaje, demostración, lista o descripción puede tener una función sin ser un paso. No inventes motivaciones. Una dependencia de la narración no prueba causalidad científica.

## Plan privado y límites de las pruebas

Usa el objeto de `ejemplos/youtube/hilo.json` del paquete como campo `hilo` de plan.json o archivo independiente para `revisar --hilo`. En guiones nuevos de investigación marca `hilo: 1` en el encabezado. No agregues el expediente al T13 ni al lector. Guarda en Git los insumos autorizados.

- hook y cierre comparten primera frase. El último enunciado narrativo precede al CTA literal, créditos, patrocinio y bonus. Recupera una pregunta, objeto, imagen o emoción con un significado que antes era inaccesible. La repetición sola no alcanza.
- unidades sigue todos los IDs salvo rótulos, en orden. Cada acontecimiento es un paso. Justifica las excepciones en funcion y marca extra solo después del desenlace. En la unidad con gráfico escribe grafica con el ID de una pregunta ya abierta.
- transiciones cubre cada par de pasos consecutivos. Usa PERO o POR_LO_TANTO internamente, con espacios en literal. Escribe resultado y accion como cláusulas sin punto final. solo_editorial exige booleano. Solo el enlace editorial admite evidencia vacía. Revisa la fuente de cada ID en Afirmaciones.
- preguntas conserva ID, escena de apertura y de resolución, incógnita, información faltante, parciales con escena y respuesta, recompensa, emoción, evidencia y estado. La principal abre con el gancho y su respuesta coincide con pago y con la respuesta del cierre. Una abierta se paga explicando el límite en el cierre con justificacion. Marca ese momento con paga. Respeta abre y paga del guion. Una respuesta puede abrir otra investigación.
- Comprueba si un resultado adverso merece más tiempo, si cada gráfica llega después de su pregunta y si un capítulo existe solo para lucir un algoritmo. Usa curva y los avisos de 60–90 s para revisar reactivaciones según el ritmo. Pregunta al lector qué espera, cuándo lo adivinó, qué conexión sintió artificial y qué entendió al final. Registra por separado intriga, naturalidad, conflicto, necesidad, voz, revelación y transformación. Un GO técnico deja toda esa lectura pendiente.
