---
name: paired-evidence-review
description: Revisión adversarial de fracciones, trazabilidad de pares y conceptos visuales para P03 y P04.
version: 0.1.0
---

# Revisión experimental de pares

Activar explícitamente desde este directorio al recibir una proporción o contraste emparejado antes de E2. Leer primero [gates](../../EVALUATION_GATES.md) y [visualización científica](../../skills/scientific-visual-storytelling/SKILL.md). El adaptador de pares solo acepta el ejemplo sintético. Para estudios reales, usar la auditoría de metadatos y revisar manualmente evidencia autorizada en su entorno. No enviar datos personales ni ejecutar código de terceros.

1. Ejecutar `node index.cjs` para obtener la cadena P00 1.0.0 y el ejemplo de expediente `ledger`. El ejemplo ilustra un cambio de composición con marginales iguales. Los criterios de E1 son de prueba. No se ejecuta el modelo ni una prueba de hipótesis.
2. Ejecutar `node index.cjs expediente.json` con un objeto como ledger por afirmación. El CLI audita las declaraciones. Exige una fracción sobre unidades independientes y un refutador. Para predicción temporal con grupos reservados, indicar desfases de disponibilidad relativos al corte y separación como en test.cjs. Para confirmación con Bonferroni, declarar el número completo de pruebas, p sin ajustar, alfa previo y rechazo. No aplicar a otras correcciones o diseños. `restrict` bloquea uso y lista reparaciones. `review` pide revisión independiente. Jamás equivale a aprobación.
3. Contrastar contra plan congelado, registros de acceso, versiones, código y salidas. Recalcular por separado numerador y población elegible, incluidos faltantes extremos. Comparar selección versus universo. Comprobar potencia, intervalos, estabilidad al preprocesamiento, calibración y agrupamiento según proceda. Buscar evidencia rival. Revisar cada fragmento del diagnóstico causal descrito abajo y registrar los desacuerdos. Conservar hechos documentados, estimaciones, hipótesis, interpretaciones, preliminares e incertidumbres como categorías separadas en la fuente original. Retirar frases sin soporte. Registrar cada objeción con alcance, fuente, corrección y escena.
4. Para el fixture, `check(bundle,ledger)` valida referencias, recalcula la matriz y coteja hashes SHA-256 sobre JSON serializado en orden de construcción. No autentica al autor. Al cambiar evidencia, crear una revisión nueva sin sobrescribir historia, marcar la previa revocada mediante evento y pasar `revoked:true` al adaptador. `affected(bundle,id)` identifica descendientes por referencias P00, incluidos beats. Suspender esos tramos y aplicar política de reapertura solo ante cambio material. Distinguir error evitable del proceso de evidencia sobrevenida sin penalizar al informante.
5. En planeación entregar únicamente conceptos. Al recibir evidencia aprobada contrastar versión y alcance manualmente antes del storyboard. Sin autoridad, limitarse a simulación rotulada. Distinguir medición, ilustración, simulación y reconstrucción hipotética. No adquirir activos. `node index.cjs --html > preview.html` arma la demo offline con el núcleo ADL. `node visual.cjs 360 > matriz.svg` o 1280 exporta la misma figura. Usar `python render.py` como QA opcional con Chromium y Playwright. Sin QA y validación humana, mantener borrador.

## Gramáticas para decidir

| Patrón | Dato y tratamiento | Riesgo que revisar |
|---|---|---|
| Descomposición | Abrir un total en pares estables y cambios | Doble conteo |
| Espacio matemático | Proyección con reconstrucción de ejemplos | Distorsión local |
| Mapa | Tasas por exposición y geometría verificada | Confundir área con población |
| Múltiplos | Pinturas categóricas por soporte, escala común | Ausentes como negativos |
| Antes y después | Columnas estables por unidad | Atribución causal |
| Tiempo | Avanzar cortes marcando huecos | Interpolación ficticia |
| Simulación | Repetir bajo referencia declarada | Leer como observación |
| Demostración | Perturbar una entrada y comparar predicción | Extrapolar |
| Escala | Cantidades desde cero por unidad | Eje recortado |
| Metáfora | Fichas iguales por unidad | Suponer identidad del objeto |
| Revelación | Total y luego intersección | Ocultar nulos o intervalos |

