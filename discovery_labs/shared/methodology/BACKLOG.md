# Iniciativa AI Discovery Labs — Skills & Methodology v1.0

Registro: [issue #45](https://github.com/jcval94/DataCollectionMov/issues/45). El tablero exacto no pudo verificarse: este registro no equivale a alta en GitHub Projects. No duplicar tablero ni tickets. Inicio real P00: 2026-12-14 CDMX. Estado P00: en revisión al abrir PR; cierre no declarado. Estado inicial histórico. Ver la actualización de ciclo al final. Owners son roles, no personas asignadas. Costo monetario no medido; fechas fin no registradas hasta cierre.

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

64–128 horas-agente (hipótesis heredada del plan, no medición ni plazo de calendario); ajustar con tiempos reales. WIP 3–4. P01, P02 y P11 no comparten archivos de skill; P03/P04 siguientes según capacidad. P00/P13 únicos dueños de contracts.json; cambios por propuesta versionada, no ediciones simultáneas. Revisores actuales en el registro inferior. Las instrucciones detalladas P01–P13 del plan aprobado siguen vigentes; esta tabla no las sustituye.

**Condiciones de liberación:** interfaces P00 revisadas, tablero confirmado o alternativa explícita, casos sintéticos y pruebas ejecutables. No disparar investigación ni publicación. Catálogo v03 recuperado y normalizado. Desarrollo aislado sin promoción. Ningún Pxx se marca terminado por existencia de SKILL.md. Usar la DoD de SKILL_STANDARD.md y el plan aprobado.

## Campos del tablero
Pxx, estado, prioridad, owner/revisor real, dependencias, fecha inicio/fin real, estimación revisada, costo medido/null, entrada/versión, salida, evidencia, PR, revisión, bloqueo y decisión de cierre. Backlog → ready → in_progress → review → merged/approved, blocked o discarded con motivo. No inventar personas, fechas o resultados.

## Ciclo del 15 dic 2026 · [evidencia](BENCHMARK.txt)

Todas las órdenes siguen abiertas. Inicio 14 dic para P00 y 15 dic para P01–13. Fin, horas observadas, tokens y costo por orden desconocidos (null). Se usaron agentes de esta sesión, Node y Python. P04 y P07 incluyeron librsvg. P08–10 usaron Pillow, FFmpeg y ffprobe. Sin compras. Nombres de agentes de sesión, sin asignaciones ficticias en GitHub. Las estimaciones y dependencias de arriba se conservan. Estados posibles Backlog, Ready, In progress, Review, Blocked, Accepted, Merged, Discarded. Review indica revisión abierta, no aceptación. Prioridad 1 protege la frontera y la ciencia.

|Orden|Prioridad · estado|Autor / contraste|PR · evidencia y bloqueo de cierre|
|---|---|---|---|
|P00|1 Review|integrador / audit|#46 · 26/26, falta review GitHub|
|P01|2 Review|scout / audit|#47 · 4 perfiles y 4 controles de permisos, falta reserva editorial|
|P02|1 In progress|forge / audit|#47 · cinco tarjetas, falta variedad fuera de binarios y tiempo|
|P03|1 In progress|science / audit|#48 · 2/4 frases nuevas, causalidad requiere revisión humana|
|P04|2 Review|science / audit|#48 · dos anchos, falta interacción en navegador|
|P05|2 Review|story / scout|#48 · 12 arquetipos, falta E2 real|
|P06|2 In progress|story / scout|#48 · 7 diagnósticos, falta panel ciego real|
|P07|2 Review|story / integrador|#48 · 3 SVG pequeños, sin test de audiencia|
|P08|2 Review|production / scout|#49 · 64 s, sin locución|
|P09|2 In progress|production / scout|#49 · selección local, falta búsqueda y verificación externa|
|P10|1 Review|production / scout|#49 · tres pruebas, sin escucha ni E3|
|P11|2 Review|scout / audit|#47 y #48 · 8 decisiones, sin calibración real|
|P12|2 Review|integrador / audit|#49 · 9 rechazos externos, simulación únicamente|
|P13|1 In progress|integrador / audit (pines), revisión integral pendiente|PR de integración · 41 artefactos, falta evaluación reservada|

No se abrió otro tablero. Consolidar #45 si se identifica el privado. La secuencia de PRs apilados evita reescribir ramas ajenas. Al integrar cada base, verificar la base del PR siguiente, comparar solo su delta y repetir CI. No cerrar por la mera existencia del PR.

## Segundo ciclo · 15 dic 2026

[Resultados, pruebas y criterios](CYCLE_02.md). Mismos estados abiertos, sin cerrar tareas ni sustituir el primer corte. Inicio del ciclo 15 dic, fecha de término y costo desconocidos, sin compras. Recurso observado: seis agentes especializados y un integrador, Node y suite Python local. Horas y tokens no medidos.

|Orden|Prioridad y estado|Responsables y revisores de sesión|Resultado y siguiente control|
|---|---|---|---|
|P00/P13|1 Review|integrador, casos de scout y story|Enrutamiento consultivo. Mantener revisión de rutas ambiguas.|
|P02|1 In progress|forge e integrador, audit, scout y story|Redes y geografía. Repetir ensayo ciego con nuevos temas tras corregir unidad de análisis.|
|P03|1 In progress|science e integrador, audit y production|Baja detección de promesas indirectas. No promover.|

P03, tercera ronda del mismo ciclo. El integrador añadió second-read.cjs, production preparó 40 frases y forge y story realizaron lecturas ciegas separadas. [Resultados y límites](CYCLE_02.md#tercera-ronda--cuándo-aporta-valor-otro-lector). Mantener In progress hasta réplica independiente.

## Integración y comité · 15 dic 2026

P00–P13 tienen implementación piloto en main tras fusionar #46 a #51 por orden, hasta 030b0e6. Merged es estado del código. Las condiciones de aceptación científica y editorial siguen abiertas. Los estados anteriores son cortes históricos. Sin release ni aprobación de investigación. Véase #45 para la trazabilidad de GitHub.

P02 · prioridad 1 · Review · [Comité creativo](forge/committee/protocol.md). Integrador y cinco agentes de sesión, revisión de implementación por science. Inicio 15 dic. Esfuerzo observado y costos desconocidos. Node, JSON, nueve planes, cinco finalistas. Requiere réplica frente a autor único antes de aceptación. No se usa la selección de este caso de prueba para aprobar un episodio.
