---
episodio: bob-ross
revision: 1
idioma: es-MX
formato: datos
duracion_objetivo: 12
velocidad: 2.5
pregunta: ¿Podemos confiar en este archivo para imaginar una temporada más?
tesis: Se decide con el resultado pendiente; ver las dos ramas del cierre.
promesa: Mostrar qué ve y qué no ve la tabla de 403 episodios antes de usarla para imaginar trece cuadros, sin prometer que acierta.
---

<!-- Escaleta generada por la skill capitulos 0.2.0. Borrador privado. No abre la Fase 2 ni autoriza guion, grabación o publicación. La locución, el gancho y la acción final (> cta:) los escribe la skill guion. -->

## [apertura] Bob Ross, Annette Kowalski
> visual: Fotogramas de las dos escenas: minuto y permiso pendientes (T23)
> abre: p1

(Historia que queda sin resolver. Un vaquero descansa junto a una fogata en Campfire (temporada 3). Años después, en Morning Walk (temporada 17), dos personas caminan entre los árboles; Annette Kowalski recuerda las dos escenas en la entrevista de FiveThirtyEight de 2014. Decisión: Quien llenó la tabla tuvo que decidir, cuadro por cuadro, si había una persona: marcó al vaquero y no a los caminantes.)

## [revelacion] ¿Cuántas personas hay en los cuadros de Bob Ross según la tabla?
> visual: Tabla con las fichas de Campfire y Morning Walk
> capitulo: Q-FOGATA
> observar: 8
> pausa: 2
> claims: c1
> frase: La tabla marca persona en 1 de 403 fichas, Campfire; Morning Walk tiene 0 aunque dos fuentes describen a dos caminantes.

(Capítulo 1, 150 s. Resultado: La tabla marca persona en 1 de 403 fichas, Campfire; Morning Walk tiene 0 aunque dos fuentes describen a dos caminantes. Límite: Una etiqueta no es un censo: falta el minuto exacto y el permiso de cada reproducción.)

## [revelacion] ¿Sabe la tabla quién pintó cada cuadro?
> visual: Las dos fuentes lado a lado: crédito APT y fila del CSV
> capitulo: Q-CREDITOS
> observar: 8
> pausa: 2
> claims: c2
> frase: La guía de la televisión pública atribuye Mountain Lake Falls a Steve Ross; la tabla lo cuenta como episodio sin invitado.

(Capítulo 2, 150 s. Pero: Si la tabla no ve a dos caminantes, tampoco es una auditoría de autores: la revisión de personas desemboca en la excepción de autoría. Resultado: La guía de la televisión pública atribuye Mountain Lake Falls a Steve Ross; la tabla lo cuenta como episodio sin invitado. Límite: Corrige un episodio; no es una auditoría de toda la autoría.)

## [cifra] ¿Pintaba lo mismo en las primeras temporadas que en las últimas?
> visual: Barras de nubes por era; la visual de este corte requiere comprobación (E2)
> capitulo: Q-ERAS
> observar: 8
> pausa: 2
> claims: c3
> valor: 64

(Capítulo 3, 150 s. Por eso: Con un cuadro mal acreditado había que comprobar si el cambio por eras seguía en pie sin él. Resultado: Las nubes bajan de 64 de 119 episodios (53.8 %) en las temporadas 1 a 10 a 38 de 137 (27.7 %) en las 21 a 31, y sin Mountain Lake Falls quedan 37 de 136. Límite: Describe el catálogo por era; no prueba una evolución artística ni un quiebre.)

## [seccion] ¿Podríamos anticipar la temporada 31 usando solo las anteriores?
> visual: Recuentos predichos frente a observados de la temporada 31
> capitulo: Q-T31
> pausa: 2

(Capítulo 4, 150 s. Por eso: Si el repertorio cambia por era, repetir la última temporada y usar el promedio histórico dan predicciones distintas: justo las dos referencias de la prueba. Resultado sin ejecutar. Límite: Incluso un acierto en frecuencias deja abiertas muchas composiciones.)

## [cierre] ¿Podemos confiar en este archivo para imaginar una temporada más?
> visual: La imagen de la apertura
> paga: p1

(Volver a Bob Ross, Annette Kowalski y resolver su historia. Si la prueba sale bien: Trece lienzos para una temporada 32, cada uno con su incertidumbre. Si no: Hacer visible el límite y ofrecer una selección curatorial: tres decisiones y el conjunto. Límite: Incluso un acierto en frecuencias deja abiertas muchas composiciones.)

## Mapa de capítulos
> fuente: bob-ross:arquitectura · capitulos 0.2.0 · no lo edites a mano: vuelve a armarlo
- Q-FOGATA: ¿Cuántas personas hay en los cuadros de Bob Ross según la tabla? | resultado: R-FOGATA | estado: comprobado | signo: negativo | cifras: 1 | depende: — | editorial: — | observar: 8 | voz: 140 | pausa: 2
- Q-CREDITOS: ¿Sabe la tabla quién pintó cada cuadro? | resultado: R-STE | estado: comprobado | signo: negativo | cifras: — | depende: Q-FOGATA | editorial: — | observar: 8 | voz: 140 | pausa: 2
- Q-ERAS: ¿Pintaba lo mismo en las primeras temporadas que en las últimas? | resultado: R-REE | estado: comprobado | signo: positivo | cifras: 64; 38; 37 | depende: Q-CREDITOS | editorial: — | observar: 8 | voz: 140 | pausa: 2
- Q-T31: ¿Podríamos anticipar la temporada 31 usando solo las anteriores? | resultado: R-T31 | estado: pendiente | signo: pendiente | cifras: — | depende: Q-CREDITOS, Q-ERAS | editorial: — | observar: 0 | voz: 148 | pausa: 2

## Afirmaciones
- c1: La tabla marca persona en 1 de 403 fichas, Campfire; Morning Walk tiene 0 aunque dos fuentes describen a dos caminantes. | fuente: storytelling/APRENDIZAJE_04_ALCANCE_ROSS.md | estado: borrador | limites: Una etiqueta no es un censo: falta el minuto exacto y el permiso de cada reproducción.
- c2: La guía de la televisión pública atribuye Mountain Lake Falls a Steve Ross; la tabla lo cuenta como episodio sin invitado. | fuente: research/PRIORITY_CLOSURE_2026-12-05.md | estado: borrador | limites: Corrige un episodio; no es una auditoría de toda la autoría.
- c3: Las nubes bajan de 64 de 119 episodios (53.8 %) en las temporadas 1 a 10 a 38 de 137 (27.7 %) en las 21 a 31, y sin Mountain Lake Falls quedan 37 de 136. | fuente: research/experiments/br03/README.md | estado: borrador | limites: Describe el catálogo por era; no prueba una evolución artística ni un quiebre.
