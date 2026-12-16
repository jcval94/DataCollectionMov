# Iniciativa AI Discovery Labs — Skills & Methodology v1.0

Registro: [issue #45](https://github.com/jcval94/DataCollectionMov/issues/45). El tablero exacto no pudo verificarse: este registro no equivale a alta en GitHub Projects. No duplicar tablero ni tickets. Inicio real P00: 2026-12-14 CDMX. Estado P00: en revisión al abrir PR; cierre no declarado. Resto backlog, no asignado ni ejecutado. Owners son roles, no personas asignadas. Costo monetario no medido; fechas fin no registradas hasta cierre.

| Orden | Depende de | Owner lógico / archivo propio | Entrega y aceptación | Estimación orientativa h-agente |
|---|---|---|---|---:|
| P00 | — | Coordinación / shared/methodology | auditoría, frontera, fixtures, pruebas, revisión | 4–8 |
| P01 | P00 | Scout / episode-scout | perfil, score separado de E1; rechazar fuente sin acceso/derechos | 3–6 |
| P02 | P00 | Question Forge / question-forge, model_catalog con integrador | reconciliar catálogo 112 vs 24 familias; cinco propuestas, modelo y contraste, no entrenar | 6–12 |
| P03 | P00 | Red Team / scientific-red-team | ledger y revisión independiente, fuga/causalidad/nulos; sin aprobar ciencia | 4–8 |
| P04 | P00 | Visual / scientific-visual-storytelling | diseños, ejemplos, distinguir medición e ilustración, QA móvil pendiente | 4–8 |
| P11 | P00 | Recursos / resource-optimizer | modalidades, presupuesto y stopping rules; costos desconocidos null | 3–6 |
| P05 | P02–P04 contratos | Narrativa / narrative-architect | >=10 arquetipos, hasta 3 rutas, evidencia por beat, arco interno | 5–10 |
| P06 | P05 | Audiencia / audience-simulator | orquestar ojos frescos/retención existentes, lectura ciega | 4–8 |
| P07 | P01 temprano, P05/P06 final | Packaging / title-thumbnail | 3–5 parejas, promesas pagadas, derechos | 3–6 |
| P08 | P04–P07 | Animatic / animatic-builder | preview no publicable, timing estimado, slates de error | 5–10 |
| P09 | P04/P05/P08 | Media / media-director | manifest/cues, provenance, derechos, fallbacks, retiming | 6–12 |
| P10 | P08/P09 | QA / production-qa | calidad técnica, editorial, derechos, master y autoridad separados | 5–10 |
| P12 | P05/P08, métricas | Learning / learning-loop | registro comparable, métricas reales tras publicación; fixtures sintéticos | 4–8 |
| P13 | P01–P12 | Integración / shared/methodology | revisión independiente, release, generalización y CI | 8–16 |

64–128 horas-agente (hipótesis heredada del plan, no medición ni plazo de calendario); ajustar con tiempos reales. WIP 3–4. P01, P02 y P11 no comparten archivos de skill; P03/P04 siguientes según capacidad. P00/P13 únicos dueños de contracts.json; cambios por propuesta versionada, no ediciones simultáneas. Cada orden tiene un revisor distinto, aún no asignado. Las instrucciones detalladas P01–P13 del plan aprobado siguen vigentes; esta tabla no las sustituye.

**Condiciones de liberación:** interfaces P00 revisadas, tablero confirmado o alternativa explícita, casos sintéticos y pruebas ejecutables. No disparar investigación ni publicación. P02 requiere recuperar catálogo aprobado de 112 entradas y mapearlo a IDs Mxx canónicos; hasta entonces su ampliación de catálogo está bloqueada, no su diseño de adaptador. P01 puede preparar fixtures una vez aceptada la interfaz. Ningún Pxx se marca terminado por existencia de SKILL.md. Usar la DoD de SKILL_STANDARD.md y el plan aprobado.

## Campos del tablero
Pxx, estado, prioridad, owner/revisor real, dependencias, fecha inicio/fin real, estimación revisada, costo medido/null, entrada/versión, salida, evidencia, PR, revisión, bloqueo y decisión de cierre. Backlog → ready → in_progress → review → merged/approved, blocked o discarded con motivo. No inventar personas, fechas o resultados.
