# Bitácora de experimentación · ¿Podríamos ordenar los paisajes de Bob Ross?

## 2026-12-23 · Emisión, temporadas y pares

Los paisajes del programa repiten motivos durante 31 temporadas. Al esconder los números de episodio, ¿un árbol junto a un lago delata de qué época es el cuadro? Sólo disponemos de motivos anotados. La fecha de emisión puede diferir de la fecha de creación.

### Criterios que conservamos

Seguimos [la prueba de cronología](../t28/README.md) de la propuesta #85. De 403 registros, 381 carecen de marca de invitado. Conservamos sus 29 motivos agrupados, incluidas las fichas vacías. Sin título, ID ni temporada como entradas. Dejamos fuera sucesivamente T1–7, 8–13, 14–19, 20–25 y 26–31. Ajustamos sólo en los cuatro bloques restantes. En cada uno de esos cuatro turnos internos se entrena en tres y se valida en uno. La estandarización se ajusta dentro de cada entrenamiento.

El resultado central usa 225 episodios en T8–25. Para cada par de temporadas del mismo bloque promediamos los aciertos entre sus cuadros y damos medio punto por empate. Pesamos igual los 45 pares de temporadas. Los extremos evalúan extrapolación y se informan aparte. Mantuvimos la meta conjunta de 60% de orden, límite inferior del remuestreo por bloques por encima de 50% y reducción de al menos 10% del error absoluto medio frente a 7.196 temporadas. Nadie cumple el primer requisito. Con tres bloques, el rango entre ellos es descriptivo. Las semillas miden sensibilidad al entrenamiento, no son muestras independientes.

### Qué intentamos y qué aprendimos

| Ensayo | Cambio | Orden | Error en temporadas | Decisión |
|---|---|---:|---:|---|
| 01 | Ridge de #85 | 50.24% | 5.515 | Referencia |
| 02 | Ridge con 406 interacciones | 49.71% | 5.569 | Descarta mejora |
| 03 | Kernel Ridge radial | 49.62% | 5.600 | Descarta mejora |
| 04 | Red residual para estimar temporada | 48.63% | 5.597 | Empeora el orden |
| 05 | Misma red para comparar pares | 51.40% | 5.695 | Investigar, sin aprobar |
| 06 | Control lineal con la pérdida por pares | 49.71% | 5.436 | Menor error, falla el orden |

01–03 son antecedentes del atlas v3. 04–06 se reproducen aquí. 04 y 05 promedian métricas de tres ajustes independientes sin combinar predicciones. La pérdida y el criterio de selección cambian juntos. El control lineal usa otro optimizador. La comparación no aísla causalmente la profundidad.

| Semilla | Orden por fecha estimada | Orden por pares | Error por fecha | Error por pares |
|---|---:|---:|---:|---:|
| 20261223 | 47.99% | 51.59% | 5.497 | 5.630 |
| 41 | 48.50% | 50.99% | 5.658 | 5.483 |
| 173 | 49.40% | 51.61% | 5.636 | 5.972 |

El cambio de objetivo gana en cada semilla. Frente a Ridge gana 1.16 puntos en promedio. Al separar T8–13, T14–19 y T20–25 obtenemos 48.87%, 53.36% y 51.96% con pares. En los extremos, 43.93% y 49.28%. No hay evidencia suficiente para ordenar la carrera del pintor. Las mismas particiones se han explorado varias veces. Se necesita confirmación independiente antes de generalizar. Siguiente hipótesis pendiente de revisión, comparar distancias temporales mayores con un protocolo específico y controles por invitado.

### Receta y trazabilidad

- Red densa de 29 entradas, nueve capas ocultas de 64 unidades tanh y salida escalar. Ocho conexiones residuales con factor 0.35. Dropout invertido del 20% en cada rama oculta, desactivado al evaluar. 35 265 parámetros. Entrenamiento con lote completo, AdamW, decaimiento 0.01, recorte de norma 2, tasa coseno de 0.0014 a 0.0001.
- 04 minimiza error cuadrático estandarizado. 05 minimiza pérdida logística sobre diferencias dentro de los bloques de entrenamiento más 0.15 veces ese error para anclar la escala. Selección interna por error absoluto en 04 y por orden en 05 entre 5, 10, 20, 40, 80 y 120 épocas. Reentrenamiento desde cero. Algunos ajustes optaron por el límite de 120, sin garantía de convergencia óptima.
- Control 06 con L-BFGS-B y penalización cuadrática elegida en validación interna entre 0.001, 0.01, 0.1, 1, 10 y 100. El campo selected registra la penalización para el control y las épocas para las redes.
- [Métricas](metrics.json) conserva curvas internas, selección, resultados por bloque y semillas. El programa verifica hashes de insumos mediante el lector de T25, comprueba gradientes numéricamente y contrasta cada repetición contra las métricas. Guarda las predicciones completas en una ruta nueva en orden de filas del CSV para cada bloque. No se guardan pesos ni se modifica el catálogo. Se respetan las condiciones del material original.
- Entorno probado con Python 3.12.16, NumPy 2.3.5 y SciPy 1.17.0 en CPU. Sin GPU, inferencia de pago ni servicios externos. Desde la raíz, usar un entorno virtual aislado con estas dependencias. La salida debe ser nueva.

```bash
python -m pip install numpy==2.3.5 scipy==1.17.0
OPENBLAS_NUM_THREADS=1 python -B discovery_labs/episodes/bob-ross/research/deep_order/train.py /tmp/ross-order.json
```

Aceptar la reproducción sólo si el proceso termina correctamente. Plataformas con otras bibliotecas de álgebra lineal pueden diferir. Estado científico exploratorio. Registrar cada intento posterior con fecha, hipótesis, cambios, población, resultados, límites y decisión, conservando también los descartes.
