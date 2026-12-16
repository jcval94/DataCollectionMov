# ¿Qué pregunta conservarías si solo vieras el mapa?

**15 de diciembre de 2026 · Piloto experimental** · [Seguimiento](https://github.com/jcval94/DataCollectionMov/issues/45) · [Orientación de agentes](router/SKILL.md)

«¿Qué sensor parece normal en el mapa completo y rarísimo entre sus vecinos?» permite pasar de una vista general a una anomalía local. Antes de interpretar el contraste hay que comprobar densidad de vecinos, calibración y estabilidad al cambiar de escala. Es una propuesta sin resultados. Se probaron sensores urbanos, sonómetros, transporte y pasillos ficticios. Ningún modelo entrenado ni episodio modificado.

## Decisión

Mantener P02 como ayuda para la exploración y P03 como segundo lector. Prohibido inferir aprobación de CI o de puntuaciones. El enrutador integrado en AGENTS.md indica qué leer, qué entrada falta, salida y control local. No ejecuta órdenes. Usa el registro existente y mantiene las aprobaciones humanas fuera de su alcance.

### P02 · Cobertura y creatividad se evaluaron por separado

Se añadieron ocho diseños de redes y ocho espaciales con cuatro comodines por dominio. En el [primer control](evaluation/first-pass.json) la versión de #50 pasó 4 de 6 porque se abstenía en los cuatro negativos y no generaba propuestas en los dos perfiles válidos. El piloto cubrió 6 de 6. El revisor detectó que se hablaba de transbordos en un museo y cuadras en un campus. Se retiraron esos supuestos.

Un agente generó cinco preguntas por dominio sin ver el módulo, con un prompt convencional. El módulo eligió cinco por dominio. Se mezclaron las veinte con semilla 354962 en Python. Dos revisores agentes, sin conocer la clave ni haber visto las preguntas, puntuaron los enunciados por separado. Conocían el proyecto. [Criterios previos](evaluation/criteria.md) · [Preguntas](evaluation/panel.json) · [Evaluador 1](evaluation/reader1.json) · [Evaluador 2](evaluation/reader2.json) · [Clave](evaluation/key.json).

|Dominio|A convencional, puntos sobre 40|B módulo, puntos sobre 40|Decisión|
|---|---|---|---|
|Temperatura urbana|31 y 32|35 y 34|Seguir probando. Ventaja descriptiva de 7.5 puntos porcentuales.|
|Red dirigida|35 y 36|32 y 31|Reformular. Desventaja de 10 puntos y un mismo error crítico detectado dos veces.|

El ítem 8 preguntaba a quién dejaba atrás la mejora promedio. Solo hay tiempos entre nodos. La versión corregida compara minimizar la media con reducir el percentil 90 del tiempo medio por origen. Las notas pertenecen a los textos anteriores. Una ejecución por brazo, sin equiparar generación libre y selección determinística, sin repetición, sin jueces humanos ni medición de retención. No sumar puntos para esconder el fallo. No constituye el ensayo completo de compare.cjs.

### P03 · Un filtro lingüístico puede pasar sus ejemplos y omitir promesas nuevas

La pregunta de evaluación es si el narrador afirma una relación causal. Una pregunta abierta, una hipótesis o una cita sin respaldo del narrador no son afirmaciones positivas. La política de revisión también objeta negaciones categóricas y exige verificar citas por separado. Ello puede producir discrepancias legítimas. Las entradas declaradas de cinco diseños de identificación se revisan por completitud y versión, sin autenticar evidencia.

|Conjunto|F1 anterior|F1 del candidato|Interpretación|
|---|---:|---:|---|
|[32 casos iniciales](evaluation/first-pass.json)|23.1%|78.8%|13 verdaderos positivos, 4 falsas alarmas, 3 omisiones. Precisión de 76.5% bajo el umbral del 80%.|
|[Los mismos 32 tras ajuste](evaluation/retest.json)|23.1%|97.0%|Regresión conocida. No mide generalización.|
|[Otros 32 casos](evaluation/transfer-results.json)|11.1%|72.0%|9 aciertos positivos y 16 negativos. Ninguna falsa alarma y 7 omisiones. Sensibilidad 56.25%, inferior al 80%.|

El segundo conjunto independiente quedó congelado antes de su primera medición. No se retocó el clasificador después de conocerlo. Ejemplo omitido: «Si pintas el techo de blanco, tu recibo de luz bajará a la mitad». En la próxima ronda, pedir a un lector independiente que extraiga intervención, resultado y alternativa contrafactual sin ver las alertas. Comparar ese pase contra el filtro solo en frases nuevas. Mantener la revisión humana sin excepciones. Los mínimos de regresión en CI detectan deterioro de ejemplos ya publicados. No sustituyen el criterio de promoción de 80% de precisión y sensibilidad y mejora de al menos 0.10 en F1.

### Orientación

Primera ejecución de enrutamiento en [34 solicitudes](router/holdout.json), 27 aciertos. Tras la primera corrección, 13 aciertos en [17 solicitudes nuevas](router/transfer.json). Los errores incluyeron fuga descrita como información del futuro, historia con hallazgos, localización de un clip y retención de YouTube. Tras ajustar los patrones, 51/51 en los casos vistos. Revisión futura con solicitudes compuestas, negaciones e instrucciones incompletas. ID explícito preferido con alcance conocido. Sin autorización implícita.

## Reproducir desde discovery_labs/shared/methodology

```sh
node router/index.cjs 'Revisa si se coló información del futuro entre los predictores'
node forge/index.cjs --network --md
node forge/index.cjs --geo --md
node holdout.cjs
node transfer-test.cjs
node evaluation/score.cjs
node bench.cjs
python -m unittest discover -s ../validators/tests
```

Para comparar con la versión original, extraer discovery_labs/shared/methodology del commit 9b8d5a7efec4b1e2df739fad3e91bb6e7177cced en otro directorio y pasar la ruta absoluta de esa carpeta como argumento de holdout.cjs. Verifica hashes antes de cargar el código. Usar solo un checkout de confianza. Los resultados históricos del primer pase se conservan como instantánea. Las pruebas actuales no reconstruyen versiones intermedias descartadas.

## Tercera ronda · ¿cuándo aporta valor otro lector?

**Decisión experimental.** Conservar la lectura independiente y replicar con temas y revisores diferentes. No exigir dos agentes en cada episodio a partir de este resultado. En este conjunto el segundo agente no encontró errores adicionales.

«La fama de la pintora nació de aquella exposición en Bogotá» atribuye un efecto sin decir “causó”. Es una frase ficticia. El detector no la señaló y ambos lectores sí. Las etiquetas indican lo que afirma el narrador, nunca la verdad de la relación.

|Método|Aciertos causales / 20|Falsas alarmas / 20|F1|
|---|---:|---:|---:|
|Reglas congeladas|6|0|46.2%|
|Agente forge|20|0|100%|
|Agente story|20|0|100%|
|Cualquier alerta o duda|20|0|100%|

El agente production redactó 40 frases sintéticas equilibradas con etiquetas antes del diagnóstico. El integrador barajó con semilla 79203 y ocultó las etiquetas y el filtro. Dos agentes distintos recibieron la misma consigna de lectura en una pasada. El coordinador vinculó sus respuestas al hash del lote y ejecutó la comparación. Las 14 discrepancias son entre reglas y agentes. Ambos lectores son modelos de la misma familia, ya conocían el proyecto y no constituyen un panel humano. No se descartan sesgos compartidos con el generador, huellas de estilo ni efectos de una muestra pequeña. Se excluyeron preguntas dirigidas y negaciones categóricas. Costos desconocidos. Ninguna extrapolación a guiones completos.

[Protocolo previo](evaluation/round3/blind_protocol.md) · [Frases](evaluation/round3/blind.json) · [Respuestas justificadas](evaluation/round3/reviews.json) · [Resultados](evaluation/round3/results.json) · [Uso](science/SKILL.md).

Ejecutar `node evaluation/round3/test.cjs` desde metodología para recalcular sobre las respuestas guardadas y probar entradas inválidas. No se relanzan agentes. Una réplica deberá reservar otras frases y medir un solo lector frente a dos, incluyendo costo, incertidumbre y desacuerdos. El criterio de réplica se superó. La aprobación científica sigue separada.
