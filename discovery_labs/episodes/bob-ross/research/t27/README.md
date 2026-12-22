# APRENDIZAJE_07 · ¿Quién construyó las casas de un mundo que parece vacío?

En 403 episodios, 103 fichas (25.6%) tienen algún rastro material de los doce predefinidos. En esas 103, ninguna marca persona ni retrato. Hay 69 con cabaña y 24 con cerca, con posibles solapamientos. Al incorporar senderos y fuego, más ambiguos, la unión pasa a 128. Entre las 381 fichas sin marca de invitado las cifras son 102 y 127. Ver [recuentos](results/counts.json).

**Apertura propuesta**. Encontramos puentes, cercas, molinos y cabañas. ¿Dónde está la gente que construyó todo esto? Al buscar una persona en las 403 fichas, llegamos a una fogata. Y luego, en otro bosque, aparecen dos caminantes que el catálogo no nos permitió encontrar.

El [canal oficial de Campfire](https://www.youtube.com/watch?v=L5bXkI0-pEg) describe al vaquero. [Morning Walk](https://www.youtube.com/watch?v=pSvgNkQdR2Y) tiene PERSON=0 y los caminantes constan en el [reporte documental de T23](../../storytelling/APRENDIZAJE_04_ALCANCE_ROSS.md). Identidad de quien prendió el fuego desconocida. Falta verificar ambos minutos, versión, créditos y derecho de uso antes de mostrar fragmentos. El recuento describe marcas y no acredita ausencia visual.

## Revisión visual pendiente

Entregar una copia de [la muestra](results/sample.csv) a cada uno de dos revisores independientes. Ocultar clave, etiquetas y respuestas ajenas. Inspeccionar solo la pintura final del episodio original y registrar versión, tiempo, fuente, sí/no/ambiguo/no verificable para figura humana y nota. Excluir presentador y fotografías ajenas al lienzo. Adjudicar discrepancias después de comparar acuerdo positivo y negativo y kappa cuando se pueda calcular. No sustituir casos sin acceso.

La [clave](results/key.csv) separa 30 de 127 fichas con rastros amplios y 30 de 272 restantes, todas sin PERSON ni PORTRAIT. Ponderar por 127/399 y 272/399, calcular intervalos por diseño y límites con casos inciertos. Los casos conocidos se verifican aparte. No se estima todavía tasa de omisiones. Semilla 20261222.

Desde esta carpeta, Python 3.12.16 con NumPy 2.3.5 y SciPy 1.17.0 de T25. Ejecutar en carpeta nueva con python -B audit.py ../.. salida y comparar con results mediante diff -r. Usa lector y huellas de T25. Sin APIs pagadas.
