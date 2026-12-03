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


## ¿Podemos reconocer un lugar real?

La revisión documental cotejó cinco episodios con la transcripción, descripción de distribución o ficha de la obra, según disponibilidad. Confirmamos los identificadores contra el catálogo fijo de 403 episodios. Este recorte permite comparar casos de evidencia distinta y no estima qué porcentaje de la serie representa lugares reales.

| Episodio | Evidencia sobre la ubicación | Comparación verificable |
|---|---|---|
| S01E02 · *Mt. McKinley* | El canal oficial identifica la montaña de Alaska llamada Denali o Mount McKinley. El lago y el encuadre original siguen sin localizarse. | [Episodio oficial](https://www.youtube.com/watch?v=RInDWhYceLU) · [Foto pública de Reflection Pond, NPS / Tim Rains](https://npgallery.nps.gov/AssetDetail/2d26d223-1dd8-b71c-07c9-23f9b774bbb9). La foto muestra un punto de comparación, sin evidencia de que Ross lo utilizara. |
| S21E03 · *Royal Majesty* | En la transcripción, Ross dice que las montañas pintadas se parecen a los Grand Tetons. La frase documenta un parecido reconocido, con punto de vista sin identificar. | [Transcripción de PBS](https://www.pbs.org/video/royal-majesty-fGZZVb/) · [Snake River Overlook, NPS](https://www.nps.gov/places/000/snake-river-overlook.htm), referencia del perfil de la cordillera. |
| S24E03 · *Teton Winter* | El título apunta a los Tetons. La ficha describe una cabaña nevada de montaña y no identifica el pico, la cabaña ni el mirador. | [Episodio oficial](https://www.youtube.com/watch?v=I4h6TC4CPJY). Pista de procedencia a corroborar. |
| S30E13 · *Blue Ridge Falls* | La ficha del programa ubica la escena genéricamente en las montañas del este. El Smithsonian cataloga la pintura, y las fuentes consultadas dejan sin identificar la cascada. | [Ficha del Smithsonian](https://americanhistory.si.edu/collections/object/nmah_1934718) · [Episodio oficial](https://www.youtube.com/watch?v=fz0YjqtHW84). |
| S25E03 · *Not Quite Spring* | Ross recuerda Alaska y señala que sus montañas son bastante distintas de las que está pintando. Es un control documental de que una mención biográfica puede aparecer en una escena sin ubicación comprobada. | [Transcripción de PBS](https://www.pbs.org/video/not-quite-spring-cbKvmT/). |

En [*Deep Wilderness Home*](https://video.pbswisconsin.org/video/deep-wilderness-home-WJkLwA/), Ross cuenta que solía pintar a partir de fotos enviadas por espectadores y que también inventaba escenas. Es un testimonio sobre su proceso general. Asignar una referencia a un episodio exige evidencia de ese episodio.

### Piloto visual de Denali

**Pregunta del tablero BR-02-GEO.** ¿Qué paisajes de Bob Ross corresponden a lugares reales que podríamos reconocer? En este primer caso, intentamos acotar la vista de la montaña ya identificada por la ficha del episodio. Revisamos una reproducción del cuadro, tres fotografías de Denali tomadas desde lugares distintos y una fotografía de Foraker que funciona como control de los motivos comunes.

| Imagen revisada | Contorno alto y forma dominante | Agua y primer plano |
|---|---|---|
| [Reproducción de S01E02](https://www.twoinchbrush.com/painting/mt-mckinley), contrastada con la [ficha del episodio oficial](https://www.youtube.com/watch?v=RInDWhYceLU) | Una cima triangular pronunciada domina. A la derecha hay elevaciones más bajas. | El agua y la vegetación cercana enmarcan el macizo. |
| [Reflection Pond · NPS, Tim Rains](https://npgallery.nps.gov/AssetDetail/2d26d223-1dd8-b71c-07c9-23f9b774bbb9) | El perfil alto es ancho y enlazado, con más de una elevación visible. | El reflejo de la montaña da el paralelo más directo con el encuadre entre las vistas revisadas. |
| [Wonder Lake · cara norte, NPS](https://home.nps.gov/articles/denali.htm) | Macizo ancho con más de una elevación alta visible. | La foto está documentada desde Wonder Lake. Para esta vista, la comparación se centró en la cresta. |
| [Cerca de Stony Dome · NPS, Tim Rains](https://npgallery.nps.gov/AssetDetail/2C5A97C9-1DD8-B71C-0762857084D025D1) | Cambia el ángulo y se mantiene un perfil alto ancho. Montañas menores aparecen al frente. | La fotografía aporta un contraste de cresta y capas de relieve. |
| [Foraker desde el área de Wonder Lake · John Elk / Getty](https://photos.com/featured/1-mt-foraker-from-wonder-lake-area-john-elk.html?product=greeting-card) | Otro macizo de Alaska repite nieve, lomas y vegetación oscura. | El control muestra que la combinación de motivos por sí sola tiene poca especificidad geográfica. |

**Resultado.** La identificación de Denali descansa en la documentación. Las tres vistas fotográficas examinadas muestran un contorno alto más ancho que la punta que domina el lienzo. Reflection Pond comparte el motivo de montaña y agua, con una cresta diferente. La comparación cualitativa no localiza el encuadre del cuadro. Quedan abiertas explicaciones como una vista distinta o una composición elaborada a partir de varios recuerdos.

**Límites.** Una lectura visual no ciega, sin trazado geométrico ni estimación de probabilidad. Las tres fotos son referencias del mismo macizo, no tres confirmaciones independientes. El piloto no estima prevalencia para los 403 episodios. El siguiente dato discriminante sería una foto de referencia del artista, una nota de producción o una mención específica del mirador.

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
