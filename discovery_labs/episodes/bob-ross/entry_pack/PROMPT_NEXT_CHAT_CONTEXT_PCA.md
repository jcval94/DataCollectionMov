Continúa el episodio Bob Ross de AI Discovery Labs en https://github.com/jcval94/DataCollectionMov.

Lee primero:
1. discovery_labs/episodes/bob-ross/AGENTS.md
2. discovery_labs/episodes/bob-ross/entry_pack/HANDOFF_CONTEXT_ASSOCIATIONS_CLUSTERS_PCA.md
3. discovery_labs/episodes/bob-ross/research/REFOCUS_2026-11-25.md
4. discovery_labs/episodes/bob-ross/research/PCA_DESIGN.md
5. research/README.md y research/execution_registry.json dentro del episodio; el banco único entry_pack/questions_master.json + QUESTIONS_MASTER.md; el protocolo de human feedback y la skill compartida question-forge.

Objetivo: pasar de hallazgos preliminares a una investigación interesante y verificable para una clase de unos 45 minutos. No repitas análisis cerrados ni presentes diseños como resultados. Trabaja solo dentro de discovery_labs/episodes/bob-ross/, preservando el CSV y los artefactos anteriores. Comprueba main actual y usa ramas/PR para una nueva implementación científica; no fusiones sin revisión.

Estado confirmado:
- CSV: 403 episodios, 31 temporadas, 69 columnas; 381 sin invitados y 22 con invitados.
- Secuencia: no hay evidencia suficiente de evitación de repeticiones de los cuatro motivos estudiados tras corrección; esta línea está cerrada como prioridad con los datos actuales.
- Cabañas-invierno: 28 coincidencias frente a unas 12 bajo independencia, en 381 episodios; persiste al comparar dentro de temporada, sin identificar causa. Ya existen 66 parejas: partir de ellas, no venderlas como nuevo cálculo.
- Agrupamiento: tres registros con todas las etiquetas en cero forman su propio grupo para k=2..6. Cambiar distancia altera 179/381 asignaciones y retirar árbol 75/381; omitir una temporada mantiene la partición en las 31 pruebas. No hay estilos artísticos validados.
- La ampliación de algoritmos y PCA todavía NO están ejecutadas. Las sensibilidades O2 anteriores conservan estado pendiente de revisión humana; no inventes una aprobación.

Prioridades:
A. Generaliza BR-07: afinidades, evitaciones y excepciones entre motivos, controlando prevalencia, temporada, rareza, comparaciones múltiples y dependencias de etiquetas.
B. Amplía BR-09 con jerárquico Jaccard, k-medoids con varias inicializaciones, clases latentes Bernoulli y un método de densidad si procede. Compara estabilidad, cobertura y ruido; acepta que no haya grupos discretos defendibles.
C. RESPONDE LA PREGUNTA OBLIGATORIA: «Si hiciéramos PCA sobre los datos, ¿qué interpretación tendría cada vector?». Integra esta subpregunta en BR-09 sin crear otro banco. Distingue direcciones/pesos, scores por episodio y varianza. Compara centrado vs estandarizado, etiquetas auditadas vs 12 familias y 381 vs 378 episodios; prueba estabilidad y señal frente al nulo. Interpreta mediante motivos y episodios reales de ambos polos. No bautices componentes antes de medirlos ni fuerces significado en ejes inestables.
D. Conserva BR-02/BR-01: paisaje conocido de Alaska, testimonios sobre decisiones/experiencias y adaptación a regiones de otros países. Separa semejanza geográfica, emoción documentada y escenario creativo. No infieras sentimientos, enfermedad o causalidad desde las etiquetas.

Empieza con contexto humano e histórico interesante y verificado: militar/Alaska, técnica, programa/invitados, versiones físicas, enfermedad y legado. Después explica pregunta → método comprensible → cifras con denominadores → significado → límites → siguiente decisión. Evita siglas sin definir. No repitas toda la biografía en cada actualización.

Primero entrega un protocolo corto con orden, controles, presupuesto y criterios para cerrar cada rama; explicita qué puede ejecutarse con el feedback ya dado y qué decisión humana concreta siga faltando. Avanza en revisión, preparación y O1 pertinente dentro del alcance autorizado; registra cualquier bloqueo real sin pedir una aprobación general ya implícita en esta continuación. No promociones O2/O3 incumpliendo el protocolo humano ni supongas que la guía científica está aprobada.

Entrega resultados mediante HTML renderizado en el lector existente:
https://bob-ross-laboratorio-jc.jcval94.chatgpt.site
Reutiliza el Site appgprj_6b06e1c86c3481918c084933e7baaf69, conserva su acceso privado y sincroniza la versión antes de enlazar. No basta con enlaces a código GitHub o a HTML local. Incluye gráficas reales explicadas, sensibilidad e inspector de episodios; no uses pinturas sin verificar derechos. No inicies storyboard, voz o video.

Al terminar: resumen autocontenido, qué cambió respecto de la versión anterior, resultados negativos, decisiones y máximo tres preguntas necesarias para JC. Actualiza el handoff y deja artefactos reproducibles.
