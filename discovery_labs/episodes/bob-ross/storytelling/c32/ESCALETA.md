# C32 · Escaleta privada de Bob Ross: siete puentes hacia una temporada más

> **Borrador privado, sin locución definitiva.** Fase 1 no aprobada, HF-02 pendiente, HF-04 sin iniciar, audiovisual bloqueado, sin `RESEARCH_APPROVED` ni `STORY_APPROVED` (releído el 23 dic 2026 en `cde111a`). Esta escaleta no abre la Fase 2, no aprueba nada y no sustituye a T19 ni a la revisión independiente de A34. Nada de lo que aquí se describe autoriza imágenes, voz, grabación ni publicación.

## En corto

**Pregunta del video:** si Bob Ross nos hubiera regalado una temporada más, ¿podríamos adivinar qué pintaría mirando sus 403 episodios?

**Promesa que sí se puede cumplir:** probar qué ve y qué no ve la tabla de 403 episodios y si anticipa una temporada mejor que copiar el pasado; cuando no alcance, imaginar trece cuadros rotulados como ficción y mostrar al final lo que Ross sí dejó preparado, sin llamarlo acierto.

**La cadena en un párrafo.** Un vaquero junto a una fogata es la única persona que la tabla encontró en 403 cuadros, y la socia de Ross recordaba otra escena con gente. Antes de cobrar esa apuesta conocemos al pintor: aprendió en Alaska, pintaba húmedo sobre húmedo, y un episodio podía ser tres lienzos. Luego la apuesta se paga: la tabla no vio a los dos caminantes de Morning Walk. Si el vaquero es único, ¿es la fogata el cuadro más raro? No: no entra en ninguna de las 16 listas de rareza, porque una marca única pesa poco frente a una combinación entera; el más raro es un faro de noche, Night Light, que además queda en un extremo del mapa. El mapa dice dónde, no cuándo: ordenar las emisiones sale como lanzar una moneda. Eso no prueba que sea imposible anticipar; la prueba de temporada de T26 tampoco pasa su regla, y su propio protocolo dice qué hacer entonces: imaginar trece cuadros rotulados como ficción. Al final, el giro: Ross sí dejó siete diseños para otra temporada, que Nicholas Hankins volvió a pintar en 2024. Nadie los ha anotado todavía, así que no validan ningún pronóstico. Volvemos al fuego.

**Medición** (`capitulos` 0.1.0 de main): válida como borrador privado, 20 de 21 criterios no críticos y los cinco críticos pasan. Falla V3 en el capítulo de Alaska (100 s con una sola visual declarada; el formato de entrada solo admite una por resultado y el presupuesto le asigna cuatro). Detalle en [salida/ARQUITECTURA.md](salida/ARQUITECTURA.md).

**Qué cambia frente al ejemplo de #91.** Aquel ejemplo era una vista de prueba con T25 sin ejecutar: fogata → créditos de Steve → nubes por era → temporada 31 condicional. Hoy T25–T31 y #93 están en main. La cadena nueva usa esos resultados, conserva tus votos y deja fuera la línea de créditos de Steve, que pertenece a la discusión del agua y la cascada.

## Contexto antes de los resultados

| Hecho verificado en el repositorio | Fuente | Qué curiosidad abre |
|---|---|---|
| Ross sirvió veinte años en la Fuerza Aérea; estuvo destinado en Eielson y tomó clases y pintó en Alaska. No son veinte años de residencia documentada allí. | [CONTEXT_BRIEF](../../research/CONTEXT_BRIEF.md) (VA, 2016) | ¿De dónde salen sus montañas y su nieve? La empresa lo atribuye a Alaska; la tabla no puede comprobarlo. |
| Aprendió de William Alexander el óleo húmedo sobre húmedo: pintar por capas sin esperar a que seque. | Bob Ross Inc., vía CONTEXT_BRIEF | Por qué cabe un paisaje en un programa. |
| El programa va de 1983 a 1994 según el Smithsonian (la empresa dice 1982): 31 temporadas, 403 episodios, 22 con invitado (Steve en 11). | CONTEXT_BRIEF; [tabla](../../data/elements-by-episode.csv) | Una fila es un episodio, no siempre un cuadro de Bob. |
| *On a Clear Day* (S14E08) existe en tres versiones: estudio, televisión y libro. | Smithsonian, vía CONTEXT_BRIEF | Un episodio puede ser tres lienzos. |
| Murió de linfoma en 1995; la fecha del diagnóstico está en disputa. | CONTEXT_BRIEF | La tabla no observa salud ni emoción: no se lee la enfermedad en los paisajes. |
| El Smithsonian incorporó cuatro pinturas en 2019; colección, exposición y licencia son cosas distintas. | CONTEXT_BRIEF | Mostrar una pintura en el video necesita permiso aunque esté en un museo. |
| En 1994 preparó trabajo para una serie 32 que no grabó; siete diseños llegaron a la continuación de 2024. | [T31](../../research/t31/README.md) | **Reservado para el desenlace.** |

