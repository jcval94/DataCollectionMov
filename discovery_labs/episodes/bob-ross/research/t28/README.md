# APRENDIZAJE_08 · ¿Reconocerías cuál de dos paisajes apareció primero?

El catálogo de Bob Ross permite seguir cambios en el repertorio de una temporada a la siguiente. Adivinar el orden de dos paisajes individuales fue mucho más difícil.

## La prueba

En 381 fichas sin invitado marcado ocultamos bloques enteros de temporadas. Sobre las 225 fichas de los tres bloques interiores, la regresión Ridge erró por 5.51 temporadas frente a 7.20 para la mediana de entrenamiento. La mejora del 23.4% supera el mínimo del 10%. Pero al ordenar pares de temporadas dentro del mismo bloque apenas llegó al 50.24% (umbral 60%, azar 50%). Intervalo descriptivo 42.85–60.46%, muy impreciso con sólo tres bloques interiores. **No supera la regla conjunta.** De 225 predicciones, 217 caen en el periodo central. Elegir una época central ya puede mejorar el error sin aprender bien el orden.

| Bloque de emisiones oculto | Error en temporadas | Aciertos de orden |
|---|---:|---:|
| 1–7, extremo | 15.36 | 38.6% |
| 8–13 | 6.56 | 42.8% |
| 14–19 | 2.41 | 60.5% |
| 20–25 | 7.46 | 47.4% |
| 26–31, extremo | 14.96 | 44.1% |

Los extremos son extrapolaciones separadas. Las sensibilidades (403, exclusión del crédito dudoso, exclusión de tres filas cero, doce familias) dan entre 49.5% y 51.5% de orden. El resultado se refiere a temporadas de emisión. El archivo no mide intención, salud ni fechas de creación.

## El giro para el mapa

Proyectamos las doce familias a tres dimensiones mediante análisis de componentes principales (PCA). El centro de cada temporada es el promedio de sus puntos. La distancia media entre centros separados por diez temporadas o más excede a la de temporadas adyacentes en 0.201 unidades estandarizadas. Ninguno de 1,000 órdenes aleatorios alcanza esa diferencia. Centrado sin escalar también da diferencia positiva (0.138). Es una comparación exploratoria sobre el catálogo completo, compatible con cambios de programación o codificación. La cercanía entre temporadas vecinas puede coexistir con mucha variedad dentro de cada una.

**Escena**. Mezclar dos paisajes y pedir que el espectador elija el anterior. Revelar el resultado global y después alejar la cámara para ver cómo se mueven los centros. Usar sólo fichas o material autorizado.

## Reproducir y revisar

Especificación R03, commit a892ce978db1145d93e631d95401e2567c911a85 del PR #83. Ridge con 29 motivos OR, penalización elegida por error absoluto en los cuatro bloques internos. Comparar pares de temporadas diferentes dentro de cada bloque con igual peso por par, empates medio punto. Intervalos de ganancia absoluta con bloques móviles circulares de tres y de orden remuestreando los tres bloques interiores, 2,000 réplicas. Semilla 20261222. Orden en folds de report.json por inicio, final, penalización, error, error mediana, orden y Spearman. Filas de matriz corresponden a época real, columnas a predicha. Sin ajuste tras ver resultados.

Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0. Desde esta carpeta ejecutar OPENBLAS_NUM_THREADS=1 python -B chronology.py ../.. salida y comparar con results. [Informe](results/report.json) y [predicciones](results/host.csv). Falta revisión científica y visual. Sin gasto de API.

Como control adicional posterior, predecir siempre la media del entrenamiento de cada bloque da 5.527 temporadas de error frente a 5.515 del modelo, una diferencia de apenas 0.012. Para replicar, tomar host.csv y para cada fila de los bloques 2–4 calcular la diferencia absoluta entre su temporada y la media de las filas de los otros cuatro bloques. Promediar esas 225 diferencias. No se cambió el criterio original.
