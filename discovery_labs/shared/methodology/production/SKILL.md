---
name: synthetic-preview
version: 0.1.0
description: Prototipar el ritmo de un storyboard sintético, filtrar candidatos y auditar el archivo resultante.
---

# P08–10 · Previsualización en revisión

Leer explícitamente desde el coordinador. Usar para ensayar el caso sintético de bicicletas tras P03 y P05. Detener ante cambios en la evidencia o permisos. Excluir material real, atribuciones a personas, adquisiciones, clonación, aprobaciones y publicación. Conserva la separación de previsualización, decisión de medios y corte de AI-News-Daily. Implementación propia. No necesita otros repositorios.

Desde esta carpeta, con Python 3.10+, Pillow, DejaVu Sans, FFmpeg con drawtext y libx264, ffprobe y Node moderno disponibles, ejecutar sobre destinos nuevos fuera del repositorio.

```sh
python preview.py /tmp/bicis.mp4
python test.py
ffmpeg -i /tmp/bicis.mp4 -vf 'fps=1/8,scale=225:400,tile=4x2' /tmp/bicis.png
```

1. P08 lee story.demo().scenes y science.demo().ledger, comprueba dictamen, identificador y muestra. El contrato interno 0.1.0 deriva del storyboard. Cada escena tiene id, beat_id, claim_ids, texto literal, propuesta visual, [start_s,end_s) en segundos enteros estimados, corte, audio y pendientes. El JSON junto al MP4 conserva filas, hash del storyboard, tomas y QA. Sustituir el dibujo en frame sin cambiar tiempos ni IDs y regenerar. Para otro tema diseñar su propia composición y adaptar el control semántico. El piloto conserva ocho planos y dos mediciones en diez estaciones. Usa icono de bicicleta como sustituto del mapa. Los pulsos guían lectura sin simular locución.
2. P09 valida únicamente geometría original local. Para planear una búsqueda externa, anotar escena, sujeto, fecha, lugar, función y tramo, contrastar fuente primaria con archivo alternativo y verificar identidad en los fotogramas. candidate clasifica metadatos declarados. Un enlace roto equivale a faltante, una foto contextual no documenta el sujeto exacto, y un costo desconocido o permiso incierto limita la toma exacta a referencia. Un candidato exacto requiere verificación humana de URL, autor, atribución, vigencia, restricciones y costo antes de decidir. Ningún candidato externo se descarga ni se monta. Si falta un recurso, bloquear, proponer tarjeta original y repetir revisión.
3. P10 compara plan con fuente, comprueba geometría de texto y decodifica video y audio. Perfil local vertical H.264/AAC de 720×1280. Tolerancia de 100 ms para un fotograma a 12 fps más redondeo, lectura provisional de 17 caracteres/s. Señala picos de 32760 o más y segundos enteros bajo 100 en PCM de 16 bits para detectar guía perdida. No extrapolar estos umbrales a voz grabada. Un fallo bloquea la entrega. Revisar qa.technical_errors incluso si existe MP4.

## Evidencia y pendientes

2026-12-15. Tres pruebas unittest pasaron, incluido MP4 real sin audio que el control de mera existencia aceptaría. Dos renders locales de 64 segundos coincidieron en SHA-256 1bae62e8d0497317113c423ecdad75198ff364a92433b655eb316fe9f307852f. Inspección propia de un fotograma por escena en mosaico sin recortes visibles. Costo total desconocido. La comparación generativa y generalización quedan pendientes. Repetir al cambiar fuentes, dependencias o encuadre.

Antes de cualquier decisión editorial, otro revisor debe escuchar, verificar sincronía y cortes, leer en dispositivos reales, contrastar título, apertura, CTA, subtítulos, evidencia, marcas, créditos y permisos. Registrar escena, segundo, síntoma, severidad, responsable, arreglo mínimo y repetición de prueba. No hay validación de OTIO, búsqueda automática, voz ni autorización de producción. Mantener bloqueada la publicación incluso con controles técnicos en verde.
