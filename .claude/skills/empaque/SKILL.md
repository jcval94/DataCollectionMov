---
name: empaque
description: Lleva un guion de AI Discovery Labs o AI News a su título y su miniatura con scripts, desde seis ángulos distintos hasta la votación a ciegas de JC, y se detiene cuando le toca elegir a él. Úsala cuando pida títulos, miniaturas, thumbnails, portada o empaque de un episodio, comparar opciones a ciegas, leer sus votos o seguir un empaque a medias. Para dibujar las piezas usa también `miniaturas`; después de que vote, `segunda-ronda`. No publica ni sube nada a YouTube.
version: 0.2.0
---

# Empaque: título y miniatura

Un título siembra una pregunta. La miniatura agrega algo que el título no dice. Los dos se pagan dentro del guion.

`$E` = `python discovery_labs/packages/empaque/empaque.py`, desde la raíz. El detalle de cada comando está en [el README](../../../discovery_labs/packages/empaque/README.md). Las reglas de escritura son las de la skill `guion` ([oficio.md](../../../discovery_labs/packages/guion/skill/references/oficio.md), §0); aquí no se repiten.

**No usar** para escribir el guion (skill `guion`), para sacar cuadros de un video de JC (harness-video) ni para publicar.

## El camino

`$E seguir CARPETA` hace todo lo que no necesita criterio y dice a quién le toca lo siguiente. Repítelo después de cada paso.

| Paso | Quién | Qué queda |
|---|---|---|
| Congelar el guion y sus límites | script | `entrada.json` |
| Proponer seis ángulos y la línea base | modelo | `propuestas.json`, `base.json` |
| Revisar y elegir tres pares, más dos de línea base | script | `revision.json` |
| Dibujar una miniatura por opción | modelo, con `miniaturas` | `bocetos.json` y `bocetos/` |
| Armar la votación a ciegas | script | `votacion_titulos/` y la clave |
| **Elegir título e imagen** | **JC** | `votos_titulos.json` |
| Si no se quedó con una: aprender de los votos y armar otra | script y modelo, con [segunda-ronda](../segunda-ronda/SKILL.md) | `gustos.json`, `ronda_N/` |
| Proponer cuatro piezas o más para el par que ganó | modelo, con `miniaturas` | `fichas.json` |
| Dibujar y medir | script | `piezas/` |
| Lecturas y rúbrica | lectores que no lo hicieron | `lecturas.json`, `rubrica.json` |
| **Elegir la miniatura final** | **JC** | `votos_miniaturas.json` |
| Informe y entrega | script | `informe.md` y la carpeta de resultados |

Con `--modelo "COMANDO"` los pasos de modelo también corren solos: el comando recibe el pedido por la entrada estándar y devuelve JSON. Solo se detiene en las dos elecciones de JC. Sin `--modelo`, el pedido queda escrito en `pedidos/` y lo contestas tú o la IA que él use.

## Escribir los seis ángulos

1. Lee el guion completo y anota las líneas que alguien contaría en una cena. De ahí salen los ángulos, no del tema general.
2. Cada ángulo parte de un motivo distinto: persona, secreto, misterio, reto, contraste, espejo, consecuencia, anomalía, decisión o promesa. Si dos hacen la misma pregunta con otras palabras, son uno.
3. Escribe primero la pregunta que se haría alguien de 20 años que no sabe de datos. Luego el título.
4. El texto de la miniatura da el siguiente golpe: una reacción, una elección, un lugar o una cifra. Prueba de que complementa: tapa el título y la pregunta cambia.
5. Copia del guion, palabra por palabra, la línea de los primeros 30 segundos que toca la promesa y la línea que la paga. Si no existe, el ángulo no sirve o hay que avisar que falta en la apertura.
6. Prefiere promesas que se pagan en la segunda mitad y que son el hilo del video, no una anécdota.
7. Ordénalos del que más te gusta al que menos. El orden desempata.

Lee en voz alta cada título. Si suena a tarea, a boletín o a algo que ya viste cien veces, cámbialo.

## Línea base

Se pide con el mismo modelo y la misma entrada, sin esta skill, y se escribe **antes** que los ángulos. Si no hubo una sesión limpia, `autor.aislado` va en `false` y el informe lo dice.

## Votación

1. Publica la carpeta de la votación como página privada con base de datos. JC contesta en el teléfono y sus notas se guardan solas: no le pidas exportar.
2. No le digas qué viene del sistema nuevo. La clave no sale de la carpeta de trabajo; al PR va solo su huella.
3. Cuando avise, lee las colecciones `votos` y `eleccion` y guárdalas en `votos_titulos.json` o `votos_miniaturas.json`. No completes lo que dejó vacío ni inventes puntuaciones.
4. Guarda un respaldo en la misma base, colección `respaldo`, con `$E respaldar CARPETA -o respaldo.json`. La carpeta de trabajo es temporal y sin la clave los votos no se pueden abrir. En otra sesión, `$E recuperar`.
5. Título e imagen se prueban juntos. JC, 26 de diciembre de 2026: «Solo veo letras sin imagen, deben probarse ambas». Nunca le mandes un título solo, y dibuja con el mismo esmero las opciones de la línea base.

## Alto

- El guion cambió desde que se congeló: usa `nuevo` con otro ID de revisión y otra carpeta. No migres votos ni claves de la revisión anterior; conserva gustos agregados.
- La investigación no está aprobada: solo preguntas (`modo: pregunta`). El modo no se cambia para que pase un título.
- Menos de tres pares pasan las reglas después de dos correcciones: dilo y propón qué cambiar en la apertura.
- Gana la línea base: repórtalo así y no declares listo el sistema.
- Las vistas de ytb_history sirven para detectar copias. No son clics ni los predicen.

`$E entregar CARPETA` prepara el paquete mínimo tras votar; el repo es público. Conserva las rondas, votos, comentarios, claves y respaldo en privado; nunca subas las claves o los votos individuales sin permiso expreso. Nada de cara o voz de JC ni material ajeno sin autorización.
