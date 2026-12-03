# BR-09 · ¿Sobreviven las familias de paisajes al algoritmo?

**DRAFT / auditoría de solo lectura · O1 archivada parcial · HF-02 PENDING · O2 WITHHELD · O3 CONDITIONAL · audiovisual BLOCKED.**

## Resumen ejecutivo

Bob Ross pasó veinte años en la Fuerza Aérea y recibió formación pictórica durante su destino en Alaska. La técnica húmedo sobre húmedo de William Alexander facilitaba enseñar un paisaje en una emisión. *The Joy of Painting* (1983–1994) reúne 403 episodios, incluidos 22 marcados como invitados; Steve Ross fue uno de ellos. El Smithsonian documenta tres versiones de *On a Clear Day* (S14E08, 1988): estudio, grabación y libro. Un episodio no es necesariamente un lienzo único. Ross murió de linfoma en 1995, pero el catálogo no permite atribuir una escena a emociones o enfermedad. Los derechos de reproducción no se deducen de la colección museística ni del litigio histórico sobre derechos. [Contexto y fuentes reconciliadas](../../CONTEXT_BRIEF.md) · [Handoff y límites](../../../entry_pack/HANDOFF_CONTEXT_ASSOCIATIONS_CLUSTERS_PCA.md).

La prueba original agrupó 381 episodios del anfitrión mediante 12 familias binarias. El máximo de silueta archivado se obtuvo con dos grupos: 378 episodios y tres registros sin marcas positivas. No identifica dos estilos ni demuestra ausencia de objetos en esas pinturas. Con cuatro grupos, el tamaño archivado es 236/106/36/3. Los mismos tres IDs requieren inspección de la anotación: S09E10, S15E04, S26E10. La pregunta nueva cambia el foco de “encontrar k” a “¿existe una estructura que resista cambiar de mecanismo, representación y muestra?”.

