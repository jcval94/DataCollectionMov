# Auditoría integrada posterior al PR #29 · 29-11-2026

Base: `77af440ab8efb83ef2e7fe7957412589c985b298` (main). Alcance: PR #28 (118 archivos) y #29 (15); no se importan los experimentos de #20 ni otras ramas. [Informe visual](report.html) · [HF-02 v03](../../../../human_feedback/HF-02/v03/report.html).

## Evidencia y resultado técnico

- **P1, corregido:** `hf-audit/verify_evidence.py` comparaba el banco activo de 17 preguntas contra el hash del banco original de 14 en el manifiesto V4. Recuperado desde `ed37bcbd` y archivado en `hf-audit/evidence/questions_master.v4.json` (no otro banco canónico). SHA-256 `04b433731776e49970d16ff045fbdf5e291732ddef7f6210ec6efbf7ab4173f5`; el test vuelve a comparar todos los hashes, incluidas las cifras originales archivadas. No se cambia `numerical_checks.json` ni guía V4.
- **P0, pendiente:** Chromium local es un wrapper cuyo binario `/usr/lib/chromium/chromium` no existe; Playwright install devuelve 403. La extensión conectada requiere contexto de navegador original; el navegador remoto no tiene permiso para acceder al proyecto local privado. No se expone el repositorio ni se crea lector alternativo. Los flags de render 360/1280, teclado e interacción siguen falsos. No se confunde render de SVG/PDF con HTML interactivo.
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

## Criterios de aceptación pendientes del entorno de navegador

QA actual: sin desbordamiento global y sin recorte de títulos, ejes, etiquetas o leyendas; tablas con scroll local; foco visible y Tab/Enter/flechas; tap selecciona la misma observación que teclado; filtros/denominador/tabla y CSV/JSON corresponden; enlace a atlas abre SxxEyy correcto, persiste tras recarga; navegación/regreso; sin solicitudes externas ni errores; alternativas sin JS; y revisión visual humana de capturas. Inspeccionar el lector privado solo cuando se autorice sincronizar la versión exacta validada; no actualizar por este PR.

## Conservación

HF-02 v01/v02, HF-00/HF-01, datos, resultados, registro, guía V4/V5 y manifiestos ya incorporados no se sobrescriben. DR-04/DR05b diferidos, HF-02 PENDING, O2 futura bloqueada, O2 histórica WITHHELD_PENDING_HF02, O3 condicional, HF-03/HF-04 no iniciados, audiovisual BLOCKED. No se revisa o aprueba #20.

**CI 46349335205:** detectó no determinismo de orden en el manifiesto V5 al reconstruir en otro checkout; se ordenan rutas de inputs/outputs en el generador y se regenera exclusivamente el manifiesto. Los hashes de todas las salidas existentes son idénticos.
