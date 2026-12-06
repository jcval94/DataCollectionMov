# BR-02 · ¿Qué paisajes de Bob Ross podrían existir en la Tierra?

**Borrador de investigación documental y geográfica O1; no es una geolocalización ni un modelo ejecutado.** Base fijada: `77af440ab8efb83ef2e7fe7957412589c985b298` (PR #29). HF-02 PENDING; O2 bloqueado; O3 condicional; audiovisual bloqueado. Sin cambios al banco canónico, guía, checkpoints o lector: se entrega módulo aislado al integrador.

## El hombre detrás de los paisajes

Ross creció en Florida y sirvió veinte años en la Fuerza Aérea de EE. UU. Fue destinado a Eielson, Alaska, y tomó clases de arte en Anchorage; los veinte años corresponden al servicio total, no a su residencia. En *Two Seasons* él mismo recuerda haber vivido allí aproximadamente doce años. Ese recuerdo es un testimonio, no un expediente de destinos. La empresa describe el impacto del paisaje de Alaska y el aprendizaje de William Alexander de la técnica al óleo húmedo sobre húmedo. Las clases televisivas (1983–1994, según el catálogo y Smithsonian; BRI emplea 1982–1994) duraban aproximadamente media hora. La técnica y el formato enseñan a construir paisajes, no necesariamente a copiarlos.

Los 403 episodios del CSV de FiveThirtyEight (Walt Hickey, CC BY 4.0) incluyen 381 con GUEST=0 y 22 invitados; Steve, su hijo, está marcado en once. Se registran tres perfiles de ceros (S09E10, S15E04, S26E10), no cuadros vacíos. La unidad es el episodio emitido, no el lienzo ni el lugar fotografiado. El Smithsonian identifica tres versiones de *On a Clear Day*, de referencia, televisiva y de libro; conocer esas versiones no resuelve su localización. Ross murió de linfoma en 1995; no hay cronología clínica fiable para inferir sentimientos desde escenas. El contexto histórico, enfermedad, legado, cuatro obras incorporadas a Smithsonian en 2019 y disputa histórica de derechos se conservan en [CONTEXT_BRIEF](../../CONTEXT_BRIEF.md). El archivo institucional, la propiedad de cada lienzo y el derecho a reproducirlo no son equivalentes.

## Respuesta provisional

El caso específico más sólido de esta búsqueda es **S01E02, Mt. McKinley**: la descripción oficial identifica un accidente geográfico de Alaska conocido también por su nombre tradicional Denali. No se ha verificado el encuadre ni el lugar de observación; la descripción menciona un lago que no aparece como etiqueta del CSV fijado. Wonder Lake es una vista documentada por NPS, *no* una atribución al lienzo.

El testimonio televisivo de Ross confiere respaldo regional a *Northern Lights* y *Florida's Glory*: en el primero anuncia un tema de Alaska, en el segundo explica el homenaje a Florida. En *Deep Wilderness Home* distingue fotos de espectadores e ideas inventadas; en *Two Seasons* elige dónde poner la montaña y practica dos estaciones. Son controles adversariales a la inferencia automática de origen. Los paisajes pueden mezclar memoria, fotografía, pedagogía e imaginación.

**Resultado del cribado:** 403 títulos del atlas inspeccionados como orientación; revisión documental selectiva, no visionado exhaustivo. 23 fichas distintas, anfitrión GUEST=0: 8 categoría 1 (1 accidente geográfico nombrado y 7 referencias regionales), 12 categoría 2, 3 categoría 3 (tras la segunda pasada documental). Ninguna vista exacta verificada. Los otros 380 episodios quedan **SIN FICHA / NO CLASIFICADOS**, no imaginarios por defecto. Las proporciones de las 23 fichas no estiman prevalencia del catálogo: selección intencional por topónimos, rasgos e interés documental. No se estiman probabilidades, IC ni p-valores.

## Seguimiento documental (segunda pasada, PR #35)

- **S01E02 · Mt. McKinley (A1):** el testimonio autobiográfico de *Early Autumn* (S26E08) sitúa a Ross cerca del monte, pero no identifica el encuadre de S01E02. Wonder Lake, Reflection Pond y Byers Lake, más una perspectiva meridional, son referencias independientes para contrastar. Ninguna vista exacta verificada.
- **S24E03 · Teton Winter (B1):** título corroborado por el índice del libro oficial, pero sin declaración primaria recuperada sobre Wyoming. Cunningham Historic Cabin, Mormon Row y Snake River Overlook son controles geográficos, no localizaciones de la pintura.
- **S31E06 · View from Clear Creek (C2 → B1):** la transcripción de PBS permite localizar la analogía de Ross con colinas de Carolina del Norte y Misuri mientras pinta; también documenta elecciones imaginativas. Blue Ridge y Ozarks son análogos, no identificaciones. Los arroyos homónimos de Tennessee y Colorado muestran la ambigüedad del título. El arroyo representado sigue sin resolver.
- [PROVENANCE_FOLLOWUP.md](PROVENANCE_FOLLOWUP.md): registro de búsquedas positivas/negativas, criterios de cambio, alternativas de comparación, localizadores a tres manuales oficiales (sin acceso al interior) y plan de refutación. No se amplió la muestra ni se estimó similitud.

## Navegación y archivos

- [index.html](index.html): fichas, controles adversariales, tabla por categoría; enlaces al atlas por ID. Vista de desarrollo, no publicación en lector.
- [candidates.json](candidates.json): juicio documental y comparativo por episodio (manual, versionado, no resultado de clasificación automática).
- [sources.json](sources.json): productor, URL, localizador, fecha de consulta, acceso y alcance; solo metadatos y paráfrasis. Las fuentes PBS y APT pueden compartir metadatos de producción y no son testimonios independientes entre sí.
- [coverage.csv](coverage.csv): censo de IDs, atribución, estado de revisión y categoría (si existe), incluidas 380 filas sin clasificación. No duplica los motivos del atlas.
- [PROTOCOL.md](PROTOCOL.md): reglas de evidencia, selección, muestreo, modelo planificado, criterios de cierre y derechos.
- [manifest.json](manifest.json): hashes, estados, limitaciones y QA; no confundir validación técnica con aprobación científica.

El mapa de supuestas ubicaciones **no procede**: la montaña nombrada es un referente, no un encuadre; los demás son regiones, analogías y topónimos ambiguos. Una matriz tabular conserva las alternativas sin precisión cartográfica espuria. Ningún pin, coordenada o distancia inventada; las páginas NPS/Parks Canada y Luontoon enlazadas permiten estudiar las geografías reales.

## Reproducibilidad

Desde el directorio del episodio de un checkout de la base:

```sh
python research/experiments/br02/build.py
python research/experiments/br02/build.py --check
python -m unittest discover -s research/experiments/br02 -p 'test_*.py' -v
python research/experiments/br02/browser_qa.py
```

Python 3.10+ sin bibliotecas de datos externas. Para QA visual, instalar Playwright y Chromium en un entorno autorizado o indicar un binario funcional mediante --chromium; --output guarda capturas y browser.json.  browser_qa.py requiere Playwright y Chromium funcionando; no descarga activos. El generador verifica hashes de CSV/atlas/registro, IDs, autoría, títulos, etiquetas de las fichas y referencias; reconstruye la cobertura y HTML de forma determinista. La selección manual y revisión de fuentes se reproducen consultando localizadores, **no** son inferencia automatizada. Si cambia el gate, se exige reconciliación explícita: no se activa un modelo automáticamente.

**Siguiente decisión científica:** consultar legalmente el interior de los tres manuales oficiales R001/R024/R031 y recuperar narración primaria verificable de S01E02 y S24E03; comprobar procedencia fotográfica o histórica antes de cualquier atribución. Para S31E06, resolver título/arroyo con evidencia independiente, no con el análogo regional. Construir y verificar una colección de vistas georreferenciadas y debidamente licenciadas solo después de revisar el protocolo y autorizar la siguiente etapa; no entrenar con la ficha regional como etiqueta verdadera.

## QA de esta ejecución

- 15 pruebas Python pasaron (incluye contraste de los 403 registros CSV/atlas, categorías y referencias, cierre ante cambio de gate, etiquetas de Mt. McKinley, HTML sin recursos activos, outputs byte a byte).
- Chromium real 141.0.7390.37: PASS en 360, 390, 768, 1280 y 1440 px, descargas byte a byte, teclado/toque/clic, enlaces locales y retorno de tres fichas desde el atlas; cero errores de página, HTTP y solicitudes externas. [Corrida aislada](https://github.com/jcval94/DataCollectionMov/actions/runs/47045939921), [evidencia y capturas](qa/README.md). El intento local sin binario fue sustituido por esta ejecución real; no se verificó el lector privado ni se publicó nada.
- Los enlaces a archivos del repositorio y atlas se construyen relativos al episodio. La red se usó únicamente para leer metadatos y pasajes públicos; sin capturas ni activos de terceros.
- [Cierre y traspaso al integrador](HANDOFF.md): búsquedas finales, límites, estado de gates y condiciones de reapertura.
