# Cierre de investigación, reapertura y premio de continuidad

## Antes de cerrar

Congelar una versión verificable con el banco de preguntas, versiones/hash de fuentes y datos, método ejecutable, insumos, salidas, figuras, alternativas, sensibilidad, límites y alcance de uso. Un segundo revisor intenta refutar los resultados que sostienen el relato, reproduce las cifras clave y comprueba atribución, derechos, privacidad y accesibilidad. Registrar qué no se sabe. El cierre formal requiere la aprobación de la guía conforme al [protocolo de revisión humana](templates/HUMAN_FEEDBACK_CHECKPOINT_TEMPLATE.md), vinculada al commit. Un resultado nulo sólido puede cerrar una línea. Un PR, un test o un guion privado no equivalen a cierre.

## Cuándo reabrir

Solo si hay evidencia concreta de un error material, problema de reproducción capaz de cambiar una conclusión, procedencia/autoría incorrecta, condición de derechos o privacidad que afecta el uso, o evidencia nueva que cambia directamente una conclusión/decisión dentro del alcance cerrado. Ante riesgo material, suspender el uso afectado y corregir: la puntuación nunca es motivo para callar, posponer o rechazar una corrección obligatoria. Si la investigación sigue abierta, el nuevo trabajo ordinario no es reapertura.

**No son reaperturas:** cambiar el tono, CTA, enfoque o montaje; aclarar una conclusión sin cambiarla; corregir una errata que no altera el sentido; mejorar un visual a partir de los mismos datos; o explorar una pregunta nueva fuera del alcance en un expediente separado. Una pregunta sobre recreación con IA no autoriza reabrir el análisis de pinturas por sí sola.

## Registro y puntuación

Mantener un `research_closeout_ledger.json` por episodio cuando se cierre formalmente. Usar la [plantilla](templates/RESEARCH_CLOSEOUT_LEDGER_TEMPLATE.json) y enlazar la decisión desde `changes_since_prior` del checkpoint correspondiente. Es append-only: una corrección al registro referencia el evento previo en lugar de borrarlo. No mover el periodo inicial de cierre para restablecer el contador.

| Evento | Puntos del episodio | Evidencia obligatoria |
| --- | ---: | --- |
| Reabrir tras un cierre formal | **−2** por causa raíz distinta | Motivo concreto, afirmación afectada, fuente/cálculo, decisión que cambia, alternativa descartada, alcance mínimo, criterio de salida y revisión/documentación humana. |
| Video final aprobado y entregado sin reaperturas desde el cierre | **+5** una sola vez | Cierre formal referenciado, versión del script aprobada por separado y evidencia de entrega final, no un borrador ni un render sin aceptar. Un episodio exclusivamente de clase puede cerrar sin reabrir, pero no se etiqueta como video final. |
| Corrección editorial, nuevo tema separado o trabajo antes del cierre | **0** | Anotar en el registro editorial si aporta; no crear evento de reapertura. |

La penalización es **de retrabajo del proceso**, nunca de la persona que detectó o reportó el problema. Una misma causa no se divide en varios tickets; una causa distinta no se oculta en un ticket previo. Si una entrega premiada se corrige por una reapertura posterior, se registra la reapertura y se retira el bono de continuidad. El puntaje no autoriza experimentos, publicación, clips ni cambios de alcance.

## Recibo de cada vuelta

Usa en el checkpoint el encabezado **Por qué se vuelve**. Registra: ID y fecha; causa raíz; cierre/commit anterior; afirmación afectada y evidencia; por qué el arreglo editorial no basta; decisión antes/después esperada; qué se va a comprobar (y qué no se tocará); criterio de parada; estado de suspensión, autorización y enlace de revisión. Reproducir solo lo afectado y volver a someter la versión a los gates vigentes antes de restaurar el uso.

Validación local: `python discovery_labs/shared/validators/score_research_closeout.py <ledger.json>`. El verificador detecta campos faltantes, causas duplicadas, hitos incoherentes y calcula el puntaje; ni examina la verdad de la evidencia ni concede aprobaciones.