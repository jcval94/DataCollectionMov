---
title: "Bob Ross — auditoría científica y visual"
lang: es
---

**Corte:** 28 de noviembre de 2026 · **Base inspeccionada:** `ed37bcbda1b8d98003fb0b9c4f5488b35e9cb9e9` (main) · **Estado:** auditoría documental y de figuras realizada; navegador completo y aprobación pendientes.

## 1. Antes de los números: ¿por qué investigar a Bob Ross?

La experiencia de Ross en la Fuerza Aérea y Alaska, el aprendizaje de pintura húmedo sobre húmedo y un programa televisivo de aproximadamente media hora conectan biografía, repertorio y restricciones didácticas. *The Joy of Painting* abarca 31 temporadas y 403 episodios en el archivo; 22 llevan el indicador de invitado. El caso *On a Clear Day* (1988) documentado en el Smithsonian distingue estudio, grabación y versión para el libro: una observación del CSV **no es un inventario de todos sus cuadros físicos**. Su linfoma y muerte en 1995 son contexto, no variables medidas en la tabla. El catálogo, la exhibición, la propiedad de los lienzos, la marca y los derechos de reproducción son cuestiones distintas.

Esta auditoría conserva el contexto y la procedencia del [brief histórico del 25-XI](../../CONTEXT_BRIEF.md) y sus [afirmaciones y límites](../../../entry_pack/CONTEXT_CLAIMS.md); no reabrió fuentes externas ni volvió a certificar fechas, exposición o litigios. Solo usa datos de etiquetas con atribución a Walt Hickey/FiveThirtyEight (CC BY 4.0), no imágenes de las obras.

## 2. Veredicto ejecutivo

Los cuatro informes son **reproducibles como documentos científicos exploratorios, no una guía final validada**. La apertura histórica de la guía es una fortaleza; su principal debilidad es que los datos más memorables están relegados a texto/JSON o una tabla larga, mientras se dedica una figura a una línea ya cerrada. Los números centrales concuerdan con el CSV y los resultados almacenados. La evidencia no permite afirmar estilos, emociones, paisajes reales identificados ni causalidad.

**Orden editorial recomendado:**

1. **La gramática de los paisajes:** cabañas–invierno (28 coincidencias frente a 11.96 esperadas, lift 2.34), seguida de contrastes entre familias ya medidos, en especial lago–río (3 frente a 42.64). Es la mejor puerta de entrada.
2. **Cuando el algoritmo aprende la codificación:** tres registros sin ninguna marca alteran el k de máxima separación; cambiar la distancia mueve 179/381 asignaciones. Es un experimento didáctico memorable sobre medición, no una taxonomía de arte. La sensibilidad de segundo orden ya calculada permanece retenida por HF-02.
3. **Cero repeticiones no significa evita repetir:** guardar el nulo como microejercicio, no convertirlo en la historia protagonista.
4. **Lo que aún no sabemos:** otros algoritmos, componentes principales (PCA), paisajes reales, colores, tiempos de creación, emoción y causas históricas. No simular sus resultados.

Se localizaron **8 apariciones de SVG, seis figuras únicas** (dos duplicadas byte a byte en la guía). Se rasterizaron todas a 920 y 300 px; la lectura visual de SVG aislados sí se realizó. El render integral de páginas a viewports 360/1280, interacción real y auditoría de accesibilidad completa quedan **NO VERIFICADOS**, por bloqueo descrito en §7. HF-00/01/02 siguen DRAFT, respuestas PENDING; la guía y el audiovisual no se aprueban aquí.

## 3. Dictamen por informe

