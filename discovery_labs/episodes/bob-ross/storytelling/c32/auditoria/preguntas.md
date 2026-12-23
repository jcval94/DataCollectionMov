# Auditoría de evidencia · Bob Ross C32

Una pregunta por capítulo, antes de cualquier locución (formato de `.claude/skills/guion/references/auditoria.md`). «verificado» quiere decir que el dato se comprobó en esta sesión contra un archivo versionado o con `node c32.cjs comprobar`; no es una aprobación científica. Lo que depende de una página externa que no abrí queda en «borrador» con su pendiente para J32.

## Pregunta: ¿Le creemos a la tabla o a la memoria para imaginar una temporada más?
> respuesta: La tabla de Walt Hickey marca persona en 1 de 403 episodios, Campfire; Annette Kowalski recordaba dos escenas con gente.
> aprendi: En los episodios sin invitado, la columna persona y la columna fuego son idénticas: la tabla no puede separar al vaquero de su fogata.
- c1: PERSON vale 1 solo en S03E10 (Campfire), 1 de 403 episodios, y FIRE marca exactamente las mismas fichas | fuente: data/elements-by-episode.csv; research/visualization/pca/audit/README.md | estado: verificado | limites: Una marca por episodio; no cuenta personas ni observa el lienzo.
- c2: Hickey codificó en 2014 a partir de imágenes de la tienda de Bob Ross Inc. | fuente: research/experiments/br09/annotation_audit/README.md | estado: borrador | limites: Viene de una copia archivada en PDF del artículo; la URL original redirige.
- pendiente: La frase de Kowalski sobre las dos escenas sale de la misma copia espejo; J32 la contrasta con una fuente primaria o la apertura se queda con Hickey y el reportaje de 2019.

## Pregunta: ¿Quién pintó esa fogata y dónde aprendió a pintar así?
> respuesta: Bob Ross, que sirvió 20 años en la Fuerza Aérea, aprendió a pintar destinado en Alaska y pintaba húmedo sobre húmedo; su programa tuvo 403 episodios y un título podía existir en tres lienzos.
> aprendi: Un episodio no es un cuadro: On a Clear Day (S14E08) tiene versión de estudio, de televisión y de libro en el Smithsonian.
- c3: 20 años de servicio, destino en Eielson, clases y pintura en Alaska | fuente: research/CONTEXT_BRIEF.md (VA, 14-07-2016) | estado: borrador | limites: No convertir 20 años de servicio en 20 años de residencia en Alaska.
- c4: 403 episodios en 31 temporadas, 381 sin marca de invitado | fuente: data/elements-by-episode.csv; research/CONTEXT_BRIEF.md | estado: verificado | limites: Fila = episodio anotado, no lienzo físico.
- c5: Tres versiones de On a Clear Day: estudio, grabación y libro | fuente: research/CONTEXT_BRIEF.md (Smithsonian 2019.0078.04–06) | estado: borrador | limites: Un título; no se extrapola a los 403.
- pendiente: J32 confirma VA, Bob Ross Inc. y las tres fichas del Smithsonian con la fecha de consulta.

## Pregunta: ¿Hay alguien más en los otros 402 cuadros?
> respuesta: Según la tabla, nadie: persona aparece en 1 de 403 fichas; pero Morning Walk (S17E11) vale 0 y un reportaje de 2019 describe dos caminantes.
> aprendi: La recompensa de la fogata ya estaba calculada en T23; T27 la puso primero y dejó la auditoría de omisiones como anexo.
- c6: 1 de 403 fichas con PERSON=1 y S17E11 con PERSON=0 | fuente: research/t27/results/answer.json; data/elements-by-episode.csv | estado: verificado | limites: Una etiqueta no es un censo.
- c7: Un reportaje de 2019 describe dos caminantes en Morning Walk | fuente: storytelling/APRENDIZAJE_04_ALCANCE_ROSS.md (WRAL) | estado: borrador | limites: Documentado por texto; sin minuto ni fotograma verificados ni permiso de reproducción.
- pendiente: Minuto exacto y versión de Morning Walk por visionado autorizado (T23 dejó timestamp en null).

