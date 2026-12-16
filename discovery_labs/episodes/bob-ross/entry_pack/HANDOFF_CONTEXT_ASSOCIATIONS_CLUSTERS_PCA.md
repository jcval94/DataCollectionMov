# Bob Ross — resumen autocontenido y continuación

Este es el punto de entrada actualizado para una conversación nueva. Resume el trabajo científico del 19 de noviembre y las decisiones editoriales del 25, e incorpora la pregunta de PCA solicitada por JC al cerrar la conversación. No registra nuevos experimentos ejecutados.

## 1. Contexto antes de los números

Bob Ross nació y creció en Florida, sirvió veinte años en la Fuerza Aérea estadounidense y fue destinado a Alaska, donde tomó clases y pintó paisajes. Los veinte años corresponden al servicio total, no a una duración de residencia en Alaska comprobada. La influencia de montañas, nieve y bosques está documentada como antecedente biográfico; no identifica la causa de cada composición.

Aprendió de William Alexander el óleo húmedo sobre húmedo, una técnica compatible con completar paisajes en una sesión. The Joy of Painting se emitió originalmente entre 1983 y 1994. El corpus reúne 403 episodios de 31 temporadas; 381 tienen GUEST=0 y 22 GUEST=1. Su hijo Steve participó como invitado. El formato televisivo y didáctico también pudo influir en las decisiones de composición.

Una composición no equivale a un solo objeto físico: el Smithsonian identifica tres versiones de On a Clear Day (1988, S14E08): estudio de referencia, grabación y libro. Este caso permite estudiar preparación/variación, pero no significa que se hayan localizado las tres versiones de cada episodio.

Ross murió de linfoma en 1995. No se tiene una cronología de diagnóstico/creación suficientemente reconciliada para atribuir cambios pictóricos a enfermedad o emociones. El CSV tampoco las observa.

Bob Ross Inc. fue fundada por Bob/Jane Ross y Walt/Annette Kowalski. Una resolución de 2019 favoreció a la empresa en el litigio sobre derechos promovido por RSR Art, vinculada a Steve Ross. La empresa declaró que la apelación terminó tras un acuerdo; no es prueba de un proceso actualmente abierto ni de titularidad actual de todos los lienzos. El Smithsonian recibió cuatro pinturas en 2019, no la mayor parte de la obra. Colección, exposición y permiso de reproducción son diferentes. La localización en exposición descrita en la guía quedó fechada al 25 de noviembre; verificar antes de presentarla como estado actual.

Fuentes y discrepancias: [CONTEXT_BRIEF.md](../research/CONTEXT_BRIEF.md), [CONTEXT_CLAIMS.md](CONTEXT_CLAIMS.md). Incluyen la discrepancia 1982/1983 en fuentes del programa, y la incertidumbre sobre el diagnóstico. No rellenar vacíos con biografía inventada.

## 2. Qué estamos construyendo

Un caso de AI Discovery Labs: transformar datos reales, historia y experimentos reproducibles en una clase práctica de unos 45 minutos. El inventario general del proyecto tiene 86 fuentes; este handoff es solo del episodio Bob Ross.

Fases: paquete de entrada → guía científica HTML y aprobación explícita → storytelling HTML y aprobación → video. No hay aprobación global de Fase 1 ni autorización audiovisual.

Un único banco de 14 investigaciones: QUESTIONS_MASTER.md + questions_master.json. No duplicarlo con otra lista editorial. O1 significa primera pregunta descriptiva/comparativa; O2 nace de evidencia real de O1; O3 contrasta una explicación de O2 con evidencia independiente. Planificado, ejecutado y aprobado son estados distintos.

## 3. Qué datos hay y qué no representan

| Aspecto | Estado verificado |
|---|---|
| Unidad | Episodio; no píxel, cuadro físico individual ni escena fechada por creación |
| Tamaño | 403 filas × 69 columnas: EPISODE, TITLE y 67 indicadores binarios |
| Autoría | 381 GUEST=0; 22 GUEST=1; 11 flags de Steve y uno de Diane; invitados restantes sin créditos completos |
| Marcas positivas | 3,221 con flags de autoría; 3,187 sin ellos |
| Afirmaciones académicas | Una publicación menciona 3,324/3,224 en secciones diferentes; no se explica aún la diferencia con el CSV fijado |
| Identificadores | EPISODE único; dos títulos duplicados: no unir por título |
| Tres casos | S09E10, S15E04, S26E10 tienen todos los indicadores en cero; no son nulos de esquema ni ausencia visual validada |
| Familias | 12 familias derivadas; montaña/nieve comparten SNOWY_MOUNTAIN |
| Variables ausentes | Emoción, diagnóstico, tratamiento, fechas exactas de grabación/creación, calidad artística, recepción y precio |
| Paletas externas | Emparejamiento técnico 403/403 posible; permisos/procedencia y calibración aún no resueltos |