## Evidencia local del 15 de diciembre de 2026

`node test.cjs` exige cero omisiones y cero alarmas falsas en desarrollo. Once fallos sembrados detectados y cuatro controles aceptados para revisión. El control mínimo de fuente, texto, código y n positivo detectó uno de once sin falsas alarmas. Se probaron además revocación, revisión obsoleta, texto sustituido, hash, IDs duplicados y nulos. Falta evaluación ciega reservada y comparación con prompt. Los casos de inferencia y predicción mutan metadatos, no entrenan ni ejecutan estudios.

Se inspeccionó la matriz renderizada con librsvg a 360 y 1280 px. Se distinguen los pares 5 y 6 y ambos totales. El binario local de Chromium faltaba y el navegador remoto no alcanzó el servidor local. El HTML interactivo sigue pendiente de QA. Tampoco se midieron recuerdo, originalidad o comprensión. Evaluar claridad, fidelidad, explicación, originalidad y recuerdo de 0 a 2 con revisores independientes, mínimo 85% y sin errores críticos. Costos desconocidos. Al cambiar contratos, núcleo o reglas, repetir negativos y probar dominios reservados antes de ampliar alcance.

## Diagnóstico de atribuciones causales en español

Usar `node index.cjs expediente.json` para auditar un expediente completo. Para ensayar una frase sin confundirla con la evidencia congelada de la demo, ejecutar desde este directorio

```sh
node -e "const {diagnose}=require('./index.cjs'); console.log(diagnose({statement:'La tarifa causó el cambio.',causal:false}))"
```

El objeto `language` de la auditoría contiene el texto por fragmento, la pista lingüística normalizada y una clasificación. Revisar primero el fragmento literal. Una pregunta abierta, la mención de una encuesta, una cautela, una hipótesis o una asociación se conservan como tales. Se exige justificación para afirmaciones directas, atribuciones negativas y preguntas que presuponen una causa. Por ejemplo, «no hay evidencia de que causara» advierte una limitación, mientras que «no causó» afirma ausencia de efecto y requiere además revisar potencia, precisión y margen de equivalencia. Si falta el booleano `causal` o se declara verdadero, la exigencia se mantiene aunque la frase parezca inocua. Un valor falso no anula la detección.

Para auditar identificabilidad, añadir al expediente un objeto `identification` que enlace la misma evidencia mediante `evidence_id` y `revision`. Declarar estimando, población, exposición, contrafactual, resultado, temporalidad, supuestos, sensibilidad e incertidumbre en `estimand, population, exposure, counterfactual, outcome, time_order, assumptions, sensitivity, uncertainty`. Escoger `design` y documentar los controles específicos.

| Diseño | Campos adicionales |
|---|---|
| randomized | assignment, attrition, adherence |
| adjustment | exchangeability, overlap, confounders |
| differences_in_differences | parallel_trends, anticipation, spillovers |
| discontinuity | cutoff, continuity, manipulation |
| instrumental_variable | relevance, exclusion, independence, monotonicity |

La salida enumera faltantes, incluidas discrepancias de versión, simulación, ausencia de fuente, código, resultado o confirmación independiente preespecificada. Esta última es una condición conservadora para este flujo de revisión. Una declaración completa permanece en `awaiting_independent_review` con `decision=restrict` y `publish=false`. Verificar diseño, asignación, pérdidas, congruencia de la población y estimación contra el estudio original. Una descripción textual no autentica una fuente ni demuestra identificación.

La detección usa reglas locales y puede fallar con elipsis, frases compuestas, citas, ironía, términos ambiguos y otras paráfrasis. Las cláusulas con dudas siguen siendo hipótesis y requieren revisión de identidad y respaldo antes de cualquier uso. Las regresiones de lenguaje se ejecutan con `node language.test.cjs` y también desde `node test.cjs`. En 32 casos de desarrollo, el patrón previo detectó 7 de 14 atribuciones y dio 13 falsas alarmas en 18 controles. El diagnóstico detectó las 14 y no produjo alarmas falsas en esos 18. Los ejemplos se usaron durante el desarrollo. Esta medición no estima generalización ni compara modelos de lenguaje.

