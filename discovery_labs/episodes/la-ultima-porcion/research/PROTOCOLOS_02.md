# La última porción · Ocho protocolos algorítmicos

Diseño previo a los experimentos · 28 de diciembre de 2026. CDMX, Tapachula, Acapulco, Puebla y Tijuana. Los valores de prueba son supuestos. No se han estimado resultados locales.

[Selección y fuentes](DECISION_01_FUENTES.md) · [Guía pública](https://la-ultima-porcion-jc.jcval94.chatgpt.site/#preguntas)

## ¿En qué paso ayuda más el siguiente millón de pesos?

**Balance de lotes y simulación Monte Carlo**

**Unidad y datos**

Seguir producto, lote, semana, ciudad de destino y primera causa de pérdida. Separar producción, cosecha, selección, almacenamiento, procesamiento, transporte y mayoreo, comercio, restaurantes y hogares. Son nueve categorías provisionales. Un lote puede ir del mayoreo al restaurante sin pasar por una tienda.

**Cálculo**

Construir un balance de masa por etapa. Lo recibido se reparte entre salida, cambio de inventario y pérdidas. Para cada intervención estimar cuánto cambia la fracción apta recuperada, descontar lo ya aprovechado y hacer avanzar el volumen adicional por la red con límites de transporte y recepción. Modelar prevención en hogares como consumo preservado, nunca como donación.

**Prueba y comparación**

Comparar operación actual y nueve alternativas con el mismo millón de MXN anual ilustrativo. Remuestrear semanas completas por estación preservando oferta y capacidad juntas. Usar 1,000 réplicas iniciales y duplicarlas hasta comprobar estabilidad. Sin observaciones, barrer rangos explícitos sin asignar probabilidades.

**Resultado y límites**

Mostrar kilos incrementales por grupo alimentario, costo, percentiles 5–95 y frecuencia con que cambia el primer lugar. Comparar contra invertir donde más toneladas se pierden. Para ordenar las nueve por hambre se requiere el efecto en hogares de la última investigación. Si falta, dejar esa clasificación abierta.

[Piloto FAO–INEGI y ENA](https://www.fao.org/sustainable-development-goals-data-portal/resources/news/news-detail/mexico-advances-in-measuring-the-food-loss-index-for-sdg-12.3.1.a/es) · [PNUMA, Food Waste Index 2024](https://wedocs.unep.org/items/dbe2cd4c-8384-4636-8359-5847f42b9711) · [ENIGH 2024](https://www.inegi.org.mx/programas/enigh/nc/2024/)

## ¿Dónde esperaríamos encontrar un banco de alimentos y qué pasa si no está?

**Dos modelos supervisados, uno por AGEB y otro por código postal**

**Unidad y datos**

Una fila por zona y fecha de corte. Objetivo Y = número de sedes operativas de bancos verificadas dentro de la zona. Distinguir bancos, puntos de entrega, bodegas y comedores. Deduplicar domicilios y contrastar directorios con operadores. Un padrón incompleto produce etiquetas desconocidas, no ceros. Ampliar el entrenamiento a ciudades comparables de México si hay pocos positivos.

**Cálculo**

Cruzar por coordenadas con cada geografía por separado. Para CP exigir polígonos documentados o direcciones verificadas y correspondencia poblacional por manzana. Nunca asignar una AGEB entera por su centroide si cruza varios CP. Construir población, PEA, superficie, densidad, escuelas, zapaterías, mercados, restaurantes, comercios y acceso vial. Agregar totales locales, tasas por 10 mil habitantes y vecinos que comparten borde o quedan a 15 y 30 minutos de viaje, excluyendo la propia zona de los anillos. Separar ausencia de dato de ausencia de actividad.

**Prueba y comparación**

Comparar Poisson regularizado con población y superficie contra Poisson con todas las variables y binomial negativa si hay sobredispersión. Si hay suficientes zonas con varias sedes, probar un modelo en dos pasos. Primero logística para P(Y>0), después conteo truncado en cero para E(Y|Y>0). Multiplicar ambos para obtener el conteo esperado. Si casi todos los positivos son uno, priorizar presencia y publicar el límite del conteo. Sin suficientes ciudades con casos, suspender el ajuste y mapear accesibilidad.

**Resultado y límites**

Dejar fuera una ciudad completa por turno y usar bloques espaciales internos con separación para elegir parámetros. Excluir identificadores, actividad del propio banco y variables posteriores. Medir desviación de Poisson, error absoluto, calibración y área bajo precisión–recobrado para presencia. Repetir sin aledaños y sin giros como zapaterías para medir su aporte. Comparar CP y AGEB sobre una base común agregada, sin sumar ambas predicciones.

**Del mapa a la decisión**

La segunda prueba responde la pregunta original. Pesar excedentes aptos por establecimiento y contrastar su cercanía a hogares con carencia medida frente a permutaciones entre zonas de densidad similar. Cruzar el conteo esperado menos el observado con tiempo real a puntos de atención, capacidad libre y demanda no atendida. Simular una sede adicional frente a ampliar una existente o cambiar una ruta. Una diferencia positiva sólo indica dónde revisar el padrón. Recomendar inversión exige mejora de cobertura frente a esas alternativas.

[DENUE](https://www.inegi.org.mx/app/mapa/denue/) · [Rezago social urbano 2020 por AGEB](https://www.coneval.org.mx/Medicion/IRS/Paginas/Rezago_social_AGEB_2020.aspx) · [Comedores CDMX](https://www.datos.cdmx.gob.mx/es/dataset/comedores-cdmx) · [PR 131](https://github.com/jcval94/DataCollectionMov/pull/131) · [Censo INEGI 2020](https://www.inegi.org.mx/programas/ccpv/2020/) · [Catálogo postal, no polígonos](https://www.correosdemexico.gob.mx/SSLServicios/ConsultaCP/CodigoPostal_Exportar.aspx) · [Red BAMX, punto de partida](https://bamx.org.mx/)

## ¿Cuántos kilos se pierden porque el comedor cierra demasiado pronto?

**Ruteo con ventanas horarias y simulación de eventos discretos**

**Unidad y datos**

Por oferta registrar hora disponible, kilos aptos, vencimiento operativo autorizado, recogida, cola, viaje, descarga, turno, capacidad y rechazo. Incorporar ofertas fallidas, no sólo viajes realizados.

**Cálculo**

Asignar vehículo y secuencia de paradas con programación por restricciones. Respetar recogida antes de entrega, límites de carga, turnos y recepción. Maximizar kilos aceptados y después minimizar minutos. Reproducir las rutas observadas antes de optimizar.

**Prueba y comparación**

Para los mismos días comparar ruta real, ruta optimizada con horario actual y ruta optimizada desplazando aperturas 30 o 60 minutos con igual jornada. Simular llegadas, colas y tráfico con tiempos históricos por franja. No modificar límites de inocuidad.

**Resultado y límites**

Atribuir al horario sólo la diferencia entre las dos rutas optimizadas. Reportar kg extra al día, costo por kg y rechazos por causa en semanas reservadas. Si falta espacio, ampliar horario podría aportar cero.

[Ruteo con múltiples depósitos y ventanas horarias, 2023](https://www.sciencedirect.com/science/article/abs/pii/S095741742301309X) · [412 Food Rescue](https://rosap.ntl.bts.gov/view/dot/56054/dot_56054_DS1.pdf) · [Al Rescate](https://bamx.org.mx/al-rescate/)

## ¿Qué compra más ayuda, una cámara fría, una camioneta o alimentos?

**Programación entera mixta en dos etapas**

**Unidad y datos**

Medir capacidad ocupada, vida útil, costos de compra, personal, energía, mantenimiento, merma y entrega por producto. Fijar presupuesto y horizonte comunes.

**Cálculo**

Primero decidir cuántos equipos adquirir o cuánto reservar para compras. Después, para cada semana posible, asignar inventario y transporte a la demanda. Minimizar faltante ponderado por grupo alimentario sujeto al presupuesto. Cobrar distribución también a la compra directa.

**Prueba y comparación**

Comparar las tres inversiones puras, una combinación y la situación actual en las mismas semanas. Variar utilización, mantenimiento, precios y demanda conjuntamente. Incluir semanas de baja oferta y averías. Reservar periodos fuera del ajuste.

**Resultado y límites**

Entregar costo por kg incremental recibido, faltante en las peores semanas y umbral de utilización donde cambia la elección. Si el incremento es cero o negativo, reportarlo sin dividir. No inferir nutrición de los kilos.

[Modelo de inversión en bancos de alimentos](https://www.sciencedirect.com/science/article/pii/S0925527323001184) · [SNIIM](https://www.economia-sniim.gob.mx/analisis/Precios.asp)

## ¿Quién queda atrás cuando se intenta entregar el máximo posible?

**Flujo en red con restricciones de equidad**

**Unidad y datos**

Por zona y semana registrar necesidad estimada independientemente, solicitudes aceptadas y rechazadas, entregas, rutas y capacidad. Una zona sin solicitudes observadas podría carecer de acceso.

**Cálculo**

Definir cobertura como demanda atendida dividida por demanda positiva del mismo grupo alimentario, limitada al 100%. Maximizar entregas primero sin piso y luego exigiendo cobertura mínima por zona. Si es imposible, calcular el mayor piso factible. Separar demanda desconocida y demanda nula.

**Prueba y comparación**

Probar pisos de 0 a 100% en pasos de cinco puntos con el mismo inventario. Repetir bajo distintos supuestos de demanda no registrada. Comparar con la distribución observada y con el máximo volumen sin garantía.

**Resultado y límites**

Dibujar la frontera entre kilos recibidos y cobertura de la zona peor atendida. Mostrar barrios que pierden, población afectada y costo marginal de elevar el piso. Si ambas métricas mejoran frente a la práctica actual, documentar ese margen antes de hablar de sacrificios.

[Optimización robusta de distribución equitativa](https://www.sciencedirect.com/science/article/pii/S0377221718301322) · [eficiencia y equidad en distribución de donaciones](https://ideas.repec.org/a/spr/orspec/v44y2022i2d10.1007_s00291-021-00634-z.html)

## ¿Qué nodo deja el hueco más difícil de cubrir?

**Retirada de cada nodo y reoptimización de flujos**

**Unidad y datos**

Construir por día una red dirigida de donantes, almacenes, centros de transferencia y comedores. Incluir destinos de demanda independientes de los comedores, rutas alternativas viables, costos, ventanas y capacidades.

**Cálculo**

Resolver la red completa. Retirar cada nodo por separado durante uno y siete días. Medir primero el flujo interrumpido sin cambios de ruta y después resolver de nuevo con las alternativas disponibles. Mantener la demanda original aunque cierre el comedor. Importancia = entregas óptimas completas menos entregas óptimas tras el cierre.

**Prueba y comparación**

Contrastar el orden obtenido contra volumen, intermediación y cierres aleatorios del mismo tipo. Probar pares de nodos con rutas compartidas. El exceso de pérdida conjunta sobre la suma de pérdidas individuales identifica dependencias ocultas. Repetir por semana.

**Resultado y límites**

Mostrar kg irrecuperables, caída de cobertura por zona, duración del déficit y estabilidad del orden. Comparar el mayor donante con el nodo menos sustituible. Publicar sólo resultados agregados, sin ubicaciones operativas sensibles.

[Choques reales y simulados en sistemas alimentarios](https://www.frontiersin.org/journals/sustainable-food-systems/articles/10.3389/fsufs.2025.1608981/full) · [resiliencia y eficiencia en redes alimentarias](https://iopscience.iop.org/article/10.1088/1748-9326/ac1a9b)

## ¿Qué pasaría con los comedores si los supermercados dejaran de desperdiciar?

**Modelo de inventario semanal y escenarios de sustitución**

**Unidad y datos**

Por tienda y producto separar compras, ventas, rebajas, donación, descarte y existencias. Rastrear qué comedor recibe cada flujo. Distinguir excedente disponible de residuo final.

**Cálculo**

Estimar con registros históricos la fracción donada del excedente apto por canal. Actualizar inventario cada semana y reasignar el faltante a proveedores alternativos con capacidad libre. Comparar con demanda original sin contar dos veces el mismo lote.

**Prueba y comparación**

Cruzar reducciones de excedente de 0, 25, 50 y 100% con tres respuestas posibles: misma fracción donada, mayor captación y sustitución mediante compra. Añadir un caso donde baja el descarte sin reducir donaciones. Son pruebas de estrés, no pronósticos.

**Resultado y límites**

Calcular semanas bajo el nivel de servicio, faltante acumulado y costo de sustitución. Validar reproduciendo semanas anteriores. Sin series reales comunicar sólo umbrales de dependencia y nunca recomendar mantener desperdicio.

[Pacto por la Comida](https://pactoporlacomida.org/wp-content/uploads/2025/10/PPLC_infografia_2025.pdf) · [Análisis de redistribución minorista](https://www.sciencedirect.com/science/article/abs/pii/S0921344908001092) · [revisión crítica de redistribución](https://iopscience.iop.org/article/10.1088/1748-9326/aeb4c8)

## ¿Podemos repartir más toneladas sin reducir el hambre?

**Evaluación de impacto por despliegue gradual**

**Unidad y datos**

Definir hogares elegibles antes de iniciar. Medir inseguridad alimentaria moderada o severa con instrumento validado en México, misma regla y periodo de recuerdo. Registrar dieta, frecuencia, entregas, asistencia previa y pérdidas de seguimiento con consentimiento.

**Cálculo**

Si es ético y viable, sortear entre zonas elegibles el orden de ampliación sin retirar ayuda vigente. Estimar el efecto por asignación original. Si el calendario ya existe, comparar cambios por cohorte contra zonas aún sin ampliación mediante diferencias en diferencias. Revisar tendencias previas, cambios simultáneos y contagio entre zonas.

**Prueba y comparación**

Antes del piloto simular potencia variando número de zonas, hogares por zona, correlación dentro de zona y abandono. Estimar el efecto mínimo detectable. No simular el impacto para presentarlo como evidencia. Usar pruebas placebo con fechas previas.

**Resultado y límites**

Reportar diferencia en puntos porcentuales con intervalo del 95% ajustado por zona, junto al volumen entregado. Distinguir ausencia de precisión de ausencia de efecto. Sin comparación creíble, limitarse a asociaciones. ENIGH orienta la medición y no sustituye el seguimiento local.

[Diseño conceptual de ENIGH 2024](https://www.inegi.org.mx/contenidos/programas/enigh/nc/2024/doc/889463924487.pdf#page=63) · [diccionario de microdatos](https://www.inegi.org.mx/contenidos/programas/enigh/nc/2024/microdatos/889463924494.pdf) · [Evaluación de un programa de despensa](https://pubmed.ncbi.nlm.nih.gov/24139769/) · [ensayo de cupones alimentarios](https://pubmed.ncbi.nlm.nih.gov/37806435/)

## Reglas para ejecutar

1. Registrar fecha de corte, geografía, licencias, faltantes, semilla y versión de datos. Conservar los 13 IDs originales. Seleccionar los umbrales con operadores antes de abrir la evaluación.
2. Separar por ciudad o tiempo antes de preparar variables. Ajustar transformaciones sólo en entrenamiento. Validar que el simulador reproduzca primero la operación real y conserve masa, capacidad y demanda. Reportar errores por ciudad y periodos no cubiertos.
3. Comparar intervenciones en los mismos escenarios. Reportar incertidumbre por bloques, costos completos y sensibilidad a datos faltantes. Sin evidencia suficiente dejar el resultado indeterminado.
4. Registrar en bitácora configuración, referencia, métricas, alternativas descartadas y decisión. La aprobación científica sigue pendiente.
