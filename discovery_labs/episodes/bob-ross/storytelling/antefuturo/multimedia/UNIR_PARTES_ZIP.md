# Cómo unir el ZIP

El conector de Drive no sube archivos de más de 7 MB, así que el ZIP de la biblioteca (132 539 080 bytes) va en 21 partes.

1. Descarga las 21 partes `Ross_Biblioteca_Ampliada_20261229.zip.parte00` … `parte20` y `SHA256SUMS.txt` en una carpeta vacía.
2. Únelas en orden:
   - macOS o Linux: `cat Ross_Biblioteca_Ampliada_20261229.zip.parte* > Ross_Biblioteca_Ampliada_20261229.zip`
   - Windows (cmd): `copy /b Ross_Biblioteca_Ampliada_20261229.zip.parte00+Ross_Biblioteca_Ampliada_20261229.zip.parte01+…+Ross_Biblioteca_Ampliada_20261229.zip.parte20 Ross_Biblioteca_Ampliada_20261229.zip`
   - PowerShell: `Get-ChildItem Ross_Biblioteca_Ampliada_20261229.zip.parte* | Sort-Object Name | Get-Content -AsByteStream -ReadCount 0 | Set-Content Ross_Biblioteca_Ampliada_20261229.zip -AsByteStream`
3. Comprueba: SHA-256 del ZIP unido = `a9dc855d894fb59b4078eacb47e765272e6f3216ec7ce6a6f725e238f370290d` (`shasum -a 256` o `Get-FileHash -Algorithm SHA256`).
4. Descomprime. Todo lo que trae ya está también suelto en las carpetas 03 a 06 de Drive, salvo la capa ProRes `B02_pregunta_cual_salio_primero_ALFA.mov` (50 MB), las fichas `.json` de cada archivo y los scripts de `gen/`.
