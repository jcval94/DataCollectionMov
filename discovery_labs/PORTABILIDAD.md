# Portabilidad de AI Discovery Labs

Este documento acompaña el [flujo de investigación y guion](README.md); no lo reemplaza. Empieza aquí para reconstruir el laboratorio sin un agente, chat o computadora previa. La [auditoría](PORTABILITY_AUDIT.md) registra evidencia y límites. El alcance de prueba es AI Discovery Labs y su servicio didáctico Ross; el histórico de movilidad comparte repositorio, no entorno.

## Reconstruir el flujo principal

Python **3.12**, Git y Node **20 o posterior**. Se usó Debian 13 x86_64, Python 3.12.16, pip 26.3, Git 2.56.1 y Node 24.24.0. No hay npm install, compilación de frontend, migraciones, GPU ni servicio residente para V3. Python usa wheels; en una plataforma sin wheel compatible, usa WSL 2 o Linux x86_64. Reserva orientativamente **6 GiB de disco** para checkout completo, entorno, navegador y salidas, **2 CPU / 4 GiB RAM** como punto inicial (no es un mínimo medido). Una auditoría que conserva dos clones requiere más disco.

```bash
git clone https://github.com/jcval94/DataCollectionMov.git
cd DataCollectionMov
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r discovery_labs/requirements-ci.txt -c discovery_labs/constraints-ci-py312.txt
python discovery_labs/scripts/portability_smoke.py
```

Windows PowerShell: sustituye la creación/activación por `py -3.12 -m venv .venv` y usa `& .\.venv\Scripts\python.exe` en vez de `python` si no quieres activar. macOS y WSL siguen los comandos POSIX. Python 3.12 y las versiones transitivas están fijadas para el perfil de pruebas; no equivalen a un archivo de hashes de wheels ni a un lock del repo raíz. Windows, WSL y macOS no se ejecutaron en la auditoría local. La nueva tarea de CI comprueba la ficha multiplataforma, no todo V3.

`--doctor` comprueba los insumos de Git y las importaciones. El smoke ejecuta los pilotos, investigación V3, catálogo, finalización, paquetes, pruebas y router sintético. Usa referencias versionadas, no descarga datos públicos nuevos. Localiza `discovery_labs/dashboard/index.html`, `discovery_labs/output/v3/` y los `student-offline.zip`. Abre el HTML en el navegador o, si una vista requiere HTTP, lanza `python -m http.server --bind 127.0.0.1 8000` desde un directorio de entregables preparado, no desde una carpeta con materiales privados. No confundas los paquetes candidatos con publicación.

Navegador opcional: `python -m playwright install chromium` (Linux sin bibliotecas: `--with-deps` y permisos de instalación), luego `python discovery_labs/tests/dashboard_browser.py` y `python discovery_labs/tests/research_browser.py`. El ejecutable que trae Playwright no depende de un Chrome personal. Los resultados se escriben en `discovery_labs/test-output/`.

## Regenerar el material de aprendizaje de Ross

