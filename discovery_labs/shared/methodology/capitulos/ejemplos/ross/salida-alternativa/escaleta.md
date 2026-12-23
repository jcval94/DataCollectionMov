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

## [revelacion] ¿Evitaba Bob Ross repetir lo que pintó en el episodio anterior?
> visual: Traducir qué se probó y qué sería memoria
> capitulo: Q-BR14
> observar: 8
> pausa: 2
> claims: c1
> frase: En 12 combinaciones de prueba y población, ninguna de las cuatro repeticiones mostró evidencia ajustada de que las evitara.

(Capítulo 1, 110 s. Resultado: En 12 combinaciones de prueba y población, ninguna de las cuatro repeticiones mostró evidencia ajustada de que las evitara. Límite: No prueba ausencia de memoria ni resuelve el orden de grabación.)

## [cifra] ¿Qué combinaciones de paisajes sorprenden más de lo que sugieren las frecuencias?
> visual: Dos barras: observado y esperado
> capitulo: Q-BR07
> observar: 8
> pausa: 2
> claims: c2
> valor: 3

(Capítulo 2, 150 s. Pero: Sin señal de memoria entre episodios, el trabajo pasó a buscar qué motivos van juntos. Resultado: Lago y río aparecen juntos en 3 episodios cuando se esperaban 37.53, y los tres llevan cascada. Límite: Posible frontera de anotación, no imposibilidad ni regla de composición.)

## [revelacion] ¿Sabe la tabla quién pintó cada cuadro?
> visual: Las dos fuentes lado a lado: crédito APT y fila del CSV
> capitulo: Q-CREDITOS
> observar: 8
> pausa: 2
> claims: c3
> frase: La guía de la televisión pública atribuye Mountain Lake Falls a Steve Ross; la tabla lo cuenta como episodio sin invitado.

(Capítulo 3, 135 s. Por eso: Al revisar los tres casos de lago y río apareció la pregunta de quién pintó uno de ellos. Resultado: La guía de la televisión pública atribuye Mountain Lake Falls a Steve Ross; la tabla lo cuenta como episodio sin invitado. Límite: Corrige un episodio; no es una auditoría de toda la autoría.)

## [explicacion] ¿Pintaba lo mismo en las primeras temporadas que en las últimas?
> visual: Barras de nubes por era; la visual de este corte requiere comprobación (E2)
> capitulo: Q-ERAS
> observar: 8
> pausa: 2
> claims: c4

(Capítulo 4, 130 s. Por eso: Con un cuadro mal acreditado había que comprobar si el cambio por eras seguía en pie sin él. Resultado: Las nubes bajan de 64 de 119 episodios (53.8 %) en las temporadas 1 a 10 a 38 de 137 (27.7 %) en las 21 a 31, y sin Mountain Lake Falls quedan 37 de 136. Límite: Describe el catálogo por era; no prueba una evolución artística ni un quiebre.)

## [seccion] ¿Podríamos anticipar la temporada 31 usando solo las anteriores?
> visual: Recuentos predichos frente a observados de la temporada 31
> capitulo: Q-T31
> pausa: 2

(Capítulo 5, 90 s. Por eso: Si el repertorio cambia por era, repetir la última temporada y usar el promedio histórico dan predicciones distintas: justo las dos referencias de la prueba. Resultado sin ejecutar. Límite: Incluso un acierto en frecuencias deja abiertas muchas composiciones.)

## [cierre] ¿Podemos confiar en este archivo para imaginar una temporada más?
> visual: La imagen de la apertura
> paga: p1

(Volver a Bob Ross, Annette Kowalski y resolver su historia. Si la prueba sale bien: Trece lienzos para una temporada 32, cada uno con su incertidumbre. Si no: Hacer visible el límite y ofrecer una selección curatorial: tres decisiones y el conjunto. Límite: Incluso un acierto en frecuencias deja abiertas muchas composiciones.)

## Mapa de capítulos
> fuente: bob-ross:arquitectura · capitulos 0.2.0 · no lo edites a mano: vuelve a armarlo
- Q-BR14: ¿Evitaba Bob Ross repetir lo que pintó en el episodio anterior? | resultado: R-SEQ | estado: comprobado | signo: nulo | cifras: — | depende: — | editorial: — | observar: 8 | voz: 100 | pausa: 2
- Q-BR07: ¿Qué combinaciones de paisajes sorprenden más de lo que sugieren las frecuencias? | resultado: R-LAGO | estado: comprobado | signo: positivo | cifras: 3 | depende: Q-BR14 | editorial: — | observar: 8 | voz: 140 | pausa: 2
- Q-CREDITOS: ¿Sabe la tabla quién pintó cada cuadro? | resultado: R-STE | estado: comprobado | signo: negativo | cifras: — | depende: Q-BR07 | editorial: — | observar: 8 | voz: 125 | pausa: 2
- Q-ERAS: ¿Pintaba lo mismo en las primeras temporadas que en las últimas? | resultado: R-REE | estado: comprobado | signo: positivo | cifras: 64; 38; 37 | depende: Q-CREDITOS | editorial: — | observar: 8 | voz: 120 | pausa: 2
- Q-T31: ¿Podríamos anticipar la temporada 31 usando solo las anteriores? | resultado: R-T31 | estado: pendiente | signo: pendiente | cifras: — | depende: Q-CREDITOS, Q-ERAS | editorial: — | observar: 0 | voz: 88 | pausa: 2

## Afirmaciones
- c1: En 12 combinaciones de prueba y población, ninguna de las cuatro repeticiones mostró evidencia ajustada de que las evitara. | fuente: research/QUESTION_CLOSURE_AUDIT.md | estado: borrador | limites: No prueba ausencia de memoria ni resuelve el orden de grabación.
- c2: Lago y río aparecen juntos en 3 episodios cuando se esperaban 37.53, y los tres llevan cascada. | fuente: research/experiments/br07/README.md | estado: borrador | limites: Posible frontera de anotación, no imposibilidad ni regla de composición.
- c3: La guía de la televisión pública atribuye Mountain Lake Falls a Steve Ross; la tabla lo cuenta como episodio sin invitado. | fuente: research/PRIORITY_CLOSURE_2026-12-05.md | estado: borrador | limites: Corrige un episodio; no es una auditoría de toda la autoría.
- c4: Las nubes bajan de 64 de 119 episodios (53.8 %) en las temporadas 1 a 10 a 38 de 137 (27.7 %) en las 21 a 31, y sin Mountain Lake Falls quedan 37 de 136. | fuente: research/experiments/br03/README.md | estado: borrador | limites: Describe el catálogo por era; no prueba una evolución artística ni un quiebre.