| Informe existente | Qué funciona | Debilidad decisiva | Juicio y acción |
|---|---|---|---|
| [HF-00 v01](../../../human_feedback/HF-00/v01/report.html) — brújula | Resumen primero; n real, títulos duplicados, PERSON, ceros y dudas declaradas; distingue archivo de la investigación. | La comparación de conteos de motivos es fuertemente dependiente de tamaño (381 vs 22); cobertura agrupa estados muy distintos de fuentes. El resumen no explica 34 flags de autoría ni distingue 3,221 marcas vs 3,187 de otras etiquetas. | **Mejorar antes de reutilizar (P1)**: prevalencia y n/N, calidad de datos y matriz de incertidumbre por pregunta; conservar como evidencia histórica del punto de partida. |
| [HF-01 v01](../../../human_feedback/HF-01/v01/report.html) — primeros resultados | Nulo condicionado, corrección por comparaciones, tres filas de ceros, reproducción de siete artefactos documentada. No inventa decisiones humanas. | La asociación más valiosa solo aparece como una frase y JSON; no hay contraste visual cabañas–invierno. La figura con k=4 no demuestra visualmente el hallazgo para todos los k. El texto «filas vacías» puede sonar a pinturas vacías. | **Reenfocar (P0)**: añadir observado/esperado y lift con intervalo; convertir grupo de ceros en contraejemplo por k. Mantener secuencia como resultado inconcluso breve. |
| [HF-02 v01](../../../human_feedback/HF-02/v01/report.html) — decisión de profundización | Contrasta distancia, quitar árbol, exclusión de tres registros y omisión de temporada; reconoce revisión pendiente. | Silhouette sin explicación accesible; «0» en omisión de temporada no es un único ensayo comparable con cambiar métrica. Falta identificar el control de 64 etiquetas vs 12 familias, ARI y su intervalo condicionado. | **Mejorar (P0/P1)**: panel de perturbaciones separado más índice Rand ajustado (ARI); señalar explícitamente que los cálculos históricos de segundo orden están retenidos. |
| [Guía V4](../../../research_guide.v4.html) | Apertura histórica rica, referencias, 14 preguntas canónicas, solo tres rutas con cálculo, controles y un inspector de 381 IDs con fallback. | El resumen de lo aprendido queda tras ocho párrafos de contexto; la guía mezcla diseño y resultado en fichas, es extensa para 45 min, y cuesta descubrir asociaciones. Las gráficas SVG incrustadas se encogen en móvil; el inspector no persiste selección, no incluye invitados y no salta desde una figura. | **Reestructurar (P0)** con contexto breve + resumen visible temprano, escena de asociaciones, escena de medición y cierre; conservar banco como anexo desplegable. No promover BR-09-O2 ni crear otra pregunta canónica. |

**Criterio de prioridades:** P0 = riesgo de interpretación científica o pérdida del hallazgo principal; P1 = claridad, trazabilidad, accesibilidad o decisión metodológica; P2 = refinamiento editorial. No son aprobaciones ni modificaciones a los originales. La recomendación de HF-00 de conservar secuencia como ruta principal tiene sentido históricamente, pero quedó superada por el [reenfoque del 25-XI](../../REFOCUS_2026-11-25.md); conservar el historial sin presentarlo como recomendación vigente.

## 4. Inventario de figuras y revisión visual

Capturas siguientes son **rasterizaciones exactas de SVG aislados**, no capturas de navegador/HTML. Enlace `300 px` permite inspeccionar por separado el escenario de reducción. Las tablas y valores en el apartado 5 son verificaciones aritméticas sobre evidencia existente. No se generaron figuras de nuevos experimentos.

### F01 — HF-00: etiquetas frecuentes (BR-05; útil también para BR-08)

**Sustituir · P0.**

![SVG original de los conteos de motivos para anfitrión e invitados a 920 px. Las barras de anfitrión son inevitablemente mayores porque su N es 17.3 veces el de invitados.](evidence/HF-00-top_tags-920.png)

[Original a 300 px](evidence/HF-00-top_tags-300.png) · [SVG](../../../human_feedback/HF-00/v01/charts/top_tags.svg) · [Evidencia](../../../human_feedback/HF-00/v01/data/evidence.json).

- **Lo correcto:** escala desde cero, cifras directas, criterio top 12 reproducido (ordenado por conteo global; categorías no exclusivas), n de cada población en pie. Las 24 longitudes coinciden con datos.
- **Problema:** visualmente domina GUEST=0 incluso cuando la prevalencia es mayor entre invitados. Ejemplo: SNOWY_MOUNTAIN 98/381 (25.7%) vs 11/22 (50.0%); LAKE 131/381 (34.4%) vs 12/22 (54.5%). Diferencias descriptivas, **no** prueba de diferencias entre pintores. No cada invitado es independiente ni está plenamente identificado (solo 12/22 llevan flag de nombre).
- **Propuesta:** dot plot horizontal 0–100% con símbolos distintos, n/N al lado, nombres en español + etiqueta original en tabla, n de cada cohorte encima; puntos separados de conteos de volumen. Declarar top 12 por total bruto, TREE/TREES/subtipos no aditivos y grupo del anfitrión definido por GUEST=0. Si se quisieran inferencias poblacionales, habría que definir objetivo y modelo de dependencia; no poner IC automáticamente a un catálogo fijo.
- **Aceptación:** 12 filas, totales y porcentajes exactos (tabla en [verificación](evidence/numerical_checks.json)); lector reconoce que 11/22 supera 98/381 como tasa; símbolo + texto sin depender del color; no inferir superioridad.

### F02 — HF-00: cobertura de revisión (BR-11)

**Conservar concepto, mejorar · P1.**

![SVG original de cobertura de 54 registros: 17 revisados, 1 parcial, 36 pendientes.](evidence/HF-00-review_coverage-920.png)

