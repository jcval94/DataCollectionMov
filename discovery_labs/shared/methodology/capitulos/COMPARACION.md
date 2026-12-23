# Skill de capítulos frente al método actual · 23 dic 2026

**En corto.** Con la misma entrada y la misma medición, la skill une cada capítulo con el anterior por un resultado registrado o inferido de una bitácora, y el método actual deja tres o cuatro saltos sin motivo («y luego»). En Ross la versión que respeta tus votos queda en 81 % porque dos de sus puentes son inferidos, no registrados; la alternativa que solo sigue las bitácoras llega a 90 %, pero arranca con la pregunta de repeticiones que te pareció poco atractiva. Esa elección es tuya. En los dos casos, la skill planea menos visuales por capítulo que el método actual.

## Cómo se comparó

- **Misma entrada.** Un archivo por caso con preguntas, resultados, bitácoras, estados, notas E2 y decisiones editoriales (`ejemplos/*/entrada.json`).
- **Método actual en Ross:** el [montaje R02](../../../episodes/bob-ross/storytelling/APRENDIZAJE_03_MONTAJE_R02.md) tal cual, traducido a la forma que mide la skill (`ejemplos/ross/actual_r02.json`). Es la propuesta real que guía hoy el plan de 12 minutos.
- **Método actual en el tema ajeno:** siete actos de la receta (`README.md`, Fase 2) con la cartera ordenada por nota. Lo escribí yo a mano, con la misma entrada, y lo guardé en el commit 0678315 antes de programar la skill.
- **Después de ese commit** solo añadí a las dos líneas base el campo `vuelve_a` del cierre, que traduce lo que sus cierres ya decían («regresamos al fuego», «volver a los aficionados de 1985»), y a las entradas la pregunta que deja abierta la apertura. `git diff 0678315 -- capitulos/ejemplos` lo muestra.
- **Misma regla de medición** para todas (`node capitulos/index.cjs comparar …`). ★ = crítico.

## Bob Ross (12 min)

| | Método actual (R02) | Skill, respeta tus votos | Skill, solo bitácoras |
|---|---|---|---|
| Cadena | vaquero → buscar señales → caminantes → trece marcos → PCA → anticipar T31 → trece lugares → volver al fuego | fogata → quién pintó cada cuadro → nubes por era → anticipar T31 (condicional) | repeticiones (nulo) → lago y río → quién pintó → nubes por era → anticipar T31 (condicional) |
| Transiciones motivadas (C1) | 0.1 | 0.67 ✗ | 0.88 ✓ |
| Saltos «y luego» (C2) | 3 | 0 | 0 |
| Nulos o tropiezos que abren la siguiente pregunta (C3) | 0 de 1 | 2 de 2 | 2 de 2 |
| El cierre resuelve con un resultado (C4) | no | sí, con dos ramas | sí, con dos ramas |
| Tiempo con visual de evidencia lista (V1) | 36 % | 50 % | 46 % |
| Visual por cada 90 s (V3) | 5 de 6 ✓ casi | 0 de 4 | 1 de 5 |
| Bloque Datos con visual lista (V4) | sí (fogata) | no (nubes por era) | sí (lago y río) |
| Críticos de aprobaciones | pasan | pasan | pasan |
| No críticos | 12/21 (57 %) | 17/21 (81 %) | 19/21 (90 %) |

Detalle completo: [salida/ARQUITECTURA.md](ejemplos/ross/salida/ARQUITECTURA.md) y [salida-alternativa/ARQUITECTURA.md](ejemplos/ross/salida-alternativa/ARQUITECTURA.md).

**Qué cambia en la práctica**

1. **En R02, tres de los seis bloques no responden nada** (buscar señales de vida, trece marcos, trece lugares). Son buenos momentos de juego, pero no los provoca un resultado. La skill no los quita del video: los deja para el guion dentro del capítulo que los motiva.
2. **El tropiezo de la fogata se vuelve motor.** La tabla marca persona en 1 de 403 fichas y no ve a los dos caminantes. En R02 esa pista no lleva a la siguiente pregunta. En la skill lleva a «¿sabe la tabla quién pintó cada cuadro?» (Steve Ross en Mountain Lake Falls), y eso a comprobar si el cambio de nubes por era resiste sin ese cuadro (resiste: 37 de 136). Las dos cosas son justo las condiciones que el propio R02 pide revisar antes de la prueba de la temporada 31.
3. **La temporada 31 sigue sin ejecutar** y la skill la trata así: capítulo condicional con sus dos finales escritos desde ahora (trece lienzos con su incertidumbre, o la selección curatorial). R02 ya decía ambos; la skill lo vuelve obligatorio.
4. **El PCA (tu voto 4.5) queda fuera de la cadena** porque ningún resultado lleva a él; en R02 su enlace es editorial («el mapa sirve para aprender a recorrer»). Si T25 lo usa dentro de la prueba, entra como herramienta de ese capítulo.
5. **El relato del lago no vuelve.** Las preguntas de esa tesis («¿dónde termina el lago?», «¿cuánto de la repetición viene de cómo describimos?») están marcadas como descarte y la skill las deja fuera aunque su conexión sea la mejor del grafo. La opción «solo bitácoras» sí usa el hallazgo lago y río (3 frente a 37.53) como capítulo; si para ti ese hallazgo también es parte del relato descartado, se marca y esa opción desaparece.

