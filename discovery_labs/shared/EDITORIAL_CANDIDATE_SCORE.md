# Selección editorial reproducible v1

Corre **después de consolidar la evidencia y antes del storyboard y la redacción**. Audiencia, pregunta central y transiciones se fijan **antes** de mirar puntuaciones. El juicio editorial no aprueba ciencia, derechos ni producción. Si la evidencia del episodio sigue en revisión, el resultado solo prioriza y no habilita un guion formal.

1. Inventaría todas las líneas del banco y sus resultados contrastables (si hay varios en una línea, usa IDs separados), más las escenas documentales y demostraciones que compitan por pantalla. Divide una pregunta pendiente y su observación acotada si no están al mismo nivel de evidencia. No cuentes dos veces el mismo hallazgo.
2. Registra unidad, fuente versionada, límite, tipo, cinco decisiones binarias con razón y transición (si corresponde). Estado `bounded` solo para una afirmación verificable en su alcance; `hold` para evidencia ausente, retenida o insuficiente. Una tarjeta en espera no tiene nota. Para un positivo dudoso, marca **no**; las reservas no se elevan afinando el argumento después de ver el total.
3. Usa estos cinco anclajes, sin medios puntos:

| Criterio | Puntos | Marca sí únicamente si... |
| --- | ---: | --- |
| H · Hilo | 30 | La tarjeta aporta evidencia directa para una transición ya congelada. Al retirarla debes buscar evidencia sustituta para esa transición. No inventes otra pregunta para justificar la tarjeta. |
| D · Decisión | 25 | Nombre una opción que **sí existe** en esta versión del video, que pasa al siguiente momento, y el candidato aporta información directa para elegir. Una decisión hipotética no cuenta. |
| C · Contraste | 20 | Una comparación verificable desmonta una expectativa explícita en la tarjeta; novedad, fama y números grandes no cuentan solos. |
| V · Visual | 15 | Identifica un visual comprobado que muestra el contraste o el mecanismo, no una foto de ambiente. Apto como referencia no significa apto para editar/publicar. |
| B · Brevedad | 10 | La tarjeta trae dos frases de hasta 60 palabras entre ambas, sin jerga indispensable, que entregan afirmación y límite. |

4. **75–100 y H sí:** candidato a escena; **50–74** (o 75+ sin H): apoyo, no escena; **0–49:** ficha, sin locución ni montaje; **en espera:** sin nota y fuera de locución. Desempate estable: mayor total, luego H/D/C/V/B en ese orden y luego ID. Máximo un candidato principal por transición; si comparte prueba con otro, seleccionar una versión o documentar por qué no son redundantes. Cupos son máximos, no cuotas. Un score no sustituye pertinencia, comprobación de enlaces y revisión de público.
5. Conserva tarjetas, pesos, guion de evaluación y salida. **Repetir** es recalcular el mismo manifiesto: mismos bytes de salida, sin modelo. **Reevaluar** es volver a marcar fichas: doble lectura en la frontera o si discrepan sobre H/D; guardar ambas lecturas, regla aclarada y resolución; no promediar criterio ambiguo. Solo hacer versiones nuevas si cambia el enfoque, evidencia, o reglas. Nunca presentar el acuerdo editorial como prueba de retención.

Ver [aplicación Ross](../episodes/bob-ross/storytelling/EDITORIAL_SCORE_V1.md). Desde el repo, ejecutar:

```sh
python discovery_labs/shared/validators/score_editorial_candidates.py \
  discovery_labs/episodes/bob-ross/storytelling/editorial_candidates_v1.json \
  --bank discovery_labs/episodes/bob-ross/entry_pack/questions_master.json
```
