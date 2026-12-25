# De dónde salió «Hacia donde miraba Bob Ross» y cómo repetirlo

JC lo consideró un éxito el 24 de diciembre de 2026. Aquí está lo que entró, lo que salió y qué parte es mecánica. Los archivos exactos y sus huellas están en [cadena.json](cadena.json).

## Qué entró

| Corpus | Dónde vive | Para qué sirvió |
|---|---|---|
| **Datos**: 403 programas, 67 etiquetas | [`data/`](../../data/manifest.json) | Todas las cifras sobre cuadros |
| **Estilo**: 11 episodios de Futuro en Construcción; la guía cita cuatro | [ytb_history](https://github.com/jcval94/ytb_history/tree/main/docs/editorial/fec) | La forma, nunca las frases |
| **JC**: ejemplos, votos y notas | [`shared/editorial`](../../../../shared/editorial/README.md) | Qué contar y con qué voz |
| **Investigación**: resultados y bitácoras del episodio | [`research/`](../../research) | Hallazgos, límites y orden |
| **Web**: 11 páginas | Lista en `cadena.json` | Ross, Annette, Hankins y el estudio de 2010 |

No entró ningún video ni transcripción del programa de Ross. Por eso el gesto de mirar hacia un lado sigue sin comprobarse en pantalla.

## Los pasos, en el orden en que ocurrieron

| # | Paso | Tipo | Qué salió |
|---|---|---|---|
| 1 | JC pide el estilo | Persona | Encargo |
| 2 | Analizar cómo parte sus episodios el canal | Criterio | Reglas FEC-R1 a R7 |
| 3 | Elegir siete resultados y ordenarlos | Criterio | [C32](../c32/README.md) |
| 4 | **Encontrar el hilo** y buscarle fuentes | Criterio | [entrada.json](entrada.json) |
| 5 | Armar capítulos y dependencias | Mecánico | [arquitectura.json](salida/arquitectura.json) |
| 6 | Escribir las 19 escenas | Criterio | [guion.md](guion.md) |
| 7 | Revisar reglas y mapa | Mecánico | GO |
| 8 | Ensayar el montaje y corregir pausas | Mecánico | [ensayo/](ensayo/README.md) |
| 9 | Escribir la guía de estilo | Criterio | [futuro-en-construccion.md](../../../../packages/guion/skill/references/futuro-en-construccion.md) |
| 10 | Leerlo con voz sintética | Mecánico | [audio/](audio/README.md) |
| 11 | JC lo valora | Persona | Éxito, notas menores por llegar |

## Qué pudo hacerlo funcionar

Son hipótesis. Es un solo guion y no hubo versión de control.

- **El hilo salió de una reacción de JC, no de los datos.** De cinco borradores, la mirada de Hankins fue lo único que le hizo olvidar que evaluaba.
- **Los siete resultados ya estaban ordenados** antes de buscar el estilo. El estilo cambió la apertura, las preguntas y el final.
- **Los resultados negativos se quedaron.** «Con esta tabla, no pudimos» lleva a la respuesta.
- **Una imagen cambia de sentido cuatro veces:** gesto, cuadro escondido, lo que la tabla no ve y lo que hace JC al final.

## Para repetirlo con otro episodio

1. Copia la estructura de `cadena.json` y define los cinco corpus antes de escribir.
2. Un modelo sencillo puede hacer los pasos mecánicos. Los pasos 3, 4 y 6 necesitan a JC o a un modelo avanzado hasta que una prueba diga lo contrario.
3. Escribe cada afirmación con su fuente y **quién lo dice**. Ahí estuvo el error de la revisión 1.
4. Comprueba:

```bash
P=discovery_labs/packages/guion/cadena.py
C=discovery_labs/episodes/bob-ross/storytelling/fec01/cadena.json
python $P $C                 # nada cambió sin registrarse y toda fuente está en el corpus
python $P $C --rehacer       # repite los pasos mecánicos y compara; necesita Node
python $P $C --corpus jcval94/ytb_history=../ytb_history
python $P $C --sellar "Notas de JC"   # después de cambiar algo a propósito
```

## Revisión del 25 de diciembre

- **Se repite igual:** arquitectura y ensayo dan los mismos archivos. El verificador del corpus de estilo pasa: 11 episodios, 0 errores.
- **Cifras cotejadas** con la tabla y los informes: 403, 361, 337, una persona, un faro, 16 listas, 50.24 %, 5.05 %, 20 temporadas y 12, 5, 5 y 0.
- **Dos atribuciones corregidas.** El guion decía que Annette contó lo de los tres cuadros. En NPR lo dice la reportera. Tampoco consta a quién le dijo que había que embotellarlo.
- **El orden estaba mal contado.** La guía de estilo se escribió después del guion, con sus frases como ejemplo. Todavía no se ha probado con un episodio nuevo.

## Lo que falta

- Las notas de JC y una calificación de 0 a 10.
- No se guardaron borradores intermedios ni el pedido exacto que recibió el modelo. No se pueden reconstruir.
- Dos páginas de FiveThirtyEight y la nota de Northeastern se leyeron solo en extractos del buscador.
- «Kowalski» escrito en el lienzo viene de fuentes secundarias.
- El gesto de Ross y el de Hankins, con minuto y permiso.
- La revisión científica: las 16 afirmaciones siguen en borrador.
