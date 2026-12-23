# Ronda inicial v2 · contrato reproducible

La ronda sigue formando parte de APRENDIZAJE_02; no introduce otra etapa ni autoriza investigación. [Ejemplo sintético](ronda_inicial.v2.example.json). El reproductor conserva v1 para expedientes anteriores.

## Qué fijar

| Campo | Requisito |
|---|---|
| `version` | 2 para nuevas rondas. |
| `revision`, `dataset_id`, `episodio` | Identificar la revisión del material y expediente. |
| `catalogo_sha256` | SHA-256 del catálogo ALG exacto (normalizar CRLF a LF). Conservar revisión Git para recuperarlo. |
| `fuentes` | ID, URL HTTP(S), estado de acceso, localizador, origen (catalogo/externa), registro estable y grupo de comparación; distintas ediciones del mismo registro no cuentan dos veces. |
| `cobertura` | Unidad y tamaño de inventario (null si desconocido), IDs de fuentes revisadas, explicación de selección y huecos, ampliaciones. Distinguir lectura completa, pasaje y ficha; un registro revisado no equivale a texto leído. |
| `ampliaciones` | Por hueco: insumo, fuente candidata, criterio de parada, estado (pendiente/localizado/recuperado/descartado). Vacío si no hace falta. |
| `origen_pregunta`, `algoritmo_id` | catalogo: partir de un ALG existente; libre: puede tener ALG válido a posteriori o null. |
| `metodo`, `por_que_metodo`, `unidad` | Método concreto previsto, relación con pregunta y unidad analítica. |
| `especulativa`, `supuestos` | Booleano; si true, explicitar alcance hipotético y supuestos. |
| `insumos` | dato, tipo de acceso requerido (metadatos/pasaje/texto_completo/original_cotejado), estado (disponible/pendiente/no_accesible), fuente declarada en la pregunta (o null si por localizar). |
| Resto de campos v1 | Escena, respuesta_a y respuesta_b rivales, fuentes, viabilidad, prueba, límite, visual y alcance. |

Ronda normal: 6–8 historias, mayoría originada en ALG y 2–3 de origen libre; al menos una especulativa con supuestos. Si no encaja sin forzar material, incluir `excepcion_composicion` explicando el motivo. No contar una libre como catalogada por haberle asignado un algoritmo posteriormente. Los métodos de NLP se contemplan explícitamente cuando el material es textual; no se imponen si no aportan. El catálogo es repertorio, no motor universal de ejecución; la elección del M se revisa al formalizar la investigación.

Antes de guardar, detectar si dominaron el protagonista o una única voz: comparar grupos, autores/coautorías, versiones, periodos, géneros y sus niveles de acceso cuando existan. Buscar fuentes externas solo para huecos concretos, sin recolectar más de lo necesario.

## Comprobación local (Python 3.10+, sin IA)

Desde la raíz del repositorio:

```sh
python -m unittest discover -s discovery_labs/shared/skills/primer-espectador -p 'test_*.py'
python discovery_labs/shared/skills/primer-espectador/ronda_inicial.py ruta/ronda_inicial.json
python discovery_labs/shared/skills/primer-espectador/ronda_inicial.py ruta/ronda_inicial.json --check
```

El menú muestra escena y método previsto sin puntajes. El anexo muestra cobertura, pruebas y límites. El validador controla formato, IDs, hash del catálogo, consistencia de acceso y composición; no garantiza la autenticidad de las fuentes, la idoneidad científica ni el interés de la historia. Las notas del espectador se guardan aparte. No ejecutar investigaciones todavía.
