# T26 · ¿Qué pintaría después? Dos escalas, generación conjunta y utilidad del mapa

Bob Ross sirvió veinte años en la Fuerza Aérea, pintó durante su etapa en Alaska y desarrolló en televisión el óleo húmedo sobre húmedo. Dejó cuadros preparados para una temporada que no llegó a grabar; la continuación de Nicholas Hankins ofrece un posible contraste externo, no la verdad de un contrafactual. [Contexto y fuentes de T23](../t23/README.md). Este experimento usa sólo las 403 fichas anotadas de temporadas 1–31, 29 motivos agregados, no cuadros físicos o píxeles. Los invitados no se adjudican a Bob.

**Resultado:** ningún predictor/generador temporal supera todos sus baselines con los umbrales prefijados. PCA sí supera los dos controles nuevos de utilidad fuera de muestra para cada uno de los cuatro predefinidos rangos/escalas. No sustituye los controles de estabilidad de T25 ni prueba significado artístico. No se abrieron nuevas investigaciones no autorizadas, no hay aprobación de guion ni gastos.

![Resultados comparativos](figures/comparacion.svg)

## Resultados congelados (20 orígenes, S11–30)

| Prueba | Candidato | Referencia | Diferencia | Decisión |
|---|---:|---:|---:|---|
| Próximo episodio · Brier | 0.100159 logística | 0.099590 histórico | −0.57% mejora | No alcanza 5%; vs últimos 13 gana 4.30% |
| Temporada · MAE | 0.689980 últimas 6 | 0.726663 histórico | +5.05% | No alcanza 10%; frente a anterior 0.784483 gana 12.05% |
| 13 pasos · MAE | 0.709795 combinado | 0.687450 temporada sola | −3.25% | No alcanza 5% frente a ambos; frente a episodio 0.750122 gana 5.38% |
| Coocurrencias (406) · MAE | 0.020547 árbol combinado | 0.022158 independiente | +7.27% | Mejora sobre independencia, pero 17.30% peor que empírico 0.017517 |
| Diversidad · error Jaccard intra-temporada | 0.028000 combinado | 0.038116 empírico | −0.0101 error absoluto | Pasa este control |

Comparación emparejada: intervalos por bloques de tres temporadas en summary.json. S31 retrospectiva: 0.606883 vs 0.595402 histórico, no cumple contraste reservado; no se considera prueba independiente. Intervalos estacionales del modelo: cobertura 98.8%, ancho promedio 3.83 recuentos de 13, conservadores. ECE de episodio 0.03968 vs 0.03399 histórico (menor mejor), Brier de motivos raros 0.01835 vs 0.01812; guardrails de log-loss/rareza pasan, el objetivo principal falla. La combinación preserva Brier marginal dentro del 2% tolerado. Generador: 25.1% de perfiles coinciden exactamente con históricos, 74.9% distintos en las 29 etiquetas, no originalidad visual; 12.86 perfiles distintos en promedio entre trece. Distancia Hamming normalizada al pasado más cercano 0.0433. El remuestreo empírico reproduce exactamente perfiles del pasado; mejor fidelidad conjunta no equivale a variedad creativa. No hay restricciones jerárquicas duras verificadas entre los 29 motivos agregados; no se inventaron. No se recomienda vender la combinación como pronosticador.

## PCA no supervisado: ¿qué conserva del catálogo?
![Reconstrucción y vecinos](figures/pca_utilidad.svg)

| Escala/rango | Error PCA / aleatorio | Mejora | Jaccard top-10 | Pasa |
|---|---:|---:|---:|---|
| Centrado / 2 | .608 / .833 | 27.1% | .477 | sí |
| Centrado / 3 | .442 / .749 | 41.0% | .518 | sí |
| Estandarizado / 2 | .645 / .833 | 22.5% | .441 | sí |
| Estandarizado / 3 | .537 / .749 | 28.2% | .443 | sí |

Error de reconstrucción como fracción de error de usar media de entrenamiento; menor mejor. 100 subespacios aleatorios por origen/rango comparables a PCA. El Jaccard de vecinos usa misma escala de base y 10 vecinos en entrenamiento por cada ficha posterior. 0.443 significa concordancia parcial de los conjuntos, no porcentaje literal de vecinos ni arte parecido. Se conservará la dirección estandarizada costeña/bosque-nieve-montaña de T25 como interpretación condicionada; PC2 es menos consistente, no nombrar las restantes sin respaldo. No comparar magnitudes de error entre escalas como si fueran mismas unidades. La información de cada componente es geométrica, no causa emocional ni geográfica.

## Trazabilidad y reproducción

[Protocolo congelado](PROTOCOL.md) · [huellas V1](FROZEN_V1.sha256) · [huellas corregidas](FROZEN.sha256) · [resumen](results/summary.json) · [errores por motivo](results/loss_by_motif.csv) · [PCA por origen](results/pca_oos.json) · [escenario ilustrativo](results/scenario32.json).

Primer intento V1 detectó desbordamiento unsigned al restar recuentos de dos enteros no negativos. Invalidado el baseline anterior; fix limitado a convertir ambos operandos en float en métrica, más prueba de regresión. No reincidió en cálculo de probabilidades, simulaciones, selección, métricas restantes ni umbrales. El rerun no es una nueva prueba ciega. Se conserva hash de V1 y comparaciones de igualdad de predicciones en manifest; no retener valores erróneos para uso.

Desde T26 en el clon que incluye T25:
```sh
python -m pip install numpy==2.3.5 scipy==1.17.0 scikit-learn==1.8.0 matplotlib==3.10.8
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python -B test_forecast.py
python -B forecast.py ../.. /tmp/ross-t26-new
python -B pca_oos.py ../.. /tmp/ross-t26-new/pca_oos.json
python -B present.py /tmp/ross-t26-new /tmp/ross-t26-figures
```
La carpeta de salida de forecast debe ser nueva. En el clon, las rutas de archivos de datos son las de T25; si Git normaliza CRLF, recuperar los bytes fijados desde el commit de Git (no usar la copia normalizada). forecast.csv (2.1 MB) se regenera: no se duplica en Git. Las simulaciones no se persisten completas; semillas, generador y resúmenes permiten regenerarlas. CPU observada ~15.5 s predicción más <1 s PCA; sólo una máquina, no SLA. 7 tests unitarios. Versiones probadas registradas; cero llamadas pagadas. Los hashes de summary incluyen tiempo variable, comprobar numéricamente en entornos distintos. No hubo QA de lector ni aprobación científica independiente.
