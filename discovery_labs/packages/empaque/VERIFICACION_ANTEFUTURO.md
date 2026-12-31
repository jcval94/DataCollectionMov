# Empaque Ross · revisión editorial del 28 de diciembre

Se conserva el piloto FEC01, sus rondas y sus preferencias. La versión elegida por JC para preparar multimedia es la de PR #127, commit `72ad434b96f0976062ccdda3f5ab444f3d9bb7db`, SHA-256 `91d128790e8c6bed29cf3ddbe9d6f903afd1530312af268739734a0585d17741`. No es una aprobación científica. T19 y los permisos existentes no cambian.

## Evidencia de alineación

| Prueba | Resultado |
|---|---|
| Congelar la ficha nueva, ID distinto | SHA-256 idéntico a los bytes del guion; modo pregunta |
| Marcadores | INTRO, B01–B18, CREDITOS; B16 sin voz |
| Acotaciones de montaje | Excluidas de la locución y de la detección de citas; el original no se modificó |
| Apertura temática | «Y es que tendemos a buscar la perfección.» (16.4 s estimados) |
| Pregunta científica explícita | «¿Se puede predecir la creatividad de una persona?» (120.0 s estimados): **no pasa** la regla de apertura de 30 s si usa esa cita |
| Control diagnóstico | Promesa temática sobre la perfección, texto complementario sobre otra carrera y metáfora original; abre a 16.4 s, paga a 865.0 s; cero errores de reglas y dibujo, contraste 12.3:1 |
| Representación | SVG editable y JPG 1280×720, versiones 320×180 y 168×94; verificación visual a tamaño grande y móvil |
| Votos | Ninguna clave, voto ni elección privada leída o alterada; se conservó el archivo de rasgos existente |

Reconstrucción, en la raíz, sin API ni gastos:

```sh
python discovery_labs/packages/empaque/diagnosticos/verificar_antefuturo.py tmp/empaque/diagnostico-antefuturo
python -m unittest discover -s discovery_labs/tests -p test_empaque.py
```

El control sirve para comprobar la cadena técnica y no forma parte de ninguna votación. No es una evaluación independiente, no mide interés, CTR ni tiempo de visualización. El texto de la introducción y el guion no se han cambiado. No se comprobó si la pareja ganadora de FEC01 sigue vigente porque la votación está abierta; al cerrarla, contrastar su promesa con la nueva versión. Si no encaja, comparar sólo un nuevo par, no repetir toda la ronda. Una eventual revisión de la apertura le corresponde a JC.

## Portabilidad y privacidad

Clon fresco de la rama de Claude, actualizado desde main `933cdf6807938ef7296c790ca053fa2113ab40cc`. Python 3.12.16, Pillow 13.0.0, fontTools 4.61.1, Inkscape 1.4. El Chromium instalado anuncia un ejecutable, pero devuelve 127 porque falta su binario. Se agregó Inkscape como conversor alternativo opcional, sin cambios de dependencias Python; debe estar en PATH. La validación aquí usa Inkscape, no macOS/Windows ni fotos de red. La prueba inicial del paquete en este equipo falló por el conversor; con Inkscape los 46 tests originales pasaron. Los tiempos son sólo estimaciones de locución (889.8 s, incluye el mínimo del corte B16); faltan duraciones audiovisuales reales. Se conservan los límites del PR previo sobre la muestra y la línea base.

La exportación real sólo prepara la pieza elegida, entrada, contrato, procedencia y huellas; las elecciones, claves, comentarios y rúbrica privada quedan en la carpeta de trabajo. No subir la entrega sin verificar derechos y consentimiento. El respaldo del programa no incluye todos los votos ni las rondas archivadas: conservar además las colecciones privadas de votos/elección y las carpetas de ronda en almacenamiento privado. No se han copiado datos privados fuera de su ubicación.

Sin modificar guiones, estados científicos, AI News, recursos remotos, workflows ni sistemas desplegados. No hubo llamadas a modelos, descargas de fotos, compras o publicación.
