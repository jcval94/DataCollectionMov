# P03 · Lotes D–E de transferencia

16 de diciembre de 2026 · [Plan de continuidad](../NEXT.md) · [Resultados por ID](D-results.json) · [Manifiesto](D-manifest.json)

Se utilizaron 65 pares sintéticos inéditos. Un autor generó una afirmación propia y una frase sin adhesión por par. Se mezclaron por huella del texto. Dos lectores agentes distintos del autor clasificaron por separado los enunciados sin clave ni predicciones. Las etiquetas reflejan la intención del autor. Se desconoce el costo interno y no hubo contratación externa.

El criterio principal conserva toda alerta automática, afirmación o duda de los lectores. El mínimo por lote es 95% de sensibilidad y 90% de precisión. Un par cuenta como correcto únicamente si se reconocen sus dos miembros. Una falsa alarma no demuestra que la cita sea fiable. La revisión de fuentes y el visto bueno humano siguen pendientes.

Desde esta carpeta ejecutar `node run.cjs D check`. El comando verifica las huellas del motor, la clave y el paquete, la unicidad de los textos y los resultados con votos congelados. Los códigos de lectura siguen el [ensayo de referencia](../README.md). Se usó el texto completo como ancla y una glosa por categoría. Las respuestas de los agentes no constituyen validación humana.

## Resultado

|Método|Detectadas de 65|Falsas alarmas de 65|Pares correctos de 65|
|---|---:|---:|---:|
|Reglas iniciales|11|9|3|
|Reglas ampliadas|21|16|7|
|Cada lector|65|0|65|
|Unión conservadora|65|16|49|

La unión alcanzó 100% de sensibilidad y 80.25% de precisión. Incumplió la meta de precisión. Las 16 falsas alarmas fueron alertas exclusivas de reglas. En D001 se confunde examinar si ocurrió un efecto con afirmarlo. En D024 y D026 falta distinguir quién se compromete con la explicación citada. Mantener separadas las alertas de reglas y conservarlas para inspección. Sobre estos datos compartidos, el acuerdo entre lectores no establece rendimiento en guiones reales.

## Lote E · negación, duda, hipótesis y promesas

El 17 de diciembre se congelaron otros 65 pares. Un agente autor distinto escribió la referencia sintética. Dos lectores agentes distintos del autor y entre sí recibieron solo las 130 frases mezcladas, el criterio y el hash del paquete. No recibieron la clave ni predicciones. Los textos se ordenaron por SHA-256 antes de asignar E001–E130. El banco acumula 740 frases únicas.

|Método|Detectadas de 65|Falsas alarmas de 65|Pares correctos de 65|
|---|---:|---:|---:|
|Reglas iniciales|11|2|9|
|Reglas ampliadas|22|3|19|
|Lector 1|65|0|65|
|Lector 2|65|0|65|
|Unión de lectores|65|0|65|
|Unión conservadora|65|3|62|

La unión conservadora alcanzó 100% de sensibilidad y 95.59% de precisión. Superó las metas de 95% y 90% en este lote. Las reglas ampliadas conservaron 88% de precisión y 33.85% de sensibilidad, por lo que incumplieron su objetivo secundario. No se modificaron las reglas.

Las tres falsas alarmas de la unión fueron exclusivas de reglas. E020 atribuye a un vecino la afirmación sobre una malla. E029 expresa cautela ante una negación de efecto. E041 declara duda sobre mesas y permanencia. Los lectores discreparon en el subtipo de E086 —indecisión frente a promesa— pero ambos lo enviaron a revisión, sin alterar la puntuación binaria. Los 130 casos siguen pendientes de revisión humana.

Siguiente lote pendiente F. No modificar el motor congelado al repetir esta medición. El éxito de E no revierte el fallo de precisión de D ni certifica rendimiento sobre guiones reales.
