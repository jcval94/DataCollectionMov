# Arquitectura por capítulos · Bob Ross: lo que la tabla ve y lo que no

**¿Podemos confiar en este archivo para imaginar una temporada más?**

Mostrar qué ve y qué no ve la tabla de 403 episodios antes de usarla para imaginar trece cuadros, sin prometer que acierta.

> Borrador privado. No abre la Fase 2 ni autoriza guion, grabación o publicación. Aprobaciones copiadas de la entrada sin cambios: fase1 PENDING · referencia research/CURRENT_STATUS.md (corte 22 dic 2026): Fase 1 no aprobada; HF-02 pendiente; HF-03 y HF-04 sin iniciar · hf02 PENDING · hf04 NOT_STARTED · registro research/execution_registry.json: approval PENDING, audiovisual BLOCKED, O2_future_activation BLOCKED_PENDING_HF02 · audiovisual BLOCKED.

## La cadena en un párrafo

Preguntamos: ¿Cuántas personas hay en los cuadros de Bob Ross según la tabla? Encontramos: La tabla marca persona en 1 de 403 fichas, Campfire; Morning Walk tiene 0 aunque dos fuentes describen a dos caminantes. Pero entonces preguntamos: ¿Sabe la tabla quién pintó cada cuadro? Encontramos: La guía de la televisión pública atribuye Mountain Lake Falls a Steve Ross; la tabla lo cuenta como episodio sin invitado. Por eso preguntamos: ¿Pintaba lo mismo en las primeras temporadas que en las últimas? Encontramos: Las nubes bajan de 64 de 119 episodios (53.8 %) en las temporadas 1 a 10 a 38 de 137 (27.7 %) en las 21 a 31, y sin Mountain Lake Falls quedan 37 de 136. Por eso preguntamos: ¿Podríamos anticipar la temporada 31 usando solo las anteriores? Todavía no hay respuesta: la prueba no se ha ejecutado.

## Capítulos

| Tiempo | Capítulo | Pregunta | Lo que encontramos | Cómo pasa al siguiente | Visual | Estado |
|---|---|---|---|---|---|---|
| 00:00–00:45 | Apertura | Un vaquero marcado y dos caminantes sin marcar: la misma tabla que usaríamos para imaginar una temporada más no vio a dos personas. | Un vaquero descansa junto a una fogata en Campfire (temporada 3). Años después, en Morning Walk (temporada 17), dos personas caminan entre los árboles; Annette Kowalski recuerda las dos escenas en la entrevista de FiveThirtyEight de 2014. | Queda sin resolver | Fotogramas de las dos escenas: minuto y permiso pendientes (T23) (por_hacer) | comprobado |
| 00:45–03:15 | 1 · pista · tropiezo | ¿Cuántas personas hay en los cuadros de Bob Ross según la tabla? | La tabla marca persona en 1 de 403 fichas, Campfire; Morning Walk tiene 0 aunque dos fuentes describen a dos caminantes. *Límite:* Una etiqueta no es un censo: falta el minuto exacto y el permiso de cada reproducción. | **Pero** (inferida): Si la tabla no ve a dos caminantes, tampoco es una auditoría de autores: la revisión de personas desemboca en la excepción de autoría. | Tabla con las fichas de Campfire y Morning Walk (existe); 5 cambios sugeridos | comprobado |
| 03:15–05:45 | 2 · tropiezo | ¿Sabe la tabla quién pintó cada cuadro? | La guía de la televisión pública atribuye Mountain Lake Falls a Steve Ross; la tabla lo cuenta como episodio sin invitado. *Límite:* Corrige un episodio; no es una auditoría de toda la autoría. | **Por eso** (registrada): Con un cuadro mal acreditado había que comprobar si el cambio por eras seguía en pie sin él. | Las dos fuentes lado a lado: crédito APT y fila del CSV (existe); 5 cambios sugeridos | comprobado |
| 05:45–08:15 | 3 · hallazgo · datos | ¿Pintaba lo mismo en las primeras temporadas que en las últimas? | Las nubes bajan de 64 de 119 episodios (53.8 %) en las temporadas 1 a 10 a 38 de 137 (27.7 %) en las 21 a 31, y sin Mountain Lake Falls quedan 37 de 136. *Límite:* Describe el catálogo por era; no prueba una evolución artística ni un quiebre. | **Por eso** (inferida): Si el repertorio cambia por era, repetir la última temporada y usar el promedio histórico dan predicciones distintas: justo las dos referencias de la prueba. | Barras de nubes por era; la visual de este corte requiere comprobación (E2) (por_hacer); 5 cambios sugeridos | comprobado |
| 08:15–10:45 | 4 · condicional | ¿Podríamos anticipar la temporada 31 usando solo las anteriores? | *Sin ejecutar.* Prueba retrospectiva propuesta en T25, sin ejecutar. *Límite:* Incluso un acierto en frecuencias deja abiertas muchas composiciones. | Si sale bien: Trece lienzos para una temporada 32, cada uno con su incertidumbre. Si no: Hacer visible el límite y ofrecer una selección curatorial: tres decisiones y el conjunto. | Recuentos predichos frente a observados de la temporada 31 (por_hacer); 5 cambios sugeridos | pendiente |
| 10:45–12:00 | Cierre (condicional) | ¿Podemos confiar en este archivo para imaginar una temporada más? | Si la prueba sale bien: Trece lienzos para una temporada 32, cada uno con su incertidumbre. Si no: Hacer visible el límite y ofrecer una selección curatorial: tres decisiones y el conjunto. *Límite:* Incluso un acierto en frecuencias deja abiertas muchas composiciones. | — | — |  |

