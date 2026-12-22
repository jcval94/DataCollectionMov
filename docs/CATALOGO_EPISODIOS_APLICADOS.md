# Episodios aplicados: negocio y México

Clasificación del **10 de diciembre de 2026** sobre las **79 fichas** del [catálogo de datasets](../catalogs/datasets_reales_mexico.json), en el corte inicial `c3b63aef437c246ec7aa4547f769f25f5f9437e6`, con ampliación histórica del 21 de diciembre de 2026. Las preguntas son propuestas de episodios, **no hallazgos**. La clasificación evalúa el caso que puede contarse, no el país del productor, ni un derecho de uso, ni el estado de ingesta.

## Resumen

| Ruta editorial | Fichas | Con muestra de datos o guardada | Con documento recuperado |
| --- | ---: | ---: | ---: |
| Business Case | 17 | 12 | 0 |
| Ayudar a México | 25 | 3 | 3 |
| Ambos | 16 | 6 | 0 |
| Otro / divulgación | 21 | 9 | 2 |

Hay **33** fichas para negocio y **41** para ayudar a México; comparten 16. Además, hay **10 fuentes candidatas** al final. Se leyeron muestras en **6**; las otras **4** tienen documentación o metadatos, no filas comprobadas. Todavía no se suman a las fichas canónicas.

- **Business Case:** alguien toma una decisión empresarial u operativa y puede evaluar una consecuencia concreta; por ejemplo, reducir devoluciones o mejorar el nivel de servicio. Un caso extranjero puede enseñar el método, pero sus cifras no se trasladan sin más a México.
- **Ayudar a México:** el caso permite entender o atender un resultado de interés público en México, con población, territorio y decisión definidos. Un archivo mundial cuenta solo cuando permite o contempla un recorte mexicano explícito.
- **Ambos:** hay una decisión operativa y un beneficio público identificables. Si entran en tensión, se miden por separado.
- **Otro / divulgación:** conserva valor cultural, científico o metodológico; no se fuerza un negocio o beneficio público donde la fuente no lo justifica.

**[Descargar matriz completa (CSV)](../catalogs/episode_use_cases.csv)**. Incluye preguntas, responsable, indicador propuesto, límite, productor, cobertura, periodo, unidad por fila, frecuencia, formatos, llaves, términos documentados, accesibilidad, última fecha de prueba, enlaces y estado de integración. Los dos campos `business_case` y `ayudar_mexico` permiten filtrar sin perder el traslape.

## Qué produciría primero

1. **Negocio · La venta que regresó.** Con UCI Online Retail, seguir el recorrido de compras repetidas y devoluciones por cohorte. La decisión es elegir qué señales revisar en retención y devoluciones, no calcular margen inexistente ni atribuir un cambio a una campaña. Caso extranjero, con muestra histórica registrada.
2. **México · El mapa que confunde especies con gente mirando.** Con GBIF, contrastar el mapa de registros mexicanos con una medida declarada de esfuerzo de observación. La decisión es dónde mejorar el monitoreo; no se afirma que haya menos especies ni se muestran coordenadas sensibles.
3. **Ambos · ¿Dónde se acaba la bici cuando más se necesita?** Combinar historiales ECOBICI de viajes con capturas GBFS de disponibilidad por estación y franja. Probar una propuesta de redistribución con una medida operativa (% de capturas válidas sin bici o anclaje) y otra de servicio (diferencias de disponibilidad entre zonas/horas). Viajes hechos no equivalen a demanda insatisfecha; capturas aisladas no miden minutos.
4. **Ambos · ¿Dónde abrir un negocio que cubra un vacío?** DENUE + población por AGEB como punto de partida para priorizar visitas de campo de una decisión de localización. Un establecimiento listado no prueba ventas, capacidad ni horarios. El cruce debe respetar corte y geometrías.

## Todas las fichas

### Business Case (17)

