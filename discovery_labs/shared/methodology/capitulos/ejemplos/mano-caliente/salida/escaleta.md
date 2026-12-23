---
episodio: mano-caliente
revision: 1
idioma: es-MX
formato: datos
duracion_objetivo: 10
velocidad: 2.5
pregunta: ¿La mano caliente en el básquetbol es una ilusión o un error al medirla?
tesis: Al corregir el sesgo, Miller y Sanjurjo encuentran evidencia significativa de rachas en los mismos tiros de 1985.
promesa: Mostrar cómo un método para buscar rachas puede esconderlas, sin afirmar cuánto dura ni cuánto vale una racha en partido.
---

<!-- Escaleta generada por la skill capitulos 0.2.0. Borrador privado. No abre la Fase 2 ni autoriza guion, grabación o publicación. La locución, el gancho y la acción final (> cta:) los escribe la skill guion. -->

## [apertura] Thomas Gilovich, Robert Vallone, Amos Tversky
> visual: Foto o dibujo de un tiro en la cancha de Cornell, rotulado
> abre: p1

(Historia que queda sin resolver. En 1985 Thomas Gilovich, Robert Vallone y Amos Tversky preguntaron a aficionados si un tirador que acaba de anotar tiene más probabilidad de anotar, y pusieron a 26 jugadores de Cornell a tirar 100 veces cada uno. Decisión: Llamar ilusión a la mano caliente o no, con la creencia de aficionados y jugadores de un lado y las tablas de tiros del otro.)

## [revelacion] ¿Anota más un jugador justo después de tres aciertos seguidos?
> visual: Dos barras: .49 y .45
> capitulo: Q-RACHA
> observar: 8
> pausa: 2
> claims: c1
> frase: Tras tres aciertos anotaron .49 y tras tres fallos .45: 4 puntos de diferencia que la prueba de 1985 no distinguió del azar.

(Capítulo 1, 105 s. Resultado: Tras tres aciertos anotaron .49 y tras tres fallos .45: 4 puntos de diferencia que la prueba de 1985 no distinguió del azar. Límite: 26 jugadores de un equipo universitario, 100 tiros cada uno, sin defensa; no dice nada de partidos.)

## [cifra] Si nadie tuviera racha, ¿qué diferencia esperaría ver ese mismo método?
> visual: Tabla de los ocho resultados de tres volados, generada por el script
> capitulo: Q-METODO
> observar: 8
> pausa: 2
> claims: c2
> valor: 0.46

(Capítulo 2, 130 s. Pero: La diferencia salió positiva y aun así se llamó azar; Miller y Sanjurjo revisan qué espera el método cuando no hay racha. Resultado: Con 100 tiros al 50 % y sin racha, el método espera 8 puntos menos tras tres aciertos que tras tres fallos, no cero. Límite: Es un tirador ideal al 50 % y rachas de tres; con otra probabilidad o largo cambia el tamaño del sesgo.)

## [explicacion] Si el método espera 8 puntos menos, ¿qué significan los 4 puntos más de Cornell?
> visual: Escala con −8 esperado y +4 observado
> capitulo: Q-CORREGIDO
> observar: 8
> pausa: 2
> claims: c3

(Capítulo 3, 100 s. Por eso: Si el punto de comparación no es cero sino −8, los +4 de Cornell hay que leerlos contra −8. Resultado: Al corregir el sesgo, Miller y Sanjurjo encuentran evidencia significativa de rachas en los mismos tiros de 1985. Límite: Leí su conclusión, no su tabla corregida; el tamaño exacto del efecto no está verificado aquí.)

## [revelacion] ¿Y en partidos de verdad, con defensa?
> visual: pendiente
> capitulo: Q-PARTIDO
> pausa: 2
> claims: c4
> frase: En los 76ers de 1980–81 el porcentaje bajaba tras aciertos seguidos, pero estudios posteriores lo atribuyen a más defensa y tiros más difíciles.

(Capítulo 4, 85 s. Pero: El experimento no tenía defensa. Miller y Sanjurjo citan estudios de partido donde la baja tras aciertos desaparece al controlar defensa y lugar del tiro (paráfrasis, no cita textual). Resultado: En los 76ers de 1980–81 el porcentaje bajaba tras aciertos seguidos, pero estudios posteriores lo atribuyen a más defensa y tiros más difíciles. Límite: Resumen de Miller y Sanjurjo sobre otros trabajos; no leí esos estudios ni sus cifras.)

