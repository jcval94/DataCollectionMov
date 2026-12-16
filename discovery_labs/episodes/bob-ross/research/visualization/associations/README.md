# La gramática del paisaje · BR-07 / O1

**DRAFT para revisión, evidencia O1 ejecutada y exploratoria, no aprobada.** Módulo P2 autónomo; no modifica la guía, el banco canónico, el registro, HF ni otras visualizaciones. No repite experimentos cerrados ni promueve O2/O3.

## Resumen ejecutivo

Ross pintó en Alaska durante su trayectoria militar; el repertorio de montañas, nieve y bosques sugiere una pregunta concreta: ¿qué elementos se acompañan más de lo esperado por su frecuencia? El programa (1983–1994), sus invitados y la técnica también aportan explicaciones rivales sin establecer causalidad. Véase [contexto histórico documentado](../../CONTEXT_BRIEF.md).

En 381 episodios con GUEST=0 (de 403), las 12 familias producen 66 parejas, de las que 34 tienen q BH < 0,05. La interfaz no equipara magnitud, soporte, evidencia estadística y robustez. Casos seleccionados de los resultados O1 preexistentes, no descubrimientos de una ejecución nueva:

| Caso | Observado | Esperado | Lift | Lectura y límite |
|---|---:|---:|---:|---|
| Mar–rocas | 20 | 6,87 | 2,91 | Afinidad registrada; no prueba una regla artística ni controles por temporada. |
| Ríos–cascadas | 34 | 12,37 | 2,75 | Afinidad con más soporte; posible relación semántica. |
| Lagos–ríos | 3 | 42,64 | 0,07 | Coinciden poco; existen tres excepciones consultables. |
| Lagos–mar | 0 | 11,69 | 0 | Cero anotado no imposibilidad visual. |
| Mar–flores | 0 | 0,71 | 0 | Mismo lift que el caso anterior; q=1, esperado muy bajo. |
| Montañas–nieve | 102 | 57,48 | 1,77 | Comparten SNOWY_MOUNTAIN; no candidata independiente. |
| Cabaña–invierno | 28 | 11,96 | 2,34 | Caso original separado, no una fila BH: esperado intratemporada 13,14; intervalo bootstrap por temporadas 1,80–2,90; lift 2,32 al excluir tres registros de ceros. |

La sorpresa didáctica es el contraste entre **cero con esperado ≈12 y cero con esperado <1**: el mismo lift no implica la misma evidencia. Y montaña–nieve ayuda a detectar dependencias introducidas por el diccionario. Recomendación: tras HF-02, predefinir pares sin solapamiento explícito y con soporte observado/esperado, contrastar dentro de temporada y corregir las comparaciones. No se ejecuta ese nuevo estudio aquí.

## Qué incluye

- `index.html` — página standalone, embebe todos los datos y funciona sin CDN ni servidor; descargar y abrir en navegador, no interpretar la vista de código de GitHub como render. Aún no integrado en el lector del episodio (la integración P7 requiere revisión).
- Heatmap triangular de 66 pares, diagonal de prevalencia, color divergente log₂(lift) centrado en 0, saturado ±3; cero explícito, asterisco q<0,05, daga de solapamiento. Los filtros de coincidencia/esperado mínimo, dirección, q, dependencia afectan la vista y CSV, no n ni BH.
- Dispersión observado–esperado con ejes iguales y fijos, y panel de comparación de pareja seleccionada con barras de base cero, OR (indefinida si denominador cero), Fisher bilateral, q, marginales, probabilidades condicionales, 2×2. Las cuatro celdas abren consultas de coincidencias y excepciones.
- Contraste de cabaña–invierno con n=381/378, comparación intratemporada y gráfico del intervalo de lift guardados. No se atribuye a los demás pares.
- Inspector descriptivo: seleccionar presencia/sin etiqueta de cualquier subconjunto de las 12 familias, CABIN/WINTER originales, inclusive tríos; buscar por EPISODE o título y filtrar temporada. La cuenta de combinación usa 381 como denominador fijo; búsqueda y temporada muestran un segundo conteo visible. No hay lift ni p de tríos. Cada episodio es identificable por EPISODE; muestra un diagrama de atributos, sin imágenes.
- `data/associations.json` — datos derivados mínimos, cifras originales completas, fuentes SHA-256, perfiles permitidos, semilla/replicaciones del O1. Exporta CSV de parejas o episodios filtrados y JSON de procedencia.
- `charts/heatmap.svg` — alternativa estática autónoma y equivalente en noscript. `manifest.json` — metadatos compatibles con campos oficiales de gráficos HF; seis IDs de figura ligados a BR-07.
- `template.html` y `build.py` — presentación y ensamblador determinista. No importa ni ejecuta experiments.py. Reutiliza run.load/FEATURES; valida conteos de presentación y márgenes contra fuente. No recalcula p, q, permutaciones ni bootstrap.

## Fuentes / reproducibilidad

Desde esta carpeta:

```bash
python build.py
python -m unittest discover -s tests -p test_data.py -v
node tests/test_ui.cjs
# Con navegador local instalado: QA de render real, 360, 390, 768, 1280 y 1440 px.
python tests/test_browser.py
# Alternativa si Chromium está provisionado en una ruta no estándar:
CHROMIUM_EXECUTABLE=/path/to/chromium python tests/test_browser.py
```

Python ≥3.11 (biblioteca estándar para build y tests de datos); Node para prueba DOM-light, Playwright/Chromium opcionales exclusivamente para prueba en navegador. Sin dependencias añadidas al repositorio. `build.py` solo escribe dentro del módulo.

Commit fuente: `ed37bcbda1b8d98003fb0b9c4f5488b35e9cb9e9`. CSV original fijado: SHA-256 `42045c8b8aaa8296095d6b294927fb9d0f73a57259f59b560c375844c0fe01cf`.
Archivos:
- [associations.csv](../../results/associations.csv) — fuente de verdad de las 66 parejas.
- [o1_results.json](../../results/o1_results.json) — BR-07, contraste separado y estado exploratorio.
- [PROTOCOL.md](../../PROTOCOL.md) — universo de pruebas y límites.
- [episode_audit.csv](../../evidence/episode_audit.csv), [CSV](../../../data/elements-by-episode.csv), [run.py](../../../run.py) — identidad y transformación canónica; no imputación.

Los tres casos S09E10, S15E04 y S26E10 tienen todos los indicadores en cero y permanecen en el universo original. Son ceros registrados, no pinturas vacías ni datos faltantes. Las 22 filas GUEST=1 están fuera de este módulo. Fuente tabular FiveThirtyEight/Walt Hickey, CC BY 4.0; no se distribuyen pinturas ni vídeos.

## Resultado de QA de esta versión

| Comprobación | Estado |
|---|---|
| Reproducción exacta de los 66 registros (incluyendo p/q/OR), poblaciones, 2×2 y expectativa | PASS |
| Identidades de 381 perfiles, tres ceros, 264 consultas de las celdas, caso separado n=381/378 | PASS |
| Filtros y restablecimiento, dependencia, cero, selección de episodio, tríos, exportación CSV | PASS (Node DOM-light; no navegador) |
| JSON embebido = derivado, SVG parseable, ausencia de recursos remotos obligatorios | PASS |
| QA visual 360/390/768/1280/1440, tap/teclado real y descarga real | PENDIENTE: Chromium local no instalado, el navegador remoto no admite file://. Harness de Playwright incluido, no ejecutado con éxito. |
| Publicación en lector y gates de Human Feedback | PENDIENTE P7, fuera de alcance; no hay aprobación científica inferida. |

Antes de integrar, correr prueba real y revisar contraste/foco/tap/scroll y legibilidad visual a las resoluciones indicadas. No se deben marcar `mobile_checked`/ `desktop_checked` hasta verificarlos.

## Cierre y acceso de revisión (29-11-2026)

- La entrega original del [PR #23](https://github.com/jcval94/DataCollectionMov/pull/23) está fijada en el commit `b898a1c32685f2cbcc70c46801fe9670337b8c34` (HTML original: blob `18f09539163ced31a202c2a5ab27d896a144b833`). Sus diez archivos se incorporaron mediante el [PR #28](https://github.com/jcval94/DataCollectionMov/pull/28), fusionado en main en `313cce9a6f8aaa7d491177a2944bcec20e90839c`, con adaptaciones al núcleo compartido, exportación y selección del atlas. No volver a fusionar #23. Véase el [handoff de integración](../integration/HANDOFF_VISUALIZATION.md). Las menciones a P7 pendiente de la sección anterior describen la entrega original; la integración técnica posterior ya ocurrió.
- **[Vista privada de revisión del HTML original](https://bob-ross-asociaciones-preview.jcval94.chatgpt.site)**: se creó porque la vista previa de la conversación no renderizaba el HTML. Despliegue Sites v1 confirmado y sitio activo al 29-11-2026. La copia desplegada coincide byte por byte con el HTML del PR #23, NO con el HTML integrado posterior de main. Es exclusivamente una copia autónoma de revisión, sin sustituir el lector existente del episodio, sin cambiar permisos y sin publicar una versión nueva de la guía. Su fuente, datos y pruebas permanecen en GitHub; no depende del historial de ChatGPT para recuperarlos.
- QA de la entrega original: 7 pruebas Python, harness JS (66 parejas/264 contingencias, filtros e inspector) y 6 entradas de manifiesto validadas; el PR #28 incorpora sus propios resultados de validación. El despliegue exitoso de la copia privada **no** certifica el render real móvil/escritorio, teclado, tap ni descarga; consultar los flags y pruebas de aceptación vigentes, sin marcar aprobaciones no realizadas.
- No se ejecutó ninguna prueba de hipótesis nueva ni se amplió el alcance científico; la evidencia de BR-07 sigue siendo exploratoria. Se mantienen los gates documentados en la integración y el registro de ejecución.