[300 px](evidence/HF-00-review_coverage-300.png) · [Matriz original](../../evidence/source_claim_matrix.csv).

La figura muestra 17/54 (31.5%) revisadas, 1/54 (1.9%) parcial, 36/54 (66.7%) pendientes. Es cobertura de **registros**, no 54 fuentes independientes. La categoría residual «REVISADA» mezcla, entre otros, contradicción interna, esquema corregido, no identificado, enlace redirigido y antecedente no replicado. No equivale a 17 afirmaciones confirmadas. La leyenda lo advierte, pero el título «independiente» y el metadato genérico de FiveThirtyEight ocultan que la fuente es la matriz de afirmaciones.

**Propuesta/aceptación:** barra al 100% o tabla de tres categorías con n/N y desglose del estado original (sin inventar verificación), distinguir revisión de confirmación y enlazar matriz por claim. Añadir matriz de las 14 rutas por disponibilidad/permisos/cronología usando el registro canónico, no un supuesto score. La cobertura es calidad de fuente, no una figura adversarial de hipótesis de motivos.

### F03 — HF-01 y guía BR-14: adyacencias frente al nulo

**Conservar la evidencia, degradar a anexo docente · P2 de prioridad editorial; P1 de legibilidad.**

![Cuatro motivos con observado en rombo, expectativa en círculo y banda nula; ninguno está fuera del percentil de referencia para la población completa.](evidence/HF-01-sequence_null-920.png)

[300 px](evidence/HF-01-sequence_null-300.png) · [SVG HF](../../../human_feedback/HF-01/v01/charts/sequence_null.svg) · [SVG guía idéntico](../../figures/sequence_null.svg) · [Resultados](../../results/sequence.csv).

Buena gramática visual: forma + color, escala común, observado y referencia explícitos. Se comprobó geometría y valores. La banda gris tiene contraste aproximado 1.74:1 contra fondo; a pequeña escala es difícil distinguirla. El pie aclara que no es intervalo de confianza del efecto. Falta texto de interpretación y ajuste Holm (control del error por probar cuatro motivos) al lado de la marca; el gráfico completo usa 403 episodios/372 pares contiguos, no 403 pares.

**Propuesta/aceptación:** cuatro mini-paneles o tabla accesible con observado, esperado, banda nula 95%, p ajustado y denominador; control gris más oscuro con línea/extremos, no solo color. Comparar las tres poblaciones existentes sin ejecutar más lags ni motivos. El título debe responder «Cero repeticiones de océano es compatible con este nulo». En guía, 2–3 min antes de límites o anexo; **no** afirmar que se probó la ausencia de programación editorial. No reabrir esta rama salvo criterio del reenfoque.

### F04 — HF-01: tamaño de grupos k=4 (BR-09)

**Mejorar · P0.**

![Grupos de 236, 106, 36 y 3 episodios, el último formado por tres registros de ceros.](evidence/HF-01-empty_group-920.png)

[300 px](evidence/HF-01-empty_group-300.png) · [Asignaciones](../../results/cluster_assignments.csv) · [Grid O1](../../results/o1_results.json).

Cifras correctas (236/106/36/3 de 381 = 61.9%, 27.8%, 9.4%, 0.8%). A 920 px el grupo pequeño se ve, pero apenas; a 300 px se somete a una barra diminuta y etiqueta casi ilegible. «Vacías» es ambiguo. Figura k=4 no demuestra el patrón de todos los cinco k del texto; los grids guardados contienen siempre tamaño 3 y medoid S09E10. En k=4 comprobamos IDs exactos de ese grupo; no se guardaron aquí las asignaciones completas de todos los k.

**Propuesta/aceptación:** barras de tamaños con anotación del grupo de 3 (sin aumentar su barra artificialmente), más cinco filas k=2…6 y medoid/tamaño desde JSON. Mostrar S09E10/S15E04/S26E10 como tres filas de **67 ceros registrados, ausencia visual no verificada**; no llamarlas lienzos vacíos ni afirmar fallo de anotación como certeza. El alumno debe explicar cómo un grupo puede ser identificable por codificación sin representar un género.

### F05 — HF-02 y guía BR-09: silhouette (separación interna de agrupamientos)

**Conservar comparación, rediseñar · P0 de significado y móvil.**

![Barras de silhouette Jaccard con n 381 y 378 para k 2 a 6; el máximo cambia de 2 a 3.](evidence/HF-02-cluster_sensitivity-920.png)

[300 px](evidence/HF-02-cluster_sensitivity-300.png) · [SVG guía idéntico](../../figures/cluster_sensitivity.svg) · [Control histórico](../../progressive_results/br09_o2.json).

