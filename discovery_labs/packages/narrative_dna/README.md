# narrative_dna · Distribución local para AI Discovery Labs

[Procedencia](https://github.com/jcval94/ADNarrativa/tree/7cfb0ff633322c289d2de9b6170b27cd051e1e21) · [Corpus](https://github.com/jcval94/ytb_history/tree/93012658925e783544fd0ca9d527ef4eba90ed57/data/transcripts/videos) · [Índice editorial A2](https://github.com/jcval94/ytb_history/pull/72) · [Decisiones de consolidación](https://github.com/jcval94/DataCollectionMov/issues/102)

Este paquete analiza unidades, relaciones y secuencias narrativas a partir de texto. Usar su JSON como fuente de verdad. La notación y los CSV son derivados. Las etiquetas heurísticas son propuestas. No validan una hipótesis sobre retención, ni sustituyen la lectura de C1 o la evaluación humana. Solo los ejemplos sintéticos de alta confianza se usan como regresiones. Mantener separados los originales de JC, reconstrucciones, corpus externo, guiones generados, experimentos y calificaciones.

## Uso aislado

Ejecutar desde este directorio en un entorno virtual propio con Python 3.11+ y pip. La instalación resuelve las dependencias de pyproject.toml. Después, la comprobación es local. No necesita cuenta ni variables de entorno. No instalar en el entorno global ni mezclar con otra distribución de narrative-dna. Los recursos se resuelven desde este directorio. No se ofrece un wheel autónomo.

```sh
python -m pip install -e ".[dev]"
python -m pytest -q
python parity.py --probe
```

La prueba sintética compara con origin.json y no guarda texto. Para reproducir la comparación completa, proporcionar dos clones limpios de confianza en las revisiones enlazadas. El primero ejecuta el código fuente de referencia en un proceso separado. El segundo se consulta por Git, sin ejecutar el recolector.

```sh
python parity.py /ruta/ADNarrativa /ruta/ytb_history
```

El manifiesto conserva los blobs originales de los 114 archivos importados, las huellas del contenido adaptado y los 48 identificadores de video. Cada entrada apunta a data/transcripts/videos/<video_id>/<archivo> en el commit de cada repositorio. No se incluyen transcripciones, notas de usuarios ni salidas del piloto. Los valores de equivalencia del TXT comparan palabras tras normalizar espacios. JSON y JSONL se comparan por valor y orden de filas. Ninguna coincidencia concede derechos sobre texto o medios. Se conserva la procedencia sin añadir una licencia nueva.

## Límites y reversión

Los dos transportes de red están deshabilitados. Se retiró la dependencia del SDK y la lectura automática de credenciales. Permanecen las interfaces locales de pruebas y los prompts para preservar el contrato. Ejecutar solo con modelos y adjudicación apagados. No conectar a Writer, TTS ni producción. La adopción por consumidor queda fuera de A3. Para revertir una prueba basta salir de su entorno y seguir usando el origen fijado. No hubo sustitución automática de consumidores, cambios en el recolector ni aprobaciones del episodio.

## Bitácora A3 · 24 dic 2026

Responsable Astra. JC confirmó ambos destinos. Pruebas en Linux, Python 3.12.16, pytest 9.2.0 y Git 2.56.1. Sin consumo de modelos. Ver origin.json para las versiones efectivas de taxonomía, prompt y validador y los hashes de cada corrida.

1. El origen pasó 145 pruebas. El primer traslado obtuvo 144 y falló la que leía dos videos directamente del repositorio. Se conservó la verificación de prioridad de segmentos y metadatos, con tres directorios ficticios y un límite de dos. Se añadieron pruebas contra llamadas reales y para la comparación de salidas. La distribución pasó 148 pruebas.
2. El primer intento de comparar el corpus rechazó correctamente el checkout de la rama de A2. Se repitió con la revisión fijada. Coincidieron los 48 TXT normalizados, 39 archivos de segmentos disponibles, 48 archivos de anotaciones auxiliares y 39 de 48 metadatos. Los nueve metadatos diferentes están identificados por equivalent=false. No se declaran equivalentes ni se sobrescriben.
3. Tres entradas sintéticas con use_llm y use_adjudicator en false. Diez salidas por caso, incluidos JSONL de documentos, unidades, relaciones y cadenas, secuencias, informes y exportaciones. Coincidieron 30 de 30 archivos por SHA-256. Se excluye run_manifest.json por tiempos y rutas. La comprobación no mide calidad editorial ni paridad de inferencias remotas.
4. Los 50 archivos JSON y JSONL del paquete se analizaron sin errores. Ruff 0.17.8 conserva los 13 avisos UP042 en models.py del origen. Sustituir str y Enum por StrEnum cambiaría la conversión a texto y se dejó fuera de la importación. No se silenció la regla. El CI general del repositorio corre aparte de las pruebas de este paquete.

### Seguimiento de la fuente por video

En la primera exploración de unidades se consultaron campos en segundos inexistentes. Se corrigió la prueba para usar start_ms y end_ms. Al elegir la fuente más rica disponible en cada carpeta coincidieron 39 de 48 casos. Los otros nueve tienen segmentos en el corpus que faltaban en la revisión de origen. Elegirlos automáticamente cambia la segmentación. Entre ellos está iShwCkbqWyY, que en C1 sí requiere segmentos para analizar su cierre.

Para repetir el experimento A3, usar corpus.load_reference(ruta_al_clon, video_id). Comprueba el blob de la revisión fijada, conserva 39 fuentes segmentadas y nueve TXT, omite rutas privadas y anotaciones auxiliares y devuelve una referencia externa. No alimentar el cargador genérico con el directorio completo del recolector para reproducir esta muestra. Para C2 usar el índice editorial A2 con su criterio propio.

parity.py compara además texto normalizado y tiempos en milisegundos de las unidades de los 48 videos con el mismo cargador local. Paridad 48/48 al fijar fuentes. Esta comparación no abarca otros campos de los metadatos. La suite ampliada pasó 149 pruebas e incluye la regresión de selección por video.
