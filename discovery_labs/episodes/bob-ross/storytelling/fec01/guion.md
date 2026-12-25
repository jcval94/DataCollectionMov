---
episodio: bob-ross
revision: 2
idioma: es-MX
formato: datos
estilo: partes
duracion_objetivo: 13
velocidad: 2.5
pregunta: Si tienes todo lo que una persona hizo, ¿puedes saber qué iba a hacer después?
promesa: Ver qué aprendió una tabla sobre Bob Ross, qué no podía ver y dónde estaba la respuesta.
---

# Hacia donde miraba Bob Ross

## [apertura] Un gesto de un segundo
> visual: Bob Ross pinta, levanta los ojos del lienzo, mira hacia un lado y vuelve a pintar. Se repite una vez, más lento. (Falta el minuto y el permiso; si no, un caballete dibujado.)
> abre: mirada
> abre: tabla
> motivo: hacia un lado
> claims: k7
> gancho: Hay un gesto de Bob Ross que casi nadie nota.
> observar: 5

Hay un gesto de Bob Ross que casi nadie nota.

Está pintando. Habla bajito. Le pone un amigo a un árbol para que no se quede solo. Y de pronto levanta los ojos del lienzo y mira hacia un lado. Es un segundo. Luego sigue, como si nada.

Guárdate ese gesto, porque vamos a regresar por él.

Bob Ross murió el 4 de julio de 1995. Había hecho treinta y una temporadas y estaba preparando la siguiente. Nunca la grabó.

Hoy damos por hecho que si alguien tiene todo lo que hiciste, puede saber lo que vas a hacer. Qué vas a comprar. Qué vas a ver esta noche. Pues de Bob Ross tenemos cuatrocientos tres programas, árbol por árbol, en una tabla.

¿Podemos saber qué iba a pintar?

Lo intentamos. Y terminamos descubriendo algo incómodo, y no sobre Bob.

Soy JC, maestro en ciencia de datos, y estos son los datos.

## [seccion] La señora contra la tabla
> id: parte1
> visual: Rótulo sobre un sillón vacío.
> titulo: Parte 1. La señora contra la tabla
> pausa: 5

Parte uno. La señora contra la tabla.

## [explicacion] Annette
> id: annette
> capitulo: Q-OFICIO
> visual: Un sillón. Un mapa con novecientas millas de carretera. Un salón de hotel con caballetes. Después, un lienzo en blanco que se vuelve paisaje.
> claims: c1, k1
> observar: 8
> pausa: 2

Annette Kowalski acababa de perder a su hijo mayor en un accidente. Pasaba los días en el sillón. Su esposo, que ya no sabía qué hacer, la inscribió en un curso de pintura a casi mil quinientos kilómetros de su casa.

Annette iba a conocer a un pintor famoso de la televisión. El famoso ya no daba clases. En su lugar había un señor de pelo esponjado al que nadie conocía. Había pasado veinte años en la Fuerza Aérea y había aprendido a pintar cuando lo mandaron a Alaska. Se llamaba Bob.

Fueron cinco días. Annette dice que ese hombre la sacó de la depresión. Y que ella dijo: hay que embotellar esto y venderlo.

No lo embotellaron. Lo pusieron en televisión. Un lienzo en blanco, media hora, y al final un paisaje. Cuatrocientas tres veces.

## [cifra] El amigo del árbol
> id: tabla
> capitulo: Q-PERSONAS
> depende: annette
> visual: Los paisajes se vuelven fichas y las fichas, filas de ceros y unos. Se enciende la columna árbol; luego, la del segundo árbol.
> claims: k2
> valor: 337
> motivo: el amigo del árbol
> grafico: barras | De los cuadros con árbol, ¿cuántos tienen más de uno?

| Cuadros | Total |
|---|---|
| Con más de un árbol | 337 |
| Con uno solo | 24 |

En 2014, el periodista Walt Hickey se puso a contar. Convirtió cada cuadro en una fila de ceros y unos. ¿Hay montaña? Uno. ¿Hay lago? Cero.