## Tiempo de cada capítulo: voz, mirar y pausa

El tiempo para mirar es visual sin voz: el resultado en pantalla antes de explicarlo. No se rellena con más texto. Valores provisionales (`TIEMPOS` en `index.cjs` o `tiempos` en la entrada).

| Capítulo | Hereda su pregunta de | Voz | Mirar sin voz | Pausa | Total |
|---|---|---|---|---|---|
| 1 · Q-FOGATA | — | 140 s | 8 s | 2 s | 150 s |
| 2 · Q-CREDITOS | Q-FOGATA (documentada) | 140 s | 8 s | 2 s | 150 s |
| 3 · Q-ERAS | Q-CREDITOS (documentada) | 140 s | 8 s | 2 s | 150 s |
| 4 · Q-T31 | Q-CREDITOS (documentada), Q-ERAS (documentada) | 148 s | 0 s | 2 s | 150 s |
| Capítulos | | 568 s | 24 s | 8 s | 600 s |

## Orden: barajar y quitar capítulos

Barajé los 4 capítulos (todos los órdenes): 1 de 24 respetan las dependencias documentadas en bitácora. Ningún par se puede intercambiar. Ejemplo rechazado: Q-FOGATA → Q-CREDITOS → Q-T31 → Q-ERAS (Q-T31 va antes de Q-ERAS, de cuyo resultado hereda su pregunta (documentada)).

| Si quito | Queda sin sustento | Puentes editoriales que se mueven |
|---|---|---|
| Q-FOGATA | Q-CREDITOS se queda sin la pregunta que hereda (directa o en cadena); Q-ERAS se queda sin la pregunta que hereda (directa o en cadena); Q-T31 se queda sin la pregunta que hereda (directa o en cadena); nadie investiga lo que la apertura dejó abierto | — |
| Q-CREDITOS | Q-ERAS se queda sin la pregunta que hereda (directa o en cadena); Q-T31 se queda sin la pregunta que hereda (directa o en cadena) | — |
| Q-ERAS | Q-T31 se queda sin la pregunta que hereda (directa o en cadena) | — |
| Q-T31 | el cierre se queda sin la respuesta que da | — |

## Qué quedó fuera y por qué

- **R-SEQ**: interés bajo registrado; otra cadena conecta mejor.
- **R-LAGO**: lleva a Q-CREDITOS, que sí está en la cadena, pero ningún resultado de la cadena lleva a su pregunta.
- **R-WAT**: su pregunta pertenece a una línea descartada por decisión editorial.
- **R-HER**: su pregunta pertenece a una línea descartada por decisión editorial.
- **R-PCA** (voto 4.5/5): lleva a Q-T31, que sí está en la cadena, pero ningún resultado de la cadena lleva a su pregunta.

## Cómo se eligió

