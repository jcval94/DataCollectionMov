# T31 · Siete pinturas que sí dejó preparadas

**Inventario documental, no contraste ejecutado.** JC 4.8/5, vinculado a temporada 32. Antes de afirmar qué habría pintado Bob Ross, ya sabemos siete cosas que dejó preparadas para la serie que no llegó a grabar. En 2024 Nicholas Hankins las llevó a una continuación televisiva. El presentador pinta nuevamente cada diseño; la emisión no es footage nuevo de Ross.

## Siete atribuciones directas

| Ep. de Hankins | Título | Evidencia pública |
|---|---|---|
| 101 | Misty Mountain Morning | [PBS, apertura de transcripción](https://www.pbs.org/video/misty-mountain-morning-aE7o4B/) |
| 102 | Storm's Arrival | [PBS, apertura de transcripción](https://www.pbs.org/video/storms-arrival-vMDcqc/) |
| 103 | Moonlit Serenade | [PBS, apertura de transcripción](https://www.pbs.org/video/moonlit-serenade-A4I3Qv/) |
| 104 | Trapper's Retreat | [PBS, apertura de transcripción](https://www.pbs.org/video/trappers-retreat-E2EleJ/) |
| 105 | September Song | [PBS, apertura de transcripción](https://www.pbs.org/video/september-song-tcKDxH/) |
| 106 | Midnight Breaker | [PBS, apertura de transcripción](https://www.pbs.org/video/midnight-breaker-LC52jS/) |
| 107 | Woodland Peace | [PBS, apertura de transcripción](https://www.pbs.org/video/woodland-peace-vUqZIv/) |

Hankins identifica cada paisaje en las introducciones. El [reportaje de Associated Press distribuido por KQED](https://www.kqed.org/arts/13957624/bob-ross-joy-of-painting-nicholas-hankins-new-series-pbs-streaming) confirma la distinción siete diseños preparados por Ross y seis propios de Hankins. Las seis restantes figuran en [sources.csv](sources.csv) como complemento inferido, salvo el 113 con atribución individual por su transcripción. No afirmar que el orden elegido por Hankins era el orden de Ross. Se verificó texto público en 22 dic 2026, no fotogramas, originales físicos, derechos, fechas de creación de los siete o acceso de streaming desde México. No se copiaron textos de los episodios ni medios.

## El experimento decisivo, ahora acotado

Los resultados T25 y T26 están congelados; fallaron el criterio de mejora temporal. No reentrenar ni cambiar sus umbrales mirando los siete diseños conocidos. T26 ref exacto a892ce978db1145d93e631d95401e2567c911a85, `research/t26/results/scenario32.json` SHA256 e84303b69961fa4bb3a78e25c923e0bc9e53913339d1eaa67db6e15e8a53869b; contiene 29 probabilidades para el primer episodio hipotético, recuentos esperados por etiqueta de temporada y combinación, perfiles ilustrativos no validados. La fuente externa ya era mencionada en T23: no llamarla prueba prospectiva ni ciega para el investigador. No se introdujo ninguna etiqueta externa en el ajuste.

1. **Corpus verificado.** Conservar los siete casos con atribución directa. Si se puede acceder lícitamente, ubicar mediante minutos la imagen del original de Ross que Hankins presenta y el cuadro final que pinta. Son distintas observaciones; si el original no está visible o atribución/version no se verifican, dejarlo desconocido. La segunda versión es comparación de adaptación, no ground truth del original.
2. **Anotación doble, sin pronósticos visibles.** Dos revisores con acceso legítimo anotan todos los 29 motivos del diccionario T26 sobre las siete obras originales. Usar 0 ausente, 1 presente, U ambiguo/no verificable; no inferir ausencia por título o silencio del narrador. Registrar ID, versión, minuto, evidencia, revisor y adjudicación; no adjuntar imágenes ni transcripciones. El CSV `annotation_template.csv` tiene 7 × 29 filas con valores y minutos vacíos, listo para la revisión sin exposición a los pronósticos. Reportar acuerdo, acuerdo positivo/negativo, cobertura e incertidumbre; kappa si estimable.
3. **Contraste sin tuning.** Tras congelar las anotaciones, para cada motivo contar positivos k y desconocidos u de los siete. El total de trece hipotéticos sólo puede quedar entre k y k+u+6 si los seis no observados existieran. Distancia del recuento previsto a ese intervalo reporta incompatibilidad mínima, no precisión predictiva. Mostrar prevalencias de siete con intervalos binomiales descriptivos y distancia respecto a prevalencias previstas de temporada, histórica y última temporada, usando únicamente etiquetas completamente adjudicadas y mismo denominador. No asumir representatividad de los siete ni sumar a los seis cuadros Hankins como Ross. Si se anotaran en otra revisión, comparar los trece de la continuación como mezcla explícita de diseños, no sustituir S32 hipotética de Ross.
4. **No hay orden original acreditado.** No evaluar episodios 101–107 como posiciones exactas de un guion de Ross. No elegir emparejamientos de cuadros por conveniencia. Las probabilidades de primer episodio de T26 no tienen ground truth de orden; no calcular Brier por posición sin fuente de secuencia. Cualquier evaluación externa es descriptiva, no invalida ni rehabilita el gate de T26.

## Done

Inventario y atribución completos a nivel serie (7 directa + 1 directa Hankins + 5 inferidas); faltan verificación de imagen, permisos, doble anotación independiente, acta vinculada a versión y contraste. Sin acceso a originales, conservar el inventario y presentar los perfiles curatoriales con esa limitación; **no retrasar el episodio por una validación que el modelo no promete superar**. Ningún permiso de publicar pinturas, ni nueva generación, ni RESEARCH_APPROVED o STORY_APPROVED inferidos.

```sh
python -B check_inventory.py
```

Validado localmente: 13 episodios/URLs únicos, 7 atribuciones directas de Ross, 1 de Hankins y 5 por inferencia de complemento, 203 filas de anotación vacías con los 29 motivos del diccionario; no se declara verificación visual. El script sólo comprueba estructura y cobertura, no vuelve a verificar fuentes en Internet. Coste de CPU despreciable y cero API de IA pagada.
