# ¿Qué se pierde al contar solo préstamos?

Bibliotecas ficticias · O1 · Preguntas sin investigar

Una copia puede salir en préstamo el mismo día que vuelve. Una foto del estante al abrir puede dejar fuera parte de la historia. Elige hasta tres preguntas para discutir.

Los préstamos no acreditan lectura. El registro no identifica personas ni demanda insatisfecha.

## 1. ¿Puede un libro ganarle a otro en cada biblioteca y perder cuando juntamos las cifras?

Dos portadas compiten por el mismo escaparate. Basta cambiar cómo sumamos los días en cartelera para que la medalla pueda cambiar de manos.

**En pantalla** — Dos columnas de lomos por sucursal. Cada lomo representa un día y se ilumina si hubo préstamo. Apilar los lomos por título en una sola barra proporcional y después mover un control para igualar el peso de cada sucursal.

**Si no aparece el efecto** — Si el podio aguanta la suma, conoceremos la estabilidad del ranking ante dos formas concretas de ponderar el catálogo.

**Objeción del revisor** — Las distintas fechas de presencia cambian los pesos. Un mismo título participa en muchos pares y vuelve dependientes las inversiones.

<details><summary>Diseño y límites</summary>

Por año, para cada par de títulos del mismo género tomar solo sedes con al menos 60 días abiertos de presencia de cada título y exigir al menos tres sedes comunes. En cada sede calcular por título los días con préstamo divididos entre sus días de presencia, incluidos los ceros. Medir la fracción de todos los pares elegibles en que un título supera estrictamente al otro en cada sede y queda por debajo al sumar sus respectivos numeradores y denominadores entre esas mismas sedes. Empates cuentan en el denominador y no como inversión.

M04 · Sobre los conteos anuales de días activos por título y sede en la tabla agregada, proponer un beta-binomial con distribución común por género y sede para estabilizar tasas pequeñas y comprobar qué inversiones sobreviven al suavizado. Mantener el recuento descriptivo sin modificar. Tratar la dispersión temporal aparte.

**Contraste independiente** — Remuestrear bloques de cuatro semanas de calendario simultáneamente en toda la red para construir un intervalo del 95 % de la fracción de inversiones entre los pares originales. Registrar réplicas sin soporte y no tratar como independientes los pares que comparten títulos.

**Referencia** — Dar idéntico peso a cada sede para ambos libros. Una ventaja estricta en todas las sedes debe conservarse al promediar así.

**Validación** — Congelar reglas antes del primer año. Repetir el cálculo en el segundo, informar cuántos pares conservan elegibilidad y contrastar con tasas restringidas a fechas simultáneas, donde la inversión debe desaparecer. Examinar bloques de dos y ocho semanas.

**Supuestos** — Presencia significa ejemplares_inicio mayor que cero. Cada título tiene identificador y género estables. Los calendarios pueden diferir entre libros. El contraste mide actividad observada por día de presencia, no demanda, lecturas ni igualdad de oportunidades.

**Qué lo refutaría** — Ningún par elegible invierte la ventaja con los datos brutos del segundo año. Una inversión con idénticas fechas y sedes para ambos títulos indicaría error de cálculo.

**Criterio del autor** — Detener si no hay pares elegibles, si se confunden ediciones o si faltan filas de presencia sin préstamos. Omitir el intervalo si más del 5 % de las réplicas pierde algún denominador.

**Condición adicional del revisor** — Suspender y auditar si persiste una inversión con fechas y sedes idénticas para ambos títulos.

</details>

## 2. Si solo cupieran cinco portadas en un cartel para las doce bibliotecas, ¿ganarían los cinco libros más prestados?

Un cartel compartido puede destacar títulos que casi nunca están disponibles juntos. ¿Qué cambiaría si importara poder encontrar al menos uno al abrir?

**En pantalla** — Dos carteles junto a doce ventanas. Al pasar cada fecha, iluminar las sucursales que abrieron con alguna de sus cinco portadas disponible. Mostrar cierres en gris.

