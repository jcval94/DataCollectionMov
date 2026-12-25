# P03 · Lotes D–G de transferencia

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

Al cierre de E, el siguiente lote pendiente era F. No modificar el motor congelado al repetir esta medición. El éxito de E no revierte el fallo de precisión de D ni certifica rendimiento sobre guiones reales.

## Lote F · gráficas, subtítulos y guiones

El 18 de diciembre se reservaron 65 pares antes de puntuar. Un agente autor distinto escribió bloques inéditos de dos o tres frases para gráficas, subtítulos y guiones. Los 130 textos se mezclaron por SHA-256. Dos lectores agentes distintos del autor y entre sí recibieron únicamente el paquete, el criterio y su huella; no recibieron clave ni predicciones. El banco acumula 870 frases únicas.

|Método|Detectadas de 65|Falsas alarmas de 65|Pares correctos de 65|
|---|---:|---:|---:|
|Reglas iniciales|30|2|28|
|Reglas ampliadas|40|7|33|
|Lector 1|65|0|65|
|Lector 2|65|1|64|
|Unión de lectores|65|1|64|
|Unión conservadora|65|8|57|

La unión conservadora alcanzó 100% de sensibilidad y 89.04% de precisión. Cumplió sensibilidad, pero incumplió por poco el mínimo de 90% de precisión; el lote F no supera la meta conjunta. Las reglas ampliadas alcanzaron 61.54% de sensibilidad y 85.11% de precisión, por debajo de su objetivo secundario. No se modificaron las reglas ni los textos después de puntuar.

Siete falsas alarmas fueron exclusivas de reglas: F038, F039, F091, F096, F099, F129 y F130. Comparten lenguaje de sucesión, comparación o pregunta explícitamente limitada por confusión o falta de control. F078 fue la única falsa alarma de lectores: pregunta si las estaciones generaron viajes o redistribuyeron los existentes, sin afirmar una de las explicaciones. Los 130 casos siguen pendientes de revisión humana. La separación por sesiones y entradas demuestra el procedimiento empleado, no autentica identidad ni certifica independencia humana.

## Lote G · dominios independientes y español de México

El 19 de diciembre se reservaron 65 pares antes de puntuar. Un agente autor distinto escribió 130 textos sintéticos en 19 dominios con contrastes de asociación frente a causalidad y lenguaje coloquial moderado de México. Dos lectores agentes distintos del autor y entre sí recibieron únicamente el paquete mezclado, el criterio y la huella; no recibieron clave ni predicciones. El banco llegó a 1,000 frases únicas.

|Método|Detectadas de 65|Falsas alarmas de 65|Pares correctos de 65|
|---|---:|---:|---:|
|Reglas iniciales|32|0|32|
|Reglas ampliadas|38|2|36|
|Lector 1|65|0|65|
|Lector 2|65|0|65|
|Unión de lectores|65|0|65|
|Unión conservadora|65|2|63|

La unión conservadora alcanzó 100% de sensibilidad y 97.01% de precisión; G superó las dos metas del lote. Las reglas ampliadas alcanzaron 58.46% de sensibilidad y 95% de precisión, por lo que incumplieron su objetivo secundario de sensibilidad. G073 describe asociación entre tutorías y fracciones; G086 describe un cambio pequeño posterior a una barrera de flores. Ambas fueron alertas exclusivas de reglas. No hubo errores binarios de los lectores.

La separación por sesiones y entradas documenta el procedimiento empleado, pero no autentica identidad ni certifica independencia humana. Los 130 casos de G, como los demás lotes de transferencia, quedan pendientes de revisión humana. No se ajustaron reglas, umbrales ni textos después de puntuar.

## Cierre de transferencia

La [auditoría final](../FINAL_AUDIT.md) conserva los fallos de D y F. En D–G, la unión detectó 260/260 positivos y produjo 29 falsas alarmas: 100% de sensibilidad y 89.965% de precisión. No alcanza la meta global de 90%, aunque el redondeo a una decimal pudiera ocultarlo. E y G superaron ambas metas; D y F no.

