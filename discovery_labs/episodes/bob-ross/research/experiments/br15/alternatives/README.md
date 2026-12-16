# BR-15 — Ratings alternativos y popularidad de recreación

**Estado: auditoría ejecutada; entrenamiento bloqueado por ausencia de variable objetivo.**  
Corte: 29 de noviembre de 2026 (hora de Ciudad de México).  
Base de comparación: catálogo fijado en main posterior al PR #29 (`77af440ab8efb83ef2e7fe7957412589c985b298`).

## 1. Pregunta y contexto

Entre 1983 y 1994, *The Joy of Painting* presentó 403 episodios en 31 temporadas de 13 episodios. Ross, veterano de la Fuerza Aérea, desarrolló parte de su práctica pictórica en Alaska. El catálogo FiveThirtyEight distingue 381 episodios sin invitado y 22 con invitado. Las etiquetas describen componentes de cada cuadro (no son mediciones de audiencia). Véase [contexto del episodio](../../../CONTEXT_BRIEF.md).

**BR-15:** ¿pueden los motivos del cuadro predecir una valoración independiente del episodio? La unidad es SxxExx, no la serie, el cuadro recreado individualmente ni el usuario. Un rating y una decisión de pintar son dos fenómenos diferentes; una señal de popularidad no equivale a una calificación.

## 2. Fuente abierta examinada: TVmaze

