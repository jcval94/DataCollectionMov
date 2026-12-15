# QA P00 — evidencia y límites

Fecha 2026-12-14 CDMX. Ejecutado en el entorno JavaScript de coordinación: las mismas funciones validate y selfTest que se guardan en validate.cjs; 22/22 comprobaciones pasaron. El segundo pase ejecutó además tres entradas malformadas sobre la lógica exacta del archivo recuperado del commit anterior y corregido. No se ejecutó todavía el wrapper Node CLI en ese entorno; se añadió un test Python que invoca ambos modos CLI dentro de la suite compartida existente, con skip explícito si Node no está instalado. Comprobar el resultado real del PR antes de cerrar. No se ejecutaron modelos, agentes externos, tests de repositorios externos ni investigaciones. No se usaron datos de Ross.

- PASS — six valid fixture profiles
- PASS — duplicate ID
- PASS — wrong version
- PASS — wrong type
- PASS — synthetic approval
- PASS — blocked reason required
- PASS — wrong owner
- PASS — wrong scoped ID
- PASS — bad rights
- PASS — prototype-name artifact type rejected
- PASS — null artifact rejected
- PASS — non-array bundle rejected
- PASS — complete 12-type synthetic exchange
- PASS — unknown reference
- PASS — cross episode reference
- PASS — O2 without trigger
- PASS — reference-only cannot auto-mount
- PASS — usable needs provenance
- PASS — invalid timing
- PASS — metric needs denominator
- PASS — synthetic metric is not observed
- PASS — negative resource budget

Los fixtures son intencionalmente pequeños: pintura categórica, temporal, supervisado con fuga, geografía artificial, faltantes y derechos inciertos. Los casos de fuga/insuficiencia son datos para futuras evaluaciones P02/P03; este harness no demuestra que un modelo detecte fuga, causalidad o sesgo. Valida tipos mínimos, IDs, propietarios, referencias dentro del bundle, estados, triggers y algunos límites. No valida autenticidad de aprobación, hashes, licencias reales, todos los enums/campos anidados ni contenidos de E1. No constituye una nueva autoridad. Las aprobaciones sintéticas fallan; la revisión humana real debe seguir el protocolo vigente.

Baseline de calidad semántica y creatividad: aún no ejecutado (P01–P13). Revisión independiente: pendiente. Integración CI del harness: test añadido a shared/validators/tests; ejecución real pendiente; no se modificaron workflows existentes. Verificar diffs del PR para asegurar que no hay cambios en episodios ni recursos externos. No declarar P00 cerrado hasta revisión, confirmación de tablero y ejecución CLI.
