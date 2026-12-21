# T13 · Contrato audiovisual compartido 1.0.0

Este intercambio complementa el registro experimental de metodología. El registro científico del episodio, sus claims y las decisiones HF/E1–E3 conservan autoridad. No cambia los formatos internos de los consumidores ni activa un episodio. T10 exporta el guion, T12 entrega el inventario local, T14 alinea la voz, T15 adapta los medios al editor y T16 comprueba el render. No requiere red, servicios de IA, credenciales ni bibliotecas adicionales.

## Dos documentos, una revisión

- **script.json** contiene la locución y la intención de cada escena, el presupuesto, las referencias de evidencia, los cues previstos y los tiempos estimados en segundos.
- **media.json** asocia archivos inspeccionados a esos cues. El exportador puede crear una entrega parcial indicando `review` o `missing`. No inventar archivos, licencias, créditos ni aprobaciones.
- Ambos comparten `episode_id`, `revision` (entero positivo), `language` (ej. es-MX), `synthetic` y `schema_version`. El SHA-256 de los **bytes exactos** de script.json se guarda en `script_sha256` de media.json. Cualquier cambio del guion invalida esa vinculación, incluso con el mismo número de revisión. Incrementar la revisión al cambiar contenido y conservar las anteriores fuera de la entrega.
- Los IDs permanecen estables para el mismo objeto. Los claims y sus evidencias llevan su propia revisión. Las referencias a claims contienen `id` y `revision`.
- Los tiempos forman intervalos semiabiertos [inicio, fin) sobre **la locución**, en segundos. `estimated` es obligatorio. `first_cut` lo aporta el alineador. `montage` se añade cuando se conoce el desplazamiento real; no volver a sumar el gancho. Copias del gancho o capas simultáneas se registran en la línea de tiempo de edición, fuera de las escenas narradas. No usar estimaciones como tiempos medidos.
- Cada cue tiene ID global, rol, propósito, claims, obligatoriedad y alternativa explícita. Por defecto dura la escena. Para un fragmento más corto declarar juntos `offset_s` desde el inicio y `duration_s`. Al alinear, volver a comprobar estos valores. Una alternativa debe ser opcional, en la misma escena, mismo intervalo, rol y claims. No se permiten cadenas ni ciclos.
- Las rutas físicas son relativas a la carpeta de media.json, o a su raíz de activos declarada al invocar el validador. Separador /, sin rutas absolutas, escapes de raíz ni enlaces simbólicos externos. `source` es procedencia declarativa, no una ruta que se descarga.
- Un cue probatorio necesita claims y un activo documental u original. Stock solo para contexto o decoración. Un gráfico inline se entrega como tabla y tipo de receta, ligado a claims; la validación permite su generación posterior sin archivo multimedia. Los datos CSV pueden respaldar una gráfica; el editor debe generar el visual, no mostrar el CSV como si fuera un video.
- Para un activo listo, conservar hashes, fuente, crédito, licencia, permiso, tipo, procedencia y política de audio. `source_offset_s` mide el punto de entrada dentro del archivo, no el de la escena. En video/audio `duration_s` es la duración física, y en imagen/datos puede ser null. `mute` excluye audio de origen, `authorized` indica autorización registrada por el responsable, `not_applicable` solo para imagen/datos.
- El presupuesto distingue modo offline (cero llamadas y límite monetario cero) de capped. Costo no medido es null. El contrato registra límites y condiciones; no ejecuta ni controla pagos.

## Ejecutar sin dependencias adicionales

Desde este directorio, Python 3.10+.

```sh
python validate.py example/script.json
python validate.py example/script.json --media example/media.json --mode draft
python validate.py example/script.json --media example/media.json --mode edit
python -m unittest -v test_contract
```

`draft` valida estructura, revisiones y recursos listos, permitiendo cues requeridos sin resolver, que señala en el informe. `edit` exige manifiesto ligado, claims referenciados verificados y habilitados para uso editorial, archivos listos con permiso, hashes correctos y todos los cues requeridos disponibles o cubiertos por alternativa compatible o especificación de gráfico inline. El modo edit **no autoriza publicación, ni confirma aprobación científica/editorial, decodificación, alineación, veracidad de la procedencia o que se haya renderizado el gráfico**. T12 inspecciona archivos y permisos contra sus registros; T14/T15 completan tiempos; T16 mide el resultado real. Para material real, verificar las decisiones RESEARCH_APPROVED y STORY_APPROVED ligadas a revisiones en el expediente antes de producir. El contrato no firma ni concede esas decisiones. El ejemplo es enteramente ficticio.

