# ¿Dónde termina el lago y empieza el río?

Bob Ross tomó clases de pintura en Alaska durante su servicio militar. En *Mt. McKinley* nos dejó una buena pregunta para el espectador. **Si buscas el episodio por el agua que ves al pie de la montaña, ¿lo encontrarías?** La [descripción del canal de Bob Ross](https://www.youtube.com/watch?v=RInDWhYceLU) llama lago a esa agua. El [archivo de episodios](../data/elements-by-episode.csv) dejaría el cuadro fuera del filtro por lago.

[Contexto histórico y fuentes](CONTEXT_BRIEF.md) · [Secuencia propuesta](CURRENT_STATUS.md) · Revisión interna del 17 de diciembre de 2026.

## Antes de revelar las etiquetas

Abrir las fichas de *Autumn Mountain* y *Reflections of Calm*. ¿En cuál se podría seguir el contorno de los picos dos veces? En la segunda, el reflejo dibuja una montaña invertida. En la primera apenas queda una franja de agua bajo los picos. La descripción «árboles, montaña y lago» sirve para las dos. La ubicación y el tamaño del reflejo se pierden.

| Episodio y ficha de TwoInchBrush | Imagen consultada | Observación visual |
|---|---|---|
| S01E02 [Mt. McKinley](https://twoinchbrush.com/painting/mt-mckinley) | [283](https://twoinchbrush.com/images/painting283.webp) | Se ve agua verdosa con reflejos claros entre dos orillas. La imagen por sí sola deja abierta la clasificación del agua. |
| S01E07 [Autumn Mountain](https://twoinchbrush.com/painting/autumn-mountain) | [288](https://twoinchbrush.com/images/painting288.webp) | Picos blancos, cielo rosado y una estrecha franja de agua abajo. El CSV usa *Autumn Mountains*. |
| S03E07 [Quiet Inlet](https://twoinchbrush.com/painting/quiet-inlet) | [262](https://twoinchbrush.com/images/painting262.webp) | La orilla curva deja agua clara a la izquierda. Un árbol grande ocupa el extremo derecho. |
| S21E01 [Valley View](https://twoinchbrush.com/painting/valley-view) | [17](https://twoinchbrush.com/images/painting17.webp) | Los árboles oscuros enmarcan el agua verde por ambos lados. La ladera iluminada ocupa el fondo. |
| S31E01 [Reflections of Calm](https://twoinchbrush.com/painting/reflections-of-calm) | [399](https://twoinchbrush.com/images/painting399.webp) | Los picos oscuros se repiten invertidos en el agua azul. |

## La pista de las cascadas

Entre los 381 episodios marcados sin invitado, 131 tienen la etiqueta de lago. ¿Cuántos de ellos llevan también la de río?

| Etiqueta de cascada | Con río | Sin río | Total con lago |
|---|---:|---:|---:|
| Ausente | 0 | 125 | 125 |
| Presente | 3 | 3 | 6 |

Al retirar *Mountain Lake Falls*, que la [guía televisiva atribuye a Steve Ross](PRIORITY_CLOSURE_2026-12-05.md), quedan 2 de 5 y 0 de 125. Es una comparación descriptiva elegida después de conocer los tres casos. La muestra pequeña y la posible dependencia entre etiquetas impiden atribuir una regla a Ross.

| Episodio y ficha | Imagen | Etiquetas del CSV además de cascada | Qué se alcanza a distinguir |
|---|---|---|---|
| S07E06 [Misty Waterfall](https://twoinchbrush.com/painting/misty-waterfall) | [209](https://twoinchbrush.com/images/painting209.webp) | Lago y río | Caída blanca entre rocas y espuma en primer plano. Apenas se ve la superficie superior. |
| S25E04 [Splashes of Autumn](https://twoinchbrush.com/painting/splashes-of-autumn) | [324](https://twoinchbrush.com/images/painting324.webp) | Lago y río | Agua lisa entre árboles, un escalón bajo y agua agitada debajo. |
| S29E06 [Mountain Lake Falls](https://twoinchbrush.com/painting/mountain-lake-falls) | [378](https://twoinchbrush.com/images/painting378.webp) | Lago y río | Se distingue una orilla bajo la montaña. La caída queda sin confirmar en este encuadre. |
| S02E11 [Black Waterfall](https://twoinchbrush.com/painting/black-waterfall) | [279](https://twoinchbrush.com/images/painting279.webp) | Río | La caída apenas entra por el borde inferior. Falta vista del cauce. |
| S02E12 [Mountain Waterfall](https://twoinchbrush.com/painting/mountain-waterfall) | [280](https://twoinchbrush.com/images/painting280.webp) | Lago | Superficie tranquila arriba y espuma debajo de una caída central. |

**El par más útil para JC** es *Splashes of Autumn* y *Mountain Waterfall*. En ambos se puede señalar agua tranquila, caída y espuma. Solo el primero lleva la etiqueta de río. Preguntaría al espectador dónde pondría la frontera antes de revelar las etiquetas. Así se entiende por qué una cascada visible no basta para predecir cómo alguien registró el agua.

## Alcance y comprobación

Se revisaron las reproducciones principales de 450 × 337 píxeles de diez fichas, vinculadas por temporada y episodio. Los dos ejemplos adicionales son el primer par consecutivo con cascada y etiquetas opuestas de lago y río. Son comparaciones ilustrativas. La lectura fue individual y con las etiquetas conocidas. No mide acuerdo entre personas ni estima tasas de error.

Las fichas no garantizan el encuadre completo ni la versión exacta emitida. Para afirmar que las tres caídas se ven en pantalla habría que cotejar los planos finales completos y registrar el minuto y la versión. Hasta entonces, limitar el cierre a las etiquetas. Se conservan enlaces y observaciones propias, sin incorporar imágenes ni conceder permisos de producción.

Desde la raíz ejecutar `python3 discovery_labs/episodes/bob-ross/research/verify_editorial_examples.py`. El programa verifica las filas y los recuentos del CSV, incluidas las dos comparaciones y la exclusión de Steve. La inspección visual se puede repetir abriendo los enlaces. [Alcance autorizado](../human_feedback/HF-02/decisions/v03-2026-11-29.md).
