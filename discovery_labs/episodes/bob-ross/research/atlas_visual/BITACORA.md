# Bitácora visual · 23 de diciembre de 2026

En Campfire un vaquero junto al fuego cambia lo que parece un paisaje habitual. ¿Qué parte de la sorpresa puede recuperar cada algoritmo? Los [resultados originales](../t30/results/report.json) siguen en revisión científica. El atlas se limita a explicar esos resultados.

## Decisiones

1. PCA mantiene los dos ejes elegibles y la conexión con Campfire. La ficha usa temporada y episodio para enlazar [el índice externo de imágenes y emisiones](https://github.com/jwilber/Bob_Ross_Paintings/blob/master/data/bob_ross_paintings.csv). Los empates se recorren tocando de nuevo. La referencia visual no implica licencia de reproducción.
2. La fogata conserva la animación sencilla. El cierre enlaza [alimentación de Peapod](https://www.youtube.com/watch?v=xpNrn0_97LM) y [el paisaje de T22 E10](https://www.youtube.com/watch?v=nvlDY5QIYGI). La fama queda como pregunta. No deducimos motivación a partir de etiquetas. El último encuadre propuesto mantiene la orilla mientras se pregunta al espectador dónde se sentaría.
3. La rareza necesita una explicación previa al ranking. Retiramos cada caso, ajustamos con las otras fichas y recuperamos la probabilidad de cada pista por separado o condicionada al padre. En Jaccard contamos intersecciones y uniones, desempate por episodio. La distancia entre dos conjuntos vacíos se fija en cero, igual que en T30. Hay cuatro poblaciones o representaciones. Para cada una se revisan los diez primeros lugares de tres métodos. Se conservan también los cuadros del ranking de conteo como posibles ejemplos, sin sumarlos a las 120 comprobaciones.
4. La versión privada del atlas tiene su propio código versionado en Sites. Las valoraciones permanecen fuera de GitHub. Cada revisión se separa por usuario y gráfica. Al producirse un conflicto, comprobar el historial antes de restaurar. Para recuperar una copia anterior, importar el JSON exportado. El sitio sólo confirma guardado después de respuesta del servidor.

## Reproducción de los datos gráficos

Desde la raíz con Python 3.12.16, NumPy 2.3.5 y SciPy 1.17.0 del entorno de investigación. Si faltan, instalar en entorno aislado con `python -m pip install numpy==2.3.5 scipy==1.17.0`. Sin red durante la ejecución. Usar una ruta de salida nueva.

```bash
python -B discovery_labs/shared/methodology/forge/verify_visuals.py
python -B discovery_labs/episodes/bob-ross/research/atlas_visual/explain.py /tmp/ross-desglose.json
```

Evidencia de ejecución en copia de insumos versionados. Cobertura completa con 112 entradas activas y 8 reservadas, y también con el inventario futuro de 120. Las 120 puntuaciones calculadas coinciden con el informe con error absoluto inferior a 1e-8. La estructura del JSON coincide con el contenido de paths.js del atlas. Los datos de origen y el plan de redundancia se verifican por hash. La comprobación reproduce operaciones, sin certificar calidad de etiquetas ni validez del algoritmo como detector de sorpresa humana.
