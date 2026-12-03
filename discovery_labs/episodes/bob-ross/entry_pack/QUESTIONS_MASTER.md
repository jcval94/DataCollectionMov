# Banco único de investigaciones — Bob Ross · Q-FORGE v2

> **FUENTE CANÓNICA EDITORIAL.** Las seis preguntas antiguas de `../questions.json` son puertas de entrada/interfaz, **no constituyen otro bloque narrativo**. Las consultas anteriores pasan a ser pasos O1, pruebas o microejercicios dentro de las investigaciones que siguen. Aquí está toda la selección, en **un solo bloque**, con problemas de O1, O2 y O3, al menos un **modelo** y un **ejercicio estadístico separado** por investigación.

## Regla de honestidad
Las fichas conservan los **diseños originales**. La ejecución progresiva está documentada en [research/execution_registry.json](../research/execution_registry.json): BR-07 y BR-09 tienen O1 parciales, BR-14 tiene O1 secuencial medida, y BR-09 conserva cálculos O2 realizados después de DR-05a y antes de integrarse PR #17; su promoción actual está retenida hasta HF-02. O3 y aprobación siguen pendientes. `design_status=PLAN_ONLY` conserva la propuesta original y no describe el estado de ejecución actual. Se indican qué, por qué y dónde; los resultados nuevos se atribuyen únicamente a los artefactos enlazados en cada ficha y al protocolo explícito. En preguntas con datos externos faltantes, la factibilidad es `BLOCKED` y su investigación permanece abierta. Datos de salud no están en el CSV; su fecha y su interpretación histórica deben reconciliarse antes de correlacionarla con episodios.

> **Ampliación 29-11-2026:** BR-15 propuesta por JC y BR-16/17 propuestas por ADL. Son diseños nuevos, no resultados ni decisión de HF-02. Se conservan BR-01…BR-14.

> **Ampliación 03-12-2026:** BR-18 propuesta por JC (comparación con otros pintores); bloqueada hasta disponer de corpus externo comparable y autorizado. Diseño únicamente.

## Un solo bloque: 18 investigaciones con rutas O1→O2→O3

### BR-01 · ¿Cambió la pintura cuando cambió la vida de Bob Ross?

*La calma de la pantalla oculta una cronología mucho más compleja.*

**Pregunta principal:** ¿Existen rupturas verificables en motivos y complejidad hacia el final del programa, y hasta dónde podemos contrastarlas con acontecimientos personales?

**Orden 1 — ¿Qué vemos?** Examinar tendencias por temporada de familias de motivos, diversidad y escenas raras, sin fechas clínicas superpuestas por defecto.

**Orden 2 — ¿Qué nos obliga a preguntar el primer hallazgo?** Si aparece una ruptura tardía, ¿se reproduce al separar invitados, reducir dimensionalidad y usar ventanas alternativas?

**Orden 3 — ¿Qué explicación rival, sesgo o mecanismo podría cambiar la conclusión?** ¿Qué pasa al introducir cronologías verificadas de grabación y biografía y comparar causas rivales como cambios de producción, paletas y selección? ¿Qué parte NO puede atribuirse a la enfermedad?

**Modelo propuesto (M03):** Modelo binomial segmentado con detección restringida de cambio. **Por qué:** Busca cambios descriptivos en tasas temporales sin postular que una enfermedad los causó. **Dónde:** Research → tendencias por temporada, solo después de validar el orden temporal.

**Ejercicio estadístico (distinto del modelo):** Prueba de quiebre por bootstrap/permutación de bloques con corrección de búsqueda; intervalos por temporada.

**Contrato metodológico adicional (sin ejecutar):** O2 se activa cuando: CONDICIONAL: activar O2 solo si O1 documenta esta señal: Ruptura descriptiva de tasas temporales reproducible frente a intervalos por temporada; si no aparece, investigar la ausencia del cambio. O3 se activa cuando: CONDICIONAL: activar O3 solo si O2 confirma esta señal: Si el supuesto quiebre persiste al excluir invitados y mover cortes/ventanas. **Hipótesis rival:** Calendario de producción y reordenamiento de emisión, sin inferir efecto de enfermedad. **Baseline:** GLM binomial sin quiebre y tasas constantes por temporada como referencias. **Validación del modelo:** Bootstrap por bloques de temporadas; penalizar selección de quiebres; sensibilidad a ventanas y definición de motivos. **Por qué el ejercicio estadístico:** Para distinguir una ruptura reproducible del máximo espurio que produce buscar cortes en 31 temporadas. **Dónde:** Research / contrastes temporales; después de describir O1 y sin imponer fechas clínicas. **Estimando:** proporción de episodios con cada motivo y diversidad de motivos; unidad: episodio; denominador: n de episodios por temporada; separar GUEST.

**Datos necesarios:** CSV entero; FECHAS externas grabación/emisión y cronología médica como contexto separable.

**Visualización que cuenta la evidencia:** Heatmap de temporadas con banda de eventos biográficos etiquetados por fuente y precisión; dos paneles antes/después, sin flecha causal.

**Estado:** `BLOCKED_CONTEXT_TIMELINE`. **Advertencia:** Fuentes cronológicas no coinciden: Outside menciona primavera de 1994; otros relatos sitúan diagnóstico poco después de la muerte de Jane en 1992. Investigar discordancia antes de usar un marcador temporal.

### BR-02 · ¿Pintaba recuerdos de Alaska o una fórmula televisiva?

*Las montañas que recordamos podrían representar técnica, biografía o ambas.*

**Pregunta principal:** ¿Cómo cambian nieve, montañas y bosques entre temporadas, y qué evidencia externa sostiene la asociación con Alaska?

**Orden 1 — ¿Qué vemos?** Comparar tasas de escenas con montañas/nieve/bosques y sus coocurrencias a lo largo del programa.

**Orden 2 — ¿Qué nos obliga a preguntar el primer hallazgo?** Si se concentra un motivo en un periodo, ¿persiste dentro de episodios del anfitrión y con otras definiciones de montaña/nieve?

**Orden 3 — ¿Qué explicación rival, sesgo o mecanismo podría cambiar la conclusión?** ¿Podemos distinguir recuerdos biográficos de preferencias del formato didáctico con entrevistas y archivos de producción?

**Modelo propuesto (M02):** GAM binomial penalizado. **Por qué:** Permite estudiar trayectorias no lineales sin fingir rupturas puntuales. **Dónde:** Gold episodio-temporada → Research evolutivo.

**Ejercicio estadístico (distinto del modelo):** Tendencia binomial e intervalos por temporada, comparación contra un GLM lineal por remuestreo.

**Contrato metodológico adicional (sin ejecutar):** O2 se activa cuando: CONDICIONAL: activar O2 solo si O1 documenta esta señal: Patrón temporal no lineal de montaña/nieve/bosque frente a modelo lineal, o ausencia del mismo. O3 se activa cuando: CONDICIONAL: activar O3 solo si O2 confirma esta señal: Si la diferencia sobrevive definiciones alternativas y al restringir anfitrión. **Hipótesis rival:** Formato de producción y etiquetado de montaña/nieve frente a recuerdos de Alaska. **Baseline:** GLM binomial lineal y tasa global por motivo. **Validación del modelo:** Suavizado penalizado, CV bloqueada por temporada, excluir etiquetas constructivamente redundantes. **Por qué el ejercicio estadístico:** La incertidumbre y comparación lineal evitan atribuir a biografía una curvatura producida por ruido. **Dónde:** Research / evolución de motivos; intervalos y contraste de suavidad. **Estimando:** prevalencia de montaña, nieve y bosque; unidad: episodio; denominador: n por temporada y por grupo; no contar tags como episodios.

**Datos necesarios:** CSV; entrevistas verificables sobre Alaska y aprendizaje de pintura.

**Visualización que cuenta la evidencia:** Small multiples de montañas, nieve, árboles, n/N y citas en una línea temporal histórica separada.

**Estado:** `PLANNED_DATA_FEASIBLE`. **Advertencia:** SNOWY_MOUNTAIN entra en montaña y nieve por construcción.

### BR-03 · ¿El estilo evolucionó, o solo cambió qué dibujaba en televisión?

*Dos temporadas pueden parecer distintas sin haber cambiado el estilo pictórico.*

**Pregunta principal:** ¿Se alteró con el tiempo la mezcla de motivos y cuánta diversidad hay por temporada?

**Orden 1 — ¿Qué vemos?** Medir tasas multivariadas y diversidad de motivos por temporada con n explícito.

