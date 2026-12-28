# QA

Validación de integridad de originales, extracción tabular, muestra y contratos de preguntas mediante run.py y validador compartido. Pruebas no acreditan certeza de fuentes ni disponibilidad de datos. Pendiente CI remoto, GIS, modelos e interfaz.

## Resultado local (2026-12-28)
- `run.py --check`: PASS, cinco SHA-256, 41 registros cuantitativos, 26 fichas de fuentes, 12 filas de muestra, 13 preguntas.
- Validador compartido del commit base: PASS, 13 planes de modelado y estadísticos, 29 familias en el catálogo; cero incidencias.
- Los controles prueban estructura e integridad, no validación empírica.