La escala tiene cero y representa valores de ambos grids correctamente. Esta figura apoya la sensibilidad central (misma distancia Jaccard, 12 familias; se retiran solo tres observaciones). Sin embargo, no explica que silhouette mide separación/cohesión interna (rango teórico −1 a 1), no certeza de estilo ni exactitud. El valor máximo 0.333 con k=2 (378+3) deja de ser el ganador al excluir ceros; 0.271 con k=3 (236+106+36) y ARI=1 con las asignaciones de k=4 en registros comunes. El margen respecto a k=4 sin ceros (0.258) es pequeño: no elegir un número «verdadero» de estilos. No hay IC de silhouette en esta evidencia y el cambio de universo impide leer la diferencia como efecto inferencial.

**Propuesta/aceptación:** pares de puntos/unir valores solamente por escenario, título de pregunta, eje «silhouette media (−1 a 1; detalle 0–0.4)» y k = número de grupos, marcas sólidas/huecas, anotación del máximo y n. Debe declarar que es comparación exploratoria de un único algoritmo heurístico; la figura y sus datos de segundo orden no se promueven hasta HF-02. Separar como panel de sensibilidad restringido, no prueba de estilos.

### F06 — HF-02: cambios de asignación con correspondencia de etiquetas

**Sustituir visualización, conservar datos · P0.**

![Barras de cambios de grupo, 179 por cambiar distancia, 75 al retirar árbol y cero al omitir temporada.](evidence/HF-02-assignment_changes-920.png)

[300 px](evidence/HF-02-assignment_changes-300.png) · [Asignaciones](../../results/cluster_assignments.csv) · [Omisiones](../../progressive_results/leave_one_season_out.csv).

Las longitudes y conteos son fieles. Verificamos matching óptimo entre los cuatro nombres, no comparación literal. 179/381=47.0% y 75/381=19.7%, pero «omitir una temporada» representa **31 reajustes**, cada uno reasignando todos los 381, no una corrida ni clasificación validada fuera de muestra. Una barra de cero sola oscurece esta diferencia. ARI Jaccard–Euclídea=.109 (intervalo bootstrap condicional .069–.163 de particiones fijas), sin árbol=.575; 12 familias vs 64 etiquetas=.308, ARI=1 en cada omisión. ARI ajusta coincidencias de pares por azar y no es porcentaje de cambios. Los valores de ARI de distancia y árbol se recalcularon de las asignaciones; la sensibilidad a 64 y los 31 reajustes solo se contrastaron con sus resultados guardados.

**Propuesta/aceptación:** panel A dos dot plots de % cambiado con n/N y una matriz 4×4 de transición ya disponible mediante IDs; panel B 31 puntos/tabla de ARI por temporada omitida; panel C ARI por representación/métrica, con intervalo **solo donde existe**. No comparar el cero de 31 corridas como un solo efecto; no convertir reproducibilidad respecto a la partición aprendida en verdad externa. Mostrar etiqueta «O2 histórica pendiente de revisión» y mantener gate.

### G01 — guía BR-07: tabla 2×2 cabañas/invierno

**Conservar tabla como alternativa; añadir figura principal · P0.**

La tabla de cuatro celdas es exacta, permite verificar n=381 y evita dependencia del color, pero necesita totales marginales (68 cabañas, 67 invierno) y texto de lectura. El relato actual menciona lift y OR sin traducir sus significados. No confundir CABIN–WINTER (etiquetas crudas) con las 66 parejas de familias (estructuras y nieve no son equivalentes).

**Aceptación:** visual observado vs esperado bajo independencia y expectativa condicionada por temporada distinta, más punto de lift e intervalo de bootstrap de temporadas. Tabla 2×2 con encabezados y totales; contador común de n. El intervalo de lift no es el nulo de permutación. Acompañar con un caso identificable solo por atributo/ID, sin fotografías no autorizadas.

### G02 — guía BR-07: tabla de 66 pares

**Conservar tabla completa, añadir mapa priorizado · P0.**

Tabla útil y transparente con FDR (tasa de falsos descubrimientos de Benjamini–Hochberg, BH), pero 66 filas escondidas dentro de un desplegable y ejes no comparables visualmente. Los datos CSV sí incluyen 2×2 y esperado, pero la tabla HTML solo muestra coincidencias/lift/q y columna compartida. Cero lift puede ser importante o mera escasez. No mostrar 34 q<0.05 como 34 hallazgos independientes o corregidos por temporada.

**Aceptación:** usar resultados guardados y una matriz divergente centrada en lift=1 (log-lift=0) con tratamiento explícito del cero (no log de 0 ni color infinito); tooltip/foco/tap + tabla con observado, esperado, n, lift, q BH, compartición y robustez disponible. Incluir exclusiones y no significativos; marcar SNOWY_MOUNTAIN como dependencia constructiva. Paquetes nuevos de asociaciones/atlas deben consumir los mismos resultados, no duplicar cálculos o bancos.

