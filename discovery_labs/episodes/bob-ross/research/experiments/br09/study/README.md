# Estudio de persistencia y fronteras de BR-09 (revisión privada)

**Complemento**, no sustitución del [laboratorio compartido](../../../visualization/clusters/README.md) ni del [inspector original](../README.md). La auditoría de PR20 permanece de solo lectura. Esta segunda ruta activa únicamente el estudio específico aprobado por JC en [DECISION.json](DECISION.json); [PROTOCOL_CORES.md](PROTOCOL_CORES.md) quedó fijado en commit `5045526ac9b1857100ba99385477ce3dac561940` antes del cálculo. **HF-02 global permanece PENDING**; el estudio no implica aprobación, publicación, merge, lector, HF-03/HF-04 ni audiovisual.

## Reproducción acotada, sólo para revisión autorizada

Desde raíz del repo, en la rama de este PR. Las entradas se recuperan por commit, no por head móvil. No ejecutar ningún runner histórico ni importar sus módulos superiores: el adaptador valida las huellas y extrae únicamente seis funciones fijadas de PR20 y el diccionario de familias de main.

```sh
EP=discovery_labs/episodes/bob-ross
BR="$EP/research/experiments/br09"
BASE=77af440ab8efb83ef2e7fe7957412589c985b298
REF=5b9af7aec4df4bc7802a95d07dcf9f9dd7b658cb
TMP=$(mktemp -d)
# Si falta REF: git fetch origin refs/pull/20/head (no checkout/merge).
git show "$BASE:$EP/data/elements-by-episode.csv" > "$TMP/data.csv"
git show "$BASE:$EP/run.py" > "$TMP/run.py"
git show "$REF:$EP/research/continuation_guide.html" > "$TMP/pr20_guide.html"
git show "$REF:$EP/research/CONTINUATION_PROTOCOL.md" > "$TMP/pr20_protocol.md"
git show "$REF:$EP/research/run_continuation.py" > "$TMP/pr20_run.py"
git show "$REF:$EP/research/continuation_manifest.json" > "$TMP/pr20_manifest.json"
# Entorno aislado con Python 3.12.14: dependencias fijadas en requirements.txt.
# Instalar sólo si el entorno y la autorización lo permiten; no redes en la ejecución.
BR09_STUDY_SOURCE="$TMP" python "$BR/study/test_study.py"
python "$BR/study/run_study.py" "$TMP" "$TMP/br09-study-private.json"
python "$BR/study/build_private.py" "$TMP/br09-study-private.json" "$TMP/report"
```

El último paso necesita DejaVu Sans y Bold en `/usr/share/fonts/truetype/dejavu/`. Verificar PDF con Poppler y comprobar HTML en navegador real antes de cualquier promoción. El generador es un apéndice de evidencia estático, sin inspector nuevo y sin imágenes de obras; **no copiar los derivados al repo ni sincronizar el lector**. El JSON privado conserva los perfiles y miembros históricos, métricas por celda, comparaciones con archivo, series nulas válidas e inválidas, omisiones, dropout y casos frontera. No contiene cada vector de pertenencia nuevo: se obtiene internamente mediante el runner; los mecanismos archivados están recuperables con `diagnose_pr20.py`. El manifiesto versionado sólo contiene metadatos de ejecución y huellas de evidencia, sin cifras científicas retenidas.

El protocolo exige reportar incumplimientos sin rescatar selectivamente réplicas, sin cambiar semillas ni criterios, sin inferir superioridad de un modelo continuo y sin bautizar estilos. El hecho de que el software ejecute correctamente no basta para aprobar ciencia. Véase [execution_manifest.json](execution_manifest.json).
