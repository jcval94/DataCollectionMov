# Anatomía de un paisaje · BR-09 · laboratorio PCA

**PLAN_ONLY.** Módulo de presentación autónomo siguiendo [PCA_DESIGN](../../PCA_DESIGN.md), [scientific-visual-storytelling](../../../../../shared/skills/scientific-visual-storytelling/SKILL.md) y [VISUAL_DESIGN_TEMPLATE](../../../../../shared/templates/VISUAL_DESIGN_TEMPLATE.md). Conserva la pregunta canónica BR-09, relacionada con BR-07. No modifica resultados, gates, archivos de contexto, guía, lector ni checkpoints. El análisis científico sigue pendiente: HF-02 no aprobado, O2 futura bloqueada. No se ejecutó PCA sobre las pinturas ni se incorporó evidencia retenida.

El repertorio televisivo de Ross y su experiencia en Alaska abren la pregunta de un gradiente de motivos, sin permitir atribuir geografía, emoción ni causalidad. [Contexto documentado](../../CONTEXT_BRIEF.md). Se planea comparar 381 episodios GUEST=0 vs 378 excluyendo los tres registros de ceros S09E10/S15E04/S26E10 (no necesariamente pinturas vacías), etiquetas no autorales vs 12 familias; centrado vs estandarizado. Los 403 episodios son cobertura auditada, no n del PCA.

## Figuras (diseño; todavía no resultados)

| ID | Vista | Contraste y límite |
|---|---|---|
| BR09-PCA-01 | Varianza individual, acumulada 0–100% y P95 del nulo si existe | No confundir varianza con significado ni nulo con IC |
| BR09-PCA-02 | Hasta seis pesos por signo, escala fija ±1, prevalencia, tabla de todos | El signo es arbitrario; no confundir dirección, score y carga |
| BR09-PCA-03 | Score seleccionado vs. PC1 (o PC2 si PC1), tabla exacta, inspector | Ejes lineales con márgenes independientes; sin biplot de unidades incompatibles |
| BR09-PCA-04 | Tres episodios más bajos, altos y centrales cuando n permite; regiones disjuntas | Empates deterministas por ID; atributos, no imágenes |
| BR09-PCA-05 | Varianza por rango, correlaciones alineadas sobre IDs comunes, ángulos entre subespacios | PC1 no equivale automáticamente a PC1 de otra representación; MCA separado |
| BR09-PCA-06 | Score vs. conteo de 64 etiquetas, ceros y estabilidad | Un gradiente de codificación puede explicar la señal |

El manifiesto deja `charts: []` y registra los diseños (no cifras ficticias). No hay gráficos cuantitativos visibles en la vista PLAN_ONLY. El HTML es autocontenido y offline, con controles, foco, tap, tablas y exportaciones para evidencia revisada. El lector general no se cambia.

## Contrato del bundle futuro

El visor no ajusta modelos. El cálculo científico separado autorizado produce CSV/JSON y revisión. Entrada JSON:

- Raíz: `status=MEASURED_REVIEWED`, `method=PCA`, `source_commit` (SHA40), `dataset_hash` (SHA256), `approval_ref`, `evidence_ref`, `code_ref`, `licence`, `reference_id`, `variants[]`, `comparisons[]` opcional. Referenciar rutas verificables. Referencia: labels/centered/381.
- Variante: `id,label,representation` (labels/families), `scaling` (centered/standardized), `population,period,n,transformation,redundancies,excluded_variables[],sign_rule,total_variance,variables[],components[],scores[]`. Variables: `id,definition,prevalence` en (0,1). Excluir constantes, documentar redundancias. Preparar hasta ocho cruces de escalado, representación y población cuando estén autorizados, nunca fingir una variante ausente.
- Componente: `id=PC1..PCk,eigenvalue,variance_ratio,weights` (todos los pesos unitarios), `interpretation_status` PENDING/UNSTABLE/REVIEWED_INTERPRETABLE. Solo el último admite `interpretation,rival,stability_note` y requiere `stability={method,resamples,low,median,high}` (métrica 0–1, definir intervalo). Opcional `parallel_q95` (fracción 0–1 del mismo rango) con `parallel_method` por variante (documentar permutaciones, semilla, bloques, dependencias). Espectro completo, sin renormalizar primeros PCs.
- Score: `episode_id,title,season,scores` mapa PC→valor, `motifs[]` positivos según representación, `label_count` positivos entre 64 etiquetas no autorales, `zero_record` booleano. Opcional `memberships[]` con status MEASURED_REVIEWED, method, group, evidence_ref. No imágenes.
- Comparación: `variant_id,common_n,method,limitation,matches[],subspaces[]`; matches tiene `reference_pc,variant_pc,orientation` ±1, `score_correlation` Pearson sobre IDs comunes después de alinear signo, `identified` booleano; subspaces tiene `reference_pcs,variant_pcs,angles_deg,geometry` común explícita. No comparar pesos en geometrías distintas sin transformación.

