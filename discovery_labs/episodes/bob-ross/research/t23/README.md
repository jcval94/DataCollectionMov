# T23 · Entrega para T25, no resultados nuevos

Entrada humana: [APRENDIZAJE_04_ALCANCE_ROSS](../../storytelling/APRENDIZAJE_04_ALCANCE_ROSS.md).
Entrada técnica: [manifest.json](manifest.json) y [protocolo temporal](PROTOCOLO_TEMPORADA_32.md).
El inventario no altera ni sustituye el banco canónico o los resultados originales.

## Esquema de manifest 1.0.0

- `source_commit`: revisión de la rama de trabajo anterior a esta entrega. `files_sha256`: mapa de rutas relativas a la carpeta bob-ross a hashes SHA-256 de bytes íntegros. `dataset`: conteo de fichas, columnas, estructura temporal, banderas, discrepancias y sensibilidades. El manifiesto original del CSV especifica procedencia y CC BY 4.0 (no cubre imágenes).
- `records[]`: episodio, título literal del CSV, lista de todas sus columnas positivas y tres valores PERSON/PORTRAIT/GUEST. `video_reference` identifica la fuente; `documentary_report` indica una fuente textual adicional. `timestamp_s:null` es tiempo no comprobado, `observed_frame:false` indica que no se observó el fotograma. No confundir con ausencia visual. Las películas no se guardan ni redistribuyen.
- `votes`: selección relevante, no una segunda ronda ni el registro completo; los votos originales y textos se fijan por hash. `temporal`: parámetros del experimento hipotético, corte y métricas; leer el MD para fórmula, gates, controles y criterios. No es un archivo ejecutable de predicciones. `pca`: procedencia de auditoría y límites; usar el protocolo existente, no interpretar un archivo histórico como resultado aprobado.
- `season32_context`: referencias externas, excluidas del modelo. `permissions`: barreras explícitas; ningún cálculo nuevo, aprobación o medio descargado. Solo la decisión humana posterior vinculada a versión puede abrir el alcance. El archivo se verifica, no se altera para desbloquear un runner.

## Prueba local, sin red

Desde raíz:
```sh
python discovery_labs/episodes/bob-ross/research/t23/check_t23.py
python -m unittest discover -s discovery_labs/episodes/bob-ross/tests -p test_t23_scope.py
python discovery_labs/shared/skills/primer-espectador/replay.py discovery_labs/episodes/bob-ross/storytelling/ronda02.json --check
```
Python 3.12.16, biblioteca estándar; compatible en principio con Python ≥3.10 (no probado en otras versiones/SO). No entrenar, no simular, no evaluar S31. Los checks estructurales no validan las anotaciones visuales ni las fuentes completas; se cotejaron descripciones y reportajes el 22 dic 2026 CDMX. El minuto de los clips no está comprobado.