**Si no aparece el efecto** — Si ambos carteles cubren casi lo mismo, una regla tan sencilla como contar préstamos podría bastar para este objetivo concreto.

**Objeción del revisor** — El óptimo puede favorecer libros disponibles que nadie pide. La cobertura solo valora encontrar una portada.

<details><summary>Diseño y límites</summary>

Diferencia en puntos porcentuales entre dos carteles fijos en la fracción de aperturas con al menos un título anunciado disponible. Denominador por sede, días abiertos del segundo año con inventario completo. Promediar las doce proporciones con igual peso. Ausencia de un título del catálogo local cuenta como no disponible.

M21 · En Research, resolver una cobertura máxima binaria en el primer año. Elegir cinco títulos distintos del catálogo conjunto para maximizar el promedio por sede de aperturas cubiertas. Una variable por título y otra por apertura limitada por la suma de títulos elegidos disponibles. Desempatar lexicográficamente. Comparar ambos carteles sin modificarlos en el año siguiente. Es un escenario de selección retrospectiva, sin efecto de anunciar los libros.

**Contraste independiente** — Intervalo del 95 % para la diferencia emparejada de cobertura del segundo año mediante 2000 remuestreos de bloques de cuatro semanas consecutivas, sincronizados entre sedes y estratificados por semestre. Recalcular denominadores por sede en cada réplica para conservar cierres.

**Referencia** — Cinco títulos con más préstamos totales de la red en el primer año y el mismo desempate.

**Validación** — Congelar ambos carteles antes de acceder al segundo año. Reportar también la peor sede y sensibilidad a bloques de ocho semanas. Conservar títulos retirados para medir el riesgo de que cambie el catálogo.

**Supuestos** — Identidad estable del título entre sedes. Se conoce el calendario completo a partir de días con filas de inventario. Los bloques capturan la dependencia principal. No se supone que los cinco títulos gusten ni que el cartel altere préstamos.

**Qué lo refutaría** — Una diferencia de cobertura nula o negativa en el segundo año contradice la ventaja propuesta para el cartel de cobertura.

**Criterio del autor** — Detener si hay menos de cinco títulos, si un día sin registros puede ser tanto cierre como pérdida de inventario o si la optimización no certifica el máximo en el presupuesto fijado. No vender un candidato aproximado como ganador.

**Condición adicional del revisor** — Detener si no se distingue catálogo ausente de registro perdido o no se certifica el máximo.

</details>

## 3. Si tapamos las fechas, ¿podrías emparejar los meses de dos años mirando solo qué libros salieron prestados?

Es un juego de memoria con doce parejas. Un libro que casi nunca figura entre los favoritos podría ser justo la pista que distingue diciembre de julio.

**En pantalla** — Veinticuatro tarjetas con los lomos de los libros marcados. Trazar un hilo hacia el mes más parecido y voltear cada pareja para revelar las fechas. Dejar visibles los empates.

**Si no aparece el efecto** — Puede haber meses parecidos dentro de un año sin que la misma huella regrese al siguiente. Dos años no bastan para establecer una tradición.

**Objeción del revisor** — La longitud del mes puede revelar la fecha. Doce rotaciones no permiten declarar significación al 5 %.

<details><summary>Diseño y límites</summary>

Número de meses del segundo año cuyo perfil tiene menor distancia de Jaccard al mismo mes del primero que a cualquiera de los otros once, dividido entre doce. Los empates cuentan como fallos. Calcular también el cambio al retirar el decil superior de títulos por préstamos del primer año.

M06 · En Research, formar doce perfiles binarios por año que indiquen si cada título registró algún préstamo en la red durante ese mes. Usar únicamente títulos presentes con ejemplares al inicio en al menos una sede cada día de servicio de la red durante los dos años. Buscar el vecino más cercano del primer año para cada mes del segundo, con reemplazo. Jaccard evita premiar ceros conjuntos. Es emparejamiento retrospectivo de calendarios, sin pronóstico.