Y la tabla funciona. ¿Te acuerdas del amigo que le ponía al árbol? Está en los datos. De 361 cuadros con árbol, 337 tienen más de uno. Noventa y tres de cada cien. Apréndete ese número, porque va a volver.

Pero hay una columna que está casi vacía. La de las personas. En todos esos programas la tabla vio a una sola: un vaquero junto a una fogata.

## [revelacion] Empate
> id: empate
> capitulo: Q-PERSONAS
> depende: tabla
> visual: A la izquierda, la tabla. A la derecha, un teléfono. Un marcador: 1–0, luego 1–1. Las fichas de Campfire, Morning Walk y Winter Cabin aparecen cuando se nombran.
> claims: c2, k3
> frase: Cada una estaba ciega a algo distinto.
> observar: 8
> pausa: 2

Hickey le llamó por teléfono a Annette. Ella no tenía ninguna tabla. Tenía memoria.

Y Annette le dijo que se acordaba de dos cuadros con gente. El del vaquero, sí. Y otro donde dos personas caminan por el bosque.

En la tabla, ese paseo tiene un cero.

Uno a cero, gana la señora.

Pero Annette también le contó el gran secreto de Bob. Que nunca pintó una chimenea. Nunca. Porque una chimenea significa que adentro hay alguien. Y le advirtió: seguro mañana me hablas para decirme que encontraste una.

Hickey encontró una.

Empate.

La tabla no vio a dos personas. La memoria borró una chimenea. Cada una estaba ciega a algo distinto.

Nosotros le creímos a la tabla. Así que la pregunta se quedó ahí, dando vueltas: si no vio a dos personas caminando, ¿qué más no estaba viendo?

## [seccion] Un mapa sin reloj
> id: parte2
> depende: empate
> visual: Rótulo sobre una noche de mar.
> titulo: Parte 2. Un mapa sin reloj
> pausa: 5

Parte dos. Un mapa sin reloj.

## [revelacion] El faro
> id: faro
> capitulo: Q-RAREZA
> depende: empate
> visual: Todas las fichas apagadas. Se enciende la del vaquero, se apaga. Lejos, se enciende un faro. Solo fichas y dibujo propio.
> claims: c3
> frase: El vaquero es una visita. El faro es otro planeta.

Empezamos por lo fácil. El vaquero es la única persona de la tabla. Tenía que ser el cuadro más raro de todos.

Pues no. Hicimos dieciséis listas de los diez más raros, y el vaquero no aparece en ninguna.

El que se lleva dos de nuestras tres formas de medirlo es otro. Es de noche. Hay olas, un acantilado y un faro. Se llama Night Light, y en toda la tabla no hay otro faro.

¿Por qué él y no el vaquero? Porque alrededor del vaquero todo es lo de siempre: árboles, arbustos, un lago. El vaquero es una visita. El faro es otro planeta.

Ojo, esto es provisional. Si cambias la forma de medir, puede cambiar el ganador.

## [definicion] El universo de Bob
> id: mapa
> capitulo: Q-RAREZA
> depende: faro
> visual: Flechas de montaña, árbol y mar salen de un punto. Los cuadros se acomodan como una nube. La nube se queda quieta y son las flechas las que giran. Aparecen dos costados.
> claims: k4
> termino: PCA
> definicion: Girar los ejes hasta la dirección en que más se separan los datos.
> observar: 8
> pausa: 2

Entonces quisimos ver el mundo completo. Imagínate que cada cosa que pintaba es una dirección. Caminas hacia la montaña. Caminas hacia el árbol. Caminas hacia el mar. El problema es que son demasiadas direcciones y nadie puede dibujar eso.

Así que hicimos algo raro. En vez de acomodar los cuadros a nuestras direcciones, movimos las direcciones hasta acomodarlas a los cuadros.

Y apareció. De un lado, la costa. Del otro, el bosque, la nieve y la montaña. El universo de Bob Ross, visto desde arriba. Algunos le llaman PCA, pero eso será para otro momento.

Era un mapa precioso. Sabías dónde vivía cada cuadro. Lo que no sabías era cuándo.