### Cuando el detector guarda silencio

El silencio del detector no respalda el enunciado. Antes de mostrar una frase a audiencia, un revisor independiente debe leer el enunciado completo sin etiquetas del motor. Reformular cualquier consejo o promesa como un contraste entre actuar y no actuar. Preguntar si la diferencia se observó bajo asignación identificable o si se trata de una predicción o simulación. Registrar alternativas rivales, población, ventana y cómo podría fallar la recomendación. En caso de discrepancia conservar la objeción y suspender la afirmación. Una atribución de terceros marcada con attribution exige cotejar cita y contexto, incluso cuando causal sea falso.

### Segunda lectura independiente de P03

Cuando una frase pueda cambiar una decisión o atribuir un efecto, enviar la frase completa a una lectura independiente de las reglas. El piloto de dos lectores sirve para contrastar decisiones y estudiar el costo de la redundancia. El ejecutor no invoca un LLM ni transmite datos. Trabajar localmente con enunciados autorizados y sin datos privados. Si faltan lectores conservar la revisión pendiente.

1. Preparar un array JSON de objetos con id y text. Desde methodology ejecutar `node science/second-read.cjs evaluation/round3/blind.json` como ejemplo. Conservar digest por versión. Para una nueva evaluación reservar etiquetas fuera del contexto de los revisores.
2. Entregar a cada agente solo las filas de su paquete y la [consigna](../evaluation/round3/blind_instructions.md). Evitar mostrar el expediente completo, respuestas ajenas, verdad esperada o diagnóstico previo. Exigir independencia del autor. Un revisor humano debe evaluar después el estudio y su identificación.
3. El coordinador registra por separado nombre de sesión, hash del paquete entregado y respuestas en el orden original. Consultar [formato](../evaluation/round3/reviews.json) después de responder. Ejecutar `node science/second-read.cjs evaluation/round3/blind.json evaluation/round3/reviews.json`. Los IDs de lectores y hashes comprueban consistencia interna, no autentican identidad ni prueban cegamiento.
4. Ante una sola duda o alerta, revisar manualmente la intervención, el contrafactual y el resultado. Verificar atribuciones ajenas aunque no haya afirmación propia. Toda salida queda pendiente, incluso si hay unanimidad. Rechazar respuestas incompletas, textos alterados y citas sin anclaje. Ninguna corrección se propaga automáticamente a una investigación.

### Verificación adicional de P03 · ciclo 4

Aplicar antes de trasladar un resultado a guion. [Protocolo y mediciones](../evaluation/p03/README.md). El detector original sigue disponible como referencia en causality.cjs. El expediente auditado incorpora además effect.cjs para promesas y atribuciones implícitas. Registrar el fragmento literal, la revisión y la objeción. El silencio de ambas reglas deja pendiente la lectura independiente.

- Verificar revocación, origen de la simulación, unidad estable y separación entre descripción, predicción y confirmación. El adaptador de confirmación solo admite Bonferroni. Si se declara abstención, registrarla fuera de la decisión binaria del contraste. No confundir un resultado no significativo con evidencia de ausencia.
- Para una observación binaria por unidad elegible usar `recount(expediente, extracto)` de recount.cjs. Requiere coincidencia de source, question_id, evidence_id, revision, unit, plan y un array rows con id de texto y value booleano o null. Revisar manualmente el universo contra la fuente original. Reportar observados, positivos, faltantes y límites extremos sobre elegibles. Estos límites no son intervalos de confianza. Sin extracto, audit solo comprueba metadatos. No aplicar el recuento a datos ponderados, repetidos ni de supervivencia.
- En segunda lectura, reader_concern recoge alertas o dudas de lectores. rule_only conserva alertas exclusivas de reglas. Ambas mantienen escalate. Verificar además verifyAttribution en cualquier cola. routine queda pendiente, sin permiso de publicación. detector conserva la señal histórica y expanded registra la ampliada.
- En cada objeción documentar qué observación la resolvería. Corregir solo los tramos vinculados con affected, volver a verificar versiones y obtener la revisión humana pertinente.
