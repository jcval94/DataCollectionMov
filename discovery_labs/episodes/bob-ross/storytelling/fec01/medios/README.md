# Hacia donde miraba Bob Ross · mapa de medios

¿A dónde miraba Bob mientras pintaba? La apertura guarda la respuesta hasta la cuarta parte. El testimonio sobre el cuadro de guía ayuda a contar la historia, pero todavía faltan los planos y minutos exactos de Ross y Hankins. En la apertura, la mirada sale del encuadre. R14 queda reservado para la revelación.

[Mapa de 19 escenas y 61 momentos](mapa.json) · [guion de revisión 2](../guion.md) · [ensayo](../ensayo/RESUMEN.txt) · [receta](../RECETA.md).

## Cómo leerlo

Cada escena incluye la intención, la alternativa propia y las referencias candidatas. Cada momento indica una frase literal única dentro de su escena, el segundo estimado de entrada, qué debe verse y qué referencias consultar. Una lista vacía indica una propuesta propia o basada en datos del episodio. Las fuentes textuales sirven para contrastar el relato. Ningún permiso ni minuto de archivo se da por confirmado. Las tres escenas que dependen del gesto son s1, otro y hankins. Si no se verifica, revisar la voz con JC y usar el esquema rotulado o a JC a cámara.

| Momento | Segundo del guion | Qué se ve |
|---|---:|---|
| Mirada lateral | 12,0 | La línea sale del cuadro. Sin segundo lienzo. |
| Memoria contra catálogo | 186,0 / 188,8 / 211,2 | Campfire, Morning Walk y Winter Cabin cuando se mencionan. Comprobar personas y chimenea antes de señalar detalles. |
| Pregunta de emisión | 350,2 | Dos fichas anónimas. Si no hay imágenes autorizadas, ajustar la locución. |
| Silencio propuesto | 357,0–365,0 | Cuenta de ocho segundos sin respuesta. |
| Respuesta | 365,0 | A, Quiet Stream (S01E05), precede a B, Tranquil Wooded Stream (S26E09). Mostrar que elegimos la pareja a propósito. |
| Revelación | 603,4 | Segundo caballete ilustrado, separado del archivo. |

Las fichas coinciden en las 67 etiquetas, cinco positivas. Se eligieron para explicar la pérdida de información. Su pertenencia a la prueba del modelo no está demostrada.

## Dos relojes y un ajuste pendiente

El guion dura 811,2 s estimados a 2,5 palabras por segundo. Cada entrada toma el inicio de la escena más las palabras que preceden a la frase divididas entre la velocidad. El ensayo de #120 añade 3,94 s de apertura y una pantalla final. Sus efectos y los tiempos del guion usan relojes distintos.

En moneda el ensayo acumula observación y pausa al final. Proponemos trasladar ocho segundos después de la pregunta y conservar dos al final. El siguiente capítulo sigue en 399,8 s. La gráfica del 50,24 % pasaría de 367,74 a 375,74 s en el reloj de montaje. Mover también el impacto asociado al editar. El plan original sigue intacto. Recalcular con palabras de la toma definitiva antes de editar. El MP3 de borrador 1 pertenece a otra revisión y no sirve de reloj para esta entrega.

## Comprobar desde la raíz

Usar el árbol de integración de #117 sobre main con #118 y #120. Python 3.12, biblioteca estándar, sin red. La rama histórica aislada puede tener entradas antiguas. Para probar antes de integrar, superponer únicamente esta carpeta sobre main.

```sh
D=discovery_labs/episodes/bob-ross/storytelling/fec01/medios
python "$D/verificar.py"
python "$D/test_verificar.py" -v
```

El verificador compara huellas Git del guion, contrato y plan con finales LF, comprueba orden, anclas, vínculos, tiempos, alternativas, pareja del CSV y restricciones de uso. Hay 14 casos negativos. El mapa es una selección editorial manual. Para actualizarlo, repetir la receta del episodio, revisar cada ancla y alternativa, recalcular entradas, actualizar las huellas con git hash-object y repetir ambas pruebas. Conservar la versión anterior en Git.

Las referencias R proceden del [ensayo multifuente](https://github.com/jcval94/AI-News-Daily/tree/ccdf99992b37d5e9adec5cc370a6e3302b62d406/experiments/media_retrieval_stress/ross_reference_20261223). Las X amplían el catálogo. La comprobación local valida la estructura de los enlaces. Disponibilidad, contenido del fotograma, derechos de imagen y audio, y aprobación de JC siguen pendientes. No se descargaron ni generaron medios.
