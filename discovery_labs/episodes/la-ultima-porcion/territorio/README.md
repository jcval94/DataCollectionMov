# La última porción · corte territorial y auditoría del 28 de diciembre de 2026

El primer mapa responde qué parte de la población censada se puede asociar por clave a la cartografía disponible. La inseguridad alimentaria requiere otra fuente. Usamos todas las localidades urbanas de los municipios 02004, 07089, 12001 y 21114 y las 16 alcaldías de CDMX. El perímetro excluye municipios metropolitanos vecinos.

## Cómo reproducirlo

Python 3.12.16, Linux, pip. Desde esta carpeta ejecutar en un entorno virtual limpio:

    python -m pip install -r requirements.txt
    python construir.py

Se descargan cinco ZIP estatales del Censo 2020 y cinco GeoJSON del Catálogo Único de Claves Geoestadísticas de INEGI sin claves de acceso. Para reutilizar archivos originales, ejecutar `python construir.py ruta_a_cache` con los nombres del manifiesto. Usar una carpeta vacía para renovar. Comparar SHA-256 con el manifiesto de referencia antes de comparar resultados. El servicio es mutable. El programa detiene el proceso si cambia la edición vectorial. Los enlaces de descarga están en resultados/manifest.json. saved_utc corresponde a la modificación local de los bytes guardados.

Fuente INEGI, Censo de Población y Vivienda 2020 y Marco Geoestadístico de diciembre de 2025. Elaboración propia bajo los [términos de uso](https://www.inegi.org.mx/inegi/terminos.html). [Servicio vectorial](https://www.inegi.org.mx/servicios/catalogounico.html). En Git se versionan el generador, el manifiesto y los CSV de control. Los polígonos y el mapa se regeneran. El ZIP de entrega incluye ambos.

## Cómo leer el resultado

Abrir resultados/ageb.shp junto a sus componentes en QGIS. CRS EPSG 6365 en grados, mapa en EPSG 6372. cvegeo es texto de 13 posiciones, ciudad identifica el perímetro, pob20 es población censada por clave y reparada indica si se corrigió geometría. Conservar los nulos. El mapa muestra coincidencias de claves, sin garantía de que un perímetro se haya mantenido idéntico.

En cobertura.csv, total_municipal suma los totales municipales, pob_ageb20 suma únicamente los registros de AGEB urbana (MZA 000, AGEB y localidad distintas de cero). Nunca sumar de nuevo sus manzanas. ageb20 y poligonos25 cuentan unidades en cada corte, comunes es la intersección, solo20 y solo25 son diferencias, pob_solo20 es la población sin polígono y reparadas cuenta correcciones. sin_poligono.csv conserva las claves excluidas del mapa.

La prueba con los diez archivos originales verificó CRC de los ZIP, unicidad de claves, enlace 1 a 1, geometrías, conservación de población y reapertura del shapefile. De 4,343 claves censales y 4,370 polígonos hay 4,320 coincidencias. Se conservaron 50 polígonos sin cifra y 23 claves sin polígono con 35,115 habitantes. Población enlazada 13,593,146 de 13,628,261 en AGEB urbanas. La diferencia frente al total municipal de 13,957,920 incluye además 329,659 personas fuera de ese universo urbano.

Tapachula tiene 99,505 residentes fuera de la suma urbana y otros 2,633 sin clave coincidente. Mantener un escenario municipal separado. Tijuana concentra 45 de las 50 geometrías sin clave censal. Antes de distribuir demanda, recuperar el marco 2020 o equivalencias y comprobar límites. No imputar ceros ni repartir por superficie.

## Auditoría parcial de la investigación

Usar revision.csv para las cuatro filas revisadas. El inventario de 41 filas conserva la transcripción original. Bloquear su campo recoverable_fraction para modelado hasta validar cada denominador. Quedan 37 filas sin cotejo individual en este corte.

- [CCA, CEDA](https://www.cec.org/files/documents/publications/ceda_es.pdf), páginas 1–5. Los puestos de frutas y verduras originaron 32,725 t anuales de desechos según datos de 2020. El 39 % corresponde a intención de donar o regalar entre encuestados. Aplicarlo al tonelaje confunde comerciantes con kilos. La donación de más de 318 t de marzo de 2020 a marzo de 2021 tampoco permite estimar una tasa recuperable del mismo flujo. Descartar 0.0097 y 0.39 como coeficientes.
- [Red BAMX 2023](https://bamx.org.mx/wp-content/uploads/2024/05/informeanual2023.pdf), páginas PDF 11 y 14, lectura visual. Sí existe denominador de supermercados. El reporte registra 41,998,772 kg y 2,887 tiendas activas. Dividir entre tiendas y 365 arroja 39.86 kg por tienda y día calendario bajo participación anual completa. Faltan días efectivos, distribución y desglose local. Al Rescate informa 271,235 kg y 904,119 porciones. El cociente de 0.30 kg describe ese programa. Ninguno de los dos flujos acredita recuperación del 100 % ni oferta adicional.

SHA-256 de los PDF consultados, en ese orden:

    1f7819cca912ea89ce456259401c585cb786e3606201cd604208a286b667bedd
    7daf11bfdaefaf0eff31365acbca8c96db663d5bc4eb05c8e36d5bf9a4437e7c

## Bitácora y pendientes

Se consultaron el catálogo, pruebas y perfiles H0/GEO del repositorio. Las pruebas de portal no validan estos archivos. Se usó descarga directa y validación del contenido. El portal de SEPOMEX denegó acceso y la API de CP de CDMX respondió 403. Las rutas exploratorias de DENUE bajo contenidos/masiva/denue devolvieron HTML de página no encontrada. No se incorporaron esas respuestas al dataset. Siguen pendientes polígonos postales, directorio por SCIAN, equivalencias, cruce por manzana, indicadores alimentarios y capacidad de recepción. Para el primer piloto comparar rescate ya realizado y excedente adicional por tienda y día con registros de pesaje y rechazos.
