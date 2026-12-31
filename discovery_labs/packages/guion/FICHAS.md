# Escribir un guion con un modelo sencillo

JC quiere que la calidad de [Bob Ross](../../episodes/bob-ross/storytelling/fec01/RECETA.md) se pueda repetir con modelos menos capaces. Aquí el trabajo se parte en dos: **decidir** y **escribir**.

| | Quién | Qué entrega |
|---|---|---|
| Decidir | JC, o un modelo avanzado con su visto bueno | `plan.json`: el hilo, las escenas, qué dato va en cada una y qué no se debe revelar |
| Escribir | Un modelo sencillo | Un archivo de texto por escena |
| Comprobar | `fichas.py`, sin modelos ni red | La siguiente ficha o la corrección exacta |

## Si te toca escribir

Repite este comando hasta que diga «Todas las escenas pasan»:

```bash
python discovery_labs/packages/guion/fichas.py siguiente PLAN.json CARPETA
```

1. Si sale una ficha, escribe la escena en el archivo que indica. Solo lo que se dice en voz alta.
2. Si salen correcciones, cambia únicamente eso.
3. Si dice **ALTO**, detente y pide ayuda. No cambies el plan ni las reglas para que pase.

No abras otras fichas, otros guiones ni la carpeta `referencia/`. Al terminar:

```bash
python discovery_labs/packages/guion/fichas.py unir PLAN.json CARPETA -o guion.md
```

## Si te toca decidir

Copia [el plan de ejemplo](ejemplos/mano-caliente/plan.json) y cambia su contenido. Por escena: `haz` (qué pasa, en pocas frases), `hechos` (cada uno con su afirmación, quién lo dice y qué cuidado tener), `palabras`, `movimiento`, `deja` (qué queda pendiente), `no_digas` (lo que arruinaría una sorpresa) y `debe_decir`. Los [movimientos](ejemplos/movimientos.json) enseñan un fragmento de Bob Ross y por qué funciona.

`validar` no deja empezar si falta una fuente, si una escena llega a un rótulo sin nada pendiente o si una ficha revela lo que ella misma prohíbe. El hilo no lo puede comprobar: esa es la parte difícil.

## Qué detecta la revisión por escena

Largo, cantidades y nombres que no están en la ficha, revelaciones adelantadas, frases obligatorias, final sin pendiente, frases copiadas del ejemplo y las reglas de voz de `guion.py`.

**No detecta** un hecho inventado sin cifra ni nombre. En la primera pasada de la referencia, la herramienta dejó pasar que Auerbach «nunca leyó» el estudio, y ninguna fuente lo dice. Tampoco dice si el texto engancha. Hace falta que lo lea una persona.

## Primera prueba

«La mano caliente» es el primer tema que no es Bob Ross. El plan y la [referencia](ejemplos/mano-caliente/referencia) los escribió Claude Opus 5.6 el 25 de diciembre de 2026: 10.5 minutos y GO. JC no los ha revisado.

La [primera prueba](ejemplos/mano-caliente/PRUEBA.md) ya se corrió: un modelo sencillo escribió el mismo plan sin ver la referencia. Falta que JC compare los dos sin saber cuál es cuál. **Pasa si el sencillo queda a medio punto o menos.** Hasta entonces no se sabe si las fichas bastan.

## Plan nuevo de investigación

Añade `"hilo": 1` en encabezado y copia la estructura de [este ejemplo sintético](ejemplos/youtube/hilo.json)
como objeto `hilo` en la raíz de tu plan. Adapta todos los IDs y cláusulas al episodio según [la guía](skill/references/hilo.md).
`validar` comprueba el plan contra escenas y afirmaciones. `siguiente` da a cada redactor solo su arranque,
pendiente, puente entrante o última frase según corresponda. Revisa que no_digas tampoco aparezca
en esas instrucciones. Al unir se contrasta la voz con los extremos declarados. Para una abierta se paga
la explicación de lo que no podemos saber. Los planes previos sin declaración siguen siendo válidos.
