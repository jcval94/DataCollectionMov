# Bob Ross · Estado y traspaso de multimedia (29 de diciembre de 2026)

**Corte editorial, no aprobación de producción.** JC quiere usar imágenes generadas por su equipo en lugar de esperar los permisos del catálogo original. Ha solicitado una segunda búsqueda independiente: conservar las alternativas existentes, recuperar recursos realmente útiles y explicar los huecos. El guion de referencia es [Antefuturo perfecto](guion.md), integrado en [#127](https://github.com/jcval94/DataCollectionMov/pull/127), SHA de contenido LF `91d128790e8c6bed29cf3ddbe9d6f903afd1530312af268739734a0585d17741`. El encargo anterior de 18 IDs es un inventario inicial, **no** una cobertura de las 18 secciones del guion.

## 1. Resultados reales

- 3/18 IDs iniciales LISTO: dos clips contextuales y una fotografía del museo. Uno de los clips (maratón) era opcional.
- 14/18 PENDIENTE y 1/18 REFERENCIA: 15 IDs sin original listo. El manifiesto contiene 22 filas de variantes, incluyendo una foto militar adicional (ID 19, PENDIENTE por alcance territorial). Recuento por fila: 3 LISTO, 18 PENDIENTE, 1 REFERENCIA.
- Cero clips auténticos de Ross o Hankins, cero voces originales, cero imágenes de sus cuadros con reutilización validada. Ver un catálogo/miniatura no equivale a descargar el original ni acreditar derechos.
- 12 imágenes IA entregadas para prueba privada: ocho ilustraciones de composiciones y cuatro escenas. No son doce originales recuperados ni clips de video. No son evidencia científica; las aproximaciones no garantizan equivalencia ni autorización de obras derivadas.

## 2. Recuperación de archivos y evidencia

[Carpeta privada de Drive](https://drive.google.com/drive/folders/1c5pwnQMKU90k7UmabaIw0r4onJg4YhPh), restringida a la cuenta autorizada de JC. Los tres ZIP conservan sus bytes originales. Confirmados tamaño, checksum SHA-256 y permisos de dueño en Drive; no abrir permisos ni subir binarios al repositorio público. La ruta de coordinación [issue #65, decisión de JC](https://github.com/jcval94/DataCollectionMov/issues/65#issuecomment-8194749356) registra el criterio.

| Archivo | Bytes | SHA-256 | Contenido |
|---|---:|---|---|
| `Ross_Multimedia_Final.zip` | 55886268 | `6686a9adb41f58eee085a400851b0285ff62dd5e89e7853582424ce37e9feda8` | 3 originales/contextuales listos, foto extra condicionada; manifiestos CSV/JSON, fichas, búsqueda, permisos, verificador |
| `Ross_Recreaciones_IA.zip` | 20875734 | `b2d126b22c0de77019d92f3445e1ee02ebefc36a108313236a524449f973a1f1` | 8 PNG de paisaje |
| `Ross_Escenas_IA.zip` | 9865930 | `658f4fb8c1cb5da4efab0f01ccab5d37e0950e01de06c03055229928a7ea9e58` | 4 PNG ilustrativos |
| `INDICE_MONTAJE_ROSS.md` | 5896 | `68a84c44ee58ece57fcdce5d09e4008d1cdfed2273cdcc3e502f8772999346cc` | Identidad, rutas, hashes, dimensiones y limitaciones de los 12 PNG |

Descargar por nombre desde la carpeta con acceso ya autorizado, descomprimir los ZIP en directorios separados. Si falta acceso, pedir a JC el archivo, no elevar permisos. Verificar `sha256sum *.zip` (Windows PowerShell: `Get-FileHash -Algorithm SHA256 *.zip`), integridad ZIP y hashes de los archivos. El ZIP de originales contiene `ross-media-20261228/manifest.csv`, `EVIDENCIA/BUSQUEDA.md`, `PERMISOS.md`, `ficha.json` por ID y `verificar_paquete.py`. Inspeccionar el verificador antes de ejecutarlo. No propagar datos de contacto privados ni URLs temporales. En este corte se comprobó CRC y SHA del ZIP de originales; el índice IA documenta comprobación previa de los 12 PNG.

## 3. Inventario de 18 IDs y causas de bloqueo

Las referencias son puntos de partida consultados el 28 dic, no evidencia de permiso de descarga. Todos los tramos de episodios pendientes quedan **SIN COMPROBAR**; no inventar minutos.

| ID | Estado original | Qué se encontró y por qué no quedó listo | Alternativa actual / siguiente |
|---|---|---|---|
| P_PEAPOD | PENDIENTE | [Clip oficial](https://www.youtube.com/watch?v=xpNrn0_97LM): miniatura de ardilla alimentada; reproducción en 0:00. No comprobados 8 s, identidad visual completa ni cara de Bob; sin licencia de extracción. [T22 E10](https://www.youtube.com/watch?v=dbMJVM4iL2Q) y [transcripción PBS](https://www.pbs.org/video/wintertime-blues-clznsn/). | Escena IA ilustrativa, no Peapod auténtico. Buscar recurso abierto o rodar/animar una escena propia rotulada. |
| P_CAMPFIRE | PENDIENTE | [T3 E10](https://www.youtube.com/watch?v=L5bXkI0-pEg), [catálogo](https://twoinchbrush.com/painting/campfire) y [archivo de prensa](https://archive.org/details/fivethirtyeight-image-709fd8ae5c1a). Se vieron cuadro, fogata y figura; permiso específico al artículo, no transferible. | Ilustración IA Campfire (color distinto); completo, detalle fuego y figura pueden recortarse como ilustración, no evidencia. |
| P_MORNINGWALK | PENDIENTE | [T17 E11](https://www.youtube.com/watch?v=pSvgNkQdR2Y), [catálogo](https://twoinchbrush.com/painting/morning-walk); escena vista, derechos sin verificar. | Ilustración IA Morning Walk. |
| P_CAMINANTES | PENDIENTE | Dos figuras visibles en catálogo; [reportaje](https://www.wral.com/archive/18506890/) de apoyo, no licencia ni fotograma HD autorizado. | Recorte ilustrativo de Morning Walk, sin afirmar que comprueba etiquetas. |
| P_JUEGO | PENDIENTE | [Tranquil Valley T4 E2](https://www.youtube.com/watch?v=PbchoOWWCZs) y [Meadow Lake T2 E1](https://www.youtube.com/watch?v=GARWowi0QXI): ambas imágenes de catálogo vistas; no archivo autorizado y comparable. | Dos ilustraciones IA, no usar como medición de similitud real. |
| P_NIGHTLIGHT | PENDIENTE | [T3 E8](https://www.youtube.com/watch?v=l141Y0x8om0); catálogo muestra faro y oleaje, sin permiso. | Ilustración IA Night Light. |
| P_ROSS_VOZ | PENDIENTE | Meadow Lake candidato; video no escuchado, frase limpia de 6 s ni derechos comprobados. | Locución propia de JC o sonido ambiente original autorizado; no fingir voz histórica. |
| P_ROSS_CABALLETE | PENDIENTE | Tranquil Valley candidato: miniatura ya muestra lienzo trabajado, no blanco inicial. | Escena IA frente a caballete, no archivo. |
| P_ROSS_BROCHA | PENDIENTE | Wintertime Blues: transcripción prueba uso de brocha, no plano continuo de 15 s. | Escena IA con brocha; material propio de pintura como B-roll, no Bob real. |
| P_FUNDADORES | REFERENCIA | [Comunicado BRI](https://experience.bobross.com/2021/08/26/public-statement-from-bob-ross-inc/) confirma socios; no foto con los cuatro identificados, fotógrafo y fecha. Archivo Minnetrista sin búsqueda pública, fotos Paint-In/Ed Ball no coinciden. | Cronología/cartela de nombres, no fabricar una fotografía histórica. |
| P_HANKINS | PENDIENTE | [PBS 101](https://www.pbs.org/video/misty-mountain-morning-aE7o4B/) identifica a Hankins; sin plano continuo confirmado. | Escena IA ilustrativa; no archivo. |
| P_COMP_104 | PENDIENTE | [Trapper’s Retreat](https://www.pbs.org/video/trappers-retreat-E2EleJ/): póster visto; reproductor no disponible, cuadro final y derechos no confirmados. | Ilustración IA; distinguir retrato del diseño y cuadro pintado. |
| P_COMP_106 | PENDIENTE | [Midnight Breaker](https://www.pbs.org/video/midnight-breaker-LC52jS/): descripción, sin imagen final verificada. Openverse 429, reconsulta 200/0 resultados. | Ilustración IA menos verificable; preferir paisaje de olas y luna claramente ilustrativo. |
| P_COMP_LUNA | PENDIENTE | [Moonlit Serenade](https://www.pbs.org/video/moonlit-serenade-A4I3Qv/): descripción, cuadro final no visto; Openverse 200/0. | Ilustración IA; no afirmar identidad visual. |
| P_FOGATA_REAL | LISTO | [Commons](https://commons.wikimedia.org/wiki/File:Campfire_at_night_-_Claytor_Lake_State_Park_-_video.webm), Virginia State Parks CC BY 2.0, [Flickr original](https://www.flickr.com/photos/vastateparksstaff/49742844333/). 1280×720, 30 fps; 00:05–00:15. | Fogata real, no sustituye Campfire. Revisar/omitir audio original no escuchado. |
| P_EXPERIENCE | LISTO | [Commons](https://commons.wikimedia.org/wiki/File:The_Bob_Ross_Experience.jpg), MinnetristaMKT, CC BY-SA 4.0, 9000×6000. | Contexto museo; no extraer los cuadros incidentales, atribuir y respetar condiciones de adaptación. |
| P_MARATON | LISTO (opcional) | [Commons](https://commons.wikimedia.org/wiki/File:Rome-marathon-via-galvani-2017.webm), Husky, CC BY 4.0, 1920×1080, 29.97 fps; 00:04–00:14. | Maratón real en Roma 2017, no archivo de la historia de Ross. Audio no escuchado. |
| P_FOTO_PUBLICITARIA | PENDIENTE | [Commons c.1982](https://commons.wikimedia.org/wiki/File:Bob_Ross_publicity_photo_(c._1982)_(cropped).jpg), PD-US con advertencia México. [Prensa Janson](https://www.prnewswire.com/news-releases/the-official-bob-ross-youtube-channel-reaches-5-million-subscribers-301410062.html) asset original devolvió 401. | Buscar retrato auténtico con procedencia y derechos claros; no presentar foto militar como retrato c.1982. |

Extra fuera del denominador de 18: `P_FOTO_ROSS_ALASKA`, [Commons](https://commons.wikimedia.org/wiki/File:Bob_Ross_Alaska_Painting.jpg), SrA Dan Saylor / U.S. Air Force, 1003×857, imagen histórica auténtica incluida en ZIP, PD-US / política DoD de uso histórico, **México no certificado**. No publicar por defecto.

## 4. Búsquedas previas y cómo evitar repetirlas

- TwoInchBrush: cinco cuadros exactos vistos; [términos](https://www.twoinchbrush.com/terms-of-service) no conceden copia/republicación. Internet Archive: espejos `youtube-*` sin licencia; imagen FiveThirtyEight con autorización limitada. No descargar como si fueran libres.
- PBS: 101/103/104/106, además fichas alternativas S40; [APT](https://aptonline.org/catalog/JOY-OF-PAINTING-WITH-NICHOLAS-HANKINS-THE-BOB-ROSS-UNFINISHED-SEASON) identifica productor y "Additional Assets", no accesibles a invitado. Distribución por streaming (Cineverse) no concede extracción. Confirmar autoría de diseño por episodio; no atribuir automáticamente todos a Ross.
- [Minnetrista](https://minnetrista.pastperfectonline.com/Home/ContactAdmin) redirigió a contacto; [Indiana Broadcast History Archive](https://ibha.indiana.edu/full-access/) ofrece acceso de investigación sin descarga; [Ball State PBS](https://ballstatepbs.org/bobs-happy-home/) tiene permiso propio, no transferible; [Janson](https://janson.com/footage) licencia de pago. No contactar titulares ni pagar.
- Consultas por título en Openverse, Commons, Wikidata, LOC/NARA y prensa: sin nuevo original exacto autorizado. No confundir un HTTP 429/401, video no reproducible o cero resultados de una consulta con prueba de inexistencia. Registrar nueva fuente, fecha, método, respuesta y descarte. Iterar sobre fuentes distintas y pertinencia, no insistir en un acceso bloqueado.
- [AI-News-Daily #137](https://github.com/jcval94/AI-News-Daily/pull/137) mapa anterior de referencias; [#139](https://github.com/jcval94/AI-News-Daily/pull/139) y [#140](https://github.com/jcval94/AI-News-Daily/pull/140) experimento de recuperación. Aprovechar mecanismos existentes sin modificar su productor ni repetir sus experimentos de 26 escenas.

## 5. Encargo para la siguiente IA

1. Leer el guion y sus indicaciones INTRO, B01–B18, CREDITOS (B16 corte sin locución). Cruzar este inventario con cada escena; separar lo que ya existe (incluidas las 13 imágenes privadas de JC para B13, que no forman parte de estos ZIP) y lo que falta. No suponer que el guion pide sólo estos 18 IDs.
2. Priorizar imágenes propias/IA claramente rotuladas, gráficas propias validadas, material contextual auténtico de licencia documentada y B-roll de alta pertinencia. Buscar especialmente video, audio y recursos que expliquen las frases concretas. No hacer una carpeta llena de paisajes genéricos ni inventar hechos en material sintético. No recrear una obra como si fuese original; evitar copias demasiado fieles de obras protegidas y revisar derechos antes de publicación.
3. Por cada candidato: identificar escena/frase, tipo (original exacto, contextual, ilustración IA o referencia), fuente, identidad, autor/titular, licencia/territorio, duración/resolución nativa, entrada/salida vistas, audio escuchado, SHA-256 y alternativa. Separar hallado, descargado, inspeccionado, editable y publicable. Mantener 18 IDs y, por separado, ampliar el mapa del guion; no sumar referencias como archivos. 1080p preferible; video 720p mínimo salvo archivo histórico justificado; márgenes de 2 s si existen. Sin música protegida ni extracción no autorizada; efectos propios o de licencia verificada.
4. Devolver manifiesto incremental (no destruir fuentes anteriores), bitácora reproducible, ZIP privado con material admitido y reporte de faltantes/causas por escena y tipo. Medir originales nuevos y alternativas por separado, cobertura de escenas/segundos, variedad, pruebas visuales y auditivas, no contar duplicados. Mostrar ejemplos más fuertes y los huecos reales. Usar Drive autorizado; no compartir públicamente.
5. No contactar terceros ni gastar, no cambiar ciencia, guion, votos, T19/T20 ni aprobar producción, voz o publicación. No merge. Si el bloqueo exige permiso, explicar y ofrecer alternativa propia. `RESEARCH_APPROVED`, `STORY_APPROVED` y permisos siguen separados. Este documento no abre una tarea científica.

**Evidencia de este PR:** reconciliación manual de los 18 IDs con la lista original y 22 filas de manifiesto; hashes y CRC del archivo original recuperado, cotejo de metadatos de los cuatro archivos en Drive, sin subir medios a Git. Los resultados de búsqueda son históricos, no una nueva ejecución. No se modificó el guion ni sus anclas, cadena o recetas; no hay cambios de ejecución ni dependencias nuevas.