**Contraste independiente** — Prueba exacta de fase. Rotar circularmente las etiquetas del segundo año por los doce desplazamientos posibles y comparar la fracción de aciertos alineada con esa distribución incluyendo la rotación original. Preservar el orden interno. La mínima probabilidad unilateral es 1/12, por lo que solo sirve para graduar indicios, no para declarar significación al 5 %.

**Referencia** — Una etiqueta de mes uniforme e independiente por tarjeta tendría un acierto esperado de uno entre doce. Contrastar además con la variante sin los títulos más prestados.

**Validación** — Definir perfiles sin fechas como atributos. Usar el primer año como referencia y revelar las etiquetas del segundo solo al puntuar. Repetir igualando días de servicio por mes y retirando cada sede por turno. La comparación sin superventas es secundaria.

**Supuestos** — El nulo exige fases equiprobables y un ciclo aproximadamente circular. Los días de apertura, festivos y disponibilidad pueden dar pistas ajenas al contenido. Restringir a títulos persistentes limita la interpretación a ese catálogo.

**Qué lo refutaría** — Que la alineación real no supere la mediana de las rotaciones contradice la idea de un calendario reconocible por su mezcla de títulos.

**Criterio del autor** — Abandonar si hay perfiles vacíos, si quedan menos de veinte títulos persistentes o si todos los meses de referencia tienen el mismo perfil.

**Condición adicional del revisor** — Abandonar si hay perfiles vacíos o indistinguibles. No atribuir el acierto al contenido si desaparece al igualar días.

</details>

## 4. ¿Hay libros que salen el mismo día en varias bibliotecas como si alguien hubiera dado una señal?

Un título con pocos préstamos podría pasar inadvertido en el total anual y aun así encender varias sucursales a la vez. ¿Cuánto de esa coincidencia cabe esperar por calendario?

**En pantalla** — Doce ventanas de biblioteca sobre un calendario. Encender cada ventana con actividad, sombrear las sedes sin oportunidad y alternar la misma fecha entre registro y simulación rotulada. Al pie, mostrar el denominador de fechas elegibles.

**Si no aparece el efecto** — Si las luces coinciden tanto como en los calendarios barajados, el propio ritmo semanal explicaría por qué una coincidencia puede parecer extraordinaria bajo esa referencia.

**Objeción del revisor** — Los estratos semanales dentro de mes pueden ser casi inmóviles. Las rachas y los festivos rompen la intercambiabilidad.

<details><summary>Diseño y límites</summary>

Para cada título y año, entre fechas con al menos cuatro sedes abiertas donde el título está presente y disponible al inicio, calcular la proporción de esas fechas en que tres o más de dichas sedes registran al menos un préstamo del título. Incluir títulos con al menos 60 fechas elegibles. Resumir con la media de esas proporciones dando el mismo peso a cada título.

M17 · En la matriz diaria de títulos por sucursal simular 1999 calendarios de referencia con semilla 712. Dentro de cada título, sede, año, mes y día de semana, permutar el indicador de préstamo entre fechas elegibles en que esa sede tiene disponibilidad inicial. Preservar la máscara de sedes y los totales de actividad en cada estrato. Comparar la media observada con la distribución simulada para aislar coincidencias que excedan ese calendario de referencia.

**Contraste independiente** — En el segundo año estimar la diferencia entre la proporción de coincidencias y su expectativa bajo el calendario de referencia. Obtener un intervalo del 95 % por remuestreo de meses completos compartidos por toda la red, recalculando las tasas sobre el conjunto fijo de títulos y reportando la fragilidad de disponer de doce meses.

**Referencia** — Coincidencias esperadas al combinar fechas independientemente entre sedes dentro de cada estrato conservando el patrón semanal y mensual de cada libro.

**Validación** — Usar el primer año para revisar soporte temporal y el segundo como réplica con reglas fijas. Repetir excluyendo una sede a la vez y con desplazamientos semanales circulares dentro de secuencias completas para explorar sensibilidad a rachas. No elevar un título elegido por su máximo a prueba confirmatoria.

