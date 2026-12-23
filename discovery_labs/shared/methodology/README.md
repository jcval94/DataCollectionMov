# AI Discovery Labs — metodología de skills v1.0.0-rc.1

**Comité creativo** · [Cinco preguntas de bibliotecas](forge/committee/QUESTIONS.md) · [Procedimiento](forge/committee/protocol.md) · Diseño sintético previo a HF-00.
**Para agentes** · [Seleccionar módulo](router/SKILL.md) · [Segundo ciclo de evaluación](CYCLE_02.md)


**Piloto experimental 0.1.0, 15 dic 2026** · [Recetario](RECETARIO.md) · [Registro](registry.json) · [Estado](BACKLOG.md) · [Resultados](BENCHMARK.txt) · [Evaluación y handoff](REPORT.md). La numeración v1.0 identifica la iniciativa. No hay release aprobada.

**Estado:** P00, propuesta versionada para revisión. No reemplaza la receta de discovery_labs ni cambia sus gates. Iniciativa: [#45](https://github.com/jcval94/DataCollectionMov/issues/45). Auditar y desarrollar solo aquí; otros repositorios exclusivamente lectura. El registro científico, claims aprobados y checkpoints del episodio conservan su autoridad.

## Archivos y uso
- [REUSE_MATRIX.md](REUSE_MATRIX.md): inventario, evidencia, madurez, compatibilidad y decisión.
- [SKILL_STANDARD.md](SKILL_STANDARD.md): formato y Definition of Done.
- [contracts.json](contracts.json): registro de interfaces iniciales, no sustituye esquemas canónicos.
- [fixtures.json](fixtures.json): seis casos pequeños originales y sintéticos, sin Ross.
- [validate.cjs](validate.cjs): validador de frontera y self-test sin dependencias externas.
- [BACKLOG.md](BACKLOG.md): órdenes, dependencias y ownership lógico; no simula asignaciones reales.
- [QA.md](QA.md): ejecución comprobada y limitaciones.

Ejecutar desde la raíz:
```sh
node discovery_labs/shared/methodology/validate.cjs --self-test
node discovery_labs/shared/methodology/validate.cjs --validate discovery_labs/shared/methodology/fixtures.json
```

## Decisiones
1. Conservar las seis skills actuales bajo shared/skills/. Cada agente modifica únicamente su módulo asignado, con PR independiente. No instalar un segundo runtime. El flujo existente carga instrucciones a partir de AGENTS.md y las skills; no se presume autodescubrimiento de cualquier agente.
2. Intercambio JSON versionado y artefactos markdown/HTML derivados. Los contratos iniciales son una frontera de intercambio, no un nuevo banco de preguntas ni una nueva evaluación científica. P02 implementa adaptador al banco canónico y P03 al ledger existente; E1/E2/E3 y HF mantienen identificadores/estados y autoridad.
3. La metodología debe funcionar con archivos locales, fixtures, Node sin dependencias para el validador y validadores científicos existentes. Los modelos, FFmpeg, TTS, ADN y NLE son adaptadores opcionales posteriores; ningún token, credencial, servicio de pago o repo externo requerido en runtime. Preservar rutas relativas, hashes, formatos portables y exportaciones, no rutas de usuario.
4. Los artefactos de prueba son sintéticos; no ejecutar análisis, ni cambiar datos, resultados, estado, guía, lector o rama de Ross. [Estado de referencia](https://github.com/jcval94/DataCollectionMov/blob/60329f2073a214123bab37cad3b14de5a4a78dbe/discovery_labs/episodes/bob-ross/research/CURRENT_STATUS.md) mantiene HF-02 y PCA sin aprobación global. El PR #28 fusionado es integración técnica, no aprobación científica.
5. El registro de trabajo público es el issue #45; no fue posible identificar con certeza el tablero específico. Las asignaciones de esta sesión figuran en BACKLOG.md. No crear otro tablero ni fingir sincronización. Una vez identificado, vincular y deduplicar.
6. Ninguna adaptación de otro repo queda autorizada para copiar material por el mero acceso público. Verificar titularidad y licencia por archivo antes de portar código; registrar procedencia; no incorporar transcripciones o multimedia de terceros. Revisión de derechos y privacidad fail-closed.
7. E1 antes de resultados; E2 antes de trama; E3 antes de entregar; O2/O3 por triggers y decisiones humanas; scripts/producción/publicación requieren autoridad existente. Cambios de ritmo no reabren ciencia. Los nuevos scores complementan, no sustituyen, esos gates.

## Flujo y ownership
P00/P13 son integradores de interfaces compartidas. P01 perfil/candidato; P02 pregunta/E1; P03 evidencia y claim; P04 visual; P05 beats/escenas; P06 evaluación; P07 packaging; P08 estimación audiovisual; P09 media/derechos; P10 QA; P11 presupuesto; P12 métricas. Un contrato puede representar una vista de un artefacto canónico, no crear una segunda autoridad. Los outputs de prueba son borradores o validados por contrato, nunca aprobación científica/editorial por sí mismos.

## Estado
El diseño inicial P00 por sí solo no activa P01–P13, no certifica capacidades de terceros y no cierra P00 hasta revisión independiente, ejecución local/CI del harness, confirmación del tablero e interfaces. No se debe bloquear la investigación existente por estos trabajos; solo la promoción de la nueva metodología.

**P05a (capítulos):** [arquitectura narrativa por capítulos](capitulos/SKILL.md), previa al guion: arma la cadena pregunta → resultado → pregunta desde las bitácoras y la mide. Experimental; no está en el enrutador ni en `registry.json`. [Comparación con el método actual](capitulos/COMPARACION.md). Desde 0.2.0 dice qué capítulos dependen de cuáles, prueba barajarlos y quitarlos, separa voz, tiempo para mirar y pausas, y entrega el mapa que la skill `guion` exige en episodios de datos.

**P11 (T11):** [bitácora y límites de consumo por intento](optimizer/BUDGET_LEDGER.md). Separada del plan estimado; modo sin llamadas API para la edición.