### G03 — guía: inspector de episodios

**Conservar y mejorar · P1.** No es gráfica, pero permite buscar contraejemplos. Selector nativo etiquetado, texto actualizado con aria-live y alternativa CSV cuando se deshabilita JS. El payload tiene 381 IDs únicos y sus números de grupo coinciden con las asignaciones originales (+1); faltan 22 invitados porque su universo es anfitrión. Informa etiquetas sin alinear, con lo que puede parecer cambio de grupo a quien no lee el párrafo. No hay mecanismo de persistencia/URL por ID, búsqueda avanzada ni enlace desde una celda del gráfico.

**Aceptación:** selección persistente por ID estable en atlas y módulos, mostrar origen/denominador, estado sin marcas y atributos; distinguir grupo original de etiqueta alineada explícitamente, acceso a CSV de lo filtrado. No inferir pintura ni autor visualmente validado. No exigir incluir los 22 en este inspector científico si no se ajustaron clusters sobre ellos; atlas debe declarar esos casos sin asignación.

## 5. Evidencia numérica e insights priorizados

Las cifras siguientes son verificaciones, cálculos descriptivos de presentación o citas de resultados **ya existentes**, no pruebas nuevas, con [salida JSON](evidence/numerical_checks.json) y [script](verify_evidence.py).

### P0 protagonista: una gramática del repertorio (BR-07, O1 parcial)

| Contrastación | Observado | Esperado bajo independencia | Lift (obs/esp) | Evidencia/alcance |
|---|---:|---:|---:|---|
| Cabaña + invierno (etiquetas crudas) | 28/381 | 11.96 | 2.342 | Fisher bilateral p=2.27e−7, permutación dentro de temporada p≈0.0001 (10,000 réplicas, resolución mínima); IC bootstrap de temporadas 1.795–2.895; sin 3 ceros lift=2.323. |
| Lago + río (familias) | 3/381 | 42.64 | 0.070 | q BH≈1.02e−22, asociación exploratoria; puede reflejar anotación/encuadre. |
| Río + cascada (familias) | 34/381 | 12.37 | 2.749 | q≈3.11e−13, soporte más alto que varios lifts mayores. |
| Mar + rocas (familias) | 20/381 | 6.87 | 2.911 | q≈1.85e−6; requiere controles propios. |
| Mar + sol (familias) | 10/381 | 3.39 | 2.949 | q≈0.00227, atractivo pero menos soporte. |
| Lago + mar / río + mar | 0/381 cada uno | 11.69 / 11.07 | 0 | q≈3.22e−6 / 5.07e−6; no implica reglas absolutas fuera del snapshot. |
| Mar + flores | 0/381 | 0.71 | 0 | q=1; una ausencia sin evidencia suficiente. |
| Montaña + nieve | 102/381 | 57.48 | 1.775 | Comparten SNOWY_MOUNTAIN por construcción; **no** hallazgo independiente. |

Cabañas aparecen en 68/381; invierno en 67/381. Entre los episodios con cabaña, 28/68 (41.2%) incluyen WINTER; sin cabaña, 39/313 (12.5%). La comparación explica el lift sin confundirlo con el OR=4.918. La expectativa condicionada por temporada es 13.14, no 11.96. Quedan explicaciones rivales de composición didáctica/ontología. **La asociación robusta de cabañas–invierno es la única de estos ejemplos con esos controles específicos almacenados**. Los demás son candidatos medidos dentro de las 66 parejas, no robustez confirmada. Un resultado más extremo no merece más protagonismo si se origina por etiquetas o bajo soporte. El mapa completo debe identificar n y q de todas las parejas, no elegir solo sorpresas.

### P0 sorpresa metodológica: tres filas cambian la solución (BR-09)

En 381 GUEST=0, tres IDs con 67 ceros (0.79%) explican un pequeño grupo en k=4 y el medoid de un grupo de 3 en el grid de cinco k. Comprobamos 4 grupos tamaños 236/106/36/3 y los tres IDs correspondientes. En el resultado previo retenido, el máximo de silhouette cambia al excluir estas tres filas (k=2 a k=3), y la partición de los 378 restantes con tres grupos coincide con el k=4 original restringido a ellos (ARI=1 guardado). **No demostrar que esas observaciones son erróneas**, ni que existen tres estilos. Cambio de métrica mueve 179/381, retirar árbol 75/381; omisión de temporada mantiene la partición en 31/31 reajustes según el CSV guardado. No hay validación humana de estilos; k-medoids es el único algoritmo de esta ejecución.

