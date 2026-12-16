# Handoff · BR-09 PCA · 29 de noviembre de 2026

**Estado de cierre de conversación:** PR #30 — auditoría documental y preparación, NO ejecución nueva. HF-02 PENDING y visor PLAN_ONLY. La integración técnica de esta auditoría no significa aprobación humana ni científica. No fusionar #20: es una rama histórica multifuncional.

## Evidencia y recuperación

- Main inicial post-#29: `77af440ab8efb83ef2e7fe7957412589c985b298`; fuente #20 head `5b9af7aec4df4bc7802a95d07dcf9f9dd7b658cb`.
- Los 43 resultados declarados no se encuentran en `research/continuation_results/`, ni en el historial Git accesible de esa ruta. [CI de #20, run 46223639538](https://github.com/jcval94/DataCollectionMov/actions/runs/46223639538): failure, sin artefactos devueltos ni enlaces de recuperación en la discusión de #20. El test `test_recorded_output_hashes_and_guide_are_current` falla: `research/guide_build.json` tiene hashes obsoletos de `entry_pack/questions_master.json` y `research/execution_registry.json` en #20. Esta anomalía no refuta los números PCA, pero impide fusionar esa rama directamente; no reparar sus archivos canónicos desde este PR.
- [CI del PR #30, run 46348908864](https://github.com/jcval94/DataCollectionMov/actions/runs/46348908864): éxito sobre commit `2c52e48cefc792bb1601a6d5afdc4455e9cba924`; constituye QA del contrato existente, no aprobación de PCA ni garantía de que se ejecutaron tests de módulos fuera del workflow.
- Si otro agente encuentra el directorio de resultados original, ejecutar `python preflight.py --verify-originals /ruta/continuation_results`. La comprobación exige los 43 archivos y sus SHA256 exactos, rechaza faltantes, extras y corrupción, y no altera nada. Si algunos coinciden, conservar evidencia de recuperación parcial; nunca reconstruir archivos desde HTML y declarar coincidencia sin bytes originales.
- [Vista privada de auditoría](https://bob-ross-laboratorio-jc.jcval94.chatgpt.site/informes/research/visualization/pca/audit/index.html) documentada en QA.md. No renovar ni reemplazar el lector durante esta entrega; el integrador coordina las próximas versiones con otras ramas.

## Ajuste preparado (no ejecución PCA)

El control archivado con 60 etiquetas elimina duplicados exactos, no redundancia jerárquica. `redundancy_plan.json` fija una tercera representación antes de calcular:
- 64 etiquetas brutas clasificadas una vez; 4 exclusiones históricas confirmadas.
- Seis grupos OR (árbol, montaña, nieve/invierno, motivo construido, nube y marco), más 21 variables individuales: 27 columnas candidatas. Sensibilidad sin marco: 26. Ambas centradas/estandarizadas y con 381/378.
- `SNOWY_MOUNTAIN` solo en montaña. `SNOW/WINTER` en nieve/invierno. La prueba conserva la información tipo árbol y tipo construcción únicamente en las 60 etiquetas históricas; el control OR pierde deliberadamente detalle, no supone independencia. OCEAN/WAVES/BEACH siguen separados.
- El preflight verifica SHA, esquema, exclusiones, grupos disjuntos, roster y tres ceros; no transforma episodios reales, calcula covarianza, ajusta PCA ni produce scores. El helper OR se prueba sobre fixtures sintéticos. El manifiesto `preflight_manifest.json` registra las huellas y la geometría prevista, no resultados.

## Comprobación local

Desde la carpeta audit:
```sh
git fetch origin research/bob-ross-associations-pca-clustering
python audit_pr20.py --check
python preflight.py
python preflight.py --check-manifest
python -m unittest -v test_audit test_preflight
```

## Próximo prompt para integrador (autocontenido)

> En jcval94/DataCollectionMov, parte de main actualizado y revisa PR #30 (audit/ross-pca-pr20), BR-09, `research/PCA_DESIGN.md`, `research/visualization/pca/audit/{HANDOFF.md,PROTOCOL.md,redundancy_plan.json}` y HF-02. Audita compatibilidad e integra solo documentación/código de auditoría y preflight, sin fusionar #20 ni promover resultados. Confirma si existe decisión humana explícita para PCA; si sigue PENDING, conserva PLAN_ONLY. Si HF-02 autoriza específicamente PCA, recupera originales verificándolos o implementa ejecución aislada con las 8 especificaciones históricas y las 8 de control reducidas congeladas (sin cambios post hoc). Aplica nulo, bootstrap, estabilidad de subespacios, matching y reglas de cierre de PROTOCOL. Revisa los hashes de todos los archivos y la separación entre pesos, scores, cargas, autovalores; actualiza visor/atlas solo con bundle revisado bajo sus contratos. No activar otras O2/O3, no aprobar HF03/HF04, no producir audiovisual.
