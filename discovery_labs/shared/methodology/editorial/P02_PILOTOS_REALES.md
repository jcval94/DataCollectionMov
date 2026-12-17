# ¿Qué cambia cuando contamos de otra manera?

En Nueva York hubo 1,369 inspecciones iniciales positivas más en verano que en invierno. Sin embargo, si hubieras elegido una inspección inicial al azar en cada estación, la de invierno habría tenido mayor probabilidad de registrar indicios de ratas. Las dos frases salen de los mismos seis campos.

**Revisión de JC · elegir hasta tres.** Estas son reformulaciones de resultados ya conocidos de tres pilotos. Sirven para decidir qué contar. No son una prueba ciega del filtro ni un banco de preguntas nuevo. La elección sigue abierta.

| Nº | Pregunta | Qué veríamos antes de conocer la respuesta |
|---|---|---|
| 1 | ¿Cómo hubo más inspecciones con señales de ratas en verano si bajó el porcentaje de visitas positivas? | Dos contadores de positivos. Al alejarnos aparecen todas las visitas y finalmente los mismos predios en ambas estaciones. |
| 2 | Si desaparecen los diez aeropuertos con más conexiones, ¿se rompe la red mundial? | Diez nodos se apagan juntos. Antes de revelar el desenlace se marcan los aeropuertos que ya estaban fuera de la red principal. |
| 3 | ¿Cuántos planetas del catálogo tienen un tamaño parecido al de la Tierra? | Una regla con el radio terrestre al centro. Los planetas sin medida permanecen en pantalla y van a los dos extremos posibles. |
| 4 | ¿Dónde era más frecuente encontrar indicios de ratas en la primera visita, en Brooklyn o en el Bronx? | Dos expedientes. El espectador elige por total de hallazgos y luego ve el tamaño de cada grupo inspeccionado. |
| 5 | Entre aeropuertos separados por 250 km o menos, ¿cuántos pares tienen una ruta sin escalas? | Se dibujan primero las parejas cercanas y se iluminan solo aquellas con una ruta registrada. |

**Mi selección para comparar dominios** es 1, 2 y 3. La 4 puede ser una segunda escena de la 1. La 5 es una reserva para un episodio de redes. Antes de leer los números, anotar qué pregunta se entendió a la primera, qué se espera descubrir y cuál se descartaría. Comparar después esa expectativa con lo que la fuente permite decir.

## Evidencia y límites

### 1 · El verano de Nueva York — D04-D1

En 2024, invierno agrupa enero, febrero y diciembre. Verano agrupa junio, julio y agosto. Son meses del mismo año y diciembre queda después del verano.

| Unidad | Invierno | Verano | Verano menos invierno |
|---|---:|---:|---:|
| Inspección inicial | 7,427 / 29,443 | 8,796 / 42,036 | −4.30 puntos porcentuales |
| Primera inicial por estación, mismos predios | 3,951 / 18,007 | 3,833 / 18,007 | −0.66 puntos porcentuales |

El volumen de visitas explica cómo pueden coexistir más positivos y una tasa menor. Emparejar cambia tanto la población como el peso de las visitas repetidas. El intervalo del piloto con 500 remuestreos incluye cero. Evitar atribuir la diferencia al calor, estimar poblaciones de animales o extrapolar a predios sin inspección.

### 2 · Diez aeropuertos — D16-E

Grafo histórico sin dirección. Cada vecino distinto cuenta una vez. Se retiran juntos los diez aeropuertos con más vecinos en la red original. Fuera del mayor grupo conectado había 26 de 3,214 aeropuertos antes del retiro y quedan 75 de 3,204 después. El cambio neto es 49. Estar fuera de ese grupo permite seguir conectado a otros aeropuertos. El ejercicio omite pasajeros, capacidad, horarios y reacción de las aerolíneas.

### 3 · Tamaño terrestre — D05-D1

Entre 4,542 radios medidos sin bandera de límite, 471 están entre 0.8 y 1.25 radios terrestres, inclusive. El 10.37% corresponde a los medidos. En las 6,090 filas, asignar los 1,548 restantes fuera o dentro da extremos de 7.73% y 33.15%. Son escenarios de datos faltantes. No indican habitabilidad, incertidumbre de medición ni abundancia en la galaxia.

### 4 · Dos distritos — D04-B

Brooklyn registró 13,887 eventos iniciales positivos frente a 8,541 del Bronx. Al elegir la primera visita inicial de 2024 por predio con clave coherente, Brooklyn registra 8,855/42,528 (20.82%) y el Bronx 4,217/16,650 (25.33%). Cambian denominador, elegibilidad y unidad. La comparación solo cubre los predios observados.

### 5 · Vecinos sin vuelo — D16-D2

La distancia de Haversine identifica 10,594 pares no ordenados de aeropuertos activos a 250 km o menos. Hay 1,507 (14.225%) con alguna ruta sin escalas registrada en cualquier dirección. La cercanía no mide demanda, tiempo por carretera o viabilidad de una nueva ruta.

## Cómo repetirlo

[OpenFlights, #4](https://github.com/jcval94/DataCollectionMov/blob/05704c43eaa7eabb822972bb834c28cb0fa3a157/discovery_labs/docs/V3_BATCH1A.md) · [NASA, #6](https://github.com/jcval94/DataCollectionMov/blob/42ae6c015d528736b2b6351e90a7a404b5a7e71b/discovery_labs/docs/V3_BATCH1B_NASA.md) · [NYC DOHMH, #7](https://github.com/jcval94/DataCollectionMov/blob/59271350d013b1fc42cfbbfb93de7576209d3055/discovery_labs/docs/V3_BATCH1C_NYC.md). Los documentos enlazan los manifiestos, la atribución y las restricciones de cada fuente. OpenFlights se distribuye bajo ODbL. Para NASA conservar las referencias de cada medición.

El [recuento independiente](recheck_pilots.py) usa Python 3.10+ sin paquetes adicionales. Comprueba ocho huellas SHA-256 sobre los cuatro archivos comprimidos y sus bytes originales. Compara conteos enteros, no recalcula el bootstrap, los modelos u otras preguntas de los pilotos. No imprime identificadores de predios.

Desde la raíz del repositorio, con el script de este PR y acceso a los commits de #7, extraer únicamente los datos a un directorio temporal. Este paso evita depender de que la cadena #4 → #6 → #7 ya esté en main.

```bash
set -euo pipefail
git fetch origin refs/pull/7/head
tmp=$(mktemp -d)
git archive 59271350d013b1fc42cfbbfb93de7576209d3055 discovery_labs/pilots/{openflights-red-aerea,nasa-exoplanetas,nyc-ratas}/data | tar -x -C "$tmp"
python3 discovery_labs/shared/methodology/editorial/recheck_pilots.py "$tmp/discovery_labs/pilots"
```

El ensayo complementa [el filtro de interés](P02_FILTRO_INTERES.md) y [la prueba de cine](P02_CINE.md). No habilita producción ni sustituye la revisión científica.
