# Registro de QA · núcleo compartido

**Alcance:** implementación de infraestructura y transferencia con fixtures
sintéticos etiquetados. No se evaluó ninguna hipótesis ni se usó un resultado
real de Bob Ross u otro episodio.

## Ejecutado

- Python 3.12.14: **19 pruebas** del contrato, referencias, integridad y
  estados. Dos manifiestos válidos contra el esquema HF canónico.
- Node v24.22.3: **18 pruebas** de normalización, invariantes de presentación,
  exportación, proyección, escalas y construcción/eventos de DOM de las cinco
  familias. Las 5 pruebas de DOM usan un doble mínimo, no navegador.
- Generador determinista: `python build_fixtures.py --check`.
- Revisión de fuentes: ningún acceso HTTP/CDN en el runtime; datos sintéticos
  permitidos, hash de bytes comprobado. Los dos manifiestos siguen en DRAFT
  y un intento de `--ready` debe rechazarlos.
- Transferencia: dos dominios independientes, cinco familias verificadas por
  pruebas con fixtures. No se ejecutaron nuevos cálculos de investigación.

## Pendiente de ejecución en Chromium real (bloqueo del entorno)

El intérprete de Playwright estaba disponible pero el ejecutable del Chromium
instalado apuntaba a un binario inexistente. La descarga de navegador por
Playwright fue rechazada; el navegador conectado pidió un contexto inexistente,
y el navegador remoto bloqueó el protocolo de archivo local. Por tanto no
pudo ejecutarse la suite visual `tests/browser_qa.py`; se entrega para
ejecución reproducible, sin marcar `mobile_checked` o `desktop_checked`
como verdaderos. Las pruebas de DOM **no** sustituyen la inspección visual,
la accesibilidad con tecnologías de asistencia ni la revisión científica.

| Control pendiente | Criterio de aceptación |
|---|---|
| 360 y 1280 px | Página sin overflow global; scroll local accesible; revisar todas las marcas, etiquetas, ejes, leyendas, contraste y textos no recortados. |
| Interacción real | Tab/foco/Enter, clic, tap y hover equivalentes; tabla y filtro; inspector autorizado, estados y restablecimiento. |
| Datos y exportación | Comparar valores exactos, observar 0 vs null, signo, intervalos, escala igual y denominador actualizado; descargar CSV/JSON y contrastarlos con la vista. |
| Offline y errores | Carga local sin solicitudes externas, sin errores de consola; configuración inválida muestra alerta sin marcas. |
| Accesibilidad | Revisar árbol accesible, contraste de marcas/controles/textos, foco visible, navegación por teclado y lector de pantalla; no hay certificación WCAG. |
| Lector del episodio | No aplicable al fixture; antes de integrar un episodio, validar su lector/versionado y derechos. |

Los indicadores de revisión no se generan automáticamente. Para un módulo
científico real, añadir comparación independiente contra los datos de
investigación, auditoría de privacidad/derechos y revisión humana de
interpretación según el protocolo. Este PR no modifica gates ni aprobaciones.
