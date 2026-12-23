---
name: scientific-visual-storytelling
description: "Diseñar, crear y auditar gráficas científicas durante las investigaciones de AI Discovery Labs en jcval94/DataCollectionMov, incluidas exploración, inferencia, modelos, series temporales, geografía, redes, PCA, agrupamientos, incertidumbre, robustez, guías HTML y Human Feedback. Funciona con cualquier dominio y unidad de observación. Aplicar solamente a discovery_labs; no usar como preferencia global."
---

# Scientific Visual Storytelling · AI Discovery Labs

## 1. Alcance y entradas

- Aplicar desde RESEARCH (exploración y validación), no esperar a VISUALIZATION ni a la guía final. En planeación, especificar figuras y datos necesarios sin ejecutar experimentos no autorizados; en resultados, graficar únicamente evidencias calculadas y comprobadas.
- La unidad de trabajo es un episodio de investigación (no necesariamente una pintura, ni una fila por entidad). No imponer PCA, clustering, mapas o gráficos temporales por defecto. Elegir familias visuales según el método, grano, evidencia, pregunta y medio. No heredar categorías, nombres, poblaciones, colores, supuestos ni rutas de Bob Ross a otros casos.
- Leer primero el `AGENTS.md` del episodio, su banco canónico, diseño visual, registro de ejecución, último handoff y protocolo de Human Feedback. Recuperar los artefactos existentes y su estado real; no repetir cálculos cerrados ni crear un banco paralelo de preguntas.
- Usar el [contrato reusable de diseño y módulos visuales](../../templates/VISUAL_DESIGN_TEMPLATE.md) para un nuevo episodio o para un módulo nuevo; adaptar los planes anteriores sin duplicar sus bancos ni migrar por obligación. Mantener un registro visual único con IDs de pregunta y gráfica.
- Complementar [Question Forge](../question-forge/SKILL.md) y el [contrato de Human Feedback](../../templates/HUMAN_FEEDBACK_CHECKPOINT_TEMPLATE.md). Si están disponibles, usar `data-analytics:visualize-data` (Visualize para una gráfica interactiva aislada) y `data-analytics:validate-data` como apoyo de diseño y revisión, sin adoptar sus formatos si contradicen el contrato del episodio. La skill funciona sin esos plugins.
- Respetar gates de O1/O2/O3, permisos de activos y aprobación científica/audiovisual. Una figura no promueve una hipótesis, autoriza un experimento ni equivale a aprobación. No pasar a storytelling audiovisual o video sin las aprobaciones existentes.

## 2. Ciclo de trabajo científico

1. **Pregunta → comparación:** elegir una pregunta canónica y un mensaje falsable. Identificar unidad observacional, población efectiva, periodo, filtros, denominador, baseline, transformación, incertidumbre y rival. Verificar qué ya se calculó y qué sigue siendo hipotético.
2. **Explorar:** durante una ejecución autorizada, graficar cobertura/ausentes, prevalencias, distribuciones y anomalías pertinentes. Verificar ceros frente a faltantes, duplicados, sesgos y dependencias lógicas. Registrar contradicciones. Si un supuesto falla, corregir o declarar bloqueado antes de elegir una figura convincente.
3. **Seleccionar:** construir una figura principal que cambie la comprensión, una comparativa de robustez y otra adversarial que pueda debilitar la conclusión. Si la evidencia no permite las tres, mostrar menos y explicar la carencia. No convertir todas las pruebas en gráficas de relleno.
4. **Generar desde datos:** usar código determinista sobre los artefactos revisados; preservar valores completos, filtros, semillas y hashes/commit cuando corresponda. Separar cálculo de presentación. No editar a mano una cifra o posición visual para hacerla coincidir con el relato. No generar figuras cuantitativas con modelos de imagen.
5. **Interpretar:** título de pregunta o hallazgo verificado; subtítulo con contexto/muestra; leyenda, ejes y unidad legibles; anotación del contraste decisivo; pie con procedencia y limitación. Explicar cómo leerla, qué aporta, qué no demuestra y qué pregunta dispara. Distinguir efecto, precisión, significancia y relevancia; no confundir asociación y causa.
6. **Verificar y entregar:** ejecutar QA de datos, render y accesibilidad; conservar fuente y derivados versionados. Integrar las figuras seleccionadas en el hito científico correspondiente, sin sobrescribir versiones anteriores.