Se efectuaron dos solicitudes GET a la [API documentada](https://www.tvmaze.com/api), sin scraping, sin autenticación, sin consultar contenido individual de usuarios:
- [Serie 7222](https://api.tvmaze.com/shows/7222): identidad, fechas y rating de la serie.
- [Lista de episodios](https://api.tvmaze.com/shows/7222/episodes): inventario, identificadores, temporada, episodio, título y `rating.average`.

La [licencia de la API](https://www.tvmaze.com/api#licensing) es CC BY-SA con atribución y obligación de compartir las adaptaciones de datos bajo la misma licencia. La evidencia mínima de TVmaze en `evidence/` está atribuida a [TVmaze, The Joy of Painting](https://www.tvmaze.com/shows/7222/the-joy-of-painting); la parte adaptada de TVmaze se comparte conforme a esa licencia. Los identificadores y títulos del catálogo original conservan su atribución [FiveThirtyEight, Bob Ross](https://github.com/fivethirtyeight/data/tree/master/bob-ross), CC BY 4.0. No se incorporaron imágenes, sinopsis, enlaces personales ni votos individuales. El JSON original se utilizó transitoriamente, no se publica. Sus hashes completos están en el manifiesto.

### Auditoría empírica

| Control | Resultado |
|---|---:|
| Episodios del catálogo | 403 |
| Episodios de TVmaze | 403 |
| ID de TVmaze únicos | 403 |
| Emparejamiento único temporada/episodio | 403/403 (100%) |
| Títulos equivalentes tras normalización conservadora | 382/403 (94.79%) |
| Títulos discrepantes, en cuarentena | 21/403 (5.21%) |
| Episodios sin invitado | 381 |
| Sin invitado con título concordante | 360/381 (94.49%) |
| Invitados con título concordante | 22/22 |
| Episodios con rating numérico válido (fuente completa) | **0/403 (0%)** |
| Episodios con rating nulo | 403/403 (100%) |
| Episodios sin invitado, rating válido y match seguro | **0/381 (0%)** |
| Temporadas con al menos un episodio del host válido | **0/31** |
| Número de votos por episodio | No expuesto por el endpoint |
| Rating de la serie | 7.1 (NO es target por episodio) |

![Cobertura de la auditoría; no son métricas de ajuste](evidence/coverage.svg)

Normalización: Unicode NFKD, minúsculas y caracteres alfanuméricos. Los títulos discordantes se retienen en estado de cuarentena, aunque la posición coincida; no se usa coincidencia fuzzy automática. Ejemplos: S15E10 `FOREST DAWN OVAL` vs `Forest Down Oval`; S20E03 `PASTEL WINTER` vs `Winter in Pastel`. No implica que los 21 sean errores de identificación: son discrepancias pendientes de adjudicación. `episode_crosswalk.json` conserva exactamente las 403 decisiones, con los IDs de TVmaze y campos de rating/votos nulos. No hay casos válidos ni entre los episodios en cuarentena.

El protocolo exige al menos 200 episodios válidos sin invitado y 20 temporadas, confirmación del soporte de votos y revisión de permisos según el uso. Con cero observaciones no se cumple ningún umbral de cobertura. El rating 7.1 de la serie es un único valor agregado y replicarlo 403 veces introduciría una variable objetivo constante inválida. No entrenamos sobre nulos, imputaciones, puntuaciones artificiales ni el número de episodio.

## 3. Alternativas revisadas y decisión

| Fuente | Grano / señal | Qué se comprobó | Decisión |
|---|---|---|---|
| TVmaze | Rating por episodio (1–10) | API abierta; 403/403 nulos; sin número de votos | Bloqueado por cobertura |
| TwoInchBrush | Cantidad de recreaciones por episodio/período | [Ranking 2020](https://blog.twoinchbrush.com/article/the-5-most-painted-bob-ross-paintings-in-2020/), [ranking 2021](https://blog.twoinchbrush.com/article/the-5-most-painted-bob-ross-paintings-in-2021/); artículos sitúan *Northern Lights* primero en ambos años; reportan miles de recreaciones | Candidata preferente para **otro target**. No se obtuvo tabla completa autorizada. [Condiciones](https://twoinchbrush.com/terms-of-service) limitan republicación/reproducción; se solicita autorización y agregación |
| Trakt | Ratings/votos y actividad | [API](https://trakt.docs.apiary.io/); [condiciones de API](https://trakt.tv/terms/api) y autenticación de aplicación | Cobertura por episodio sin auditar; no se cuenta con autorización para publicar un dataset reutilizable |
| TMDB | `vote_average`, `vote_count` por episodio | [Documentación](https://developer.themoviedb.org/reference/tv-season-details) y [FAQ](https://developer.themoviedb.org/docs/faq); uso comercial sujeto a licencia | Cobertura desconocida; requiere credenciales y revisión de permisos |
| SIMKL | Rating / actividad de usuarios | [API](https://simkl.docs.apiary.io/), [condiciones](https://simkl.com/terms/) | No se verificó cobertura ni autorización para reutilización pública; separar serie original de continuaciones |
| IMDb y servicios derivados de IMDb | Ratings de episodios | Condiciones específicas y auditoría previa BR-15 | No utilizar un intermediario para evadir las condiciones de IMDb |

Los rankings de TwoInchBrush constituyen evidencia descriptiva pública seleccionada por popularidad; **no** aportan observaciones completas por episodio. No se codificaron los episodios ausentes de los rankings como cero ni se usaron sus artículos para ajustar un modelo. Entre la publicación de los rankings y una ingesta autorizada de recuentos completos hay una distinción esencial.

## 4. Resultados del modelo: no estimables

| Método | N objetivo válido | MAE | RMSE | R² | Mejora vs. media | IC |
|---|---:|---|---|---|---|---|
| Baseline media de entrenamiento | 0 | N/E | N/E | N/E | N/E | N/E |
| CTX: contexto temporal | 0 | N/E | N/E | N/E | N/E | N/E |
| Elastic Net, solo cuadro | 0 | N/E | N/E | N/E | N/E | N/E |
| Random Forest, solo cuadro | 0 | N/E | N/E | N/E | N/E | N/E |

N/E = no estimable, no equivale a cero. Tampoco se calculan contrastes, coeficientes, significancia, importancia por permutación o predicciones fuera de muestra. No se dispone de observaciones objetivo que sustenten una asociación entre pintura y evaluación del episodio.

## 5. BR-15B propuesta: preferencia observada de recreación

Pregunta distinta: ¿qué motivos o combinaciones de motivos se asocian con una mayor cantidad de recreaciones de cuadros? Solicitar el total por episodio original para una ventana fija, distinguiendo cero real de ausencias; ver [solicitud de datos](DATA_REQUEST_TIB.md). No se solicitan imágenes, nombres ni identificadores de usuarios.

- **Ingreso y auditoría:** centrar en 381 episodios del host, incluir/informar invitados como sensibilidad; validar llave SxxExx, correspondencia de títulos, ventana común, duplicados, recuentos enteros no negativos, ceros confirmados, faltantes, cambios de disponibilidad y definición de reproducciones. Umbral inicial conservador de 200 episodios y 20 temporadas; no entrenar sin autorización escrita y sin cobertura suficiente.
- **Preferencias y combinaciones:** proporciones y medianas/dispersiones de conteos, con soporte explícito de motivos. No confundir reproducibilidad/dificultad con gusto. Combinaciones definidas independientemente del outcome; corrección Benjamini–Hochberg en familias de contrastes prespecificadas.
- **Contrastes:** regresión binomial negativa si hay sobredispersión (Poisson como referencia); ajuste por temporada, offset de exposición solo si exposición fiable; intervalos agrupados por temporada. Asociaciones observacionales, no causales.
- **Modelos supervisados:** Elastic Net de `log1p(count)` y Random Forest en un pipeline que recibe exclusivamente motivos del cuadro. Si se modela en log, transformación a escala de conteos en cada fold sin usar el conjunto de prueba; informar sesgo de retransformación y sensibilidad. No usar como predictores SxxExx, identificador, título, rating, votos, conteos, fechas, reproducciones de la plataforma ni etiquetas derivadas del outcome.
- **Baselines:** media de conteos de entrenamiento; CTX exclusivamente temporada/posición temporal disponibles antes del resultado, de forma separada, para distinguir poder predictivo de la composición frente al temporal. Exposición desigual se trata en análisis de sensibilidad separado, no se incorpora en el modelo principal.
- **Validación:** dejar fuera temporadas completas (LOSO externo); ajuste de hiperparámetros y cualquier transformación/selección en CV agrupada interna; predicciones OOF una vez por episodio; sin dividir filas aleatoriamente. Si existen varias ventanas por episodio, mantener todas juntas en el fold.
- **Métricas e incertidumbre:** MAE, RMSE, R² sobre conteos originales; mejoras relativas de MAE/RMSE frente al baseline de media (denominador no nulo), diferencia respecto a CTX; bootstrap pareado de temporadas para intervalos. Reportar R² negativo si ocurre, no recortar. Añadir deviance/MAE log como sensibilidad. Interpretación: coeficientes estandarizados por fold, estabilidad de signo, importancias por permutación exclusivamente OOF, incertidumbre y correlación entre motivos.
- **Sesgos:** autoelección de usuarios, facilidad técnica, disponibilidad de tutoriales/materiales, popularidad de la plataforma y duración de exposición. No generalizar de una comunidad a toda la audiencia ni convertir el recuento en rating.

## 6. Reproducción y pruebas

```bash
cd discovery_labs/episodes/bob-ross/research/experiments/br15/alternatives
python -m unittest -v test_tvmaze
# Consultar explícitamente los dos endpoints de la fuente abierta:
python audit_tvmaze.py --fetch --output /tmp/br15-tvmaze
python build_coverage.py --audit /tmp/br15-tvmaze/actual_audit.json --output /tmp/br15-tvmaze/coverage.svg
```

La auditoría verifica SHA-256 del catálogo, identidad de serie, unicidad de ID, cardinalidad de llave, títulos y rango numérico. Si aparecen ratings en futuras ejecuciones, el adaptador sigue sin entrenar automáticamente: exige revisión del soporte y del protocolo. La figura del snapshot se genera exclusivamente con el manifiesto; no representa precisión de modelos. El código original de preparación BR-15 se conserva. El workflow propuesto repite la auditoría (no los modelos), sin secretos, y publica únicamente el manifiesto/figura de cobertura de TVmaze.

**Conclusión:** se confirmó cobertura perfecta de posiciones en TVmaze y ausencia total de valoraciones. Cambiar a un indicador de recreación es metodológicamente razonable, pero requiere un nuevo corpus autorizado, no un artificio para rellenar la variable dependiente.
