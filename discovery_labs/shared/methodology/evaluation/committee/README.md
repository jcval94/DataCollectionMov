# ¿Mejora la pregunta si se reparten las ideas entre tres autores?

[Estado P00–P13](STATUS.md) · [Diseño previo](design.md) · [Esquemas sintéticos](cases.json) · [Instrucciones](task.md) · [Resultados y clave](results.json)

**Mantener el comité como opción experimental.** Ganó dos temas y superó el mínimo por tema sin defectos críticos finales. Su ventaja fue de 2.5 puntos porcentuales, la mitad del mínimo exigido. Sin el videojuego el saldo cambia de signo, de +3 a −1 punto bruto.

|Tema|A · un autor|B · tres autores|Diferencia B − A|
|---|---:|---:|---:|
|Panadería|36/40|34/40|−2|
|Cámaras de meteoros|35/40|36/40|+1|
|Videojuego|33/40|37/40|+4|
|Total|104/120 (86.7%)|107/120 (89.2%)|+3|

El contraste más útil aparece al separar las notas del juez. El comité ganó en novedad (28 frente a 21 sobre 30) y narrativa (30 frente a 26). Perdió en rigor (23 frente a 28) y claridad (26 frente a 29). La rúbrica asigna el mismo peso a las cuatro dimensiones. Con un lector final, estas diferencias orientan el siguiente ensayo.

«¿Cuántos récords sobreviven si todos reciben un solo boleto?» ilustra la aportación del comité. Sortear un intento por jugador conservando los fallos permite preguntar qué parte del podio resiste al igualar oportunidades. El autor individual propuso «¿Gana el atajo por partidas y pierde por jugadores?». Cambiar la ponderación sin cambiar de jugadores ofrece una explicación comprobable. Ambas obtuvieron 8/8. Son preguntas sin respuesta observada.

A recibió un veto previo y B dos. Ambos llenaron 15 lugares. El refutador asignó nueve grupos distintos por lote en los seis lotes. No detectó ventaja en diversidad por ese criterio. A produjo 2,030 palabras y B 2,241 (+10.4%) según el contador del ensayo. Ninguna tarjeta excedió 110. La cuota fue igual en propuestas, el esfuerzo no se pudo equiparar.

**Siguiente contraste propuesto.** Comparar un autor, comité y comité con edición científica final bajo presupuesto medido. Reservar casos y jueces nuevos, repetir cada tema y comprobar si se conserva la novedad sin perder rigor. No aplicar esta variante de forma predeterminada todavía.

## Qué se comparó

Cuatro agentes generaron 54 propuestas, sin ejecutar modelos ni observar resultados. En cada dominio A encargó las nueve a un solo agente y B repartió tres a cada uno de otros tres agentes. Se rotó el autor de A. Se fijaron las mismas tres vías, el mismo sorteo y la misma cuota de tarjetas. Para probar A con el motor de #52 se dieron tres alias técnicos al mismo autor. El motor de producción permanece intacto.

Dos revisores independientes recibieron las 54 tarjetas mezcladas por huella y sin autor ni modalidad. El [primero](veto.json) agrupó objetivos, objetó y vetó. El [segundo](rank.json) asignó 0–2 a intriga, desenlace incluso nulo, visual y prueba. Se ordenó por puntuación E1 con pesos 15, 15, 10 y 10 y desempate por identificador. El motor descartó vetos, criterios en cero y repeticiones antes de ocupar hasta cinco lugares. Un [tercer agente](judge.json) evaluó las finalistas reordenadas y renombradas sin conocer el brazo ni las notas previas. El estilo puede delatar un autor.

Cada finalista suma hasta ocho puntos por claridad, novedad, rigor y potencial narrativo. Una vacante o defecto crítico vale cero. El umbral previo para ampliar la prueba del comité exige ganar al menos dos temas, mejorar cinco puntos porcentuales en total, obtener 34/40 en cada tema y cero críticos finales. Las objeciones previas y los defectos finales se cuentan aparte.

## Reproducción

Desde esta carpeta, con Node 24.24.0 y sin paquetes adicionales, ejecutar `node test.cjs`. El comando compara la selección, el cómputo y las detenciones con los archivos guardados. Para inspeccionar las entradas de los jueces en Linux, `node run.cjs blind` y `node run.cjs finals` escriben /tmp/stage1.json y /tmp/stage2.json. El archivo results.json enlaza F con Q. Las decisiones y notas por brazo están en runs. La prueba repite el cálculo sobre juicios congelados, sin generar una segunda opinión. Desde metodología, usar `node bench.cjs`, `python -B -m unittest discover -s ../validators/tests` y `python -B production/test.py` (requiere FFmpeg).

Inicio y cierre del ensayo el 16 de diciembre de 2026, CDMX. Hubo una interrupción de cuota antes de completar la primera revisión. Se regeneró el paquete con las mismas propuestas guardadas. No se contrató ningún servicio. No se midieron tokens, latencia activa, costo interno ni versión exacta de cada modelo. Los lectores fueron agentes y pueden compartir sesgos. Tres esquemas con un pase por brazo no permiten extrapolar a otras familias ni medir retención. Se evalúa el reparto de autoría con revisión compartida. Queda pendiente el contraste contra un prompt sin revisión.
