# Empaque: títulos y miniaturas

Lleva un guion a su título y su miniatura. Los scripts hacen lo mecánico, un modelo propone y JC elige a ciegas: primero el título con su imagen, las rondas que hagan falta, y después la miniatura final.

Las skills son [`empaque`](../../../.claude/skills/empaque/SKILL.md) (títulos y proceso) , [`miniaturas`](../../../.claude/skills/miniaturas/SKILL.md) (dibujo), [`fotos-reales`](../../../.claude/skills/fotos-reales/SKILL.md) y [`segunda-ronda`](../../../.claude/skills/segunda-ronda/SKILL.md). Amplía lo que ya había: las reglas de [oficio.md §0](../guion/skill/references/oficio.md), los candados de [P07](../../shared/methodology/story/SKILL.md) y la plantilla Señal de harness-video.

## Probarlo

Desde la raíz, sin red ni llaves. Recorre todo con un episodio inventado, incluidas dos votaciones de mentira:

```sh
python discovery_labs/packages/empaque/empaque.py demo tmp/empaque/demo
python -m unittest discovery_labs/tests/test_empaque.py
```

Necesita lo de `discovery_labs/requirements.txt` (usa Pillow y fontTools, que llegan con matplotlib) y un conversor de SVG: `rsvg-convert` (paquete `librsvg2-bin`), Inkscape o Chrome. Sin conversor salen los SVG y el proceso se detiene antes de votar. Las pruebas de imagen se omiten.

## Un episodio

```sh
E="python discovery_labs/packages/empaque/empaque.py"
$E nuevo RUTA/guion.md tmp/empaque/EPISODIO --ficha discovery_labs/packages/empaque/pilotos/EPISODIO.json
$E seguir tmp/empaque/EPISODIO --corpus ../ytb_history/data/analytics/formats/videos/latest/latest_title_metrics.csv
```

Repite `seguir` después de cada paso. Dice qué hizo y a quién le toca: al modelo, a JC o a los lectores. Las salidas son 0 (terminado), 2 (hay que corregir) y 3 (le toca a alguien).

**Que corra solo.** Con `--modelo "COMANDO"` también hace los pasos de modelo. El comando recibe el pedido por la entrada estándar y devuelve JSON. Si algo no pasa las reglas, le devuelve los errores hasta dos veces. Solo se detiene cuando le toca votar a JC. El paquete no trae ningún modelo ni llave, y el gasto es de quien conecta el comando.

### Ross: versión editorial actual

