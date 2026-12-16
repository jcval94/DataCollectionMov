# P02 · Filtro de interés antes de investigar

**Estado:** piloto editorial del 16 de diciembre de 2026. No modifica el recetario vigente, despliegues, criterios científicos ni el episodio Ross. [Ficha sintética](https://github.com/jcval94/DataCollectionMov/blob/8cd8b759719d87b94ae5bebd1482cd5cb78e3321/discovery_labs/shared/methodology/forge/committee/brief.json) · [Cinco diseños originales](https://github.com/jcval94/DataCollectionMov/blob/8cd8b759719d87b94ae5bebd1482cd5cb78e3321/discovery_labs/shared/methodology/forge/committee/QUESTIONS.md) · [Protocolo original](https://github.com/jcval94/DataCollectionMov/blob/8cd8b759719d87b94ae5bebd1482cd5cb78e3321/discovery_labs/shared/methodology/forge/committee/protocol.md).

## Dónde entra

Tema provisional → aprendizaje del presentador → **prueba corta de enfoque** → catálogo y preguntas (P02) → **filtro editorial dentro de E1** + viabilidad por separado → revisión humana → investigación autorizada.

No se agrega otra ronda ni cambia E2 o E3. Jake puede aplicar ambos filtros manualmente antes de exponer finalistas a JC. La documentación de contexto se conserva antes de la revisión. Cada pregunta anota **qué la disparó** (curiosidad, contexto, oportunidad del dataset o algoritmo) y **cómo la probaríamos**. No exigir que el algoritmo justifique un tema ni prohibir que lo inspire: PCA en Ross es un buen ejemplo de esa ruta.

### Prueba corta de enfoque (máx. 15 minutos)

Después del aprendizaje, escribir hasta tres preguntas en lenguaje común. Para cada una, completar: «A alguien que ______ le importaría porque ______». Proponer una escena o un caso que lo demuestre. No mirar resultados; solo está permitido revisar el significado, acceso y cobertura del esquema.

- **Seguir:** dos preguntas genuinamente distintas tienen una manera plausible de ponerlas a prueba; no deben ser la misma pregunta con algoritmos distintos.
- **Ampliar una vez:** hay una curiosidad concreta, pero falta un dato definido. Hacer una comprobación de escritorio de hasta 30 minutos: fuente, permiso, llave y muestra de cobertura. Sin descargas masivas, entrenamiento o costo no aprobado. Si no resulta, conservar la pregunta como condicionada y seguir solo con lo viable.
- **Aparcar el enfoque:** tras una reformulación, quedan menos de dos preguntas plausibles. Registrar si fue por falta de interés o por falta de evidencia y qué condición lo haría volver. No confundir aparcar un enfoque con descartar todo el tema. Un comodín surgido del catálogo puede volver a abrir un enfoque si cumple la misma prueba editorial.

### Filtro editorial en E1

Puntuar las tarjetas sin resultados ni trama elegida. Primer pase con contexto, pregunta, desenlaces y visual, pero sin nombre de algoritmo ni autor. Segundo pase con diseño para comprobar viabilidad. Un ejemplo hipotético debe rotularse como tal.

| Criterio | 0 | 1 | 2 |
|---|---|---|---|
| Claridad | No se puede reformular sin explicación | Se entiende con una aclaración | Se entiende a la primera y sin jerga |
| Interés humano | Solo es una curiosidad estadística | Hay una consecuencia, pero es indirecta | Se entiende a quién le importa y qué cambia |
| Desenlace, incluido el nulo | Sin sorpresa no queda historia | El nulo permite acotar una idea | Cualquiera de los dos desenlaces cambia una expectativa o una decisión concreta |
| Escena comprobable | Solo se promete una gráfica abstracta | Hay comparación, pero requiere preparación | Dos casos y su diferencia se pueden mostrar con una escena y una cifra |

Regla editorial: **≥6/8 y ningún 0**. Si falla solo por presentación, admitir una reescritura sin cambiar la pregunta científica; si falla por falta de motivo, archivar la pregunta, no maquillar el titular. Registrar una razón por cada 0 o 1. Mantener también el puntaje E1 que use el pipeline: este filtro no lo sustituye ni es un puntaje del hallazgo. No llenar cupos: máximo cinco finalistas para discutir, hasta tres para elegir.

Por separado, la viabilidad se registra como **diseñable con el esquema**, **condicionada** o **no contrastable**. En un dataset sintético «diseñable» nunca significa datos reales comprobados. Ningún puntaje habilita la ejecución, ni un resultado nulo es una mala calificación.

## Aplicación de escritorio: bibliotecas

El diseño ficticio describe 12 sucursales y 2 años. Cada fila es título × sucursal × día abierto. Sabemos cuántos ejemplares estaban disponibles **al abrir** y cuántos préstamos hubo **durante el día**. Incluye ceros para títulos presentes. No mide lecturas, demanda insatisfecha, reservas ni disponibilidad minuto a minuto. Los puntajes siguientes son un pase editorial informado por los comentarios de JC, no una repetición ciega ni una estimación de retención.

| Tarjeta | Claridad / Interés / Nulo / Escena | Resultado | Motivo |
|---|---|---|---|
| Original 1. El ganador que pierde al sumar | 0 / 0 / 1 / 2 = 3 | Archivar del video | La inversión es visual, pero no hay decisión que el podio resuelva y la pregunta no se entendió sin explicación. Puede quedar como control metodológico si una comparación real lo exige. |
| Original 2. Las cinco portadas del cartel | 1 / 0 / 1 / 1 = 3 | Archivar del video | El escenario pide entender una regla inventada antes de poder interesarse; encontrar un título anunciado no mide si alguien quisiera leerlo. |
| Original 3. Emparejar meses | 2 / 0 / 0 / 2 = 4 | Archivar | La revelación visual no justifica el tema; que el juego no funcione no cambia nada para el espectador. |
| Original 4. Préstamos simultáneos | 1 / 0 / 1 / 2 = 4 | Archivar | «Como si alguien hubiera dado una señal» insinúa coordinación que el registro no puede medir. Quitar la insinuación deja una coincidencia sin una consecuencia clara. |
| Original 5. Reloj y relámpago | 1 / 1 / 1 / 2 = 5 | Reescribir | La misma suma con dos calendarios sí engancha; la metáfora venía antes de explicar qué diferencia se estaba buscando. |
| A. Libros olvidados | 2 / 2 / 2 / 2 = 8 | Avanza en diseño | Contrasta lo que parece olvidado con lo que sí tuvo oportunidad de salir. |
| B. Realismo mágico | 2 / 2 / 1 / 2 = 7 | Condicionada | La comparación importa; no hay etiquetas fiables de subgénero en la ficha. |
| C. Fiebre de una semana | 2 / 2 / 1 / 2 = 7 | Avanza en diseño | Incluso si el ritmo se parece, muestra cuándo el total anual basta, y cuándo merece mirarse semana a semana. |

### A · ¿Cuál es el libro más olvidado de cada género, aunque casi siempre estuvo disponible?

**Disparador:** la idea de JC. **Prueba:** por género y título, contar días con al menos un préstamo entre los días-sucursal que abrieron con una copia disponible. Para O1, umbral provisional antes de ver resultados: al menos 60 días-sucursal elegibles en cada uno de dos semestres sucesivos y disponibilidad inicial en al menos 80 % de sus días de presencia. Mostrar ceros y empates; comparar con «los menos prestados» por total bruto y comprobar sensibilidad a 40/90 días y 70/90 % de disponibilidad. Si los últimos lugares cambian de semestre o no hay soporte, mostrar un grupo o no dar ganador. El alcance de «olvidado» se limita a préstamos registrados en días con copia al abrir, no al interés lector. **Escena:** dos lomos con 0 préstamos, uno disponible al abrir en 200 días-sucursal y el otro en 3 (ejemplo ficticio), seguido de la comparación real entre libros elegibles.

### B · ¿Se presta más el realismo mágico que el resto de la ficción comparable?

**Disparador:** la idea de JC, con referencia corregida porque el realismo mágico forma parte de la ficción. **Condición:** fuente con subgénero trazable y permiso de uso; la ficha no declara un ID bibliográfico. La llave obra/edición debe verificarse o incorporarse; no unir únicamente por texto del título sin desambiguación. Auditar una muestra de 30 títulos (positivos, cercanos y ambiguos); registrar doble revisión, concordancia, cobertura por sucursal y exclusiones. Para este piloto, no diseñar el contraste como principal si coinciden en menos de 24/30 etiquetas revisables o si la cobertura de clasificación de la muestra elegible es menor al 80 %. Si pasa, comparar días con préstamo por 100 días-sucursal con copia disponible al abrir, ajustando al menos por sucursal, periodo y número de copias, y mostrar incertidumbre. No equivale a efecto del género ni preferencia individual. **Escena:** dos estantes comparables con la misma cantidad de días con copia al abrir. Si no se consigue fuente, aparcar la pregunta, no sustituirla por una comparación distinta sin decirlo.

### C · ¿Qué libros tienen un boom de una semana y cuáles nunca dejan de salir?

**Disparador:** el comodín Isolation Forest de la #5, ahora contado desde los dos ritmos, no desde el modelo. **Prueba:** en una misma sede y año, emparejar libros con el mismo total anual (mínimo 8 para evitar historias dictadas por uno o dos préstamos), semanas elegibles y disponibilidad inicial comparables. Medir el porcentaje de préstamos de la semana pico y la proporción de semanas elegibles activas. Empezar con ese contraste simple, fijar los criterios en el primer año y probar en el segundo. Si no hay suficientes pares comparables, abstenerse; si el bosque no aporta un caso defendible que la comparación base omitió, dejarlo fuera. No atribuir un pico a viralidad, publicidad o recomendaciones. **Escena:** mismo total, 6 de 8 en una semana frente a 1 por semana durante 8 semanas (ejemplo ficticio).

**Veredicto:** seguir con bibliotecas, 2 diseños viables con el esquema, 1 pregunta condicionada. No se analizaron préstamos ni se entrenaron modelos. El resultado no valida el método para otros temas.

## Antes de adoptar como regla general

Hacer una comparación ciega en el siguiente piloto fuera de bibliotecas: mismo material de aprendizaje, tope de tiempo y máximo de tarjetas, con y sin filtro. Mezclar y quitar etiquetas de origen. Pedir por separado a dos lectores que expliquen cada pregunta en una frase y digan cuál sí querrían ver y por qué. Registrar tiempo, proporción entendida sin explicación, interés y vetos de datos; no contar una tarjeta no viable como éxito de producción. Pasar a default solo si mejora comprensión e interés sin más vetos de viabilidad ni trabajo adicional material. Mantener los comentarios editoriales separados de la aprobación científica.
