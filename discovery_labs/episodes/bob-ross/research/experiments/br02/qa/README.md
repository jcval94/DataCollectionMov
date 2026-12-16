# BR-02 · Evidencia de ejecución en navegador

Corte local: 02-12-2026 (ejecución UTC 03-12-2026). **QA técnico PASS, no aprobación científica.**

- Módulo probado: commit [32616534](https://github.com/jcval94/DataCollectionMov/commit/32616534df777b4abe340fd9e7e3e881db2d6980). CI de contratos [47045879502](https://github.com/jcval94/DataCollectionMov/actions/runs/47045879502): success.
- Corrida aislada de Chromium: [47045939921](https://github.com/jcval94/DataCollectionMov/actions/runs/47045939921), job visual 144045601841: success. Rama `qa/ross-br02-browser-20261202`, commit [d5ba383c](https://github.com/jcval94/DataCollectionMov/commit/d5ba383c9f5a8fb210df3bc263a756c2e07d4306); contiene el módulo probado y un workflow exclusivo de esa rama, no de este PR ni de main. Chromium 141.0.7390.37.
- [Resultado JSON original](browser.json). [ZIP de evidencia original](https://github.com/jcval94/DataCollectionMov/actions/runs/47045939921/artifacts/15690586944), descargado y verificado, SHA-256 `ccdb4c024683c4c3b8f1bb1ff428941b7564792a1be91b42c2ce65ac7628b789`; puede expirar. Se conservan aquí el JSON y las cuatro capturas exactas, identificadas por SHA-256 en el manifiesto.
- 15 pruebas unitarias y build determinista PASS. El cierre documental posterior a la corrida solo añade evidencia/README/manifiesto, sin cambiar HTML, generador, script de navegador ni entradas de investigación.

| Ancho (px) | Fichas / categorías | Overflow horizontal BR-02 | Interacción | Descargas exactas | Regreso desde atlas | Errores de página/HTTP/red externa |
|---:|---|---|---|---|---|---|
| 360 | 23 / 8–12–3 | No | Teclado + toque | 2/2 | 3/3 | 0/0/0 |
| 390 | 23 / 8–12–3 | No | Teclado + toque | 2/2 | 3/3 | 0/0/0 |
| 768 | 23 / 8–12–3 | No | Teclado + clic | 2/2 | 3/3 | 0/0/0 |
| 1280 | 23 / 8–12–3 | No | Teclado + clic | 2/2 | 3/3 | 0/0/0 |
| 1440 | 23 / 8–12–3 | No | Teclado + clic | 2/2 | 3/3 | 0/0/0 |

Se sirvió el árbol del repositorio por HTTP de loopback. Se inspeccionaron enlaces locales y anclas, apertura/cierre de detalles mediante teclado y toque/clic, descarga de `coverage.csv` y `candidates.json` con coincidencia byte a byte y enlaces profundos del atlas con selección, recarga y retorno de S01E02, S24E03 y S31E06. No se siguieron enlaces externos en la prueba; las fuentes se consultaron durante la investigación documental.

## Capturas revisadas

- [Móvil 360 · cabecera](br02-360-top.png) y [contenido de Clear Creek](br02-360-clear-creek.png).
- [Escritorio 1280 · cabecera](br02-1280-top.png) y [contenido de Clear Creek](br02-1280-clear-creek.png).

Inspección visual de las cuatro capturas: jerarquía y texto legibles, sin solapamientos ni corte horizontal en las áreas visibles. En móvil la introducción ocupa más de una pantalla; la ficha requiere desplazamiento vertical y la segunda captura muestra su contenido central, no la tarjeta entera. El escritorio presenta tarjetas contiguas. Capturas puntuales, no auditoría visual exhaustiva de cada ficha. Solo representan HTML propio: no hay pinturas, fotografías de origen ni otro material audiovisual de terceros.

## Repetición y límites

Desde el directorio del episodio, con Python 3.10+, Playwright y Chromium instalados en entorno autorizado:

```sh
python research/experiments/br02/build.py --check
python -m unittest discover -s research/experiments/br02 -p 'test_*.py' -v
python research/experiments/br02/browser_qa.py --output /tmp/br02-qa
```

No verifica el lector privado ni el atlas completo, otras familias/versiones de navegador, dispositivos físicos, lectores de pantalla ni conformidad integral de accesibilidad. Repetir tras integración en main o cambios de dependencias/datos/gates. No autoriza sincronizar lector, publicar, ajustar un modelo ni promover O1 a aprobado.
