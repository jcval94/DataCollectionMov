# «Hacia donde miraba Bob Ross» · evidencia y bitácora

Base del guion escrito el 24 de diciembre de 2026 con la estructura de Futuro en Construcción. Aquí están el [guion completo](guion.md), su [borrador de voz](audio/README.md), el [ensayo de montaje](ensayo/README.md) y lo necesario para revisar sus afirmaciones.

**Es el borrador 1.** JC pidió guardarlo en el repositorio. Guardarlo no lo aprueba ni lo publica como video.

**La idea.** Una tabla de 403 programas no pudo anticipar la temporada 32. Siete cuadros de esa temporada ya existían: Bob pintaba uno antes de cada programa y lo dejaba fuera de cámara. La tabla solo contó lo que salió al aire.

## Qué cambia frente a C32

La cadena de siete capítulos y los resultados son los mismos. Cambian la apertura, las preguntas que oye el público y el final. La fogata deja de abrir el video y pasa a la parte 1.

## Fuentes nuevas · consultadas el 24 de diciembre de 2026

| Afirmación | Fuente | Qué falta |
|---|---|---|
| Ross pintaba tres versiones por programa. La primera quedaba fuera de cámara y servía de guía | [NPR, 2016](https://www.npr.org/2016/08/29/490923502/the-real-bob-ross-meet-the-meticulous-artist-behind-those-happy-trees), relato de Annette Kowalski; [New York Times en WRAL, 2019](https://www.wral.com/archive/18506890/) | Encontrar el minuto en que se le ve mirar. Ninguna fuente lo señala |
| Ensayaba de noche lo que iba a decir | NPR, 2016 | Es el recuerdo de su socia |
| Kowalski recordó dos cuadros con gente y dijo que nunca hubo chimeneas; Hickey encontró una | [Entrevista de FiveThirtyEight, 2014](https://fivethirtyeight.com/features/a-qa-with-the-steward-of-bob-ross) y [nota posterior](https://fivethirtyeight.com/features/happy-bob-ross-visualizations/) | Las páginas redirigen a otro sitio. Se leyeron en extractos del buscador. Un lector señaló una segunda chimenea |
| En 1994 empezó a preparar la temporada 32, y la serie de Hankins enseña sus lienzos de práctica | [Descripción de la serie, WTTW](https://schedule.wttw.com/series/39568/Joy-of-Painting-with-Nicholas-Hankins-Bob-Ross--Unfinished-Season/) | Ver un episodio y anotar minuto y permiso |
| Siguió trabajando enfermo; siete cuadros guardados casi treinta años | [AP en KQED, 2024](https://www.kqed.org/arts/13957624/bob-ross-joy-of-painting-nicholas-hankins-new-series-pbs-streaming) | [Un diario local](https://www.yahoo.com/entertainment/event-unveils-bob-ross-works-091925001.html) cuenta ocho obras |
| La idea de llevar los lienzos al estudio fue de Ada Hankins | El mismo diario local, en palabras de su esposo | — |
| El primer lienzo se marcaba «Kowalski» | [My Modern Met](https://mymodernmet.com/bob-ross-facts/) | Fuente secundaria; buscar una foto del reverso |
| Predictibilidad potencial de 93 % en los lugares donde está la gente | [Song y otros, Science, 2010](https://ui.adsabs.harvard.edu/abs/2010Sci...327.1018S) | Es un límite teórico. No es el acierto de una aplicación ni se relaciona con Ross |

De la tabla del episodio: 361 de 403 fichas tienen árbol y 337 de esas 361 tienen más de uno (93.4 %). El parecido con el 93 % del estudio es casualidad y el guion lo dice.

**Se dejó fuera.** Varios sitios cuentan que robaron trece lienzos guía de la camioneta de Ross. No coinciden en la temporada y ninguno cita su fuente.

## Orden aplicado

`capitulos` 0.2.0 → guía de estilo por partes → `guion` → controles.

| Control | Resultado |
|---|---|
| `revisar` | GO, 13.5 minutos |
| `mapa` contra `salida/arquitectura.json` | GO |
| `orden` | El orden escrito respeta todas las dependencias. Solo se podría mover un rótulo junto a su escena |
| `auditar` | REVISAR: ninguna cifra sin respaldo; las 16 afirmaciones siguen en borrador, como corresponde |

Huella del `guion.md` revisado: `2225c549365c3653c5a5a35862258d80dbc6eaaa7c5a32d9a21fa8b76b176fb8`.

Para rehacer la arquitectura, desde `discovery_labs/shared/methodology`:

```bash
node capitulos/index.cjs armar ../../episodes/bob-ross/storytelling/fec01/entrada.json --alternativa 1 --salida /tmp/fec01
```

## Límites

- Lo escribió y revisó la misma sesión. No hubo lector ciego.
- La mirada de Ross y la de Hankins son planos por encontrar. Si no aparecen, se dibujan.
- No cambia ninguna aprobación: Fase 1 y HF-02 siguen pendientes, sin permiso de voz, imágenes ni publicación.
