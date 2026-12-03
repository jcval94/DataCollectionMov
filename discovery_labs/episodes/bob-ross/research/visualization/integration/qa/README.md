# Auditoría integrada posterior al PR #29 · 29-11-2026

Base: `77af440ab8efb83ef2e7fe7957412589c985b298` (main). Alcance: PR #28 (118 archivos) y #29 (15); no se importan los experimentos de #20 ni otras ramas. [Informe visual](report.html) · [HF-02 v03](../../../../human_feedback/HF-02/v03/report.html).

## Evidencia y resultado técnico

- **P1, corregido:** `hf-audit/verify_evidence.py` comparaba el banco activo de 17 preguntas contra el hash del banco original de 14 en el manifiesto V4. Recuperado desde `ed37bcbd` y archivado en `hf-audit/evidence/questions_master.v4.json` (no otro banco canónico). SHA-256 `04b433731776e49970d16ff045fbdf5e291732ddef7f6210ec6efbf7ab4173f5`; el test vuelve a comparar todos los hashes, incluidas las cifras originales archivadas. No se cambia `numerical_checks.json` ni guía V4.
- **Entorno local limitado:** Chromium local es un wrapper cuyo binario `/usr/lib/chromium/chromium` no existe; Playwright install devuelve 403. La extensión conectada requiere contexto de navegador original; el navegador remoto no tiene permiso para acceder al proyecto local privado. No se expone el repositorio ni se crea lector alternativo. Los flags del checkpoint v03 siguen pendientes de aceptación completa; CI sí renderizó a ambos anchos (ver resultados finales). No se confunde render de SVG/PDF con HTML interactivo.
- **P1, mitigado en v03:** se fijan escalas de tamaño y cambios 0–381 y silhouette −1…1; se separa O1 del control histórico O2, y se muestran exactamente los valores archivados. En guía/V02 la advertencia de «grupo de tres persiste» es interpretable solo como tamaño mínimo y medoid estable, NO identidad de los miembros fuera de k=4. V03 explicita esta limitación sin reescribir informes.
- **P1, pendiente:** revisión humana de legibilidad, contraste, recortes de marcas SVG, foco perceptible, tap real y lector de pantalla. Verificaciones automáticas y DOM no certifican WCAG. Los enlaces externos están inventariados; [comprobación externa](evidence/external_links.md): cinco recuperados, cinco limitados por el lector (no equivale a 404); tres rutas del repositorio verificadas en el árbol.

## Ejecución reproducible

Desde la raíz:

```sh
Q=discovery_labs/episodes/bob-ross/research/visualization/integration/qa
python "$Q/build_hf03.py"  # solo deriva v03 de HTML/JSON archivados
bash "$Q/run_contracts.sh"
# Solo si Chromium y Playwright ya disponibles:
CHROMIUM_EXECUTABLE=/ruta/a/chromium bash "$Q/run_browser.sh" qa-browser-evidence
```

El job independiente `bob-ross-visual-qa.yml` provisiona Chromium en el runner de GitHub, ejecuta los harnesses existentes y el nuevo ensayo transversal a 360 y 1280 px; guarda capturas y log en artefacto privado de Actions. Solo permisos contents:read, sin deployment, sin cambios de gates ni resultados. Revisar salida, no inferir PASS por presencia del archivo. La auditoría local tiene evidencia en `evidence/`.

## Criterios de aceptación global

QA actual: sin desbordamiento global y sin recorte de títulos, ejes, etiquetas o leyendas; tablas con scroll local; foco visible y Tab/Enter/flechas; tap selecciona la misma observación que teclado; filtros/denominador/tabla y CSV/JSON corresponden; enlace a atlas abre SxxEyy correcto, persiste tras recarga; navegación/regreso; sin solicitudes externas ni errores; alternativas sin JS; y revisión visual humana de capturas. Inspeccionar el lector privado solo cuando se autorice sincronizar la versión exacta validada; no actualizar por este PR.

## Conservación

HF-02 v01/v02, HF-00/HF-01, datos, resultados, registro, guía V4/V5 y manifiestos ya incorporados no se sobrescriben. DR-04/DR05b diferidos, HF-02 PENDING, O2 futura bloqueada, O2 histórica WITHHELD_PENDING_HF02, O3 condicional, HF-03/HF-04 no iniciados, audiovisual BLOCKED. No se revisa o aprueba #20.

**CI 46349335205:** detectó no determinismo de orden en el manifiesto V5 al reconstruir en otro checkout; se ordenan rutas de inputs/outputs en el generador y se regenera exclusivamente el manifiesto. Los hashes de todas las salidas existentes son idénticos.

## Chromium real: ejecución 46349617259