## [cifra] La moneda
> id: moneda
> capitulo: Q-ORDEN
> depende: mapa
> visual: Dos fichas sin fecha y una cuenta de ocho segundos en silencio. Después, una moneda gira junto al 50.24 %.
> claims: c4
> valor: 50.24
> observar: 8
> pausa: 2
> grafico: barras | Pares de temporadas bien ordenados
| Quién | % |
|---|---|
| Una moneda | 50 |
| Nuestro modelo | 50.24 |
| La meta | 60 |

Haz la prueba conmigo. Son dos cuadros de Bob. ¿Cuál salió primero en televisión? Tienes ocho segundos.

Si no supiste, tranquilo. Escondimos temporadas completas y le pusimos la misma prueba a un modelo. Acertó cincuenta punto veinticuatro por ciento de las veces.

Una moneda acierta cincuenta.

Y no es que Bob fuera siempre igual. Si juntas temporadas enteras, sí se nota que va cambiando. Pero un cuadro solo no trae la fecha escrita.

Y ahí nos cayó el veinte. Si después de estudiar cientos de cuadros apenas podemos distinguir cuál salió primero, ¿cómo pretendemos adivinar cuál habría pintado después?

## [seccion] Trece cuadros que nadie pintó
> id: parte3
> depende: moneda
> visual: Rótulo sobre trece marcos vacíos.
> titulo: Parte 3. Trece cuadros que nadie pintó
> pausa: 5

Parte tres. Trece cuadros que nadie pintó.

## [cifra] La regla
> id: regla
> capitulo: Q-T26
> depende: moneda
> visual: Una cortina tapa la temporada 11, luego la 12, luego la 13. Una línea marcada con 10 %. Una barra sube y se detiene a la mitad.
> claims: c5
> valor: 5.05
> observar: 8
> pausa: 2
> grafico: barras | Mejora frente a repetir el promedio
| Qué | % |
|---|---|
| Lo que logramos | 5.05 |
| Lo que nos exigimos | 10 |

Dejamos los cuadros sueltos y nos fuimos por temporadas completas. Al modelo le enseñas de la uno a la diez, le tapas la once y le preguntas qué trae. Luego destapas la once y le tapas la doce. Así, veinte veces.

Antes de empezar pusimos una regla. Para creerle, tenía que ganarle por diez por ciento a algo muy tonto: repetir el promedio de siempre.

Ganó por cinco.

Y aquí podría hacerte trampa. Podría decirte que cinco es mejor que nada. Podría mover la regla tantito y este video tendría un final más bonito. Pero la regla la pusimos antes, justo para no poder hacer eso.

Así que no. Con esta tabla, no pudimos.

## [explicacion] Trece marcos
> id: trece
> capitulo: Q-TRECE
> depende: regla
> visual: Trece marcos con el letrero «imaginados, no son de Bob Ross». Caen fichas: doce árboles, cinco montañas, cinco lagos. La casilla de persona se queda en cero. Ninguna imagen imita un cuadro suyo.
> claims: c6, k5
> observar: 8
> pausa: 2

Lo que el modelo sí se aprendió fueron las costumbres. Le pedimos una temporada de trece cuadros y la llenó a su manera. En doce hay árboles. En cinco, montañas. En cinco, un lago. ¿Personas? Cero.

Con esas cuentas armamos trece cuadros imaginados. Es un ejercicio nuestro, y provisional. Bob no pintó ninguno.

Tienen todo lo de siempre. Y ese es justo el problema: son puro lo de siempre.

## [revelacion] Tú también tienes una tabla
> id: espejo
> capitulo: Q-TRECE
> depende: trece, tabla
> visual: Los ceros y unos siguen bajando, pero cambian las columnas: canción repetida, video terminado, compra a las dos de la mañana. Luego, un mapa de noche con puntos que siempre hacen el mismo camino. Al final, JC a cámara.
> claims: k8
> espectador: sí
> motivo: el amigo del árbol
> frase: Noventa y tres por ciento.
> pausa: 2

Y a lo mejor estás pensando: pobre Bob, lo hicieron tabla.

Tú también tienes una.

La tuya no la llenó un periodista. La llenas tú. La canción que repites. El video que sí terminas. Lo que compras a las dos de la mañana.