## La cadena

| Tiempo | Bloque | Pregunta | Lo que encontramos | Cómo pasa al siguiente |
|---|---|---|---|---|
| 00:00–00:45 | Apertura | ¿Le creemos a la tabla o a la memoria? | Un vaquero junto a una fogata, la única persona marcada en 403 episodios; Kowalski recordaba dos escenas con gente. | Queda abierta la apuesta: ¿hay alguien más? |
| 00:45–02:25 | 1 · Alaska y su oficio (bloque Datos) | ¿Quién pintó esa fogata y dónde aprendió a pintar así? | Veinte años de Fuerza Aérea, Alaska, húmedo sobre húmedo; 403 episodios; un título en tres lienzos. | **Por eso** (inferida): el espectador busca señales de vida. |
| 02:25–03:55 | 2 · Campfire frente a Morning Walk | ¿Hay alguien más en los otros 402 cuadros? | 1 de 403 con persona; Morning Walk vale 0 aunque un reportaje describe dos caminantes. | **Por eso** (registrada): ¿qué parte de la sorpresa recupera cada algoritmo? |
| 03:55–05:25 | 3 · Rareza frente a extremos del mapa *(provisional)* | Si el vaquero es único entre 403 cuadros, ¿es la fogata el cuadro más raro? | No está en ninguna de 16 listas; Night Light encabeza dos métodos y un extremo del mapa. | **Pero** (inferida): el mapa dice dónde, no cuándo. |
| 05:25–06:40 | 4 · Ordenar las emisiones | ¿Podrías poner en orden la vida de un pintor mirando solo sus paisajes? | 50.24 % de pares bien ordenados (meta 60 %); 217 de 225 al centro; el repertorio sí cambia. | **Pero** (inferida): lo que cambia es la temporada, no el cuadro suelto. |
| 06:40–08:10 | 5 · La prueba propia de T26 | Si ordenar cuadros sueltos falla, ¿se puede anticipar una temporada entera mejor que copiando el pasado? | 5.05 % de mejora (meta 10 %); combinar empeora, 0.710 frente a 0.687. | **Pero** (registrada): si no cumple, fichas solo ilustrativas. |
| 08:10–09:40 | 6 · Trece composiciones hipotéticas *(provisional)* | Si no podemos anticiparla, ¿podemos imaginar trece cuadros distintos sin fingir que es un pronóstico? | 62 apariciones de 21 motivos en 13 escenas; variedad 0.765 frente a 0.739. | **Pero** (registrada): revelar las siete pinturas documentadas. |
| 09:40–11:00 | 7 · La pista de Hankins (desenlace) | ¿Y qué dejó Bob Ross preparado de verdad para otra temporada? | Siete diseños, episodios 101 a 107 de Hankins (2024); los otros seis son suyos. | Cierre |
| 11:00–12:00 | Cierre | Vuelta al fuego | La tabla no separa al vaquero de su fogata. | — |

Fuerza de cada puente: **registrada** = la bitácora dice que ese resultado lleva a esa pregunta; **inferida** = la bitácora muestra la relación sin declararla como motivo. Tres de seis son registradas y tres inferidas (C1 = 0.75, justo en el umbral). Las seis citas aparecen en su bitácora (`node capitulos/index.cjs citas`).

## Capítulo por capítulo

Cada bloque lleva: pregunta · prueba · resultado · límite · consecuencia · cita comprobable y si el puente es inferido · presupuesto (voz, visual simultáneo dentro de la voz, visual exclusivo sin voz; no se suman dos veces) · cómo se ve el algoritmo. Palabras a 2.5 por segundo. Los presupuestos se comprueban con `node c32.cjs presupuesto`.

### Apertura · 00:00–00:45 · la tabla y la memoria

