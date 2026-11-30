# Atlas de los 403 episodios · Bob Ross

Bob Ross enseñaba a pintar después de una trayectoria militar que incluyó Alaska. El catálogo de *The Joy of Painting* (1983–1994) permite examinar qué motivos se registraron en sus episodios; no permite identificar emociones, localización o intenciones de cada pintura. El atlas empieza por ese contexto histórico documentado y pasa a la unidad de observación: **un episodio, no un lienzo físico**.

## Entrega y uso

Abrir **`index.html`** en un navegador: HTML autocontenido (sin servidor, CDN, fotos, hotlinks ni conexión). El código y las etiquetas tabulares son los únicos recursos. Fuente: FiveThirtyEight / Walt Hickey, CC BY 4.0 para el CSV, no para cuadros/videos. No contiene resultados nuevos de modelos.

- Mosaico 31×13 de 403 IDs únicos S01E01–S31E13. La capa seleccionable muestra autoría, motivo, soporte de perfil, alertas auditadas o grupo calculado.
- Filtrar por temporada, título/ID, autoría, 12 familias y 64 etiquetas originales, hasta dos motivos simultáneos (AND), alertas de calidad, soporte exacto o grupo. Las celdas atenuadas siguen presentes para mantener la geometría. El contador, tabla, resultados filtrados y denominadores del heatmap cambian; el inspector conserva su ID.
- Comparador de 66 pares ya calculados: coincidencias observadas y esperadas bajo independencia, lift (observado/esperado) y q ajustado por Benjamini–Hochberg. La referencia se fija en los **381 GUEST=0**; pulsar «Ver coincidencias» aplica ambos motivos y población.
- Heatmap de 31 temporadas: para cada temporada, total, anfitrión e invitados, 12 familias y n positivos/n seleccionados de ese estrato. Cero observado ≠ — (sin muestra). No fechas de creación verificadas.
- Los 22 invitados se distinguen: 11 flag Steve, 1 flag Diane, 10 sin nombre registrado. No se inventan créditos.
- Rareza = número de episodios con **idéntico perfil binario de 12 familias**, referencia fija 403, incluyendo ceros e invitados. Es un conteo descriptivo de catálogo, no una prueba estadística ni aislamiento multiescala. El botón de perfil igual fija la combinación completa de positivos **y ceros**, no solo coincidencias parciales.
- Alertas: tres filas con todos los indicadores cero (S09E10, S15E04, S26E10), excepciones jerárquicas documentadas y títulos duplicados. No significan pinturas vacías, ausencia visual verificada, duplicados de entidad o datos recodificados.
- Grupos O1 existentes: k-medoids k=4, Jaccard, Euclídea o Jaccard sin árbol. 381 asignados, 22 no medidos. Inspector muestra medoid Jaccard y distancia descriptiva; las etiquetas de grupo (UI 1–4, CSV 0–3) no están alineadas entre métricas y no son estilos.
- Descarga CSV del universo filtrado (64 indicadores propios, flags de autoría, 12 familias, asignaciones y hashes), tabla accesible alternativa y SVG del mosaico con leyenda y texto alternativo.

La fila seleccionada se puede localizar en la URL: `index.html#observation=S14E08`. Abrir el HTML local no altera el lector del episodio. El PR de integración P7 debe revisar, integrar y sincronizar el lector autorizado; este módulo **no modifica ni publica** ese lector, la guía, los checkpoints ni el registro científico.

## Contrato de selección para otros módulos

`discovery_labs/shared/visualization/observation-selection.js` es un **adaptador de selección por ID**, no un segundo framework de gráficos ni un inspector global. Consume un conjunto de objetos permitido para publicación, identificador configurable (`idOf`), `datasetId`, almacenamiento opcional, lectura/escritura de URL y event target. El renderizador del episodio define explícitamente qué atributos muestra; no vuelca arbitrariamente un objeto completo. Se puede usar con una orden, partido, documento, medición, etc.

API: `ADLObservationSelection.createSelection({datasetId, observations, idOf, initialId, storage, eventTarget, readUrl, writeUrl, source})` retorna `select(id)`, `getId()`, `get()`, `subscribe(fn)` (cancelable) y `destroy()`. Prioridad inicial: URL válida → almacenamiento en el namespace del dataset → ID inicial válido → primera observación. El ID no válido no borra la selección; no hay bucles de eventos cuando se sincronizan dos controladores. `window.atlasSelection` es la instancia de Ross.

Para enviar selección desde otro gráfico en el mismo documento:

```js
window.dispatchEvent(new CustomEvent("adl:select-observation", {
  detail: {version: 1, datasetId: "bob-ross", observationId: "S14E08", source: "pca"}
}));
```

