# Episodio Ross · estado de cierre y ruta de revisión

**Corte verificado en GitHub: 3 de diciembre de 2026.** Bob Ross llevó a la televisión una técnica de pintura que permite hacer un paisaje en minutos. Este episodio de AI Discovery Labs usa el catálogo de 403 episodios de *The Joy of Painting* para preguntar qué patrones aparecen en sus motivos y cuánto dependen de las etiquetas con las que fueron registrados. El reto ya no es acumular modelos: es elegir qué contar sin confundir una etiqueta del catálogo con una observación de la pintura.

**Resumen:** la guía V5 y el laboratorio base ya están en `main`; la auditoría visual de la siguiente versión y los estudios acotados existen en ramas de revisión. Ya hubo una prueba integrada de navegador y una sincronización autorizada del lector privado. No hay aprobación científica global: esta página **orienta la revisión** y no modifica el [registro canónico de ejecución](execution_registry.json), los resultados, las decisiones humanas ni el lector.

La [auditoría de las 18 preguntas](QUESTION_CLOSURE_AUDIT.md) distingue respuestas acotadas, límites y próximos pasos; incluye el origen del pendiente geográfico BR-02-GEO y del PCA.

## Actualización del 05-12-2026 · cierre de prioridades

[Decisiones, resultados y sensibilidad de autoría](PRIORITY_CLOSURE_2026-12-05.md). BR-16/17: cerrar O1 para el relato actual, sin promover O2. BR-03: O1 descriptivo ejecutado. BR-07: evidencia descriptiva suficiente, interpretación artística condicionada; S29E06 se documenta como discrepancia de autoría y se analiza en sensibilidad. BR-02-GEO concluye su ronda documental; BR-09/PCA conserva auditoría provisional, BR-18/15 siguen bloqueadas. El mapa anterior de ramas y su corte del 03-12 se conserva como procedencia histórica. No se infiere HF-02 ni aprobación científica.

## Mapa de evidencia: repositorio → revisión → aprobación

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

Para compatibilidad, los handoffs fechados se conservan. Cuando describen al lector v3, piden ejecutar por primera vez la prueba integrada o llaman a BR-16/17 «solo protocolo», se refieren al estado de ese momento o de `main`, no al estado combinado con las ramas actuales. Los hallazgos de borrador no se convierten en contenido de `main` por estar enlazados aquí.

## Nueva pregunta del 03-12-2026

BR-18 (propuesta por JC): ¿en qué categorías compositivas Bob Ross resulta atípico frente a pintores comparables? [Diseño canónico](../entry_pack/QUESTIONS_MASTER.md). Está bloqueada por falta de un corpus externo comparable y licenciado; no es un resultado ni una activación del checkpoint. Primero estudiar factibilidad; si no hay una cohorte defendible, conservarla como extensión futura y cerrar el episodio con la evidencia existente.

## Qué haría primero

1. **Cerrar la revisión técnica, sin repetirla por inercia.** Usar el [PR #34](https://github.com/jcval94/DataCollectionMov/pull/34) y su evidencia como referencia de la versión privada probada. Para cambios posteriores, probar solo los módulos/contratos afectados y sus enlaces a 360/1280. El lector privado no se mueve en esta actualización documental.
2. **Preparar un borrador de cierre con dos arcos, no ocho.** Recomiendo «qué patrones de motivos parecen sorprendentes y cuándo se deshacen al cambiar de etiquetas»: contrastar BR-07 con BR-17; usar BR-16 como resultado negativo, BR-02 como contrapunto documental y BR-09/PCA solo según alcance y evidencia aprobados. Revisar los borradores por módulo con datos, códigos, derechos, límites y prueba de navegador donde falte; no fusionarlos todos para armar la historia.
3. **Llevar al siguiente checkpoint solo decisiones que cambian el cierre.** Confirmar si BR-07/BR-17 sostienen el arco final; si BR-09/PCA va al cuerpo o a un apéndice privado; y si BR-15 se congela hasta obtener una fuente compatible con cobertura. La descripción de este punto no sustituye el acta ni marca respuestas.

## Límites explícitos

- **HF-02**, la decisión humana global sobre qué merece una segunda investigación, sigue pendiente. El acta de v03 documentó permisos estrechos de auditoría, búsqueda de fuentes y sincronización privada condicionada; no aprobó el episodio.
- **O2/O3**, profundizaciones de segundo/tercer orden, no quedan activadas por este mapa. O2 histórica permanece retenida; cualquier O2 nueva requiere su permiso explícito aplicable. No redistribuir resultados privados, pinturas, clips o material con derechos no resueltos.
- **HF-03/HF-04**, revisión de robustez y aprobación de Fase 1, no están aprobados. Storytelling audiovisual y producción continúan bloqueados; un merge, una prueba exitosa o un lector sincronizado no son sus puertas de aprobación.

Para otros episodios: [checklist de traspaso interdisciplinario](../../../shared/templates/RESEARCH_HANDOFF_TEMPLATE.md). El checklist no sustituye la [plantilla de revisión humana](../../../shared/templates/HUMAN_FEEDBACK_CHECKPOINT_TEMPLATE.md).