**Supuestos** — Fechas locales y títulos homologados. Los días internos de cada estrato deben ser intercambiables para interpretar el contraste. Eventos comunes, festivos o préstamos consecutivos podrían romper ese supuesto. La coincidencia no acredita coordinación entre personas.

**Qué lo refutaría** — Una media observada igual o inferior a la expectativa simulada en el segundo año contradice la hipótesis de exceso de coincidencias en ese periodo.

**Criterio del autor** — Detener si no hay títulos elegibles, si el calendario no se puede alinear o si las permutaciones dejan invariable el estadístico. Ante dependencia temporal incompatible con el barajado, limitarse a describir coincidencias.

**Condición adicional del revisor** — Retirar la inferencia si no cambia la estadística al permutar o si persiste dependencia residual.

</details>

## 5. Si dos libros empatan en préstamos, ¿puede uno parecer un reloj y el otro un relámpago?

Imagina dos calendarios de la misma estantería. En uno aparece una marca casi cada semana. En el otro, todas las marcas caben en unos días.

**En pantalla** — Dos calendarios del mismo color y total. Acercar la semana pico y contar cada préstamo con un punto. Marcar aparte los días que abrieron sin ejemplar disponible.

**Si no aparece el efecto** — El empate en total podría describir también una concentración semanal parecida, o la dispersión aparente podría surgir simplemente al repartir pocos préstamos.

**Objeción del revisor** — Reordenar préstamos puede romper la secuencia del inventario. La rareza del bosque no mide por sí sola la brecha entre empatados.

<details><summary>Diseño y límites</summary>

Por sede y año, limitar a títulos presentes con un solo ejemplar cada día abierto y al menos ocho préstamos. Dentro de cada empate exacto en total, calcular la diferencia absoluta de la fracción de préstamos concentrada en la semana de mayor actividad. Promediar sobre todos los pares empatados de esa sede y luego por igual entre sedes elegibles.

M05 · ALG-17. En Research, usar Isolation Forest de 100 árboles sobre perfiles título-sede anuales para encontrar ritmos inusuales incluso fuera de los extremos de concentración. Usar fracción de semanas abiertas con préstamo, mayor racha de semanas abiertas sin préstamo, cuota de la semana pico y fracción de aperturas con disponibilidad. Mostrar cada perfil raro junto a un título de la misma sede e igual total. La rareza no identifica calidad ni demanda.

**Contraste independiente** — Contrastar la brecha media con 999 permutaciones condicionadas. Permutar los conteos diarios de cada título en una sede dentro del mismo trimestre, día de semana, horas y disponibilidad inicial. Conservar así su total anual. Calcular la cola superior con corrección de uno. Es una referencia de calendario reordenado, sin simular inventario.

**Referencia** — Ranking por concentración de la semana pico sin bosque y comparación con un calendario reordenado.

**Validación** — Ajustar en el primer año y evaluar el contraste global y la estabilidad de extremos en el segundo. Variar el corte de rareza entre 2 y 5 por ciento, cambiar el inicio semanal y comprobar sensibilidad por exclusión de sede. Si persisten dependencias entre días incompatibles con el nulo, dejar solo la comparación descriptiva.

**Supuestos** — Semanas de lunes a domingo recortadas al año. La permutación presupone intercambiabilidad dentro de estratos y entre títulos tras condicionar. Una ausencia inicial no impide préstamos durante el día. No reinterpretar las permutaciones como secuencias físicamente realizables.

**Qué lo refutaría** — Una brecha por debajo de la mediana de calendarios reordenados contradice la expectativa de concentración diferencial superior a lo habitual.

**Criterio del autor** — Descartar el bosque si hay menos de 100 perfiles de entrenamiento. No contrastar si menos de cuatro sedes aportan diez pares cada una o si las permutaciones no cambian la estadística.

**Condición adicional del revisor** — Omitir el contraste con estratos invariantes o dependencia incompatible. Sin soporte del bosque, dejar los pares descriptivos.

</details>