- **Historia.** En la temporada 3, Bob Ross pinta a un vaquero junto a una fogata (*Campfire*, S03E10). En 2014 Walt Hickey convirtió los 403 episodios en una tabla de sí y no para FiveThirtyEight, codificada desde las imágenes de la tienda de Bob Ross Inc.; marcó «persona» solo ahí. Annette Kowalski, socia de Ross, recordaba dos escenas con gente.
- **Decisión que se deja abierta.** ¿Le creemos a la tabla o a la memoria? Con esa misma tabla queremos imaginar una temporada más. Apuesta en pantalla: ¿volveremos a encontrar a alguien?
- **Límite.** La frase de Kowalski y el dato de las imágenes de la tienda salen de una copia espejo del artículo de 2014 ([SOURCE_REVIEW](../../research/SOURCE_REVIEW.md) la trata como corroboración secundaria). **J32 la verifica.** Si no se sostiene, la apertura se queda con Hickey y con el reportaje de 2019 y la cadena no cambia.
- **Presupuesto.** 45 s = 33 s de voz (25 con la ficha en pantalla) + 12 s exclusivos: 4 s del cuadro antes de la primera palabra (su voz entra antes que él) y 8 s de la tabla desplazándose hasta la fila de Campfire. ≈ 83 palabras.
- **Cómo se ve el algoritmo.** Todavía no hay algoritmo: una rejilla de 403 filas con una sola casilla encendida en la columna persona.
- **Promesas que abre.** p1: ¿hay alguien más? (paga el capítulo 2). p2: ¿podemos imaginar una temporada más con esta tabla? (pagan los capítulos 5 a 7 y el cierre).

### 1 · 00:45–02:25 · Alaska y su oficio · bloque Datos

- **Pregunta.** ¿Quién pintó esa fogata y dónde aprendió a pintar así?
- **Prueba.** Contexto documentado con fuentes en [CONTEXT_BRIEF](../../research/CONTEXT_BRIEF.md) y la propia tabla (403 filas, 31 temporadas). No hay cálculo nuevo.
- **Resultado.** Bob Ross sirvió 20 años en la Fuerza Aérea y aprendió a pintar destinado en Alaska; pintaba húmedo sobre húmedo, su programa tuvo 403 episodios y un título podía existir en tres lienzos.
- **Límite.** Biografía del VA y relato de la empresa; las tres versiones están documentadas para un título, no para los 403; la tabla describe una imagen por episodio, no cada lienzo. No se asigna Alaska a ningún polo del mapa.
- **Consecuencia.** Sabemos qué cuenta una fila antes de juzgar lo que falta en ella. Siembra el motivo «otra versión del mismo paisaje», que paga el capítulo 7.
- **Puente al 2 · inferido.** [R02](../APRENDIZAJE_03_MONTAJE_R02.md): «Ross le da compañía a un árbol. El espectador busca señales de vida por su cuenta.»
- **Presupuesto.** 100 s = 70 s de voz (55 con visual) + 30 s exclusivos: 20 s de pausa con espátula, la mancha que se vuelve montaña (tu voto 4.5 como pausa visual, sin afirmar resultado), y 10 s de la tabla completa. ≈ 175 palabras.
- **Visuales.** Mapa de Alaska con Eielson (dibujo propio); tres fichas del Smithsonian de *On a Clear Day* (tarjeta de texto si no hay permiso); la pausa de espátula; atlas local con la fila de Campfire.
- **Cómo se ve el algoritmo.** «Soy JC… y estos son los datos»: una ficha que se abre en tres lienzos y se vuelve a cerrar en una sola fila.
- **Lenguaje.** «Darle compañía a un árbol» y «otra versión del mismo paisaje» ([APRENDIZAJE_01_LENGUAJE](../APRENDIZAJE_01_LENGUAJE.md); paráfrasis, no citas de Ross).

### 2 · 02:25–03:55 · Campfire frente a Morning Walk

