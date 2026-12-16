# P03 · ¿Qué cuesta creerle a una regla?

«Aplaudo el cambio, pero no sé si acortó las colas». La regla marcó el verbo como efecto. Los dos lectores reconocieron la duda. Esta frase X083 permanece en revisión, y la razón del desacuerdo queda visible. **Usar P03 para ordenar objeciones. Mantener el control científico humano.**

[Objetivo de continuidad](NEXT.md) · [Protocolo](protocol.md) · [Resultados completos](report.json) · [Réplica](replication.json) · [Guía](../../science/SKILL.md) · [Seguimiento](https://github.com/jcval94/DataCollectionMov/issues/45)

## Ensayo inicial · 360 enunciados

Tres autores agentes independientes crearon tres bloques de 120 frases. Cada uno contiene 60 afirmaciones causales y 60 controles. Dos lectores agentes clasificaron por separado el mismo lote mezclado, sin etiquetas ni predicciones. El orden sigue la huella SHA-256 de cada enunciado. Se calificaron las decisiones contra la intención del autor. Los lectores discreparon en 3 de 360 etiquetas de clase. No hubo revisión humana, ajuste por prevalencia ni estimación de rendimiento en guiones reales.

|Método|Aciertos causales de 180|Falsas alarmas de 180|Precisión|Sensibilidad|
|---|---:|---:|---:|---:|
|Reglas originales|25|4|86.2%|13.9%|
|Reglas ampliadas|67|14|82.7%|37.2%|
|Lector 1|179|1|99.4%|99.4%|
|Lector 2|179|2|98.9%|99.4%|
|Al menos un lector|180|2|98.9%|100%|
|Reglas ampliadas o lectores|180|16|91.8%|100%|

La precisión de la unión fue 98.4%, 92.3% y 85.7%. El tercer lote empleó pares de vocabulario similar. No se alcanzó el 90% en todos los lotes. La regla ampliada elevó F1 de 0.239 a 0.513, pero omitió 113 positivos y quedó por debajo del 80% de sensibilidad. El resultado sobre las 40 frases conocidas mejoró de 6 a 20 positivos detectados, con una falsa alarma nueva. Es un conjunto de desarrollo. El resultado de transferencia tiene prioridad.

## Réplica · otros 120 enunciados

Se fijó una segunda prueba antes de revelar las etiquetas de otro autor. Mismos lectores y reglas. Las reglas ampliadas marcaron 12/60 positivos y dos negativos. Cada lector detectó los 60 positivos sin falsas alarmas. Las dos alertas exclusivas de reglas fueron X083 y X111, una duda y una opinión atribuida en disputa. La unión obtuvo 96.8% de precisión y 100% de sensibilidad. La cola prioritaria de lectores obtuvo 100% en ambas métricas. Esta réplica superó el criterio de priorización. No revierte el fallo inicial ni autoriza descartar alertas exclusivas de reglas. Los 120 casos siguen pendientes de revisión.

## Evidencia numérica

[Pruebas de expedientes](defects.cjs) cubre 60 alteraciones de 17 códigos en tres modos, con tres controles sin bloqueo indebido. Incluye revocación, origen simulado, duplicados por espacios, fuga, ajuste sobre prueba, multiplicidad, decisiones incompatibles y promesas. Se probaron además siete alteraciones del [recuento](../../science/recount.cjs) y un control limpio. Con dos positivos, diez observaciones y un faltante, el rango entre extremos sobre once elegibles es 2/11 a 3/11. Debe aclararse la selección antes de generalizar. Un extracto incompleto desde origen requiere cotejo externo.

## Reproducción

Desde esta carpeta, ejecutar `node test.cjs`, `node score.cjs` y `node score.cjs extra` con Node 24.24.0. Desde metodología se ejecuta también `node bench.cjs`. Los votos se guardan por posición junto al hash del paquete. Los códigos C, P, N y L indican atribución, promesa, negación de efecto y pregunta con presuposición. A, H, Q y T indican descripción, hipótesis o cautela, pregunta abierta y atribución ajena. U conserva la duda. El adaptador usa el enunciado completo como ancla y la glosa del código como razón. No son explicaciones individuales. El comando repite cálculos con votos congelados.

Pruebas iniciadas y terminadas el 16 de diciembre de 2026 CDMX. Sin contratación externa. No se midieron tokens ni costo interno. Sin acceso a casos privados ni cambios en Ross. Estado experimental. Las metas de calidad fallidas se informan por separado de la ejecución correcta de la regresión.
