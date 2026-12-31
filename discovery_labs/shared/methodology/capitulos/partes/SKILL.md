---
name: partes
description: Agrupar en partes los capítulos que ya armó `capitulos`, escribir qué queda pendiente en cada corte y preparar dos versiones iguales que solo difieren en si el corte se anuncia. Sirve para probar si decir «Parte dos» ayuda, sin mezclarlo con otro cambio.
version: 0.1.0
---

# Partes (experimental)

**Propósito.** Un video de 12 minutos puede necesitar tres o cuatro momentos donde el público respire. Esta habilidad decide dónde se corta, qué pregunta queda en el aire y qué cambia después. Luego prepara dos lecturas, una con el anuncio y otra sin él.

No es otro motor. Los capítulos, su orden, su duración y su evidencia vienen de [`capitulos`](../SKILL.md) y se calculan con su código.

**Usar** después de `capitulos` y antes de escribir el guion, cuando JC o el coordinador pida dividir un video en partes o probar si conviene anunciarlas. Se invoca leyendo este archivo.

**No usar** si hay menos de tres capítulos, si `capitulos` devuelve `blocked`, para cambiar el orden o la evidencia, ni para añadir rótulos a un guion terminado. Eso último es otro tratamiento y otra prueba.

## Entradas

| Campo de `plan.json` | Qué es |
|---|---|
| `fuente` | Rutas de la entrada de `capitulos`, la alternativa elegida y, si existe, el presupuesto de tiempo |
| `partes[]` | Título, capítulos, enlace (`pregunta`, `promesa`, `afirmacion`), relación del título con lo pendiente (`responde`, `desplaza`, `complica`) y primer cambio visible |
| `relato` | Por bloque: qué se ve, con qué frase entra, qué cuenta y qué deja pendiente |
| `reservado[]` | Palabras que no pueden salir antes de su capítulo |
| `conceptos[]` | Término técnico y las palabras que lo explican antes |
| `cierre` | Frase que retoma la apertura y si su pregunta se `contesta`, `cambia` o `deja_abierta` |
| `ejemplos[]` | ID, clase de fuente, bloque donde se usó y cómo. No mezclar palabras de JC, guiones generados y corpus externo |
| `por_comprobar[]` | Lo que falta confirmar antes de grabar. Aparece al final de las dos lecturas |

## Pasos

1. Correr `capitulos` y leer su arquitectura. Si está bloqueada, parar.
2. Elegir los cortes donde cambia la pregunta, no cada cierto número de segundos.
3. Escribir primero la última frase de un bloque y la primera del siguiente. Leerlas juntas, sin rótulo. Si no se entienden, cambiar el texto y no el título.
4. Poner el título al final. No repite la pregunta y no adelanta lo reservado.
5. `validar`, corregir, `construir` y `comprobar`.
6. Dar a cada lector **una sola** versión con la [hoja de lectura](HOJA_LECTURA.md). Abrir `clave.json` cuando terminen todas las lecturas.

```bash
cd discovery_labs/shared/methodology
node capitulos/partes/index.cjs validar   capitulos/partes/ejemplos/ross/plan.json
node capitulos/partes/index.cjs construir capitulos/partes/ejemplos/ross/plan.json --salida /tmp/partes
node capitulos/partes/index.cjs comprobar capitulos/partes/ejemplos/ross/plan.json /tmp/partes
node capitulos/partes/test.cjs
```

Requiere Node 20 o posterior. Probado con Node 22.24 en Linux. Sin paquetes, red, modelos ni costo.

## Salidas

- `lectura/XXXX.md`: lo que lee una persona. El código no dice qué versión es.
- `tecnica/XXXX.md`: la escaleta de `capitulos` en el formato de la skill `guion`, con los mismos cortes.
- `TRANSICIONES.md`: cada paso de un bloque al siguiente, sin rótulos.
- `arquitectura.json`: la que entregó `capitulos`, para `guion.py mapa`.
- `registro.json`: orden planeado y aplicado, y la huella de lo que cada paso leyó y entregó.
- `clave.json`: qué código corresponde a cada versión.

## Qué bloquea

Las reglas salen de comparar once episodios de Futuro en Construcción ([`docs/editorial/fec`](https://github.com/jcval94/ytb_history/tree/8e58352bb7cbbdf4fc9c52e96b0621fa153c46d3/docs/editorial/fec)). Son hipótesis de trabajo, no pruebas de que retengan público.

| Regla | Falla si |
|---|---|
| R1 | Un corte no deja nada pendiente |
| R2 | El título repite la pregunta que acaba de quedar abierta |
| R3 | No se dice qué cambia después del corte |
| R4 | Hay menos de tres partes o más de cinco y la final |
| R5 | El relato o un título adelanta algo reservado |
| R6 | El cierre no retoma la apertura o no dice qué pasa con su pregunta |
| R7 | El concepto se nombra antes de explicarse |
| Evidencia | Aparece una cifra que no está en el capítulo o un resultado provisional sin decirlo |
| Tiempo | El anuncio no cabe en los segundos que ocupa |

Con un error no se entrega ningún archivo. Con menos de tres capítulos responde que dividir no aporta (`aplica: false`).

La única diferencia permitida es el anuncio. Donde una versión lo dice, la otra deja los mismos segundos de imagen sin voz.

## Límites y permisos

- La columna «Une» busca palabras parecidas entre dos frases. Detecta saltos, no comprensión.
- Que un título complique o responda lo pendiente lo decide quien escribe. El código solo detecta que no lo copie.
- El control `orden` de `guion` permite mover un título detrás de su capítulo. Aquí lo impide `construir`, que siempre lo pone antes.
- Copia las aprobaciones del episodio tal como están y deja la Fase 2 cerrada. No autoriza guion final, voz, imágenes ni publicación.
- No guarda frases del corpus externo. Solo sus reglas de estructura y sus ID.
- Estado: `draft`. Falta un revisor distinto del autor y una prueba con lectores. Para promoverla faltan también más familias de casos, según [SKILL_STANDARD](../../SKILL_STANDARD.md).

Para pasar de TRANSICIONES.md a locución sigue [hilo](../../../../packages/guion/skill/references/hilo.md).
Una coincidencia de palabras no explica la necesidad del capítulo. Conserva cada oración literal en el plan
privado y muestra al lector únicamente la variante oral. Mantén la clave y el anuncio como en el ensayo original.