## [explicacion] ¿Aparece la racha donde nadie defiende y todos tiran igual?
> visual: pendiente
> capitulo: Q-CONCURSO
> pausa: 2
> claims: c5

(Capítulo 5, 70 s. Por eso: Si en partido la defensa tapa la racha, hay que buscarla donde no hay defensa. Resultado: En el concurso de triples de la NBA de 1986 a 2020, Miller y Sanjurjo reportan evidencia considerable de rachas. Límite: Fuente secundaria; falta leer el artículo de 2021 antes de usar una cifra.)

## [cierre] ¿La mano caliente en el básquetbol es una ilusión o un error al medirla?
> visual: La imagen de la apertura
> paga: p1

(Volver a Thomas Gilovich, Robert Vallone, Amos Tversky y resolver su historia. Al corregir el sesgo, Miller y Sanjurjo encuentran evidencia significativa de rachas en los mismos tiros de 1985. Límite: Leí su conclusión, no su tabla corregida; el tamaño exacto del efecto no está verificado aquí. Después: Fuente secundaria; falta leer el artículo de 2021 antes de usar una cifra.)

## Mapa de capítulos
> fuente: mano-caliente:arquitectura · capitulos 0.2.0 · no lo edites a mano: vuelve a armarlo
- Q-RACHA: ¿Anota más un jugador justo después de tres aciertos seguidos? | resultado: R-CORNELL | estado: comprobado | signo: nulo | cifras: 0.49 | depende: — | editorial: — | observar: 8 | voz: 95 | pausa: 2
- Q-METODO: Si nadie tuviera racha, ¿qué diferencia esperaría ver ese mismo método? | resultado: R-SESGO | estado: comprobado | signo: positivo | cifras: 0.46; 5/12 | depende: Q-RACHA | editorial: — | observar: 8 | voz: 120 | pausa: 2
- Q-CORREGIDO: Si el método espera 8 puntos menos, ¿qué significan los 4 puntos más de Cornell? | resultado: R-REANALISIS | estado: provisional | signo: positivo | cifras: +4 | depende: Q-METODO | editorial: — | observar: 8 | voz: 90 | pausa: 2
- Q-PARTIDO: ¿Y en partidos de verdad, con defensa? | resultado: R-76ERS | estado: provisional | signo: mixto | cifras: — | depende: — | editorial: Q-CORREGIDO | observar: 0 | voz: 83 | pausa: 2
- Q-CONCURSO: ¿Aparece la racha donde nadie defiende y todos tiran igual? | resultado: R-TRIPLES | estado: provisional | signo: positivo | cifras: — | depende: Q-PARTIDO | editorial: — | observar: 0 | voz: 68 | pausa: 2

## Afirmaciones
- c1: Tras tres aciertos anotaron .49 y tras tres fallos .45: 4 puntos de diferencia que la prueba de 1985 no distinguió del azar. | fuente: MS2018-arxiv | estado: borrador | limites: 26 jugadores de un equipo universitario, 100 tiros cada uno, sin defensa; no dice nada de partidos.
- c2: Con 100 tiros al 50 % y sin racha, el método espera 8 puntos menos tras tres aciertos que tras tres fallos, no cero. | fuente: SIM | estado: borrador | limites: Es un tirador ideal al 50 % y rachas de tres; con otra probabilidad o largo cambia el tamaño del sesgo.
- c3: Al corregir el sesgo, Miller y Sanjurjo encuentran evidencia significativa de rachas en los mismos tiros de 1985. | fuente: MS2018-arxiv | estado: borrador | limites: Leí su conclusión, no su tabla corregida; el tamaño exacto del efecto no está verificado aquí.
- c4: En los 76ers de 1980–81 el porcentaje bajaba tras aciertos seguidos, pero estudios posteriores lo atribuyen a más defensa y tiros más difíciles. | fuente: MS2018-arxiv | estado: borrador | limites: Resumen de Miller y Sanjurjo sobre otros trabajos; no leí esos estudios ni sus cifras.
- c5: En el concurso de triples de la NBA de 1986 a 2020, Miller y Sanjurjo reportan evidencia considerable de rachas. | fuente: WIKI | estado: borrador | limites: Fuente secundaria; falta leer el artículo de 2021 antes de usar una cifra.