El piloto anterior `bob-ross-fec01` se conserva para reproducir sus rondas y aprender gustos, no como guion vigente. Para el guion que eligió JC (#127):

```sh
E="python discovery_labs/packages/empaque/empaque.py"
$E nuevo discovery_labs/episodes/bob-ross/storytelling/antefuturo/guion.md tmp/empaque/bob-ross-antefuturo --ficha discovery_labs/packages/empaque/pilotos/bob-ross-antefuturo.json
$E seguir tmp/empaque/bob-ross-antefuturo
```

Usa un ID y carpeta nuevos. No migres votos, claves ni elecciones de FEC01 a este guion; `gustos.json` conserva los rasgos históricos. `nuevo` rechaza carpetas de otra revisión o con una ronda iniciada. No regeneres una votación abierta. La lectura `bloques_narrados` mantiene los IDs del original y excluye las acotaciones de montaje en cursiva y los encabezados; los tiempos son estimaciones de locución sin duración de las pausas ni de los planos. La pregunta explícita de creatividad llega después de los 30 s; no relajar el criterio ni reescribir el guion sin JC. Sí se puede explorar una promesa temática ligada a la perfección y al tiempo en la introducción, sin adelantar el giro final. Ver [verificación de cambio de versión](VERIFICACION_ANTEFUTURO.md).

**La ficha** (`pilotos/*.json`) fija versión, SHA-256, vetos y cuidados. Sin ficha, `nuevo` toma los del guion: si hay afirmaciones en borrador, solo admite preguntas. Para AI News agrega `--plan episode_plan.json` y toma de ahí lo que está prohibido afirmar.

**Título e imagen van juntos.** Cada opción de la primera votación lleva su miniatura; el script no arma una con títulos solos.

**Votar varios episodios juntos:** `$E votar titulos CARPETA1 CARPETA2 -o PAGINA`. Publica la carpeta como página privada con base de datos. Las respuestas quedan en las colecciones `votos` y `eleccion`; guárdalas así, tal como salen, en `votos_titulos.json` de cada carpeta.

**Aprender y repetir.** Cada votación cerrada alimenta la siguiente:

```sh
$E aprender CARPETA    # estilo, ángulo, forma y voto → gustos.json
$E gustos              # qué va a favor y con cuántos votos
$E ronda CARPETA       # archiva lo votado y pide opciones nuevas
```

Con tres votos o más, un estilo que gana ocupa al menos la mitad de las opciones y uno que solo lleva «no» sale una vez como máximo. La línea base se pide sin nada de esto.

**Fotos reales.** `recursos.json` anota autor, licencia, página y huella visual. El archivo no va a Git: `$E fotos bajar` lo trae y comprueba que sea el mismo. Es el único comando que usa red.

## Qué revisa cada script

| Archivo | Hace |
|---|---|
| `entrada.py` | Congela guion, versión y límites. Se detiene si algo cambió |
| `reglas.py` | Largo, palabras, repetición, etiquetas internas, clichés, palabras de P07, cifras, vetos, copias y que la promesa se toque antes de 30 s y se pague |
| `pedidos.py` | Escribe cada pedido y, si hay modelo, lo llama y anota duración y huellas |
| `votacion.py` | Página a ciegas, clave sellada y lectura de votos |
| `rondas.py` | Aprende de los votos, reparte estilos, archiva una ronda y revisa la siguiente |
| `fotos.py` | Registro de fotos: licencia, autor, página y huella |
| `dibujo/` | 21 dibujos propios, cuatro estilos dibujados, la foto con luz de cine, la plantilla Señal y las medidas de lectura, contraste, color y parecido |
| `proceso.py` | Encadena todo, suma la rúbrica, escribe el informe y prepara la entrega |

Las opciones salen de `bocetos.json` y las piezas finales de `fichas.json`. Para cambiar una, edita su ficha y vuelve a correr `bocetar` o `dibujar`. El texto va convertido en trazos para que se vea igual en cualquier equipo.

## Límites

- Las reglas atrapan errores, no eligen buenos títulos. Las medidas no ven si un dibujo es feo.
- Dos episodios y un juez son un piloto. No predicen clics, y las vistas de ytb_history tampoco.
- En la primera votación cambian el título y la imagen a la vez: se sabe qué opción gana, no si fue por el título o por el dibujo.
- `gustos.json` es el gusto de una persona sobre pocas piezas. Inclina las opciones, no predice clics.
- Las miniaturas finales cambian de estilo y de idea a la vez: se sabe qué pieza gana, no qué estilo es mejor.
- El origen se oculta, pero JC puede reconocer la plantilla Señal.
- La línea base solo es justa si se pide en una sesión limpia. El informe dice si no lo fue.
- Todo sale en estado `draft`. Aprobar y publicar es de JC.

## Qué va al repo

Las carpetas de trabajo viven en `tmp/`, fuera de Git. `respaldar` guarda lo necesario para seguir en otro equipo y `recuperar` lo rehace; el respaldo trae la clave, así que va a la base privada de la votación, nunca al repo. Después de votar, `$E entregar CARPETA` prepara una exportación pública mínima de episodios reales: entrada, pieza elegida, `packaging.json` (contrato P07) y huellas. No copia opciones descartadas, comentarios, votos, claves, informe privado ni lecturas. La carpeta de trabajo conserva el informe y las elecciones; respáldalos de forma privada. El ejemplo sintético sí exporta todo para probar reproducibilidad. Revisar derechos y privacidad antes de publicar siquiera la carpeta mínima; una elección no es autorización de difusión.

Letra: Plus Jakarta Sans, licencia OFL en `fuentes/`. Los dibujos son originales del proyecto. Las fotos son de sus autores, con la licencia que dice `recursos.json`; el informe de cada episodio las acredita.

## AI News: adaptador propuesto

No está conectado. Después del piloto, `production_script.md` puede traer `titulo:` y `miniatura:` desde `packaging.json`, y su validador puede llamar a `reglas.revisar` con el `episode_plan.json` del día. Cambiar el productor recurrente necesita el visto bueno de JC.
