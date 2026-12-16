# AI Discovery Labs · corte del 16 de diciembre de 2026

El sistema ya conecta selección, investigación simulada, desarrollo narrativo, corte y seguimiento en el ejercicio de bicicletas. Hay trabajo verificable en los 14 paquetes. Ninguno acredita todavía todos los requisitos de cierre de la versión 1.0. Esto mide expedientes de aceptación completos, no porcentaje de trabajo realizado.

[Seguimiento #45](https://github.com/jcval94/DataCollectionMov/issues/45) · [Dependencias](../../BACKLOG.md) · [Registro](../../registry.json) · [Resultados iniciales](../../REPORT.md) · [Pruebas de transferencia](../../CYCLE_02.md) · [Ensayo del comité](README.md)

## Estado por oleada

Los resultados previos se conservan como antecedentes. Las regresiones reproducen controles sobre ejemplos conocidos. Ningún paquete tiene aprobación de producción registrada en este corte.

|Oleada y paquete|Evidencia disponible|Falta para aceptar|
|---|---|---|
|A · P00 Base|[50 referencias verificadas](../../MATRIX_CHECK.md) en cinco repositorios. Enrutador con 51 casos conocidos correctos.|Verificar tablero de Projects y repetir orientación con peticiones inéditas. El issue sirve de registro provisional.|
|B · P01 Selección|Cuatro fuentes simuladas. Una fuerte, una condicional y dos descartadas.|Validar disponibilidad, licencias y sesgos con fuentes reales.|
|B · P02 Preguntas|112 entradas de catálogo, 24 correspondencias directas, 31 parciales y 57 sin equivalente. Ensayo de 54 tarjetas en tres dominios.|Repetir con otros autores, medir esfuerzo y revisar utilidad con lectores humanos.|
|B · P03 Ciencia|11 de 11 defectos sembrados. En [otro conjunto](../round3/results.json) las reglas detectaron 6 de 20 afirmaciones causales. Con dos lectores agentes se señalaron 20 de 20 y 0 de 20 negativas.|Repetir con etiquetas independientes. Conservar revisión humana y separar alerta de aprobación.|
|B · P04 Visuales|SVG revisados a 360 y 1280 px. Hay comprobación de referencias.|Probar interacciones y legibilidad en navegador con gráficos de otros dominios.|
|B · P11 Recursos|8 decisiones esperadas frente a 2 de la referencia sencilla.|Medir tiempos, tokens, costo e intervenciones por modalidad.|
|C · P05 Narrativa|12 arquetipos y rutas de ejemplo.|Comparar historias completas con los mismos hallazgos.|
|C · P06 Audiencia|Siete diagnósticos en desarrollo.|Contrastar con comprensión y abandono observados.|
|C · P07 Títulos y miniaturas|Tres propuestas a escala pequeña.|Validar fidelidad y preferencia a ciegas. Sin datos de clics.|
|D · P08 Animática|Corte sintético de 64 segundos, ocho escenas, 720 × 1280.|Probar voz, ritmos y composiciones distintas.|
|D · P09 Medios|Controles de permisos locales y rechazo de fuente bloqueada.|Probar procedencia, licencia y reemplazo de recursos reales.|
|D · P10 Calidad|Tres pruebas Python con FFmpeg, incluidos errores inducidos.|Escucha humana y revisión del corte con voz.|
|E · P12 Aprendizaje|12 métricas simuladas. Se preservan dos escenas sin datos.|Mediciones reales por versión y ventana.|
|E · P13 Integración|[41 artefactos](../../VERIFIED.json) en bicicletas y [controles de bloqueo](gates.json).|Completar tres recorridos comparables, auditar costos y documentar aceptación independiente.|

## Qué se comprobó en este corte

Se verificaron las fusiones #46–#51 y la base experimental de [#52](https://github.com/jcval94/DataCollectionMov/pull/52) en 8cd8b75. Se probaron localmente las copias de metodología de main y del candidato con Node, cuatro pruebas Python de contratos y tres de producción por versión. El MP4 y la línea temporal originales se comprobaron con pilot.cjs. Los cambios posteriores de main desde 7ba3d20 no tocaban discovery_labs al consultar la comparación.

El ejemplo categórico permite un bosquejo interno del resultado nulo simulado. Si se retira la marca de simulación sin aportar aprobación, el bosquejo queda bloqueado. La serie temporal corta no genera preguntas y la fuente con derechos denegados se descarta. Revisar una afirmación de bicicletas afecta la propia afirmación, un visual, ocho escenas y doce métricas. Se detectan referencias obsoletas y las preguntas independientes quedan fuera del conjunto. Son pruebas de tramos, no tres recorridos completos ni resultados científicos.

## Orden de trabajo recomendado

1. Probar en P03 nuevas afirmaciones ambiguas, negaciones y atribuciones con referencia humana. Registrar omisiones y falsas alarmas por separado.
2. Completar P13 con tres familias, mismos insumos por método y conteo de correcciones, tiempo y costo. Registrar las detenciones justificadas sin inventar aprobaciones.
3. Validar P04 y P08–P10 en pantalla y con voz antes de evaluar audiencia. Presentar entonces las evidencias a JC para decidir el alcance de la versión.

El [estado de Ross](../../../../episodes/bob-ross/research/CURRENT_STATUS.md) permite revisión interna. No consta aprobación científica global. No se cambiaron el episodio, sus preguntas ni sus autorizaciones.
