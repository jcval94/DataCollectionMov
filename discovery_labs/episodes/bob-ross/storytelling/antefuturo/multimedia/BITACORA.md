# Bitácora de búsqueda y producción · 29 de diciembre de 2026

Encargo de JC del 29 dic: completar la biblioteca multimedia de «El universo de Bob Ross: Antefuturo perfecto» partiendo del traspaso de Jake (PR #133), el guion (#127, en main), el issue #65, la carpeta de Drive y AI-News-Daily #137, #139 y #140.

## Lo que se leyó
- `MULTIMEDIA_STATUS.md` (rama `docs/ross-multimedia-handoff-20261229`), `AGENTS.md` raíz, de `discovery_labs/` y del episodio, `guion.md` (SHA LF 91d12879…), `cadena.json`, `RECETA.md`.
- Drive: `INDICE_MONTAJE_ROSS.md` y `Ross_Escenas_IA.zip` descargados; SHA-256 del ZIP coincide (658f4fb8…) y los 4 PNG coinciden con su manifiesto.
- `Ross_Recreaciones_IA.zip` (20.9 MB) y `Ross_Multimedia_Final.zip` (55.9 MB): **el conector de Drive se negó a bajarlos por el límite de 10 MB**. No se re-verificaron; sus fichas siguen siendo las de la entrega anterior.
- AI-News-Daily #137 (benchmark de 15 referencias, fusionado), #139 (C-MEDIA-01, 26 escenas de otro guion) y #140 (workflow manual de ese experimento). No se reutilizó el workflow: está atado a las escenas `sNN` de su experimento y la consigna era no modificar su productor.
- Resultados versionados usados por las gráficas: `data/elements-by-episode.csv` (FiveThirtyEight, CC BY 4.0), `research/t25/pca.py` (receta de familias), `research/t25/results/temporal_scenario32.csv`, `research/t30/results/report.json`, `research/deep_order/BITACORA.md`, `research/season32/Temporada_32_Bob_Ross.md`, `research/t31/README.md`.

## Red desde este entorno
Prueba del 29 dic, 21:00 UTC, con `curl`: solo responden `pypi.org` y `raw.githubusercontent.com`. Wikimedia Commons, upload.wikimedia.org, Internet Archive, Pexels, Pixabay, NASA, Openverse, LOC, NARA, Freesound, YouTube, Vimeo, Flickr, Europeana, Smithsonian, PBS, TwoInchBrush y otros devuelven 403 del proxy («this session's network settings don't allow this host»). La herramienta web de lectura tampoco abrió fichas de Commons (url_not_found). No se intentó rodearlo con CI, espejos ni cachés.

## Búsquedas nuevas (herramienta de búsqueda web, 29 dic)
| Consulta | Fuente nueva | Respuesta | Decisión |
|---|---|---|---|
| Smithsonian NMAH + Bob Ross | si.edu objetos nmah_1927417, nmah_1934941, nmah_1934706, nmah_1934833 | Paleta (ficha no legible), caja de brochas y espátula con su nombre e imagen «Usage Conditions Apply», estudio de *On a Clear Day* 1988 con «Usage Conditions Apply», libro para colorear con metadatos CC0 sin imagen | REFERENCIA para caballete y brocha; no descargable como libre |
| Commons, categoría Bob Ross | `File:Bob_Ross.JPG`, `File:NYCC_2016_-_Bob_Ross_(29928309850).jpg`, Muncie | Fichas no legibles desde aquí | Revisar en el navegador de JC |
| af.mil / Eielson + Bob Ross | af.mil, eielson.af.mil | Resultados de otros artistas y aviones | Sin material nuevo de Ross |
| Hankins 2024, foto de prensa | AP vía NBC, Fox, KSL, Boston.com | Fotos de agencia con derechos | Descartado |
| Fundadores (Kowalski) | NPR 2016, Mental Floss, CBC | Fotos de prensa de terceros | Descartado; cartela tipográfica |
| Peapod, foto con licencia | Hachette (libro), prensa | Derechos editoriales | Descartado; escena IA |
| Voz de Bob, Internet Archive | blog.archive.org, NPR, KQED | Ninguna grabación de Bob con licencia abierta | Descartado; ambiente propio |

## Producción propia
Todo lo nuevo se generó con código en esta sesión (Python 3.13, numpy 2.5.3, scipy 1.18.1, pillow 13.0.0, ffmpeg 6.1): 78 clips de video 1920×1080 a 30 fps, 1 capa ProRes 4444 con transparencia, 9 rótulos PNG con transparencia y 27 audios WAV 48 kHz 24 bits. Ninguno usa muestras, música, voz ni imágenes de terceros, salvo las 4 escenas IA ya entregadas a JC, a las que solo se les añadió movimiento y el rótulo obligatorio. Sin servicios de pago (no se usó ElevenLabs ni generadores de imagen).

## Verificación
- Video: hoja de contactos con fotogramas al 20, 55 y 92 % de cada clip (`qa/hojas/`), revisada a ojo. Se corrigieron: posición de «Producir», etiquetas encimadas del mapa y de las líneas de tiempo, silueta del vaquero invisible, símbolo ✓ sin glifo, títulos encimados en los 13 lienzos y ejes cortados en B06.
- Audio: espectrograma de cada archivo (`qa/espectrogramas.jpg`), sonoridad integrada y pico real (`qa/audio_qa.json`). Se rehízo el barrido de aire y el viento porque el espectrograma mostraba cortes por bloques. **Ninguna persona escuchó los audios.**
- SHA-256, resolución, duración y fps de cada archivo en `manifest.csv`.
