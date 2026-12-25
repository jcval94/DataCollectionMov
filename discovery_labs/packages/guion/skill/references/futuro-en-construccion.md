# Escribir al estilo de Futuro en Construcción

El 24 de diciembre de 2026 JC pidió que los episodios de AI Discovery Labs sean así «sí o sí». Se copia **cómo está
construido** un episodio de Santiago Bilinkis, no sus frases, su acento ni sus temas. La voz sigue siendo la de
`voz.md`. El análisis de once episodios, con tiempos, está en
[ytb_history, docs/editorial/fec](https://github.com/jcval94/ytb_history/blob/8e58352bb7cbbdf4fc9c52e96b0621fa153c46d3/docs/editorial/fec/ADN.md).

Pon `estilo: partes` en el encabezado de `guion.md` y `revisar` comprobará lo que se puede comprobar.

## La forma

| Tramo | Qué hace | Duración |
|---|---|---|
| Apertura | Una creencia cómoda o un gesto raro. Se descarta la explicación fácil. Queda la pregunta del video | 60–80 s |
| Presentación | Quién habla, en una línea, ya con la pregunta abierta | 5 s |
| Partes 1 a 3 (hasta 5) | Cada una contesta una mitad y deja otra pregunta | 2–4 min |
| Parte final | Vuelve a la apertura y contesta, cambia o deja abierta su pregunta | 2–4 min |
| Bonus track | Un ejercicio pequeño para hoy. De ahí sale la única acción | 30–60 s |

Una sola pregunta empuja todo el video. Si un dato no la mueve, sobra, aunque sea bueno.

## Cambiar de tema

Antes de escribir, identifica la pregunta, una imagen que pueda cambiar de significado, una prueba que
el público pueda intentar y un resultado que cambie su primera explicación. Si falta evidencia para
un giro, conserva la incertidumbre. Cada parte puede contener varios capítulos. Los números del rótulo
siguen el orden de visionado, aunque el material trate de épocas distintas.

| Caso de prueba | Apertura y primera apuesta | Lo que vuelve al final |
|---|---|---|
| Bicicletas, ejemplo ficticio | Ves una estación vacía. ¿Cuántos viajes empiezan ahí? | La misma estación con alguien que se va a pie. Los viajes registrados dejan fuera a quien no encontró bici |
| Rachas de básquetbol, ejemplo metodológico | Elige el siguiente tiro después de tres aciertos | Se ilumina qué tiros podían entrar al cálculo. Cambiar la comparación puede cambiar la lectura de la racha |

Son preguntas de ensayo. No prueban hechos del episodio. Antes de reutilizar algo de la tabla siguiente,
quita los nombres, cifras y objetos de Ross. Conserva únicamente la función que cumple. Una investigación
sin persona identificada puede empezar por una acción observable. Nunca agregues un estudio ajeno solo
para imitar un recurso.

## Diez movimientos

Los ejemplos son del guion de Bob Ross que se escribió con esta guía. No son frases del canal de referencia. La
última columna dice dónde ver el recurso original.

| Movimiento | Cómo suena en nuestra voz | Dónde verlo |
|---|---|---|
| **1. Gesto antes que explicación** | «Levanta los ojos del lienzo y mira hacia un lado. Es un segundo.» Se explica nueve minutos después | Internet `OtbHrLODinY`, 2:16 |
| **2. Descartar lo obvio** | «Tenía que ser el cuadro más raro de todos. Pues no.» | Odio `IRN1524MV00`, apertura |
| **3. Alguien con nombre, y le pasa algo** | Annette, su sillón, un curso a mil quinientos kilómetros | Perros `iShwCkbqWyY`, apertura |
| **4. La prueba se vive** | «¿Cuál salió primero? Tienes ocho segundos.» Luego, el resultado del modelo | Polarización `I_KGgQAM1iU`, parte 2 |
| **5. Entender y luego nombrar** | Se mueven las direcciones, aparece el mapa y al final «algunos le llaman PCA» | Internet, 6:24 |
| **6. Decirle al público lo que está pensando** | «Y a lo mejor estás pensando: pobre Bob, lo hicieron tabla.» | Polarización, parte 1 |
| **7. Voltear el dedo hacia quien mira** | «Tú también tienes una.» Sin rótulo ni aviso | Polarización, 13:42 |
| **8. Un estudio real que lo confirma** | Miles de celulares y un 93 % que ya habíamos oído antes | Odio, parte 3 |
| **9. Confesar lo que no salió** | «Aquí podría hacerte trampa.» Y no la hace | Polarización, antes del final |
| **10. El título se paga** | La parte final se llama «Hacia un lado» y resuelve el primer gesto | Internet, parte 3 |

## El corte entre partes

Cuatro piezas, en este orden: **cierre parcial → algo pendiente → rótulo → otra escena**.

> Nosotros le creímos a la tabla. Así que la pregunta se quedó ahí: si no vio a dos personas caminando, ¿qué más no
> estaba viendo?
>
> *Parte dos. Un mapa sin reloj.*
>
> Empezamos por lo fácil. El vaquero es la única persona de la tabla.

Quita el rótulo y lee las dos frases seguidas. Si no se entienden, el problema está en el texto, no en el título.
El título contesta, desplaza o complica lo pendiente. Nunca lo repite.

## Una imagen que crece

Cada episodio tiene una imagen que vuelve con otro sentido. En Polarización es una cancha embarrada que termina
pidiéndote ser árbitro. En Ross es mirar hacia un lado: primero es un gesto, luego un cuadro escondido, luego lo que
una tabla no puede ver, y al final lo hace quien presenta. Si la imagen no cambia de sentido, es un adorno.

## Lo que no se copia

- «Escuchá este dato», «En la próxima parte te lo cuento», la presentación y la despedida del canal. Son suyas.
- El voseo y los giros rioplatenses.
- «Un estudio reciente dice…». Aquí se dice quién, cuándo y qué límite tiene. Un límite teórico no se cuenta como
  acierto, ni una coincidencia como prueba.
- Pasar de una asociación a una causa para que suene más fuerte.
- El patrocinio después de la apertura, salvo que exista.
- Partes cajón: si el título solo cubre la primera mitad, son dos partes o sobra una.

## Qué comprueba `revisar` con `estilo: partes`

Bloquea si faltan partes numeradas o la parte final, si un rótulo repite lo pendiente, si nadie marca la escena que
voltea hacia el espectador (`> espectador: sí`), si esa escena va pegada a un rótulo que la anuncia o si el cierre no
retoma la pregunta. Avisa si falta el bonus o si una parte se alarga. No mide si el video engancha: eso lo dice alguien
que no lo escribió.
