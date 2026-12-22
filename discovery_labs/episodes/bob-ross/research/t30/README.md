# T30 · ¿Qué cuadro desafía más el repertorio de Bob?

**Resultado aislado, no revisado.** En 378 fichas sin GUEST ni ceros, dos métodos de coocurrencia señalaron *Night Light* (S03E08, seis motivos reducidos: acantilado, mar, olas, noche, nube y estructura; etiquetas fuente incluyen faro). Retirar la ficha y calcular sobre las otras 377 produce el mayor score del árbol (22.50 nats) y de distancia a cinco vecinos (0.50). La frecuencia independiente, en cambio, prefiere *Rowboat on the Beach* (S24E10, ocho motivos reducidos). **No hay un único ganador que sobreviva a todas las representaciones** ni un modelo que haya superado la puerta de promoción.

| Método | Ruptura de coocurrencia (1,890 pares) | Alterar un motivo (1,890 pares) |
|---|---:|---:|
| Conteo, control | 50.0% | 50.0% |
| Frecuencia independiente | 67.2% | 62.5% |
| Árbol conjunto | 82.4% | 78.5% |
| Vecinos Jaccard | 85.1% | 82.8% |

La métrica es la proporción de pares en que el artificial obtiene score mayor que el caso real (empates cuentan 0.5); no es accuracy de una etiqueta de rareza. Todos los artificiales conservan su cantidad de motivos. El árbol gana a independencia por 15.2/16.0 pp y al conteo, pero pierde con Jaccard por −2.7 pp (IC bootstrap temporada −4.6 a −0.5) y −4.3 pp (−7.0 a −1.6). Por tanto falla el gate ex ante. Jaccard es comparador, **no se promueve post hoc**. En la variante principal el score de Jaccard correlaciona 0.108 (Spearman) con conteo de motivos (árbol 0.488; independencia 0.615).

**Robustez.** En 100 perturbaciones de temporadas, Night Light pertenece al top-10 del árbol en 86%; mediana de seis coincidencias del top-10 con el ajuste completo. Es estabilidad descriptiva, no predicción independiente. Cambiar de 26 motivos reducidos a 64 etiquetas originales reduce solapamiento del top-10 del árbol a 3/10; primera ficha del árbol pasa a Dock Scene, S07E12, y del vecino a Country Life, S06E10. En las 403 fichas completas, Jaccard señala *Pot 'O Posies* (S29E10, invitado marcado, única flor anotada en esa ficha); Night Light sigue primero por árbol, Rowboat primero por frecuencia. Con 381 fichas, Jaccard coloca las tres fichas con todas las marcas en cero por delante; no sabemos si son cuadros sin motivos.

**Respuesta para la historia:** entre paisajes anfitrión comparables, imagina un faro bajo un cielo nocturno, sobre olas y un acantilado. *Night Light* es candidato a romper el patrón del catálogo; no es el “más raro de Bob” universalmente. La rareza también depende de cómo lo contamos. No usar imágenes sin autorización ni convertir títulos en prueba de contenido visual. Posibles diferencias editoriales o de codificación permanecen.

## Reproducir

```sh
OPENBLAS_NUM_THREADS=1 python -B -m unittest -v test_surprise
OPENBLAS_NUM_THREADS=1 python -B surprise.py --output /tmp/t30.json
cmp /tmp/t30.json results/report.json
```

6/6 pruebas sintéticas, dos corridas idénticas, 3.1 s observados en la segunda (CPU, sin API ni modelos generativos). JSON incluye top-10 para cuatro variantes y métodos, IC y solapamientos. El protocolo se congeló en el commit previo, SHA256 bc128054dcd244c2ca7309c5d6844339cf7ae25f4049116d04550af7bcb40a39. Resultado SHA256 dc2166e3fd30c824a920e581898739adf02d117b34534a7ce33ac53cda0e7994. Dependencias numpy/scipy (heredadas de T25); no servicios externos. Falta el examen científico y la decisión editorial de JC. Ver definición general de Done de T27; no se refina el modelo por el resultado negativo.