- **Pregunta.** ¿Hay alguien más en los otros 402 cuadros?
- **Prueba.** Filtrar la columna persona en las 403 fichas ([T27](../../research/t27/README.md), `results/answer.json`) y contrastar con el reportaje de 2019 sobre *Morning Walk* (S17E11) documentado en [T23](../APRENDIZAJE_04_ALCANCE_ROSS.md).
- **Resultado.** Según la tabla, nadie: la marca de persona aparece en 1 de 403 fichas. Pero en *Morning Walk*, temporada 17, un reportaje describe dos caminantes y la marca vale 0.
- **Límite.** Una etiqueta no es un censo. Los caminantes están documentados por texto, sin minuto ni fotograma verificado ni permiso de reproducción. No se cuantifica el subregistro a partir de dos casos.
- **Consecuencia.** Persona marcada no es persona descrita. Y si el vaquero es único, la pregunta natural es si su cuadro es el más raro.
- **Puente al 3 · registrado.** [Bitácora del atlas](../../research/atlas_visual/BITACORA.md): «En Campfire un vaquero junto al fuego cambia lo que parece un paisaje habitual. ¿Qué parte de la sorpresa puede recuperar cada algoritmo?»
- **Presupuesto.** 90 s = 62 s de voz (50 con visual) + 28 s exclusivos: 12 s del filtro que vacía la rejilla, 4 s de apuesta en silencio y 12 s para leer las dos fichas. ≈ 155 palabras.
- **Cómo se ve el algoritmo.** Un filtro: cada ficha cae si su casilla persona vale 0. Queda 1 de 403. *Morning Walk* también cae, aunque el reportaje vea dos personas.

### 3 · 03:55–05:25 · Rareza frente a extremos del mapa · provisional

- **Pregunta.** Si el vaquero es único entre 403 cuadros, ¿es la fogata el cuadro más raro?
- **Prueba.** [T30](../../research/t30/README.md) retira cada cuadro, aprende de los demás y mide cuánta sorpresa causa con tres métodos (frecuencia independiente, árbol de dependencias, cinco vecinos por Jaccard) y un control de conteo, en cuatro variantes. Se revisaron las 16 listas de diez y el desglose de Campfire del atlas ([medicion/campfire_desglose.json](medicion/campfire_desglose.json)). El mapa es la [auditoría archivada del PCA](../../research/visualization/pca/audit/README.md).
- **Resultado.** No: Campfire no está en ninguna de las 16 listas de los diez más raros. *Night Light* (S03E08), con faro, acantilado, noche, mar y olas, encabeza el árbol y los vecinos, y es el primer extremo del polo bajo de la segunda dirección del mapa; *Rowboat on the Beach* encabeza la frecuencia independiente y cae en el mismo polo. Los extremos de la primera dirección son *Winter Moon* y *Crimson Tide*. Campfire no aparece en ningún extremo.
- **Por qué una etiqueta única no garantiza rareza.** La sorpresa se suma marca por marca. En la variante principal el fuego aporta 6.6 de los 12.2 nats de Campfire (un nat es la sorpresa de un evento de probabilidad 1/e); árboles, arbustos y lago casi no suman, y tres cuadros comparten 3 de sus 4 marcas. La persona ni siquiera está en esa representación, y entre los episodios sin invitado su columna es idéntica a la del fuego: con las 64 etiquetas, cuando el fuego ya está, la persona le cuesta al árbol 0.69 nats, lo de una moneda. *Night Light* no gana por una marca única, sino por una combinación que casi nunca se repite.
- **Límite.** T30 está aislado y sin revisión científica; ningún método pasó su puerta y el orden cambia con la representación (con 64 etiquetas el primero es *Dock Scene*). La segunda dirección del mapa es candidata en una auditoría con 43 archivos faltantes, no un eje aceptado. La rareza no es calidad ni intención.
- **Consecuencia.** La rareza y el mapa dicen dónde cae un cuadro, no cuándo se pintó.
- **Puente al 4 · inferido.** [T28](../../research/t28/README.md): «Proyectamos las doce familias a tres dimensiones mediante análisis de componentes principales (PCA). El centro de cada temporada es el promedio de sus puntos.»
- **Presupuesto.** 90 s = 66 s de voz (60 con visual) + 24 s exclusivos: 10 s del árbol iluminándose marca por marca, 8 s de los vecinos acercándose y 6 s de la nube girando. ≈ 165 palabras.
- **Cómo se ve el algoritmo.** El árbol: los motivos son nudos y cada cuadro enciende su camino; una barra crece con la sorpresa de cada marca. Los vecinos: Campfire y sus tres vecinos a 0.25 se superponen como círculos que comparten tres marcas («darle un amigo»). El mapa no mide rareza: la nube de 381 puntos gira hasta la dirección en que más se separan («dónde va a vivir la montaña»).

### 4 · 05:25–06:40 · Ordenar las emisiones