**Orden 2 — ¿Qué nos obliga a preguntar el primer hallazgo?** Si dos eras difieren, ¿qué etiquetas explican la diferencia y cuánta heterogeneidad hay dentro de cada periodo?

**Orden 3 — ¿Qué explicación rival, sesgo o mecanismo podría cambiar la conclusión?** ¿El contraste permanece al usar paletas, color o técnicas externas, o solo refleja nuestra codificación?

**Modelo propuesto (M04):** Beta-binomial jerárquico con shrinkage. **Por qué:** Estabiliza estimaciones de temporadas pequeñas y evita confundir ruido con cambios de estilo. **Dónde:** Gold agregado por temporada → Research periodos.

**Ejercicio estadístico (distinto del modelo):** Contrastes de tasas con intervalos/predicción posterior y sensibilidad a definición de eras.

**Contrato metodológico adicional (sin ejecutar):** O2 se activa cuando: CONDICIONAL: activar O2 solo si O1 documenta esta señal: Diferencia descriptiva en repertorio o diversidad entre periodos predefinidos. O3 se activa cuando: CONDICIONAL: activar O3 solo si O2 confirma esta señal: Si persisten los periodos distinguidos al separar motivos e invitados. **Hipótesis rival:** Definición del diccionario, selección de motivos y composición de episodios; estilo pictórico no observado. **Baseline:** Tasas agrupadas por temporada sin shrinkage y modelo de ausencia de cambio. **Validación del modelo:** Leave-one-season-out, grupos alternativos de eras predefinidas y comprobación predictiva. **Por qué el ejercicio estadístico:** Permutar etiquetas de era bajo un nulo explícito comprueba una diferencia agregada independiente del ajuste jerárquico. **Dónde:** Research / comparación de periodos y matriz de motivos. **Estimando:** prevalencias multivariadas de 12 familias y diversidad; unidad: temporada; denominador: episodios de cada temporada, no total fijo para todas las celdas.

**Datos necesarios:** CSV S01–S31, paleta e imágenes con derechos solo si autorizadas.

**Visualización que cuenta la evidencia:** River chart de motivos por era + heatmap de 31×12 con pequeñas multiples e incertidumbre.

**Estado:** `PLANNED_DATA_FEASIBLE`. **Advertencia:** Cambiar motivos no prueba cambiar técnica o estilo.

### BR-04 · ¿Y si la pintura más extraña fuera la pista de una temporada extraordinaria?

*Un episodio raro puede ser un error; una temporada rara puede ser una historia.*

**Pregunta principal:** ¿Qué episodios y temporadas se apartan del repertorio habitual, según una definición explícita de rareza?

**Orden 1 — ¿Qué vemos?** Obtener score de rareza por episodio usando doce motivos y comparar con vecinos similares.

**Orden 2 — ¿Qué nos obliga a preguntar el primer hallazgo?** ¿Las anomalías se acumulan en temporadas o tramos completos, tras normalizar por tamaño de temporada?

**Orden 3 — ¿Qué explicación rival, sesgo o mecanismo podría cambiar la conclusión?** ¿El resultado sobrevive a cambiar métrica/contaminación, bootstrap por temporada y revisar etiquetas de casos extremos?

**Modelo propuesto (M05):** Isolation Forest con comparador por distancia Jaccard. **Por qué:** Prioriza perfiles inusuales sin inventar una variable objetivo. **Dónde:** Gold por episodio → Research anomalies; luego agregación por temporada/era.

**Ejercicio estadístico (distinto del modelo):** Test por permutación de concentración estacional e intervalos bootstrap de rankings.

**Contrato metodológico adicional (sin ejecutar):** O2 se activa cuando: CONDICIONAL: activar O2 solo si O1 documenta esta señal: Episodios con rareza más alta que un baseline transparente de distancia. O3 se activa cuando: CONDICIONAL: activar O3 solo si O2 confirma esta señal: Si la concentración de rareza por temporada excede una asignación aleatoria con n preservado. **Hipótesis rival:** Errores de codificación, combinaciones escasas o cambios de métrica frente a excepcionalidad histórica. **Baseline:** Ranking por Jaccard a vecinos y prevalencia de patrones sin Isolation Forest. **Validación del modelo:** Variar contaminación, Jaccard/Hamming, excluir invitados y bootstrap por temporada. **Por qué el ejercicio estadístico:** Permutar la distribución estacional con tamaños fijos separa una agrupación temporal de episodios raros al azar. **Dónde:** Research / outliers episodio → temporada → era. **Estimando:** score de rareza y concentración por temporada; unidad: episodio y temporada; denominador: n episodios por temporada y por grupo.

**Datos necesarios:** 403 episodios, GUEST, doce familias; fotografías verificadas opcionales.

**Visualización que cuenta la evidencia:** Panel coordinado: matriz de rareza por episodio, ranking de temporadas y tarjeta de contraejemplos.

**Estado:** `PLANNED_DATA_FEASIBLE`. **Advertencia:** La rareza estadística no significa valor estético ni error.

### BR-05 · ¿Por qué recordamos a Bob Ross por los árboles si su catálogo es más amplio?

*La imagen cultural puede ser más uniforme que los episodios reales.*

**Pregunta principal:** ¿Cuánto describe el arquetipo de los «árboles felices» el repertorio y cómo evoluciona lo que no encaja en él?

**Orden 1 — ¿Qué vemos?** Contrastar TREE/TREES y sus ausencias con denominadores explícitos para anfitrión e invitados.

**Orden 2 — ¿Qué nos obliga a preguntar el primer hallazgo?** ¿Los episodios sin árboles son un repertorio visual reconocible, y se agrupan por época o tema?

**Orden 3 — ¿Qué explicación rival, sesgo o mecanismo podría cambiar la conclusión?** ¿La excepcionalidad sobrevive otra taxonomía y evidencia visual autorizada, o revela una limitación de las etiquetas?

**Modelo propuesto (M01):** GLM logístico de presencia de árbol vs temporada/motivos no redundantes. **Por qué:** Permite explorar tendencia y covariables sin reducir la investigación a un conteo. **Dónde:** Gold episódico → Research mito e iconografía.

**Ejercicio estadístico (distinto del modelo):** IC binomial exacto para proporción sin árboles y contraste de tendencia por temporada.

**Contrato metodológico adicional (sin ejecutar):** O2 se activa cuando: CONDICIONAL: activar O2 solo si O1 documenta esta señal: Subconjunto de episodios sin TREE ni TREES y su tasa con incertidumbre. O3 se activa cuando: CONDICIONAL: activar O3 solo si O2 confirma esta señal: Si esos contraejemplos forman subgrupos temáticos o temporales. **Hipótesis rival:** Definiciones alternativas de árbol y sesgo de codificación; arquetipo cultural requiere fuentes. **Baseline:** Prevalencia global de TREE OR TREES (anfitrión 345/381) sin predictores. **Validación del modelo:** IC exacto con denominador host; sensibilidades TREE vs TREES, invitados y ventanas. **Por qué el ejercicio estadístico:** Un intervalo exacto y tendencia por temporada dimensionan la excepción observada, separándola del GLM explicativo. **Dónde:** Research / iconografía, mito cultural y contraejemplos. **Estimando:** presencia/ausencia de TREE OR TREES; unidad: episodio; denominador: 381 anfitrión; declarar 22 invitados por separado.

**Datos necesarios:** TREE,TREES, GUEST,temporada, otras etiquetas; fuentes culturales que acrediten la asociación popular.

**Visualización que cuenta la evidencia:** Mosaico completo de 403 episodios y zoom en 36 contraejemplos del anfitrión con hover/focus.

**Estado:** `COUNT_VERIFIED_MODEL_NOT_RUN`. **Advertencia:** 36/381 sin árboles entre anfitrión, ya observado; modelo pendiente.

### BR-06 · ¿Eran accidentes felices o decisiones cuidadosamente preparadas?

*La espontaneidad televisiva puede coexistir con tres versiones de una obra.*

**Pregunta principal:** ¿Qué sabemos de la preparación real de los cuadros y qué parte de la aparente espontaneidad puede estudiarse con datos?

**Orden 1 — ¿Qué vemos?** Documentar testimonios sobre versiones de referencia, grabación y libros; describir repetición de motivos del CSV.

**Orden 2 — ¿Qué nos obliga a preguntar el primer hallazgo?** ¿Los cambios de combinaciones por temporada se explican por formato didáctico o por supuesta improvisación?

**Orden 3 — ¿Qué explicación rival, sesgo o mecanismo podría cambiar la conclusión?** ¿Qué corpus de obras y registros de producción permitiría comprobar las dos hipótesis rivales sin extrapolar del CSV?

