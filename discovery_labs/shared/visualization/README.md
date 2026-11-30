# AI Discovery Labs · núcleo de visualización científica

Biblioteca compartida, offline y sin dependencia de dominio, para módulos de
investigación de AI Discovery Labs. Implementa una primera superficie portable
de [scientific-visual-storytelling](../skills/scientific-visual-storytelling/SKILL.md)
y del [VISUAL_DESIGN_TEMPLATE](../templates/VISUAL_DESIGN_TEMPLATE.md). No es un
dashboard obligatorio, otro banco de preguntas ni un motor estadístico.

## Qué incluye

| Recurso | Responsabilidad |
|---|---|
| `adl-visual.js`, `adl-visual.css` | Montar gráficos SVG/HTML, filtros precalculados, tabla, inspector, estados vacío/error, descargas. Estilos encapsulados. |
| `report_views.py` | Adaptador de reporte estático/interactive: tablas exactas, payload JSON seguro, montaje del núcleo e inclusión offline de CSS/JS canónicos. |
| `observation-selection.js` | Selección persistente de identificadores de observación, reutilizable por atlas/inspectores. |
| `validate_manifest.py` | Validar el contrato del módulo, los ítems del esquema HF canónico, archivos referenciados, SHA-256, derechos y gate técnico `--ready`. Python estándar. |
| `build_fixtures.py` | Generar dos demostraciones deterministas, con proyección previa a incrustar datos, texto de advertencia y tablas para JS desactivado. |
| `fixtures/commerce/`, `fixtures/mobility/` | Dos dominios **100% sintéticos**, sin evidencia científica ni datos de personas. Cada uno contiene `data.json`, `manifest.json`, `index.html`. |
| `tests/` | Pruebas de metadatos, datos, construcción de DOM y eventos; prueba de navegador independiente. |
| `QA.md` | Qué se ejecutó, qué no y criterios de publicación. |

El núcleo no ejecuta ni modifica resultados, checkpoints, gates O1/O2/O3
ni infraestructura. Los módulos de episodio lo consumen mediante su propio build. No se requieren CDN,
peticiones HTTP, npm, servicios o API keys en producción.

## 1. Separar cálculo, módulo y presentación

1. Leer el protocolo del episodio, su banco canónico y su diseño visual.
   Decidir qué pregunta/comparación merece figura, qué fuente y qué limitación.
2. Calcular o recuperar **fuera de este núcleo** datos derivados autorizados
   y versionados. Recalcular independientemente las cifras decisivas. No
   transformar hipótesis/planes en observaciones. Registrar método, semilla,
   filtros, periodos, unidades, estado y derechos.
3. En el módulo del episodio, crear `manifest.json` según la plantilla,
   con un `chart_id` y el `question_id` canónico por figura; un
   `source_commit` que identifique la fuente de cálculo y una limitación
   explícita. Incluir únicamente las vistas y campos aprobados para publicación.
4. Validar el manifiesto y generar HTML reproducible. Referenciar estos dos
   recursos locales (rutas relativas correctas para ese módulo); no copiar
   lógica compartida. Integrar los SVG/HTML con una tabla estática cuando
   sea necesario y verificar el lector del episodio antes de compartirlo.

## 2. Uso del renderer

```html
<link rel="stylesheet" href="RUTA_RELATIVA/adl-visual.css">
<section id="grafica"></section>
<script src="RUTA_RELATIVA/adl-visual.js"></script>
<!-- El build del módulo debe generar una configuración a partir de evidencia
     revisada, no de números de ejemplo; ver fixtures y build_fixtures.py. -->
```

```js
// chartMetadata: ítem real de manifest.charts; approvedViews: derivado
// precalculado y proyectado durante el build.
const result = ADLVisual.mountSafe(document.getElementById("grafica"), {
  chart: chartMetadata,
  spec: {type:"bar", label:"category", value:"effect", valueLabel:"Efecto (pp)"},
  idKey: "id",
  fields: [
    {key:"id", label:"ID"},
    {key:"category", label:"Categoría"},
    {key:"effect", label:"Efecto (pp)"}
  ],
  inspectorFields: ["category", "effect"],
  views: approvedViews
});
if (result.ok) {
  result.controller.setView("all");
  // result.controller.getCSV(), getJSON(), select(id), getView(), destroy()
}
```

`ADLVisual.mount(element, config)` lanza error ante configuración inválida;
`mountSafe` devuelve `{ok:true,controller}` o `{ok:false,error}` y muestra un
mensaje genérico accesible, sin volcar datos inválidos al DOM. Las funciones
puras están disponibles también mediante CommonJS en Node. Esta es una
interfaz pequeña de partida, extensible; no un formato obligatorio para todos
los módulos ni un contrato de render congelado.

