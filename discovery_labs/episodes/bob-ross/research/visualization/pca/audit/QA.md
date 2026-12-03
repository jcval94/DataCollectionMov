# QA de entrega — 29 de noviembre de 2026 (CDMX)

## Reproducibilidad
- `python audit_pr20.py --check`: PASS, reconstrucción byte a byte de JSON, HTML y manifiesto.
- `python -m unittest -v test_audit`: 6 PASS.
- Visor PCA existente: 13 PASS + 1 omitido por Chromium local sin binario; `node --check viewer.js`: PASS.
- El manifiesto generado conserva QA formal de navegador no certificado; esta nota recoge las comprobaciones posteriores parciales sin simular tests completos ni cambiar el gate.
- GitHub: árbol `1a45ca38da936de2714ef84a076e1f3c656e30ae` y nueve blobs iniciales cotejados con el clon. PR #30 abierto, borrador y sin fusionar.

## Lector existente
Se recuperó el checkout del lector (commit previo `658b5331fb935bd137ef4cf8c0275dc17023313e`). Se añadió una pestaña de auditoría separada y se empaquetaron los dos HTML exactos del PR: el de auditoría y el visor PLAN_ONLY. La guía previa continúa por defecto; no se reemplazaron guía, HF ni atlas. El atlas publicado ya tiene la misma huella de dataset y soporta selección por ID.
- Static QA: 318 referencias relativas resuelven; ambos HTML coinciden byte a byte con el PR.
- Publicación privada exitosa, commit de fuente `ca60b4a31218f608cc194d154c5554734c94bd79`, despliegue `appgdep_6b0cf09bf45081918a89e456640ff7df`.
- [Abrir directamente la auditoría](https://bob-ross-laboratorio-jc.jcval94.chatgpt.site/informes/research/visualization/pca/audit/index.html), o seleccionar PCA · auditoría no aprobada en el lector. Permisos sólo propietario, sin modificación de acceso.
- Navegador cloud sobre el preview del mismo checkout: se observó la guía por defecto, la pestaña nueva, resumen y distintivo NO APROBADO, 32 barras reales, 40 desplegables y 28 filas de comparación. Primera barra 174.25/738 px, coherente con proporción archivada 23.7%. Teclado Enter abre PC1, muestra extremos. Enlace S26E06 abre el atlas con su botón seleccionado; regresar a pestaña recupera el informe. Capturas inspeccionadas a ~1363 px de ventana.
- Producción devuelve la pantalla de acceso esperado con return_to de la ruta de auditoría; se comprobó el despliegue mediante el servicio, no el contenido autenticado de producción. No se certificaron viewport exactos 360/390/768/1280/1440, todas las interacciones, ni QA científico/estadístico. Ningún nuevo experimento ejecutado.

## Gates
HF-02 PENDING; PCA PLAN_ONLY; O2/O3 y audiovisual sin activar. La vista privada es auditoría de archivo, no una publicación científica de resultados revisados. Sin aprobación inferida.
