# QA · BR-15 (29-11-2026)

- Verificado hash y población real Ross usando `run.load()`; no acceso a datos IMDb.
- `python -m unittest -v test_br15`: 12/12 pruebas PASS. Los ratings de prueba son artificiales, no episodios reales.
- Invariante importante: modificar todas las respuestas sintéticas de la temporada retenida no cambia ninguna de sus predicciones OOF ni parámetros de ese fold; B0 usa solo y de train. Revisados exclusión de metadatos, discrepancias, duplicados, nulos/rangos, gates y métricas.
- Smoke test privado con fixture: generados y eliminados seis SVG (votos, motivos, OOF/residuo, comparación, Elastic Net, RF). No se conserva ni presenta ningún resultado artificial.
- `python build_report.py`: HTML determinista a partir de conteos candidatos. QA DOM estático con lxml: encabezado, estado bloqueado, aria-label, rutas locales y ausencia de activos remotos. No hay datos IMDb ni gráficos de resultados.
- QA visual en navegador a 360/1280 y demás resoluciones: **PENDIENTE**, se intentó Chromium pero el ejecutable de sistema apunta a un binario ausente; Playwright no tiene binario local instalado. No se certifican render, contraste visual, teclado, tap o lector remoto.
- Resultados, revisión científica y publicación: **NO EJECUTADOS / PENDIENTES**. No se modifica el lector común, no se aprueba checkpoint.
