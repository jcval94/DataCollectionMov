# BR-15 · ¿Se puede predecir la recepción de un cuadro?

Bob Ross enseñó a pintar en televisión tras su trayectoria militar, experiencia en Alaska y aprendizaje de la técnica húmedo sobre húmedo. Entre 1983 y 1994, episodios con invitados como Steve Ross amplían la variedad del programa; algunas composiciones tuvieron versiones de estudio, televisión y libro. El programa terminó antes de su muerte por linfoma (1995), sin cronología de creación suficiente para asociar enfermedad con motivos. El Smithsonian recibió cuatro pinturas en 2019 y la titularidad/reproducción de las obras es una cuestión distinta de las etiquetas. Véase [contexto y evidencias](../../CONTEXT_BRIEF.md).

Un rating IMDb mide recepción de episodios por usuarios autoseleccionados, no calidad intrínseca de la obra. Queremos separar la asociación entre motivos y valoración de la capacidad de predecir una temporada no vista.

**Estado: BLOCKED.** El [protocolo original](../../PROTOCOL_BR15_BR17.md#br-15) es la autoridad científica. La [auditoría](DATA_AUDIT.md) documenta documentación oficial, identidad candidata, población, derechos y cobertura desconocida. Este PR deja código reproducible y pruebas artificiales, nunca resultados IMDb. No altera otros experimentos, banco, registro o Human Feedback.

## Diseño congelado para revisión

- Unidad: episodio. Target: `averageRating`. Peso idéntico por episodio, no por voto. Muestra principal anfitrión con join válido; sensibilidad al retirar tres filas sin etiquetas y restringir a ≥10/25 votos. Invitados por separado. No imputar rating/votos.
- Representación principal: 12 familias del cargador `run.py`; `SNOWY_MOUNTAIN` puede contribuir a dos familias, montaña y nieve, no son predictores independientes. Variante ampliada: número de familias y dos interacciones fijadas (CABIN×WINTER de etiquetas originales y lagos×ríos de familias).
- Sensibilidad de 45 etiquetas de contenido: excluye 3 flags autorales, todos los 16 flags de formato/marco (incluidos FRAMED y WOOD_FRAMED), consolida formas plurales TREES/MOUNTAINS/LAKES mediante OR en TREE/MOUNTAIN/LAKE para preservar discrepancias. Retiene atributos generales y tipos con sentido diferenciado (ej. CLOUDS y CIRRUS), así como nieve/montaña nevada; **no** afirma independencia de subtipos. No usa título, ID, orden, temporada, votos ni autoría en modelos de contenido.
- O1 contrastes: 12 diferencias presencia−ausencia (puntos IMDb), ajustadas mediante promedio de diferencias intratemporada ponderado por tamaño de estratos con ambos grupos. Permutación bilateral de ratings dentro de cada temporada (10,000; add-one), BH separada para familias y dos interacciones. Bootstrap de bloques de temporada 2,000 réplicas (IC 95%; fallos registrados), mínimo 15 por lado; sin soporte = conteos. Clases lago/río y cabaña/invierno descriptivas; cardinalidad y rareza suavizada calculadas descriptivamente, no entran rareza ni ratings de vecinos al modelo. La rareza de catálogo no es una feature fuera de muestra. La representación ampliada y sensibilidad de etiquetas son comparaciones preespecificadas; no reemplazar el resultado primario buscando significancia.
- B0: media del train. B1: Ridge de temporada ordinal (no usar medias observadas del test, no pretender extrapolación prospectiva). M12: Elastic Net escalado dentro del train. M11: Random Forest con mismas features. M12_CTX: Elastic Net con contenido + temporada, diagnóstico incremental. Parámetros e hiperparámetros en `plan.json`; ajuste interno GroupKFold 5, desempate por mayor regularización/menor profundidad/mayor tamaño de hoja. LOSO externo: cada temporada completa retenida exactamente una vez. Predicciones acotadas 1–10. Sin selección de features o hiperparámetros en test. Semillas fijadas.
- Métricas sobre predicciones fuera de muestra (OOF): MAE, RMSE, R² (puede ser negativo), skill por SSE relativo a B0, macro MAE por temporada, deltas MAE B0/B1−modelo con IC pareado por temporadas. El IC sobre predicciones fijas NO mide estabilidad a reentrenar ni incertidumbre de votos. Diagnóstico adicional M12_CTX vs B1 y M11 vs M12.
- Importancia interpretativa: coeficientes estandarizados por fold (mediana, rango, fracción de signos positivos/negativos/ceros), permutación RF SOLO en temporada retenida (20 repeticiones y grupo montaña/nieve predefinido); mostrar variables correlacionadas y soporte local. Un coeficiente positivo señala mayor rating predicho condicional a otros rasgos; signo inestable o cero no justifica ranking; una importancia negativa indica que la permutación pudo mejorar el error. No es causalidad.

**Criterio:** M12 continúa si mejora B0 ≥0.10 puntos MAE con IC de delta por encima de cero y robustez entre temporadas/umbrales. M11 preferible si mejora M12 ≥0.05 con IC favorable y reproducibilidad. Revisar macro MAE, sensibilidad y folds adversos antes de interpretar. Si M12_CTX mejora B1 pero M12 no vence B0, reportar papel del contexto, no proclamar capacidad pictórica. Si no vence B0 o el IC incluye 0, conservar nulo/inconcluso. Los umbrales son pedagógicos, no garantía de importancia práctica. No activar fases posteriores.

## Diseño visual y artefactos

[Informe HTML local](report.html) explica cobertura candidata, flujo, comparación y estado. No incluye ejes con puntos simulados, puntuaciones ni predictores ganadores. Reutilizar el lector existente cuando el integrador revise y autorice el alcance; este PR independiente no lo cambia. `figures.py` generará, solo en carpeta privada con resultados reales, cobertura por temporada, votos, forest plot de motivos con incertidumbre, OOF real vs predicho/residuos, MAE y delta pareado, coeficientes y permutación. Las tablas privadas sustentan cada figura; interpretación visual y publicación siguen pendientes de resultados, derechos y QA.

## Reproducibilidad (sin acceso a la red)

Desde esta carpeta:

```sh
python -m unittest -v test_br15
python build_report.py
```

Requisitos locales: Python 3.11+ y `requirements.txt` (sin dependencia global nueva). Tests de unión, exclusiones, gates, bootstrap, métricas y aislamiento del holdout: ratings **artificiales independientes**, no sustitutos de la evidencia. No ejecutar un modelo real para comprobar que el código funciona.

### Ejecución futura (solo luego del permiso y decisión científica)

No hay descarga automatizada. Los archivos IMDb, manifiesto de permiso, revisión humana y salidas deben estar fuera del repositorio. `permission.template.json` está denegado por defecto; copiarlo a ubicación privada y completar referencias verificables, decisión y permisos específicos y `files` (clave por nombre de archivo; campo `url` oficial y `sha256`). La autorización es evidencia externa a este software; rellenar el JSON no concede derechos.

```sh
# Solo con permisos locales audit_local y revisión O1.
python runner.py audit --permission /ruta/privada/permission.json --snapshot /ruta/privada/snapshot --output /ruta/privada/audit-v1
# Revisar todos los ambiguos y el listado manual_sample_private.csv.
# Revisión privada: ver review.template.json; snapshot_sha256 mapea nombre de archivo a SHA exacto;
# confirmed_sample contiene episode, tconst, confirmed=true, reference;
# quarantine contiene episode, reason y reference. No alterar matches por el outcome.
# Solo con permiso train explícito y revisión completada, en nueva carpeta:
python runner.py train --permission /ruta/privada/permission.json --snapshot /ruta/privada/snapshot --review /ruta/privada/review.json --output /ruta/privada/experiment-v1
```

Se vuelve a verificar el snapshot y el join, no se acepta un CSV preparado sin trazabilidad. El código no publica nada aun si `publish=true`. El conjunto de hiperparámetros completo × temporadas × sensibilidades puede tardar, no fue perfilado con IMDb; las pruebas usan rejillas pequeñas. Las salidas requieren espacio privado; no comprometerlas en Git. Los archivos `manifest.json` y los artefactos privados de ejecución registrarán versión de código, fuente, snapshot, parámetros, versiones, estado de revisión y métricas; estos no existen en el repo actualmente.

## Qué falta para responder

- Licencia específicamente compatible con el uso y posible difusión educativa de AI Discovery Labs; decisión de ejecución O1.
- Corte oficial, correspondencia completa, votos, cobertura y revisión manual; puerta mínima de soporte.
- Entrenar y evaluar conforme a diseño congelado, interpretar predictores y contraejemplos sólo en OOF, con licencia adecuada.
- Revisión humana, integración visual y autorización de publicación separadas. HF-02 y fases de audiovisual siguen sin cambios.
