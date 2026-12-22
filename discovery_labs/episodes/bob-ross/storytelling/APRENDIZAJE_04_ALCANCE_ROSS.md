# APRENDIZAJE_04_ALCANCE_ROSS · ¿Quién vive en sus paisajes?

**22 dic 2026 · alcance propuesto, no informe científico aprobado.** Ross aprendió a pintar mientras servía en Alaska y enseñó óleo húmedo sobre húmedo en televisión. A veces invitaba a otros pintores. Una misma obra podía tener versiones de ensayo, televisión y libro. Aquí observamos marcas de episodios, no cada pincelada ni cada lienzo. [Contexto y fuentes](../research/CONTEXT_BRIEF.md) · [Tu montaje de doce minutos](APRENDIZAJE_03_MONTAJE_R02.md).

## 1. La fogata y los caminantes (6 · 5/5)

La pista funciona. Solo hay **1 de 403** fichas con PERSON=1: *Campfire* (S03E10), con FUEGO y PERSONA marcados. Cinco años después la ficha de *Morning Walk* (S17E11) marca sendero, niebla y árboles; PERSON=0. [El canal oficial de la fogata](https://www.youtube.com/watch?v=L5bXkI0-pEg) describe un vaquero junto al fuego. [El canal de Morning Walk](https://www.youtube.com/watch?v=pSvgNkQdR2Y) identifica el episodio, y [un reportaje de 2019](https://www.wral.com/archive/18506890/) describe a dos visitantes que caminan por el bosque. La [entrevista a Annette Kowalski en FiveThirtyEight, copia del artículo de 2014](https://andyborne.com/math/StorageForFreebies/TinyLibrary/Art/bob-ross.pdf#page=9) recuerda las mismas dos escenas, aunque el recuento tabular publicado es uno. El contraste distingue **persona marcada** de **persona descrita**; no sabemos quién encendió el fuego.

| Episodio | PERSON | PORTRAIT | GUEST | Marcas positivas completas |
|---|---:|---:|---:|---|
| S03E10 | 1 | 0 | 0 | BUSHES, DECIDUOUS, FIRE, LAKE, PERSON, TREE, TREES |
| S17E11 | 0 | 0 | 0 | DECIDUOUS, FOG, PATH, TREE, TREES |

También hay **3/403** PORTRAIT=1, todos GUEST=1 y PERSON=0: [Indian Girl, Ferne Sirois](https://www.youtube.com/watch?v=2uXMx8Kjs8I), [Portrait of Sally, Ben Stahl](https://www.youtube.com/watch?v=MHJB0IBnuD4), [Contemplative Lady, John Thamm](https://www.youtube.com/watch?v=gnp6WE7Ql-s). Los créditos se cotejaron con las descripciones oficiales. Entre 381 fichas sin marca de invitado, 1 PERSON, 0 PORTRAIT. No son un censo de seres humanos ni una auditoría completa de autores; S29E06 ya es una excepción de autoría documentada.

**Estado:** recuento verificado, títulos y fuentes contrastados; caminantes corroborados documentalmente, **no por observación directa de un cuadro o fotograma en esta tarea**. No recuperé marcas de tiempo fiables; el manifest deja timestamp=null y observed_frame=false. Antes de usar el contraste audiovisual, localizar ambos momentos por visionado autorizado, registrar versión y tiempo, verificar el mismo lienzo y permisos. No se descargó ningún medio. Si no se puede, mostrar las fichas y citar el reportaje, no dibujos presentados como originales. Figura: tarjetas con marcas registradas vs descripciones, con el recuento global y los tres retratos aparte. No cuantificar subregistro a partir de dos ejemplos elegidos.

## 2. Trece lugares más (5 · 4.8/5)

**Chismecito que cambia la premisa:** en 1994 Ross sí preparó cuadros para una serie 32 que no llegó a grabar. En 2024 Nicholas Hankins llevó al público una continuación basada en trabajo que dejó Ross. [Avance de American Public Television](https://www.youtube.com/watch?v=Aoxot0CxTYQ) · [Serie en PBS](https://www.pbs.org/show/the-joy-of-painting-with-nicholas-hankins-bob-ross-unfinished-season/). [AP](https://apnews.com/article/cd50203eb6b3cf4f1893364cfae472be) distingue siete cuadros completados por Ross para aquella serie; la nueva serie tiene trece episodios, según [Cineverse](https://s202.q4cdn.com/484194886/files/doc_news/The-Joy-of-Painting-with-Nicholas-Hankins-Bob-Ross-Unfinished-Season-Comes-to-Cineverses-The-Bob-Ross-Channel-on-February-3-2025.pdf). No son trece grabaciones de Ross. Esto no cambia tu nota ni obliga a una nueva trama. Da una comparación potencialmente fascinante para más adelante, sin contaminar el experimento.

La prueba que propongo: anticipar la distribución de los 29 motivos de la temporada 31 mirando solo temporadas 1–30. ¿Gana un modelo que combina los hábitos recientes con los históricos sobre copiar la temporada anterior y sobre el promedio histórico? Si no gana, mostramos por qué es difícil y hacemos una temporada imaginaria **curatorial**, no una predicción. Si gana, todavía no conocemos el orden, colores, pinceladas ni decisiones de Ross. Quedan congelados el modelo, los cortes, dos baselines, el error y criterios de éxito. [Protocolo temporal listo para T25](../research/t23/PROTOCOLO_TEMPORADA_32.md).

**Estado:** grano 31 × 13 verificado, diseño pendiente de permiso; no se leyó el error ni se ajustó un modelo. Figura: recuentos previstos/reales por motivo y error por temporada frente a las referencias, no retratos de una serie supuestamente real.

## 3. El espacio multidimensional (3 · 4.5/5)

«¿Hacia cuál? —Hacia todas». Se conserva el [diálogo original y su figura](APRENDIZAJE_03_DECISION.md) sin reescribirlo. Un paso en la dirección montaña, otro en nieve; un punto por ficha. Girar la dirección de proyección, no mover los puntos. [Esquema didáctico existente](direcciones.svg), no representa las 381 fichas reales.

**Inventario BR-09 / análisis de componentes principales (PCA).** En [auditoría archivística](../research/visualization/pca/audit/README.md), la versión de 12 familias estandarizadas reporta 20.9% de varianza para el contraste costa ↔ árboles/montaña/nieve y 15.9% para río/cascada ↔ lago/mar. Son candidatos documentados de PR #20, no resultados aceptados, ni dos estilos confirmados. Cambiar la escala, las redundancias y las tres fichas de ceros puede cambiar esos ejes. 381 sin flag GUEST, sensibilidad 378. No asignar Alaska, tristeza o intención a un polo.

- **Existe en Git:** CSV, diseño [PCA_DESIGN](../research/PCA_DESIGN.md), [auditoría y diagnóstico](../research/experiments/br09/RECOVERY.md), registro de cobertura con scores redondeados de cuatro decimales archivados en el HTML histórico, pesos dominantes y espectro, [diccionario reducido y preflight](../research/visualization/pca/audit/HANDOFF.md), [visor PLAN_ONLY](../research/visualization/pca/README.md). Se puede reconstruir estructura y lectura de artefactos archivados, no verificar las matrices originales completas.
- **Faltan:** 43 derivados originales señalados en el manifiesto histórico; direcciones/cargas y scores completos, réplicas y nulos, huellas sin bytes no prueban recuperación. No fusionar el PR #20 ni ejecutar su runner multifuncional. Primero verificar originales si aparecen; si no, pedir autorización para cálculo aislado.
- **Prueba mínima condicionada:** aplicar [protocolo PCA congelado](../research/visualization/pca/audit/PROTOCOL.md): 8 variantes históricas y 8 de redundancia reducida; centrado/estandarizado; 381/378, contraste independiente SVD vs eigendecomposición, nulo por temporada y bootstrap de estabilidad, signos y subespacios, recuento de etiquetas como rival. Tomar los umbrales ya definidos, no elegir un eje más bonito después. Mantener sensibilidad sin marco como condicionada según protocolo. Presupuesto y semillas de ese protocolo, sin API; no promover MCA ni clusters nuevos. Especificación para T25, no corrida.
- Figura principal: proyección con ejes y pesos dominantes tras revisión; figura adversarial: sensibilidad escala/diccionario y cantidad de marcas; inspector de ambos extremos, centro y contraejemplos con ID y atributos. Si ejes no resisten, enseñar solo la geometría didáctica (o subespacio si se verifica).

**Estado:** provisional. Ninguna nueva PCA, ajuste, simulación ni publicación.

## Una sola revisión de alcance para JC

Tus votos de las dos rondas permanecen, incluyendo voz/reconocimiento (10 · 4.6/5), que queda como juego sin afirmar acierto medido. No retomamos el relato descartado del lago ni se abre otra ronda. Para T25 recomiendo **autorizar solamente** las dos comprobaciones acotadas: (A) temporada 31/escenario 32 bajo el protocolo fijado, y (B) PCA reducido con controles ya descritos. La fogata/caminantes se sostiene con el contraste documental y de fichas, pendiente tiempo/permiso de cada reproducción. ¿Autorizas A y B, solo A, solo B, o ninguna? Registrar decisión por revisión exacta antes de cualquier ejecución. Esta revisión de alcance no equivale a aprobar resultados, guía científica, guion o multimedia.

### Cómo apliqué las skills

- **Lenguaje de los datos:** se reutiliza el [vocabulario](APRENDIZAJE_01_LENGUAJE.md) (dar compañía a un árbol, dirección en que vive una montaña). Son paráfrasis y metáforas, no citas reconstruidas; marcas PERSON/FIRE no son palabras de Ross. El contraste nace de sus objetos narrativos.
- **Primer espectador:** conservé las preguntas y los votos, motivos de selección, promesa comprensible sin siglas y salida negativa útil; no repetí la ronda ni convertí una nota en permiso.
- **Question Forge:** vinculé las extensiones solo a BR-14/03 y BR-09; método seleccionado del catálogo, contraste estadístico independiente, resultados condicionales, sin editar el banco.
- **Scientific Visual Storytelling:** figura principal y rival más inspector propuestos con población, comparación, procedencia y límite; el esquema existente es didáctico. No hay visualización cuantitativa nueva ni afirmación de QA visual real.

[Manifest de evidencia y hashes](../research/t23/manifest.json) · [validación reproducible](../research/t23/check_t23.py). Los enlaces externos son referencias, no licencias.
