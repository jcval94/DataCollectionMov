# P02 · ¿Tendrías el cine para ti?

**16 dic 2026 · Ensayo editorial con agentes · Solo diseño.** Dos lectores imaginaron al único espectador de una sala. El registro solo cuenta boletos vendidos. Ambos entendieron la promesa y ambos imaginaron algo que los datos no garantizan. Esta diferencia importa al aplicar el [filtro piloto de #56](https://github.com/jcval94/DataCollectionMov/blob/814f3b378d99685f229d844e4331649fccde28e0/discovery_labs/shared/methodology/editorial/P02_FILTRO_INTERES.md).

**Propuesta para JC.** Conservar la lectura a ciegas y comparar cada paráfrasis con lo que mide la fuente antes de mostrar finalistas. Si una frase necesita cambiar, volver a probar esa frase sin heredar los votos. Mantener experimental el filtro.

## Prueba y resultados

Esquema ficticio de ocho cines durante dos años completos. Una fila por función con ID de película, género, cine, fecha, hora, capacidad y ventas, incluidos ceros. Sin precios, costos ni personas. No se observaron funciones reales.

Dos autores agentes independientes recibieron el mismo esquema, ejemplos de métodos (logística, k medias, PCA), una pasada y 180 palabras para tres preguntas con escena y validación. B recibió además la rúbrica de claridad, interés humano, valor del desenlace nulo y escena comprobable, mínimo 6/8 sin ceros. Se pidió aplicarla internamente, sin auditar sus notas. Dos lectores agentes sin historial vieron únicamente el contexto breve de ventas por función y los seis textos intercalados en órdenes opuestos. Reformularon cada pregunta y declararon comprensión e interés. Se contó «a medias» como falta de claridad. Cada celda muestra votos de lector 1 y lector 2, en ese orden, con 1 para sí.

| ID | Pregunta exacta | Clara | Vería | Autor |
|---|---|---|---|---|
| 1 | ¿Qué cines se parecen más por los horarios en que se llenan? | 11 | 11 | B |
| 2 | ¿Cuánto cambia el éxito de una película según el cine donde se proyecta? | 00 | 11 | A |
| 3 | ¿Podemos anticipar qué funciones se quedarán sin vender un solo boleto? | 11 | 11 | A |
| 4 | ¿El terror vende más boletos después de medianoche que justo antes? | 11 | 11 | B |
| 5 | ¿Qué tan probable es que tengas toda la sala para ti si compras un boleto? | 11 | 11 | B |
| 6 | ¿Qué cines se parecen más cuando comparamos sus ritmos de ocupación durante la semana? | 00 | 00 | A |

| Grupo | Claridad | Interés | Preguntas con dos sí en ambos criterios |
|---|---|---|---|
| A · base | 2/6 | 4/6 | 1/3 |
| B · filtro | 6/6 | 6/6 | 3/3 |

La diferencia en interés proviene entera de 1 frente a 6, dos versiones de una idea. Un lector mencionó repetición y el otro jerga. Ambos pidieron definir «éxito» en 2. En 1 aparecieron interpretaciones sobre público compartido y aglomeraciones que las ventas no permiten comprobar. La claridad declarada tampoco acredita comprensión científica.

## Segunda lectura con diseño a la vista

| ID | Contraste previsto | Decisión provisional |
|---|---|---|
| 3 | Predecir ventas cero con logística frente a frecuencia histórica por cine y franja. Entrenar en año 1 y medir precisión y sensibilidad en año 2. | Primera opción. Comprobar que los ceros no sean cancelaciones o faltantes y que haya suficientes positivos. Un pronóstico que no supera la referencia también responde la pregunta. |
| 4 | Comparar ventas en la hora anterior y posterior a medianoche para la misma película de terror, cine, noche y capacidad. Remuestrear películas, agrupando la hora posterior con la noche previa. | Condicionada a suficientes pares. Mostrar el reloj y las dos salas. Sin pares, abstenerse. No inferir efecto de la hora. |
| 5 | Entre todos los boletos vendidos, dividir los boletos de funciones con venta única entre el total vendido. Contrastar con el porcentaje de funciones con una venta y comprobar estabilidad anual. | Vetar la promesa literal. Volver a evaluar «Si eliges un boleto al azar, ¿qué tan probable es que sea el único vendido para esa función?». Una venta no prueba asistencia. |
| 1 y 6 | Agrupar perfiles de ocupación por día y franja con k medias y comprobar estabilidad entre años. | Conservar una sola versión. Precisar si se compara ocupación media o lleno total y distinguir franjas sin función de funciones con cero ventas. |
| 2 | Comparar ocupación de la misma película en sedes comunes con modelo binomial jerárquico, con y sin interacción cine-película, en funciones posteriores. | Reescribir con ocupación en lugar de éxito. No mide rentabilidad. |

**Límites.** Un autor por condición confunde autor y método. Seis textos, dos lectores artificiales y respuestas correlacionadas. Sin medición comparable de tiempo, costo o retención. La revisión técnica posterior conocía el origen. No se cumplen los requisitos para adoptar el filtro. Repetir cruzando autores entre temas, con tiempos registrados, revisión técnica ciega y lectores humanos. Comparar también cuántas preguntas sobreviven sin reformulación.

Seguimiento [#45](https://github.com/jcval94/DataCollectionMov/issues/45). Sin cambios a bancos, aprobaciones ni etapas de producción.
