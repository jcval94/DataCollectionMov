# Puntaje v2 · primero los hallazgos, después la trama

Esta es la norma vigente para primeras evaluaciones; sustituye el borrador anterior que puntuaba por transiciones de una trama ya elegida. Empieza por toda la investigación y los materiales de contexto (anécdotas verificadas, controversias, aprendizaje). **No pide pregunta de video, tesis, trama, apertura, decisión de audiencia, desenlace ni preferencia narrativa.** Después del ranking, agrupa hallazgos, propone varias tramas y recién entonces elige escenas. No alteres la nota intrínseca para hacerla coincidir con la trama elegida.

## Cinco criterios con los mismos anclajes para cada tarjeta

Partir de una afirmación acotada, su fuente versionada y una razón. Marca 0, 1 o 2; el peso aporta nada, mitad o todo. Ante una duda comprobable, usa el nivel inferior. No sumar dos notas para una misma afirmación.

| Criterio | Peso | 0 | 1 | 2 |
| --- | ---: | --- | --- | --- |
| E · Evidencia | 30 | Sin respaldo pertinente o ejercicio puramente interpretativo | Evidencia parcial/archivística o un ejercicio verificable con material de referencia | Fuente primaria directa para la afirmación exacta o cálculo archivado y auditable |
| N · Novedad | 24 | Punto de partida sin contraste | Matiz o dato concreto que corrige una impresión | Resultado que contradice una expectativa razonable o dos fuentes que no concuerdan sobre lo mismo |
| V · Visual | 20 | Ninguna escena o figura identificada | Boceto, material de contexto o visual probatorio aún sin comprobar | Comparación visual comprobada o referencias concretas que muestran directamente el contraste |
| A · Alcance | 16 | Un caso, objeto o episodio | Varios casos, subgrupo o resultado sensible a decisiones de medición | Corpus definido y alcance comprobable, con controles adecuados para la afirmación o un hecho de esquema de todo el corpus |
| B · Brevedad | 10 | Necesita definiciones o perdería el límite | Se entiende con un apoyo visual o una frase adicional | Hallazgo y límite caben en 2 frases comunes |

## Evidencia, ranking y selección son decisiones distintas

- **Comprobado en su alcance:** entra a la cartera; no significa aprobación científica o de derechos. **Provisional:** puede recibir nota para entender su potencial, pero no se presenta como resultado confirmado. **Sin nota:** pregunta sin resultado sustentado, dato retenido o evidencia insuficiente hasta para un fragmento concreto. **Ejercicio/reflexión:** nota orientativa, no una prueba. **Excluido:** conservar traza si ya estaba en el inventario, no reintroducir.
- Orden por nota, luego evidencia, novedad, visual, alcance, brevedad e ID. **80–100** prioridad para armar propuestas; **65–79** reserva; **0–64** ficha o aprendizaje. Los umbrales no invalidan bloqueos, no miden atención real y no obligan a incorporar nada. Compón tramas desde grupos de candidatas, separando anécdotas, hallazgos y reflexiones; elige cuando haya una pregunta y una promesa que la evidencia pueda cumplir.
- Congela el manifiesto y la versión de la rúbrica. La misma entrada produce la misma salida sin modelo; si hay revisión humana de un nivel, conserva el desacuerdo y justifica el cambio. Versionar nueva evidencia, no reescribir notas para premiar una historia. Antes de redactar, guarda selección y motivos aparte del ranking. No reabrir ciencia solo por una nota baja ni saltar aprobación por una alta.

[Ver cartera Ross](../episodes/bob-ross/storytelling/RESEARCH_SCORE_V2.md). Repetición local:

```sh
python discovery_labs/shared/validators/rank_research_findings.py \
  discovery_labs/episodes/bob-ross/storytelling/research_candidates_v2.json \
  --bank discovery_labs/episodes/bob-ross/entry_pack/questions_master.json
```