Desde la raíz, con Python 3.12 y un **venv separado** del científico. FFmpeg y FFprobe son necesarios para audio; FFmpeg debe incluir `libmp3lame`, `loudnorm` y `atempo`. Se probó FFmpeg 7.1.6. La ficha sola no necesita el modelo ni FFmpeg si no hay un MP3 al lado. El modelo pesa alrededor de 61 MiB y se guarda en el caché local, no en Git. Se usa una voz sintética, no una voz humana ni una API de pago. [Ficha y condiciones de la voz](https://huggingface.co/rhasspy/piper-voices/blob/890beba2eedb4aa016bdea94cd4f8b0b47dfd359/es/es_MX/ald/medium/MODEL_CARD).

```bash
python3.12 -m venv .venv-learning
. .venv-learning/bin/activate
D=discovery_labs/shared/methodology/learning/render
M=discovery_labs/cache/learning-model
python -m pip install -r "$D/requirements-py312.lock"
python "$D/fetch_model.py" "$M"
python "$D/construir_aprendizaje.py" --model "$M/es_MX-ald-medium.onnx"
python "$D/smoke_test.py" "$M/es_MX-ald-medium.onnx"
```

Usa `requirements-pdf.txt` con `-c requirements-py312.lock` y `--pdf-only` si solo quieres PDF. `fetch_model.py --check` valida ambos ficheros sin red. La primera instalación/descarga requiere red; la generación no. El modelo y su configuración están fijados por revisión y SHA-256; una discrepancia falla sin sobrescribir. No se promete el mismo binario MP3 en todos los codecs y runtimes: comprueba capítulos, duración, lectura y la evidencia que acompaña la narración. Revisa legibilidad y voz en el teléfono. Un audio antiguo se puede recuperar del canal privado donde se entregó mientras conserve acceso; el ejemplo de Git permite regenerar, no depende de ese adjunto.

Para otro caso: exporta `--write-template episodio.json`, cambia los seis tramos y fuentes, indica hechos frente a controversia, usa `chart.readout` en vez de dos grupos si no hay denominadores. Corre `construir_aprendizaje.py episodio.json --model … --out …`. Ajusta PDF sin narrar de nuevo con `--pdf-only --out …`; rechaza audio si no coincide la huella de su guion y de sus bytes. Recibos de prototipos previos requieren generar audio nuevo en una carpeta distinta. Guarda el manifiesto compartible, no copias de obras ni MP3/PDF en Git. Si se habilitan artefactos remotos, usa retención de siete días y acceso autorizado; este PR no sube esos binarios.

QA opcional de voz: instala `vosk==0.3.45` en un entorno aparte, descarga y extrae [vosk-model-small-es-0.42](https://alphacephei.com/vosk/models/vosk-model-small-es-0.42.zip) (ZIP SHA-256 `09b239888f633ef2f0b4e09736e3d9936acfd810bc65d53fad45261762c6511f`). Ejecuta `python "$D/asr_check.py" audio.mp3 qa.json ruta/al/modelo`. El texto transcrito es una señal de revisión, no una métrica de veracidad ni de escucha humana. No guardes transcripciones de grabaciones privadas en Git.

## Servicio opcional y nube

| Componente | Observado / versionado | Reconstrucción / acción humana |
|---|---|---|
| GitHub Actions ADL | YAML del repositorio: V3, contratos Ross, browser QA, demo y MCP. Nuevo smoke sin credenciales. | Permitir Actions y revisar permisos del repo. El primer job prepara dependencias; los tests no requieren secreto. Artifacts de Actions no son almacenamiento permanente. |
| Servidor MCP Ross | [Servidor ASGI](../services/bob_ross_mcp/README.md); un proceso HTTP, sin BD, usa dataset y gráficos fijados de la demo. | Venv separado: `pip install -r services/bob_ross_mcp/requirements.txt -c services/bob_ross_mcp/constraints-py312.txt`. Para localhost, define `MCP_API_TOKEN` en el entorno (secreto de al menos 24 caracteres) y ejecuta `python -m uvicorn --app-dir services/bob_ross_mcp server:create_app --factory --host 127.0.0.1 --port 10000`. `/health` es el chequeo; `/mcp` requiere bearer. No uses el token de producción en pruebas. |
| Render | [Blueprint](../render.yaml) recrea el servicio propuesto, `/health`, puerto 10000, límites de hilos, secretos separados y autodeploy apagado. No es una exportación del servicio real. | Administrador de Render/GitHub debe confirmar repositorio y rama, generar secreto, provisionar de forma explícita y probar el cliente. No se verificaron DNS, redes, instancia real, roles, logs ni configuración de producción. No borrar ni sustituir infraestructura existente. |
| Puente por issue de GitHub | Workflow [on-demand](../.github/workflows/bob-ross-on-demand.yml) con comprobaciones de dueño, entrada acotada y permisos de comentario. | Opcional. Configura Actions solo si hace falta; para uso personal sin nube prueba el comparador del servicio directamente. No se creó un issue durante la auditoría. |
| Fuentes de movilidad | Cron, inputs y nombres de variables en [workflows](../.github/workflows/); es otro carril. | Secretos del repo: `INEGI_DENUE_TOKEN`, `GOOGLE_MAPS_API_KEY`/`MAPS`, `METROBUS_USER`/`METROBUS_PASS`, `TOMTOM`. El historial TomTom usa controles explícitos `TOMTOM_HISTORY_*`. No se probaron ingestiones, cuotas ni cuentas. Para históricos usa snapshots/versiones ya permitidos. |
| Tablero y seguimiento | Estado operativo privado, fuera de Git. No es aprobación científica ni dependencia en runtime. | Replica con Issues o un tablero local; registra solo hitos técnicos, inicio/fin verificados y enlaces a evidencia. Si automatizas recordatorios, usa tu scheduler; fallo/éxito editorial se verifica por entregable, nunca por un cron verde. No usar comentarios/datos privados como fixtures. |
| Búsqueda documental, imágenes, calificaciones | Consultas a proveedor/librería y derechos cambian. BR-15 no consiguió datos aceptados; un buscador puede negar acceso. | Requiere Internet y revisión de licencias. Usa snapshot versionado cuando esté permitido y conserva fecha, fuente y cobertura. No reemplazar respuestas faltantes por cero ni raspar fuentes restringidas. |
| IA y publicación | No hay proveedor obligatorio para V3, el render local del aprendizaje o los tests. Skills y contratos del repo son Markdown/JSON/CLIs, no config del proveedor. | Otra IA puede leerlos. Activa conectores y modelos solo si hacen falta; conserva prompts del proyecto, entradas/salidas y resultados, no credenciales ni instrucciones de plataforma. No publicar ni sintetizar con un proveedor pagado sin alcance y aprobación. |

No se observó una BD operativa, cola, object store de producción, workers propios, red privada ni migraciones necesarias para arrancar ADL. Esto no es una certificación de que no exista otro servicio en cuentas a las que no se tuvo acceso. No se agregó Docker o Terraform para simular una infraestructura no observada.

## Traspaso a otra IA

1. Lee [AGENTS.md](../AGENTS.md), [las instrucciones del laboratorio](AGENTS.md) y las del episodio. Congela SHA, alcance, fuentes y limitaciones.
2. Elige contexto primero, sin pedir al presentador escoger preguntas a ciegas. Usa [Question Forge](shared/skills/question-forge/SKILL.md) y [el catálogo de 112 entradas](shared/methodology/forge/catalog.json) como disparadores, no como orden de entrenar. Diseña la variable objetivo si es medible; identifica el origen de la idea y la prueba por separado.
3. Reproduce desde el clon antes de tocar gates. Usa el [registro](episodes/bob-ross/research/execution_registry.json), las [reglas E1/E2/E3](shared/EVALUATION_GATES.md) y [la política de reapertura](shared/RESEARCH_REOPEN_POLICY.md). P03 es un piloto, no certificación; [#63](https://github.com/jcval94/DataCollectionMov/pull/63) no se promueve en este trabajo.
4. Ross: conservar la intención y el texto de «Datos» del presentador. Apertura editorial candidata: dos cuadros con agua, el filtro deja fuera Mt. McKinley. No confundir ficha pública, imagen y CSV. HF-02 sigue pendiente; PCA no es resultado aprobado. Prepara preguntas, gates y guion sin fabricar revisión científica. Antes del guion final usa los contratos de apertura/cierre, retención y ojos frescos del [directorio skills](shared/skills/). Multimedia de video solo después de guion/storyboard concretos.
5. Antes de cerrar, ejecuta el smoke, registra qué queda fuera y qué no se probó, y verifica que la rama respete [la checklist](../AGENTS.md). No copies material de otra rama sin coordinar.