## Pregunta: Si el vaquero es único entre 403 cuadros, ¿es la fogata el cuadro más raro?
> respuesta: No: Campfire no aparece en ninguna de las 16 listas de los diez más raros; Night Light encabeza dos métodos y el primer lugar del polo bajo de la segunda dirección del mapa archivado.
> aprendi: En el árbol de dependencias el fuego aporta 6.6 de los 12.2 nats de Campfire; cuando el fuego ya está, la persona cuesta 0.69 nats, lo de una moneda.
- c8: S03E10 no está en ninguna de las 16 listas de diez (4 variantes × 3 métodos y el conteo) | fuente: research/t30/results/report.json | estado: verificado | limites: T30 está aislado y sin revisión científica; ningún método pasó su puerta.
- c9: Desglose de Campfire: fuego 6.62 de 12.24 nats en la variante principal; vecinos a 0.25 de distancia comparten 3 de 4 motivos | fuente: research/atlas_visual/explain.py (reproducido en esta sesión) | estado: verificado | limites: Reproducido con NumPy 2.5.3 y SciPy 1.18.1, no con las versiones fijadas; las 120 puntuaciones coinciden con el informe.
- c10: Night Light es el primer extremo del polo bajo de PC2 en familias estandarizadas (381); Winter Moon y Crimson Tide son los extremos de PC1 | fuente: research/visualization/pca/audit/audit.json | estado: verificado | limites: Auditoría archivística de #20, scores de cuatro decimales; PC2 es candidato, no eje aceptado.

## Pregunta: ¿Podrías poner en orden la vida de un pintor mirando solo sus paisajes?
> respuesta: Como lanzar una moneda: 50.24 % de pares de temporadas bien ordenados frente a una meta de 60 %, y 217 de 225 predicciones caen en el periodo central.
> aprendi: Predecir siempre la media del entrenamiento da 5.527 temporadas de error frente a 5.515 del modelo: el error bajo no era aprender el orden.
- c11: Orden 50.24 % frente a la meta de 60 %, MAE 5.51 frente a 7.20, matriz con 217 de 225 en la época central, no pasa | fuente: research/t28/results/report.json | estado: verificado | limites: Ordena emisiones, no fechas de creación; tres bloques interiores; sin revisión científica.
- c12: Los centros de temporadas separadas por diez o más se alejan 0.201 unidades más que los de temporadas vecinas | fuente: research/t28/README.md | estado: verificado | limites: Exploratorio; compatible con cambios de programación o de codificación.

## Pregunta: Si ordenar cuadros sueltos falla, ¿se puede anticipar una temporada entera mejor que copiando el pasado?
> respuesta: No lo suficiente: el modelo de temporada mejora 5.05 % al promedio histórico (meta 10 %) y combinarlo con el de episodio empeora, 0.710 frente a 0.687.
> aprendi: Sí gana 12.05 % a copiar la temporada anterior; lo que falla es la regla doble que se fijó antes de mirar.
- c13: Temporada 0.690 frente a 0.727 histórico (5.05 % de mejora, meta 10 %) y 0.784 anterior (12.05 %); combinación 0.710 frente a 0.687 de temporada sola, 20 orígenes | fuente: research/t26/results/summary.json | estado: verificado | limites: Prueba retrospectiva de etiquetas, no de cuadros; sin revisión científica.

## Pregunta: Si no podemos anticiparla, ¿podemos imaginar trece cuadros distintos sin fingir que es un pronóstico?
> respuesta: Sí, como ficción rotulada: 62 apariciones de 21 motivos en 13 escenas de 3 a 6, con variedad 0.765 frente a 0.739 de la mediana histórica.
> aprendi: El borrador de T26 dejaba un cuadro vacío y otro con 12 motivos; el máximo histórico fue 8.
- c14: 62 apariciones de 21 motivos en 13 escenas de 3 a 6; distancia media 0.765 frente a 0.739 de la mediana histórica; las escenas 07, 10 y 11 repiten etiquetas de episodios previos | fuente: research/season32/BITACORA.md | estado: verificado | limites: Construcción editorial de IA con cuotas de un pronóstico que no pasó; sin imágenes ni atribución a Ross.

## Pregunta: ¿Y qué dejó Bob Ross preparado de verdad para otra temporada?
> respuesta: Siete diseños que Nicholas Hankins volvió a pintar en 2024 en los episodios 101 a 107 de una continuación de 13; los otros seis son suyos.
> aprendi: La emisión no es material nuevo de Ross: Hankins pinta otra versión de cada diseño.
- c15: Siete atribuciones directas 101–107 en la continuación de Hankins de 2024, de 13 episodios, y 203 casillas de anotación vacías | fuente: research/t31/README.md; research/t31/annotation_template.csv | estado: verificado | limites: El inventario se comprobó en el repositorio; las transcripciones de PBS no se volvieron a abrir aquí.
- pendiente: J32 revisa PBS 101–107 y la distinción de siete diseños de Ross; nadie ha anotado los originales, así que la atribución no valida ningún pronóstico.
