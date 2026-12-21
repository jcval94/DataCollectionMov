# T10 · Guion hablado y storyboard desde una sola fuente

El exportador local complementa [el taller editorial P05–P07](SKILL.md). Toma una versión **ya revisada** de la locución, no escribe ni pule el guion, y prepara la salida [T13 1.0.0](../../video_contract/README.md) para T12 y T14. Usa Python 3.10+ y, solo para el ejemplo y pruebas, Node 20+. Sin instalaciones, acceso a Internet, claves ni llamadas a modelos.

## Ejemplo reproducible: bicicletas ficticias

Desde este directorio, con dos directorios de salida que no existan:

```sh
node video_fixture.cjs t10-input
python export_video.py t10-input/source.json --ledger t10-input/ledger.json --approvals t10-input/approvals.json --out t10-output
python ../../video_contract/validate.py t10-output/script.json
python -m unittest -v test_video_export
node test.cjs
```

El ejemplo toma la locución de `story/demo()`, conserva el contexto de ciudad inventada, la pregunta, la frase de JC al abrir Datos y el cierre. El ledger proviene del fixture P03: 6 de 10 estaciones simuladas tienen bici en cada foto, pero solo 2 en ambas. El gráfico se deriva de esas mismas filas. Las decisiones `FIXTURE_*` son controles de prueba; jamás se convierten en aprobaciones de un episodio. Usa un directorio temporal para el ejemplo y no subas las salidas generadas.

## Entradas reales

| Archivo | Qué fija |
| --- | --- |
| `source.json` | Identidad T13, revisión, idioma, marca sintética y `status: reviewed`. `narration` es texto UTF-8 con un párrafo de una línea por escena, separado por dos LF, sin espacios exteriores ni salto final. `scenes` tiene metadatos en el mismo orden, sin repetir la locución: ID estable, ancla literal única en el guion (ampliarla si se repite), intención, propósito visual, referencias ID/revisión de claims y cues. `estimated_s` contiene intervalos contiguos desde 0; no hay tiempos medidos. `roles` identifica contexto, pregunta, Datos y cierre. Cada cue añade `resource_hint` para quien busque el material; si hay alternativa, usa el ID de un cue opcional compatible. |
| `ledger.json` | Episodio, revisión científica, marca sintética y conjunto exacto de claims usados. Cada tarjeta T13 lleva ID/revisión de claim y de evidencia, texto, fuente, límites no vacíos, estado y permiso de uso editorial. En material real, esta proyección sale del expediente científico aprobado; el ejemplo tiene un generador, no hay conversor automático para Ross. |
| `approvals.json` | Registros separados de `RESEARCH_APPROVED` y `STORY_APPROVED`: episodio, marca sintética, `state`, `revision`, `decision_ref`, `approved_commit` y `ledger_sha256` en ambos; solo la decisión editorial añade `source_sha256`. Los hashes son de los bytes exactos, incluidos saltos. La decisión científica fija la revisión del ledger; la editorial fija la revisión de la locución y los mismos claims. |

Para un episodio real, **el operador debe verificar los dos registros y sus commits contra el expediente humano antes de invocar el exportador**. La CLI admite una proyección explícita de registros ya verificados; no autentica autoría, revocaciones, la relación de un commit con Git ni que el texto respalde todas las afirmaciones. No usar un archivo de decisiones autogenerado desde el borrador. Un cambio editorial exige una nueva revisión aprobada de esa fuente; un cambio científico invalida ambos hashes. [T05](../change-review/README.md) señala qué revisar, no otorga el visto bueno. No soslayar E2, E3 ni Human Feedback.

## Salidas y límites

- `locucion.txt`: los mismos bytes UTF-8 de la cadena de locución aprobada; no hay paráfrasis, omisiones, deduplicación ni gancho añadido.
- `script.json`: intercambio T13 listo para conectar con T12. El consumidor vincula su manifiesto por los bytes exactos de ese archivo. No modificarlo después de vincular el manifiesto.
- `storyboard.json`: lectura por escena, los mismos IDs/anclas, rol editorial, propósito, pistas de recursos, alternativa, evidencia y límites. Incluye huellas y referencias de decisión. No es un manifiesto multimedia. Las rutas declaradas de evidencia en el fixture son relativas a la raíz del repo. No se descargan ni verifican derechos de activos.
- Exportar no es editar, alinear, renderizar ni publicar. Incluso un paquete válido puede tener recursos pendientes. T14 alinea palabras contra la voz y traduce al montaje; no usar el estimado como medida ni sumar el gancho en este paso. La edición real sigue requiriendo derechos y aprobación verificables.

La salida exige una carpeta nueva y se valida antes de escribir. Una edición de contenido no debe renumerar escenas o cues que conservan su identidad.