Al seleccionar en el atlas se emite `adl:observation-selected` con el mismo contrato. Otros módulos pueden escucharlo, validar `datasetId` e ID y actualizar su propia ficha. Para iframes, P7 debe implementar un puente con orígenes permitidos de forma explícita, o utilizar deep links (no se aceptan mensajes cross-origin arbitrarios). No enviar títulos, atributos sensibles ni información de terceros mediante eventos; cada dominio elige registros/atributos publicables antes de construir la vista. La prueba sintética de órdenes verifica `idOf` personalizado y aislamiento entre datasets.

## PCA y modelos nuevos: conexión explícita, no simulación

Se respetó el registro de ejecución de main. El PR #20 (`research/bob-ross-associations-pca-clustering`, borrador al revisar) sí contiene trabajo exploratorio adicional de PCA, asociaciones y agrupamientos, pero no forma parte de main y no se promueve desde este módulo paralelo. Los cálculos de segundo orden existentes quedan retenidos por HF-02. No se ejecutan experimentos, PCA, reclustering ni detección de anomalías nuevos. La vista de PCA solo se habilita cuando el integrador suministra **scores numéricos revisados**, para un modelo de la población anfitrión.

```bash
python -B build.py --pca-manifest /ruta/al/manifiesto-revisado.json --source-commit SHA_DE_LA_FUENTE
```

Contrato de importación: `dataset_hash`, `status="REVIEWED_FOR_ATLAS"`, `review_ref` (decisión de revisión real), `source_ref` (ruta/commit de los resultados), `model` (método, escala, representación), `population`, `n`, `eligible_ids` (lista exacta de IDs), `components` (PC1, PC2…), `scores_file` (CSV adyacente con columnas episode y componentes), `scores_sha256`. No se ofrece ningún ejemplo con números de Ross inventados. El importador rechaza hash incorrecto, IDs duplicados/ajenos, invitado, coverage inconsistente y valores no finitos. El contenido revisado habilita la capa y valores de score exactos, con escala divergente simétrica y sin score explícito. La validación de forma e integridad **no reemplaza** la revisión científica: es responsabilidad del integrador proporcionar la referencia real. La prueba usa un dataset sintético en memoria o temporal, nunca se graba en el HTML ni JSON distribuido.

Para otras configuraciones futuras, P7 debe añadir adaptadores a los artefactos revisados. Ningún algoritmo ni modelo se recalcula por conveniencia de la interfaz.

## Reproducibilidad y pruebas

Desde esta carpeta, Python ≥3.11, sin paquetes obligatorios para construir:
```bash
python -B build.py
python -B -m unittest discover -s tests -v
node --test tests/test_selection.cjs tests/test_ui.cjs
# Opcional: QA real en navegador, con Python Playwright y Chromium instalados:
python -B tests/browser_qa.py --screenshots /tmp/ross-atlas-qa
```

`build.py` importa el diccionario OR y cargador canónicos de `../../../run.py`, exige SHA-256 del CSV (fuente fijada), reconcilia las 403 filas de auditoría, confirma cobertura de 381 asignaciones, verifica hashes de O1 del run manifest y contrasta soportes de pares contra etiquetas a nivel episodio. Se unen fuentes por ID, nunca título. Transforma únicamente para presentar datos existentes. `data/atlas.json` es el derivado mínimo; `template.html`, `atlas.css`, `atlas.js` y `discovery_labs/shared/visualization/observation-selection.js` se empaquetan de modo determinista en index. `manifest.template.json` contiene metadatos compatibles con los campos oficiales de charts del schema HF; `manifest.json` fija fuente, huellas y estado DRAFT. Una compilación no marca un navegador como aprobado.

**QA realizado:** 8 tests Python, 3 tests Node (incluye fixture de otro dominio y ejecución de JavaScript de la app con DOM no renderizante), validación real JSON Schema de los cinco registros de gráfica, reconstrucción byte a byte, verificación de 403 IDs / 66 parejas / 381 asignaciones, revisión estática de HTML/CSS/JS, y ausencia de dependencias de imágenes o scripts externos. Los tests Node comprueban funcionamiento lógico, no render.

**QA visual pendiente:** Chromium del entorno no tiene el binario, la descarga del headless shell devolvió 403, la extensión de navegador no tiene contexto de origen y el navegador remoto no accede a localhost (ERR_CONNECTION_REFUSED). Se incluye el script Playwright que ejercita la página a 360, 390, 768, 1280 y 1440 px, selección táctil/teclado, eventos, recarga, vacío, filtros, exportación CSV/SVG, ausencia de peticiones externas y errores. No se declara ejecutado ni se certifica mobile_checked/desktop_checked. Se requiere esa revisión visual antes de promover el módulo. No implícita aprobación de investigación ni audiovisual.
