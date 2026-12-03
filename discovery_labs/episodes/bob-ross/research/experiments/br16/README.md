# BR-16 · ¿Existe el paisaje típico de Bob Ross?

**Estado:** O1 ejecutada por petición explícita (29-11-2026, America/Mexico_City); revisión científica PENDING. O2 **BLOCKED_PENDING_HF02**; O3 y audiovisual no activados. PR independiente, no modifica el registro canónico, checkpoints, guía, atlas, lector ni datos. Propuesta para que el integrador único recoja este resultado sin inferir aprobación.

## Contexto y respuesta

Ross sirvió 20 años en la Fuerza Aérea estadounidense (servicio total, no residencia de 20 años en Alaska), fue destinado a Alaska, adaptó la técnica húmedo sobre húmedo aprendida de William Alexander y enseñó en *The Joy of Painting* (1983–1994 según Smithsonian). El conjunto registra 31 temporadas de 13 episodios, no todos los objetos físicos. Ejemplo: el Smithsonian identifica estudio, grabación y libro de S14E08, *On a Clear Day*. Los invitados no son atribuciones verificadas por episodio. Ross murió de linfoma en 1995; el CSV no observa emociones, enfermedad ni fechas de creación. Véase el [contexto histórico y fuentes](../../CONTEXT_BRIEF.md). Derechos de datos, obras, objetos y marca son distintos.

**Sí en 12 familias; no en la representación detallada para los dos perfiles construidos por prevalencias.** La granularidad importa más que un titular absoluto. La tabla compara referentes definidos exclusivamente en 381 episodios GUEST=0 y cotejados con el catálogo de 403:

| Representación | Referencia | Motivos activos | Host | Invitados | Total | OOF host |
|---|---|---|---:|---:|---:|---:|
| 12 | Marginal | Árboles | 10/381 | 0/22 | 10/403 | 10/381 |
| 12 | Cardinalidad típica (4) | Árboles, montañas, nieve, nubes | 6/381 | 1/22 | 7/403 | 6/381 |
| 12 | Conjunta | Árboles, montañas, lagos, nieve | 20/381 | 0/22 | 20/403 | 17/381 |
| 41 | Marginal | CONIFER, DECIDUOUS, TREE | 0/381 | 0/22 | 0/403 | 0/381 |
| 41 | Cardinalidad típica (6) | CLOUDS, CONIFER, DECIDUOUS, MOUNTAIN, SNOW, TREE | 0/381 | 0/22 | 0/403 | 0/381 |
| 41 | Conjunta (desempate) | BUSHES, CONIFER, LAKE, MOUNTAIN, SNOW, TREE | 5/381 | 0/22 | 5/403 | 0/381 |

El segundo modo de 41 etiquetas también tiene cinco episodios, con CLOUDS adicional. El análisis conserva todos los empates y no confunde la referencia de todo el censo con un perfil aprendido en train. En la sensibilidad 378 los soportes del censo no cambian. Si *se reajusta* modo conjunto en 403 y 41 etiquetas, resulta un perfil con cero positivos (6/403), mezcla de las tres filas de 67 ceros con invitados sin positivos en la representación de contenido; no significa lienzos vacíos. La consulta principal no cambia de población de definición.