Exit 0 si pasa, 1 por error de contrato o archivo, 2 por uso incorrecto de CLI. El JSON de salida contiene `valid`, versión, hash y conteos o motivo; siempre `publication_authorized: false`. No modifica entradas. Se puede validar desde cualquier directorio.

El esquema JSON Schema 2020-12 está generado por create_schema.py. validate.py implementa el subconjunto explícito usado por el esquema y añade controles semánticos que JSON Schema no cubre. Si se amplía el esquema, actualizar el subconjunto y sus pruebas. Un validador estándar solo comprueba la estructura. Los consumidores deben fijar versión, SHA del commit y huellas de SHA256SUMS, y verificar con `load()` + `validate_pair()` o con la CLI, sin aceptar campos desconocidos. No ejecutar strings ni rutas de herramientas de una entrada no confiable.

## Mapeo de adaptación (sin modificar consumidores en T13)

| Contrato común | DataCollectionMov / T10 | AI-News-Daily / T12 | harness-video / T14–15 |
|---|---|---|---|
| episode_id, revision, language | episodio y revisión de locución | identificador de entrega, no inferir por fecha | tema, revision en escenas/0 |
| scenes[].id, narration, anchor | scene.id, text; ancla literal | vínculo explícito escena/cue | id, locucion, ancla |
| intention, visual_purpose | propósito narrativo | dirección visual | intencion |
| claims, refs | ledger P03: estado, fuente, evidencia y límites | evidence_ids mediante tabla explícita de IDs/revisiones, nunca coincidencia textual | diccionario claims (texto, estado); solo verificados si proceden de expediente autorizado |
| times.estimated | start_s, end_s estimados | cue start_seconds/end_seconds estimados | tiempos.estimado; no se usan para el montaje |
| times.first_cut / montage | se escriben en derivado alineado | exportador no inventa estos tiempos | tiempos.primer_corte / tiempos.montaje |
| scene.cues | cue id, rol, claims, propósito, alternativa | edit_manifest.timeline[].cue_id + enlace explícito de escena; conservar o declarar el offset | recursos ligados a escena; registrar elección/fallback |
| media.assets | no adquirir materiales | library.cues[]: file, details.sha256, kind, duration_seconds, source_url, creator, license; contrastar manifest y credits | recursos (ruta, sha256, permiso, credito, opcional, alternativa), verificar ruta en raíz |
| ready, review, missing | diseño y revisión | READY_FOR_LOCAL_EDIT, REVIEW, MISSING_OR_BROKEN respectivamente; permiso requiere revisión separada de derechos | solo ready y autorizado pueden llegar al plan |
| provenance_kind | rol probado por evidencia | documentary_candidate solo con confirmación del sujeto, stock como contexto, original verificado por productor | evitar stock en claims |
| chart | P04 tabla desde cálculo verificado | no descargar si es original inline | grafico.tipo / tabla / titulo según recetas.graficos.spec |
| editorial | datos extra del guion | dirección opcional | title→titulo, promise→promesa, value→valor, prefix→prefijo, suffix→sufijo, term→termino, definition→definicion, quote→texto, author→autor, phrase→frase, hook_anchor→gancho_ancla |
| budget | P11 | sin adquisiciones pagadas por defecto | edición offline |

T12 debe leer una vinculación explícita de cue a escena del script; si no puede resolver el ID, la restricción de audio, los créditos o la autorización, emitir review/missing o error. READY_FOR_LOCAL_EDIT de T06 es un dictamen técnico-editorial local, no por sí mismo permiso de publicación. T14 puede usar temporalmente escenas/0 y transformar el resultado de vuelta a una revisión derivada con su hash; no cambiar en silencio el script al que se vincula media.json. Verificar ese vínculo antes de añadir tiempos medidos; conservar la revisión de origen. T15 adapta la unión, nunca pasa rutas de origen web directamente a las recetas. La validación del contrato no sustituye los checks de los tres consumidores.

## Reproducción y límites

```sh
python create_schema.py
python create_example.py
python -m unittest -v test_contract
```

Los ejemplos de origen propio se regeneran sin red. Para comprobar las huellas en Linux, `sha256sum -c SHA256SUMS`. En Windows usar `Get-FileHash -Algorithm SHA256` sobre los mismos archivos. Las huellas identifican bytes, no autoría ni permisos. Versión 1.0.0, sin dependencias. No se agregó CI global. Pruebas ejecutadas en Linux, Python 3.12; Windows, formato editorial real y render integral pendientes en sus tareas respectivas.

Referencias de arquitectura: registro existente `../methodology/contracts.json`, T09 `harness-video/docs/CONTRATO_ESCENAS.md`, T06 `AI-News-Daily/pipeline/editing_library.py`. No se exportaron recursos de Bob Ross ni se modificaron gates.