**Modelo propuesto (M17):** Modelo de simulación Monte Carlo de escenarios de diseño/selección. **Por qué:** Muestra qué conclusiones dependerían de supuestos sobre versiones no observadas, sin afirmar haberlas medido. **Dónde:** Research de sensibilidad y datos faltantes; solo propuesto, depende de evidencia documental.

**Ejercicio estadístico (distinto del modelo):** Análisis de sensibilidad y límites de identificación para versiones no observadas; sin p-values ficticios.

**Contrato metodológico adicional (sin ejecutar):** O2 se activa cuando: CONDICIONAL: activar O2 solo si O1 documenta esta señal: Fuentes primarias documentan o no versiones preparadas; motivos repetidos no prueban improvisación. O3 se activa cuando: CONDICIONAL: activar O3 solo si O2 confirma esta señal: Si aparecen registros de versiones, contrastar explicaciones de producción y espontaneidad. **Hipótesis rival:** Sesgo documental y versiones no localizadas; ninguna etiqueta identifica improvisación. **Baseline:** Escenario sin versiones observadas; no presentar como estimación empírica. **Validación del modelo:** Triangular testimonios independientes y presentar rango de supuestos; sin cuantificar lo no observado. **Por qué el ejercicio estadístico:** Los límites parciales muestran cuánto depende la conclusión de obras preparatorias ausentes. **Dónde:** Research / auditoría documental y sensibilidad, no métrica de creatividad. **Estimando:** cobertura documental de versiones preparadas; unidad: episodio y versión de obra (fuentes separadas); denominador: n episodios en CSV y n versiones documentalmente corroboradas, sin 3×403 inventado.

**Datos necesarios:** Archivo original; entrevistas de producción y posible correspondencia entre tres versiones externas.

**Visualización que cuenta la evidencia:** Diagrama de versiones y matriz de evidencia disponible/ausente con simulaciones hipotéticas etiquetadas.

**Estado:** `BLOCKED_EXTERNAL_VERSIONS`. **Advertencia:** La preparación de tres versiones está documentada por NPR; el CSV no permite probar espontaneidad.

### BR-07 · ¿Qué combinaciones de paisajes sorprenden más de lo que sugieren las frecuencias?

*Dos elementos pueden aparecer juntos a menudo simplemente porque son comunes.*

**Pregunta principal:** ¿Cuáles son los pares/tríos de motivos que realmente exceden su coocurrencia esperada?

**Orden 1 — ¿Qué vemos?** Estimar tasas marginales y coocurrencias sobre los 381 episodios del anfitrión.

**Orden 2 — ¿Qué nos obliga a preguntar el primer hallazgo?** ¿Las asociaciones se concentran en temporadas o se mantienen entre épocas?

**Orden 3 — ¿Qué explicación rival, sesgo o mecanismo podría cambiar la conclusión?** ¿Se sostienen al controlar pruebas múltiples, etiquetas construidas por OR y frecuencias base?

**Modelo propuesto (M10):** Modelo log-lineal / reglas de asociación con baseline de independencia. **Por qué:** Separa popularidad marginal de asociación verdadera entre características. **Dónde:** Silver indicadores → Research asociaciones multivariadas.

**Ejercicio estadístico (distinto del modelo):** Fisher exacto por par y FDR, con lift e IC para asociaciones elegidas.

**Contrato metodológico adicional (sin ejecutar):** O2 se activa cuando: CONDICIONAL: activar O2 solo si O1 documenta esta señal: Coocurrencia observada de pares/tríos contra su esperanza bajo independencia. O3 se activa cuando: CONDICIONAL: activar O3 solo si O2 confirma esta señal: Si el lift no trivial persiste por temporada y fuera de relaciones constructivas. **Hipótesis rival:** Dependencia lógica de etiquetas y mezcla de temporadas frente a afinidad real de motivos. **Baseline:** Producto de prevalencias marginales para coocurrencia esperada. **Validación del modelo:** FDR tras registrar pares explorados; sensibilidad a motivos colineales y estratos. **Por qué el ejercicio estadístico:** Fisher y corrección múltiple separan una coincidencia aparente del exceso frente a marginales. **Dónde:** Research / asociaciones por pares sobre Silver binario. **Estimando:** frecuencia conjunta de pares de motivos; unidad: episodio; denominador: 381 episodios anfitrión; frecuencia marginal por motivo.

**Datos necesarios:** Matriz binaria de 12 familias, dependencia explícita SNOWY_MOUNTAIN.

**Visualización que cuenta la evidencia:** Heatmap de lift vs esperado con tooltips de episodios y anotación de asociaciones mecánicas.

**Estado:** `PLANNED_DATA_FEASIBLE`. **Advertencia:** No atribuir intención artística a coocurrencia.

**Ejecución del 19-11-2026:** [O1 y límites](../research/results/o1_results.json), [protocolo](../research/PROTOCOL.md), [síntesis DR-05a](../research/DR-05a.md). O2/O3 permanecen condicionales.

### BR-08 · ¿Qué sucede con el paisaje cuando Bob cede el pincel?

*No todos los 403 episodios fueron pintados por la misma persona.*

**Pregunta principal:** ¿Cómo cambia el repertorio etiquetado entre los 381 episodios del anfitrión y los 22 invitados?

**Orden 1 — ¿Qué vemos?** Comparar prevalencias y patrones con n visibles, sin interpretar causalidad.

**Orden 2 — ¿Qué nos obliga a preguntar el primer hallazgo?** ¿Desaparecen diferencias al comparar dentro de temporadas con invitados?

**Orden 3 — ¿Qué explicación rival, sesgo o mecanismo podría cambiar la conclusión?** ¿Qué hipótesis alternativas —tema programado, invitado elegido, época, estilo— pueden distinguirse con metadatos adicionales?

**Modelo propuesto (M19):** Modelo multinivel regularizado por temporada. **Por qué:** Permite explorar diferencias controlando composición temporal sin sobreinterpretar n=22. **Dónde:** Gold episodio+GUEST → Research contraste grupos.

**Ejercicio estadístico (distinto del modelo):** Fisher exacto e intervalos para diferencia de proporciones (n pequeño).

**Contrato metodológico adicional (sin ejecutar):** O2 se activa cuando: CONDICIONAL: activar O2 solo si O1 documenta esta señal: Diferencia descriptiva de prevalencias host–GUEST, con n pequeño visible. O3 se activa cuando: CONDICIONAL: activar O3 solo si O2 confirma esta señal: Si se reduce o revierte la diferencia dentro de temporadas comparables. **Hipótesis rival:** Selección editorial de invitados y tareas distintas, no efecto causal de identidad. **Baseline:** Proporción total por grupo sin ajuste de temporada. **Validación del modelo:** Prueba exacta, IC para diferencia de proporciones; sensibilidad restringida a temporadas con ambos tipos. **Por qué el ejercicio estadístico:** Fisher exacto es adecuado al grupo de 22 episodios y no depende del modelo multinivel. **Dónde:** Research / invitado frente a anfitrión; contrastes estratificados. **Estimando:** diferencia de proporciones por motivo; unidad: episodio; denominador: 381 y 22, con n efectivo por temporada al estratificar.

**Datos necesarios:** GUEST,temporada,motivos, identidad invitado si se obtiene externa.

**Visualización que cuenta la evidencia:** Dumbbell de tasas y n por grupo + pequeño panel de temporadas con invitados.

**Estado:** `DESCRIPTIVE_VERIFIED_MODEL_NOT_RUN`. **Advertencia:** 345/381 anfitrión vs 16/22 invitados con árboles; solo descripción.

### BR-09 · ¿Descubre el algoritmo cuatro estilos, o solo cuatro salas arbitrarias?

*Un modelo puede producir grupos precisos aunque no correspondan a algo perceptible.*

**Pregunta principal:** ¿Qué perfiles de motivos aparecen al agrupar los episodios y qué significa realmente un grupo?

**Orden 1 — ¿Qué vemos?** Construir k-medoids Jaccard sobre doce familias y describir perfiles y medoids.

**Orden 2 — ¿Qué nos obliga a preguntar el primer hallazgo?** ¿Cuántos episodios cambian de grupo al modificar distancia, k o la etiqueta árbol?

**Orden 3 — ¿Qué explicación rival, sesgo o mecanismo podría cambiar la conclusión?** ¿Evaluadores humanos reconocerían los mismos estilos viendo obras con permisos, o solo etiquetamos por nuestra ontología?