### Configuración y vistas

- `chart`: ítem del esquema existente de Human Feedback. El validador de Python
  consulta el esquema canónico; el navegador además comprueba las precondiciones
  de render. `chart.type` coincide con `spec.type`. `alt_text` se muestra en
  texto y en SVG: redactarlo para todas las vistas sin describir como fija una
  conclusión que cambia. Usar título/pregunta, explicación y pie claros.
- `fields`: claves únicas y etiquetas de las columnas permitidas. `idKey`
  (por defecto `id`) debe estar incluido y contener un texto estable, no vacío
  y único dentro de cada vista. Filas planas; se aceptan valores escalares
  finitos o `null`. Claves de gráficas e inspector deben pertenecer a la lista.
- Cada vista tiene `id` único, `label`, `context` y `rows`. El contexto
  exige `population`, `n` (entero no negativo), `denominator`, `unit`,
  `baseline`, `uncertainty`; `reference_value` opcional es numérico finito
  o nulo. La primera vista coincide exactamente con el contexto de `chart`.
  Las otras vistas deben recalcularse fuera del núcleo; **no se filtran filas
  dinámicamente para inventar otra muestra**. Una vista sin evidencia usa
  `n:0, rows:[]` y describe su denominador. `n` es la población efectiva,
  no necesariamente la cantidad de filas agregadas de presentación; este
  vínculo pertenece al adaptador científico. Si cada periodo/celda tiene
  su propio denominador o n, incluirlo como campo autorizado y visible.
- La tabla, el contexto y el inspector se actualizan al cambiar
  la selección de vista; el resumen de filas es de presentación. Se limpia
  la selección, puede restablecerse y se comunica el vacío. Las escalas
  numéricas abarcan todas las vistas (incluidos límites y referencias), para
  comparar sin rescalado silencioso. Solo comparar vistas de unidades y
  transformaciones compatibles; si cambian, usar otra figura.
- Inspector: click/tap, puntero, foco y Enter/Espacio en marcas, o ID en
  la tabla. La API `select(id)` devuelve si existe; el evento burbujeante
  `adl:selection` incluye solo `{id,chartId,viewId}`. El adaptador decide
  la lista de atributos y referencias lícitas. No se renderizan imágenes.
- CSV de la vista activa (claves de columnas; CRLF, comillas, protección
  de prefijos de fórmula para strings; valores numéricos firmados intactos).
  Celda vacía = nulo; para distinguir un string vacío de nulo usar JSON.
  JSON incluye metadatos de origen, contexto efectivo de la vista, campos
  y filas exactas; el `chart` sigue siendo el ítem original del manifiesto,
  no se sustituye por la vista. El hash corresponde a los bytes de la fuente
  original, **no** a la descarga de una selección. Usar JSON para trazabilidad.
- Los datos mostrados y exportados deben estar autorizados **antes de
  incrustarlos en HTML**. `projectRows` permite construir una proyección
  mínima como paso de build; el renderer vuelve a proyectar, pero no puede
  proteger datos ya enviados al navegador. No serializar datos crudos,
  identificadores personales, atributos restringidos o bases privadas ni
  exponerlos por enlaces. El centinela del fixture es sintético, no privado.
  La validación estructural no concede derechos.

### Familias iniciales

| spec.type | Claves requeridas | Reglas |
|---|---|---|
| `bar` | `label,value,valueLabel` | Categorías únicas; base cero, signo por posición, cero puntual y ausente textual. |
| `line` | `x,y,xLabel,yLabel` | x numérico estrictamente ascendente, y nulo rompe línea. Explicitar periodo/calendario. |
| `scatter` | `x,y,xLabel,yLabel` | Observaciones con x/y ausentes permanecen en tabla; no se imputan ni dibujan. |
| `interval` | `label,value,lower,upper,valueLabel` | Punto y límites ambos presentes o ambos nulos; lo ≤ valor ≤ hi. Intervalos también opcionales en línea/dispersión. |
| `heatmap` | `x,y,value,xLabel,yLabel` | Categorías de texto, celda única, escala secuencial o divergente con centro numérico explícito. Cero ≠ ausente; celda no entregada se muestra como sin dato sin ID. |