### P2 nulo honesto: repetición consecutiva (BR-14, O1 exploratoria)

| Motivo | Observadas | Esperadas | Banda nula 95% | p Holm |
|---|---:|---:|---|---:|
| Océano | 0 | 1.38 | 0–4 | .422 |
| Marco ovalado | 1 | 3.54 | 1–7 | .386 |
| Invierno | 6 | 9.69 | 5–15 | .386 |
| Cabaña | 9 | 10.00 | 5–15 | .437 |

Son 372 transiciones intra-temporada en 403 episodios; permutaciones de vectores completos dentro de temporada conservan prevalencias y coocurrencias y no mezclan temporadas. En anfitrión (330 pares) y anfitrión sin ceros (324) tampoco hay apoyo tras Holm; el menor p ajustado en esta última variante es .099. Banda nula ≠ intervalo de efecto; el criterio de H8 tampoco exige una conclusión de equivalencia. Los 30,000 vectores guardados existen y se verificaron sus cuantiles/p-valor, no se repitieron permutaciones. Cerrar como prioridad (no como refutación universal).

### P1 calidad de dato: archivo ≠ observación validada

- 403×69: 67 indicadores binarios, 3,221 unos incluyendo los 34 flags de autoría; 3,187 sin esos flags. 3 filas de 67 ceros, **sin nulos en CSV**, no sin contenido pictórico. 381 GUEST=0 + 22 GUEST=1; 12/22 con nombre en flags, no créditos completos. El conteo de 3,224/3,324 de antecedentes permanece sin reconciliar; no forzar la reparación para llegar a esos números.
- Dos títulos repetidos: join por EPISODE, jamás TITLE. Tres filas de ceros no distinguen ausencia visual, codificación incompleta o motivos no contemplados. La auditoría actual no permite decidir cuál.
- Para introducir prevalencias de árbol/invitados como contexto: TREE 345/381 (90.6%) anfitrión vs 16/22 (72.7%); SNOWY_MOUNTAIN (montaña nevada) 98/381 y 11/22. No extrapolar del catálogo a estilos o población futura. Si se agrega la familia arboles (TREE OR TREES), indicar claramente que la ontología tiene subtipos no excluyentes.

## 6. Narrativa, accesibilidad y plan de integración (sin tocar originales)

### Guía de aproximadamente 45 minutos

| Tiempo sugerido | Pregunta y experiencia | Evidencia/decisión |
|---|---|---|
| 0–6 min | ¿Cómo pintaba, por qué Alaska y por qué un episodio no es un lienzo? Apertura humana, tres tarjetas de lo aprendido con enlace a contexto extenso. | Conservar apertura documentada; no confundir etiqueta y contenido. |
| 6–21 min | ¿Qué se combina y qué se evita? Lectura conjunta de 28 observados y 11.96 esperados; comparar lago–río y mar–flores para aprender soporte. | BR-07: observado/esperado, heatmap, tabla; mostrar guardas de ontología, q e incertidumbre. |
| 21–34 min | ¿Puede un algoritmo inventar una categoría? Identificar los 3 IDs, variar k, comparar particiones y métricas. | BR-09 O1: disponible; sensibilidad histórica O2 solo como material de revisión, no promoción. Separar de futuras comparaciones algorítmicas y PCA. |
| 34–38 min | ¿Cero repeticiones prueba una decisión editorial? | BR-14: ejercicio de nulo, con cierre explícito. |
| 38–45 min | ¿Qué hace falta para identificar paisajes reales, separar influencia de Alaska vs técnica, o evaluar ejes/estilos? | Preguntas de fuentes y validación, no resultados de PCA, geografía o emoción. |

El banco de 14 fichas se conserva como biblioteca/apéndice; la primera ruta debe leerse sin dominar siglas. Definir O1 (primer orden exploratorio), O2 (profundización activable), HF (revisión humana), k, silhouette, lift, ARI, FDR y Holm en su primer uso. Cambiar el actual texto genérico «cómo/por qué/para qué» copiado en cada HF por explicación específica de la figura y una decisión humana concreta. Los HF ya incluyen resumen, antes/ahora, pregunta acotada, atribución y limitaciones: conservar. Su presentación de estados y conclusiones debe diferenciar «resultado verificado en los datos disponibles», «artefacto reproducible», «robustez exploratoria» y «aprobación humana». HF-01 menciona BR-07 en texto pero no en `question_ids`, que solo incluye BR-09 y BR-14: corregir en una versión nueva, no en v01.

### Accesibilidad y visualización transversal

