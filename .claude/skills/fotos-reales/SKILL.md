---
name: fotos-reales
description: Busca una foto real muy relacionada con la promesa de un título, comprueba su licencia, la registra y la convierte en miniatura con luz de cine (estilo F). Úsala cuando pida multimedia real, fotos, imágenes de archivo o stock para una miniatura, o cuando `miniaturas` necesite una foto. No la uses para fotos de famosos, para la cara de JC ni para conseguir b-roll del video.
version: 0.1.0
---

# Fotos reales

JC, 27 de diciembre de 2026: «Sugiero que uses multimedia real si es posible o imágenes o algo así muy relacionado». Una foto real vale por lo concreta que es. Una foto genérica de tecnología vale menos que un dibujo propio.

`$E` = `python discovery_labs/packages/empaque/empaque.py`, desde la raíz.

**Entra:** un par de título y texto con su idea visual. **Sale:** la foto en `recursos.json` y una ficha de estilo F en `bocetos.json` o `fichas.json`.

## Encontrarla

1. Escribe el objeto o el instante de la promesa, no el tema. «Una IA que falla en el relevo» es una mano con una estafeta, no un cerebro azul.
2. Busca dos o tres maneras de decirlo en inglés. `$E fotos buscar "lighthouse night"` da las direcciones con los filtros puestos.
3. Prefiere un protagonista grande, luz de un solo lado y un hueco oscuro para el texto. Horizontal, de 1200 px o más.
4. Pregunta de control: sin leer nada, ¿alguien adivina de qué trata? Si no, busca otra.

## Comprobar la licencia

Lee la página de **esa** foto, no la del sitio. Sirven Unsplash License, Pexels License, CC0, dominio público, CC BY, CC BY-SA y lo que sea propio de JC. «Unsplash+», «Sponsored» y Getty no sirven. La licencia cubre la foto, no lo que sale en ella: marcas, cuadros, carteles y caras se tapan, se recortan o se descarta la foto.

```sh
$E fotos registrar faro descarga.jpg --autor "Nombre" --licencia "Unsplash License" --pagina "https://…" --imagen "https://…" --cuidado "Es el faro de Kermorvan, no el cuadro."
$E fotos revisar    # qué hay, qué falta y con qué licencia
$E fotos bajar      # en otro equipo: trae las que falten y comprueba que sean las mismas
```

El archivo se queda en `tmp/empaque/fotos/`, fuera de Git. Al repo van el autor, la licencia, la página y la huella visual. Si tu entorno no puede bajar la imagen, pídele el archivo a JC; no busques otro camino.

## Componerla

```json
"c5": {"estilo": "F", "idea": "…", "texto": ["¿Y ESO", "QUÉ ES?"], "texto_en": {"x": 60, "y": 412, "ancho": 520, "alto": 250},
       "foto": "faro", "recorte": [190, 10, 1150], "luz": {"x": 790, "y": 230, "rx": 560, "ry": 300, "dentro": 1.5, "fuera": 0.5}}
```

| Campo | Qué hace | Unidades |
|---|---|---|
| `recorte` | x, y y ancho; el alto sale solo (16:9) | píxeles de la foto |
| `insertar` | pone otra foto registrada en un `cuadro` de cuatro esquinas, con `efecto` `oleo` o `tele` | píxeles de la foto |
| `letreros` | reescribe un letrero en español sobre su propio papel | píxeles de la foto |
| `sombras`, `difuminar`, `clonar` | apagan una zona, borran una marca o tapan algo con otra parte de la misma foto | píxeles de la foto |
| `luz` | el foco: centro, radios y brillo `dentro` y `fuera` | lienzo de 1280×720 |
| `haz`, `anillo` | un rayo desde arriba o un círculo que señala. Uno de los dos, no ambos por costumbre | lienzo de 1280×720 |
| `saturacion`, `contraste`, `tono`, `velo` | color y sombra detrás del texto | factores |

La receta que le ha gustado a JC: una sola luz, lo demás casi negro, un objeto enorme, texto blanco con el último renglón en ámbar.

## Alto

- Nada de fotos de Bob Ross ni de otra persona conocida, aunque sean de dominio público. Tampoco sus cuadros, ni nada que se presente como uno: un paisaje de relleno lleva su aviso en `cuidado`.
- La foto no puede afirmar algo falso. Si no es el objeto del que habla el guion, escríbelo en `cuidado` y en `riesgo`.
- No inventes el autor ni la licencia. Sin página comprobable, no se registra.
- Mira la pieza a tamaño completo antes de votar: los parches y los bordes no los ve ninguna prueba.