## 3. Elegir la representación por la pregunta

| Pregunta | Figura preferida | Control / cautela |
|---|---|---|
| Cobertura, sesgos, calidad | Barras ordenadas, matriz de disponibilidad, distribución de ausentes | Denominadores, n válidos, cero vs faltante vs no medible |
| ¿Qué es más frecuente? | Barras horizontales o dot plot | Base cero en barras, n y porcentaje, escala consistente |
| ¿Qué aparece junto o se evita? | Heatmap divergente de log-lift o efecto, matriz de conteos, forest plot | Centro nulo (log-lift=0 o lift=1), observado/esperado, tablas 2×2, IC, ajuste múltiple y dependencias |
| ¿Supera el azar? | Distribución nula con observado y referencia; punto e intervalo | Definir qué conserva/rompe el nulo, número de simulaciones, distinguir intervalo nulo de IC |
| ¿Cómo cambia en el tiempo? | Líneas o small multiples; heatmap por periodo | n por periodo, periodos comparables, no fechar ordinales; no unir faltantes |
| ¿Qué variables se relacionan? | Dispersión, hexbin si hay densidad; perfil bivariado | No inferir causalidad; mostrar tamaño muestral, outliers y estratos |
| ¿Cómo se distribuye? | Histograma, ECDF, boxplot con puntos si es legible | Bins/escala justificados, cuantiles, tamaño muestral |
| ¿Hay gradientes latentes? (PCA) | Scree plot, barras divergentes de pesos, scores, biplot solo si su escala es explícita | Varianza vs referencia nula; pesos ≠ scores ≠ cargas; extremos/centro y estabilidad |
| ¿Hay grupos reproducibles? | Silhouette por k/métrica, matriz ARI, matriz de transición, perfiles de representantes, proyección de scores | Mantener IDs, cobertura/ruido/tamaños; no validar estilos con silhouette o separación 2D |
| ¿Se sostiene al cambiar el análisis? | Forest plot, tabla/heatmap de sensibilidad, puntos emparejados | Mantener escala/universo comparable; etiquetar diferencias e incertidumbre |
| ¿Dónde sucede? | Mapa solo con geometría/ubicación verificadas; tasas o densidad con exposición | No confundir conteo con tasa, respetar límites territoriales, privacidad y resolución; mapa no es prueba causal |
| ¿Quién progresa o permanece? | Matriz de transición, cohortes, curva de supervivencia | Censura, ventanas maduras, denominador en riesgo y tamaño de muestra |
| ¿Predice bien el modelo? | Curva precisión–recall, calibración, matriz de confusión, distribución de errores | Split fuera de muestra, prevalencia/baseline, umbral, cobertura y subgrupos; no comparar métricas incompatibles |
| ¿Qué cambia al intervenir? | Efectos con IC, tendencias pre/post, distribuciones de efectos | Identificación, comparabilidad, placebo y supuestos; no vender antes/después como causa |
| ¿Qué relaciones o trayectorias hay? | Matriz origen–destino, red o Sankey | Unidad/flujo conservado, cobertura, pesos y dirección, no inferir distancias por layout |
| ¿Qué dice un corpus documental? | Cronología fuente-claim, barras normalizadas, matriz tema-documento | Versiones, deduplicación, denominador textual, citas verificadas; frecuencia no implica verdad |
| ¿Cómo se distribuye una población muestreada? | ECDF ponderada, barras/tasas con IC de diseño | Pesos, estratos, conglomerados, representatividad y tamaños efectivos |

## 4. Guías de especialidad

### Asociaciones y datos binarios
- Mostrar frecuencias marginales y coincidencias observadas frente a esperadas. Un lift alto con soporte mínimo no es necesariamente importante. Conservar parejas no significativas y negativas, ajuste de comparaciones múltiples y sensibilidad a la población/estratificación.
- Si se usa una red, declarar umbral y regla de aristas; evitar que el layout parezca una distancia medida. Preferir heatmap o dot plot cuando la red esconda soporte. No equiparar falta de etiqueta con ausencia visual verificada.

