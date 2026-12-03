# BR-09 · recuperación de la evidencia y lectura privada del borrador

**Continuación técnica / revisión privada, no aprobación.** JC indicó «Continúa, me gusta tu approach»; se circunscribe a recuperar y analizar en modo lectura las asignaciones archivadas, sin afirmar una aprobación formal de HF-02, promover métricas o ajustar modelos nuevos. Se conserva el registro de main: HF-02 PENDING, O2 WITHHELD, O3 CONDITIONAL y audiovisual BLOCKED.

## Qué se pudo recuperar

- El [PR #20](https://github.com/jcval94/DataCollectionMov/pull/20) sigue siendo un borrador abierto, head fijado `5b9af7aec4df4bc7802a95d07dcf9f9dd7b658cb`. Cuatro fuentes descargadas y comprobadas byte a byte contra sus hashes (HTML, protocolo, manifest, código). No ejecutar ni fusionar esa rama.
- [Workflow del PR20](https://github.com/jcval94/DataCollectionMov/actions/runs/46223639538): listado de artefactos vacío; no hay ZIP descargable en ese run. El job `research-contracts` falló en `test_recorded_output_hashes_and_guide_are_current` (hash diferente al registrado, 41/42 pruebas de episodio; las 16 pruebas compartidas sí pasaron). La CI no reprodujo el cálculo de los 92 modelos. No hay comentarios en PR20 con un enlace de recuperación.
- Se buscaron los derivados en archivos persistentes por títulos de continuación y agrupamientos. Se localizaron el handoff y la vista del *laboratorio de agrupamientos anterior*, no las matrices/JSON originales de la continuación PR20. No predisponer que el respaldo del laboratorio equivale a las 43 entradas de continuación.
- El HTML fijado sí conserva identificadores, títulos, motivos, asignaciones de **cinco variantes fijas** de cuatro mecanismos (dos enlaces del jerárquico), máximo posterior redondeado de Bernoulli y scores redondeados de cuatro componentes principales para las ocho especificaciones PCA. `recovery_inventory.json` registra cobertura e inventario; no contiene etiquetas, resultados ni puntajes extraídos.
- No se recuperaron las asignaciones de todas las 92 configuraciones, las matrices de posterior completo, los scores de todos los componentes ni las matrices originales completas de direcciones/cargas, cada réplica/nulo o los derivados originales enumerados en el manifiesto. Las huellas no certifican ficheros no disponibles. No sustituirlos por reconstrucciones sin declarar pérdida de precisión/grano.

## Lectura diagnóstica de asignaciones ya calculadas

`diagnose_pr20.py` lee del HTML fijado, llama primero a la auditoría de integridad y reutiliza el comparador de particiones existente. El modo predeterminado emite exclusivamente inventario. El modo explícito `--private-review` calcula resúmenes descriptivos para revisión del investigador sobre las pertenencias y scores ya incorporados en el PR20, **sin ajustar ningún modelo, simular datos, contrastar hipótesis nuevas o modificar el estado de publicación**. La salida se muestra de forma efímera para revisión; no guardar sus cifras/IDs como resultados promovidos, en artefactos de GitHub Actions, en el lector o en la guía. El laboratorio y el inspector compartidos siguen intactos.

1. Sensibilidad de cada método archivado al cambio de población (381 → 378 sobre los IDs comunes) y al cambio de representación (familias → etiquetas). ARI sobre asignados por ambos; cobertura y ruido visibles; análisis alternativo de ruido como singletons, sin tratarlo como una clase.
2. Ocho celdas de asignación primaria en 378: cuatro mecanismos × dos representaciones, jerárquico promedio una sola vez. Los pares de episodios totalmente asignados en las ocho celdas se dividen en juntos unánimes, separados unánimes y disputados. Reportar explícitamente el universo inicial y los excluidos por ruido. No contar a los episodios ausentes o no asignados como desacuerdo ni como coasignación. Comparar también el enlace completo en lugar del promedio.
3. Por episodio, vecinos unánimes de entre los vecinos acompañantes en al menos una celda; mínimo de 20 acompañantes, ordenar por fracción, tamaño y ID. Los cinco primeros y últimos son casos de inspección determinados por una regla, no una muestra representativa. Una partición de gran tamaño puede inflar el universo de vecinos candidatos; dar conteo y fracción. Los ruidos nunca se interpretan como cuadros sin relación.
4. Núcleos de coasignación: intersección de las particiones, equivalente a agrupar por la tupla de identificadores locales de clase; no se ajusta un algoritmo adicional. Los núcleos son mutuamente excluyentes en el soporte común. El número de pares unánimes debe igualar la suma de `n_g*(n_g-1)/2`. Informar todos los tamaños, casos singulares y episodios en núcleos ≥20; perfiles de motivos como frecuencias, no estilos validados. Añadir las 8 restricciones de 381 como sensibilidad; finalmente usar ambos enlaces como restricciones adicionales (20 celdas totales, no 20 mecanismos ni réplicas independientes). Todas las sensibilidades conservan el denominador de asignados y el de catálogo.
5. Gradientes: con scores PR20 redondeados se ordenan pares completamente asignados por distancia absoluta en PC1 archivado (satisface la regla interna del PR20) y Euclídea en las primeras cuatro coordenadas como sensibilidad, incluidas dimensiones no estables. Dentro de cada especificación se compara la proporción de pares unánimes, separados y disputados por cuartiles de distancia. Registrar empates en cortes y tamaño de cada cuartil; no comparar escalas entre especificaciones ni tratar pares dependientes como observaciones independientes. PCA y clustering operan sobre las mismas etiquetas: esto es inspección de la geometría, no corroboración externa de estilos ni evidencia suficiente de continuidad frente a discretización.
6. La máxima probabilidad de Bernoulli recuperada permite contar sólo pmax<.70; no inventar segunda probabilidad, entropía ni confianza calibrada. Una asignación segura bajo esa mezcla puede ser sensible al diccionario.

El resultado negativo global del PR20 no impide que existan **núcleos de vecinos** compartidos. Tampoco obliga a una taxonomía o a una cantidad concreta de estilos. La siguiente revisión debe evaluar si los núcleos y gradientes sobreviven perturbaciones independientes, estabilidad por temporada y nulos válidos, antes de cualquier promoción. No ampliar controles de hipótesis sin autorización específica de HF-02.

## Reproducción

Preparar los cuatro archivos inmutables según [README](README.md), en `$TMP`; no ejecutar el runner original.

```sh
python "$BR/diagnose_pr20.py" "$TMP"  # inventario seguro
BR09_AUDIT_SOURCE="$TMP" python "$BR/test_diagnose_pr20.py"
# Sólo revisión local del resultado de la rama histórica; no guardar en GitHub ni lector.
python "$BR/diagnose_pr20.py" "$TMP" --private-review
```

Los ocho tests nuevos comprueban ruido, denominadores, permutación de etiquetas, equivalencia de núcleo y par, refinamiento monótono, cuartiles/empates, ausencia de candidatos y reconciliación estructural de fuentes fijadas. No convierten el resultado exploratorio en evidencia externa. La CI del PR31 original [run 46348962254](https://github.com/jcval94/DataCollectionMov/actions/runs/46348962254) fue exitosa; no confundir con ejecución o autorización de modelos. El estado de QA visual previo permanece pendiente.
