# APRENDIZAJE 04 · ¿Cuánto podemos anticipar de una temporada que no vimos?

**Estado: resultados para revisión, no aprobación científica.** La pregunta de JC sobre la temporada adicional conserva su puntuación original.

## A. ¿Puede la historia predecir los motivos?
![Comparación de error](../research/t25/figures/temporal_mae.svg)

Tomamos las 403 fichas y 29 motivos agregados. Simulamos 20 pronósticos de temporadas anteriores, usando sólo su pasado. La temporada 31 se reservó para un contraste retrospectivo adicional. La unidad es el recuento de un motivo en 13 cuadros.

| Método | Error absoluto medio | Temporada 31 |
|---|---:|---:|
| Repetir última temporada | 0.784 | 0.690 |
| Promedio histórico | 0.727 | 0.595 |
| Beta-binomial | 0.683 | 0.591 |

La mejora fue 12.9% y 5.9%, respectivamente. Exigíamos 10% frente a ambas referencias, por lo que **no se acepta la hipótesis de mejora suficiente**. En la sensibilidad sin invitados, el histórico incluso gana en S31. Podemos mostrar la dificultad de anticipar un paisaje y construir una temporada hipotética, con fichas curatoriales transparentes. No afirmar que las composiciones son pronósticos exactos.

![Contraste retrospectivo S31](../research/t25/figures/temporal_s31.svg)

La propuesta de JC de combinar próximo episodio y próxima temporada queda como [experimento nuevo con métricas predefinidas](../research/t25/MODELO_COMBINADO_PROPUESTA.md).

## B. ¿Y si todos los paisajes tuvieran direcciones invisibles?

![Mapa de direcciones](../research/t25/figures/pca_projection.svg)

Una pintura se vuelve un punto definido por sus etiquetas. PCA busca direcciones en las que esos puntos varían más; la primera dirección de doce familias estandarizadas explica 20.9% de su variación. En un extremo destacan motivos marítimos (Crimson Tide, Ebb Tide); en el otro, árboles, nieve y montañas (Winter Moon, Northern Lights). La magnitud del signo es convencional: podemos invertir la flecha.

![Estabilidad comparada](../research/t25/figures/pca_stability.svg)

El coseno bootstrap P10 de PC1 es 0.978 y los scores se correlacionan 0.900 con la representación reducida estandarizada; cambiar la escala modifica la geometría (|r|=0.753). La PC2 cambia más. Es una dirección defendible bajo la representación indicada, no una clasificación universal de la obra ni una semejanza visual medida sobre píxeles.

[Detalles, límites y reproducción](../research/t25/README.md).