| Fuente | Pregunta de episodio | Evidencia de acceso histórica |
| --- | --- | --- |
| [Inspecciones de restaurantes de Nueva York](../source_tests/README.md#nyc-restaurantes) | ¿Qué hallazgos conviene revisar primero antes de una inspección? | Muestra de datos |
| [Aeropuertos, aerolíneas, aviones y rutas históricas](../source_tests/README.md#openflights-red-aerea) | ¿Qué aeropuerto sirve mejor como respaldo si una conexión clave falla? | Muestra de datos |
| [Puntualidad, cancelaciones y demoras aéreas](../source_tests/README.md#bts-puntualidad-vuelos) | ¿Qué trayectos y franjas merecen un colchón de conexión mayor? | Documentación |
| [Catálogo público de apps de Apple](../source_tests/README.md#apple-apps) | ¿Qué espacios de producto están competidos en la tienda que atiende México? | Muestra de datos |
| [Reseñas públicas de apps por tienda](../source_tests/README.md#apple-resenas-apps) | ¿Qué quejas justifican priorizar un arreglo de producto? | Muestra de datos |
| [Eventos, artistas y lugares de conciertos](../source_tests/README.md#musicbrainz-conciertos) | ¿Qué secuencia de lugares sería viable para una gira similar? | Documentación |
| [Repertorios y orden de canciones en conciertos](../source_tests/README.md#setlist-conciertos) | ¿Qué decisiones de repertorio son repetibles entre fechas de una gira? | Documentación |
| [GSM8K: problemas matemáticos con soluciones](../source_tests/README.md#gsm8k-examenes) | ¿En qué tipo de problema se equivoca un tutor de IA que queremos lanzar? | Muestra de datos |
| [Ventas inmobiliarias registradas en Connecticut](../source_tests/README.md#ct-ventas-inmuebles) | ¿Dónde mejora una valuación al comparar ventas recientes de casas similares? | Muestra de datos |
| [Movimiento humano y secuencias de baile CMU MoCap](../source_tests/README.md#cmu-movimiento-baile) | ¿Qué movimientos puede reconocer un prototipo sin confundir persona con gesto? | Error HTTP |
| [AIST++: baile, música y movimiento 3D](../source_tests/README.md#aist-dance) | ¿Cuándo una herramienta de edición sincroniza mal un género con la música? | Documentación |
| [Online Retail: facturas y líneas de pedido reales](../source_tests/README.md#uci-retail) | ¿Cuándo una tienda debería recuperar clientes o revisar devoluciones? | Muestra de datos |
| [Etiquetas y documentación farmacéutica pública](../source_tests/README.md#openfda-etiquetas) | ¿Qué cambios de etiquetado merece revisar un equipo de control documental? | Muestra de datos |
| [Fútbol soccer: partidos, eventos y xG de StatsBomb Open Data](../source_tests/README.md#statsbomb-futbol) | ¿Qué señales usan equipos para evaluar una táctica más allá del marcador? | Muestra de datos |
| [Básquetbol: historia NBA/ABA y pronósticos Elo](../source_tests/README.md#nba-elo) | ¿Un pronóstico sencillo ayuda a anticipar qué partido ajustar en cobertura o análisis? | Muestra de datos |
| [Fórmula 1: carreras, clasificación y resultados vía Jolpica](../source_tests/README.md#jolpica-f1) | ¿En qué pistas pesa más salir adelante para una decisión de carrera? | Muestra de datos |
| [Videojuegos: partidas competitivas de Dota 2 en OpenDota](../source_tests/README.md#opendota-partidas) | ¿Qué decisiones del draft merecen entrenarse antes del próximo torneo? | Muestra de datos |

### Ayudar a México (25)

| Fuente | Pregunta de episodio | Evidencia de acceso histórica |
| --- | --- | --- |
| [GSE 235: lista oficial de premios](../source_tests/README.md#rifa-235-premios) | ¿Quién ganó según la lista oficial y qué no dice sobre el destino del dinero? | Error HTTP |
| [GSE 235: balance y beneficiarios publicados](../source_tests/README.md#rifa-235-reportes) | ¿Qué se anunció para los beneficiarios y qué quedó sin comprobante público? | Bloqueado |
| [GSE 235: auditoría de gestión financiera](../source_tests/README.md#rifa-235-asf) | ¿Cuánto dinero siguió cada ruta del sorteo? | Documento |
| [Marco Geoestadístico y equivalencias](../source_tests/README.md#inegi-marco-geoestadistico) | ¿Cuánto cambia el mapa de carencias si los límites cambian entre años? | Documentación |
| [Características del entorno urbano 2020](../source_tests/README.md#inegi-entorno-urbano-2020) | ¿Dónde se rompe un trayecto peatonal por falta de banquetas o rampas? | Documentación |
| [Presupuesto de Egresos de la Federación aprobado](../source_tests/README.md#shcp-pef) | ¿Qué prometía financiar el presupuesto y qué no puede decir todavía? | Bloqueado |
| [Cuenta Pública: gasto al cierre](../source_tests/README.md#shcp-cuenta-publica) | ¿Qué programas cerraron el año lejos de lo aprobado? | Error HTTP |
| [SRFT: ejercicio y destino del gasto federalizado](../source_tests/README.md#shcp-srft) | ¿Llegan los proyectos financiados a las zonas con mayor necesidad? | Error HTTP |
| [Catálogo de Centros de Trabajo](../source_tests/README.md#sep-cct) | ¿Qué localidades quedaron lejos del plantel público más cercano? | Documentación |
| [Formato 911: alumnado, docentes y escuelas](../source_tests/README.md#sep-formato-911) | ¿Dónde crece la matrícula más rápido que la disponibilidad de docentes? | Bloqueado |
| [ESRU–EMOVI 2023](../source_tests/README.md#ceey-emovi-2023) | ¿En qué regiones pesa más el origen familiar en las oportunidades? | Documentación |
| [ESRU–EMOVI 2017](../source_tests/README.md#ceey-emovi-2017) | ¿Qué diferencias de movilidad social son comparables con 2023? | Documentación |
| [Módulo de Movilidad Social Intergeneracional 2016](../source_tests/README.md#inegi-mmsi-2016) | ¿Cómo se asocia la educación de origen con el destino laboral? | Documentación |
| [Pobreza municipal 2010–2020](../source_tests/README.md#coneval-pobreza-municipal) | ¿Qué municipios concentran más población en pobreza y cómo cambia el orden si usamos tasa? | Documentación |
| [Índices de marginación 2020](../source_tests/README.md#conapo-marginacion-2020) | ¿Qué brechas dominan en regiones con el mismo grado de marginación? | Bloqueado |
| [CLUES: establecimientos de salud](../source_tests/README.md#salud-clues) | ¿Qué comunidades quedan más lejos de la unidad de salud pertinente? | Error HTTP |
| [Carpetas de investigación FGJ CDMX](../source_tests/README.md#cdmx-fgj-carpetas) | ¿Cómo cambia el mapa al comparar carpetas con población expuesta? | Error HTTP |
| [ATUS: accidentes de tránsito urbanos y suburbanos](../source_tests/README.md#inegi-atus) | ¿Qué cruces urbanos priorizar para investigar seguridad vial? | Documentación |
| [DOF/SIDOF: publicaciones y reformas para explicar Git](../source_tests/README.md#dof-publicaciones) | ¿Qué cambió en el texto de una reforma y cuándo empezó a aplicar? | Documento |
| [Terremotos del último día y sus revisiones](../source_tests/README.md#usgs-sismos) | ¿Qué cambia en la primera estimación de un sismo detectado cerca de México? | Muestra de datos |
| [Dónde se ha observado vida: especies y sesgo de muestreo](../source_tests/README.md#gbif-biodiversidad) | ¿Qué regiones parecen tener menos especies solo porque reciben menos observadores? | Muestra de datos |
| [Cantos de aves, murciélagos e insectos](../source_tests/README.md#xeno-canto-audio) | ¿Qué cantos ayudarían a reconocer aves locales sin tomar grabaciones como censo? | Muestra de datos |
| [Colecciones universitarias abiertas UNAM](../source_tests/README.md#unam-colecciones) | ¿Qué regiones o seres vivos aparecen menos en el patrimonio digital universitario? | Error HTTP |
| [Agenda Estadística y numeralia UNAM](../source_tests/README.md#unam-agenda-estadistica) | ¿En qué planteles cambió más la disponibilidad de lugares o servicios? | Documentación |
| [Guías públicas de exámenes extraordinarios CCH](../source_tests/README.md#unam-guias-examenes) | ¿Qué habilidades debería priorizar una guía gratuita de estudio para CCH? | Documento |

### Ambos (16)

| Fuente | Pregunta de episodio | Evidencia de acceso histórica |
| --- | --- | --- |
| [API del Banco de Indicadores](../source_tests/README.md#inegi-indicadores-api) | ¿Qué regiones tienen empleo al alza pero no el mismo acceso a servicios? | Documentación |
| [DENUE: establecimientos y actividad económica](../source_tests/README.md#inegi-denue) | ¿En qué colonias abriría un negocio que también cubra un vacío de servicios? | Muestra guardada |
| [Censo 2020: indicadores por AGEB y manzana urbana](../source_tests/README.md#inegi-censo-2020-ageb) | ¿Dónde faltan servicios cerca de hogares con barreras de acceso? | Documentación |
| [ENIGH 2024: ingresos y gastos del hogar](../source_tests/README.md#inegi-enigh-2024) | ¿Qué gasto pesa más en los hogares y qué producto o apoyo podría aliviarlo? | Documentación |
| [ENOE: empleo, ingresos laborales e informalidad](../source_tests/README.md#inegi-enoe) | ¿Dónde ayuda una oferta de empleo formal con horarios o capacitación distintos? | Documentación |
| [Encuesta Origen Destino ZMVM 2017](../source_tests/README.md#inegi-eod-zmvm-2017) | ¿Qué viajes largos podrían mejorar con una conexión o servicio distinto? | Documentación |
| [Catálogo Nacional de Códigos Postales](../source_tests/README.md#sepomex-codigos-postales) | ¿Qué entregas o trámites fallan al tratar un CP como una colonia? | Documentación |
| [Códigos postales CDMX: capa geográfica](../source_tests/README.md#cdmx-codigos-postales-poligonos) | ¿Qué zonas quedarían fuera si se delimitara un servicio solo con CP? | Error HTTP |
| [Anuario Estadístico de Educación Superior](../source_tests/README.md#anuies-anuario) | ¿En qué regiones hay formación alineada con un campo laboral pero poca oferta? | Documentación |
| [Metrobús: GTFS estático y tiempo real](../source_tests/README.md#metrobus-gtfs) | ¿En qué tramos y horarios ayudaría ajustar la frecuencia? | Muestra guardada |
| [ECOBICI: viajes históricos](../source_tests/README.md#ecobici-viajes) | ¿Qué trayectos justifican reforzar un corredor o mover bicicletas? | Muestra de datos |
| [ECOBICI: catálogo y disponibilidad GBFS](../source_tests/README.md#ecobici-gbfs) | ¿Qué estaciones pasan más tiempo sin bici o sin anclaje y cuándo reabastecerlas? | Muestra de datos |
| [El clima escrito por estaciones meteorológicas](../source_tests/README.md#noaa-ghcn) | ¿Qué zonas mexicanas requieren más respaldo frente a días de calor? | Metadatos |
| [Alimentos: ingredientes, nutrientes y fotos de etiquetas](../source_tests/README.md#openfoodfacts-alimentos) | ¿Dónde faltan opciones de menor azúcar o etiquetas completas en productos mexicanos? | Muestra de datos |
| [Alojamiento turístico: Inside Airbnb CDMX](../source_tests/README.md#insideairbnb-cdmx) | ¿Qué zonas crecen como mercado de estancias y cuáles merecen revisar presión habitacional? | Muestra de datos |
| [OpenStreetMap / Overpass: lugares y mapas vivos](../source_tests/README.md#osm-mapas-restaurantes) | ¿Dónde abrir un restaurante o servicio de barrio sin confundir ausencia del mapa con ausencia real? | Error HTTP |

### Otro / divulgación (21)

| Fuente | Pregunta de episodio | Evidencia de acceso histórica |
| --- | --- | --- |
| [Planetas fuera del Sistema Solar](../source_tests/README.md#nasa-exoplanetas) | ¿Qué mundos parecen comunes solo porque es más fácil detectarlos? | Muestra de datos |
| [Colisiones de agujeros negros y ondas gravitacionales](../source_tests/README.md#gwosc-ondas-gravitacionales) | ¿Qué nos dejan oír los detectores y qué colisiones pasan inadvertidas? | Error HTTP |
| [Arte, objetos e imágenes del Metropolitan Museum](../source_tests/README.md#met-arte) | ¿Qué cuenta la colección sobre el gusto del museo y qué deja fuera? | Muestra de datos |
| [Periódicos antiguos: portadas, OCR y metadatos](../source_tests/README.md#loc-prensa-historica) | ¿Cómo cambió el vocabulario de una noticia entre periódicos de su época? | Metadatos |
| [Don Quijote como corpus de lenguaje](../source_tests/README.md#gutenberg-quijote) | ¿Quién cambia de voz conforme avanza el Quijote? | Documento |
| [Relatos de avistamientos de ovnis/UAP](../source_tests/README.md#nuforc-ovnis) | ¿Qué parte de un pico de reportes puede ser un cambio de atención pública? | Documentación |
| [El mundo contado por noticias: eventos y menciones](../source_tests/README.md#gdelt-noticias) | ¿Cuándo el volumen de titulares distorsiona el mapa de lo ocurrido? | Metadatos |
| [Bólidos: entradas atmosféricas detectadas por sensores](../source_tests/README.md#nasa-bolidos) | ¿Qué podría esconder un mapa de bólidos donde no todos los sensores ven igual? | Muestra de datos |
| [Inspecciones de ratas por predio en Nueva York](../source_tests/README.md#nyc-ratas) | ¿El mapa mide ratas o intensidad de inspección? | Muestra de datos |
| [Correspondencia general de Napoleón](../source_tests/README.md#napoleonica-cartas) | ¿A quién cambia de escribir Napoleón cuando cambia la crisis? | Documentación |
| [Gallica: libros históricos sobre Napoleón y su correspondencia](../source_tests/README.md#gallica-napoleon) | ¿Qué episodios de Napoleón reescribieron ediciones distintas? | Bloqueado |
| [Diario de Samuel Pepys: vida cotidiana, enfermedad y ciudad](../source_tests/README.md#pepys-diarios) | ¿Qué cambia en la rutina que cuenta Pepys cuando cambia la vida de Londres? | Documento |
| [Mapas históricos digitalizados](../source_tests/README.md#loc-mapas-historicos) | ¿Qué revela comparar un mapa antiguo con lo que realmente se construyó? | Metadatos |
| [Obras, textos e imágenes del Art Institute of Chicago](../source_tests/README.md#artic-pintura) | ¿Qué cambia al comparar cómo se describe una pintura con lo que se ve en ella? | Bloqueado |
| [DraCor: teatro, personajes y redes de diálogo](../source_tests/README.md#dracor-teatro) | ¿Quién parece mandar en una obra si seguimos quién le habla a quién? | Muestra de datos |
| [Libros, archivos e ilustraciones de medicina histórica](../source_tests/README.md#wellcome-medicina-antigua) | ¿Qué suponía un médico sobre el sueño antes de poder medirlo con instrumentos? | Metadatos |
| [Elementos que aparecen en los cuadros de Bob Ross](../source_tests/README.md#bob-ross-elementos) | ¿Qué paisajes parecen iguales hasta que miramos las excepciones de cerca? | Muestra de datos |
| [Cuadros, paletas y episodios de Bob Ross](../source_tests/README.md#bob-ross-paletas) | ¿Los colores declarados cambian la lectura de paisajes que parecían iguales? | Muestra de datos |
| [Ajedrez: grandes maestros, campeonatos y aperturas en PGN](../source_tests/README.md#pgnmentor-ajedrez) | ¿Qué apertura cambia de sentido cuando el rival responde distinto? | Muestra de datos |
| [Scrabble: partidas anotadas y turnos en GCG](../source_tests/README.md#cross-tables-scrabble) | ¿Cuándo sacrificar puntos abre una jugada mejor en el turno siguiente? | Muestra de datos |
| [Corpus documental de la Independencia de México (1810–1821)](../source_tests/README.md#mexico-independencia-documentos-1810-1821) | ¿Qué cambió en la idea de soberanía y en la forma de gobierno desde Rayón hasta el Plan de Iguala? | Fuentes indexadas, error de red al recuperar originales |

## Fuentes nuevas para ampliar la cartera

10 candidatas no integradas; **[expediente estructurado con enlaces y verificación](../catalogs/episode_source_candidates.json)**. Muestra abierta, documentación y bloqueo son estados distintos. No se activaron ingestas, pagos, autenticación ni tareas programadas de recolección.

| Candidata | Ruta | Pregunta de episodio | Capa verificada |
| --- | --- | --- | --- |
| DGSIAP: cierre agrícola municipal | Ambos | ¿Qué cultivo deja al agricultor con pocas alternativas si cae el rendimiento? | Muestra CSV leída |
| CONAGUA: sequía y vulnerabilidad municipal | Ayudar a México | ¿Dónde coinciden sequía y vulnerabilidad sin que el mapa de intensidad por sí solo lo muestre? | Ficha/API; recurso HTTP 403 |
| SNIIM: precios al mayoreo en centrales de abasto | Ambos | ¿Cuándo conviene cambiar de central para abastecer un ingrediente, incluso pagando el traslado? | Muestra en tabla web |
| INEGI: Censos Económicos 2024 | Ambos | ¿Hay municipios con muchos comercios pero poco valor agregado por persona ocupada? | Documento; tabulados sin muestra |
| IMSS: puestos registrados y asegurados sin empleo asociado | Ambos | ¿El crecimiento de puestos formales de un municipio se reparte entre sectores o depende de uno? | Muestra CSV leída |
| SEMOVI/STC: afluencia diaria del Metro CDMX | Ayudar a México | ¿Qué estaciones cambiaron de patrón tras un cierre y mantuvieron el cambio al reabrir? | Muestra CSV leída |
| SABG: contratos y expedientes históricos de CompraNet | Ambos | ¿Dónde se concentra la compra de una categoría entre pocas empresas? | Ficha/API; recurso HTTP 403 |
| CONDUSEF: índice de reclamaciones bancarias | Ambos | ¿Cambian las prioridades de atención cuando comparamos índices y no solo números de quejas? | Ficha/API; recurso HTTP 403 |
| UCI: intención de compra en sesiones de e-commerce | Business Case | ¿A quién le mostrarías ayuda relevante sin llenar la tienda de ventanas emergentes? | Muestra CSV leída |
| UCI: campañas telefónicas para depósito a plazo | Business Case | ¿Qué cambia si el modelo solo ve lo que sabes antes de hacer la llamada? | Muestra CSV en ZIP |

**Arranque con fuentes nuevas:** afluencia diaria del Metro para México, compras web de UCI para negocio y precios mayoristas del SNIIM para ambos. Con SNIIM, comparar la misma calidad, origen y presentación y descontar el flete: una cotización barata todavía puede ser la compra más cara.

## Fuentes operativas del repositorio

El [índice de tablas operativas](README_LECTURA_TABLAS.md) no es un segundo catálogo de episodios. Metrobús, ECOBICI y DENUE ya aparecen como familias dentro de las 79 fichas: sus tablas son insumos o transformaciones, no casos adicionales. TomTom y Google Routes quedan como **insumos complementarios**, fuera del conteo, sujetos a condiciones, cuotas y permisos del proveedor. La clasificación de episodios no requiere lanzar sus flujos.

## Cómo mantenerlo

1. Usar `id` como unión con el [catálogo canónico](../catalogs/datasets_reales_mexico.json) y las [pruebas de acceso](../source_tests/results.json). No usar título como llave.
2. Revisar estados y fecha antes de producir. Las pruebas históricas no certifican disponibilidad actual ni cobertura total. Los términos citados no sustituyen revisar permisos de publicación, en especial medios, información sensible o productos de terceros.
3. Mantener candidatas separadas hasta comprobar acceso, grano, diccionario, cobertura y condiciones; registrar la capa probada, no promover una ficha/portal a muestra.
4. Antes de escribir un episodio, elegir una decisión, una medida y una limitación; luego aplicar la receta de historia, apuesta y giro. Una ficha puede sostener varios episodios, pero eso no multiplica las fuentes.
