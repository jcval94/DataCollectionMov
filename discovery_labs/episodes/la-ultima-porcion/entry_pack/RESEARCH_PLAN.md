# Plan de investigación y definición de terminado

Objetivo: determinar qué parte de necesidades alimentarias urbanas puede mitigar una red abierta de rescate de excedentes, fortaleciendo organizaciones existentes. Cinco ciudades elegidas por necesidad y diversidad: CDMX (escala), Tapachula (población móvil y rescate agrícola), Acapulco (disrupción), Puebla (distribución urbana), Tijuana (frontera). Perímetros municipales/demarcaciones primero; áreas metropolitanas como sensibilidad, fijar límites exactos por corte.

| Lote | Trabajo | Criterio de aceptación |
|---|---|---|
| 0 | Ingesta de 5 DR, inventario evidencia y repos | originales byte idénticos; tablas extraídas; identificar conflictos |
| 1 | BRONZE | descargar geometrías CP SEPOMEX y AGEB INEGI, manzanas, DENUE, directorios; manifiesto por archivo con URL, corte, licencia, hash y bytes, fallos por ciudad |
| 2 | SILVER | claves texto, CRS métrico validado, reparar/reportar geometrías, deduplicar DENUE, validar joins y multiplicidades; comparar CP declarado vs espacial |
| 3 | GOLD | correspondencia CP × AGEB × manzana ponderada por población; conservar totales y no emparejados; escenarios de demanda agregada y oferta por SCIAN |
| 4 | O1 | módulos de experimentación por LP, hipótesis y baseline, semilla, parámetros, métricas e incertidumbre; incluir hallazgos negativos; solo datos habilitados |
| 5 | HF | guía científica, resultados por pregunta con mapas, tablas y revisión humana persistente; guardar voto/comentario literal y versión; O2/O3 solo condicionales |
| 6 | Intervención y validación | comparar centralizada, directa, híbrida; costos, nutrición, equidad, resiliencia, adicionalidad vs flujo actual y prevención; no contacto externo sin autorización |
| 7 | Narrativa y producción | después de decisión científica explícita; capítulos, PERO/POR LO TANTO, apertura y cierre conectados, no entregar respuesta de inmediato; ficha por escena, trazabilidad, medios con derechos, muestra TTS por etapa tras guion aprobado |

Estimación: D=C×W (clientes y desperdicio por cliente) o unidad propia del sector. R=D×E×S×P×L, fracciones condicionales comestible, aptitud, participación y recuperación. No usar coeficiente universal ni inferir cantidad por negocio sin medición. Simular escenarios con incertidumbre correlacionada y evaluar calibración por ciudad/tipo. La conversión kg a comidas no mide nutrición ni impacto real.

Niveles según datos: mapa de prioridades; escenarios con rangos; red calibrada; optimización con capacidades observadas; piloto validado. Ninguna ciudad excluida. No divulgar puntos de hogares o padrones. Revisión de inocuidad y normativa antes de operar. Primero revisar catalogación DataCollectionMov y no duplicar conectores. Usar Actions existentes solo cuando esté autorizado.

DoD de investigación: fuentes verificadas, datos versionados o regenerables, validaciones espaciales/estadísticas, baselines, límites, bitácora, visuales QA, evidencia por pregunta, revisión humana explícita. No hacer merge automático.
