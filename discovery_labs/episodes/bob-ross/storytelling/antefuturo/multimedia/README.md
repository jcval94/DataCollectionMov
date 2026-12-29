# Biblioteca multimedia ampliada · El universo de Bob Ross · Antefuturo perfecto

29 de diciembre de 2026. Amplía el traspaso de Jake ([PR #133](https://github.com/jcval94/DataCollectionMov/pull/133)) para el [guion vigente](../guion.md) (#127). No cambia el guion, la investigación, los votos, T19/T20 ni las aprobaciones. No es aprobación de publicación.

**Archivos:** [carpeta privada en Drive](https://drive.google.com/drive/folders/1glx4ZqvqRrGesuRUy9FEHnN-PKPzMmN8), dentro de la carpeta de multimedia de JC. Git guarda solo documentos, manifiesto y el código que regenera todo; ningún video, audio ni imagen.

## Resumen
- **117 archivos nuevos listos para editar:** 78 clips de video 1920×1080 a 30 fps (11.5 min en total), 1 capa ProRes 4444 con transparencia (más sus 2 fotogramas PNG), 9 rótulos PNG con transparencia y 27 audios de 48 kHz y 24 bits (7.3 min; los 8 más largos en FLAC sin pérdida porque el conector de Drive no sube más de 7 MB por archivo).
- **0 de los 15 originales pendientes recuperados.** Todos siguen bloqueados por derechos de Bob Ross Inc., PBS o APT, o por falta de una foto verificable. Detalle en [ORIGINALES_PENDIENTES.md](ORIGINALES_PENDIENTES.md).
- **Cobertura:** 784 de 962 segundos estimados del guion (82 %) tienen al menos un clip asignado. Las escenas más débiles son B15 (43 %), B02 (51 %), B05 (62 %) y B12 (66 %).
- Todo lo nuevo es propio: generado con código a partir de los datos reales del episodio, tipografía y colores de la marca A · Sobria, o sintetizado. Sin música protegida, sin voz clonada, sin servicios de pago.

## Qué hay y cómo distinguirlo
| Carpeta | Tipo | Publicable |
|---|---|---|
| `04_propios_animaciones/` con tag PROPIO_DATOS (20) | Gráficas animadas con datos reales: 403 fichas, tabla de Hickey, mapa PCA y sus ejes, k-medoides, anomalías, red neuronal, temporada 32 | Pendiente: las cifras de investigación no tienen RESEARCH_APPROVED |
| `04_propios_animaciones/` tipografía, ilustración por código y animación (52) | Textos cinéticos del discurso, paisajes, fogata, faro, nieve, mar, placa de plaza con pantalla verde, teléfono, correo, cartelas | Sí, propio, con tu revisión editorial |
| `04_propios_animaciones/` gráficas simuladas (2) | Prueba de estrés financiera y aseguradora, rotuladas «Datos simulados» | Sí, propio |
| `03_ilustraciones_ia/` (4) | Movimiento lento sobre las 4 escenas IA ya entregadas, con «Recreación con IA · no es material de archivo» quemado. Fuente 1672×941 escalada: no es 1080p nativo | No por defecto: parecido de Bob Ross y de Nicholas Hankins |
| `05_propios_audio/` (27) | Respuesta al impulso de plaza para la locución, drones, marcha solemne propia, dos músicas propias, fogata, olas, viento, faro, moneda, servidores, tecleo, cortes y golpes | Sí, propio |
| `06_rotulos_plantillas/` (9) | Rótulos obligatorios y créditos de pantalla con transparencia | Sí, propio |

Lo anterior de Jake (8 recreaciones de paisaje, fogata real, maratón, foto del museo y foto de Alaska) **sigue en sus ZIP de la carpeta madre**, sin cambios. El manifiesto los lista con su SHA para que la cobertura los cuente, pero no se reempaquetaron porque el conector de Drive no baja archivos de más de 10 MB.

## Los más útiles para empezar
- `B04_403_fichas_solo_una_encendida.mp4`: zoom de Campfire a las 403 fichas reales; solo una queda encendida.
- `B07_mapa_puntos_cardinales.mp4`, `B07_mapa_se_inclina_arriba_abajo.mp4`, `B07_quinto_eje_sol_lagos_construcciones.mp4`: el universo de Bob con el PCA real de 381 cuadros; los ejes coinciden con lo que narra el guion.
- `B08_k_medoides_centro_del_universo.mp4`: el empate real Meadow Lake / Tranquil Valley (0.624).
- `B09_anomalias_top10_night_light.mp4`: las dos listas reales con Night Light primero.
- `B02_red_neuronal_nueve_capas_51_4.mp4` + `B02_subida_tension_8s.wav` + `B02_moneda_aguila_o_sol.mp4`: la secuencia «grandes ligas → 51,4 % → águila o sol».
- `INTRO_plaza_inmensa_pantalla_gigante_PLACA_VERDE.mp4` + `INTRO_plaza_inmensa_respuesta_impulso_IR.wav`: la plaza del discurso; en Fairlight o con `ffmpeg -af afir` la IR hace que tu voz suene en la plaza sin clonar a nadie.

## Cobertura por escena
Segundos estimados a 2.5 palabras por segundo más 2 s por indicación de montaje; un clip cuenta en varias escenas cuando el guion vuelve a la misma imagen.

| Escena | Seg. estimados | Seg. de video asignado | Cobertura | Videos | Imágenes | Audios |
|---|---:|---:|---:|---:|---:|---:|
| INTRO | 77 | 110 | 100% | 13 | 0 | 7 |
| B01 | 57 | 75 | 100% | 9 | 1 | 4 |
| B02 | 124 | 63 | 51% | 8 | 2 | 6 |
| B03 | 45 | 36 | 80% | 4 | 1 | 3 |
| B04 | 31 | 46 | 100% | 5 | 1 | 4 |
| B05 | 25 | 16 | 62% | 2 | 0 | 1 |
| B06 | 38 | 35 | 92% | 3 | 0 | 3 |
| B07 | 54 | 69 | 100% | 6 | 0 | 6 |
| B08 | 47 | 36 | 77% | 5 | 2 | 3 |
| B09 | 63 | 55 | 87% | 5 | 2 | 5 |
| B10 | 18 | 14 | 78% | 1 | 1 | 3 |
| B11 | 34 | 56 | 100% | 6 | 0 | 2 |
| B12 | 61 | 40 | 66% | 4 | 0 | 3 |
| B13 | 22 | 18 | 82% | 2 | 1 | 3 |
| B14 | 34 | 58 | 100% | 6 | 0 | 1 |
| B15 | 59 | 26 | 43% | 3 | 4 | 3 |
| B16 | 3 | 3 | 100% | 1 | 0 | 2 |
| B17 | 62 | 109 | 100% | 11 | 1 | 3 |
| B18 | 82 | 68 | 82% | 8 | 1 | 3 |
| CREDITOS | 26 | 55 | 100% | 6 | 1 | 4 |

Reporte visual con miniaturas de cada recurso: `COBERTURA.html` en Drive.

## Fallos y causas
1. **15 originales sin recuperar**: derechos de terceros (ver tabla).
2. **ZIP grandes sin abrir aquí**: Ross_Recreaciones_IA.zip y Ross_Multimedia_Final.zip superan el límite de 10 MB del conector. `gen/preparar_en_equipo_de_jc.py` comprueba su SHA y crea en tu equipo los clips de movimiento de las 8 recreaciones (incluidos «del fuego al árbol» de Campfire y el acercamiento a los caminantes de Morning Walk).
3. **Red bloqueada**: desde este entorno solo hay salida a GitHub y PyPI. No se buscó B-roll en bancos de imágenes porque no abren; el B-roll se resolvió con recursos propios.
4. **B13 y B15 dependen de tus 13 imágenes privadas**, que no están en la carpeta de Drive.
5. **Audios sin escucha humana**: solo espectrograma, sonoridad y picos.

## Rótulos obligatorios
- Escenas y paisajes IA: «Recreación con IA · no es material de archivo» o «… no es la obra original».
- Ilustraciones por código: «Ilustración generada por código · no es una obra de Bob Ross» (ya va en cada clip).
- Gráficas con datos: crédito a Walt Hickey · FiveThirtyEight (CC BY 4.0), ya va en cada clip.
- B10 «Dios creó un día que andaba de muy buen humor» es paráfrasis del guion: no ponerla en pantalla entre comillas como cita textual de Bob.

## Carpetas en Drive

- [Raíz de la biblioteca](https://drive.google.com/drive/folders/1glx4ZqvqRrGesuRUy9FEHnN-PKPzMmN8): este README, manifiesto, cobertura, `COBERTURA.html` y `cobertura_por_escena.png`.
- [03 · Ilustraciones IA con movimiento](https://drive.google.com/drive/folders/1LB5HqOnlo6rB8tfb1tshsjhfUJyzzzri)
- [04 · Animaciones propias](https://drive.google.com/drive/folders/1wENySlapsr3ZVk-Lw_ScGK5KplyYR9LL)
- [05 · Audio propio](https://drive.google.com/drive/folders/1guM1Jc9d4h7Q-m7xBQBdGvDeTmuf4jIO)
- [06 · Rótulos y plantillas](https://drive.google.com/drive/folders/1RYrygh4HJGCn100RPS-YPos9mcX1dNR-)
- [07 · ZIP completo en 21 partes](https://drive.google.com/drive/folders/1ASl132JZga6ZmzDUIhClUF2qEw4_edkT): unir con [UNIR_PARTES_ZIP.md](UNIR_PARTES_ZIP.md) y comprobar con [SHA256SUMS_ZIP_PARTES.txt](SHA256SUMS_ZIP_PARTES.txt). El ZIP unido mide 132,539,080 bytes, SHA-256 `a9dc855d894fb59b4078eacb47e765272e6f3216ec7ce6a6f725e238f370290d`. La capa ProRes con transparencia (50 MB) solo viaja dentro del ZIP.
- [08 · Verificación](https://drive.google.com/drive/folders/1J4I-1zc795O5q8L2eSaDFxYZQaxi_7nQ): hojas de contacto de cada clip (20, 55 y 92 %), espectrogramas y `audio_qa.json`.

Las carpetas son privadas de JC; nadie más tiene acceso por este PR.

## Prueba desde un clon

Desde un clon con solo archivos versionados (29 dic 2026, Python 3.13, numpy 2.5.3, scipy 1.18.1, pillow 13.0.0, ffmpeg 6.1): `escenas_guion.py` divide `../guion.md` en 20 escenas que suman 962 s estimados; `datos.py` lee 403 filas de `data/elements-by-episode.csv`; `lib.render` produce un clip de prueba de 1 s a 1920×1080 y 30 fps sin las fuentes de marca. No se volvió a renderizar la biblioteca completa desde el clon.

## Reproducir
Desde la raíz del repositorio, Python 3.11 o superior y ffmpeg 6 en el PATH:

```sh
python -m pip install numpy==2.5.3 scipy==1.18.1 pillow==13.0.0
cd discovery_labs/episodes/bob-ross/storytelling/antefuturo/multimedia/gen
export ROSS_SALIDA=/ruta/nueva/salida ROSS_ESCENAS_IA=/ruta/a/Ross_Escenas_IA ROSS_FUENTES=/ruta/a/fuentes
python -I anim_datos.py && python -I anim_escenas.py && python -I anim_extra.py && python -I anim_extra2.py && python -I audio.py
python -I qa_audio.py "$ROSS_SALIDA/05_propios_audio" espectrogramas.jpg audio_qa.json
python -I manifiesto.py "$ROSS_SALIDA" ../ audio_qa.json
```

Las fuentes de marca (Plus Jakarta Sans, JetBrains Mono, Fraunces; licencia OFL) están en la carpeta de marca de harness-video; sin ellas se usa la tipografía por defecto. Los hashes de video pueden variar entre versiones de ffmpeg; los audios y los datos son deterministas con las mismas versiones.
