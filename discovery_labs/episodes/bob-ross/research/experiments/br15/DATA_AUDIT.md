# BR-15 · Auditoría de factibilidad — 29 de noviembre de 2026

Bob Ross pasó veinte años en la Fuerza Aérea y estuvo destinado en Alaska. Aprendió y difundió el óleo húmedo sobre húmedo en un formato televisivo de 1983–1994. Una calificación de un episodio podría reflejar tanto su cuadro como su experiencia televisiva: técnica, pedagogía, edición, exposición o invitados. Su recepción no mide calidad artística. Contexto y fuentes contrastadas: [CONTEXT_BRIEF](../../CONTEXT_BRIEF.md).

## Decisión: BLOCKED (fuente y ejecución)

Base inspeccionada: `77af440ab8efb83ef2e7fe7957412589c985b298` (main, PR #29). El protocolo BR-15 se encuentra en PLAN_ONLY; el registro no incluye una ejecución BR-15 ni aprobación; HF-02 permanece pendiente. La instrucción de JC permite preparar diseño y auditoría, **entrenar únicamente cuando autorizado**. No se ha recibido una licencia compatible con uso educativo/distribución de ADL. No se supone que la docencia o una futura publicación sea uso individual personal no comercial.

### Evidencia de fuente primaria (consulta de documentación/metadatos, no ingesta)

| Recurso oficial | Disponibilidad documentada y grano | Estado |
|---|---|---|
| [IMDb Non-Commercial Datasets](https://data.imdb.com/non-commercial-datasets/) | TSV gzip UTF-8, actualización diaria, `\\N` indica ausente | Documentación consultada, no descargada |
| [title.episode.tsv.gz](https://datasets.imdbws.com/title.episode.tsv.gz) | `tconst, parentTconst, seasonNumber, episodeNumber` | Contrato documentado, filas sin consultar |
| [title.basics.tsv.gz](https://datasets.imdbws.com/title.basics.tsv.gz) | `tconst, titleType, primaryTitle, originalTitle, startYear, endYear` (otras columnas no usadas) | Contrato documentado, filas sin consultar |
| [title.ratings.tsv.gz](https://datasets.imdbws.com/title.ratings.tsv.gz) | `tconst, averageRating, numVotes` | Contrato documentado, filas sin consultar |

Consultas del 29-11-2026 (hora local de JC). [Condiciones de uso](https://www.imdb.com/conditions) restringen extracción automatizada de las páginas y el uso no personal; [licencia no comercial](https://help.imdb.com/article/imdb/general-information/can-i-use-imdb-data-in-my-software/G5JTRESSHJBBHTGX) limita el uso a conjuntos oficiales y fines personales/no comerciales, restringe la republicación o reutilización como base de datos y exige atribución. [Licenciamiento](https://help.imdb.com/article/imdb/general-information/content-licensing/GZGA5HDQ8NE97LVR) es la vía para consultar el alcance pretendido (incluidos análisis derivados, modelos y visualización). No se contactó ni solicitó una licencia en nombre de JC. No se copiaron ratings, votos, títulos masivos, tablas IMDb ni se hicieron peticiones automatizadas a páginas del portal. No se probaron descargas, tamaños ni hashes de IMDb. No existe un snapshot autorizado para el experimento.

- Para evaluar viabilidad, se identificó por búsqueda bibliográfica la [ficha de la serie](https://www.imdb.com/title/tt0383795/) (candidato `tt0383795`, The Joy of Painting, 1983–1994). No es aún una certificación de correspondencias del dataset oficial.
- Dos referencias bibliográficas independientes de la ficha principal permiten comprobar el patrón nominal: [inicio S01E01](https://www.imdb.com/title/tt2180133/) (A Walk in the Woods) y [final S31E13](https://www.imdb.com/title/tt1507855/) (Wilderness Day), concordantes nominativamente con el CSV de Ross. No se han incorporado estos IDs como filas de un crosswalk ni se han registrado valores de rating o votos. Los metadatos del sitio no son la cobertura de los ficheros oficiales; el total mostrado en la ficha no debe confundirse con los 403 del catálogo.
- [Ratings FAQ](https://help.imdb.com/article/imdb/track-movies-tv/ratings-faq/G67Y87TFYYP6TWAV) documenta calificación agregada y ponderada de usuarios, cambiante; `numVotes` no es un estimador de precisión por sí mismo. Selección de los espectadores, épocas y exposición pueden sesgar las comparaciones.

## Auditoría del lado Ross (real, verificada con cargador existente)

| Dato | Valor |
|---|---:|
| Candidatos | 403 (31 temporadas × 13) |
| Anfitrión (GUEST=0) | 381 |
| Invitados (GUEST=1) | 22 |
| Anfitrión excluyendo S09E10, S15E04, S26E10 | 378 |
| Hash SHA256 | `42045c8b8aaa8296095d6b294927fb9d0f73a57259f59b560c375844c0fe01cf` |
| Ratings válidos, votos, porcentaje enlazado, distribución | **No medido** (no 0) |

La auditoría previa identifica títulos repetidos (Mountain Waterfall y Lakeside Cabin). No unir por título. Tres registros con cero etiquetas no son pinturas vacías verificadas. Los 403 son denominador de candidatos, no de ratings. La disponibilidad a nivel de episodio se distingue de cobertura de ratings, unicidad y votos válidos.

## Contrato de desbloqueo

1. Evidencia explícita de permiso de acceso, procesado y entrenamiento de IMDb en el alcance ADL; distinguir local privado, derivados de análisis, modelo y publicación. Revisar términos antes de adquirir snapshot conforme a licencia. Registrar referencia y fecha. No inferir permiso de redistribución de una licencia local.
2. Decisión humana de O1 y congelación del diseño, con referencia. No se necesita aprobar O2 para preparar O1; **no** activar O2/O3, promover checkpoints ni audiovisual.
3. Adquisición local solo de los tres ficheros oficiales autorizados, misma fecha de corte; conservar archivo original, URL, bytes, fecha, SHA256 e información de licencia. No introducir los ficheros en Git, ni en CI ni en el lector.
4. Verificar título/tipo/años de serie en basics; episodios por parent, temporada y episodio; título normalizado como control (sin fuzzy match). Unicidad de tconst y temporada/episodio; duplicados y discrepancias a cuarentena. Ratings por tconst, intervalo [1,10], votos enteros positivos, nulos no imputados. Todos los 403 candidatos quedan en auditoría. Revisar todos los casos ambiguos y muestra reproducible de al menos 20 enlaces válidos (o todos si menos); mantener discrepancias fuera del modelo en esta versión.
5. Cobertura y distribución por temporada, invitado, motivo, votos. Umbral operativo congelado: ≥200 ratings válidos en anfitrión y ≥20 temporadas; bajo el umbral, descriptivo solamente. Contrastes requieren ≥15 casos por lado y al menos una temporada con ambos lados.
6. No publicar resultados sin permiso separado, revisión científica y QA de visualización. Atribución exigida por IMDb cuando aplique conforme a licencia. No usar imágenes de pinturas ni de IMDb.

**Conclusión:** verificados contrato y referencias nominales; correspondencia completa, cobertura, valores y permisos siguen pendientes. No se puede afirmar si algún motivo predice la valoración.