Las etiquetas de ejes son texto; los otros parámetros son nombres de
columnas. Una referencia numérica opcional se dibuja como línea discontinua
o centro de la matriz; su explicación debe estar en el contexto. La
matriz utiliza intensidad simétrica respecto al centro y el dominio compartido;
si el centro cambia entre vistas, explicitar que los colores son relativos a
sus respectivas referencias. El mapa de calor etiqueta valores exactos y usa
el guion para ausencia; la tabla y el inspector son la fuente de precisión
(no el redondeo de etiquetas SVG). Los gráficos no calculan porcentajes, n,
lift, intervalos, PCA, agrupamientos, significancia o modelos.

Para mapas, redes, múltiples series, medidas ponderadas,
representaciones de PCA avanzadas, gran volumen, escalas no lineales o
render estático vectorial, construir adaptadores locales cuando haya casos
verificados. El núcleo inicial está pensado para series y agregados de
presentación moderados; no virtualiza millones de observaciones. No obliga
a todos los dominios a usar estas cinco familias.

## 3. Validación offline del módulo

Desde la raíz del repositorio:

```bash
python discovery_labs/shared/visualization/validate_manifest.py \
  --manifest discovery_labs/shared/visualization/fixtures/commerce/manifest.json
python discovery_labs/shared/visualization/validate_manifest.py \
  --manifest discovery_labs/shared/visualization/fixtures/mobility/manifest.json
```

El validador no duplica el schema de HF; evalúa directamente
`properties.charts.items` de
[HUMAN_FEEDBACK_CHECKPOINT_SCHEMA.json](../templates/HUMAN_FEEDBACK_CHECKPOINT_SCHEMA.json).
Si se introducen keywords no soportadas, falla de forma explícita en vez
de ignorarlas. Valida los campos mínimos de la plantilla en el módulo,
estados, duplicados, rutas, existencia de fuentes y hash de bytes (hex de
64 caracteres, con prefijo opcional `sha256:`). Rutas locales relativas al
módulo; para recursos externos a éste usar `repo:discovery_labs/...`.
No se aceptan URLs, rutas absolutas, traversal ni escapes de symlink.
Las partes `#fragmento` se conservan para localizar evidencia pero no se
validan como anclas; el SHA de Git se valida en forma, no contra Git remoto.

Usar `--ready` para verificar que un módulo declarado MEASURED tenga gráficos,
hashes comprobables y ambos indicadores QA verdaderos. No asigna esos estados,
no infiere veracidad/representatividad ni comprueba permisos efectivos,
cálculos o render. Para HF usar el validador de checkpoint ya existente,
no sustituirlo por éste. El gate técnico debe acompañarse de revisión humana.

## 4. Transferencia y reproducción

| Fixture | Grano/contexto ficticio | Prueba deliberada |
|---|---|---|
| Comercio | Transacciones agregadas (24 / 8 al filtrar) | Línea con hueco, barra negativa/0/nulo e intervalos cruzando referencia o ausentes |
| Movilidad | Viajes agregados (60 / 20 al filtrar); zonas | Matriz OD: lift=0, lift neutro=1, ausente; dispersión con x ausente; campo no permitido |

Abrir localmente `fixtures/commerce/index.html` y
`fixtures/mobility/index.html` en navegador. Las páginas son generadas, no
editar sus cifras manualmente. Sus manifiestos permanecen en **DRAFT** y
los indicadores de revisión visual permanecen falsos. El hash se refiere
a `data.json` sintético. `source_commit` registra la revisión del contrato
previa a construir el fixture, no el origen de una medición real.

Pruebas desde esta carpeta (Python 3.10+, Node 18+):

```bash
python build_fixtures.py --check
python -m unittest discover -s tests -p 'test_*.py' -v
node --test tests/*.test.cjs
python validate_manifest.py --manifest fixtures/commerce/manifest.json
python validate_manifest.py --manifest fixtures/mobility/manifest.json
```

Para regenerar solo los fixtures: `python build_fixtures.py`.
Para la prueba real de navegador, se necesita Playwright de Python y una
instalación de Chromium compatible (dependencias opcionales **solo QA**):

```bash
python tests/browser_qa.py --chromium /ruta/a/chromium
# Opcional: --screenshots /ruta/temporal/adl-qa
```

Consultar [QA.md](QA.md) para el resultado real. Las comprobaciones visuales
y científicas siguen siendo obligatorias antes de publicar resultados. No
se publicaron las páginas en el lector ni se declaró evidencia científica.


## Reportes integrados

El adaptador Python acepta únicamente configuraciones y filas precalculadas.
Para magnitudes acotadas, p. ej. prevalencia porcentual, el spec admite
`valueDomain: [0, 100]`; el mismo dominio se mantiene entre vistas.
Los estados de montaje fallido conservan la tabla estática de evidencia.
