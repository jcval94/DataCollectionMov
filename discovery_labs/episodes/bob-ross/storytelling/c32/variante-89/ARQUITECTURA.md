# Arquitectura por capítulos · Bob Ross · C32 · siete puentes hacia una temporada más · variante exploratoria con #89

**Si Bob Ross nos hubiera regalado una temporada más, ¿podríamos adivinar qué pintaría mirando sus 403 episodios?**

Probar qué ve y qué no ve la tabla de 403 episodios y si anticipa una temporada mejor que copiar el pasado; cuando no alcance, imaginar trece cuadros rotulados como ficción y mostrar al final lo que Ross sí dejó preparado, sin llamarlo acierto.

> Borrador privado. No abre la Fase 2 ni autoriza guion, grabación o publicación. Aprobaciones copiadas de la entrada sin cambios: fase1 PENDING · referencia research/CURRENT_STATUS.md (corte 22 dic 2026, releído el 23 dic en cde111a): Fase 1 no aprobada; HF-02 pendiente; HF-03 y HF-04 sin iniciar · hf02 PENDING · hf04 NOT_STARTED · registro research/execution_registry.json: approval PENDING, audiovisual BLOCKED, O2_future_activation BLOCKED_PENDING_HF02 · audiovisual BLOCKED · guion Sin RESEARCH_APPROVED ni STORY_APPROVED en el repositorio (T19 #71 bloqueado).

## La cadena en un párrafo

Preguntamos: ¿Quién pintó esa fogata y dónde aprendió a pintar así? Encontramos: Bob Ross sirvió 20 años en la Fuerza Aérea y aprendió a pintar destinado en Alaska; pintaba húmedo sobre húmedo, su programa tuvo 403 episodios y un título podía existir en tres lienzos. Por eso preguntamos: ¿Hay alguien más en los otros 402 cuadros? Encontramos: Según la tabla, nadie: la marca de persona aparece en 1 de 403 fichas. Pero en Morning Walk, temporada 17, un reportaje describe dos caminantes y la marca vale 0. Por eso preguntamos: Si el vaquero es único entre 403 cuadros, ¿es la fogata el cuadro más raro? Encontramos: No: no está en ninguna de las 16 listas de los diez más raros. Night Light, con faro, noche y olas, encabeza dos métodos y además un extremo del mapa. Pero entonces preguntamos: ¿Podrías poner en orden la vida de un pintor mirando solo sus paisajes? Encontramos: Ni con una red de nueve capas: Ridge ordena 50.24 % de los pares de temporadas y la red 51.40 % (meta 60 %). El repertorio sí cambia entre temporadas. Pero entonces preguntamos: Si ordenar cuadros sueltos falla, ¿se puede anticipar una temporada entera mejor que copiando el pasado? Encontramos: No lo suficiente: con 20 temporadas ocultas, el modelo de temporada mejora 5.05 % al promedio histórico (meta 10 %) y combinarlo con el de episodio empeora: 0.710 frente a 0.687. Pero entonces preguntamos: Si no podemos anticiparla, ¿podemos imaginar trece cuadros distintos sin fingir que es un pronóstico? Encontramos: Sí, como ficción rotulada: 62 apariciones de 21 motivos en 13 escenas de 3 a 6, con variedad 0.765 frente a 0.739 de la mediana histórica. Pero entonces preguntamos: ¿Y qué dejó Bob Ross preparado de verdad para otra temporada? Encontramos: Siete diseños: en 2024 Nicholas Hankins los volvió a pintar en los episodios 101 a 107 de una continuación de 13; los otros seis son suyos.

## Capítulos

| Tiempo | Capítulo | Pregunta | Lo que encontramos | Cómo pasa al siguiente | Visual | Estado |
|---|---|---|---|---|---|---|
| 00:00–00:45 | Apertura | Imaginar una temporada más de Ross exige confiar en una tabla que vio a una sola persona en 403 cuadros. | En la temporada 3, Bob Ross pinta a un vaquero junto a una fogata. En 2014 Walt Hickey convirtió 403 episodios en una tabla de marcas y puso persona solo en ese cuadro. | Queda sin resolver | Ficha de Campfire con PERSON=1 y FIRE=1; el fotograma solo con minuto y permiso (T23) (por_hacer) | comprobado |
| 00:45–02:25 | 1 · pista · hallazgo · datos | ¿Quién pintó esa fogata y dónde aprendió a pintar así? | Bob Ross sirvió 20 años en la Fuerza Aérea y aprendió a pintar destinado en Alaska; pintaba húmedo sobre húmedo, su programa tuvo 403 episodios y un título podía existir en tres lienzos. *Límite:* Biografía del VA y relato de la empresa; las tres versiones están documentadas para un título, no para los 403, y la tabla describe una imagen por episodio, no cada lienzo. | **Por eso** (inferida): Después de ver quién pintaba y cómo, el espectador busca por su cuenta señales de vida en los demás cuadros. | Atlas local de las 403 fichas: la fila de Campfire entre las demás (Alaska y las tres versiones solo con enlace y permiso) (existe); 4 cambios sugeridos | comprobado |
| 02:25–03:55 | 2 · tropiezo | ¿Hay alguien más en los otros 402 cuadros? | Según la tabla, nadie: la marca de persona aparece en 1 de 403 fichas. Pero en Morning Walk, temporada 17, un reportaje describe dos caminantes y la marca vale 0. *Límite:* Una etiqueta no es un censo: los caminantes están documentados por texto, sin minuto ni fotograma verificado ni permiso de reproducción. | **Por eso** (registrada): Si el vaquero es la única persona, la bitácora del atlas pregunta cuánta de esa sorpresa recupera cada algoritmo. | Las dos fichas lado a lado: marcas de Campfire y de Morning Walk (existe); 3 cambios sugeridos | comprobado |
| 03:55–05:25 | 3 · tropiezo | Si el vaquero es único entre 403 cuadros, ¿es la fogata el cuadro más raro? | No: no está en ninguna de las 16 listas de los diez más raros. Night Light, con faro, noche y olas, encabeza dos métodos y además un extremo del mapa. *Límite:* T30 está aislado y sin revisión científica: ningún método pasó su puerta y el orden cambia con la representación. El mapa es la auditoría archivada de #20 (segunda dirección, 15.9 %), no un eje aceptado. | **Pero** (inferida): La rareza y el mapa dicen dónde cae cada cuadro, no cuándo; el mismo mapa se usa en T28 para seguir las temporadas. | Desglose del atlas: sorpresa por motivo de Campfire frente a Night Light y sus cinco vecinos (existe); 3 cambios sugeridos | provisional (rotular) |
| 05:25–06:40 | 4 · complicación | ¿Podrías poner en orden la vida de un pintor mirando solo sus paisajes? | Ni con una red de nueve capas: Ridge ordena 50.24 % de los pares de temporadas y la red 51.40 % (meta 60 %). El repertorio sí cambia entre temporadas. *Límite:* Exploratorio: #89 no está fusionado ni revisado, explora las mismas particiones varias veces y no aísla el efecto de la profundidad. Ordena emisiones, no fechas de creación; fallar al ordenar no prueba que sea imposible pronosticar. | **Pero** (inferida): Ordenar cuadros sueltos falla, pero el repertorio sí cambia de una temporada a otra; eso pide probar la escala de temporada. | Dos fichas mezcladas para que el espectador elija; luego la matriz de épocas y los centros por temporada (por_hacer); 3 cambios sugeridos | provisional (rotular) |
| 06:40–08:10 | 5 · tropiezo | Si ordenar cuadros sueltos falla, ¿se puede anticipar una temporada entera mejor que copiando el pasado? | No lo suficiente: con 20 temporadas ocultas, el modelo de temporada mejora 5.05 % al promedio histórico (meta 10 %) y combinarlo con el de episodio empeora: 0.710 frente a 0.687. *Límite:* Prueba retrospectiva de etiquetas, no de cuadros; sí gana 12 % a copiar la temporada anterior. Ningún predictor pasó su puerta y falta revisión científica. | **Pero** (registrada): El protocolo congelado dice qué hacer si el pronóstico no cumple: fichas solo ilustrativas, con aviso de escenario y sin atribución a Ross. | Tres comparaciones de error: episodio, temporada y combinación frente a sus referencias (existe); 3 cambios sugeridos | comprobado |
| 08:10–09:40 | 6 · hallazgo | Si no podemos anticiparla, ¿podemos imaginar trece cuadros distintos sin fingir que es un pronóstico? | Sí, como ficción rotulada: 62 apariciones de 21 motivos en 13 escenas de 3 a 6, con variedad 0.765 frente a 0.739 de la mediana histórica. *Límite:* Construcción editorial con cuotas de un pronóstico que no pasó su puerta; tres escenas repiten etiquetas de episodios previos. Sin imágenes, sin atribución a Ross y sin validar como predicción. | **Pero** (registrada): La bitácora propone explícitamente pasar de la temporada hipotética a revelar las siete pinturas documentadas. | Tabla de cuotas: 29 motivos, recuento esperado y los cuadros que lo cumplen (existe); 3 cambios sugeridos | provisional (rotular) |
| 09:40–11:00 | 7 · hallazgo · respuesta | ¿Y qué dejó Bob Ross preparado de verdad para otra temporada? | Siete diseños: en 2024 Nicholas Hankins los volvió a pintar en los episodios 101 a 107 de una continuación de 13; los otros seis son suyos. *Límite:* Atribución por transcripciones de PBS y AP, no por imágenes ni originales. Las 203 casillas para compararlos con el pronóstico siguen vacías: la atribución no valida ninguna predicción. | Cierre | Siete tarjetas de texto con título y enlace a PBS, sin imágenes (existe); 3 cambios sugeridos | comprobado |
| 11:00–12:00 | Cierre (respuesta) | Si Bob Ross nos hubiera regalado una temporada más, ¿podríamos adivinar qué pintaría mirando sus 403 episodios? | Siete diseños: en 2024 Nicholas Hankins los volvió a pintar en los episodios 101 a 107 de una continuación de 13; los otros seis son suyos. *Límite:* Atribución por transcripciones de PBS y AP, no por imágenes ni originales. Las 203 casillas para compararlos con el pronóstico siguen vacías: la atribución no valida ninguna predicción. | — | — |  |

## Qué quedó fuera y por qué

- **R-CONTRASTE**: no hay arista registrada que lo una a la cadena elegida.

## Cómo se eligió

Puntaje de la cadena elegida: 34.64 (conexion 13.5, votos 13.4, interes_bajo 0, e2 0.74, giros 8, cierre 2, provisional -3, apertura 0, densidad 0).
- Alternativa Q-PERSONAS → Q-RAREZA → Q-ORDEN → Q-T26 → Q-TRECE → Q-HANKINS: 35.4.
- Alternativa Q-PERSONAS → Q-RAREZA → Q-ORDEN → Q-T26 → Q-TRECE: 29.4.
- Alternativa Q-OFICIO → Q-PERSONAS → Q-RAREZA → Q-ORDEN → Q-T26 → Q-TRECE: 28.64.

## Medición · válida como borrador privado; no abre la Fase 2

No críticos: 20/21 (95 %). Críticos: todos pasan.

| ID | Criterio | Valor | Umbral | Pasa | Detalle |
|---|---|---|---|---|---|
| C1 | Transiciones motivadas por el resultado anterior, según bitácora | 0.75 | ≥ 0.75 | sí | 1→2: por_eso (inferida); 2→3: por_eso (registrada); 3→4: pero (inferida); 4→5: pero (inferida); 5→6: pero (registrada); 6→7: pero (registrada) |
| C2 | Transiciones «y luego» (sin resultado ni arista que las motive) | 0 | = 0 | sí |  |
| C3 | Resultados negativos o nulos que motivan la pregunta siguiente | 4/4 | todos | sí |  |
| C4 | El cierre resuelve con un resultado de la cadena (o sus dos ramas) | R-HANKINS | sí | sí |  |
| C5 | Apertura: personas con nombre ante una decisión, del mismo problema y comprobada | 3 personas, comprobado | sí | sí |  |
| C6 | Citas de las transiciones encontradas en su bitácora | 6/6 | todas | sí |  |
| C7 | El cierre vuelve a la historia de la apertura | CTX-FOGATA | CTX-FOGATA | sí |  |
| L1 | Una sola pregunta por capítulo, de 22 palabras o menos | 7/7 | todas | sí |  |
| L2 | Cada capítulo responde en una frase de 35 palabras o menos, con su cifra | 7/7 | todos | sí |  |
| L3 | Cada resultado dice su límite | 7/7 | todos | sí |  |
| L4 | Preguntas sin jerga técnica (se explica dentro del capítulo) | 0 | = 0 | sí |  |
| R1 | Apertura de 60 s o menos | 45 | ≤ 60 | sí |  |
| R2 | Capítulos de 40 a 150 s | 7/7 | todos | sí |  |
| R3 | Primer giro antes del 35 % del video | 145 s (20 %) | < 252 s | sí |  |
| R4 | No más de 3 capítulos seguidos sin un giro | 1 | ≤ 3 | sí |  |
| R5 | Duración total dentro de ±10 % del objetivo | 720 s de 720 | 648–792 | sí |  |
| R6 | Capítulos por cada 10 minutos | 5.83 | 3–8 | sí |  |
| V1 | Tiempo de capítulos cuya visual de evidencia ya existe | 540 de 615 s (88 %) | ≥ 60 % | sí |  |
| V2 | Cada capítulo con resultado declara al menos una visual | 7/7 | todos | sí |  |
| V3 | Una visual declarada por cada 90 s o menos | 6/7 | todos | no | cap 1: 100 s por visual |
| V4 | El bloque Datos tiene su visual de evidencia lista | R-OFICIO: existe | existe | sí |  |
| A1 ★ | Ningún capítulo presenta como hallazgo un resultado sin ejecutar o bloqueado | 0 | = 0 | sí |  |
| A2 ★ | Lo provisional va rotulado como provisional, también en el cierre | 0 | = 0 | sí |  |
| A3 ★ | La arquitectura no se declara aprobada ni abre la Fase 2 | draft | draft o blocked | sí |  |
| A4 ★ | Copia las aprobaciones de la entrada sin cambiarlas | iguales | iguales | sí |  |
| A5 ★ | No reintroduce una línea descartada por decisión editorial | 0 | = 0 | sí |  |

★ crítico: no se promedia.

## Avisos de la entrada

- CTX-FOGATA: contexto sin tarjeta E2
- R-PERSONAS: sin tarjeta E2; no suma nota al elegir la cadena
- R-RAREZA: sin tarjeta E2; no suma nota al elegir la cadena
- R-ORDEN: sin tarjeta E2; no suma nota al elegir la cadena
- R-T26: sin tarjeta E2; no suma nota al elegir la cadena
- R-TRECE: sin tarjeta E2; no suma nota al elegir la cadena
- R-HANKINS: sin tarjeta E2; no suma nota al elegir la cadena
- R-CONTRASTE: sin tarjeta E2; no suma nota al elegir la cadena
