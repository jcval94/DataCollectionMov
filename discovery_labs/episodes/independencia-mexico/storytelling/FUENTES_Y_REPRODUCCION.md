# Procedencia y reproducción · ronda inicial v1

Estado: `AWAITING_PRESENTER_VOTE`. No banco científico, aprobación, experimento, O1/O2/O3, guion, storyboard, video ni publicación. No se modifica el catálogo.

## Insumos fijados

- Repositorio jcval94/DataCollectionMov, metodología en PR #77 abierto al comenzar.
- Revisión base exacta: `a37ac2b9f70cdc2a4e40f67de906e7a8ddd35dbd`; rama de referencia `astra/inicio-episodio-corpus`. Main al consultar: base de PR indicada `c0962e60c73f15e77bba8abafef8fb9ac72f84ea`.
- Manifest: `data/corpora/independencia_mexico/manifest.json`, blob Git `0b4bc366e6a49fe6f249fab2033e217d358069b1`, SHA256 de texto recuperado `b3f00a93b724385326120675d8347ba7a546e02d6267be27495e4065dd63f506`. README blob `844197fd154a71c70bb4239f8f86cec552c1237c`.
- Leídos AGENTS.md raíz, discovery_labs/AGENTS.md, README, INICIO_EPISODIO, Question Forge v2.1.0, Primer espectador, Lenguaje de los datos, EVALUATION_GATES, rúbrica E1 y contrato visual; sección pertinente MODEL_SET. El directorio episodes de esta revisión solo contiene bob-ross; no existe un banco previo del foco. Se crea `independencia-mexico/storytelling/` para esta ronda; no duplicar metodología.
- Skill instalada investigar-corpus-con-evidencia: sin versión semántica declarada; aplicada a procedencia, localización, género, separación de cuerpo/nota, límites y derechos; análisis y validación de etiquetas aplazados. No se ejecuta minería.
- Acceso: lectura de pasajes o transcripciones mediante visor web el 21/12/2026 (CDMX). **No se descargaron originales o ediciones completas como archivos.** No hay bytes HTTP/hash de fuente, ID archivístico cotejado, licencia de imagen ni certificación paleográfica; quedan pendientes. El texto histórico es de dominio público por antigüedad; las ediciones y las imágenes pueden tener derechos propios. Las URL son referencias de recuperación, no copias incluidas ni permisos. No se reutilizan fragmentos extensos de ediciones contemporáneas.
- C = [catálogo fijado](https://github.com/jcval94/DataCollectionMov/blob/a37ac2b9f70cdc2a4e40f67de906e7a8ddd35dbd/data/corpora/independencia_mexico/manifest.json). Conteos de metadatos reproducibles con Python, no conteos del lenguaje.

## Registro de fuentes consultadas

| ID | Fuente / edición y acceso real | Localizador y reserva |
|---|---|---|
| F1 | [Memoria Política de México](https://www.memoriapoliticademexico.org/Textos/1Independencia/1813SDN.html), Doralicia Carmona, edición del sitio 2020, cita Ernesto Lemoine, UNAM, 1965, pp. 370–373. Texto completo visible. | Puntos 1–23, líneas 14–26 visor, rúbrica y nota 21 nov. Separar nota y encabezado; interpolaciones y grafías en la transcripción. |
| F2 | [UAM, Sentimientos, versión original](https://mhiel.azc.uam.mx/morelos/data/Congreso_Chilpancingo/15%20Sentimientos%20de%20la%20nacion%20Original.pdf), texto paleográfico de Héctor Cuauhtémoc Hernández Silva siguiendo facsímil Lemoine, Manuscrito Cárdenas, IMSS, 1980, pp. 141,143,145,147. | Puntos 1–23 y nota 17; cuerpo visible completo. Es transcripción de un facsímil, no cotejo del manuscrito. |
| F2b | [UAM, otra versión firmada](https://mhiel.azc.uam.mx/morelos/data/Congreso_Chilpancingo/16%20Sentimientos%20de%20la%20nacion%202.pdf); paleografía Hernández Silva. | Fragmentos puntos 5–8, notas 18–19: editor no recuerda procedencia de fotocopia. No fechar su papel relativo por conjetura. |
| F3 | [Elementos constitucionales, Rayón](https://www.memoriapoliticademexico.org/Textos/1Independencia/1812ECR.html), Memoria Política de México. | Preámbulo, puntos 1–18 visibles, en especial 4–5 y 7–9. Edición de referencia a completar. |
| F4 | [Advertencias Morelos–Rayón](https://www.memoriapoliticademexico.org/Textos/1Independencia/1812AME.html), sitio cita Lemoine, UNAM 1965, pp.227–228. | Carta 7 nov 1812; cuerpo visible; contiene líneas de nombres aparentemente interpoladas, no usarlas como parte de la carta sin cotejo. |
| F5 | [Bando Hidalgo, 6 dic 1810](https://memoriapoliticademexico.org/Textos/1Independencia/1810-BH-LE.html), sitio cita Hernández y Dávalos. | Preámbulo, disposiciones, firma. No confundir con el de noviembre. |
| F6 | [Plan Gobierno Americano 1810](https://www.memoriapoliticademexico.org/Textos/1Independencia/1810-P-GA-MH-M.html), Memoria Política. | Puntos 1–13; corchetes editoriales y OCR dudoso, cotejo necesario. |
| F7 | [Apatzingán, transcripción alternativa](https://mail.memoriapoliticademexico.org/Textos/1Independencia/1814CDA.html), Memoria Política, [Wikisource](https://es.wikisource.org/wiki/Constituci%C3%B3n_mexicana_de_1814). | Arts. 1–27 y 224–229 (pasajes). Wikisource contiene aparente inserción no histórica tras art. 12; la alternativa no la contiene. No extraer automáticamente sin cotejo; confirmar texto en edición institucional antes de análisis. |
| F8 | [Plan de Iguala, Library of Congress](https://tile.loc.gov/storage-services/service/lawlib/law0001/2010/201086181148/01.pdf), impreso encabezado 24 feb 1821. | P. 1, arts. 1–4. [Wikisource](https://es.wikisource.org/wiki/Plan_de_Iguala) reproduce versión redacción y cierre 21 feb; no tratarlas como fuente idéntica. Excluir encabezado editorial. |
| F9 | [Los Sentimientos de la Nación de José María Morelos, antología INEHRM](https://www.inehrm.gob.mx/work/models/inehrm/Resource/439/1/images/SentimdeNac.pdf). | Introducción pp. 26–31 (incluye historia de manuscritos), actas pp.134–135; no prueba primaria automática de las afirmaciones historiográficas. |
| F10 | [Catálogo Congreso de Anáhuac, INAH](https://lugares.inah.gob.mx/images/exposiciones/catalogos/catalogo_553.pdf). | P. 51 (lectura por secretario); p. 55 (proclama de nombramiento, Lemoine 1991 doc.114). |
| F11 | [Acta 1813, INEHRM](https://www.constitucion1917.gob.mx/work/models/Constitucion1917/Resource/263/1/images/Independencia15.pdf). | P.1, cuerpo y firmas impresos legibles, 6 nov. |
| F12 | [Acta de Independencia del Imperio Mexicano](https://es.wikisource.org/wiki/Acta_de_independencia_del_Imperio_Mexicano). | Cuerpo, 28 sep 1821; cotejar con PDF del manifiesto antes de usar firmas y redacción. |
| F13 | [Reglamento para instalación del Congreso, Cámara de Diputados](https://www.diputados.gob.mx/biblioteca/bibdig/Regla_Hist/1813_2.pdf). | 11 sep 1813, primera página e introducción editorial; artículos pendientes. |
| F14 | [En Primer Plano](https://enprimerplano.com.mx/amlo-queda-descartado-para-ser-el-recipiendario-de-la-presea-sentimientos-de-la-nacion-joaquin-badillo/). | 29 ago 2026, Yasmín García; atribución a legislador, no testimonio directo de expresidente. |
| F15 | [Congreso de Guerrero, designación de Bernardo Rosendo Ponce](https://congresogro.gob.mx/inicio/designa-el-congreso-al-artista-bernardo-rosendo-ponce-como-recipiendario-de-la-presea-sentimientos-de-la-nacion/). | 8 sep, publicado 9 sep 2026; justificación de comisión. |
| F16 | [Congreso de Guerrero, ceremonia](https://congresogro.gob.mx/inicio/en-aniversario-213-del-primer-congreso-de-anahuacllama-el-congreso-a-seguir-honrando-el-legado-de-libertad-y-dignidad-de-morelos/). | 13 sep, publicado 17 sep 2026; entrega y discurso. |
| F17 | [Parte de Jaujilla, 6 mar 1818](https://memoriapoliticademexico.org/Textos/1Independencia/1818RFJ.html) Memoria Política. | Cuerpo y firma; única ficha realista del catálogo, atribución no verificada contra original. |
| F18 | [Proclama de Mina](https://memoriapoliticademexico.org/Textos/1Independencia/1817MEA.html). | 25 abr 1817, primeros párrafos visibles. |
| F19 | [LOC, México de Independencia a Reforma](https://www.loc.gov/exhibits/mexican-revolution-and-the-united-states/independence-sp.html). | Sección Plan de Iguala, 24 feb 1821, contexto de alianza y crisis española de 1820. |
| F20 | [INEHRM, Estampas de México](https://www.inehrm.gob.mx/work/models/inehrm/Resource/493/1/images/Estampas_de_Mexico.pdf#page=40). | P.41, descripción del retrato de 1812, mural posterior, Junta y Congreso; consulta, no copia. |

Las fuentes F2, F2b, F9, F10, F14–F16, F19–F20 complementan el catálogo; no agregarlas al manifiesto sin revisión. En F7 y F8 se observó una variante/incidencia de calidad (no se han medido diferencias). Faltan derechos y cotejo. No se pretende resolver preguntas con estas observaciones de admisibilidad. En contexto, para la alianza y giro político de 1820–21 usar también F19. La cobertura de representación en F9/F20 no equivale a legitimidad universal.

## Reproducción exacta

Desde raíz del repositorio, Python 3.10+ (probado 3.12.16):

```sh
DIR=discovery_labs/episodes/independencia-mexico/storytelling
python discovery_labs/shared/skills/primer-espectador/ronda_inicial.py "$DIR/ronda_inicial.json"
python discovery_labs/shared/skills/primer-espectador/ronda_inicial.py "$DIR/ronda_inicial.json" --check
```

SHA-256 del reproductor recuperado `a39c595563f664897b595f4833277d9322df5ab622fd0ef27ff1fff2d0842a81`. Los dos Markdown deben salir idénticos byte a byte; no regenerar ideas. Registro local: [QA](QA_RONDA.md). E1 en archivo separado, no mostrado antes de voto. Alcance del corpus y propuestas visuales figuran en el anexo técnico, no son resultados.

La ronda se generó desde el SHA del PR #77 en copia selectiva de archivos versionados vía conector; el clon completo falló por cadena TLS no confiable, no se anuló comprobación TLS. No inspeccionamos stashes o archivos privados de terceros. El PR de transferencia debe depender de la rama de #77 mientras no esté fusionada; revisar/retargetear tras integrar #77, sin incorporar cambios ajenos manualmente.

## Coste y decisiones

- Modelo que ChatGPT reporta en este entorno: familia GPT-6.2; variante exacta, esfuerzo efectivo, tokens y coste monetario no expuestos. No inventar ahorro cuantitativo.
- Una sesión de redacción y revisión, sin agentes paralelos ni servicios API de pago, sin entrenamiento, embeddings, scraping masivo, OCR, render audiovisual ni Deep Research. Las consultas web fueron acotadas a acceso, contextualización e identificación de ediciones; no se ejecutaron las pruebas propuestas.
- Inventario de 24 fichas y metadatos, composición y validación, hashes y pruebas negativas por código local (cero llamadas de IA desde reproductor).
- PDF personal de orientación: opcional, separado del repositorio; fuente duradera = Markdown y referencias; no subir binarios personales a Git. Audio 1.3x: entorno sin locutor español adecuado (ffmpeg tiene Flite en inglés, no se dispone del servicio de voz en español comprobado); no se promete audio inexistente. Se guarda narración de aprendizaje breve en `NARRACION_APRENDIZAJE.md` como receta textual, no guion del episodio.

### PDF de orientación personal

El script opcional `render_learning_pdf.py` fija la síntesis de cinco páginas (no sustituye los Markdown completos). Dependencia únicamente para PDF: ReportLab 4.4.10 probado y fuentes DejaVu Sans; Python 3.12.16. Instalación en venv local si hace falta: `python -m pip install reportlab==4.4.10`. Ejecutar:

```sh
python discovery_labs/episodes/independencia-mexico/storytelling/render_learning_pdf.py --output ../Sentimientos_de_la_Nacion_aprendizaje.pdf
```

Usar `--fonts` para indicar carpeta que contenga DejaVuSans.ttf y DejaVuSans-Bold.ttf. No hay requisito de render idéntico por hash (metadatos de creación, fuentes y entorno); sí de contenido, 5 páginas y enlaces activos. PDF revisado mediante render de cinco páginas y reapertura por PyMuPDF. No se incluye binario en Git.
