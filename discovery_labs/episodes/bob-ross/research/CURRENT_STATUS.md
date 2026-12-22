# Estado actual del Episodio Ross

Lee primero el [punto de entrada del episodio](../README.md). El corte de navegación del **22 de diciembre de 2026** distingue el estado científico, las propuestas históricas y la nueva dirección de montaje. No registra experimentos nuevos ni aprobación científica.

- **Fase 1 no aprobada.** La decisión global de [HF-02](../human_feedback/README.md) sigue pendiente; el [acta del 29 de noviembre](../human_feedback/HF-02/decisions/v03-2026-11-29.md) contiene permisos acotados, no una aprobación global. HF-03 (robustez) y HF-04 (aprobación de la guía) no se han iniciado. No se habilitan nuevas profundizaciones O2/O3, guion audiovisual ni producción.
- **Fuentes y fechas.** El [banco canónico de 18 preguntas](../entry_pack/questions_master.json) contiene diseños. El [registro del 19 de noviembre](execution_registry.json) documenta ejecuciones tempranas y el bloqueo de futuras O2; no enumera todos los resultados posteriores. Para ellos sigue el [corte del 5 de diciembre](PRIORITY_CLOSURE_2026-12-05.md) y la evidencia enlazada abajo. Las versiones antiguas de 14 preguntas y el [storyboard didáctico](../STORYBOARD.md) quedan como historial.
- **Dirección editorial actual.** La propuesta del lago fue descartada. La segunda ronda registró los votos de JC: fogata 5/5, temporada 32 4.8/5, PCA previo 4.5/5. Consultar [montaje propuesto de 12 minutos](../storytelling/APRENDIZAJE_03_MONTAJE_R02.md) y [plan de agentes](../../../video-plan/PLAN_ROSS_12_MIN.md). T23 documenta las pistas y prepara el alcance, T25 valida cuando corresponda; las decisiones humanas siguen separadas.

## Propuesta del lago (17 de diciembre de 2026) · archivo histórico descartado

**Propuesta para revisión interna · 17 de diciembre de 2026**