### PCA y agrupamientos
- Antes de interpretar PCA, leer el diseño ejecutable del episodio; declarar matriz, escala, variables excluidas y transformación. Estandarizar cambia el peso de variables raras. Visualizar varianza individual/acumulada y, cuando exista, referencia de análisis paralelo.
- Para cada eje defendible, mostrar pesos de ambos signos, definiciones, prevalencias y ejemplos reales de scores altos, bajos y centrales; publicar todos los coeficientes y no bautizar ejes inestables. El signo es arbitrario; si hay autovalores cercanos, contrastar subespacios, no solo signos. Un biplot debe declarar escalado de flechas y puntos; no superponer pesos/scores como unidades equivalentes sin justificación.
- Para clusters, comparar algoritmos, representación, métrica, semilla y remuestreo; informar tamaños y ruido. Usar ARI (índice Rand ajustado), matching explícito y sensibilidad si procede; no tratar los números de cluster como identidades permanentes. Los gráficos 2D de PCA/UMAP son proyecciones, no evidencia independiente de grupos ni medición de distancias en el espacio original.
- El inspector puede mostrar ID estable de observación, atributos permitidos, método y representante real. En datos sensibles, publicar solo agregados autorizados y aplicar controles de privacidad; no revelar registros individuales por interacción o descarga. Si faltan permisos de imagen, usar diagramas de atributos con esa aclaración. No inferir intenciones, emociones, salud u otros atributos no medidos.

### Otros dominios y modelos
- En series de comercio, deporte, movilidad o sensores: distinguir eventos, exposición, tiempo observado, calendario y ventanas; no mezclar cantidades acumuladas, tasas y cohortes.
- En geografía: verificar CRS, nivel territorial, versión de geometrías y denominador local. Si el mapa no añade una comparación válida, usar tabla o gráfico; no publicar coordenadas sensibles.
- En evaluación predictiva: conservar el split declarado y métricas por umbral y población; explicar baseline, prevalencia, error, calibración y coste cuando existan. Mostrar limitaciones fuera de muestra y prohibir fuga temporal.
- En corpus/versiones o encuestas: respetar documento/observación como grano, fuente y versión; usar denominador normalizado o peso de diseño cuando proceda; no representar inferencias no identificadas como hechos.

## 5. Estilo editorial, render y UX

- Contexto humano/histórico verificado antes de métricas en la guía científica; en checkpoints HF, el resumen ejecutivo es la primera sección visible y sintetiza contexto, hallazgo (o nulo), cambio desde la versión anterior, recomendación e incertidumbre. Luego figuras, no una portada decorativa.
- Paleta consistente y apta para daltonismo: un color de énfasis para el hallazgo, neutro para referencia/otros, divergente con centro interpretable para efectos; indicar grupos también con texto, forma o patrón. No usar 3D, dobles ejes salvo justificación explícita ni truncar ejes de forma engañosa. Reutilizar el estilo local si cumple legibilidad.
- Preferir SVG/HTML/CSS/JS nativo y renderizador existente cuando sea suficiente (reproducible/offline); para exploración compleja, usar herramientas ya disponibles como Matplotlib/Seaborn o Plotly. Adoptar Plotly/D3 solo si aporta una interacción requerida, con versión fijada y recursos locales permitidos; no introducir dependencias globales, CDN obligatorio, un framework, infraestructura ni costes por defecto.
- Inspector cuando aporte evidencia: mostrar ID estable, valores exactos, población/filtro, fuente, comparación y limitación; hover, foco de teclado y tap equivalentes. Un filtro actualiza marcas, denominador, baseline, totales y texto o se declara fijo. Mostrar explícitamente vacío/sin datos y restablecimiento. Ofrecer tabla/CSV de los datos mostrados y alternativa SVG/PNG si la interacción no está disponible.
- Lectura por capas: figura principal de un vistazo, explicación en lenguaje natural, metodología y coeficientes en detalle. En la guía seleccionada para ~45 minutos priorizar 3–5 hallazgos defendibles y una progresión de preguntas; sin cuota inventada de descubrimientos.