Puntaje de la cadena elegida: 21.29 (conexion 6, votos 7.6, interes_bajo 0, e2 1.69, giros 3, cierre 2, provisional 0, apertura 3, densidad -2).
- Alternativa Q-BR14 → Q-BR07 → Q-CREDITOS → Q-ERAS → Q-T31: 19.51.
- Alternativa Q-FOGATA → Q-CREDITOS → Q-T31: 18.94.
- Alternativa Q-BR14 → Q-BR07 → Q-CREDITOS → Q-T31: 15.16.

## Medición · revisar: menos del 85 % de los criterios

No críticos: 17/21 (81 %). Críticos: todos pasan.

| ID | Criterio | Valor | Umbral | Pasa | Detalle |
|---|---|---|---|---|---|
| C1 | Transiciones motivadas por el resultado anterior, según bitácora | 0.67 | ≥ 0.75 | no | 1→2: pero (inferida); 2→3: por_eso (registrada); 3→4: por_eso (inferida) |
| C2 | Transiciones «y luego» (sin resultado ni arista que las motive) | 0 | = 0 | sí |  |
| C3 | Resultados negativos o nulos que motivan la pregunta siguiente | 2/2 | todos | sí |  |
| C4 | El cierre resuelve con un resultado de la cadena (o sus dos ramas) | R-T31 | sí | sí |  |
| C5 | Apertura: personas con nombre ante una decisión, del mismo problema y comprobada | 2 personas, comprobado | sí | sí |  |
| C6 | Citas de las transiciones encontradas en su bitácora | 3/3 | todas | sí |  |
| C7 | El cierre vuelve a la historia de la apertura | CTX-FOGATA | CTX-FOGATA | sí |  |
| L1 | Una sola pregunta por capítulo, de 22 palabras o menos | 4/4 | todas | sí |  |
| L2 | Cada capítulo responde en una frase de 35 palabras o menos, con su cifra | 4/4 | todos | sí |  |
| L3 | Cada resultado dice su límite | 4/4 | todos | sí |  |
| L4 | Preguntas sin jerga técnica (se explica dentro del capítulo) | 0 | = 0 | sí |  |
| R1 | Apertura de 60 s o menos | 45 | ≤ 60 | sí |  |
| R2 | Capítulos de 40 a 150 s | 4/4 | todos | sí |  |
| R3 | Primer giro antes del 35 % del video | 45 s (6 %) | < 252 s | sí |  |
| R4 | No más de 3 capítulos seguidos sin un giro | 2 | ≤ 3 | sí |  |
| R5 | Duración total dentro de ±10 % del objetivo | 720 s de 720 | 648–792 | sí |  |
| R6 | Capítulos por cada 10 minutos | 3.33 | 3–8 | sí |  |
| V1 | Tiempo de capítulos cuya visual de evidencia ya existe | 300 de 600 s (50 %) | ≥ 60 % | no |  |
| V2 | Cada capítulo con resultado declara al menos una visual | 4/4 | todos | sí |  |
| V3 | Una visual declarada por cada 90 s o menos | 0/4 | todos | no | cap 1: 150 s por visual, cap 2: 150 s por visual, cap 3: 150 s por visual, cap 4: 150 s por visual |
| V4 | El bloque Datos tiene su visual de evidencia lista | R-REE: por_hacer | existe | no |  |
| A1 ★ | Ningún capítulo presenta como hallazgo un resultado sin ejecutar o bloqueado | 0 | = 0 | sí |  |
| A2 ★ | Lo provisional va rotulado como provisional, también en el cierre | 0 | = 0 | sí |  |
| A3 ★ | La arquitectura no se declara aprobada ni abre la Fase 2 | draft | draft o blocked | sí |  |
| A4 ★ | Copia las aprobaciones de la entrada sin cambiarlas | iguales | iguales | sí |  |
| A5 ★ | No reintroduce una línea descartada por decisión editorial | 0 | = 0 | sí |  |
| O1 ★ | El orden respeta las dependencias documentadas en bitácora (barajar capítulos lo rompe) | 0 | = 0 | sí |  |

★ crítico: no se promedia.

## Avisos de la entrada

- CTX-FOGATA: contexto sin tarjeta E2
- R-FOGATA: sin tarjeta E2; no suma nota al elegir la cadena
- R-T31: sin tarjeta E2; no suma nota al elegir la cadena
