---
name: paired-evidence-review
description: Revisión adversarial de fracciones, trazabilidad de pares y conceptos visuales para P03 y P04.
version: 0.1.0
---

# Revisión experimental de pares

Activar explícitamente desde este directorio al recibir una proporción o contraste emparejado antes de E2. Leer primero [gates](../../EVALUATION_GATES.md) y [visualización científica](../../skills/scientific-visual-storytelling/SKILL.md). El adaptador de pares solo acepta el ejemplo sintético. Para estudios reales, usar la auditoría de metadatos y revisar manualmente evidencia autorizada en su entorno. No enviar datos personales ni ejecutar código de terceros.

1. Ejecutar `node index.cjs` para obtener la cadena P00 1.0.0 y el ejemplo de expediente `ledger`. El ejemplo ilustra un cambio de composición con marginales iguales. Los criterios de E1 son de prueba. No se ejecuta el modelo ni una prueba de hipótesis.
2. Ejecutar `node index.cjs expediente.json` con un objeto como ledger por afirmación. El CLI audita las declaraciones. Exige una fracción sobre unidades independientes y un refutador. Para predicción temporal con grupos reservados, indicar desfases de disponibilidad relativos al corte y separación como en test.cjs. Para confirmación con Bonferroni, declarar el número completo de pruebas, p sin ajustar, alfa previo y rechazo. No aplicar a otras correcciones o diseños. `restrict` bloquea uso y lista reparaciones. `review` pide revisión independiente. Jamás equivale a aprobación.
3. Contrastar contra plan congelado, registros de acceso, versiones, código y salidas. Recalcular por separado numerador y población elegible, incluidos faltantes extremos. Comparar selección versus universo. Comprobar potencia, intervalos, estabilidad al preprocesamiento, calibración y agrupamiento según proceda. Buscar evidencia rival. La regla lexical causal puede omitir paráfrasis o marcar negaciones. Conservar hechos documentados, estimaciones, hipótesis, interpretaciones, preliminares e incertidumbres como categorías separadas en la fuente original. Retirar frases sin soporte. Registrar cada objeción con alcance, fuente, corrección y escena.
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