### Continuidad de los reportes

En cada informe interactivo guardar comentarios y calificaciones por usuario y gráfico con identificadores estables, historial, confirmación del servidor y exportación. Verificar recarga y actualización sin perder notas. Si falta persistencia, advertir antes de escribir. Dejar estáticas las barras sencillas. Animar únicamente cuando el cambio explica tiempo, mecanismo o una comparación identificable.

## 6. Evidencia y QA (obligatorio para cada figura publicada)

- Usar el `chart_id` y `question_id` existentes o asignar IDs estables; enlazar dato derivado, código, evidencia, commit/hash, población, n, denominador, unidad, baseline, incertidumbre, derechos y texto alternativo. En checkpoints completar `charts[]` y los campos de QA del [schema oficial](../../templates/HUMAN_FEEDBACK_CHECKPOINT_SCHEMA.json); no crear un segundo schema.
- Conservar figuras de investigación bajo `research/` en la organización existente. Para trabajo paralelo, usar módulos aislados `research/visualization/<module>/` con manifiesto, evidencia derivada, vista inspeccionable y prueba; el integrador incorpora una sola vez la guía, los checkpoints y el lector. El componente común debe consumir datos y metadatos, no calcular métricas científicas ni imponer un dashboard. Para HF, usar `human_feedback/HF-XX/vNN/{report.html,feedback.md,checkpoint.json,charts/,data/}`, datos derivados permitidos, y actualizar el índice sin alterar versiones anteriores. Usar el protocolo para decidir cuándo procede un nuevo HF; no crearlo por gráfico.
- Recalcular independientemente los números decisivos (incluidas tasas, filtros, coordenadas, IC/contrastes cuando correspondan); comparar lo dibujado con la tabla de resultados; comprobar límites, etiquetas, muestras, fuente, enlaces y casos extremos. Mostrar valores negativos, nulos o contradictorios si son importantes.
- Abrir la página real a 360 px y 1280 px, comprobar marcas (no solo contenedores), escalas, leyendas, contraste, textos sin recorte, teclado, tap/filtros relevantes, vacío y ausencia de errores. Si hay otra resolución exigida por el episodio, incluirla. Verificar exportación y carga sin red cuando aplique. Registrar qué se comprobó realmente, no marcar QA aprobado sin prueba.
- En HF, ejecutar desde la raíz `python discovery_labs/shared/validators/validate_human_feedback.py --checkpoint discovery_labs/episodes/<slug>/human_feedback/HF-XX/vNN --ready` cuando exista un reporte listo; omitir `--ready` para borradores. El validador no certifica verdad científica, render ni derechos. Si no hay datos suficientes, marcar el bloqueo con claridad.
- Entregar HTML **renderizado** en el lector indicado por el episodio y verificar versión/recursos y permisos antes de compartir el enlace. Conservar código HTML como fuente, no sustituir vista por código. Si no se puede comprobar el lector, avisar y mantener borrador/QA pendiente; no declarar publicación exitosa.

## 7. Cierre de cada revisión

Entregar contexto breve, qué se aprendió y qué cambió, figura principal con comparación, sensibilidad o contraejemplo, interpretación/limitación y acción recomendada. Si no hay sorpresa respaldada, decirlo. Registrar hasta tres preguntas humanas solo si cambian la investigación. Marcar resultado como ejecutado, inconcluso, refutado, planificado o bloqueado según evidencia y conservar las decisiones humanas reales.

## Mostrar el mecanismo y el resultado

Antes de elegir la figura, consulta por ID la [guía de visuales por algoritmo](../../methodology/forge/VISUALES.md). Para cada método central incorpora una vista que permita seguir una observación real desde sus entradas hasta el resultado, enlazada con una vista de validación. Si faltan estados intermedios, documenta el bloqueo. No simules el funcionamiento de un modelo ejecutado. Registra la escala y verifica el último fotograma contra la salida calculada. Tras la revisión aplica [reflexiones finales](../reflexiones-finales/SKILL.md) cuando haya un cierre narrativo.
