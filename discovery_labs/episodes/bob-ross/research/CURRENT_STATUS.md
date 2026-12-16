# Bob Ross · qué podemos contar con los datos

**Corte del 16 de diciembre de 2026.** El Smithsonian conserva tres versiones físicas de *On a Clear Day*. En cambio, el catálogo registra una fila por episodio. Esa diferencia abre la pregunta del episodio. **Si dos cuadros comparten casi todas sus etiquetas, ¿se parecen a simple vista?** [Historia y fuentes](../CONTEXT_BRIEF.md) · [Banco de 18 preguntas](../entry_pack/QUESTIONS_MASTER.md) · [Registro de ejecución](execution_registry.json).

## Dos pistas para la revisión interna

1. **¿Por qué casi nunca aparecen juntos un lago y un río?** En los 381 episodios sin invitado según el CSV, las etiquetas coinciden tres veces frente a 37.53 esperadas si sus frecuencias se conservaran por temporada y se combinaran al azar. Las tres incluyen cascada. S29E06 figura como obra de Steve Ross en la guía de APT, aunque el CSV no lo marca. Al apartarlo quedan dos casos frente a 36.91 esperados. Conviene mostrar los contraejemplos y explicar cómo se anotó el agua antes de atribuir una intención al pintor. [BR-07](experiments/br07/README.md) · [Comprobación de autoría](PRIORITY_CLOSURE_2026-12-05.md).
2. **¿Un arbusto hace diferentes a dos cuadros?** *A Walk in the Woods* y *Lazy River* difieren solo en la etiqueta de arbustos entre 29 motivos. Con ese vocabulario, 340 de 381 episodios tienen al menos un vecino que difiere en un motivo. Al reagrupar en 12 familias son 380. El diccionario cambia lo que detectamos. Para hablar de semejanza visual hace falta contrastar las pinturas con fuentes autorizadas. [BR-17](experiments/br17/README.md) · [S01E01](visualization/atlas/index.html#observation=S01E01) · [S02E10](visualization/atlas/index.html#observation=S02E10).

**Recomendación editorial pendiente de JC.** Abrir con los dos cuadros y dejar los lagos y ríos como segunda pista. Mantener BR-09/PCA en el apéndice de revisión hasta resolver la evidencia pendiente. Conservar BR-15 congelada mientras no haya calificaciones autorizadas y suficientes. Es un borrador interno, sin aprobación de guion o publicación.

## Qué cambió desde el 5 de diciembre

- [#41](https://github.com/jcval94/DataCollectionMov/pull/41) archivó los módulos. Al cotejar los 93 archivos de #30, #33, #35, #36 y #37 contra [main](https://github.com/jcval94/DataCollectionMov/tree/65a0a839cbaaf0c030adbd4bd3e0c98ee44980e7), todos coincidieron por SHA de blob. Se cerraron esos PR sin duplicar los cambios.
- #20 incorporó siete archivos históricos. Se conservaron el banco y el registro vigentes. #31 y #32 integraron la auditoría de agrupamientos y las comprobaciones de fuentes de calificaciones, sin autorizar material privado ni entrenamiento con calificaciones reales.
- [#34](https://github.com/jcval94/DataCollectionMov/pull/34) incorporó la auditoría visual y el [acta de las tres decisiones de JC](../human_feedback/HF-02/decisions/v03-2026-11-29.md). La [prueba integrada](https://github.com/jcval94/DataCollectionMov/actions/runs/49917218317) pasó. El acta conserva los límites de la auditoría, las búsquedas documentales y la sincronización privada.
- [Prueba específica de #59](https://github.com/jcval94/DataCollectionMov/actions/runs/49922760091) sobre `20eb854` con el arnés aislado de #40. En [main antes del ajuste](https://github.com/jcval94/DataCollectionMov/actions/runs/49922213288) BR-17 mostraba las tablas de respaldo pero rechazaba tres gráficas por omitir el ID entre los campos permitidos. Además el arnés abría mal la pestaña del atlas. Tras corregir ambos problemas pasaron 22/22 verificaciones en Chromium a 360 y 1280 px, incluidas activación por teclado, tacto emulado a 360, descargas CSV (67 filas en BR-07 y 19 en la selección de BR-17) y selección efectiva de S07E06 y S01E01 en el atlas. Sin sincronización del lector ni cambios a los resultados.

## Actualización del 05-12-2026 · cierre de prioridades

[Decisiones, resultados y sensibilidad de autoría](PRIORITY_CLOSURE_2026-12-05.md). BR-16/17: cerrar O1 para el relato actual, sin promover O2. BR-03: O1 descriptivo ejecutado. BR-07: evidencia descriptiva suficiente, interpretación artística condicionada; S29E06 se documenta como discrepancia de autoría y se analiza en sensibilidad. BR-02-GEO concluye su ronda documental; BR-09/PCA conserva auditoría provisional, BR-18/15 siguen bloqueadas. El mapa anterior de ramas y su corte del 03-12 se conserva como procedencia histórica. No se infiere HF-02 ni aprobación científica.

## Archivo de revisión del 3 de diciembre

La tabla refleja las ramas en esa fecha. Para el estado actual, consultar el corte de arriba.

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
