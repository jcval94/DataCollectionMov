# A34 · Revisión cruzada para JC · 23 de diciembre de 2026

Base de lectura `1cbe3ad487d2ce09addb5b6f0a3a785c89e200b4` después de C32 (#98) y J32 (#97). Responsable Astra. [Coordinación #65](https://github.com/jcval94/DataCollectionMov/issues/65). Dictamen para lectura privada. La revisión de los insumos de Claude y Jake es independiente de su preparación. La adaptación de Astra requiere revisión externa y decisión de JC. No cambia CURRENT_STATUS ni habilita T19.

## Decisiones pendientes de JC

1. **Entrada y regreso al fuego.** Recomiendo conservar el vaquero como promesa visual. [J32-05/06](../j32/MATRIZ.md) sostiene una etiqueta PERSON en 403 emisiones. APT describe al vaquero, pero no consta quién encendió el fuego. Los caminantes de Morning Walk proceden de un reportaje. Mostrar esa atribución en pantalla y comprobar versión y minuto antes de presentar la discrepancia como error de anotación. J32-08 permite ilustrar tres lienzos para un episodio concreto.
2. **Rareza y mapa.** Mantener la prueba que conserva PERSON junto a la que agrupa motivos. La omisión por sí sola no explica la ausencia de Campfire del top diez. Separar 378 fichas de la prueba principal de rareza y 381 sin invitado marcado del mapa. J32-07 documenta por qué el segundo conjunto no acredita autoría. La cercanía en el mapa resume motivos, sin medir calidad ni fechas de ejecución.
3. **Cronología.** Elegir entre el control de 50,24 % solo y añadir el 51,40 % de [#89 y su reproducción](https://github.com/jcval94/DataCollectionMov/pull/89#issuecomment-8012242382) con rótulo exploratorio. Ambas cifras miden orden de emisión entre pares, la segunda queda bajo el objetivo de 60 %. No inferir superioridad ni inexistencia de evolución. Si falta aprobación, quitar la intervención de la red y conservar el salto de ordenar emisiones a pronosticar motivos.
4. **Temporada.** En [T26](../t26/README.md), veinte cortes, 1 − 0,689980 / 0,726663 ≈ 5,05 % de mejora frente al histórico, bajo el 10 % exigido. En otra prueba, 0,709795 frente a 0,687450 da mayor error al combinar métodos. No mezclar referencias. Recomiendo presentar los trece diseños como selección editorial, con sus 29 metas redondeadas como restricciones. Enseñar 7, 10 y 13, dejando la cerca abierta.
5. **Desenlace y permisos.** Separar los siete diseños de Ross de los seis de Hankins. La matriz J32 actualiza el desglose de T31 con evidencia individual adicional. No asumir orden de Ross ni anunciar coincidencias con la propuesta. Cerrar con Peapod y el árbol como lectura personal. Mantener fuera la atribución de autoría por frase. Sin permisos, usar fichas tipográficas y diagramas propios.

## Bitácora de comprobación

Desde la raíz de la revisión indicada, con Python 3 y Node, en una copia limpia. La salida de capítulos se escribe en un directorio temporal nuevo.

```sh
cd discovery_labs/episodes/bob-ross
python3 -B research/j32/check_evidence.py
python3 -B -m unittest discover -s research/j32
node ../../shared/methodology/capitulos/index.cjs armar storytelling/c32/variante-89/entrada.json --raiz . --alternativa 1 --salida "$(mktemp -d)/mapa"
```

J32 dio 21 afirmaciones, 54 referencias y 11 pruebas correctas. El control verifica estructura y coherencia, no permisos ni veracidad externa. Alternativa 1 conserva Alaska antes del catálogo. La estructura editorial anotada admitió 1 de 5.040 permutaciones bajo sus dependencias explícitas. Eso mide restricciones codificadas, no calidad literaria. Revisar, curva y mapa pasaron. La auditoría de evidencia devolvió REVISAR por 16 afirmaciones en borrador. No se marcaron aprobadas para forzar un resultado verde.

Copia privada de locución en Biblioteca, Bob_Ross_Locucion.txt, SHA-256 `0f2abed9bbd11af1708fc72426cfb5e1097ce77b9e927d22f393d34012547a48`. Duración estimada con 1.594 palabras a 157 por minuto, 94 segundos visuales y 18 de pausas. Sin grabación nueva. La adaptación anotada privada no está en Git. Los comandos reproducen las entradas de la revisión, no regeneran la prosa final ni sus controles de lectura.
