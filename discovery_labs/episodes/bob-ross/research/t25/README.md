# T25 · Dos comprobaciones de Bob Ross

**Ejecución acotada, pendiente de revisión científica.** Alcance autorizado por JC el 22 de diciembre: A, después B; la conformidad de resultados y guion son otras decisiones. Véase [scope.json](scope.json). Se usaron los insumos exactos del protocolo T23 fijado en el head de [PR #79](https://github.com/jcval94/DataCollectionMov/tree/482f464e70ebbe46e528afec594bb1fdabf75645/discovery_labs/episodes/bob-ross/research/t23), sin fusionar su rama ni editar sus fichas. T23 seguía abierto; si se cambia su protocolo, reconciliar antes de revisión científica.

- A: 403 fichas de 31 temporadas; 29 motivos OR. Beta-binomial M04, con dos referencias. No cumple el umbral previo. [Resultado](results/temporal_summary.json), [escenario marginal](results/temporal_scenario32.csv), [tarjetas curatoriales](figures/curatorial_cards.csv).
- B: 16 variantes, 8 históricas y 8 reducidas; cálculo SVD cotejado con autovalores de la covarianza. Reproducción numérica de espectros, P95 y cosenos P10 históricos: diferencias máximas 1.3e-15, 3.1e-16 y 3.7e-14, respectivamente, contra `audit.json` archivado. No recupera los 43 archivos originales. [Resumen](results/pca_summary.json), [bloques próximos y sensibilidad nieve](results/pca_close_blocks.json).
- No se alteró el banco, registro de ejecuciones, visor ni atlas. QA de una nueva publicación no realizada; no se afirma HF-03/HF-04 aprobado, ni RESEARCH_APPROVED. Los gráficos son de datos y geometría propios; cero material de terceros.

## Reproducción

Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8 (versiones probadas; no se altera el lock global). Para instalar en entorno aislado, si faltan: `python -m pip install numpy==2.3.5 scipy==1.17.0 matplotlib==3.10.8`. Fuentes existentes en la carpeta del episodio. Verificar el protocolo y manifiesto T23 usando el commit fijado, si aún no están en main. No reejecutar la temporada reservada para ajustar métodos: esta operación solo reproduce los resultados congelados.

Desde esta carpeta en un clon, con EPISODE igual a la ruta de bob-ross (dos niveles arriba), OUTPUT ruta nueva fuera del repo:

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python -B test_temporal.py
python -B test_pca.py
mkdir -p "$OUTPUT"
python -B temporal.py "$EPISODE" "$OUTPUT/temporal"
python -B pca.py "$EPISODE" "$OUTPUT/pca"
python -B diagnostics.py "$EPISODE" "$OUTPUT/pca"
python -B present.py "$EPISODE" "$OUTPUT" "$OUTPUT/figures"
```

Se exportaron en ejecución local predict.csv antes de derivar la verdad S31, observed31.csv, errors.csv y scenario32.csv; por variante PCA, transform, directions, scores, eigenvalues, loadings, correlations, resampling y diagnostics. [Manifiesto de huellas](results/manifest.json): guarda el SHA-256 de cada salida para auditar la reproducción. Los 8.6 MB de derivados completos se regeneran con estos comandos; Git conserva resúmenes, selección de comparaciones, figuras y tarjetas, evitando duplicar todos los remuestreos. Comparar tolerancia numérica entre plataformas antes de interpretar diferencias de BLAS; los hashes exactos dependen del entorno. El SHA de las predicciones S31 se registró antes de evaluar sus etiquetas. La partición es retrospectiva, no un estudio prospectivo.

### Límites de alcance

Los intervalos beta-binomiales son marginales y conservadores (98.4% de cobertura de 580 celdas del backtest; no réplicas independientes); no describen la distribución conjunta de composiciones. La nueva tarjeta de temporada 32 es **curatorial** (perfiles reales de referencia), no una predicción ni reconstrucción de la temporada inconclusa.

B usa bloques de dependencias de la receta histórica y reducida; nulo preserva las configuraciones internas de cada bloque y temporada, rompe asociaciones entre bloques, y solo contrasta exceso de variación respecto a ese nulo. No se usa rechazo formal Holm; p Monte Carlo se guarda descriptivamente. Réplicas con columnas constantes se mantienen con escala segura como receta histórica y se registra frecuencia de disponibilidad; no se oculta el límite de motivos raros. La concordancia de representaciones se coteja por scores comunes. Los indicadores de paso geométrico en las tablas son controles computados, no certificación editorial ni prueba de estilos. No hay validación externa de anotadores. Faltan revisión independiente y QA del lector antes de promover resultados.

[Resumen para JC](../../storytelling/APRENDIZAJE_04_ROBUSTEZ.md) · [Guía para guion](../../storytelling/APRENDIZAJE_05_GUIA.md) · [Extensión propuesta: próximo cuadro + temporada](MODELO_COMBINADO_PROPUESTA.md).