- S30E05 **Copper Winter**: un bit extra LAKE, Hamming=1, Jaccard=.25, único vecino mínimo del marginal de 41. No demostrar que un lago sea obligación.
- S14E06 **Graceful Mountains** (extra RIVER), S20E01 **Mystic Mountain** (extra LAKE), S28E03 **Under Pastel Skies** (falta DECIDUOUS): tres vecinos Hamming=1 de la cardinalidad típica; Jaccard prefiere los dos primeros (1/7 vs 1/6).
- Referencia conjunta primaria única de 12 familias (20 coincidencias): incluye S06E08 *Horizons West* y S30E11 *Cold Spring Day*; no son cuadros visualmente idénticos. [Atlas por ID](../../visualization/atlas/index.html#observation=S30E05).
- 122 perfiles de 12 familias vs 323 de 41 etiquetas en el mismo catálogo de 381: una coincidencia exacta más exigente es menos frecuente. La mediana de cardinalidad sube de 4 a 6.

## Contraste independiente

En cada leave-one-season-out (LOSO) se retiene una temporada y se reconstruyen los tres prototipos solamente con las otras 30. El estadístico primario T es el total de coincidencias exactas del marginal OOF (out of fold). Se permutan columnas **dentro de temporada**, se preserva cada margen estacional, se rompen asociaciones y se reconstruye todo el pipeline en cada una de 10,000 réplicas por versión. Intervalo central del nulo, p bilateral add-one, error Monte Carlo para la cola IID. Los dos contrastes secundarios se ajustan por Holm. Resultados:

| Versión | T marginal real | Esperado | Intervalo nulo 95% | p |
|---|---:|---:|---:|---:|
| 12 / 381 | 10 | 13.9644 | 8–21 | .2938 |
| 12 / 378 | 10 | 13.5176 | 7–20 | .3714 |
| 41 / 381 | 0 | .5633 | 0–2 | 1 |
| 41 / 378 | 0 | .5455 | 0–2 | 1 |

No hay discrepancia significativa; en 41 las expectativas menores de 5 limitan el poder. El nulo de permutación no impone toda la ontología. Los secundarios no confirman hipótesis tras Holm.

**Rival de carga de motivos:** swap 2×2 también conserva las sumas por fila. Cuatro cadenas de 2,500, 10×unos en burn-in y unos en thinning (intentos); propuestas simétricas con auto-transición. Todos los márgenes se comprueban en cada muestra, no se generan imágenes. Para 12/381 el ESS del marginal es 422 y para 12/378 366, ambos insuficientes pese a R̂ cercano a 1. Las medias 8.30 y 8.36 son diagnósticas, no inferencia fiable; p marginal se suprime en ambas. Secundarios tienen ESS suficiente y p Holm no significativo (ver JSON). No se ejecuta swap en 41 variables (alcance adversarial congelado en 12: representación ancha dispersa; no inferir robustez de un nulo no calculado). Esta limitación no altera el resultado del nulo de permutación predefinido.

## Modelo M10

Exacto sobre 4096 estados, 12 efectos principales más 66 interacciones de pares. Intercepto constante se cancela en la normalización de probabilidad. Minimiza NLL **sumada** + λ/2 ||θ||²; penaliza también efectos principales para evitar extremos ante etiquetas constantes. Optimizador L-BFGS-B exige convergencia y máximo gradiente ≤0.005. Baseline producto Bernoulli suavizado Beta(.5,.5). Cada outer LOSO usa CV interna GroupKFold 5 para λ∈{0.1,1,10}. No incluir títulos, números de episodio ni temporada en las features. No ajustar modelo exacto en 41 variables.

| Población | Bernoulli | Log-lineal L2 | Mejora (nats/episodio) | IC bootstrap pareado 95% |
|---|---:|---:|---:|---|
| 381 | 5.7220 | 4.8361 | .8859 (15.5%) | [.7694, .9984] |
| 378 | 5.7230 | 4.8403 | .8827 | [.7638, 1.0029] |

Log-score negativo = −log probabilidad del perfil observado; menor mejor. Intervalos de 2,000 remuestreos de temporadas sobre predicciones OOF **fijas**, no incertidumbre de reajuste ni muestreo aleatorio de toda la obra. Calibración: masas por bin de probabilidad de los 4096 estados, número esperado/observado por fold. En results se preservan pérdidas y probabilidades de cada episodio retenido, coeficientes en orden FEATURES + combinations(range(12),2) y rejillas internas; no se promueve interpretación individual O2.

**Dependencias:** El diccionario hace compartir SNOWY_MOUNTAIN entre montañas y nieve; las etiquetas TREE/TREES y otras jerarquías tienen redundancias. La representación de 41 excluye autoría, marcos y PORTRAIT como formato y colapsa variantes/subtipos documentados por OR. No elimina dependencia conceptual TREE–CONIFER–DECIDUOUS, ni presume independencia lógica. El diseño no selecciona columnas según el resultado. La ventaja del log-lineal prueba utilidad predictiva de estructura conjunta, no el origen pictórico de cada dependencia. BR-07 ya archivó cabaña–invierno 28 vs 11.96 esperadas y lago–río 3 vs 42.64 por independencia global (ambas n=381); motivación, no resultados nuevos de BR-16. La descomposición causal/contrafactual de las interacciones responsables queda para una eventual O2, y aquí no hay discrepancia primaria suficiente que la justifique.

## Decisión

Cerrar O1 como pregunta descriptiva respondida, con nulo/inconcluso para el supuesto de arquetipo marginal anormal. No elevar hipótesis de restricciones necesarias de composición ni imposibilidad. El hecho de que el log-lineal supere el baseline es un resultado pedagógico distinto. No activar O2 sin HF-02 resuelto y triangulación; O3 exige O2 comprobada, rival de ontología y evidencia visual permitida. No se producen pinturas artificiales, no se publican imágenes ni se aprueba investigación.

## Reproducibilidad

Desde la raíz del repo, Python 3.12, deps locales fijadas en requirements.txt y compilador C++17 (g++). No instalar dependencias globales. El CSV está fijado por SHA; audit() verifica la fuente y el archivo documental histórico. La fuente es CC BY 4.0 (FiveThirtyEight / Walt Hickey, snapshot 4c1ff5e3aef1816ae04af63218015066e186c147), no concede derechos sobre pinturas/video. Código y diseño congelados localmente en **6fcad5be4d4e68e3cb728b98e0997a4e200b5496** antes de consultar resultados; espejo GitHub del árbol congelado (subido después de ejecución) 7a5785e64552abb9336884c5fc9295c7f2f052b4. El empaquetado posterior en gzip solo cambia serialización, no cálculo; base #29 77af440ab8efb83ef2e7fe7957412589c985b298. Artefactos:
- `design.json`: alcance, representación, reglas, semillas, CV, nulos y gates. Semillas hijas separadas para variantes, cadenas y bootstrap.
- `results.json.gz`: todos los perfiles, empates, vecinos de ambas distancias e IDs, distribuciones, prevalencias, folds, OOF individuales, p/IC, coeficientes y calibración. Datos derivados, no pinturas.
- `null_draws.json.gz`: cada T por réplica, orden marginal/cardinality/joint; para swap, cuatro bloques de 2,500 sucesivos.
- `index.html`: vista O1 autocontenida, renderiza mediante núcleo compartido y enlaza el atlas existente; tablas HTML alternativas, exportación del renderer, tiras binarias.
- `summary.json`: resumen legible en GitHub de las métricas y soportes; los archivos gzip conservan exactamente los bytes JSON de la ejecución (SHA de ambos contenidos en manifiesto).
- `manifest.json`: hashes de archivos, QA, chart IDs y procedencia.

```sh
P=discovery_labs/episodes/bob-ross/research/experiments/br16
python -m venv /tmp/br16-venv
. /tmp/br16-venv/bin/activate
pip install -r "$P/requirements.txt"
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -B "$P/analyze.py" --execute-o1
python -B "$P/build.py"
python -B "$P/build.py" --check
OPENBLAS_NUM_THREADS=1 python -B -m unittest discover -s "$P/tests" -v
node --test "$P/tests/test_config.cjs"
python -B discovery_labs/shared/visualization/validate_manifest.py --manifest "$P/manifest.json"
# En entorno con Playwright + Chromium funcional:
python -B "$P/tests/browser_qa.py" --chromium /ruta/chromium --screenshots /tmp/br16-qa
```

**QA:** 8 pruebas científicas Python (conteos independientes, casos sintéticos, empates, distancias, modelo normalizado, reconstrucción del nulo, p y cobertura), 2 Node (configs/gráficas y exportaciones exactas), manifiesto canónico y rebuild HTML. El QA real 360/1280, teclado/tap, filtros, descarga y no-JS está implementado pero el binario local /usr/lib/chromium/chromium falta. Flags desktop/mobile falsos: DRAFT. No declarar publicación ni alterar el lector vigente hasta revisión e integración autorizada. El HTML fuente se debe abrir en navegador; GitHub muestra código y no sustituye el lector.