| Observación inspeccionada | Riesgo / apuesta verificable | Criterio de aceptación en integración |
|---|---|---|
| HF: `.chart-scroll{overflow-x:auto}`, `img{min-width:640px}`, contenedor enfocable | A 360 px con márgenes, aproximadamente 288 px de papel útil: exige scroll horizontal; la imagen no se refluye. Teclado del contenedor no probado. El foco CSS específico cubre links/botones/summary, no región. | Figura apilada al ancho disponible o alternativa de tabla con celdas legibles; indicar scroll si inevitable, región nombrada, foco visible, flechas/teclado y gesto de swipe probados. No overflow de página. |
| Guía: `img{max-width:100%;height:auto}`; detalles/padding; `.scroll table{min-width:520px}` | Las figuras 900×400 se encogen; a 300 px, 13 px originales pasan a ~4.3 px; en ficha anidada serán aún menores. La tabla ancha desplaza localmente y no tiene etiqueta/tabindex específicos. | 360×800 y 1280×900, marcas y textos legibles sin zoom forzado; texto de leyenda fuera del SVG y tabla semántica en viewport; 200% zoom sin recorte. |
| Colores de datos #225d69 y #a7482f, fondo #fff/#fffdf8 | Contrastes calculados aproximados 7.40/5.82 en blanco y 7.28/5.72 en crema; la banda nula #b7c6c2 es 1.74:1, rejilla #e1e5df 1.25:1. Marcas esenciales de banda deben ser distinguibles. | Banda/contorno y marcas críticas ≥3:1, labels ordinarias ≥4.5:1; encodings redundantes (forma/patrón/texto). Prueba de colores y daltonismo en navegador, no certificación WCAG por cálculo aislado. |
| SVG con title/desc y alt en IMG; HF usa alt equivalente al título | El título no resume dato, dirección ni límite; para img externo el lector no tiene por qué exponer el desc del SVG. El supuesto «tabla alternativa» es JSON crudo en pre, especialmente largo en HF-02. | Alt breve con patrón y unidad, descripción/caption específica, tabla HTML con caption, headers/scope, CSV enlazado y JSON técnico subordinado. |
| Guía: selector nativo, aria-live, detalles nativos, enlace salto, reduced-motion | Buena base de semántica, pero interacción, lector de pantalla, foco y orden real no probados. | Pruebas con teclado Tab/Enter/Espacio/selector, foco perceptible, cambio anuncia ID y atributos, acceso por tap, fallback sin JS, opciones de retorno/reset. |
| HF: metadata compartida de forma indiscriminada (unidad, baseline, incertidumbre iguales en todos los gráficos) | Mezcla unidades y controles; review_coverage atribuido genéricamente a FiveThirtyEight; los flags QA true de procedencia/incertidumbre no prueban calidad específica. | Cada chart_id con población, unidad única, n, denominador, fuente/datos/código, referencia, incertidumbre pertinente o explicación de no aplicable, alt, permisos y pruebas específicas. |
| Guía: estados O1/diseño y sección de resultado BR-09 O2 legado visible rotulada pendiente | La redacción advierte el gate, pero un alumno puede confundir cálculo visible con conclusión aprobada. | Diferenciar material de revisión del recorrido final; no usar sensibilidad O2 como contenido final validado. Gate y versión explícita en cualquier nueva publicación. |

### Cola de trabajo para integrador

| Prioridad | Acción | Dependencia / criterio de salida |
|---|---|---|
| P0 | Añadir figura de cabañas–invierno + mapa de las 66 asociaciones y ejemplos adversariales | Consumir artefactos BR-07 únicamente; heatmap con baseline/soporte/q, etiquetas compartidas, cero; vincular módulo associations y atlas, sin nuevo cálculo de hipótesis. |
| P0 | Sustituir «filas vacías» en futuras versiones por «registros sin marcas positivas», agregar grid de tamaños y ejemplos | IDs exactos y n, no declarar error anotacional; preservar v01. |
| P0 | Separar sensibilidad histórica (figuras F05/F06) del arco enseñable hasta revisión HF-02 | Mostrar cambios/ARI/31 reajustes con unidades propias; no activar O2/O3 ni indicar aprobación. |
| P0 | Render real de todos los informes a 360/1280 antes de publicar (ver §7) | Capturas con marcas, lectura y controles; sin scroll de página; registrar fallos en audit log y nunca marcar QA no probado. |
| P1 | Normalizar frecuencia de anfitrión/invitados; cobertura con estados originales; alt y tablas semánticas | Datos de §5, fuente/denominador específicos; controles de visualización de la skill. |
| P1 | Portar inspector persistente y mejorar recorrido de la guía | Integración única con módulos atlas/clusters/PCA sin duplicar datos ni mostrar resultados futuros. No hacer cambios en el lector desde este PR. |
| P2 | Conservar secuencia como microejercicio; actualizar recomendación vigente separada de HF históricos | Cerrar BR-14 como prioridad. No eliminar la evidencia negativa. |