Bob Ross tomó clases de pintura mientras estaba destinado en Alaska. Años después, en el segundo episodio de *The Joy of Painting*, pintó una montaña de ese estado. La [descripción oficial de *Mt. McKinley*](https://www.youtube.com/watch?v=RInDWhYceLU) menciona árboles y un lago. El [catálogo](../data/elements-by-episode.csv) registra árboles, una cabaña, nieve y montaña. Sus dos columnas para lagos valen cero.

**¿Cuánto de la aparente repetición de Bob Ross viene de cómo describimos sus cuadros?** Podemos demostrar que la forma de contar cambia radicalmente la respuesta. Queda abierta la semejanza visual entre lienzos. El Smithsonian documenta incluso tres versiones físicas de *On a Clear Day* para un mismo episodio. [Contexto y fuentes](CONTEXT_BRIEF.md) · [Banco de 18 preguntas](../entry_pack/QUESTIONS_MASTER.md) · [Registro científico](execution_registry.json).

### Tres preguntas de la propuesta

#### 1. ¿Se puede visitar la montaña de Bob Ross?

El título identifica un referente real en Alaska. La investigación de [paisajes y fuentes](experiments/br02/README.md) no identifica el punto exacto desde el cual se ve la escena. Ahí entra el juego para el espectador. Si buscara este episodio filtrando por lagos, el sistema lo dejaría fuera. La discrepancia entre descripción y etiquetas basta para demostrarlo. En la [reproducción de catálogo](REVISION_VISUAL_AGUA.md) se distingue agua entre las orillas. La palabra «lago» viene de la descripción oficial.

#### 2. ¿Podrías distinguir cuatro paisajes con la misma descripción?

**Reto.** Hay árboles, montañas y un lago. ¿Qué episodio es? Los cuatro de abajo encajan exactamente en esa descripción al agrupar las etiquetas en 29 motivos. Al recuperar el detalle original, cada combinación de la tabla identifica a uno distinto dentro del grupo.

| Árbol anotado | Con marca de montaña nevada | Sin esa marca |
|---|---|---|
| De hoja caduca | *Autumn Mountains* · T1 E7 | *Quiet Inlet* · T3 E7 |
| Conífera | *Valley View* · T21 E1 | *Reflections of Calm* · T31 E1 |

Leer por fila permite cambiar solo la marca de nieve. Leer por columna cambia el tipo de árbol. La tabla describe anotaciones. El color, la disposición y el parecido visual quedan fuera de esa comparación.

**¿Es un caso aislado?** Para cada uno de los 381 episodios que el archivo clasifica sin invitado buscamos otro que difiera en exactamente una casilla. Al cambiar el vocabulario varían tanto las casillas como los pares posibles.

| Detalle que conserva el catálogo | Episodios con al menos un vecino a una diferencia | Proporción |
|---|---:|---:|
| 48 etiquetas de contenido originales | 186 de 381 | 48.8% |
| 29 motivos agrupados | 340 de 381 | 89.2% |
| 12 familias amplias | 380 de 381 | 99.7% |

Con 29 motivos, una simulación que conserva cuántos motivos hay por episodio y sus frecuencias por temporada dio en promedio 238.5 episodios con vecino. Observamos 340. Hay estructura en el catálogo incluso frente a esa referencia. Con 12 familias, la ventaja sobre el azar baja a 3.13 puntos porcentuales. El 99.7% por sí solo sería un cierre engañoso. [Método, simulación y sensibilidades](experiments/br17/README.md).

#### 3. ¿Qué tienen en común los tres episodios con lago y río?

En los mismos 381 registros, si las dos etiquetas se combinaran al azar respetando su frecuencia en cada temporada, esperaríamos unas 38 coincidencias. Aparecen tres. *Misty Waterfall*, *Splashes of Autumn* y *Mountain Lake Falls* comparten una tercera etiqueta, **cascada**.

**¿Qué pasa si empezamos por los 131 registros con lago?** Ninguno de los 125 sin cascada lleva la etiqueta de río. Entre los seis con cascada la llevan tres. En las reproducciones de *Splashes of Autumn* y *Mountain Waterfall* se ve agua tranquila sobre una caída y espuma debajo. Solo la primera lleva la etiqueta de río. En *Mountain Lake Falls* la caída queda sin confirmar en el encuadre disponible. [Comparar los diez ejemplos y sus fuentes](REVISION_VISUAL_AGUA.md).

La guía televisiva atribuye *Mountain Lake Falls* a Steve Ross. Al apartarlo siguen siendo dos coincidencias frente a 36.91 esperadas en 380 registros. La cascada es una pista para revisar cómo se nombró el agua. Tres casos no establecen una regla de composición. [Casos y comparación](experiments/br07/README.md) · [Créditos y sensibilidad](PRIORITY_CLOSURE_2026-12-05.md).

### Cierre recomendado para JC

Volver a la montaña de Alaska. Ahora el espectador sabe por qué una búsqueda puede perder un lago y por qué cuatro registros pueden volverse indistinguibles. **El catálogo sí repite combinaciones. Cuánto se repiten depende de qué detalles decidimos conservar.** La intención de Ross y la similitud visual quedan abiertas.

El ejemplo del arbusto pasa al material de apoyo. Mantendría los agrupamientos y el análisis de componentes principales como apéndice técnico. Las calificaciones y la comparación con otros artistas quedan fuera de esta propuesta por falta de datos comparables. No se abren investigaciones nuevas.

**Decisión pendiente.** Elegir si esta secuencia sostiene el episodio. Los permisos de auditoría previos siguen vigentes con su alcance original. Esta propuesta no aprueba la investigación ni activa el guion o la producción.

[Verificación independiente de los ejemplos](verify_editorial_examples.py) · Ejecutar `python3 research/verify_editorial_examples.py` desde la carpeta del episodio. Comprueba el registro de Alaska, las cuatro combinaciones, las coberturas con 48 y 29 variables y las dos comparaciones de agua. La simulación y la cobertura con 12 familias proceden del estudio archivado.

## Historial de integración posterior al 5 de diciembre

- [#41](https://github.com/jcval94/DataCollectionMov/pull/41) archivó los módulos. Al cotejar los 93 archivos de #30, #33, #35, #36 y #37 contra [main](https://github.com/jcval94/DataCollectionMov/tree/65a0a839cbaaf0c030adbd4bd3e0c98ee44980e7), todos coincidieron por SHA de blob. Se cerraron esos PR sin duplicar los cambios.
- #20 incorporó siete archivos históricos. Se conservaron el banco y el registro vigentes. #31 y #32 integraron la auditoría de agrupamientos y las comprobaciones de fuentes de calificaciones, sin autorizar material privado ni entrenamiento con calificaciones reales.
- [#34](https://github.com/jcval94/DataCollectionMov/pull/34) incorporó la auditoría visual y el [acta de las tres decisiones de JC](../human_feedback/HF-02/decisions/v03-2026-11-29.md). La [prueba integrada](https://github.com/jcval94/DataCollectionMov/actions/runs/49917218317) pasó. El acta conserva los límites de la auditoría, las búsquedas documentales y la sincronización privada.
- [Prueba específica de #59](https://github.com/jcval94/DataCollectionMov/actions/runs/49922760091) sobre `20eb854` con el arnés aislado de #40. En [main antes del ajuste](https://github.com/jcval94/DataCollectionMov/actions/runs/49922213288) BR-17 mostraba las tablas de respaldo pero rechazaba tres gráficas por omitir el ID entre los campos permitidos. Además el arnés abría mal la pestaña del atlas. Tras corregir ambos problemas pasaron 22/22 verificaciones en Chromium a 360 y 1280 px, incluidas activación por teclado, tacto emulado a 360, descargas CSV (67 filas en BR-07 y 19 en la selección de BR-17) y selección efectiva de S07E06 y S01E01 en el atlas. Sin sincronización del lector ni cambios a los resultados.

## Actualización del 05-12-2026 · cierre de prioridades

[Decisiones, resultados y sensibilidad de autoría](PRIORITY_CLOSURE_2026-12-05.md). BR-16/17: cerrar O1 para el relato actual, sin promover O2. BR-03: O1 descriptivo ejecutado. BR-07: evidencia descriptiva suficiente, interpretación artística condicionada; S29E06 se documenta como discrepancia de autoría y se analiza en sensibilidad. BR-02-GEO concluye su ronda documental; BR-09/PCA conserva auditoría provisional, BR-18/15 siguen bloqueadas. El mapa anterior de ramas y su corte del 03-12 se conserva como procedencia histórica. No se infiere HF-02 ni aprobación científica.

## Archivo de revisión del 3 de diciembre

La tabla refleja las ramas en esa fecha. Para el estado actual, consultar el resumen inicial; los estados de PR de esta tabla no se actualizaron.

| Referencia | Estado verificado | Qué existe y qué no se debe concluir |
| --- | --- | --- |
| [#28 · Guía V5 e integración](https://github.com/jcval94/DataCollectionMov/pull/28) | Fusionado | Infraestructura visual compartida, guía integrada y revisión humana v02. Integración técnica, no aprobación de los resultados. |
| [#29 · Laboratorio BR-09](https://github.com/jcval94/DataCollectionMov/pull/29) | Fusionado | Complemento reconstruido con trazabilidad. No se recuperaron los bytes del parche original ni se incorpora la rama científica #20. |
| [#30 · PCA](https://github.com/jcval94/DataCollectionMov/pull/30) | Borrador abierto | Auditoría de componentes principales archivados y protocolo de redundancias; faltan 43 archivos enumerados en el manifiesto original. No es una nueva ejecución validada ni una publicación de resultados. |
| [#31 · Agrupamiento multialgoritmo](https://github.com/jcval94/DataCollectionMov/pull/31) | Borrador abierto | Estudio acotado, autorizado solo para BR-09; los resultados se entregaron en privado. Revisar evidencia y artefactos privados antes de promover o publicar. |
| [#32 · Calificaciones BR-15](https://github.com/jcval94/DataCollectionMov/pull/32) | Borrador abierto; modelado bloqueado | TVmaze empata 403 posiciones pero tiene 0 calificaciones numéricas; 21 discrepancias de título quedaron en cuarentena. No hay snapshot IMDb autorizado ni entrenamiento con ratings reales. No sustituir ratings por rankings o interacciones sin redefinir la pregunta. |
| [#33 · Asociaciones BR-07](https://github.com/jcval94/DataCollectionMov/pull/33) | Borrador abierto | Descripción de pares, excepciones y tríos. Revisar primero la anotación lago–río y sus contraejemplos; no adelantar inferencia de segundo orden. |
| [#34 · Auditoría integrada y HF-02 v03](https://github.com/jcval94/DataCollectionMov/pull/34) | Borrador abierto; aceptación técnica privada documentada | La [corrida integrada](https://github.com/jcval94/DataCollectionMov/actions/runs/46355748152) reporta 30/30 comprobaciones y 136 descargas, incluido HF-02 a 360/1280 px. El PR y su acta documentan la sincronización autorizada del **mismo lector privado**, versión 6. No certifica versiones posteriores, accesibilidad universal ni aprobación científica. |
| [#35 · Paisajes BR-02](https://github.com/jcval94/DataCollectionMov/pull/35) | Borrador abierto | Revisión documental de candidatos; distingue referente, compatibilidad y composición no identificada. No demuestra vistas exactas ni prevalencia. |
| [#36 · Arquetipo BR-16](https://github.com/jcval94/DataCollectionMov/pull/36) | Borrador abierto; análisis inicial ejecutado | El criterio primario no respalda un arquetipo compositivo excepcional. Candidato para cerrar como resultado negativo informativo, no para profundizar automáticamente. |
| [#37 · Cuadros hermanos BR-17](https://github.com/jcval94/DataCollectionMov/pull/37) | Borrador abierto; análisis inicial ejecutado | La magnitud cambia al cambiar la representación de motivos. Candidato didáctico para enseñar por qué una etiqueta no equivale a similitud visual. No inferir estilos. |
| [#20 · Rama científica histórica](https://github.com/jcval94/DataCollectionMov/pull/20) | Borrador abierto; no fusionar por arrastre | Material auditado, no sustituto de artefactos faltantes ni de aprobación específica. Mantener separado. |

## Nueva pregunta del 03-12-2026

BR-18 (propuesta por JC): ¿en qué categorías compositivas Bob Ross resulta atípico frente a pintores comparables? [Diseño canónico](../entry_pack/QUESTIONS_MASTER.md). Está bloqueada por falta de un corpus externo comparable y licenciado; no es un resultado ni una activación del checkpoint. Primero estudiar factibilidad; si no hay una cohorte defendible, conservarla como extensión futura y cerrar el episodio con la evidencia existente.

## Límites explícitos

- **HF-02**, la decisión humana global sobre qué merece una segunda investigación, sigue pendiente. El acta de v03 documentó permisos estrechos de auditoría, búsqueda de fuentes y sincronización privada condicionada; no aprobó el episodio.
- **O2/O3**, profundizaciones de segundo/tercer orden, no quedan activadas por este mapa. O2 histórica permanece retenida; cualquier O2 nueva requiere su permiso explícito aplicable. No redistribuir resultados privados, pinturas, clips o material con derechos no resueltos.
- **HF-03/HF-04**, revisión de robustez y aprobación de Fase 1, no están aprobados. Storytelling audiovisual y producción continúan bloqueados; un merge, una prueba exitosa o un lector sincronizado no son sus puertas de aprobación.

Para otros episodios: [checklist de traspaso interdisciplinario](../../../shared/templates/RESEARCH_HANDOFF_TEMPLATE.md). El checklist no sustituye la [plantilla de revisión humana](../../../shared/templates/HUMAN_FEEDBACK_CHECKPOINT_TEMPLATE.md).
