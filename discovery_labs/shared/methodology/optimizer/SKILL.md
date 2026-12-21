---
name: resource-optimizer
description: Estima consumo por fase y recomienda cuándo medir, reducir alcance o pedir revisión.
version: 0.1.0
---

# P11 · Presupuesto por decisión

Leer explícitamente al elegir modalidad, revisar avances y antes de cada cambio de profundidad. No ejecutar compras, conceder aprobaciones, resolver controversias científicas ni sustituir gates. Node local sin paquetes. No requiere precios externos ni credenciales.

1. Ejecutar `node index.cjs` para comparar tres supuestos sintéticos de [examples.json](examples.json). Para una propuesta guardar un solo objeto de ese arreglo y ejecutar `node index.cjs propuesta.json`. Contrato 0.1.0. Express aborda una pregunta en 3–5 min, Discovery 2–3 en 8–12 y Flagship 3–5 en 15–25. Ajustar scope con goal, questions y minutes como intervalos enteros positivos, salvo goal que es texto. Las duraciones son editoriales. Nunca reducir controles para cumplirlas.
2. Enumerar fases únicas en orden topológico con dependencias after. Mantener science, rights y qa. Presupuestar horas de agente, JC y CPU, tokens, activos y USD por fase. initial fija la estimación original, actual acumula lo consumido y remaining es lo que aún se necesita. Usar null cuando falte medición, incluso si la herramienta parece gratuita. cap es techo total por recurso, null indica sin techo conocido. Registrar confianza, herramienta y duración estimada transcurrida por fase (elapsed_est_h). El ejemplo escala linealmente solo para ilustrar, no como tarifa. No sumar alternativas.
3. Registrar source_ok solo si hay acceso permitido y material_gain si otra prueba podría cambiar la interpretación. Explicar en el tablero qué decisión cambiaría, costo incremental, riesgo y evidencia necesaria. O1 compara con referencia simple. O2 contrasta sensibilidad. O3 requiere evidencia adicional decisiva. REQUEST indica consulta humana, jamás permiso. Para ciencia nula documentar límites, para fuente bloqueada detener esa rama, para animación cara probar un gráfico propio. Limitar intentos por etapa. Con costo desconocido medir antes de gastar. Un fallo de contrato aborta. Corregir sin imputar ceros.
4. Copiar al tablero ID y revisión, etapa, signal, decision, totals (original, consumido, restante, proyectado y desviación), excess, unknown, critical, responsable, comprobantes, riesgo y próxima revisión. Revisar **todos** los bloqueos aunque solo aparezca una decisión principal. La ruta crítica supone recursos disponibles, es una cota inferior. Limitar trabajo simultáneo a tres paquetes independientes y serializar si comparten archivos o requieren la misma persona. Reutilizar registros verificados. Pedir a JC solo decisiones materiales, gasto o gates.

`node test.cjs` exige ocho recomendaciones correctas y rechazo de entradas inválidas. Regla simple que solicita O2 ante señal prometedora y reporta nulo en otro caso acierta 2/8 en escenarios deliberadamente adversariales. Es un control de lógica, no evidencia de ahorro real. Antes de cambiar defaults versionar, contrastar contra telemetría independiente y repetir pruebas. El demo no representa consumo real.

## T11 · Consumo observado y bloqueo previo

[P11: estimación y bitácora T11](BUDGET_LEDGER.md). Usa la estimación para decidir alcance;
usa la bitácora para medir intentos reales y aplicar límites antes de invocar una herramienta.
No sumes ambos artefactos ni interpretes un dato desconocido como 0. En edición el modo es
`offline`; ningún resultado de P11 concede permiso, cambia gates ni inicia una llamada por sí solo.