**Modelo propuesto (M07):** K-medoids Jaccard frente a clustering aglomerativo y Euclídea. **Por qué:** Los medoids son episodios reales y las distancias se ajustan a indicadores binarios. **Dónde:** Gold motivos → Research clustering; UI hover/focus con representante.

**Ejercicio estadístico (distinto del modelo):** ARI entre particiones e intervalos bootstrap de estabilidad por grupo.

**Contrato metodológico adicional (sin ejecutar):** O2 se activa cuando: CONDICIONAL: activar O2 solo si O1 documenta esta señal: Agrupamiento aparente en cuatro grupos de etiquetas binarias. O3 se activa cuando: CONDICIONAL: activar O3 solo si O2 confirma esta señal: Si asignación y representantes cambian con métrica, k o presencia de árboles. **Hipótesis rival:** El clustering captura la ontología de etiquetas y no estilos humanos. **Baseline:** Asignación por reglas simples, k-medoids alternativo y aleatorio con mismos tamaños. **Validación del modelo:** Remuestreo bootstrap; comparar ARI de particiones sobre conjunto fijo, medoids y silhouette con métrica coherente. **Por qué el ejercicio estadístico:** La estabilidad entre particiones cuantifica robustez sin convertir las salas en estilos estéticos. **Dónde:** Research / evaluación adversarial de clustering. **Estimando:** asignación a cluster y estabilidad entre réplicas; unidad: episodio; denominador: 381 observaciones; por cluster informar n.

**Datos necesarios:** 12 familias de 381 episodios; obras reales solo derechos y mapping verificados.

**Visualización que cuenta la evidencia:** Alluvial de cambios de sala + medoids/episodios interactivos con preview sujeto a licencia.

**Estado:** `EXISTING_CLUSTERING_PARTIAL_MODEL_EXT_NOT_RUN`. **Advertencia:** k=4 es restricción didáctica; ARI no es calidad artística.

**Ejecución del 19-11-2026:** [O1 y límites](../research/results/o1_results.json), [protocolo](../research/PROTOCOL.md), [síntesis DR-05a](../research/DR-05a.md). [Cálculos O2 preservados](../research/progressive_results/br09_o2.json), pendientes de revisión HF-02; O3 condicional.

**Pregunta adicional obligatoria pendiente, vinculada a BR-09:** «Si hiciéramos PCA sobre los datos, ¿qué interpretación tendría cada vector?». Estado `PLAN_ONLY / NO EJECUTADO`. Distinguir direcciones/pesos, scores y varianza; comparar escalas/representaciones, revisar episodios de ambos polos y estabilidad. [Diseño de PCA y contraste independiente](../research/PCA_DESIGN.md). Es una subpregunta de esta ruta, no una investigación principal adicional; se conservan los 14 diseños del JSON y sus estados de ejecución.

### BR-10 · ¿Cambió de paleta aunque sus paisajes parecieran los mismos?

*Una escena puede conservar árboles mientras sus colores y atmósfera evolucionan.*

**Pregunta principal:** ¿Se transformó el uso de colores por temporadas, incluso en motivos equivalentes?

**Orden 1 — ¿Qué vemos?** Conseguir paletas por episodio y evaluar cobertura del join 1:1.

**Orden 2 — ¿Qué nos obliga a preguntar el primer hallazgo?** Si hay una tendencia cromática, ¿persiste dentro de escenas con los mismos motivos?

**Orden 3 — ¿Qué explicación rival, sesgo o mecanismo podría cambiar la conclusión?** ¿Es una señal de práctica artística o un sesgo de materiales, catalogación o disponibilidad de imágenes?

**Modelo propuesto (M09):** Análisis de correspondencias múltiples para paletas categóricas. **Por qué:** Explora asociaciones latentes entre colores etiquetados y motivos sin confundirlas con estilo. **Dónde:** Enriched Gold (join validado) → Research paletas.

**Ejercicio estadístico (distinto del modelo):** Permutación para cambio de composición por era y corrección de multiplicidad.

**Contrato metodológico adicional (sin ejecutar):** O2 se activa cuando: CONDICIONAL: activar O2 solo si O1 documenta esta señal: Si existe unión exacta de paletas externas con episodios, medir cambios de composición. O3 se activa cuando: CONDICIONAL: activar O3 solo si O2 confirma esta señal: Si una diferencia cromática persiste al mantener constantes los motivos. **Hipótesis rival:** Fotografía, iluminación, digitalización y cobertura desigual por temporada. **Baseline:** Distribución cromática global sin diferencia temporal. **Validación del modelo:** Auditar join 1:1 y n no emparejados; sensibilidad por fuente y ausencia; evitar inferir emoción del color. **Por qué el ejercicio estadístico:** La permutación de eras separa un cambio de paleta etiquetada del ruido de selección temporal. **Dónde:** Research / enriquecimiento externo, solo tras licencia y join. **Estimando:** frecuencia de etiquetas cromáticas por era y motivo; unidad: episodio unido 1:1; denominador: n de matches por temporada y motivo; no asumir cobertura completa.

**Datos necesarios:** Datos de paletas externos con licencia y claves temporada/episodio; CSV original no contiene colores.

**Visualización que cuenta la evidencia:** Río cromático temporal y tarjetas comparables de un mismo motivo.

**Estado:** `BLOCKED_EXTERNAL_PALETTES`. **Advertencia:** Sin join validado no es respondible con el CSV primario.

### BR-11 · ¿Y si los 403 episodios fueran solo la cara visible de su obra?

*El programa televisado no agota necesariamente las pinturas preparadas para él.*

**Pregunta principal:** ¿Qué se pierde al estudiar solo episodios emitidos cuando existían versiones de referencia, libros y obras preparadas no emitidas?

**Orden 1 — ¿Qué vemos?** Mapear el universo documentado y la cobertura real de cada fuente, sin sumar obras heterogéneas como filas equivalentes.

**Orden 2 — ¿Qué nos obliga a preguntar el primer hallazgo?** ¿Podría la selección de emisiones explicar el repertorio que percibimos?

**Orden 3 — ¿Qué explicación rival, sesgo o mecanismo podría cambiar la conclusión?** ¿Qué conclusiones cambiarían bajo escenarios plausibles de sesgo de selección, una vez observadas muestras adicionales autorizadas?

**Modelo propuesto (M17):** Simulación de sesgo de cobertura y escenarios límite. **Por qué:** Expone la incertidumbre sobre piezas ausentes sin inventar observaciones individuales. **Dónde:** Data quality / corpus audit → Research selección.

**Ejercicio estadístico (distinto del modelo):** Análisis de sensibilidad de prevalencias con límites superior/inferior bajo escenarios declarados.

**Contrato metodológico adicional (sin ejecutar):** O2 se activa cuando: CONDICIONAL: activar O2 solo si O1 documenta esta señal: Mapa de cobertura entre episodios emitidos y obras preparatorias no emitidas. O3 se activa cuando: CONDICIONAL: activar O3 solo si O2 confirma esta señal: Si la cobertura selectiva altera potencialmente prevalencias del corpus. **Hipótesis rival:** Sobrevivencia documental, archivo incompleto y versiones repetidas frente a obra distinta. **Baseline:** Corpus observado de 403 episodios; obras externas como tipos separados. **Validación del modelo:** Escenarios de pérdida documentada, sensibilidad a mecanismo de selección; cero filas imputadas sin evidencia. **Por qué el ejercicio estadístico:** Límites de identificación muestran qué afirmaciones del corpus siguen siendo válidas sin piezas externas. **Dónde:** Research / corpus audit y límites de inferencia. **Estimando:** cobertura y rangos plausibles de frecuencia por universo definido; unidad: episodio televisado vs obra física (granos distintos); denominador: n episodios observados; denominadores externos desconocidos.

**Datos necesarios:** 403 episodios, fuentes NPR sobre tres versiones, AP sobre siete obras temporada 32.

**Visualización que cuenta la evidencia:** Diagrama de conjuntos y capas de versiones con cobertura y huecos explícitos.

**Estado:** `BLOCKED_EXTERNAL_COVERAGE`. **Advertencia:** No tratar «3×403» como número probado de cuadros distintos ni siete obras como episodios.

### BR-12 · ¿Podemos diseñar un museo sin confundir organización con rentabilidad?

*La mejor sala depende de qué entiende el visitante, no solo de los cuatro clusters.*

**Pregunta principal:** ¿Qué distribución de episodios en cuatro salas hace más clara y equilibrada una experiencia hipotética?

