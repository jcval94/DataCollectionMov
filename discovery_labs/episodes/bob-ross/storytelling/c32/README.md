# C32 · Arquitectura narrativa de Bob Ross: siete puentes hacia una temporada más

**Qué es.** La escaleta privada del video de 12 minutos de Bob Ross, armada con los resultados ya versionados de T23, T25–T31, season32 y el atlas, sin locución definitiva. Encargo C32 del [issue #65](https://github.com/jcval94/DataCollectionMov/issues/65#issuecomment-8012227826).

**Estado.** Borrador privado. Fase 1 no aprobada, HF-02 pendiente, audiovisual bloqueado; no hay `RESEARCH_APPROVED` ni `STORY_APPROVED`. No abre la Fase 2 ni sustituye a T19, J32 o A34.

**Empieza por** [ESCALETA.md](ESCALETA.md): la cadena, cada capítulo con su prueba, límite, cita y presupuesto, la prueba de quitar capítulos y las decisiones para JC.

## Archivos

| Archivo | Qué contiene |
|---|---|
| [ESCALETA.md](ESCALETA.md) | La escaleta para JC |
| [entrada.json](entrada.json) | Entrada reproducible `capitulos-entrada-0.1`: preguntas, resultados, puentes con cita, votos y aprobaciones releídas |
| [presupuesto.json](presupuesto.json) | Voz, visual con voz y visual exclusivo por bloque; cómo se ve cada algoritmo |
| [salida/](salida/ARQUITECTURA.md) | Propuesta: siete capítulos (`armar --alternativa 1`) |
| [salida-sin-alaska/](salida-sin-alaska/ARQUITECTURA.md) | La cadena de seis que prefiere la regla de pesos (`armar`) |
| [variante-89/](variante-89/ARQUITECTURA.md) | Variante opcional y exploratoria con #89 en el capítulo 4 |
| [auditoria/preguntas.md](auditoria/preguntas.md) | Auditoría de evidencia por pregunta (skill guion) |
| [medicion/](medicion/) | Pruebas, citas, comparación, quitar capítulos, contraste con 0.2.0, desglose de Campfire y salidas de la skill guion |
| [BITACORA.md](BITACORA.md) | Intentos, desviaciones y bloqueos |
| [c32.cjs](c32.cjs) | Comprobaciones locales: hechos, presupuesto, quitar y variante |

## Reproducir

Node 20 o posterior (probado con 22.24.0) y Python 3.10 o posterior para la skill guion; sin dependencias nuevas ni red. Desde la raíz del repositorio:

```sh
node discovery_labs/shared/methodology/capitulos/test.cjs                       # 16 pruebas de la skill
cd discovery_labs/shared/methodology
E=../../episodes/bob-ross; C=$E/storytelling/c32
node capitulos/index.cjs validar $C/entrada.json
node capitulos/index.cjs citas $C/entrada.json --raiz $E                          # 8/8 encontradas
node capitulos/index.cjs armar $C/entrada.json --raiz $E --alternativa 1 --salida /tmp/c32-salida
node capitulos/index.cjs armar $C/entrada.json --raiz $E --salida /tmp/c32-sin-alaska
node capitulos/index.cjs medir $C/entrada.json $C/salida/arquitectura.json --raiz $E
node capitulos/index.cjs comparar $C/entrada.json $C/salida/arquitectura.json $C/salida-sin-alaska/arquitectura.json --raiz $E
cd $C && node c32.cjs todo                                                        # hechos, presupuesto, quitar y variante
cd ../../../../.. && python .claude/skills/guion/scripts/guion.py auditar discovery_labs/episodes/bob-ross/storytelling/c32/auditoria/preguntas.md
```

Las salidas de `armar` en `/tmp` deben coincidir byte a byte con `salida/` y `salida-sin-alaska/`. `c32.cjs todo` reescribe `variante-89/` y `medicion/quitar.json` con el mismo contenido.

Lo que no se reproduce solo con Node: el desglose de Campfire (`medicion/campfire_desglose.json`) sale de `research/atlas_visual/explain.py`, que necesita NumPy y SciPy; y el contraste con 0.2.0 sale del PR #96 sin fusionar (`9cc8045`).

## Alcance

Solo lee archivos del episodio y escribe en esta carpeta. No cambia datos, resultados, estados, aprobaciones, la capacidad compartida `capitulos`, el sitio ni medios. No genera imágenes ni voz.