Escucha esto. En 2010, un equipo de la Universidad Northeastern tomó el rastro de miles de celulares, sin nombres. Querían saber qué tan predecible puede llegar a ser una persona. Dónde va a estar en la próxima hora, sabiendo solo dónde ha estado antes. Buscaron a los impredecibles, a los que viajan mucho, a los espontáneos. Casi no aparecieron.

¿El límite que encontraron? Noventa y tres por ciento.

Como los árboles de Bob.

## [profundidad] El otro día
> id: otrodia
> capitulo: Q-TRECE
> depende: espejo, faro
> visual: JC a cámara. Detrás, trece ventanas encendidas de un edificio; una se apaga.
> frase: Voltear
> pausa: 2

Es casualidad que sea el mismo número, y uno habla de árboles y el otro de lugares. Pero la idea se parece: casi todos los días nos parecemos a nosotros mismos. Por eso una máquina puede atinarnos tanto.

El problema es el otro día. El día del vaquero. El día del faro. El día en que dejas un trabajo, o le marcas a alguien.

Ese día tampoco sale de la nada. Alguien lo venía preparando.

Entonces, ¿qué le faltaba a nuestra tabla para ver venir la temporada treinta y dos? No le faltaban columnas. Le faltaba voltear.

## [seccion] Hacia un lado
> id: parte4
> depende: otrodia
> visual: Rótulo. La cámara empieza a girar muy despacio hacia la izquierda.
> titulo: Parte final. Hacia un lado
> pausa: 5

Parte final. Hacia un lado.

## [revelacion] El otro cuadro
> id: otro
> capitulo: Q-HANKINS
> depende: otrodia
> visual: Vuelve el plano de la apertura. Bob levanta los ojos. Esta vez la cámara dibujada sigue su mirada: hay otro caballete, con el mismo paisaje ya terminado.
> paga: mirada
> claims: k6, k9
> motivo: hacia un lado
> frase: Otro cuadro. El mismo cuadro. Ya terminado.
> observar: 4
> pausa: 2

Regresemos por el gesto. Bob pinta. Levanta los ojos. Mira hacia un lado.

¿Qué había ahí?

Otro cuadro. El mismo cuadro. Ya terminado.

La radio pública lo contó años después. Para cada programa, Bob pintaba el paisaje tres veces. La primera, antes de grabar, y ese cuadro se quedaba fuera de cámara, como guía. Llevaba una palabra escrita: Kowalski. La segunda vez es la que tú viste. La tercera, con más detalle, era para sus libros.

O sea que no era tan espontáneo como parecía. Annette dice que hasta ensayaba de noche, en la cama, lo que iba a decir.

A mucha gente esto le rompe la magia. A mí me pasó al revés. Toda esa calma no le salía sola. La preparaba para que tú la encontraras hecha.

Y ahora piensa en nuestra tabla. La tabla empieza a contar cuando se enciende la cámara. Bob empezaba antes.

## [revelacion] Los siete
> id: siete
> capitulo: Q-HANKINS
> depende: otro, trece
> visual: Siete lienzos de espaldas, contra una pared. Pasan los años: 1995, 2005, 2015. Alguien voltea el primero, pero no lo vemos.
> claims: c7, k7
> observar: 4
> frase: siete de sus cuadros ya existían

En 1994 empezó a preparar la temporada treinta y dos. Joan, la hija de Annette, cuenta que estaba muy enfermo y seguía trabajando, porque quería poder continuar.

Así que hizo lo que hacía siempre. Pintó primero los de al lado. Los que nadie iba a ver.

Terminó siete.

Mientras nosotros buscábamos la temporada treinta y dos en una tabla, siete de sus cuadros ya existían. Llevaban casi treinta años guardados.

## [profundidad] A cuadro
> id: hankins
> capitulo: Q-HANKINS
> depende: siete
> visual: Un hombre frente a un lienzo en blanco. Pinta. Levanta los ojos y mira hacia un lado. La cámara gira y, por primera vez, se ve el otro cuadro. (Falta confirmar el gesto de Hankins, el minuto y el permiso.)
> claims: c7
> motivo: hacia un lado
> frase: Ya sabes
> observar: 6
> pausa: 2