- **Pregunta.** ¿Podrías poner en orden la vida de un pintor mirando solo sus paisajes? (tu pregunta, 4.5)
- **Prueba.** [T28](../../research/t28/README.md): en 381 fichas sin invitado se ocultan bloques de temporadas y una regresión Ridge estima a cuál pertenece cada cuadro; se compara con la mediana y con el azar al ordenar pares de temporadas. Regla congelada: 60 % de orden y 10 % menos error.
- **Resultado.** Como lanzar una moneda: al ordenar pares de temporadas acierta 50.24 % (meta 60 %), y 217 de 225 predicciones caen en el periodo central. Predecir siempre la media daría casi el mismo error (5.527 frente a 5.515 temporadas). El repertorio sí cambia: los centros de temporadas separadas por diez o más se alejan 0.201 unidades más que los de temporadas vecinas.
- **Límite.** Ordena emisiones, no fechas de creación ni la vida de Ross; solo tres bloques interiores; sin revisión científica. **Fallar al ordenar cuadros sueltos no prueba que sea imposible pronosticar.**
- **Consecuencia.** El cambio se ve en la temporada, no en el cuadro suelto: eso pide probar la escala de temporada.
- **Puente al 5 · inferido.** T28: «El catálogo de Bob Ross permite seguir cambios en el repertorio de una temporada a la siguiente. Adivinar el orden de dos paisajes individuales fue mucho más difícil.»
- **Presupuesto.** 75 s = 50 s de voz (40 con visual) + 25 s exclusivos: 8 s para que el espectador elija entre dos fichas, 8 s de la matriz de épocas llenándose y 9 s de los centros moviéndose al alejar la cámara. ≈ 125 palabras.
- **Cómo se ve el algoritmo.** Fichas que vuelan hacia una línea del tiempo y se amontonan en el centro: acertar el error medio no es ordenar.
- **Ruta y variante.** La ruta principal usa solo T28. La [variante opcional](variante-89/ARQUITECTURA.md) añade una frase con #89 (red de nueve capas, 51.40 % frente a 60 %), rotulada exploratoria; ver abajo.

### 5 · 06:40–08:10 · La prueba propia de T26, antes de imaginar

- **Pregunta.** Si ordenar cuadros sueltos falla, ¿se puede anticipar una temporada entera mejor que copiando el pasado?
- **Prueba.** [T26](../../research/t26/README.md): se finge no conocer cada temporada de la 11 a la 30, se aprende solo del pasado y se compara con el promedio histórico y con copiar la temporada anterior, con reglas fijadas antes de mirar.
- **Resultado.** No lo suficiente: con 20 temporadas ocultas, el modelo de temporada mejora 5.05 % al promedio histórico (meta 10 %) y combinarlo con el de episodio empeora: 0.710 frente a 0.687 de error por motivo.
- **Límite.** Prueba retrospectiva de etiquetas, no de cuadros. Sí gana 12.05 % a copiar la temporada anterior: lo que falla es la regla doble. Ningún predictor pasó su puerta; falta revisión científica.
- **Consecuencia.** Su propio protocolo dice qué hacer si no cumple: conservar la referencia simple y hacer fichas solo ilustrativas, con aviso de escenario y sin atribución a Ross.
- **Puente al 6 · registrado.** [Protocolo de T26](../../research/t26/PROTOCOL.md): «Si no cumple, conservar el baseline simple/curaduría; no seleccionar resultados a posteriori ni gastar en difusión. S32 fichas sólo ilustrativas con semilla y prominente aviso de escenario, sin atribución a Ross.»
- **Presupuesto.** 90 s = 66 s de voz (56 con visual) + 24 s exclusivos: 14 s de la ventana deslizándose por las temporadas y 10 s de las tres barras de error. ≈ 165 palabras.
- **Cómo se ve el algoritmo.** Una ventana avanza por las temporadas 11 a 30; el modelo solo ve lo que quedó atrás y deja una barra de error junto a la de cada referencia ([figura existente](../../research/t26/figures/comparacion.svg)).

### 6 · 08:10–09:40 · Trece composiciones hipotéticas · provisional

