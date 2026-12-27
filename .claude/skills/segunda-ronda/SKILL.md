---
name: segunda-ronda
description: Convierte los votos de JC sobre títulos y miniaturas en preferencias que se guardan, y arma otra ronda con más de lo que funcionó y opciones que no ha visto. Úsala cuando diga «ya voté», «dame nuevas opciones», «otra ronda» o «más como esa», o cuando pregunte qué le ha gustado. No la uses para la primera ronda de un episodio (`empaque`) ni para leer clics reales de YouTube.
version: 0.1.0
---

# Segunda ronda

Cada voto cuenta dos veces: decide qué sigue en este video y enseña algo para los que vienen.

`$E` = `python discovery_labs/packages/empaque/empaque.py`, desde la raíz.

**Entra:** `votos_titulos.json` o `votos_miniaturas.json` de una votación cerrada. **Sale:** `gustos.json` al día y una votación nueva, sin perder la anterior.

## Los pasos

1. Guarda los votos tal como salen de la página (colecciones `votos` y `eleccion`). Lo que dejó en blanco se queda en blanco.
2. `$E aprender CARPETA` pasa los rasgos de cada opción a [gustos.json](../../../discovery_labs/packages/empaque/gustos.json): estilo, ángulo, forma del título y voto. Repetirlo no duplica nada.
3. `$E gustos` dice qué va a favor, qué va en contra y con cuántos votos. Cuéntaselo a JC con esos números.
4. Si pidió algo con palabras, agrégalo a `pedidos` con la fecha. Un pedido suyo pesa más que cualquier promedio.
5. `$E ronda CARPETA` archiva lo votado en `ronda_N/` y escribe el pedido de la siguiente.
6. Propón de cuatro a seis opciones en `propuestas.json`, dibújalas con `miniaturas` y `fotos-reales`, y sigue con `$E seguir CARPETA`.

Desde que hay votos, los pedidos de títulos y miniaturas ya llevan lo aprendido. No hay que copiarlo a mano.

## Qué entra en la ronda nueva

| Voto | Qué se hace |
|---|---|
| Sí | Vuelve con una imagen mejor. En `cambia` va qué se prueba distinto |
| Tal vez | Vuelve solo si sabes qué le faltó |
| No | No vuelve, tampoco con otras palabras. El script la reconoce |
| Sin ver | Al menos la mitad de la ronda |

Cambia una sola cosa cuando quieras saber por qué ganó algo. Si todas las opciones llevan el mismo estilo, el voto compara títulos. Si todas llevan el mismo título, compara imágenes.

## Cuánto creerle

- `a favor` o `en contra` necesita tres votos o más. Con menos es una pista, y se dice así.
- Un estilo que va a favor ocupa al menos la mitad de las opciones. Uno que solo lleva «no» sale una vez como máximo.
- Título, ángulo y estilo cambian juntos en la primera votación: no digas que ganó el estilo si pudo ser el título.
- Es el gusto de una persona. Cuando haya clics reales, mandan los clics.

Si dijo «sí» a una sola opción y contestó todas, esa es la elegida y el informe aclara que no marcó favorita. Con varios «sí» y ninguna favorita, sigue otra ronda. No elijas por él.

## Alto

- La votación sigue abierta: no archives ni abras la clave.
- Dos rondas seguidas sin un «sí»: para, muéstrale lo que descartó y pregúntale qué no le está gustando.
- `gustos.json` es público: lleva rasgos y votos, nunca comentarios suyos ni datos personales.