En 2024 salió al aire un programa nuevo. Un hombre se para frente a un lienzo en blanco. Se llama Nicholas Hankins, y da clases con el método de Bob.

Pinta. Levanta los ojos. Mira hacia un lado.

Y esta vez tú ya sabes qué hay ahí.

La idea de llevar esos cuadros al estudio fue de Ada, su esposa. Hankins pintó los siete de Bob, y otros seis suyos para completar la temporada. Y el programa hizo algo que cambia toda esta historia: le enseñó al público el cuadro de al lado.

¿Se parecen a nuestros trece? No lo sé. Todavía no los hemos comparado, y no te voy a decir que sí para cerrar bonito.

## [cierre] Lo que la tabla no vio
> id: cierre
> depende: hankins, otrodia, empate
> visual: La tabla completa, encendida. La cámara gira hacia un lado: un caballete y un lienzo a medias. En el último segundo, JC termina de hablar, levanta los ojos, mira hacia un lado y se va. Negro.
> paga: tabla
> frase: Empieza donde nadie está mirando
> pausa: 3
> cta: Dime en los comentarios qué es lo más equivocado que una aplicación cree de ti

Bob Ross nunca grabó la temporada treinta y dos. Pero sí la empezó.

Así que, si tienes todo lo que una persona hizo, ¿puedes saber qué iba a hacer después? Puedes saber sus costumbres. Árboles, casi siempre con un amigo. Lo siguiente estaba en otro lado, en siete lienzos que ninguna tabla contó.

Al final, yo creo que la tabla de cada quien es solo la parte que hicimos con la cámara prendida. Lo que vamos a hacer casi siempre empieza donde nadie está mirando.

Bonus track. Tu cuadro de al lado.

Abre la aplicación que mejor te conoce y mira lo primero que te recomienda. Esos son tus árboles. Ahora piensa en algo que estés preparando y que ella no tenga manera de saber.

Ese no me lo cuentes. Ese déjalo a un lado. Mejor dime qué es lo más equivocado que una aplicación cree de ti.

## Mapa de capítulos
> fuente: bob-ross:arquitectura · capitulos 0.2.0 · no lo edites a mano: vuelve a armarlo
- Q-OFICIO: ¿Quién era ese hombre y cómo acabó convertido en una tabla de 403 programas? | resultado: R-OFICIO | estado: comprobado | signo: positivo | cifras: 20; 403; 3 | depende: — | editorial: — | observar: 8 | voz: 85 | pausa: 2
- Q-PERSONAS: ¿Hay alguien más en los otros 402 cuadros? | resultado: R-PERSONAS | estado: comprobado | signo: negativo | cifras: 1 | depende: Q-OFICIO | editorial: — | observar: 8 | voz: 75 | pausa: 2
- Q-RAREZA: Si el vaquero es único entre 403 cuadros, ¿es la fogata el cuadro más raro? | resultado: R-RAREZA | estado: provisional | signo: negativo | cifras: 0; 6.6 | depende: Q-PERSONAS | editorial: Q-OFICIO | observar: 8 | voz: 75 | pausa: 2
- Q-ORDEN: ¿Podrías poner en orden la vida de un pintor mirando solo sus paisajes? | resultado: R-ORDEN | estado: comprobado | signo: mixto | cifras: 50.24; 217 | depende: Q-PERSONAS, Q-RAREZA | editorial: — | observar: 8 | voz: 65 | pausa: 2
- Q-T26: Si ordenar cuadros sueltos falla, ¿se puede anticipar una temporada entera mejor que copiando el pasado? | resultado: R-T26 | estado: comprobado | signo: negativo | cifras: 5.05; 0.71 | depende: Q-ORDEN | editorial: — | observar: 8 | voz: 75 | pausa: 2
- Q-TRECE: Si no podemos anticiparla, ¿podemos imaginar trece cuadros distintos sin fingir que es un pronóstico? | resultado: R-TRECE | estado: provisional | signo: positivo | cifras: 13; 0.765 | depende: Q-T26 | editorial: — | observar: 8 | voz: 75 | pausa: 2
- Q-HANKINS: ¿Y qué dejó Bob Ross preparado de verdad para otra temporada? | resultado: R-HANKINS | estado: comprobado | signo: positivo | cifras: 7 | depende: Q-T26, Q-TRECE | editorial: — | observar: 8 | voz: 80 | pausa: 2