[Run y logs](https://github.com/jcval94/DataCollectionMov/actions/runs/46349617259) · [artefacto de 20 archivos](https://github.com/jcval94/DataCollectionMov/actions/runs/46349617259/artifacts/15345503916) · [log preservado](evidence/browser_46349617259.log) · [contact sheet de capturas reales](evidence/browser_contact_46349617259.jpg). SHA de ZIP reportado por Actions: `fafce5245f51d03a0e141136a5c92d02a844a3767419d6d4bf9ef85304b772c2`.

- CI: contratos y navegador instalado PASS (Ubuntu 24.04, Chromium 141.0.7390.37). Asociaciones 5 anchos PASS; clusters 360/1280 PASS; PCA 5 anchos PASS (fixture sintético), cinco páginas integración 360/1280 PASS, teclado, descarga y fallback. Núcleo: 4 vistas fixture PASS; expectativa `noscript` falla. El atlas excede ancho global a 360 (P0); la suite transversal tenía timeout de download (P1) y no completaba páginas restantes. El harness se mejora para aislar páginas, conservar evidencia y detectar nodos que desbordan.
- Inspección de capturas de guía/agrupamiento: encabezados, controles y lectura general legibles; a 360 las columnas de metadatos (p. ej. Incertidumbre) quedan demasiado juntas. No certificar contraste/foco/lector de pantalla. Las capturas antiguas de HF v02 colisionaban por nombre; se corrige solo el harness, no los informes.
- No activar ningún gate ni sincronizar lector: QA NO ACEPTADA.

## Chromium real: ejecución final de auditoría 46350070465

[Run](https://github.com/jcval94/DataCollectionMov/actions/runs/46350070465) · [94 archivos de evidencia privada](https://github.com/jcval94/DataCollectionMov/actions/runs/46350070465/artifacts/15345763061) · [log preservado](evidence/browser_46350070465.log) · [resultados por documento, ancho y vista](evidence/browser_current_46350070465.json) · [lámina de capturas](evidence/browser_contact_46350070465.jpg). Commit probado: `25698b01ea976cb4587c10e633d275a9f16eba39`. SHA-256 de ZIP reportado por Actions: `5bfd5a7dca6dea7f3900ae3898ab3e716c447abf0d529f580885db44d62e4700`. Lámina recortada/escalada a partir de PNG reales; los PNG originales permanecen en Actions. Esta actualización documental no modifica el HTML de HF-02 v03 probado.

**28 combinaciones documento × ancho, 28 capturas, 23 PASS y 5 FAIL.** Contratos, núcleo compartido (incluido fallback sin JS corregido en el harness), asociaciones (5 anchos), clusters (suite aislada a 360/1280) y PCA (5 anchos, fixture/PLAN_ONLY) pasaron. En la prueba transversal:

| Severidad | Observación | Evidencia / alcance |
|---|---|---|
| P0 | Atlas móvil desborda | 609 px de scrollWidth a viewport 360; no completó su suite dedicada. La prueba de enlace S09E10 desde clusters, recarga y regreso sí pasa a ambos anchos. A 1280 la apertura pasa; no equivale a inspección completa del atlas. |
| P1 | Descargas consecutivas | `cluster-profile` JSON vista 2 y `ross-clusters-o1-group-sizes` JSON k6 no disparan evento en 6 s, a ambos anchos (4 combinaciones). Las suites aisladas pasan; causa aún no determinada. |
| P1 | Teclado intermitente | En suite de integración heredada, Enter no cambia `aria-pressed` de `ross-o1-grid`; la ejecución anterior y la prueba transversal pasan ese control. No declarar resuelto. |
| P1 | Accesibilidad visual/manual | Capturas muestran metadatos compactados a 360; quedan contraste, indicador de foco, recorrido completo con lector de pantalla y comprobación manual de tacto. |

**HF-02 v03:** PASS automatizado en 360 y 1280; tres figuras y cuatro estados de vista, selección con teclado y tap/click, JSON exacto y filas CSV, fallback, viewport=scrollWidth, sin errores de página ni peticiones externas. La lámina muestra el encabezado y contexto primero, y silhouette en escala teórica −1…1. Una figura legible no constituye aceptación del paquete ni corroboración científica. No declarar certificación WCAG. La revisión de metadatos históricos, sumas, valores archivados y escalas sigue vigente.

**Conclusión: QA global NO ACEPTADA.** El lector privado no se tocó; sin HF-02 aprobado, ni nuevos experimentos, ni publicación audiovisual. Los defectos son criterios para un siguiente cambio técnico independiente; no se alteran retrospectivamente las versiones históricas.

## Continuación tras decisiones de JC (29-11-2026)

[Acta HF-02 v03](../../../../human_feedback/HF-02/decisions/v03-2026-11-29.md) · [auditoría documental y de representación](../../../experiments/br09/annotation_audit/README.md). Sin cambios en v03, CSV o registro de ejecución. QA de seguimiento:
- Atlas: se acota el grid móvil con minmax(0,1fr) y se contienen los scrollports de mosaico/tablas y el caption accesible posicionado. No se oculta globalmente el overflow. Nueva aserción de scroll global y local con tabla abierta; se regenera HTML y solo su hash.
- Descargas: los cuatro timeouts anteriores coinciden con la 11.ª solicitud del frame. La [implementación de Chromium LocalFrame::ShouldThrottleDownload](https://chromium.googlesource.com/chromium/src/+/367e6b86b25babd39bb5e7c962dea15bbbba293c/third_party/blink/renderer/core/frame/local_frame.cc) documenta límite de 10 y ventana de un segundo. Hipótesis causal comprobable en CI; se espacia la prueba después de ocho solicitudes, sin desactivar protección, sin reintentos silenciosos y comprobando todas las vistas. No es garantía de descargas automatizadas masivas.
- Teclado: esperar dos frames de layout tras desplazamiento antes de Tab al primer mark real y Enter, para no escribir durante un redibujo inicial por ResizeObserver. Si vuelve a fallar, conservar la evidencia y tratar como problema de aplicación, no aprobar por repetición.
- Se añaden dos pruebas de la auditoría de representaciones, sin modelos. Validación por commit pendiente; no sincronizar hasta completar y documentar QA de versión exacta.

CI 46354596829: atlas supera reconstrucción de bytes y pruebas de datos; clusters detectó el hash viejo del manifiesto del atlas (dependencia explícita). Se actualiza el hash de esa entrada, no los resultados ni el HTML de clusters; se añade fallback sin JS y contraste local de celdas atenuadas. Reejecutar suites completas.

CI 46354881522: contratos PASS, 29/30 combinaciones de navegador PASS; las exportaciones espaciadas y prueba Tab/Enter pasan sin omitir vistas. Atlas 360 persiste a 609 px incluso con regiones de 304 px de ancho; añadido containment de scrollports y ocultación explícita de contenido colapsado, más diagnóstico de contribución al overflow si falla. Se incorpora prueba del lector candidato (copia del wrapper v5, sin publicación); navegar al contexto, HF02 y auditoría, exportar JSON dentro de iframe, recargar y conservar selección.

CI 46355368425: contratos PASS, lector candidato PASS a 360/1280, transversal 29/30. El diagnóstico de overflow aisló el elemento `p#source` (ocultarlo temporalmente en el diagnóstico redujo 609 a 360); los scrollports ya no son el origen. Se agrega `overflow-wrap:anywhere` solo a ese párrafo para preservar los enlaces íntegros, más aserción y capturas de fuentes. Sin clipping global ni cambio de datos. Repetir aceptación.

## Aceptación técnica de seguimiento — 46355748152

**PASS: 30/30 combinaciones (15 documentos × 360/1280), 136 descargas comprobadas en la suite transversal, 0 fallos.** SHA de código probado: `287ed13d70e745d0ddc43d91ba10a37b36b0d309`. [Run](https://github.com/jcval94/DataCollectionMov/actions/runs/46355748152) · [113 archivos de evidencia](https://github.com/jcval94/DataCollectionMov/actions/runs/46355748152/artifacts/15348571885) · [log](evidence/browser_46355748152.log) · [resultados](evidence/browser_current_46355748152.json) · [lámina](evidence/browser_contact_46355748152.jpg) · [estado con hashes](evidence/browser_followup_status.json). El ZIP recuperado coincide con el SHA de Actions: `6606dd6fdeb84e1fe660b386b9e32c9f98a00dfd587945237e165092c82ec273`. Se conserva el [log anterior 46355368425](evidence/browser_46355368425.log) con diagnóstico real.

- Contratos compartidos y episodio, catálogo e integración: PASS. Núcleo compartido 360/1280, asociaciones y atlas a 360/390/768/1280/1440, clusters 360/1280, PCA fixture 5 anchos, integración heredada 5 documentos × 2 y lector candidato 360/1280: PASS. El atlas verifica 403 episodios, filtros y denominadores, invitados y ceros, inspector, flechas, eventos observación, recarga, pares y clusters, CSV/SVG, fallback sin JS, contraste de celdas atenuadas y scroll local con tabla expandida. El enlace de fuente ya se ajusta al ancho sin clipping.
- Revisión visual directa de capturas Chromium del atlas, fuente, lector (contexto, HF-02 y auditoría) y auditoría: contenidos legibles, navegación local, hashes literales con saltos, sin recorte global observado. Figuras mantienen escala y población; la evidencia documental no introduce resultados de modelos. La lámina deriva de capturas reales, los PNG originales están en Actions.
- Lector candidato: entrada contexto, tabs de 44px con desplazamiento local, flechas y selección, interacción táctil emulada, exportación JSON dentro de iframe, recarga; conserva dos pestañas experimentales **no aprobadas** preexistentes. Coincidencia de bytes de documentos enlazados con el commit probado; v03 y auditoría no se reescriben.
- Limitaciones: no se probó un lector de pantalla ni un dispositivo táctil físico; contraste comprobado por puntos y revisión visual no son certificación WCAG. No todos los enlaces externos pudieron recuperarse. El alcance es QA de borradores de investigación, no validación científica ni publicación pública. No alterar flags de manifiestos históricos que representan su estado al generarse; este registro posterior documenta la aceptación técnica.
- Q3 de JC permite sincronizar **solo** la versión privada exacta validada. No implica aprobación de HF-02, promoción de O2, activación de O3, HF-03/04 ni producción audiovisual.