El backend valida espectro, ortonormalidad, prevalencias, n, proyección de indicadores centrados o estandarizados con desviación poblacional, varianza muestral de scores (n−1), covarianza diagonal y correlación emparejada. No certifica verdad artística; ángulos, nulo y remuestreo se calculan/validan en el experimento autorizado.

**Gate:** `python build.py --bundle artefacto.json` se niega ahora. Después de aprobación HF-02 documentada y ejecución/revisión explícita, el integrador debe registrar HF02=APPROVED, liberar bloqueo O2 si aplica y añadir a BR-09 `pca_status=EXECUTED_REVIEWED,pca_approval_ref,pca_bundle_sha256`. Se cruzan esas referencias con el hash del bundle, hash del snapshot auditado y roster/títulos/conteos existentes. Estos campos se proponen para el handoff, no se cambian aquí. Después, manifest MEASURED con metadatos del esquema HF solamente para figuras reales y QA ejecutado.

## Reproducción y QA

Desde esta carpeta:
```sh
python build.py
python -m unittest discover -s tests -v
node --check viewer.js
tmp=$(mktemp)
python -c 'import sys,json;sys.path.insert(0,"tests");from fixture import fixture;print(json.dumps(fixture()))' > "$tmp"
node tests/test_viewer.cjs "$tmp"
rm "$tmp"
```
Fixture aislado, IDs FIX-XX, no datos reales. Browser test opcional con Playwright y Chromium (`PCA_CHROMIUM` ruta explícita); comprueba 360/390/768/1280/1440px, marcas, foco, cambio de variante y exportación. El harness DOM no sustituye browser QA. El HTML generado de producción contiene JSON null y ninguna cifra de PCA. QA visual real pendiente si Chromium no está disponible. No marcar QA científico ni aprobación por pasar tests.

## Auditoría archivística posterior al PR #29

[Auditoría independiente del PR #20](audit/README.md) · [HTML de revisión documental](audit/index.html) · [protocolo condicionado](audit/PROTOCOL.md). No es una ejecución ni un bundle revisado. Conserva los ocho diseños archivados y diagnostica sus derivados contra el atlas, sin modificar este visor PLAN_ONLY ni HF-02.

**Handoff de cierre:** [auditoría de recuperación, preflight y protocolo reducido](audit/HANDOFF.md). El diccionario [redundancy_plan.json](audit/redundancy_plan.json) se congela como propuesta sin ejecución; ningún score nuevo ni decisión humana.

## T29 · Vista privada de revisión de T25

El análisis aislado T25 ya existe en el repositorio, pero **no está revisado**; el índice oficial anterior permanece PLAN_ONLY. Este adaptador reproduce los ajustes congelados, regenera sus scores y verifica el espectro, los pesos y casos registrados de PC1–4, y las 30 comparaciones originales. No vuelve a muestrear, elegir parámetros, hacer llamadas a IA o activar el registro. Se incorporan 16 variantes (4 representaciones × 2 escalas × 2 poblaciones) y comparaciones matemáticas contra la referencia preregistrada. Estas últimas no se declaran equivalencias semánticas.

Desde la raíz del módulo:

```sh
OPENBLAS_NUM_THREADS=1 python review.py --output /tmp/ROSS_PCA_REVISION.html
```

Abrir el archivo local, sin servidor. Requiere las dependencias numéricas de T25. El índice oficial no se puede sobrescribir desde este comando. El HTML exporta un bundle `MEASURED_PENDING_REVIEW`, no aceptado por el cargador oficial. No publicar en el lector general; decisiones científicas y multimedia siguen independientes.

### Recorrido del primer espectador

1. Empieza en doce familias estandarizadas y 381 episodios: desplázate de lago y montaña nevada a mar y roca (PC1, 20.91% de varianza de esa representación). Compara los polos reales registrados en el catálogo, no un nombre de estilo. 
2. Gira la dirección entre dos PCs con un deslizador. La proyección varía de forma continua; la varianza se calcula como la suma de autovalores ponderados por cos² y sin². Los centros de temporadas resumen la proyección, no una cronología biográfica.
3. Cambia escala, representación y tratamiento de los registros con cero etiquetas; comprueba qué permanece. T28 usa un contraste multidimensional separado.
4. El lector enseña cifras, pero nunca permite presentar un componente pendiente como interpretación revisada.

**QA:** contrato y reproducción numérica (15 tests aprobados; 2 omitidos por Chromium no instalado: fixture y preview real), harness DOM para fixture, PLAN_ONLY y datos reales pendientes, con pruebas de giro, inspector y selección. Falta validar el layout en navegador real antes de publicar. Los pesos y scores son datos tabulares, no imágenes de cuadros.