**Orden 1 — ¿Qué vemos?** Comparar agrupamiento por reglas y por k-medoids según tamaño y diversidad de motivos.

**Orden 2 — ¿Qué nos obliga a preguntar el primer hallazgo?** ¿Qué salas se desequilibran al variar restricciones, k, prioridades o demanda hipotética?

**Orden 3 — ¿Qué explicación rival, sesgo o mecanismo podría cambiar la conclusión?** ¿Qué datos reales de visitantes, capacidad y costos harían falta para convertir la curaduría en decisión de negocio?

**Modelo propuesto (M21):** Optimización discreta/simulación de asignación con restricciones declaradas. **Por qué:** Distingue un problema de diseño operativo de una predicción de ingresos ausente del dataset. **Dónde:** Gold motivos → Simulation hypothetical.

**Ejercicio estadístico (distinto del modelo):** Monte Carlo de sensibilidad de tamaños y prueba de permutación de diferencia frente a asignación aleatoria.

**Contrato metodológico adicional (sin ejecutar):** O2 se activa cuando: CONDICIONAL: activar O2 solo si O1 documenta esta señal: Balance y diversidad de salas bajo reglas explícitas de asignación hipotética. O3 se activa cuando: CONDICIONAL: activar O3 solo si O2 confirma esta señal: Si restricciones y pesos de curaduría producen salones desequilibrados. **Hipótesis rival:** Parámetros arbitrarios de visitantes y capacidad, ausentes del dataset. **Baseline:** Asignación aleatoria equilibrada o regla fija de motivos. **Validación del modelo:** Sensibilidad a demanda/capacidad hipotéticas, escenarios reproducibles y prohibición de ROI. **Por qué el ejercicio estadístico:** Una comparación por permutación frente al azar identifica mejora de balance, no de rentabilidad. **Dónde:** Simulation / diseño de museo hipotético, después de preparar clusters. **Estimando:** diversidad de motivos y desviación de tamaños de salas; unidad: episodio asignado a sala hipotética; denominador: n episodios asignados por sala; parámetros simulados declarados.

**Datos necesarios:** 381 episodios anfitrión y escenarios explícitamente hipotéticos; costos no observados.

**Visualización que cuenta la evidencia:** Planos comparativos de salas y distribución con intervalos de simulación.

**Estado:** `PLAN_ONLY_BUSINESS_DATA_MISSING`. **Advertencia:** NO ROI, no ingresos sin datos.

### BR-13 · ¿Cuándo un modelo «mejor» empieza a responder la pregunta equivocada?

*Un score impresionante puede ser la firma de una fuga de información.*

**Pregunta principal:** ¿Cómo cambian calidad aparente y utilidad real al predecir motivos usando metadatos que no pertenecen al cuadro?

**Orden 1 — ¿Qué vemos?** Definir un target de motivo independiente y baseline por prevalencia; entrenar solo en fase posterior si se autoriza.

**Orden 2 — ¿Qué nos obliga a preguntar el primer hallazgo?** ¿Mejora el score si agregamos ID/temporada o proxies del target? ¿Es mejora espuria?

**Orden 3 — ¿Qué explicación rival, sesgo o mecanismo podría cambiar la conclusión?** ¿Persiste OOS con holdout temporal, bloqueo por temporada y evaluación con features permitidas? ¿Cómo cambia la interpretación del alumno?

**Modelo propuesto (M11):** Random Forest controlado y baseline logístico; tuning Optuna opcional M18 solo si aporta. **Por qué:** Permite ilustrar leakage y comparación honesta de modelos supervisados. **Dónde:** Research predictivo → plan de validación por temporadas.

**Ejercicio estadístico (distinto del modelo):** Test de permutación de performance OOS e intervalos por bootstrap de grupo.

**Contrato metodológico adicional (sin ejecutar):** O2 se activa cuando: CONDICIONAL: activar O2 solo si O1 documenta esta señal: Diferencia entre score ingenuo y score de validación agrupada por temporada. O3 se activa cuando: CONDICIONAL: activar O3 solo si O2 confirma esta señal: Si la mejora desaparece tras retirar IDs y variables proxy del target. **Hipótesis rival:** Fuga de información y overfitting frente a señal genuina de motivos. **Baseline:** Mayoría/prevalencia y regresión logística sin ID, temporada futura ni variables derivadas del target. **Validación del modelo:** Splits por temporada, CV anidada solo si se autoriza, test intacto y pipeline sin fuga. **Por qué el ejercicio estadístico:** Test de permutación OOS y bootstrap por grupos contrastan si la aparente mejora supera al azar. **Dónde:** Research / evaluación de predictores; aún no entrenar. **Estimando:** score predictivo OOS, calibración y delta frente a baseline; unidad: episodio; denominador: n del holdout por temporada y clase; no incluir target derivado en features.

**Datos necesarios:** 67 etiquetas originales, target definido SIN derivadas equivalentes, fechas si disponibles.

**Visualización que cuenta la evidencia:** Comparación de scores en validación ingenua vs temporal y muestra de fugas.

**Estado:** `PLAN_ONLY_PREVIOUS_REFERENCE_TO_VERIFY`. **Advertencia:** No entrenar, optimizar ni calcular métricas nuevas en el Paquete de Entrada.

### BR-14 · ¿Eran los paisajes una secuencia con memoria o una mezcla de motivos?

*La televisión tiene orden; la pintura no necesariamente tiene transiciones previsibles.*

**Pregunta principal:** ¿El motivo de un episodio ofrece información sobre el siguiente, más allá de la frecuencia base?

**Orden 1 — ¿Qué vemos?** Definir orden SxxExx con advertencia sobre diferencia entre grabación/emisión y medir transiciones de motivos.

**Orden 2 — ¿Qué nos obliga a preguntar el primer hallazgo?** Si hay dependencia secuencial, ¿se concentra en determinadas temporadas o desaparece al permutar el orden?

**Orden 3 — ¿Qué explicación rival, sesgo o mecanismo podría cambiar la conclusión?** ¿Es un fenómeno de programación televisiva, producción por lotes o una señal visual estable? ¿Qué fechas externas necesitamos?

**Modelo propuesto (M14):** Cadena de Markov de estados de motivos agregados, HMM opcional si datos lo permiten. **Por qué:** Investiga dependencia temporal sin requerir LSTM con 31 temporadas. **Dónde:** Research secuencias a partir de orden verificable.

**Ejercicio estadístico (distinto del modelo):** Permutación del orden dentro de temporada + intervalo para diferencias de transición vs prevalencia base.

**Contrato metodológico adicional (sin ejecutar):** O2 se activa cuando: CONDICIONAL: activar O2 solo si O1 documenta esta señal: Transiciones de motivos que superan un baseline de independencia. O3 se activa cuando: CONDICIONAL: activar O3 solo si O2 confirma esta señal: Si la dependencia se concentra en temporadas o se pierde al permutar el orden. **Hipótesis rival:** Secuencia de producción vs emisión y grupos de episodios planificados. **Baseline:** Transiciones IID según prevalencia marginal por motivo/estado. **Validación del modelo:** Permutación intratemporada preservando composición, no transferir orden de emisión a grabación. **Por qué el ejercicio estadístico:** Comparar con permutaciones del orden detecta si hay secuencia más allá del repertorio total. **Dónde:** Research / secuencia de episodios con orden validado. **Estimando:** probabilidad de transición de estados de motivos; unidad: par de episodios consecutivos; denominador: n transiciones válidas por temporada, no 403 independientes.

**Datos necesarios:** IDs de episodios y familias, calendario de emisión para validar orden.

**Visualización que cuenta la evidencia:** Matriz de transición y recorrido episodio→episodio con contraste permutado.

**Estado:** `PLAN_ONLY_TEMPORAL_ORDER_TO_VALIDATE`. **Advertencia:** Evitar asumir que orden de emisión equivale a orden de creación.

### BR-15 · ¿Qué paisajes reciben mejores calificaciones en IMDb?

