# VISUAL_DESIGN — contrato reusable de AI Discovery Labs

> Aplicar [Scientific Visual Storytelling](../skills/scientific-visual-storytelling/SKILL.md) en cada episodio y adaptar esta plantilla en `entry_pack/VISUAL_DESIGN.md`. En episodios existentes, ampliar el documento sin borrar el diseño local. No generar figuras de resultados mientras no haya evidencia ejecutada. No crear otro banco de preguntas.

## 1. Propósito y alcance

- Episodio/dataset, pregunta humana, unidad observacional, cobertura, derechos y fuentes (no fijar un dominio universal).
- Prioridades de visualización y decisión que cambia cada figura. Elegir modelos/representaciones pertinentes; PCA, mapas y clusters no son requisitos generales.
- Definir visual principal, robustez/adversarial e inspector o alternativa de tabla/explicación cuando sea útil. Si los datos no permiten una, explicar el bloqueo.

| ID de gráfica | ID canónico de pregunta | Mensaje/pregunta | Población/grano/filtros | Métrica/n/denominador/referencia | Diseño/escala | Incertidumbre y rival | Evidencia/código | Estado/derechos |
|---|---|---|---|---|---|---|---|---|
| [estable] | [existente] | [falsable] | [definir] | [definir] | [pertinente] | [definir] | [ruta prevista/real] | PLAN_ONLY/BLOCKED/MEASURED |

En la fase inicial, los IDs y fuentes de cálculo pueden quedar previstos con estado PLAN_ONLY; nunca generar puntos ficticios con apariencia de evidencia.

## 2. Separar cálculo, módulo y presentación

- Mantener datasets y artefactos de experimentos existentes como fuente de verdad. Un módulo visual consume resultados versionados y puede generar agregados de presentación trazables; no reentrenar ni modificar resultados científicos originales por conveniencia gráfica.
- Para trabajo nuevo paralelo, usar carpetas no solapadas dentro de `discovery_labs/episodes/<slug>/research/visualization/<module>/`. Los repos/episodios existentes pueden conservar otras rutas cuando no haga falta migrarlas.
- Referenciar, no copiar, lógica común de accesibilidad, exportaciones, render y validación. No crear un framework obligatorio; extraer componentes compartidos solo cuando haya al menos dos usos comprobados o una necesidad transversal clara.
- Un integrador único actualiza la guía, Human Feedback, índices, estados y lector. Cada módulo independiente se prueba y revisa antes de integrar. No promover O2/O3 ni modificar aprobaciones automáticamente.

Estructura de módulo sugerida para integración:

```text
research/visualization/<module>/
  README.md           # alcance, preguntas, estado, fuentes, comandos y límites
  manifest.json       # origen, estado, inventario de figuras/referencias/QA
  build.py            # o script reproducible, sin dependencia obligatoria de red
  index.html          # vista de revisión local, no reemplaza el lector del episodio
  charts/             # SVG/PNG o recursos interactivos locales accesibles
  data/               # derivados mínimos permitidos, sin duplicar datos sensibles
  tests/              # invariantes numéricas, filtros, vacío y referencias
```

**Contrato mínimo de entrega de módulos** (no es un schema nuevo de Human Feedback): `manifest.json` incluye `episode_id`, `module_id`, `source_commit`, `status` (DRAFT/MEASURED/BLOCKED/PLAN_ONLY), `charts` y `limitations`. Cada figura de `charts` usa exactamente los campos de `properties.charts.items` del [schema oficial HF](HUMAN_FEEDBACK_CHECKPOINT_SCHEMA.json); rutas de recursos propias relativas al módulo; identificar fuente/código externos mediante referencia explícita resoluble desde el repositorio. Al incorporar una figura en un checkpoint, copiar/referenciar recursos permitidos con rutas válidas desde la versión del checkpoint y completar los campos QA tras las pruebas reales. Un módulo sin evidencia puede tener `charts: []` y explicar qué falta. No congelar una nueva API de render ni un segundo schema de checkpoint.

## 3. Qué generalizar y qué no

| Compartido | Adaptador del episodio |
|---|---|
| Metadatos, IDs, pruebas de n/denominadores, escalas, contrastes y trazabilidad | Diccionario, unidades reales, tratamiento de faltantes, filtros y métodos |
| Paleta accesible, leyendas, formato, tabla alternativa, interacción teclado/tap, estado vacío, exportaciones | Especialización de dominio, etiquetas/mapas, contexto, narrativa y derechos |
| Validación offline, reporte de QA y compatibilidad con Human Feedback | Agregados, pruebas estadísticas, modelos, resultados y conclusiones |
| Inspector configurable por ID y atributos permitidos | Qué campos pueden mostrarse; privacidad, licencias y qué aporta valor |
| Estrategia de publicación y versión por episodio | Reader/ruta de acceso concretos; mantener permisos y no desplegar sin autorización |

No acoplar el núcleo común a temporadas, pinturas, ventas, partidos, países ni un modelo particular. Un renderer no ejecuta hipótesis ni decide si un resultado es científicamente válido.

## 4. Pruebas y entrega

- Comparar cada figura con sus datos derivados y fuente. Recalcular independientemente las cifras clave, comprobar n/filtros, baseline, incertidumbre, escalas, extremos, ausentes y límites de interpretación.
- Inspeccionar HTML real a 360 y 1280 px y las medidas adicionales del episodio; revisar teclado, tap, foco, filtros, exportación, contraste y errores. Si no se puede ejecutar una prueba, documentarlo sin marcarla realizada.
- Versionar los recursos y registrar SHA/hash de fuente cuando exista, versión de código, transformaciones y licencia. No usar APIs de pago ni dependencias externas por defecto.
- Reutilizar el lector autorizado y verificar su render antes de enlazarlo. Para HF, guardar bajo `human_feedback/HF-XX/vNN/` y ejecutar el validador real `validate_human_feedback.py --checkpoint ... --ready` cuando esté listo. QA técnica no implica aprobación.