La tabla tiene presencia/ausencia anotada, no cantidad ni tamaño de objetos. Una auditoría de esquema correcta no prueba anotación visual correcta. Datos tabulares y reproducciones de pinturas tienen derechos distintos.

## 4. Tres investigaciones medidas

### A. Repetición consecutiva: cerrada como prioridad actual

Pregunta: ¿se evitaba repetir océano, marco ovalado, invierno o cabañas en episodios seguidos?

Se compararon 372 transiciones dentro de temporadas con reorganizaciones aleatorias que mantienen los totales y las coocurrencias. No se unieron finales de temporada ni huecos producidos por exclusiones.

| Motivo | Repeticiones observadas | Esperadas con la referencia aleatoria |
|---|---:|---:|
| Océano | 0 | 1.38 |
| Marco ovalado | 1 | 3.54 |
| Invierno | 6 | 9.69 |
| Cabañas | 9 | 10.00 |

Ninguna prueba respalda evitación con el criterio corregido por cuatro comparaciones (Holm). Las sensibilidades con 381/378 episodios tampoco. Cero repeticiones de un motivo raro puede aparecer sin planificación; esto no demuestra ausencia de intención o independencia de la secuencia.

Decisión de JC: poco atractiva como línea principal. Archivar el resultado y conservarlo como ejercicio docente; no aumentar pruebas hasta encontrar una significativa. Reabrir solo con información o pregunta histórica nueva y concreta.

### B. Asociaciones: cabañas-invierno como puerta a una pregunta más amplia

En los 381 episodios del anfitrión:
- 28 con cabañas e invierno; 40 con cabañas sin invierno.
- 39 con invierno sin cabañas; 274 sin ambos.
- Se esperarían 11.96 coincidencias bajo independencia: aparecen unas 2.34 veces más.
- Al comparar dentro de temporada, la asociación persiste; excluir los tres registros de ceros no cambia sustancialmente la magnitud.
- Intervalo bootstrap por temporadas del lift: aproximadamente 1.80–2.90.

Interpretación: hay afinidad entre las etiquetas. No identifica recuerdos, simbolismo, habitantes, clima causal ni intención artística.

Ya se calcularon 66 parejas de familias y se conservaron todas; 34 tienen q<.05 en la corrección exploratoria de ese análisis. No son 34 descubrimientos independientes: algunas relaciones dependen del diccionario y de columnas compartidas.

Decisión de JC: profundizar en todas las afinidades, exclusiones y excepciones; cabañas-invierno deja de ser el alcance completo. El siguiente análisis debe distinguir frecuencia base, rareza, temporadas y redundancia, y priorizar magnitud/estabilidad sobre significancia aislada.

### C. Agrupamientos: todavía no hay estilos artísticos validados

Se ejecutó una heurística de k-medoids sobre motivos binarios, con sensibilidades de distancia y representación.

- Con 381 episodios, k=4 produce grupos de 236/106/36/3.
- El grupo de tres coincide con los registros sin etiquetas positivas y aparece en todos los k=2..6 probados.
- El máximo de silhouette del conjunto probado corresponde a k=2 (378+3).
- Retirando esos tres registros, el máximo pasa a k=3 (236+106+36).
- Cambiar Jaccard por Euclídea modifica 179/381 asignaciones alineadas (47%).
- Retirar árbol modifica 75/381 (19.7%).
- ARI Jaccard–Euclídea .109; familias frente a 64 etiquetas no autorales, .308. ARI es un índice de acuerdo de particiones, no de calidad artística.
- En cambio, los 31 reajustes omitiendo una temporada reproducen la partición del análisis de 381 episodios.

Lo que aprendimos: una agrupación puede resistir un cambio de muestra y depender mucho de cómo representamos/comparamos los datos. Los grupos no equivalen por sí solos a estilos. El grupo de ceros exige revisar medición antes de interpretarlo como arte.

Decisión de JC: ampliar familias de algoritmos, no limitarse a cambiar k. Están diseñados, NO ejecutados: jerárquico Jaccard; k-medoids con diversas inicializaciones; mezcla Bernoulli/clases latentes; método de densidad si procede. Aceptar grupos difusos, ruido o ejes continuos si eso es lo que sostienen los datos.

## 5. Preguntas históricas/geográficas nuevas

Integrar en BR-02, conectada con BR-01:
1. ¿Cuánto del repertorio se parece a los paisajes que Ross conoció, en particular Alaska? Hace falta una referencia geográfica comparable y regiones de contraste; la semejanza no demuestra causalidad biográfica.
2. ¿Existen testimonios localizables sobre qué quiso expresar y cómo se sentía al crear una obra? No usar nieve/oscuridad como etiquetas de tristeza.
3. ¿Cómo adaptaríamos su lenguaje a otra región del mundo? Elegir región, ecosistema y relieve; no tratar un país como un paisaje único. Es un escenario creativo contemporáneo con supuestos explícitos, no una predicción identificada de una vida alternativa.

## 6. Nueva pregunta obligatoria de PCA