**La decisión que queda para ti.** La cadena de la fogata depende de dos puentes inferidos: de la fogata a los créditos (la bitácora de alcance dice, sobre la revisión de personas: «No son un censo de seres humanos ni una auditoría completa de autores; S29E06 ya es una excepción de autoría documentada») y de las nubes por era a la prueba de la temporada 31. Se puede (a) aceptarlos así, (b) usar la opción que solo sigue bitácoras, o (c) pedir que T23 registre qué pregunta abre la fogata, y el puente pasaría a registrado.

## Tema ajeno: la mano caliente (10 min)

Bitácoras: Gilovich, Vallone y Tversky (1985); Miller y Sanjurjo (Econometrica, 2018, y su versión de trabajo); un cálculo propio reproducible (`ejemplos/mano-caliente/sesgo_rachas.py`: 5/12 en tres volados; con 100 tiros al 50 % y sin racha, .461 tras tres aciertos frente a .540 tras tres fallos, unos 8 puntos menos); y Wikipedia como fuente secundaria.

| | Método actual (siete actos) | Skill |
|---|---|---|
| Cadena | creencia → apuesta → Cornell .49 frente a .45 → 76ers en partido → el sesgo → corrección → concurso de triples | Cornell (nulo) → **pero** ¿qué espera el método sin racha? (−8) → **por eso** ¿qué significan los +4? → **pero** ¿y en partido? → **por eso** donde nadie defiende |
| Transiciones motivadas (C1) | 0.2 | 0.75 |
| Saltos «y luego» (C2) | 4 | 0 |
| Lo provisional rotulado (A2 ★) | falla en 3 capítulos y en el cierre | pasa |
| Visual por cada 90 s (V3) | 3 de 6 | 2 de 5 |
| No críticos | 12/20 (60 %) | 17/20 (85 %) |

**Qué cambia en la práctica**

1. **El orden sale de la investigación.** En siete actos, «partidos de los 76ers» caía como complicación entre el nulo de Cornell y el sesgo. En las bitácoras, la pregunta por el sesgo nace del propio nulo: la diferencia salió positiva y aun así se llamó azar. La skill pone el partido después, como el «pero» del experimento sin defensa.
2. **La respuesta no se vende de más.** La conclusión corregida de Miller y Sanjurjo es la respuesta a la pregunta central, pero leí su conclusión y no su tabla corregida, así que queda provisional y el cierre lo dice. Mi versión de siete actos la daba por hecha. La receta actual también lo prohíbe; la diferencia es que la skill lo revisa sola.
3. **Un puente quedó editorial.** El paso de la corrección a «¿y en partido?» se apoya en una paráfrasis, no en una cita textual, y la skill lo cuenta como editorial (vale 0). Por eso el C1 queda justo en el umbral.

## Orden: barajar y quitar capítulos (0.2.0, 23 dic 2026)

Jake (otro agente de JC) encontró que barajar escenas no cambiaba el veredicto de la skill `guion`. Aquí pasaba algo parecido: la medición solo miraba transiciones vecinas y promediaba. Con las mismas entradas:

| | Ross (respeta tus votos) | Mano caliente |
|---|---|---|
| Órdenes probados | 24 | 120 |
| Pasaban la medición 0.1.0 con el mismo puntaje que el elegido | 4 (el elegido y 3 que rompen dependencias, por ejemplo la temporada 31 antes que todo) | 1 |
| Respetan las dependencias documentadas (O1, 0.2.0) | 1 | 10 |
| Pares que se pueden intercambiar | ninguno | corrección ↔ partido (el puente es editorial) |
| Capítulo prescindible al quitarlo | ninguno | el concurso de triples (nada lo necesita y el cierre responde antes) |

Los no críticos no cambian (81 % y 90 % en Ross, 85 % en mano caliente): O1 es crítico y no se promedia. Lo que sí cambia es que un orden que pone la consecuencia antes del dato ya no pasa.

## Límites de esta comparación

- **No es ciega ni independiente.** Yo escribí la medición, las dos entradas, la línea base del tema ajeno y la skill. La línea base de Ross sí es un documento previo, hecho por otro agente con el método actual.
- **Los criterios favorecen la premisa de la skill.** Exigir que cada capítulo tenga un resultado castiga, a propósito, los bloques de juego (la apuesta de siete actos, los trece marcos de R02). Eso es una decisión de diseño que tú puedes no compartir.
- **Mide forma y trazabilidad, no si el video engancha.** No hay audiencia; retención y ojos frescos siguen siendo E3.
- **Los pesos de elección son una regla mía** (`PESOS` en `index.cjs`). Con otros pesos la opción «solo bitácoras» ganaría en Ross.
- **El tema ajeno usa publicaciones como bitácoras**, no un registro de laboratorio. Las cifras de Miller y Sanjurjo que no pude leer quedaron provisionales; los .49, .45, 26 jugadores, 100 tiros y 5/12 sí se leyeron en su versión de trabajo, y el −8 lo calculé yo.
- **La escaleta pasa por la skill `guion`** (copia en `.claude/skills/guion`): la lee completa con su mapa de capítulos; `guion.py mapa` da GO y `revisar` marca REVISAR solo por lo que le toca al guion (locución, acción final y afirmaciones en borrador).