**Faltantes que NO deben rellenarse con imágenes o gráficas simuladas:** prueba de distintas familias de algoritmos, PCA y su interpretación/estabilidad (diseño existente), fuentes geográficas comparables/identificación de paisajes reales, licencias, validación de anotaciones, aprobación explícita de la fase científica. Integrar propuestas de módulos en versiones nuevas de checkpoints cuando corresponda, no editar las anteriores.

## 7. Qué se comprobó realmente y qué no

| Comprobación | Estado de esta auditoría | Evidencia |
|---|---|---|
| Integridad CSV y resultados | REALIZADA, coincidencia | 403 filas, 67 indicadores, 3,221 marcas, IDs y hashes; hashes de salidas O1/O2, inputs/outputs guía; metadatos y paquetes HF concordantes. |
| Verificación numérica independiente de figuras | REALIZADA, coincidencia | 66 tablas 2×2, esperado/lift y BH de p guardados; 12 combinaciones secuenciales y cuantiles/Holm de 30,000 nulos guardados; matching y ARI de asignaciones k=4; geometría SVG. No volver a ajustar modelos ni certificar bootstrap/p-valores Fisher de cero en esta sesión. |
| SVG aislados a 920 y 300 px | REALIZADA, con riesgos | Inkscape 1.4; [capturas en evidence/](evidence/) revisadas visualmente: texto miniaturizado a 300 px, resoluciones no equivalen al viewport del HTML. Copias SVG de guía byte a byte iguales; PNG de ambas apariciones preservados. |
| Estructura HF | REALIZADA, PASS draft | `validate_human_feedback.py --checkpoint …` (tres, sin --ready). No prueba verdad de claims ni aprobación. |
| Estructura guía | REALIZADA, PASS_STATIC_ONLY | `node research/qa_guide.cjs`: 14 fichas, 64 referencias/anchors, sintaxis JS, 381 IDs. Inspector payload cruzado con asignaciones. No sustituye interacción real. |
| HTML en escritorio 1280 / móvil 360 | **NO VERIFICADO** | Falló Playwright: /usr/bin/chromium existe como wrapper pero no existe /usr/lib/chromium/chromium; descarga del shell de Chromium devuelve HTTP 403. La extensión Browser requiere contexto originario no disponible. Cloud Browser abrió el lector y devolvió «Sign in required / Log in to access». No se inició sesión ni se cambió acceso, permisos o publicación. |
| Teclado/tap, zoom, lector de pantalla, color en dispositivo, errores consola, carga navegador/offline, exportación/interacción | **NO VERIFICADO** | Análisis estático del HTML/CSS y rasterización aislada únicamente. Se deja [script reproducible](render_audit.py) listo para ejecutar en entorno con navegador, no se presenta como probado. |
| Fuentes externas, imágenes, revisión de anotación, nuevas O2/O3, aprobación HF-02/Fase 1/audiovisual | **FUERA DE ALCANCE / PENDIENTE** | No se hicieron experimentos ni nuevas verificaciones de derechos. No se cambió el registro ni el lector. |

La auditoría queda **DRAFT** en el contrato de módulos por QA de navegador pendiente; esta etiqueta no invalida las verificaciones efectivamente realizadas. No se modificaron flags `mobile_checked`, `desktop_checked` ni `keyboard_checked` de los checkpoints originales.

## 8. Reproducción y alcance

Desde la raíz del repositorio:

```sh
A=discovery_labs/episodes/bob-ross/research/visualization/hf-audit
python "$A/verify_evidence.py"
python -m unittest discover -s "$A/tests" -v
# En entorno con Inkscape (solo SVG, no prueba de HTML):
bash "$A/render_svgs.sh"
# En entorno con Chromium + Playwright (prueba integral pendiente):
CHROMIUM_PATH=/ruta/a/chromium python "$A/render_audit.py"
```

Ver [manifest.json](manifest.json), [evidence/numerical_checks.json](evidence/numerical_checks.json), [evidence/qa_log.json](evidence/qa_log.json) e [index.html](index.html) (vista estática de revisión; no publicada). La fuente fijada por los HF es un commit histórico de generación distinto a la base de inspección; la clonación superficial no incluye ese objeto. La verificación se hizo contra los bytes actuales fijados por hashes y contenidos del commit indicado arriba, no contra un checkout de aquel objeto histórico.

No se reconfigura el lector web, no se fusiona PR, no se modifican `human_feedback`, `research_guide.v4.html`, bancos, experimentos, permisos ni estados. Un integrador decidirá las nuevas versiones futuras. La auditoría no incluye nuevos gráficos de resultados: las capturas son únicamente los SVG originales y su inventario.
