# Bob Ross · ¿Tres paisajes sin motivos o tres anotaciones incompletas?
**29-11-2026 · auditoría documental y descriptiva, autorización HF-02-Q1/Q2.**

## Contexto y resumen ejecutivo
Ross enseñaba a construir paisajes al óleo húmedo sobre húmedo en unos 26 minutos televisivos; su paso por Alaska precedió al programa. El propio distribuidor identifica escenas concretas en tres episodios cuyas 67 variables binarias valen cero. La concordancia por temporada, episodio y título permite priorizar la verificación de esos registros, no sustituir las observaciones con etiquetas deducidas de una sinopsis. Además, al resumir 64 motivos en 12 familias, el número de perfiles distintos entre 381 episodios sin invitado baja de 352 a 122 (no son 352 ni 122 estilos). Los seis perfiles sin ninguna de las 12 familias en el universo completo incluyen tres retratos invitados que sí tienen la etiqueta PORTRAIT. El significado de cero depende de la representación. No hubo imputación, reajuste de modelo, PCA, ni promoción de O2/O3. La prioridad pasa de «grupo extraño» a calidad de medición.

## 1. Fuentes y evidencia por ID

La [ficha de American Public Television Worldwide](https://aptww.org/programs/70605/Joy-of-Painting-with-Bob-Ross%2C-The) identifica la producción de BRI y enlaza el [catálogo oficial de descripciones T2–31 (PDF)](https://cdn.aptonline.org/Sites/APTWW/LIVE/Joy_of_Painting_with_Bob_Ross_The/The_Joy_of_Painting_with_Bob_Ross_-_Episode_Descriptions_-_Seasons_2_-_31_20241209100000.pdf). Los códigos 910, 1504, 2610 corresponden exactamente al CSV. Consultado 29-11-2026. Las descripciones se parafrasean, no se reproducen.

| ID y título en CSV | Motivos descritos por APT (localizador en PDF) | Catálogo de la productora | Episodio oficial, solo enlace | Interpretación |
|---|---|---|---|---|
| S09E10 · Country Charm | 910: cabaña, colinas verdes y nubes; escena primaveral | [TV9, proyecto 10](https://www.bobross.com/joy-of-painting-tv9/) | [Country Charm](https://www.youtube.com/watch?v=9wp8NRzCJnw) (título indexado; apertura directa no recuperada) | Candidatos documentales CABIN, CLOUDS; HILLS es otra hipótesis de codificación. |
| S15E04 · Peaceful Reflections | 1504: lago que refleja el paisaje delante de una montaña | [TV15, proyecto 4](https://www.bobross.com/joy-of-painting-tv15/) | [Peaceful Reflections](https://www.youtube.com/watch?v=gYuH4Ilqdhs), descripción del canal verificado | Candidatos LAKE/LAKES y MOUNTAIN/MOUNTAINS; no seleccionar singular/plural sin observación. |
| S26E10 · Purple Mountain Range | 2610: río, montañas violetas y árboles a distancia | [TV26, proyecto 10](https://www.bobross.com/joy-of-painting-tv26/) | [Purple Mountain Range](https://www.youtube.com/watch?v=nkDA_R-XmqA), descripción del canal verificado | Candidatos RIVER, TREE/TREES y MOUNTAIN/MOUNTAINS; no inferir color como variable del dataset. |

**Fuerza:** identidad documental alta (título + número en APT + catálogo de BRI); discrepancia documental alta en los tres casos, porque APT describe elementos para los que existen etiquetas. Los catálogos pueden compartir proveedor textual; no son tres anotaciones independientes y no se multiplican como evidencias. No visionamos los cuadros finales ni cotejamos manual de anotación original. No declaramos error individual verificado, ni ausencia/presencia visual confirmada. No usar fechas de emisión como fecha de pintura. La explicación plausible es omisión o diferencia de procesamiento, no una conclusión causal.

### ¿El problema nació en nuestro procesamiento?
No. Recuperación directa del [CSV upstream](https://github.com/fivethirtyeight/data/blob/master/bob-ross/elements-by-episode.csv) vía GitHub: blob `c22fdf42b2323a6197a580d3ed1b446e1b5b659e`, SHA-256 `42045c8b8aaa8296095d6b294927fb9d0f73a57259f59b560c375844c0fe01cf`, idéntico byte por byte al snapshot local; los tres ceros están en el origen. El [README del autor](https://github.com/fivethirtyeight/data/blob/master/bob-ross/README.md) define 0/1 como ausencia/presencia, pero no distingue el estado de anotación faltante. Hickey (2014) dice en su [artículo, copia archivada en PDF](https://andyborne.com/math/StorageForFreebies/TinyLibrary/Art/bob-ross.pdf) que codificó a partir de las imágenes de la tienda de BRI; la URL original redirige hoy a noticias de ABC y no recuperamos sus notas al pie. La [viñeta reproducible de Jonathan Bouchet, 2021](https://fivethirtyeightdata.github.io/fivethirtyeightdata/articles/bob_ross.html) informa que quedaron tres pinturas sin analizar y usa 378 episodios de anfitrión. Es corroboración secundaria convergente, no confirmación primaria de la razón de cada cero. Tratamiento recomendado: sospecha de falta de anotación en 3/381 (0.79%); 378 como caso completo de sensibilidad, 381 como universo histórico, nunca recodificar por sinopsis.

## 2. Representación: qué significa un vector binario vacío

Fuente fija: 403×69, 2 identificadores textuales y 67 flags, SHA-256 en [resultados](results.json). De los 67, 3 son autoría (GUEST, STEVE_ROSS, DIANE_ANDRE); 64 se utilizan como motivos en atlas. La representación de 12 familias es OR de un subconjunto y comparte SNOWY_MOUNTAIN entre montaña y nieve. No se confunde con el total de flags.

| Población | n | Filas sin ningún flag | Perfiles sin ninguna de las 12 familias | Perfiles distintos de 64 motivos | Perfiles distintos de 12 familias |
|---|---:|---:|---:|---:|---:|
| Catálogo completo | 403 | 3 | 6 | 369 | 127 |
| GUEST=0 | 381 | 3 | 3 | 352 | 122 |
| GUEST=0, excluidos 3 ceros | 378 | 0 | 0 | 351 | 121 |

En la población de anfitrión la fracción de perfiles distintos pasa de 352/381 (92.4%) a 122/381 (32.0%). No es pérdida porcentual de información estadística medida: es únicamente el conteo de patrones binarios distintos. La agrupación puede cambiar cuando muchos registros comparten perfiles. Los tres retratos invitados (S05E12, S07E05, S16E06) tienen PORTRAIT=1: no son registros crudos vacíos. Su perfil de 12 familias es igual al de los tres registros sospechosos; nunca se debe equiparar arte figurativo con una anotación ausente.

## 3. Derechos y siguiente paso
- [Condiciones BRI](https://www.bobross.com/terms-conditions/) restringen copia de materiales del sitio; [términos de YouTube para México](https://mx.youtube.com/t/terms) contemplan visualización personal y limitan descarga/reproducción. Acceso oficial no equivale a licencia de reutilización. No se han descargado, capturado, insertado ni redistribuido imágenes, vídeo, audio o transcripciones. No se ha contactado a terceros.
- Solo referencias bibliográficas, resúmenes propios y datos tabulares ya permitidos. Para inspección audiovisual de investigación, obtener permiso adecuado o especificación explícita de derechos; no automatizar acceso ni extraer fotogramas. Si se obtiene, dos revisores, sin mirar clusters, codifican motivos según definiciones de origen, distinguen ausente / presente / incierto y documentan desacuerdos por ID. Mantener CSV original intacto; cualquier revisión como capa derivada versionada, con provenance, no sobreescribir.
- Para BR-09/PCA: prespecificar población 381/378, representación de 12 familias vs etiquetas no redundantes, comparar sensibilidad bajo protocolo ya diseñado y separar efecto de compresión de efecto de exclusión. No crear nuevos modelos en esta tarea, no afirmar estilos ni interpretar componentes sin resultados autorizados.
- [Acta de JC](../../../../human_feedback/HF-02/decisions/v03-2026-11-29.md) delimita autorización; O2/O3, HF-03, HF-04 y audiovisual no se activan por inferencia.

## Reproducibilidad
Desde la raíz del repositorio:
```sh
python discovery_labs/episodes/bob-ross/research/experiments/br09/annotation_audit/audit.py
python -m unittest discover -s discovery_labs/episodes/bob-ross/research/experiments/br09/annotation_audit -p 'test_*.py' -v
```
El script coteja hash, población, 67 indicadores y diccionario del atlas existente con el CSV; no necesita acceso a red ni modifica archivos.
