---
episodio: luz-verde-ejemplo
revision: 1
idioma: es-MX
formato: ensayo
duracion_objetivo: 1
velocidad: 2.5
pregunta: ¿Quién comprueba lo que una máquina da por terminado?
promesa: Ver por qué una marca de «listo» no es lo mismo que una revisión
---

# Ejemplo inventado para probar la skill de guion. No es un episodio real.

## [apertura] Son las dos de la mañana
> visual: Pantalla oscura; aparece una marca verde que dice «resuelto».
> abre: quien-revisa
> motivo: luz verde
> gancho: Son las dos de la mañana

Son las dos de la mañana. Imagina que un programa encuentra un error, escribe el arreglo, corre las pruebas y prende una luz verde: resuelto. Nadie tocó nada. Y aquí viene la pregunta que me da vueltas: ¿quién revisó que ese arreglo no rompió otra cosa?

## [cifra] Lo que dice el registro
> visual: Gráfico de barras del registro inventado.
> claims: c1
> valor: 7
> grafico: barras | Arreglos revisados por una persona
| Semana | Revisados |
|---|---|
| 1 | 3 |
| 2 | 4 |

En el registro de este ejemplo, de diez arreglos marcados en verde, siete los volvió a mirar una persona. Siete de diez. Suena bien, ¿no?

## [explicacion] La lectura fácil
> visual: La luz verde se repite en varias pantallas.
> id: lectura
> depende: c1

Mi primera lectura fue tranquila. Si la mayoría se revisa, el sistema funciona. Pero ojo con esto: la luz verde solo dice que las pruebas pasaron. No dice si las pruebas preguntaban lo correcto.

## [revelacion] Lo que cambia
> visual: Tres pantallas: dos en verde, una con una advertencia escondida.
> claims: c2
> frase: Las pruebas pasaron. La pregunta no.
> depende: c1, lectura

Hasta aquí yo pensaba que el problema era cuántas revisiones hacemos. Pero viendo los tres que nadie miró, creo que el problema más interesante es otro. Los tres tenían pruebas que nunca podían fallar. Las pruebas pasaron. La pregunta no.

## [cierre] Volver a la luz
> visual: La misma marca verde del inicio, ahora con una mano que la señala.
> paga: quien-revisa
> motivo: luz verde
> cta: Revisa una prueba de tu proyecto y pregúntate qué tendría que pasar para que falle.

Así que la próxima vez que veas una luz verde, piensa que es una invitación, no una respuesta. Si te sirvió, haz esto hoy: abre una prueba de tu proyecto y pregúntate qué tendría que pasar para que falle.

## Afirmaciones
- c1: En el registro inventado, 7 de 10 arreglos marcados como resueltos fueron revisados por una persona | fuente: discovery_labs/packages/guion/ejemplos/youtube/registro_inventado.csv | estado: verificado | limites: datos inventados; diez arreglos
- c2: Los 3 arreglos sin revisión tenían pruebas que no podían fallar | fuente: discovery_labs/packages/guion/ejemplos/youtube/registro_inventado.csv | estado: verificado | limites: datos inventados
