# La última porción · Decisión de investigación del 28 de diciembre de 2026

[Ver los ocho protocolos algorítmicos](PROTOCOLOS_02.md). JC propuso inferir la presencia y el número de bancos por AGEB y CP con variables locales y de zonas aledañas, incluidas escuelas, población, PEA y zapaterías. Las especificaciones y escenarios son propuestas pendientes de validación.

JC seleccionó siete preguntas de la segunda ronda y propuso una nueva sobre nueve etapas. Se amplía la prueba del donante principal a todos los nodos. Esta selección orienta el trabajo científico. No contiene votos numéricos, autorización de producción ni resultados.

Los números de ronda se preservan abajo. Las referencias LP indican antecedentes parciales del [banco original](../entry_pack/QUESTIONS_MASTER.md), que mantiene sus 13 IDs. Las demás preguntas quedan en reserva.

**Decisión de producto.** Además del video, máximo tres entregables. Atlas por ciudad con resumen ejecutivo integrado, documento de política pública y un espacio opcional condicionado a demostrar utilidad adicional. Antes de programar, contrastar con [Al Rescate](https://bamx.org.mx/al-rescate/), [Pacto por el Campo](https://apps.apple.com/mx/app/pacto-por-el-campo/id6745722021) y [SIGO+](https://logistica.bamx.org.mx/). La existencia de un acceso restringido no permite inferir qué optimizan. Sin prueba de una necesidad desatendida se mantienen dos productos.

## ¿En cuál de los nueve pasos de la cadena alimentaria tendría más efecto intervenir para reducir el hambre?

Nueva pregunta de JC · antecedentes LP-12 y LP-13. Hipótesis rival: la etapa que pierde más kilos puede tener menos margen de intervención o beneficiar menos a los hogares prioritarios.

**Definición provisional del equipo.** La división en nueve es una propuesta para contrastar con operadores. FAO y PNUMA usan perímetros diferentes. Los pasos 7, 8 y 9 pueden ser destinos alternativos. Seguir lotes y registrar la primera pérdida en un solo paso. No sumar porcentajes con distintos denominadores.

| Paso | Alternativa a contrastar | Evidencia por reunir |
|---|---|---|
| 1. Producción previa a cosecha | Prevenir pérdida en campo | Registro de productor y rendimiento comparable. Separar de la pérdida poscosecha |
| 2. Cosecha | Segunda recolección | Peso apto que quedó sin recoger, jornales y destino |
| 3. Selección y empaque | Admitir otros calibres | Rechazo por causa y aceptación posterior |
| 4. Almacenamiento | Ampliar frío | Inventario por lote, energía y merma |
| 5. Procesamiento | Transformar excedentes | Rendimiento comestible, costo y demanda |
| 6. Transporte y mayoreo | Coordinar llegadas y recepción | Manifiestos y rechazos en centrales de abasto |
| 7. Comercio minorista | Prevenir merma o adelantar donación | Ventas, bajas y donaciones por producto |
| 8. Restaurantes y comedores | Cambiar ventanas de entrega | Producción, sobrante apto y recepción |
| 9. Hogares | Evitar pérdidas domésticas | Diarios de compra, descarte y acceso. No tratar residuos domésticos como oferta para donar |

**Fuentes.** [Piloto FAO–INEGI y ENA](https://www.fao.org/sustainable-development-goals-data-portal/resources/news/news-detail/mexico-advances-in-measuring-the-food-loss-index-for-sdg-12.3.1.a/es) para delimitar cultivos y etapas medibles. [PNUMA, Food Waste Index 2024](https://wedocs.unep.org/items/dbe2cd4c-8384-4636-8359-5847f42b9711) para comercio, servicios y hogares. [ENIGH 2024](https://www.inegi.org.mx/programas/enigh/nc/2024/) para definir el desenlace de acceso alimentario. Ninguna fuente por sí sola identifica el efecto local de intervenir.

**Prueba.** Comparar cada alternativa contra operación actual con igual presupuesto anual en MXN constantes, ciudad de destino, producto y horizonte. Identificar procedencia de flujos rurales. Separar prevención, rescate y compra. Primero estimar kilos aptos adicionales recibidos netos de sustitución y costo. Para comparar con prevención doméstica exigir el desenlace común de la pregunta 11. Simular incertidumbre de costos, tasas y capacidad con Monte Carlo, reportar rangos y frecuencia de cambio de ganador. Sin efecto medible sobre hogares, sólo publicar escenarios operativos comparables y dejar abierta la pregunta sobre hambre.

## 03 · ¿Dónde se desperdicia comida a pocos minutos de una comunidad que no alcanza a comer?

Amplía LP-01 y LP-02. [DENUE](https://www.inegi.org.mx/app/mapa/denue/) aporta giro, ubicación y estrato de tamaño. [Rezago social urbano 2020 por AGEB](https://www.coneval.org.mx/Medicion/IRS/Paginas/Rezago_social_AGEB_2020.aspx) permite estratificar zonas. [Comedores CDMX](https://www.datos.cdmx.gob.mx/es/dataset/comedores-cdmx) ofrece puntos candidatos sólo en la capital.

**Prueba.** Comparar coincidencias a 15, 30 y 45 minutos de red contra permutaciones entre zonas de densidad similar. Validar con pesajes y encuesta local. El rival es la concentración urbana. Un comercio no acredita excedente, el rezago no mide hambre y un comedor listado no garantiza capacidad. Mostrar mapas gemelos de potencial y evidencia verificada. Revisar qué cambia al incluir las 23 claves sin geometría del [PR 131](https://github.com/jcval94/DataCollectionMov/pull/131).

## 06 · ¿Cuánta comida se pierde porque quien dona y quien recibe nunca coinciden?

Extiende LP-02 y LP-06. [Ruteo con múltiples depósitos y ventanas horarias, 2023](https://www.sciencedirect.com/science/article/abs/pii/S095741742301309X) aporta restricciones. [412 Food Rescue](https://rosap.ntl.bts.gov/view/dot/56054/dot_56054_DS1.pdf) ofrece un caso operativo externo. [Al Rescate](https://bamx.org.mx/al-rescate/) delimita el canal de alimentos preparados.

**Prueba.** Solicitar hora de oferta, aceptación, recogida, límite operativo autorizado, recepción y causa de rechazo. Repetir días históricos moviendo sólo turnos 30 o 60 minutos, con igual flota y horas de trabajo. Medir kg adicionales aceptados por día y costo de turno. Si el límite real es almacenamiento, la mejora puede desaparecer. Mostrar una línea temporal por lote. Nunca ampliar límites de inocuidad.

## 07 · Con el mismo dinero, ¿conviene más una cámara fría, una camioneta o comprar alimentos?

Amplía LP-05, LP-06 y LP-11. [Modelo de inversión en bancos de alimentos](https://www.sciencedirect.com/science/article/pii/S0925527323001184) orienta la optimización. [SNIIM](https://www.economia-sniim.gob.mx/analisis/Precios.asp) para precios mayoristas de referencia. Pedir cotizaciones locales, nómina, combustible, energía, mantenimiento, vida útil, ocupación y costos de entrega.

**Prueba.** Anualizar capital y operación, comparar las tres opciones contra la práctica actual con igual presupuesto. Reportar costo incremental por kg recibido por grupo alimentario y umbral de utilización que cambia la decisión. La compra también requiere distribución. Probar si el cuello de botella está en recepción. Graficar el punto de cruce con bandas de incertidumbre.

## 08 · ¿Puede el algoritmo rescatar más y dejar atrás a quienes más lo necesitan?

Desarrolla LP-09. [Optimización robusta de distribución equitativa](https://www.sciencedirect.com/science/article/pii/S0377221718301322) y [eficiencia y equidad en distribución de donaciones](https://ideas.repec.org/a/spr/orspec/v44y2022i2d10.1007_s00291-021-00634-z.html) orientan los objetivos. Pedir solicitudes, faltantes y entregas por zona, incluidas solicitudes rechazadas. Contrastar demanda registrada con necesidad independiente.

**Prueba.** Con el mismo inventario comparar práctica actual, máximo volumen y pisos crecientes de cobertura. Trazar frontera entre kg entregados y mínima fracción de demanda atendida por zona. Separar demanda desconocida de cero. Medir si una reasignación mejora ambas métricas antes de afirmar que existe un sacrificio.

## 09 · Si mañana cerrara un nodo, ¿cuál dejaría el hueco más difícil de cubrir?

Extiende LP-07 y LP-08 por indicación de JC. [Choques reales y simulados en sistemas alimentarios](https://www.frontiersin.org/journals/sustainable-food-systems/articles/10.3389/fsufs.2025.1608981/full) y [resiliencia y eficiencia en redes alimentarias](https://iopscience.iop.org/article/10.1088/1748-9326/ac1a9b) son antecedentes metodológicos de otra escala. Se necesita la red dirigida real con origen, destino, fecha, capacidad, carga y sustitutos admisibles.

**Prueba por cada donante, almacén, centro de transferencia y comedor.** Retirar un nodo a la vez durante uno y siete días, mantener la demanda original incluso si cierra un comedor y reoptimizar las rutas restantes. Comparar la pérdida antes y después de reasignar. Importancia operativa = kg atendidos en la red completa menos kg atendidos sin ese nodo. Informar también caída de cobertura por zona y días sin servicio. Contrastar con volumen, intermediación y fallos aleatorios por tipo. Probar cierres dobles para detectar dependencia compartida. Un donante pequeño sin sustituto puede superar a uno grande. Mostrar la red anonimizada y la estabilidad del orden entre semanas. No identificar hogares ni publicar puntos sensibles.

## 10 · Si los supermercados dejaran de desperdiciar, ¿qué pasaría con los comedores que dependen de ellos?

Nueva extensión de LP-07. [Pacto por la Comida](https://pactoporlacomida.org/wp-content/uploads/2025/10/PPLC_infografia_2025.pdf) contextualiza la prevención en México. [Análisis de redistribución minorista](https://www.sciencedirect.com/science/article/abs/pii/S0921344908001092) y [revisión crítica de redistribución](https://iopscience.iop.org/article/10.1088/1748-9326/aeb4c8) ayudan a separar prevención y dependencia.

**Prueba.** Solicitar series semanales de compras, ventas, bajas, donaciones y sustitución por canal. Reducir excedentes en escenarios de 0, 25, 50 y 100%, variando por separado la fracción donada. Medir déficit semanal y costo de reposición frente al escenario actual. Comparar con adaptación mediante otros proveedores. Graficar trayectorias. No asumir que menos merma implica menos donaciones ni recomendar mantener desperdicio.

## 11 · ¿Puede un banco repartir más toneladas sin que las familias pasen menos hambre?

Nueva pregunta de impacto. [Diseño conceptual de ENIGH 2024](https://www.inegi.org.mx/contenidos/programas/enigh/nc/2024/doc/889463924487.pdf#page=63) y [diccionario de microdatos](https://www.inegi.org.mx/contenidos/programas/enigh/nc/2024/microdatos/889463924494.pdf) para seleccionar preguntas y ponderadores. [Evaluación de un programa de despensa](https://pubmed.ncbi.nlm.nih.gov/24139769/) y [ensayo de cupones alimentarios](https://pubmed.ncbi.nlm.nih.gov/37806435/) orientan medición y diseño, sin transferir sus efectos a México.

**Prueba.** Preespecificar como desenlace principal el cambio en puntos porcentuales de hogares con inseguridad alimentaria moderada o severa según instrumento validado y regla documentada. Secundarios: diversidad de dieta y continuidad. Medir línea base y seguimiento con igual periodo de recuerdo. Evaluar una ampliación gradual con grupos comparables y tendencias previas, o aleatorizar su calendario si es ético y viable. Preservar asistencia vigente. Definir potencia, consentimiento, pérdidas de seguimiento e incertidumbre por conglomerado. ENIGH no sustituye un panel de beneficiarios ni permite atribuir impacto por AGEB. Sin comparación defendible informar asociación. Mostrar toneladas y acceso en dos paneles separados.

## Orden y límites de ejecución

1. Definir el desenlace de 11 y validar la taxonomía de nueve pasos. Registrar población, unidad, periodo, rival y criterio de éxito antes de modelar.
2. Auditar fuentes por CDMX, Tapachula, Acapulco, Puebla y Tijuana. Empezar 03 con cobertura verificable. Registrar faltantes por ciudad sin extrapolar directorios de CDMX.
3. Con una red autorizada y desidentificada, reconstruir la práctica actual y reservar semanas completas para prueba. Ejecutar 06, 09, 08, 07 y 10. Comparar por semana y temporada. No sumar beneficios de intervenciones que compiten por los mismos lotes.
4. Integrar escenarios por etapa. Sólo un piloto con seguimiento permite evaluar 11 y revisar la prioridad de inversión por impacto en hogares.

Fuentes candidatas al 28 de diciembre de 2026. Selección bibliográfica por ficha pública, resumen o documentación. No se certifica acceso al texto completo ni descarga de microdatos. Al incorporar datos registrar URL, versión, cobertura, fecha, licencia, huella y transformaciones. Conservar datos sensibles fuera de Git. Los registros operativos y encuestas locales se requieren, no se presuponen disponibles.
