# «Hacia donde miraba Bob Ross» · evidencia y bitácora

Base del guion escrito el 24 de diciembre de 2026 con la estructura de Futuro en Construcción. Aquí están el [guion completo](guion.md), su [borrador de voz](audio/README.md), el [ensayo de montaje](ensayo/README.md), [de dónde salió cada cosa y cómo repetirla](RECETA.md) y lo necesario para revisar sus afirmaciones.

**Es la revisión 2, todavía en borrador.** Solo corrige dos atribuciones de la revisión 1, que es la que valoró JC. JC pidió guardarlo en el repositorio. Guardarlo no lo aprueba ni lo publica como video.

**La idea.** Una tabla de 403 programas no pudo anticipar la temporada 32. Siete cuadros de esa temporada ya existían: Bob pintaba uno antes de cada programa y lo dejaba fuera de cámara. La tabla solo contó lo que salió al aire.

## Qué cambia frente a C32

La cadena de siete capítulos y los resultados son los mismos. Cambian la apertura, las preguntas que oye el público y el final. La fogata deja de abrir el video y pasa a la parte 1.

## Fuentes nuevas · consultadas el 24 de diciembre de 2026

| Afirmación | Fuente | Qué falta |
|---|---|---|
| Ross pintaba tres versiones por programa. La primera quedaba fuera de cámara y servía de guía | [NPR, 2016](https://www.npr.org/2016/08/29/490923502/the-real-bob-ross-meet-the-meticulous-artist-behind-those-happy-trees), en voz de la reportera; [New York Times en WRAL, 2019](https://www.wral.com/archive/18506890/). Ninguno dice quién lo contó | Encontrar el minuto en que se le ve mirar. Ninguna fuente lo señala. **26 dic:** también lo cuentan el New York Times en voz de sus autores y [NPR en 2023](https://www.npr.org/transcripts/1200353133) («one as a template»); [Smithsonian, 2019](https://www.smithsonianmag.com/smart-news/whatever-happened-all-bob-ross-paintings-180972672/) atribuye la cuenta al análisis de Walt Hickey en FiveThirtyEight, 2014 |
| Ensayaba de noche lo que iba a decir | NPR, 2016 | Es el recuerdo de su socia. **26 dic:** textual en NPR: «he rehearsed every word», dicho por Annette Kowalski |
| Kowalski recordó dos cuadros con gente y dijo que nunca hubo chimeneas; Hickey encontró una | [Entrevista de FiveThirtyEight, 2014](https://fivethirtyeight.com/features/a-qa-with-the-steward-of-bob-ross) y [nota posterior](https://fivethirtyeight.com/features/happy-bob-ross-visualizations/) | Las páginas redirigen a otro sitio. Se leyeron en extractos del buscador. Un lector señaló una segunda chimenea. **26 dic:** siguen redirigiendo y el archivo web no se pudo abrir. [Grunge](https://www.grunge.com/491754/the-reason-bob-ross-cabin-painting-never-had-chimneys) cita la frase de las chimeneas vía FiveThirtyEight y Mental Floss y dice que el análisis halló una sola; no nombra el cuadro |
| En 1994 empezó a preparar la temporada 32, y la serie de Hankins enseña sus lienzos de práctica | [Descripción de la serie, WTTW](https://schedule.wttw.com/series/39568/Joy-of-Painting-with-Nicholas-Hankins-Bob-Ross--Unfinished-Season/) | Ver un episodio y anotar minuto y permiso. **26 dic:** la descripción dice textual «In 1994, Bob Ross started preparing paintings for his Joy of Painting Series 32» y que la serie «shows viewers Bob's practice canvases» |
| Siguió trabajando enfermo; siete cuadros guardados casi treinta años | [AP en KQED, 2024](https://www.kqed.org/arts/13957624/bob-ross-joy-of-painting-nicholas-hankins-new-series-pbs-streaming) | [Un diario local](https://www.yahoo.com/entertainment/event-unveils-bob-ross-works-091925001.html) cuenta ocho obras. **26 dic:** AP (Alicia Rancilio, 10 de mayo de 2024) dice siete para la temporada 32, guardados «almost three decades»; en el diario local el propio Hankins dice «seven or eight». Se queda siete, con AP. La frase sobre seguir trabajando enfermo es de Joan Kowalski |
| La idea de llevar los lienzos al estudio fue de Ada Hankins | El mismo diario local, en palabras de su esposo | — |
| El primer lienzo se marcaba «Kowalski» | [My Modern Met](https://mymodernmet.com/bob-ross-facts/) | Fuente secundaria; buscar una foto del reverso. **26 dic, sin confirmar:** My Modern Met dice que la primera versión se *titulaba* «Kowalski», no que lo llevara escrito, y no cita fuente. [Wikipedia](https://en.wikipedia.org/wiki/Bob_Ross) dice que se marcaban «Kowalski», «tv» y la de libro en el costado o el reverso, y cita al New York Times del 12 de julio de 2019; la copia de ese texto en WRAL no trae esa frase (puede estar en una foto) y el sitio del Times no se pudo abrir. Si no aparece en el original, el guion no debería decir «Llevaba una palabra escrita» |
| Predictibilidad potencial de 93 % en los lugares donde está la gente | [Song y otros, Science, 2010](https://ui.adsabs.harvard.edu/abs/2010Sci...327.1018S) | Es un límite teórico. No es el acierto de una aplicación ni se relaciona con Ross |

De la tabla del episodio: 361 de 403 fichas tienen árbol y 337 de esas 361 tienen más de uno (93.4 %). El parecido con el 93 % del estudio es casualidad y el guion lo dice.

**Se dejó fuera.** Varios sitios cuentan que robaron trece lienzos guía de la camioneta de Ross. No coinciden en la temporada y ninguno cita su fuente.

## Orden aplicado

`capitulos` 0.2.0 → `guion`, con el [análisis del canal](https://github.com/jcval94/ytb_history/blob/8e58352bb7cbbdf4fc9c52e96b0621fa153c46d3/docs/editorial/fec/ADN.md) → controles → ensayo de montaje → ajuste de pausas → guía de estilo.

**Corrección del 25 de diciembre.** Aquí decía que la guía de estilo se usó antes del guion. Fue al revés: sus ejemplos salen de este texto.

| Control | Resultado |
|---|---|
| `revisar` | GO, 13.5 minutos |
| `mapa` contra `salida/arquitectura.json` | GO |
| `orden` | El orden escrito respeta todas las dependencias. Solo se podría mover un rótulo junto a su escena |
| `auditar` | REVISAR: ninguna cifra sin respaldo; las 16 afirmaciones siguen en borrador, como corresponde |

Las huellas de cada revisión están en [cadena.json](cadena.json).

Para rehacer la arquitectura, desde `discovery_labs/shared/methodology`:

```bash
node capitulos/index.cjs armar ../../episodes/bob-ross/storytelling/fec01/entrada.json --alternativa 1 --salida /tmp/fec01
```

## Límites

- Lo escribió y revisó la misma sesión. No hubo lector ciego.
- La mirada de Ross y la de Hankins son planos por encontrar. Si no aparecen, se dibujan.
- No cambia ninguna aprobación: Fase 1 y HF-02 siguen pendientes, sin permiso de voz, imágenes ni publicación.