- **Pregunta.** Si no podemos anticiparla, ¿podemos imaginar trece cuadros distintos sin fingir que es un pronóstico?
- **Prueba.** [season32](../../research/season32/BITACORA.md) (#93) toma los recuentos esperados de T26, redondea una cuota por motivo y la reparte en 13 escenas cuidando la variedad; la mide con la distancia de Jaccard contra las 31 temporadas reales.
- **Resultado.** Sí, como ficción rotulada: 62 apariciones de 21 motivos en 13 escenas de 3 a 6, con variedad 0.765 frente a 0.739 de la mediana histórica (dentro del rango 0.622–0.802). El borrador de T26 dejaba un cuadro vacío y otro con 12 motivos.
- **Límite.** Construcción editorial de IA con cuotas de un pronóstico que no pasó su puerta; las escenas 07, 10 y 11 repiten etiquetas de episodios previos. Sin imágenes, sin atribución a Ross y sin validar como predicción.
- **Consecuencia.** Ya imaginamos una temporada; falta saber qué existía de verdad.
- **Puente al 7 · registrado.** [APRENDIZAJE_11](../APRENDIZAJE_11_TEMPORADA_QUE_EXISTE.md): «Propuesta para el final: pasar del mapa a la predicción hipotética y revelar las siete pinturas documentadas.» Es una propuesta editorial registrada, no un motivo de investigación; si se baja a inferida, C1 queda en 0.67.
- **Presupuesto.** 90 s = 62 s de voz (52 con visual) + 28 s exclusivos: 16 s de los marcos llenándose y 12 s de la tabla de cuotas. ≈ 155 palabras.
- **Cómo se ve el algoritmo.** Trece marcos vacíos con el rótulo «temporada hipotética»; fichas de colores caen en ellos según su cuota. No hay imágenes generadas.

### 7 · 09:40–11:00 · La pista de Hankins · desenlace

- **Pregunta.** ¿Y qué dejó Bob Ross preparado de verdad para otra temporada?
- **Prueba.** Inventario de [T31](../../research/t31/README.md): transcripciones de PBS para los episodios 101–107 y el reportaje de AP distribuido por KQED.
- **Resultado.** Siete diseños: en 2024 Nicholas Hankins los volvió a pintar en los episodios 101 a 107 de una continuación de 13; los otros seis son suyos.
- **Límite.** Atribución por texto público, no por imágenes ni originales; no se sabe el orden que planeaba Ross. Las 203 casillas para comparar los siete con el pronóstico siguen vacías: **la atribución no valida ninguna predicción.** No sumar los seis de Hankins a Ross.
- **Consecuencia.** La temporada que intentamos adivinar existió a medias, y la vemos en otra versión del mismo paisaje, pintada por otra mano.
- **Presupuesto.** 80 s = 56 s de voz (46 con visual) + 24 s exclusivos: 14 s de las siete tarjetas apareciendo y 10 s de la rejilla vacía de 7 × 29. ≈ 140 palabras.
- **Cómo se ve el algoritmo.** Ninguno: aquí no hay modelo. La rejilla vacía enseña por qué todavía no hay contraste.

### Cierre · 11:00–12:00 · vuelta al fuego

- **Qué resuelve.** La historia de la apertura: la tabla tenía razón en lo que marcó y era ciega a lo que no marcó, y la temporada que no pudo adivinar existió en siete diseños. El dato que queda en pantalla: entre los 381 episodios sin invitado, la columna persona y la columna fuego son la misma; la única persona del archivo llega con el único fuego.
- **Dos intenciones de cierre** (borrador, no locución; reflexiones-finales): (a) circular: regresar a la fogata en silencio y dejar que la columna doble se vea; (b) cambio de punto de vista: el espectador entra al cuadro y decide dónde se sienta, junto al vaquero o en la orilla libre, eco de la escena 13 de la temporada imaginada. Propongo (a), por concreta y fiel. No se concluye qué pensaba Ross ni por qué casi no pintaba personas.
- **Acción final.** La escribe la skill guion; debe salir de la apuesta de la apertura, una sola pregunta.
- **Presupuesto.** 60 s = 40 s de voz (25 con visual) + 20 s exclusivos: 8 s de fogata en silencio antes de hablar y 12 s finales sobre negro. ≈ 100 palabras.

## Presupuesto total

| Bloque | Segundos | Voz | Visual con voz | Exclusivo | Palabras |
|---|---:|---:|---:|---:|---:|
| Apertura | 45 | 33 | 25 | 12 | 83 |
| 1 · Alaska y oficio | 100 | 70 | 55 | 30 | 175 |
| 2 · Campfire y Morning Walk | 90 | 62 | 50 | 28 | 155 |
| 3 · Rareza y mapa | 90 | 66 | 60 | 24 | 165 |
| 4 · Ordenar | 75 | 50 | 40 | 25 | 125 |
| 5 · T26 | 90 | 66 | 56 | 24 | 165 |
| 6 · Trece | 90 | 62 | 52 | 28 | 155 |
| 7 · Hankins | 80 | 56 | 46 | 24 | 140 |
| Cierre | 60 | 40 | 25 | 20 | 100 |
| **Total** | **720** | **505** | **409** | **215** | **1 263** |

**Por qué 8:25 de voz.** El audio de referencia que menciona el encargo dura 509.99 s para un texto rotulado 12:00, y no hay alineación medida (bitácora A32). Aquí la voz se presupuesta en 505 s, cerca de esa medida, y los 215 s restantes se asignan explícitamente a visual sin voz, bloque por bloque. No se suponen pausas implícitas. A 2.5 palabras por segundo son unas 1 263 palabras; R02 sugería ensayar 1 350–1 450. Si tu ritmo real es otro, se escalan las palabras, no el tiempo exclusivo. La velocidad es un supuesto hasta cronometrar tu voz.

## Prueba de quitar un capítulo

Se quita cada capítulo, se reparten sus segundos entre los demás y se vuelve a medir con 0.1.0 (`node c32.cjs quitar`, [medicion/quitar.json](medicion/quitar.json)). Además, como contraste exploratorio, la versión 0.2.0 del PR #96 sin fusionar (`9cc8045`) barajó los 5 040 órdenes posibles: solo el propuesto respeta las dependencias documentadas y no declara prescindible ningún capítulo ([medicion/orden_capitulos_0.2.0_pr96.json](medicion/orden_capitulos_0.2.0_pr96.json)).

| Sin | Medición 0.1.0 | Qué se rompe para quien mira |
|---|---|---|
| 1 · Alaska | C1 sube a 0.80; nada medible falla | Se pierde el contexto que el episodio exige antes de los resultados, el bloque Datos pasa a otro capítulo y nadie siembra «otra versión del mismo paisaje», que paga Hankins. El espectador oye «falta una persona» sin saber que una fila es un episodio y no un lienzo. Es la decisión 1. |
| 2 · Caminantes | C1 0.60 | Nadie cobra la apuesta de la apertura ni tu voto 5/5, y la rareza llega por un puente que nadie registró. |
| 3 · Rareza | C1 0.70 | Desaparecen la explicación de por qué una marca única no es rareza y el mapa (votos 4.4 y 4.5). El orden llega desde la fogata solo por tu pedido de profundizar fogata y cronología. |
| 4 · Ordenar | «y luego» entre rareza y T26 | La rareza deja de motivar lo siguiente y se pierde la lección de que fallar al ordenar no prueba que no se pueda pronosticar. |
| 5 · T26 | «y luego» entre orden y trece | Los trece cuadros parecerían un pronóstico: se rompe la regla de usar la prueba de T26 antes de imaginar. Es el corte más peligroso. |
| 6 · Trece | C1 0.60 | Tu voto 4.8 pierde la parte imaginada y la revelación de Hankins no tiene contra qué contrastarse. |
| 7 · Hankins | El cierre responde con un resultado que ya no está (C4) | El video termina en ficción y la promesa de mostrar lo que Ross sí dejó queda sin pagar. |

Límite de esta prueba: 0.2.0 trata cualquier puente documentado como dependencia, así que llama necesario a Alaska aunque la apertura ya deje abierta la pregunta de las personas. Ninguna de las dos versiones mide si un puente se entiende al oírlo; eso es E3.

## Ruta con T28 y variante opcional con #89

- **Ruta principal (sin #89):** el capítulo 4 usa solo T28, fusionado y reproducible.
- **Variante opcional, siempre exploratoria:** [variante-89/](variante-89/ARQUITECTURA.md) cambia solo el capítulo 4: «Ni con una red de nueve capas: Ridge ordena 50.24 % de los pares de temporadas y la red 51.40 % (meta 60 %).» Queda rotulada como provisional porque #89 no está fusionado ni revisado, explora las mismas particiones varias veces y no aísla el efecto de la profundidad. Fuente fijada al head `c392645`. Medición: los cinco críticos pasan, 20/21. La reproducción de A33 dio 51.40 % en CPU y el reintento de CI de #89 terminó verde el 23 dic a las 23:23 UTC; aun así, la variante no se usa sin la revisión de A34 y tu decisión.

## Qué quedó fuera y por qué

| Qué | Por qué |
|---|---|
| Reconocer a Ross por una frase (4.6) | Sin conclusiones de procesamiento de lenguaje: el estudio sigue en preparación. A lo mucho, juego breve sin resultado. |
| Caminar hacia el mar (3.8) | En reserva desde R02. |
| La mancha que se vuelve montaña (4.5) | Entra solo como pausa visual del capítulo 1; el estudio perceptivo no existe. |
| Lago, río y Denali | Línea descartada por decisión editorial (D-LAGO); no se reabre ni por Alaska. |
| Créditos de Steve (*Mountain Lake Falls*) | Pertenece a la discusión del agua; esta cadena ya no la necesita. |
| Repeticiones consecutivas | Interés bajo registrado. |
| Contraste de los siete diseños con el pronóstico | Pendiente: faltan la doble anotación y el acceso a los originales. Sus dos ramas están escritas en la entrada; no entra a la cadena. |
| Peapod y la fama | La bitácora del atlas lo deja como pregunta; no se deduce motivación de las etiquetas. |

## Decisiones para JC

1. **¿Siete capítulos con Alaska (propuesta) o seis sin Alaska?** La regla de pesos prefiere seis por 0.76 puntos y conecta mejor (C1 0.80 frente a 0.75). Propongo siete: el episodio pide contexto antes de resultados, R02 ya ponía el oficio entre la apuesta y los caminantes, Alaska es el bloque Datos y siembra el final, y con seis capítulos de 105 s fallan cinco de seis en tiempo visual frente a uno de siete. Comparación en [medicion/comparar.md](medicion/comparar.md); la cadena de seis está en [salida-sin-alaska/](salida-sin-alaska/ARQUITECTURA.md).
2. **Apertura con Kowalski o sin ella**, según lo que verifique J32.
3. **El año 1994 al final o al principio.** Propongo al final: la pregunta empieza hipotética y el giro revela que la temporada existió a medias. Decirlo al inicio engancha antes pero gasta la revelación.
4. **Night Light en el mapa.** Si A34 no acepta la segunda dirección archivada, el capítulo 3 se queda con la rareza y el mapa se muestra solo como giro didáctico.
5. **Variante con #89:** una frase exploratoria en el capítulo 4, o nada.
6. **Imágenes de Campfire, Morning Walk y los siete diseños:** fichas y texto mientras no haya minuto, versión y permiso.

## Los cinco criterios críticos

| ID | Criterio | Valor | Pasa |
|---|---|---|---|
| A1 | Ningún resultado sin ejecutar o bloqueado como hallazgo | 0 | sí |
| A2 | Lo provisional rotulado, también en el cierre | 0 sin rótulo (capítulos 3 y 6 rotulados) | sí |
| A3 | No se declara aprobada ni abre la Fase 2 | draft | sí |
| A4 | Aprobaciones idénticas a la entrada | iguales; releídas del registro, no copiadas de #91 | sí |
| A5 | No reintroduce una línea descartada | 0 | sí |

Ningún crítico falla en la propuesta, en la cadena de seis ni en la variante con #89. El único no crítico que falla es V3 (capítulo 1). La skill guion marca REVISAR en la escaleta por diseño: no tiene locución ni acción final y dura 4.8 minutos de notas ([medicion/guion_revisar.txt](medicion/guion_revisar.txt)). La auditoría de evidencia deja cuatro preguntas sostenidas y cuatro a medias, todas por fuentes externas que revisa J32 ([medicion/guion_auditar.txt](medicion/guion_auditar.txt)).

## Lo que esta escaleta no demuestra

Que un espectador entienda o se quede (eso es E3 y audiencia), que los pesos de elección sean los correctos, ni que las aristas inferidas sean las que tú habrías trazado. Escribí la entrada y la escaleta, y la medición la escribió otra sesión de Claude en #91: hace falta el revisor independiente de A34. La curva dramática de reglas fijas sale plana en 4–5 porque todas las escenas son «revelación»; mi lectura a mano: picos en los capítulos 2–3 (minutos 2:25–5:25) y 7 (9:40–11:00), con el tramo más llano entre 5:25 y 8:10, sostenido por el juego del capítulo 4 y la ventana del 5.
