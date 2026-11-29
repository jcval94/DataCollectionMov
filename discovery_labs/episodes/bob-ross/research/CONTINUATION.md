# Bob Ross · de cabañas a una gramática del paisaje

Ross tomó clases de pintura en Anchorage durante su servicio militar. El Smithsonian conserva la pintura televisiva de *On a Clear Day* y otras versiones de la misma composición. El archivo analizado clasifica motivos por episodio, una unidad adecuada para estudiar repertorio televisivo. [VA](https://news.va.gov/29031/air-force-veteran-bob-ross/) · [Smithsonian](https://americanhistory.si.edu/collections/object/nmah_1934709)

La [guía de 45 minutos](continuation_guide.html) reúne el mapa de asociaciones, la varianza frente al nulo, el plano de episodios y un inspector de los 403 registros. [Protocolo anterior a la corrida](CONTINUATION_PROTOCOL.md) · [Huellas y versiones](continuation_manifest.json).

## Cálculos exploratorios del 28 de noviembre de 2026

| Pregunta | Resultado |
|---|---|
| ¿Qué motivos coinciden? | 91 parejas, 88 contrastadas y 22 candidatas con magnitud, soporte, Holm y sensibilidad. Lagos–ríos: 3 observados frente a 37.53 esperados al mantener frecuencias por temporada. Ríos–cascadas: 34 frente a 13.61. Cabañas–invierno: 28 frente a 13.14, después de conservar frecuencias por temporada. Los tres episodios lago–río —S07E06, S25E04, S29E06— permiten auditar la frontera de anotación. No inferimos intención. |
| ¿Qué representa el PCA? | En 381 episodios, PC1 centrado de familias (23.7%) opone nieve, montaña y lago a río, roca y mar. Estandarizar las familias da costa frente a árboles/nieve/montaña (PC1, 20.9%) y río/cascada frente a lago/mar (PC2, 15.9%). En etiquetas centradas, PC1–PC3 pasan los controles internos; con etiquetas estandarizadas solo PC1 los pasa. Quitar las tres filas de ceros apenas altera las orientaciones iniciales. La definición de nieve sí altera algunos ejes. PC2/PC3 centrados de familias no sostienen un nombre fijo. El HTML muestra ambos polos, pesos, prevalencias y scores de episodios. |
| ¿Hay grupos discretos? | Ningún par comparable de mecanismos pasó conjuntamente los criterios fijados. K-medoids frente a Bernoulli con 12 familias y 378 episodios: ARI .362. Dos enlaces jerárquicos sobre 60 etiquetas y 378 episodios alcanzan ARI .967, con grupos de 5/6 episodios. DBSCAN concuerda en los 361 casos comunes con el jerárquico, deja 17 sin grupo y entrega dos grupos frente a tres. En esa especificación, ninguno de los 19 nulos DBSCAN produjo silueta definida. |
| ¿Cuánto hay de Alaska? | Árboles–montaña–nieve: 101/381 con la definición amplia y 28/381 exigiendo `SNOW`. La diferencia mide codificación, una advertencia para cualquier comparación geográfica futura. La semejanza regional, los testimonios sobre emoción y un ejercicio creativo en otro relieve son tres preguntas separadas. |

## Reproducir

Desde la raíz del episodio y con Python 3.13.9 y las versiones del manifiesto:

```sh
python -m pip install numpy==2.3.5 scipy==1.16.3 scikit-learn==1.7.2 threadpoolctl==3.5.0
python research/run_continuation.py
python research/render_continuation.py
```

La corrida produce `research/continuation_results/`: ocho conjuntos de CSV para direcciones, scores, autovalores, correlaciones variable–score y transformaciones; las 91 parejas para ambas poblaciones; el grid de agrupamientos; fichas de episodios y el manifiesto. Las direcciones tienen norma unitaria. Los scores se calculan con las medias y divisores registrados. Las correlaciones son de Pearson y se omiten cuando son indefinidas. Los CSV conservan la precisión de cálculo; el inspector muestra valores redondeados.

Las dependencias del diccionario son candidatas conceptuales reflejadas en el nulo. Las tablas originales conservan las excepciones. La supresión de duplicados exactos evita contar dos veces un mismo vector binario en este snapshot. No equivale a declarar sinónimos. No se hizo comparación con análisis de correspondencias múltiples (MCA) ni prueba con jueces de arte. El nulo del PCA y el remuestreo refinan interpretación dentro del catálogo, y las 19 simulaciones de agrupamiento sirven como referencia descriptiva de baja resolución.

## Decisión de revisión

El cálculo histórico de la segunda pregunta de agrupamientos permanece retenido bajo HF-02. La comparación explícita entre épocas, los modelos multietiqueta, la anotación visual independiente y la promoción editorial requieren la revisión que corresponda. Propuesta concreta para HF-02: seleccionar una O2 sobre la frontera lago–río, con las tres coincidencias y una muestra de casos con una sola etiqueta. El análisis de repetición consecutiva queda archivado. La aprobación científica por commit permanece pendiente.