## Afirmaciones
- c1: Bob Ross sirvió 20 años en la Fuerza Aérea y aprendió a pintar destinado en Alaska; pintaba húmedo sobre húmedo, su programa tuvo 403 episodios y un título podía existir en tres lienzos. | fuente: research/CONTEXT_BRIEF.md | estado: borrador | limites: Biografía del VA y relato de la empresa; las tres versiones están documentadas para un título, no para los 403, y la tabla describe una imagen por episodio, no cada lienzo.
- c2: Según la tabla, nadie: la marca de persona aparece en 1 de 403 fichas. Annette Kowalski recordaba también a dos caminantes, y Morning Walk vale 0. Ella aseguró que nunca hubo una chimenea, y Hickey encontró una. | fuente: storytelling/APRENDIZAJE_04_ALCANCE_ROSS.md; research/t27/README.md; https://fivethirtyeight.com/features/a-qa-with-the-steward-of-bob-ross; https://fivethirtyeight.com/features/happy-bob-ross-visualizations/; https://www.wral.com/archive/18506890/ | estado: borrador | limites: Una etiqueta no es un censo: los caminantes están documentados por texto, sin minuto ni fotograma verificado ni permiso de reproducción.
- c3: No: no está en ninguna de las 16 listas de los diez más raros. Night Light, con faro, noche y olas, encabeza dos métodos y además un extremo del mapa. | fuente: research/t30/README.md; research/t30/results/report.json; research/atlas_visual/BITACORA.md; research/visualization/pca/audit/README.md | estado: borrador | limites: T30 está aislado y sin revisión científica: ningún método pasó su puerta y el orden cambia con la representación. El mapa es la auditoría archivada de #20 (segunda dirección, 15.9 %), no un eje aceptado.
- c4: Como lanzar una moneda: al ordenar pares de temporadas acierta 50.24 % (meta 60 %) y 217 de 225 predicciones caen en el periodo central. El repertorio sí cambia entre temporadas. | fuente: research/t28/README.md; research/t28/results/report.json | estado: borrador | limites: Ordena emisiones, no fechas de creación ni la vida de Ross; solo tres bloques interiores y sin revisión científica. Fallar al ordenar cuadros sueltos no prueba que sea imposible pronosticar.
- c5: No lo suficiente: con 20 temporadas ocultas, el modelo de temporada mejora 5.05 % al promedio histórico (meta 10 %) y combinarlo con el de episodio empeora: 0.710 frente a 0.687. | fuente: research/t26/README.md; research/t26/results/summary.json | estado: borrador | limites: Prueba retrospectiva de etiquetas, no de cuadros; sí gana 12 % a copiar la temporada anterior. Ningún predictor pasó su puerta y falta revisión científica.
- c6: Sí, como ficción rotulada: 62 apariciones de 21 motivos en 13 escenas de 3 a 6, con variedad 0.765 frente a 0.739 de la mediana histórica. | fuente: research/season32/BITACORA.md; research/season32/Temporada_32_Bob_Ross.md | estado: borrador | limites: Construcción editorial con cuotas de un pronóstico que no pasó su puerta; tres escenas repiten etiquetas de episodios previos. Sin imágenes, sin atribución a Ross y sin validar como predicción.
- c7: Siete cuadros. Bob pintaba uno antes de cada programa y lo dejaba fuera de cámara como guía. En 2024 Nicholas Hankins pintó ante el público los siete que quedaron, en los episodios 101 a 107 de una continuación de 13; los otros seis son suyos. | fuente: research/t31/README.md; storytelling/APRENDIZAJE_11_TEMPORADA_QUE_EXISTE.md; https://www.npr.org/2016/08/29/490923502/the-real-bob-ross-meet-the-meticulous-artist-behind-those-happy-trees; https://schedule.wttw.com/series/39568/Joy-of-Painting-with-Nicholas-Hankins-Bob-Ross--Unfinished-Season/ | estado: borrador | limites: Atribución por transcripciones de PBS y AP, no por imágenes ni originales. Las 203 casillas para compararlos con el pronóstico siguen vacías: la atribución no valida ninguna predicción. Un reportaje local habla de ocho obras, no de siete.
- k1: Annette Kowalski tomó un curso de cinco días con Ross en Florida tras la muerte de su hijo mayor y dice que él la sacó de la depresión | fuente: https://www.npr.org/2016/08/29/490923502/the-real-bob-ross-meet-the-meticulous-artist-behind-those-happy-trees | estado: borrador | limites: Lo cuenta ella, décadas después y como socia de la empresa
- k2: En la tabla que Walt Hickey publicó en 2014, de 403 fichas, 361 tienen al menos un árbol y 337 de esas 361 tienen más de uno (93 %) | fuente: data/elements-by-episode.csv | estado: borrador | limites: Cuenta etiquetas de la tabla de Hickey, incluidos los programas con invitados
- k3: En una entrevista telefónica de 2014 Annette Kowalski recordó dos cuadros con gente y dijo que nunca hubo una chimenea; Hickey encontró una en Winter Cabin | fuente: https://fivethirtyeight.com/features/a-qa-with-the-steward-of-bob-ross | estado: borrador | limites: La página original ya redirige a otro sitio y se leyó en un extracto; un lector señaló una segunda chimenea; no se revisaron los cuadros
- k4: En un mapa de componentes principales de doce familias de motivos, la primera dirección separa la costa del bosque, la nieve y la montaña | fuente: research/visualization/pca/audit/README.md | estado: borrador | limites: Resume 20.9 % de la variación; cambiar la escala altera el mapa; no mide estilo
- k5: Para una temporada de 13 programas, las cuentas redondeadas son 12 con árboles, 5 con montañas, 5 con lagos y 0 con personas | fuente: research/season32/Temporada_32_Bob_Ross.md | estado: borrador | limites: Sale del modelo combinado, que no superó su meta
- k6: Ross pintaba tres versiones por programa y la primera quedaba fuera de cámara como referencia; ensayaba de noche lo que iba a decir | fuente: https://www.npr.org/2016/08/29/490923502/the-real-bob-ross-meet-the-meticulous-artist-behind-those-happy-trees; https://www.wral.com/archive/18506890/ | estado: borrador | limites: Las tres versiones las dice la reportera de NPR sin citar a nadie, y el New York Times las confirma también sin fuente; solo el ensayo nocturno es recuerdo de Annette Kowalski; el gesto de mirar debe comprobarse en un video con minuto
- k7: Ross empezó a preparar la temporada 32 en 1994, siguió trabajando enfermo y murió el 4 de julio de 1995 y dejó siete cuadros terminados que se guardaron casi treinta años | fuente: https://schedule.wttw.com/series/39568/Joy-of-Painting-with-Nicholas-Hankins-Bob-Ross--Unfinished-Season/; https://www.kqed.org/arts/13957624/bob-ross-joy-of-painting-nicholas-hankins-new-series-pbs-streaming; https://www.yahoo.com/entertainment/event-unveils-bob-ross-works-091925001.html | estado: borrador | limites: Un diario local dice ocho obras; que los siete sean lienzos guía sale de la descripción oficial de la serie, que los llama lienzos de práctica
- k8: Un estudio de Science de 2010 con celulares anónimos encontró una predictibilidad potencial de 93 % en los lugares donde está la gente, con muy poca diferencia entre personas | fuente: https://ui.adsabs.harvard.edu/abs/2010Sci...327.1018S; https://news.northeastern.edu/2010/02/19/network_science-2/ | estado: borrador | limites: Es un límite teórico, no el acierto de un sistema; mide lugares, no decisiones; no se relaciona con la tabla de Ross
- k9: El primer lienzo de cada programa se marcaba con el nombre Kowalski y el segundo con tv | fuente: https://mymodernmet.com/bob-ross-facts/; https://www.wikiwand.com/en/Bob_Ross | estado: borrador | limites: Fuentes secundarias; buscar una foto del reverso