**Metodología detallada:** [protocolo BR-15](../research/PROTOCOL_BR15_BR17.md#br-15).

*El mismo programa enseñó cientos de paisajes: ¿qué tenían en común los episodios mejor valorados?*

**Origen:** JC · **Por qué merece investigarse:** La valoración del público ofrece un criterio externo al catálogo. Permite preguntar si nieve, cabañas, agua, complejidad o rareza se asocian con la recepción del episodio, sin equipararla a calidad artística.

**Evidencia de partida (no resultado nuevo):** El catálogo contiene 403 episodios, 381 con GUEST=0 y 22 con GUEST=1; BR-07 ya documenta asociaciones compositivas. No se dispone aquí de ratings ni cobertura IMDb verificada. [o1_results.json](../research/results/o1_results.json#/BR-07) · [elements-by-episode.csv](../data/elements-by-episode.csv)

**Pregunta principal:** ¿Qué relación hay entre las calificaciones de IMDb de cada episodio y el contenido etiquetado de los cuadros?

**Orden 1 — ¿Qué vemos?** Verificar derechos, identificar la serie por ID de IMDb y enlazar temporada/episodio y título cotejado (nunca por título solo). Auditar 403/403 candidatos, faltantes, duplicados, discrepancias y número de votos. Con un snapshot fechado y permitido, comparar calificación por familia, cabaña–invierno, lago/río, diversidad y rareza, con n por motivo, intervalos y distribución de votos.

**Orden 2 — ¿Qué nos obliga a preguntar el primer hallazgo?** Si emergen diferencias reproducibles, ¿persisten al separar invitados, controlar temporada y cobertura, variar umbral de votos y usar una definición alternativa de rareza?

**Orden 3 — ¿Qué explicación rival, sesgo o mecanismo podría cambiar la conclusión?** Si persisten, ¿qué explicación rival sugieren popularidad, títulos, edición, reconocimiento de episodios y selección de usuarios de IMDb? Contrastar fuentes o cortes independientes si son autorizados.

**Modelo propuesto (M12):** Regresión supervisada Elastic Net (M12) para predecir averageRating; Random Forest regressor (M11) como challenger. **Por qué:** Predice la valoración agregada de un episodio no visto usando exclusivamente motivos del cuadro; compara regularización lineal y relaciones no lineales. La capacidad predictiva no demuestra causalidad ni calidad artística. **Dónde:** Gold episodio×rating autorizado → Research / recepción; estimación y evaluación separadas.

**Ejercicio estadístico (distinto del modelo):** Contrastes preespecificados de diferencias de calificación por motivo, con permutación bloqueada por temporada/autoría cuando sea viable, IC por bootstrap de temporadas y corrección BH para familias.

**Contrato metodológico adicional (sin ejecutar):** CONDICIONAL: activar O2 solo si O1 tiene enlace auditado, derechos y contrastes con cobertura suficiente y una asociación preespecificada estable; si no, documentar nulo o insuficiencia. CONDICIONAL: activar O3 solo si O2 conserva señal tras sensibilidad a votos, temporada y autoría, con fuente rival autorizada. **Hipótesis rival:** Quienes votan y qué episodios conocen no constituyen una muestra aleatoria; temporada, exposición, edición, títulos o invitados explican diferencias de recepción. **Baseline:** Media de ratings de entrenamiento (B0); diagnóstico separado de temporada/autoría (B1), y modelo motivos+contexto para señal incremental. Los predictores principales excluyen ID, título, votos, temporada y autoría. **Validación:** Validación externa leave-one-season-out, ajuste interno GroupKFold por temporada. MAE (principal), RMSE y R² OOF; comparar B0, M12 y M11 con bootstrap pareado por temporadas; diagnóstico B1/M12+contexto. Datos/rights y cobertura primero. Sin ratings disponibles ni entrenamiento ejecutado. **Por qué el ejercicio:** Evalúa diferencias de recepción entre motivos sin confundir ajuste predictivo con un contraste descriptivo; corregir búsqueda múltiple. **Dónde:** Research / recepción por familia; solo sobre episodios enlazados y permitidos. **Estimando:** diferencia en averageRating (escala IMDb) y mejora MAE frente a baseline; unidad: episodio; población: 403 candidatos; anfitrión primario e invitados separados; solo enlaces IMDb auditados con valor válido; denominador: n de episodios enlazados/403 y por subgrupo/motivo; numVotes se declara aparte; tiempo: fecha de snapshot IMDb, temporada/episodio de emisión; no calificación contemporánea al estreno.

**Datos necesarios:** CSV de episodios y familias; IMDb title.episode/title.basics para parentTconst, tconst, seasonNumber, episodeNumber y títulos; title.ratings para averageRating/numVotes. Snapshot, reglas de join, cobertura y licencia verificadas antes de descarga/uso; no scraping ni redistribución sin permiso.

**Visualización:** Dotplot de diferencias con IC y n, cobertura/votos por temporada, gráfico real vs predicho OOF y MAE por modelo con IC; inspector por EPISODE, solo datos permitidos.

**Estado:** `BLOCKED_EXTERNAL_RATINGS_RIGHTS_AND_JOIN` · PLAN_ONLY. **Advertencia:** IMDb agrega votos de usuarios y no representa a todos los espectadores ni al mérito del cuadro. Análisis primario con igual peso por episodio; votos como sensibilidad/indicador de cobertura, nunca tratar numVotes como observaciones independientes ni confundir popularidad con rating. No datos IMDb descargados ni resultados.

**Fuente documental:** [https://data.imdb.com/non-commercial-datasets/](https://data.imdb.com/non-commercial-datasets/) · Documentación oficial consultada 2026-11-29: tablas de episodios y ratings, identificadores y conteo de votos; acceso personal/no comercial sujeto a condiciones. No se verificó la cobertura de esta serie ni se concede licencia al proyecto.

### BR-16 · ¿Existe el paisaje más típico de Bob Ross, o nunca apareció en su programa?

**Metodología detallada:** [protocolo BR-16](../research/PROTOCOL_BR15_BR17.md#br-16).

*Elegir los elementos más frecuentes por separado no garantiza que juntos formen un paisaje real del catálogo.*

**Origen:** ADL · **Por qué merece investigarse:** En BR-07, cabaña–invierno aparece 28 veces frente a 11.96 esperadas y lago–río solo 3 frente a 42.64. Si las partes tienen afinidades y exclusiones, el promedio marginal puede ocultar la gramática global; esta pregunta contrasta la figura completa, no repite los 66 pares.

**Evidencia de partida (no resultado nuevo):** Coocurrencias archivadas BR-07 en 381 GUEST=0: 28 vs 11.96, y 3 vs 42.64 bajo independencia global. No se ha calculado un prototipo ni su soporte. [o1_results.json](../research/results/o1_results.json#/BR-07) · [associations.csv](../research/results/associations.csv)

**Pregunta principal:** ¿El prototipo construido por prevalencias individuales coincide con algún episodio, o las dependencias entre motivos producen un arquetipo marginal inexistente y perfiles conjuntos diferentes?

**Orden 1 — ¿Qué vemos?** Preespecificar representación primaria de 12 familias y prototipo modal Bernoulli (presencia si prevalencia >0.5; empate ausencia); mostrar número de motivos. Comparar con un prototipo de igual cardinalidad típica (mediana de motivos activos redondeada hacia abajo; seleccionar prevalencias top-k, desempate por ID) y con el perfil conjunto modal observado. Medir soporte exacto, distancias y episodios más cercanos; preservar 381 registros y sensibilidad 378.

**Orden 2 — ¿Qué nos obliga a preguntar el primer hallazgo?** Si el prototipo marginal es poco frecuente o ausente frente a su expectativa, ¿qué combinaciones conjuntas explican la discrepancia y se reproduce al cambiar representación o temporada?

**Orden 3 — ¿Qué explicación rival, sesgo o mecanismo podría cambiar la conclusión?** Si persiste la discrepancia, ¿es resultado de restricciones de composición o de etiquetas que se solapan, definición de familias y selección de obras? Contrastar diccionario y evidencia externa permitida.

**Modelo propuesto (M10):** Modelo Bernoulli log-lineal regularizado de interacciones. **Por qué:** Contrasta independencia de motivos con interacciones preespecificadas para asignar probabilidad a perfiles completos, en vez de describir solo afinidades de pares. **Dónde:** Gold 12 familias → Research / repertorio conjunto, sin sintetizar imágenes.

**Ejercicio estadístico (distinto del modelo):** Contraste de soporte del prototipo definido en entrenamiento en temporadas retenidas frente a un nulo de permutación intratemporada por columnas no redundantes; IC bootstrap por temporadas y sensibilidad a cardinalidad.

**Contrato metodológico adicional (sin ejecutar):** CONDICIONAL: activar O2 solo si O1 muestra discrepancia cuantificada entre soporte/distancia del prototipo marginal y perfil conjunto, con evidencia fuera de muestra. CONDICIONAL: activar O3 solo si O2 confirma discrepancia consistente tras cambiar cardinalidad, temporada y representación. **Hipótesis rival:** El perfil marginal puede resultar trivial o incompatible por diseño de etiquetas, rareza de perfiles multidimensionales, tamaño muestral o registros incompletos, no por reglas creativas. **Baseline:** Producto de Bernoullis marginales con suavizado; perfil de cardinalidad típica y frecuencia del perfil conjunto. No seleccionar definiciones tras mirar el holdout. **Validación:** CV leave-one-season-out; perfilar y ajustar dentro de entrenamiento; comparar log-score y cobertura de soporte en test, revisar 12 vs etiquetas no redundantes, 381 vs 378; controlar combinaciones no observadas. **Por qué el ejercicio:** Determina si una discrepancia del prototipo es mayor a la que producirían prevalencias, cardinalidad y cobertura, sin usar bondad del modelo como única prueba. **Dónde:** Research / soporte y distancias de perfiles completos. **Estimando:** soporte exacto, distancia Hamming/Jaccard al prototipo; log-score OOS; unidad: episodio y perfil binario; población: 381 episodios GUEST=0; sensibilidad 378, invitados por separado; denominador: n episodios de cada holdout y perfil; soporte n/N, no número de etiquetas; tiempo: temporada de emisión, no fecha de pintura.

**Datos necesarios:** CSV; definiciones de familias y dependencias estructurales; resultados BR-07 como antecedente, no como confirmación; 381 GUEST=0 y 378 como sensibilidad.

**Visualización:** Tres perfiles binarios lado a lado (marginal, cardinalidad típica y modal observado), soporte n/N y vecinos reales; adversarial: sensibilidad a representación y tamaño del perfil; inspector por EPISODE y discrepancias de etiquetas, sin dibujos sintéticos.

**Estado:** `PLANNED_DATA_FEASIBLE` · PLAN_ONLY. **Advertencia:** Perfil no observado en este catálogo no significa físicamente imposible, ni que Ross nunca lo pintara fuera de los episodios. Etiquetas dependientes pueden generar prototipos incompatibles por construcción.

### BR-17 · ¿Cuántos cuadros hermanos se distinguen por un solo motivo?

**Metodología detallada:** [protocolo BR-17](../research/PROTOCOL_BR15_BR17.md#br-17).

*Dos episodios pueden compartir casi todo lo que el catálogo observa, pero divergir en un motivo: ¿cuál hace la diferencia?*

**Origen:** ADL · **Por qué merece investigarse:** BR-09 encuentra grupos 236/106/36/3 y tres registros de 67 ceros alteran su interpretación. En lugar de forzar estilos discretos, una red local de cambios mínimos permite explorar qué distingue escenas similares, excepciones lago–río y cabañas sin afirmar gemelos visuales.

**Evidencia de partida (no resultado nuevo):** BR-09 O1 archivado: k=4 tamaños 236,106,36,3; S09E10/S15E04/S26E10 tienen 67 ceros registrados. BR-07: lago–río 3 vs 42.64. No se han medido pares de cambio mínimo. [o1_results.json](../research/results/o1_results.json#/BR-09) · [cluster_assignments.csv](../research/results/cluster_assignments.csv) · [associations.csv](../research/results/associations.csv)

**Pregunta principal:** ¿Cuántos episodios tienen un vecino que difiere en exactamente una etiqueta de contenido no redundante, qué motivo los separa y dónde ocurren esas alternativas compositivas?

**Orden 1 — ¿Qué vemos?** Predefinir etiquetas de contenido sin flags de autoría ni redundancias deterministas; usar Hamming (=1 discrepancia) y Jaccard como sensibilidad. Enumerar pares no ordenados por ID, perfiles idénticos aparte, vecinos más cercanos con todos los empates, n/N de episodios con al menos un vecino y motivos de diferencia; separar anfitrión/invitados y repetir 381/378.

**Orden 2 — ¿Qué nos obliga a preguntar el primer hallazgo?** Si hay episodios casi iguales, ¿se concentran los cambios mínimos en uno o pocos motivos o entre temporadas, después de controlar cuántas etiquetas tiene cada episodio?

**Orden 3 — ¿Qué explicación rival, sesgo o mecanismo podría cambiar la conclusión?** Si existe concentración reproducible, ¿las anotaciones, redundancias y títulos/escenas reutilizadas explican los cambios? Revisar un conjunto adversarial de IDs contra evidencia autorizada antes de hablar de cuadros visualmente hermanos.

**Modelo propuesto (M06):** Modelo de vecindad local por distancia Jaccard con umbral Hamming. **Por qué:** Identifica alternativas locales a una agrupación global y conserva casos reales; mide proximidad del repertorio anotado, no similitud pictórica física. **Dónde:** Gold etiquetas binarias no redundantes → Research / red de vecinos y atlas.

**Ejercicio estadístico (distinto del modelo):** Prueba de concentración de motivos de diferencia y cobertura de vecinos frente a permutaciones de swaps que preserven carga por episodio y frecuencias por etiqueta dentro de temporada; IC/remuestreo por temporada, no tratar pares dependientes como independientes.

**Contrato metodológico adicional (sin ejecutar):** CONDICIONAL: activar O2 solo si O1 cuantifica vecinos de distancia uno con soporte suficiente y una concentración de aristas susceptible de contraste. CONDICIONAL: activar O3 solo si O2 conserva una concentración más allá del nulo de márgenes y sensibilidad a granularidad y ceros. **Hipótesis rival:** Coincidencias por baja dimensionalidad, prevalencias, categorías redundantes, errores o anotación parcial, no por reutilización deliberada. **Baseline:** Frecuencia de pares de distancia uno bajo preservación de márgenes y carga; comparar proximidad Hamming y Jaccard sin sustituir métricas. **Validación:** Vecindad calculada sin ID/título como distancia; deduplicar pares, resolver empates explícitamente, sensibilidad etiqueta/familia y muestra 381/378, estabilidad al omitir temporadas y auditoría de casos. **Por qué el ejercicio:** Distingue una red de variantes locales inesperada de coincidencias mecánicas por densidad y frecuencia; pares comparten episodios y no son muestras independientes. **Dónde:** Research / red y distribución de cambios mínimos. **Estimando:** fracción de episodios con vecino de distancia 1 y distribución de motivos discrepantes; unidad: episodio, par no ordenado y etiqueta discrepante; población: 381 GUEST=0; sensibilidad 378 y 22 GUEST=1 separados si viable; denominador: n episodios elegibles para cobertura; n pares únicos a distancia 1 para composición de aristas; declarar ties; tiempo: temporadas de emisión; no cronología de las decisiones.

**Datos necesarios:** CSV de 403 episodios y ontología; IDs y temporadas; pertenencia a grupos existentes solo como contexto opcional; evidencia visual independiente únicamente con derechos.

**Visualización:** Red de vecinos de distancia uno (IDs) con aristas por motivo; ficha comparativa de dos episodios con marcas comunes y discrepantes. Adversarial: distribución de distancia, n/N y sensibilidad 381/378 y granularidad; no imágenes.

**Estado:** `PLANNED_DATA_FEASIBLE` · PLAN_ONLY. **Advertencia:** Una diferencia de etiqueta no equivale a una pincelada ni decisión deliberada; las familias pueden solaparse. No llamar a registros de ceros cuadros vacíos. No inferir proximidad espacial, fecha de creación ni causalidad.

### BR-18 · ¿Qué distingue a Bob Ross de otros pintores: es un outlier en alguna categoría?

*Un paisaje puede ser típico dentro de su programa y extraordinario frente a otros artistas, o justo al revés.*

**Pregunta principal:** ¿En qué motivos, combinaciones, diversidad compositiva o repetición de repertorio se sitúa Bob Ross en los extremos de distribuciones de pintores comparables, y qué diferencias persisten al controlar género, medio, periodo y procedencia?

**Motivación:** JC propone contrastar a Ross con otros pintores. BR-04, BR-09, BR-16 y BR-17 estudian rareza y estructura dentro del catálogo televisivo; no pueden responder singularidad entre artistas. Una comparación externa podría separar un lenguaje individual del formato didáctico. **Evidencia de partida:** CSV fijado: 403 episodios, 381 sin indicador de invitado y 22 invitados; etiquetas binarias, no imágenes ni inventario de toda su obra. No existe aún un corpus externo homologado, medición común ni resultado interartistas.

**Orden 1 — ¿Qué vemos?** Auditar fuentes y derechos; fijar antes de observar diferencias dos cohortes: pintores paisajistas de medio y periodo comparables (principal) y otros instructores/paisajistas de formato similar cuando haya cobertura (control de formato); el arte de otros géneros será solo contraste secundario estratificado. Construir una ontología común y verificar con doble anotación ciega al artista cuando sea posible. Definir obras distintas, versiones y duplicados; resumir por pintor prevalencias de motivos, afinidades preespecificadas, diversidad y repetición de repertorio ajustadas por tamaño de muestra. Comparar a Ross con la distribución de artistas, no con todas las obras agrupadas.

**Orden 2 — ¿Qué nos obliga a preguntar el primer hallazgo?** Si Ross presenta una diferencia extrema estable en O1, ¿persiste tras emparejar género, periodo, medio, fuente y número de obras por pintor, variar codificación y excluir casos incompletos, o se explica por la colección/producción del programa?

**Orden 3 — ¿Qué explicación rival, sesgo o mecanismo podría cambiar la conclusión?** Si la diferencia persiste con referencias independientes, ¿la contrastan otras colecciones o catálogos autorizados, y qué evidencia artística o de producción distingue una firma compositiva de un sesgo de selección o medición?

**Modelo propuesto (M05):** Isolation Forest sobre perfiles por artista con comparador multivariante robusto y percentiles. **Por qué:** Identifica singularidad multivariante cuando hay suficientes artistas comparables; mantener los percentiles por atributo para explicar el resultado sin confundir rareza con mérito ni comparar una obra con un artista. **Dónde:** Gold corpus homologado por obra y artista → Research / perfiles de artista, referencia sin Ross y contraste fuera de muestra.

**Ejercicio estadístico (distinto del modelo):** Contraste separado de diferencias de prevalencia ajustadas y percentiles/rangos empíricos respecto a artistas de referencia; bootstrap jerárquico artista→obra para intervalos, análisis de sensibilidad a remuestreo equilibrado y corrección BH sobre categorías previamente declaradas si procede. Reportar resolución de cola y no tratar obras del mismo pintor como independientes.

**Contrato metodológico adicional (sin ejecutar):** CONDICIONAL: activar O2 solo si O1 documenta un extremo bajo el umbral de cola y soporte predefinidos, con concordancia de anotación y cobertura suficientes, y autorización humana específica. CONDICIONAL: activar O3 solo si O2 sostiene la dirección y la magnitud ante emparejamiento y sensibilidad, y existen fuentes independientes autorizadas y una hipótesis rival contrastable. **Hipótesis rival:** La aparente rareza se debe a la serie televisiva, al género, al medio, a selección de museos o a un diccionario de motivos creado para Ross, no a una firma del artista. **Baseline:** Distribuciones descriptivas de artistas equiponderados, distancias a mediana robusta y percentil por atributo en la cohorte comparable; Isolation Forest solo como contraste si el número y cobertura de artistas bastan. **Validación:** Preespecificar muestra por artista y criterios de comparabilidad antes de medir; aspirar a >=50 artistas de referencia y >=10 obras comparables por artista para la cola superior del 5%, sin forzar un score si no hay cobertura. Ajustar transformaciones y modelo solo en artistas de referencia; estimar scores de referencia dejando fuera al artista evaluado, apartar Ross hasta la evaluación final; remuestrear obras equilibradas, sensibilidad 381/378, fuentes y granularidad. Auditar calidad y representatividad; si no se satisface el soporte, solo descripción con límites o abstención. **Por qué el ejercicio:** Cuantifica incertidumbre de los extremos y la variación intra/interartista independientemente del algoritmo de anomalías. Evita pseudorreplicación y descubrimientos por búsqueda indiscriminada. **Dónde:** Research / comparación entre artistas con estratos de género, época, técnica y fuente; no entrenamiento en el paquete de entrada. **Estimando:** percentil por categoría, diferencia de prevalencia/diversidad y score multivariante calibrado en referencias; unidad: perfil por artista derivado de obras/episodios homologables; población: Ross (381 episodios GUEST=0, sensibilidad 378) y cohorte predefinida de paisajistas comparables; otras cohortes por separado; denominador: n artistas elegibles por cohorte y n obras distintas por artista; informar cobertura, faltantes y unidad de remuestreo; tiempo: fecha o intervalo verificable de la obra/episodio; no equiparar emisión y ejecución.

**Datos necesarios:** CSV Ross y catálogos de obras externas de paisajistas con ID de artista/obra, fecha o rango, género, medio, fuente, cobertura y licencias verificadas; metadatos de museo/colecciones abiertas como candidatos por auditar, no fuentes confirmadas. Anotación común y muestra de calibración cruzada; imágenes solo si sus derechos permiten el uso. No confundir episodios con versiones físicas de una pintura.

**Visualización:** Forest plot/dotplot de percentiles y magnitud por motivo, distribución de perfiles a nivel artista con Ross destacado y bandas de incertidumbre, tabla de cobertura por colección/cohorte, ejemplos y contraejemplos autorizados. Sin gráficas numéricas hasta tener datos reales.

**Estado:** `BLOCKED_EXTERNAL_COMPARABLE_CORPUS` · PLAN_ONLY. **Advertencia:** PLAN_ONLY. No se comparará con «todos los pintores» ni se afirmará que Ross es excepcional, mejor o peor sin una población definida. Sesgo de supervivencia museística, selección de obras, época, género, medio, formato televisivo y anotación son rivales explícitos. Color, pincelada y técnica requieren medidas independientes autorizadas; la fama y la calidad artística no están observadas.

## Mapeo de las rutas antiguas: NO mostrar dos bloques

| Ruta antigua | Integración correcta en esta lista |
|---|---|
| A · Museo | `BR-12` como un escenario operativo, sin monetización inventada |
| B · Social/invitados | `BR-08` como contraste descriptivo con incertidumbre y selección |
| C · Clustering | `BR-09` y `BR-13` (evaluación adversarial de métricas) |
| D1 · Árboles | `BR-05` como primer resultado, no historia completa |
| D2 · Montañas/nieve | `BR-02` como pieza del legado y codificación, no simple conteo |
| E · ID engañoso | `BR-13` como contraste leakage, validación y modelos |

Las nuevas preguntas sobre enfermedad (`BR-01`), historia (`BR-03`), atípicos multiescala (`BR-04`), espontaneidad (`BR-06`), combinaciones (`BR-07`), paleta (`BR-10`), obras excluidas (`BR-11`) y secuencias (`BR-14`) tienen la **misma jerarquía editorial** que las heredadas; nunca crear sección «2B».

## Prioridad científica por lotes, no de modelos entrenados

**Lote de diseño inicial:** BR-01 (biografía/salud), BR-03 (evolución), BR-04 (atípicos), BR-05 (mito) y BR-09 (clusters). La siguiente IA debe investigar fuentes y escoger rutas por factibilidad real. 

**Lote de ampliación:** BR-07 (coocurrencias), BR-08 (invitados), BR-13 (leakage), BR-14 (secuencia).

**Lote nuevo de preguntas (29-11):** BR-15 recepción IMDb (bloqueada hasta derechos/enlace/verificación), BR-16 arquetipo marginal, BR-17 variantes mínimas. Priorizar diseños con datos disponibles; no activar nuevos análisis sin autorización.

**Lote adicional (03-12):** BR-18 singularidad interartista, primero factibilidad y corpus comparable; no ajustar modelos ni retener el cierre del episodio si no hay comparación defendible.

**Dependencias externas importantes:** BR-06, BR-10, BR-11 y BR-18, además de la fecha clínica/producción de BR-01.

**Modelo LSTM, RL, Optuna, riesgo colectivo:** consultar `discovery_labs/shared/model_catalog/MODEL_SET.md` para condiciones de elegibilidad. No forzarlos en Bob Ross sin datos/target/reward suficientes; figurar como opciones futuras en otros episodios.

## Requisitos para el primer HTML
El apartado **02 / Las preguntas de esta investigación** será UNA SOLA sección integrada que incluya las 18 opciones, filtros o tarjetas por tema y detalles de O1 + modelo + estadística + visualización + faltantes; O2/O3 quedan en el banco interno hasta sus gates. El prólogo debe narrar primero quién fue Bob Ross. El tema de enfermedad no puede quedar escondido en un detalle O3: `BR-01` es una investigación protagonista con advertencia de causalidad. La guía científica puede resumir técnicas, pero el banco estructurado es siempre `questions_master.json`.

**Gate:** Paquete de Entrada listo para revisión de preguntas; no guion/video hasta la aprobación explícita de `research_guide.html`.

**Ejecución del 19-11-2026:** [O1 y límites](../research/results/o1_results.json), [protocolo](../research/PROTOCOL.md), [síntesis DR-05a](../research/DR-05a.md). O2/O3 permanecen condicionales.
