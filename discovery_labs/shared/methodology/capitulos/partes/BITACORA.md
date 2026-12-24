# Bitácora de C2

Encargo: [#102](https://github.com/jcval94/DataCollectionMov/issues/102). Base: `c8b6407a`. 24 de diciembre de 2026.

## Orden aplicado

`capitulos` 0.2.0 → `partes` 0.1.0 → lectura independiente → abrir la clave. Se ejecutaron los dos primeros. Las huellas están en `ejemplos/ross/salida/registro.json`.

`partes` va antes del guion y lee la arquitectura que entrega `capitulos`. Añadir los rótulos después del guion sería otra prueba.

## Decisiones

| Decisión | Motivo |
|---|---|
| Cuatro cortes: 1–2, 3–4, 5–6 y 7 | La pregunta cambia de quién está en los cuadros, a dónde y cuándo caen, a qué vendría después, a qué dejó Ross |
| Tres segundos por corte, tomados de la imagen sin voz | El total sigue en 12:00 en las dos |
| Dar el mismo aire a la versión sin anuncio | Si no, también cambiaría el ritmo |
| «Otra mano» para la parte final | No adelanta quién es ni cuántos diseños hay |
| La mirada de Hankins en las dos versiones | Es fija. Viene de una nota de JC a un guion generado (R1-05), no de una imagen comprobada |
| «Salió primero», no «pintó primero» | Los datos ordenan emisiones |

## Qué se tomó de cada referencia

- **Polarización** y **El negocio del odio**: cerrar a medias, dejar algo pendiente, cortar y cambiar de lugar o de persona.
- **Perros**: volver a la escena inicial en el final.
- **Internet**, como control: el giro que más importa funciona sin rótulo. Por eso hay versión sin anuncio.
- **JC-001** y **JC-002**: explicar antes de nombrar y dejar que un fracaso abra la siguiente pregunta.

## Comprobado

- Las dos lecturas tienen las mismas líneas. Difieren en los cuatro cortes y en el código del título.
- Las ocho transiciones de Ross se leen sin rótulo.
- Ross conserva los siete capítulos y los segundos de C32.
- `guion.py mapa` da GO en las dos versiones. `revisar` pide una llamada a la acción y `auditar` avisa que las afirmaciones siguen en borrador. Pasa igual en ambas y es correcto: todavía no es un guion.
- El control atrapó dos fallas al escribir: un título del caso sintético adelantaba la respuesta y una transición no se sostenía sin rótulo. Se corrigió el texto.

## No comprobado

- **Nadie ha leído todavía las versiones a ciegas.** No hay resultado sobre cuál funciona mejor.
- La lectura es un resumen por bloques. Leída en voz alta dura menos de 12 minutos; el tiempo restante está asignado, no grabado.
- La versión sin anuncio muestra tres segundos de imagen en cada corte. Mide el anuncio dicho, no la división en sí.
- Autor y revisor son el mismo. Falta revisión independiente.
- El CI existente no ejecuta `partes/test.cjs`. Está fuera de los archivos autorizados para C2. Falta una línea en `capitulos/test.cjs` o en `portability_smoke.py`.
- Las cinco decisiones de A34 siguen en manos de JC. Si cambia una cifra, cambia la entrada de C32 y se vuelve a construir.