**Qué cambió:** el [PR #20](https://github.com/jcval94/DataCollectionMov/pull/20), todavía borrador abierto, ya implementó los cuatro mecanismos. Auditamos su código, protocolo, manifiesto y payload HTML fijados por SHA; verificamos las 92 configuraciones y reconstruimos los 40 acuerdos ARI *ya archivados* únicamente para cotejar su integridad. No se ajustó ningún modelo, no se importaron sus valores ni se promocionó su conclusión. Las 43 huellas de derivados constan en el manifiesto, pero los dos JSON principales no se pudieron recuperar de GitHub a la revisión examinada. No afirmar reproducción completa ni validar estilos. El propio borrador declara que ningún par cumple conjuntamente sus criterios (afirmación en revisión, no resultado aprobado). En **main** falta evidencia multialgoritmo autorizada para responder sí/no.

**Siguiente decisión:** revisar HF-02 y priorizar recuperar y auditar los derivados antes de repetir una sola corrida. Si se autoriza continuar, ejecutar únicamente las celdas faltantes y controles preespecificados; aceptar un catálogo continuo/difuso si los grupos no sobreviven. [Informe HTML DRAFT](index.html) · [Auditoría](AUDIT.md) · [Protocolo](PROTOCOL.md).

## Reutilización y alcance

- **Laboratorio compartido existente**: [O1, silhouette y tamaños](../../visualization/clusters/index.html), [perfiles, coasignación y representantes](../../visualization/integration/cluster_review.html), [atlas con inspector único](../../visualization/atlas/index.html). La vista de este experimento es un resumen de auditoría; no implementa inspector, no copia pinturas ni duplica resultados del PR #20. Los valores históricos O2 permanecen exclusivamente en [HF-02 v02](../../../human_feedback/HF-02/v02/report.html).
- No tocar preguntas canónicas, guía, registros, lector publicado, HF ni módulos compartidos desde este PR. Las rutas relativas son repo-locales. Tras revisión científica y QA, el integrador podrá actualizar **una sola vez** el catálogo de métodos y el adaptador común, no reemplazar el inspector.
- La especificación PCA permanece como ruta hermana [PCA_DESIGN.md](../../PCA_DESIGN.md). Comparar gradientes con grupos en un futuro no los valida independientemente.
- `audit_pr20.py`: solo parseo de JSON incrustado, huellas y cotejo de cifras archivadas (no publica valores ni IDs del PR #20). `comparison_contract.py`: funciones métricas puras probadas sobre datos sintéticos; sin cargador de episodios, modelos, CLI de ajuste ni vía de activación. `build.py`: HTML únicamente desde O1 archivada con hash fijo + metadatos de auditoría. `manifest.json`: entradas y salidas, estado y QA.
- No publicar este borrador en el lector privado, actualizar estados PLAN_ONLY o crear HF-03/04. La autorización del PR técnico no equivale a aprobación de la ciencia.

## QA

Se ejecutaron 14 pruebas Python (incluidas las comprobaciones de derivados archivados y la generación determinista), y se verificaron los destinos de enlaces contra el commit de main. El intento inicial de Playwright no pudo iniciarse por falta de Chromium real. La comprobación posterior del HTML de auditoría O1 (2-12-2026) sí pasó a 360/1280 en Actions, incluida primera pulsación Tab, sin tap de enlaces. El HTML privado no está certificado en navegador y no se sincroniza el lector. [QA](QA.md).

## Reproducción sin ajustar modelos

Desde la raíz del repo, con Python 3.10+ y acceso a referencias históricas:

```sh
EP=discovery_labs/episodes/bob-ross
BR=$EP/research/experiments/br09
REF=5b9af7aec4df4bc7802a95d07dcf9f9dd7b658cb
BASE=77af440ab8efb83ef2e7fe7957412589c985b298
TMP=$(mktemp -d)
# Si REF no está local, git fetch origin refs/pull/20/head (sin checkout/merge).
git show "$REF:$EP/research/continuation_guide.html" > "$TMP/pr20_guide.html"
git show "$REF:$EP/research/CONTINUATION_PROTOCOL.md" > "$TMP/pr20_protocol.md"
git show "$REF:$EP/research/run_continuation.py" > "$TMP/pr20_run.py"
git show "$REF:$EP/research/continuation_manifest.json" > "$TMP/pr20_manifest.json"
git show "$BASE:$EP/research/results/o1_results.json" > "$TMP/o1_results.json"
git show "$BASE:$EP/research/execution_registry.json" > "$TMP/execution_registry.json"
python "$BR/audit_pr20.py" "$TMP" > "$TMP/audit_checks.json"
diff "$BR/audit_checks.json" "$TMP/audit_checks.json"
BR09_AUDIT_SOURCE="$TMP" python "$BR/test_br09.py"
python "$BR/build.py" "$TMP/o1_results.json" "$TMP/execution_registry.json" --check
# Opcional: browser QA sobre index.html, Chromium + Playwright instalados.
python "$BR/browser_qa.py" --chromium /usr/bin/chromium
```

No ejecutar `run_continuation.py`: es una corrida monolítica que también reajusta asociaciones y PCA. En particular, la auditoría no vuelve a producir los cálculos de esa rama; la profundización específica posterior tiene su propio adaptador y protocolo. Si el commit o un hash cambia, informar y volver a auditar; no sustituir el pin por el head móvil.

## Continuación · recuperación y diagnóstico de vecinos (29-11-2026)

[RECOVERY.md](RECOVERY.md) documenta la comprobación de Actions, las limitaciones de los derivados y el análisis de pertenencias **ya archivadas**. [Inventario recuperado](recovery_inventory.json) y `diagnose_pr20.py` permiten repetir una lectura local de núcleos de coasignación, sensibilidad a representación y ceros, ruido y cercanía en scores PCA, sin ajustar modelos ni duplicar el atlas. La salida diagnóstica privada no se incorpora al HTML autorizado, registro ni lector. HF-02 sigue pendiente; no confundir revisión de borrador con aprobación.

## Estudio específico autorizado · 29-11-2026

La decisión de JC permite una ejecución O2 **acotada a BR-09**, programada en [study/PROTOCOL_CORES.md](study/PROTOCOL_CORES.md) antes de calcular. [Reproducción y alcance](study/README.md), [decisión](study/DECISION.json), [manifiesto técnico](study/execution_manifest.json). Se completó el presupuesto de ajustes fijos previsto; la evidencia científica detallada y la visualización se entregan únicamente para revisión privada. No se cambia el estado global de HF-02 ni la integración; se conserva el HTML anterior de auditoría con sólo O1 y metadatos.

## Cierre de esta ronda · 02-12-2026

[Cierre y traspaso](CLOSURE.md): QA de navegador del HTML histórico, verificación de recuperación de entregables privados y límites de reapertura. El mapa consolidado del episodio ya referencia este PR. No reinterpretar el HTML histórico O1 como informe del estudio privado.