**Si hiciéramos PCA sobre los datos, ¿qué interpretación tendría cada vector?**

Registrada como subpregunta pendiente de BR-09, conectada con BR-07. No se ha calculado ningún PCA: no se conoce todavía el significado empírico de PC1, PC2 o los demás componentes.

Cada dirección es una combinación ponderada de etiquetas; cada episodio recibe un score al proyectarse. La interpretación requiere pesos, ejemplos de ambos extremos, varianza explicada y estabilidad. Puede haber contrastes entre tipos de paisaje, gradientes de cantidad de etiquetas o efectos de codificación; son posibilidades, no hallazgos.

Comparar centrado vs estandarizado, etiquetas auditadas vs 12 familias, y 381 vs 378 episodios. En variables binarias estandarizar aumenta el peso relativo de motivos raros. No incluir identificadores/autoría/temporada como si fueran objetos del paisaje. Quitar constantes y auditar redundancias.

Direcciones, scores, autovalores y cargas son objetos distintos. Signo arbitrario; ortogonalidad no es independencia; varianza no es valor artístico. Autovalores cercanos pueden impedir interpretar vectores aislados de forma estable. No forzar nombres en todos los ejes. Comparar también con MCA si aporta una sensibilidad adecuada a categorías binarias.

Protocolo, contraste independiente y visualizaciones: [PCA_DESIGN.md](../research/PCA_DESIGN.md).

## 7. Qué se verificó y qué sigue pendiente

Histórico de QA: 42 tests del episodio + 6 compartidos reportados como PASS; siete archivos numéricos replicados idénticos; Fisher contrastado con scipy para 66 tablas. Son verificaciones numéricas/estructurales; no validan arte ni anotación.

En la actualización editorial del 25 se regeneró la guía y pasaron los 42 tests del episodio. Se comprobó que la sección de resultados posterior a la introducción quedó idéntica. Después se vio el contexto renderizado en navegador en el lector local y se publicó el lector privado, versión 2. Esta inspección fue limitada: no certifica QA completa a 360/1280, todos los gráficos, teclado, todos los checkpoints ni anotaciones independientes. QA.md conserva el historial anterior y debe reconciliarse con estas comprobaciones concretas sin borrar sus límites.

HF-00/HF-01 documentan fases anteriores retrospectivamente; HF-02 conserva decisión pendiente. Los cálculos O2 anteriores al protocolo humano se preservan con publicación retenida. El feedback de JC orienta la investigación pero no aprueba la guía global ni autoriza audiovisual. No simular respuestas o fechas humanas.

No se han ejecutado después del reenfoque: generalización controlada de asociaciones, ampliación multialgoritmo, PCA, atribución emocional ni escenario geográfico con validación.

## 8. Entrega y preferencias que deben conservarse

- Siempre empezar por contexto humano/histórico interesante y verificado; JC no tiene por qué conocer la investigación.
- Pregunta → cómo → resultado/denominador → significado → límites → siguiente decisión. Definir siglas; explicar qué cambia entre versiones.
- Resumen al principio, buenas gráficas reales y explicación de cómo leerlas; no forzar sorpresas.
- Entregar HTML renderizado en https://bob-ross-laboratorio-jc.jcval94.chatgpt.site, no solo código GitHub, descarga o enlace sandbox.
- Site existente: appgprj_6b06e1c86c3481918c084933e7baaf69. Versión 2 publicada y acceso privado del propietario; el navegador sin sesión muestra inicio de sesión normal. No cambiar acceso ni crear otro Site equivalente.
- Reutilizar el lector y sincronizar la guía/figuras antes de entregar. El código científico vive en GitHub; el lector tiene su propio repositorio de fuente.
- Trabajar solo dentro del episodio y conservar los datos originales, manifests y resultados anteriores. No reconstruir informes literales ausentes como si se hubieran recuperado.

## 9. Orden propuesto para continuar

1. Confirmar main actual, leer AGENTS.md, este handoff, el reenfoque, diseño PCA, banco canónico y protocolo HF.
2. Diseñar una ejecución acotada: asociaciones → PCA/gradientes y comparación de agrupamientos; estos dos últimos pueden informarse mutuamente sin tomarlos como validación independiente. Documentar presupuesto, controles y criterio de cierre.
3. Revisar qué autorizaciones concretas cubre el feedback y qué gate humano permanezca pendiente. Preparar datos, protocolos y O1 pertinente sin detener trabajo autorizado por una confirmación general innecesaria; no promover O2/O3 ni aprobar HF por inferencia.
4. Ejecutar solo los diseños activados, conservar negativos y explicar las decisiones. Priorizar resultados interpretables sobre más algoritmos.
5. Actualizar guía y revisión humana con evidencias/figuras reales; publicarlas en el lector. Aprobar explícitamente Fase 1 antes de audiovisual.

Prompt listo para copiar: [PROMPT_NEXT_CHAT_CONTEXT_PCA.md](PROMPT_NEXT_CHAT_CONTEXT_PCA.md).
