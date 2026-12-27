---
name: miniaturas
description: Diseña y dibuja las miniaturas de un episodio de AI Discovery Labs o AI News (foto real con luz de cine, cinemático, arte contemporáneo, meme original y cartel de propaganda) como SVG editable y JPG, con medidas automáticas de lectura, contraste y color. Úsala cuando pida dibujar, componer, variar o corregir una miniatura o thumbnail, o cuando `empaque` llegue a ese paso. No la uses para elegir el título ni para piezas con la cara de JC, que salen de harness-video.
version: 0.2.0
---

# Miniaturas

Una miniatura se decide en un vistazo, a 168 píxeles. Una idea, un objeto enorme, un texto de 1 a 4 palabras.

`$E` = `python discovery_labs/packages/empaque/empaque.py`, desde la raíz.

Se usa dos veces por episodio:

| Ronda | Entra | Sale | Qué cambia entre piezas |
|---|---|---|---|
| Bocetos | cinco pares de título y texto | `bocetos.json` y `bocetos/` | todo: cada par lleva su idea y el estilo que mejor la cuenta |
| Final | el par que ganó (`eleccion_titulos.json`) | `fichas.json` y `piezas/` | la idea y el estilo; título y texto quedan fijos |

Cada pieza sale como SVG, JPG de 1280×720 y vistas de 320 y 168 px. El pedido trae lo que JC ha votado y pedido. Mientras no haya un estilo a favor, la ronda de bocetos usa cuatro distintos; cuando lo hay, ocupa al menos la mitad. No digas cuál viene de la línea base.

## Cómo pensar cada una

Lo que cambia de una pieza a otra es la **idea**, no el color.

1. Escribe cada idea en una frase antes de elegir dibujos. Cada una contesta algo distinto: qué objeto lo resume, quién reacciona, qué instante congelas, quién manda.
2. Tapa el texto. Si ya no se entiende nada, el dibujo es adorno: busca otro.
3. Tapa el título. Si la miniatura cuenta lo mismo, no agrega nada.
4. Un protagonista ocupa al menos la mitad del alto. Dos elementos como máximo, tres solo si uno va al fondo.
5. Cambia de punto de vista entre estilos: detalle, frontal, lejano y desde abajo.

| Estilo | Funciona con | Evita |
|---|---|---|
| A. Contemporáneo | un objeto solo, recortado, con mucho aire | contar una escena |
| B. Meme | alguien que reacciona a algo que está del otro lado | explicar el chiste; humor sobre lo que la entrada marca en `sin_humor` |
| C. Cinemático | algo pequeño frente a algo enorme; el segundo antes | llenar el cuadro |
| F. Foto real | el objeto exacto de la promesa, con una sola luz. Se hace con [fotos-reales](../fotos-reales/SKILL.md) | fotos genéricas de tecnología, caras conocidas |
| D. Cartel | un gesto que manda, en diagonal | estrellas, puños, banderas, soles con rayos, partidos o consignas |
| Señal | la plantilla de hoy, con el dibujo más obvio | mejorarla: es la línea base |

## bocetos.json

```json
{"autor": "…", "piezas": {
  "a1": {"estilo": "C", "idea": "…", "papel": "noche", "luz": [890, 60], "texto": ["¿CUÁL", "VISTE TÚ?"], "elementos": [{"dibujo": "caballete", "x": 890, "y": 420, "escala": 1.1}]}}}
```

Una entrada por id de par, con su `estilo` (A, B, C, D o F). Los demás campos son los de abajo.

## fichas.json

```json
{"autor": "…", "texto": ["¿CUÁL", "VISTE TÚ?"], "acento": 2,
 "piezas": {
  "A": {"idea": "…", "papel": "coral", "elementos": [{"dibujo": "moneda", "x": 960, "y": 300, "escala": 1.7, "gira": 18, "opciones": {"giro": 0.5}}]},
  "B": {"idea": "…", "papel": "amarillo", "elementos": [], "chispas": [[760, 330]]},
  "C": {"idea": "…", "papel": "noche", "luz": [900, 60], "elementos": [{"dibujo": "arbol", "lejos": true, "x": 560, "y": 450, "escala": 0.8}]},
  "D": {"idea": "…", "papel": "rojo", "elementos": []},
  "senal": {"idea": "Plantilla actual.", "elementos": [{"dibujo": "moneda"}]}}}
```

- Hacen falta `senal` y al menos cuatro piezas más. Para repetir un estilo usa otra clave: `"C2": {"estilo": "C", …}`.
- El lienzo mide 1280×720 y cada dibujo vive en una caja de 400×400 centrada en su (x, y). Con `escala` 1.5 mide 600.
- El texto va: A arriba a la izquierda, B arriba y centrado, C y D abajo a la izquierda. Deja ese lugar libre. `texto_en` (x, y, ancho, alto, tope) lo mueve.
- `espejo: true` voltea un dibujo. `colores` cambia los de uno solo.
- El pedido trae la lista de dibujos, sus opciones y los papeles. Si falta uno, agrégalo a `adl_empaque/dibujo/motivos.py` con sus opciones, o usa `capa` con trazos SVG propios para una sola pieza.

## Dibujar y corregir

`$E bocetar CARPETA` y `$E dibujar CARPETA` rechazan la pieza si el texto no se lee a 168 px, se pierde contra el fondo, tapa la esquina de la duración o se sale del margen; si hay verde, enlaces de fuera o una foto sin registrar; o si dos estilos comparten composición. Corrige la ficha, no la regla.

Después **míralas todas**, grandes y a 168 px. Las medidas no ven si un dedo parece martillo, si dos cosas se tocan feo o si el chiste no se entiende. Dos rondas de corrección como máximo; luego di qué no salió.

## Alto

- Nada de la cara o los cuadros de Bob Ross, personajes, logos ni plantillas de memes ajenas. Tampoco «al estilo de» un artista vivo.
- Una foto de fuera entra solo por `recursos.json`, con autor, página y licencia. Todo cuesta $0.
- Quien dibuja no califica: la rúbrica y las lecturas las hace otro.
