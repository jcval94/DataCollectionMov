# Bob Ross · plan del piloto de doce minutos

**Revisión de coordinación · 22 de diciembre de 2026 (CDMX)**. Ventanas objetivo sujetas a revisión humana, disponibilidad de agentes y grabación. Las fechas son planificación, no ejecuciones confirmadas.

## Punto de partida

La segunda ronda y sus votos están fusionados. Se conservan [las escenas y decisiones](../episodes/bob-ross/storytelling/APRENDIZAJE_03_MONTAJE_R02.md), [el lenguaje](../episodes/bob-ross/storytelling/APRENDIZAJE_01_LENGUAJE.md) y el [registro de votos](../episodes/bob-ross/storytelling/votos_r02.json). El voto editorial no sustituye la aprobación científica, del guion ni de medios.

| Pregunta | Nota de JC | Uso recomendado |
|---|---:|---|
| ¿Quién encendió la fogata en un mundo donde casi nunca vemos a nadie? | 5/5 | Intriga y primera respuesta; contrastar Campfire y Morning Walk. |
| Si Bob Ross nos hubiera regalado una temporada más, ¿qué habría pintado en sus 13 lienzos? | 4.8/5 | Meta narrativa hipotética; validar retrospectivamente. |
| ¿Qué hay al otro extremo del universo de Bob Ross? | 4.5/5 | Núcleo matemático: direcciones, proyección, PCA. |
| Si borramos el nombre de Bob Ross, ¿podrías reconocerlo por una sola frase? | 4.6/5 | Lenguaje del narrador y juego breve, sin inferir reconocimiento probado. |
| Máquina del tiempo y nacimiento de montaña | 4.5/5 cada una | Recursos breves, experimentos independientes reservados. |

Las otras preguntas mantienen sus notas y se conservan para futuros episodios. La propuesta del lago quedó descartada por interés. No iniciar rondas nuevas. Referencia de duración: 12 min, 11–13 aceptable, 8–15 como rango de formato, 1 350–1 450 palabras de ensayo y un minuto de margen. Ajustar según ritmo de voz y demostraciones, evitando acumular preguntas. Los ocho bloques de 720 s del montaje R02 siguen como propuesta, no como contrato de guion.

## Plan de trabajo y entregables

| Orden | PR | Agente y nivel | Prioridad | Ventana objetivo CDMX | Esfuerzo | Entrega / requisito |
|---|---|---|---|---|---:|---|
| 1 | [T23 · #79](https://github.com/jcval94/DataCollectionMov/pull/79) | Jake · 6.2 Instant · medio/alto | P0 | 22–23 dic | 3–5 h | Pistas verificadas, protocolo preespecificado, decisión científica concreta. Activo sin nuevos O2/O3. |
| 1 paralelo | [T24 · #24](https://github.com/jcval94/harness-video/pull/24) | Claude · Opus 5.5 · alto | P1 | 22–23 dic | 3–5 h | Prueba sintética de edición a escala 720 s y perfil de rendimiento. Independiente de guion. |
| 1 paralelo | [T20 · #133](https://github.com/jcval94/AI-News-Daily/pull/133), preflight | Astra · alto | P1 | 22–23 dic | 1–2 h (de 4–8) | Preflight [completado en #133](https://github.com/jcval94/AI-News-Daily/blob/video-plan/t20-astra/docs/video-plan/T20-ROSS-PREFLIGHT.md) (ocho bloques planificados; sin recursos descargados). |
| 2 | [T25 · #80](https://github.com/jcval94/DataCollectionMov/pull/80) | Astra · alto/muy alto | P0 | 23–24 dic | 4–7 h | Preparar harness científico y pruebas sintéticas ya. Ejecutar nuevos modelos solo con alcance autorizado tras T23. Evidencia y decisiones para revisión científica. |
| 3 | [T19 · #71](https://github.com/jcval94/DataCollectionMov/pull/71) | Jake · 6.2 Instant · alto | P2 | 24–26 dic | 4–7 h | Guion y export T10, revisión E2/E3, objetivo 12 min. Requiere guía aprobada con revisión identificada. |
| 4 | [T20 · #133](https://github.com/jcval94/AI-News-Daily/pull/133), paquete final | Astra · alto | P2 | 26–27 dic | resto de 4–8 h | Paquete T13/T12 portable con recursos autorizados, ligado a guion STORY_APPROVED. |
| 5 | [T21 · #21](https://github.com/jcval94/harness-video/pull/21), ejecución local | Claude + JC · alto si hay defecto | P2 | 27–29 dic | 1–3 h de operación estimada | Runner ya fusionado. Ejecutar con locución local y permiso de JC, QA T16. Si hay defecto nuevo, acotarlo en PR separado justificado. |
| 6 | [T22 · #22](https://github.com/jcval94/harness-video/pull/22) | Astra · alto | P2 | 29–30 dic | 2–4 h | Métricas de calidad, costo y revisión del primer corte real. |

19 de las 22 tareas originales fusionadas; tres originales aún en borrador, más T23–T25. T21 es una capacidad implementada, no un montaje real completado. T24 es una prueba de escala, no sustituye el piloto ni obliga a repetir T17. Las ventanas no comprometen a JC en fechas festivas; se desplazan por dependencias. El objetivo de tener corte revisable antes de enero es orientativo, no autorización de publicación.

## Contratos

- T23 → T25: evidencia localizada de las dos pinturas y etiqueta PERSON, fuentes/limitaciones, diseño temporal (motivos, universo, invitados, referencia y criterio; 31 reservada); PCA con procedencia y piezas faltantes.
- T25 → T19: resultados reproducibles, hipótesis y límites, gráficos verificables, guía exacta revisada. Si pronóstico falla, no ocultarlo; se propone temporada curatorial. Si PCA real sigue provisional, conservar el diálogo didáctico. T19 usa las skills existentes y el catálogo; adaptar revisión E2/E3 a guion de 12 min.
- T19 → T20: locución, escenas con tiempos aproximados, IDs de afirmaciones, fuentes, intención visual y requisitos T13; STORY_APPROVED separado de merge.
- T20 + autorización local → T21: paquete versionado con activos, licencias, créditos y hashes, sustituciones justificadas. Grabación se queda en equipo de JC. Cero servicios de pago en edición.
- T21 → T22: informe anonimizado, QA independiente, intervención humana y mediciones de costo/tiempo. La prueba sintética no demuestra calidad real.

## Instrucciones por nueva conversación

Una sola tarea activa por agente. Abrir el PR de la fila actual y leer su ficha. Respetar ramas ajenas. Implementar y registrar pruebas en ese PR, no fusionar. Si la dependencia está pendiente, avanzar solo en lo independiente especificado. Escalar razonamiento únicamente por una dificultad concreta. No reabrir las rondas ni mezclar la transferencia de Independencia (#77) con el episodio. Registrar costos y tiempos reales. No hay envío automático de prompts a los agentes externos; JC los inicia en sus respectivas conversaciones.

[Índice DataCollectionMov #65](https://github.com/jcval94/DataCollectionMov/issues/65) · [harness-video #12](https://github.com/jcval94/harness-video/issues/12) · [AI-News-Daily #130](https://github.com/jcval94/AI-News-Daily/issues/130).
