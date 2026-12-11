# AI Discovery Labs: de una idea a dos guiones

**Empieza aquí si todavía no hay dataset, análisis ni guion.** Esta es la receta actual para convertir una pregunta en una **guía científica reproducible** y, después de aprobarla, en un **guion hablado para video con storyboard**. El video renderizado es una fase posterior y no forma parte de este recorrido.

> **Ruta:** tema → aprendizaje del presentador → E1: puntuar preguntas → investigación y guía científica → E2: puntuar hallazgos y contexto → elegir trama y escribir → E3: retención y ojos frescos → guion/storyboard aprobado → clips al final. [Qué se evalúa y cuándo repetirlo](shared/EVALUATION_GATES.md).

| Entregable | Para quién y qué resuelve | Señal de que está listo |
| --- | --- | --- |
| **Guion científico** — guía `research_guide.html` más sus fuentes y resultados | Revisor, docente o lector que quiere entender **cómo se descubrió**, qué se comprobó y qué no. Puede servir de base a una sesión de 45 min; preparar una clase y escribir un video son salidas distintas. | El HTML abre y se puede revisar; las afirmaciones y figuras se reproducen; la aprobación formal refiere a una versión. |
| **Script del video** — locución palabra por palabra, más storyboard/HTML audiovisual | Público objetivo. Una historia que se puede escuchar sin haber leído el informe. Los visuales ayudan a entender la pista, el contraste o la consecuencia. | El oyente puede repetir la pregunta, el descubrimiento y su límite; cada afirmación vuelve a la evidencia; el texto y el storyboard tienen una revisión propia. |

## 0. Si no tienes nada: elige el episodio

1. Elige un tema provisional que le importe a alguien: una decisión, una escena o una idea popular que valga la pena entender. La pregunta formal llega después de que el presentador conozca el contexto.
2. Decide la ruta editorial. En un **Business Case**, escribe quién decide, qué opciones tiene y con qué indicador las compararía. En **Ayudar a México**, nombra a la población o territorio, el beneficio público y quién podría actuar. Pueden coexistir; mide el resultado operativo y el público por separado. También caben casos de divulgación.
3. Consulta el [catálogo](../docs/CATALOGO_DATASETS_REALES.md) y sus [pruebas de acceso](../source_tests/README.md). Si la fuente no existe ahí, encuentra al productor y prueba una muestra real. Una página informativa no es una descarga; acceso no equivale a licencia.
4. Anota la unidad por fila, la población, periodo, cobertura, relación con la decisión y principal cosa que los datos **no** pueden mostrar. Si ninguna fuente sirve, reduce la pregunta o deja constancia de lo que falta; todavía no hay caso listo.

**Salida:** ficha provisional con tema, audiencia, decisión, fuente candidata, evidencia de acceso y límite. Pasa primero por aprendizaje; luego se escriben las preguntas y se diseña el paquete.

## 0.5. Aprendizaje del presentador, antes de formular preguntas

Después de elegir el tema provisional, **pero antes de definir o congelar preguntas**, Jake prepara y comparte el contexto para el presentador. Es una orientación apoyada en fuentes primarias, no un análisis para responder preguntas que todavía no existen. Se vale comprobar acceso, cronología y significado de la fuente; no buscar resultados para formular una pregunta retroactiva.

**El PDF y el audio cubren cuatro bloques, siempre antes de fijar preguntas:**

1. **Contexto esencial.** Entra por una escena, un dato curioso verificado o una decisión concreta. Cuenta solo la historia, cronología y vocabulario que ayudan a entender el tema.
2. **Lo útil del dataset.** Muestra qué representa una fila, qué variables importan, a quién y qué periodo cubre, y su principal punto ciego. Propón dos o tres usos concretos: qué compararías o qué decisión ayudarían a tomar y qué no se podría concluir. Son ideas para conversar, no preguntas fijadas ni resultados.
3. **Chismecito con fuentes.** Cuenta una o dos historias públicas que expliquen cómo vive el tema fuera de los datos: una anécdota documentada, un fenómeno cultural, una reacción pública o algo que se volvió viral. Señala de dónde salió; una publicación viral prueba que algo circuló, no que sea verdadero ni que represente a toda la sociedad. No incluir rumores personales sin respaldo.
4. **Polémicas recientes.** Cuenta qué detonó el debate, cuándo, quién sostiene qué y qué evidencia respalda cada postura. Parte de los últimos 12 meses, anota la fecha de corte y enlaza fuentes directas cuando existan. Distingue hechos comprobados, posturas y asuntos sin resolver; no des el mismo peso a afirmaciones con respaldos distintos. Si no hay una polémica reciente y pertinente que puedas verificar, dilo; no vendas una disputa histórica como noticia.

- **PDF legible en teléfono**, con enlaces directos a las fuentes y a imágenes o gráficas existentes. Si una gráfica aún no existe, no inventarla; enlaza la fuente o la muestra y marca el hueco.
- **Audio corto si hay voz adecuada**, con los cuatro bloques y referencias numeradas al PDF; no es la voz del episodio. Entregar también el MP3 descargable y, cuando el chat lo deje solo como reproductor, acompañarlo con un ZIP. Mantener ritmo ágil sin subir el tono; probar la decodificación completa. En Android, [VLC](https://play.google.com/store/apps/details?id=org.videolan.vlc) ofrece controles de velocidad y de posición fuera del chat.
- **Cuando el presentador esté orientado**, convertir su curiosidad en preguntas con Question Forge. Guardar la versión y fecha del banco **antes** de ejecutar la investigación. Las preguntas que aparezcan al ver datos se etiquetan exploratorias y versionan por separado; nunca se presentan como hipótesis previas.
- **Antes de ejecutar:** puntúa el potencial de cada pregunta (incluidas subpreguntas y rutas condicionales) usando solo pregunta y diseño, sin resultado ni estado. Guarda esta nota separada de la fuerza observada del hallazgo y de la factibilidad actual. Ver [rúbrica y ejemplo Ross](episodes/bob-ross/storytelling/QUESTION_POTENTIAL_V1.md). Una nota alta no autoriza ejecutar etapas bloqueadas.
- Tras investigar se puede añadir un repaso de hallazgos para el presentador antes del visto bueno, pero no sustituye el aprendizaje inicial ni cambia el orden.

**Material desechable, referencias duraderas.** No subir PDF ni audio personal al historial de Git. Para artefactos que sí se puedan compartir en el repositorio, usar un [artefacto de GitHub Actions](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/remove-workflow-artifacts) con retención de **7 días** (`retention-days: 7`), verificar su caducidad y compartir el enlace autenticado a la corrida. No cambiar la retención global. Si contiene notas privadas o derechos dudosos, entregar por el canal privado y no cargarlo al repo. Conservar solo fuentes, índice y receta que permiten reproducirlo. Retención del artefacto no equivale a privacidad.

## 1. Fase 0: construye el paquete de entrada

Crea `episodes/<slug>/` y sigue la [plantilla de entrada](shared/templates/ENTRY_PACK_TEMPLATE.md) y [START_HERE](shared/templates/START_HERE_TEMPLATE.md). Reutiliza componentes compartidos; no copies las skills ni el catálogo de modelos al episodio.

- **Fuente congelada:** guarda fecha, productor, URL y versión, archivo original o su referencia autorizada, hash, licencia, diccionario y cobertura. Separa **original**, **datos limpios** y **resultados**, de modo que otro agente pueda repetir el recorrido sin sustituir el insumo.
- **Muestra comprobable:** `sample_raw.csv` con 10–20 registros reales y variados cuando el contrato y los derechos lo permitan; `sample_features.csv` con las transformaciones de esa misma muestra. No usarla como estimación poblacional. Si no se puede copiar el recurso, documenta el bloqueo o el acceso permitido en vez de inventar filas.
- **Contexto humano:** `CONTEXT_CLAIMS.md` separa lo documentado, lo disputado y lo desconocido con fuente, fecha y afirmación. Lee al autor, institución o estudio original cuando esté disponible.
- **Preguntas y visuales, antes de ejecutar la investigación:** un solo `QUESTIONS_MASTER.md` y su `questions_master.json`. Usa [Question Forge](shared/skills/question-forge/SKILL.md), el [catálogo de modelos](shared/model_catalog/MODEL_SET.md) y el [contrato visual](shared/templates/VISUAL_DESIGN_TEMPLATE.md). Cada pregunta planea un modelo y un ejercicio estadístico distinto, su comparación de referencia y qué resultado la refutaría. No entrenes por defecto durante esta fase.
- **Traspaso:** `RESEARCH_PLAN.md`, prompts de investigación, `VISUAL_DESIGN.md` y `START_HERE_NEW_CHAT.md` dicen qué existe, qué falta, quién decide y cómo continuar. Sigue el [traspaso verificable](shared/templates/RESEARCH_HANDOFF_TEMPLATE.md).

**Puerta:** `ENTRY_READY_FOR_REVIEW` significa que el diseño se puede ejecutar. No significa que ya hay un resultado ni que se aprobó la ciencia.

## 2. Fase 1: investiga y construye el guion científico

1. **Abre con el mundo real.** Investiga el contexto, los datos y lo que ya se sabe (DR-A/B/C según [Deep Research](shared/templates/DEEP_RESEARCH_TEMPLATE.md)). Arranca el HTML con el problema humano, una escena o un hecho comprobado que explique por qué importa; luego presenta los datos. Usa [Scientific Visual Storytelling](shared/skills/scientific-visual-storytelling/SKILL.md) desde la exploración, no al final.
2. **Ejecuta solo preguntas autorizadas.** O1 es la pregunta inicial; O2 solo se abre si O1 medida y la síntesis de evidencia la justifican y hay autorización aplicable; O3 solo tras ejecutar O2 y revisar alternativas. No conviertas el plan en resultado. Conserva hipótesis descartadas y resultados nulos útiles.
3. **Pon a prueba lo que parece interesante.** Contrasta una explicación rival y revisa cambios de población, unidad, cobertura, definición o datos faltantes. Comprueba llaves, denominadores y fuentes. En el registro guarda afirmación, población, comparación, resultado, límite, versión y enlace a código o fuente.
4. **Redacta la guía.** En `research_guide.html`, ordena contexto → pregunta → evidencia → conclusión y límite. Responde **cómo lo comprobamos, por qué importa y para qué sirve**. Cada figura aclara una comparación y conserva unidad, fuente, incertidumbre y alternativa accesible. Los detalles técnicos, resultados secundarios y causas no probadas van donde el revisor pueda encontrarlos, no en el relato principal.
5. **Revisa y registra la decisión.** Usa los [checkpoints de revisión humana](shared/templates/HUMAN_FEEDBACK_CHECKPOINT_TEMPLATE.md): HF-00 prioridad/QA, HF-01 primeras respuestas, HF-02 decisión de profundizar, HF-03 robustez, HF-04 revisión y aprobación de la guía por versión. Comprueba el HTML abierto, figuras, enlaces, descargas, accesibilidad y permisos; mandar código HTML o pasar tests no reemplaza la prueba del lector.

**Cierre robusto:** congela fuentes, preguntas, resultados y límites; otro revisor reproduce cifras clave e intenta refutar las conclusiones que sostienen la historia. Aplica el [registro de cierre y reaperturas](shared/RESEARCH_REOPEN_POLICY.md): −2 por causa distinta que obligue a volver tras el cierre, +5 por un video final aprobado y entregado sin reabrir. Cada vuelta tiene un «Por qué se vuelve» y alcance mínimo. Cambiar el guion no reactiva la ciencia. Un error material jamás se oculta por el puntaje.

**Puerta:** para pasar a Fase 2 debe constar la aprobación explícita de la versión de la guía científica. Un PR fusionado, archivo visible, revisión técnica o conversación editorial no sustituyen esa decisión.

### Enlaces visuales obligatorios en cada reporte científico y guion

Poner los enlaces **junto a la afirmación o escena** donde hacen falta, no solo en una bibliografía. Un espectador o revisor debe poder pasar de «¿de qué habla?» a la figura, imagen o ficha exacta sin buscarla.

- **Reporte/guía:** enlazar la gráfica renderizada o su página y, cuando exista, enlazar el dato o cálculo que la reproduce. Probar apertura, legibilidad móvil, título, unidades y procedencia.
- **Guion:** cada bloque visual clave enlaza a la imagen, ficha de museo, foto de archivo o gráfico pertinente. Separar «referencia para mirar» de «recurso autorizado para editar». Si no hay fuente verificable, marcar «visual pendiente» y usar un diagrama propio claramente rotulado cuando resuelva la explicación. No enlazar HTML que solo muestra código.
- **Sin videos en esta etapa.** No buscar, descargar ni seleccionar clips para reportes, aprendizaje o guion preliminar. La dramaturgia se puede definir con fotos, gráficas y notas de pantalla.

## 3. Fase 2: convierte la investigación en un video que se pueda escuchar

**Antes de escribir:** recupera esta receta, `START_HERE_NEW_CHAT.md`, la guía aprobada y los perfiles editoriales del episodio, si existen. Si no constan, no improvises una segunda metodología ni escribas el guion formal. Define audiencia, duración, promesa y una pregunta principal con dos o tres incógnitas **solo si** tienen un desenlace comprobable o un límite honesto.

| Acto | Qué escribir | Qué tiene que pasar en pantalla o en la escucha |
| --- | --- | --- |
| **1. Curiosidad** | Gancho de unos 30–60 s: escena concreta, tensión y una pregunta que importe. | El público sabe qué está mirando y quiere saber qué pasó; no necesita una gráfica para entender el comienzo. |
| **2. Apuesta** | Da dos o más respuestas plausibles y deja elegir antes de revelar la primera respuesta. | Pausa breve, imagen o comparación que haga posible escoger. |
| **3. Primera evidencia** | Muestra la pista inicial más comprensible y qué sugiere. | Un objeto, registro, lugar o cifra con contexto; no una lectura de la tabla. |
| **4. Complicación real** | Algo de la evidencia estorba la primera explicación. | El público puede ver qué no encaja. Nunca inventar conflicto para retener. |
| **5. Descubrimiento** | Revela qué cambió al investigar y por qué importa para alguien. | Visual o ejemplo aplicado que muestre la idea en acción. Si ayuda, introduce un contraejemplo después de establecer la idea. |
| **6. Giro crítico** | Pon el propio descubrimiento a prueba con otra definición, comparación o excepción. | Muestra qué se sostiene y qué cambia; un giro puede confirmar el hallazgo, no tiene que desmentirlo. |
| **7. Conclusión humana** | Vuelve al arranque, responde qué sabemos y reconoce el límite. | Deja al público con una decisión, una pregunta nueva o una forma distinta de mirar lo que vio al empezar. |

**Primero puntajes; después trama.** Jake aplica la [rúbrica de puntaje intrínseco](shared/RESEARCH_FINDING_SCORE.md) a todos los hallazgos y materiales de contexto/aprendizaje, antes de elegir tesis, gancho, escenas o desenlace. Con esa cartera se proponen tramas y se elige cuál contar; no se recalibran notas para favorecerla. Guarda el manifiesto y el razonamiento de selección por separado. La priorización privada no abre la Fase 2 ni habilita producción sin aprobación científica.

**Apertura y desenlace:** aplica [Apertura de video](shared/skills/video-opening/SKILL.md) al diseñar el primer minuto, y [Desenlace de video](shared/skills/video-ending/SKILL.md) al escribir el último acto. Jake hace ambos pases, revisa que se paguen las promesas y luego se aplican retención y ojos frescos. El gancho va antes de la presentación de JC.

### Datos: la firma de JC

Cada script de video tiene un bloque identificado como **Datos**, dentro del acto donde la evidencia cambia la historia, normalmente descubrimiento o giro. Abre con **«Soy JC, maestro en ciencia de datos, y estos son los datos»**. Es la parte técnicamente más fuerte del video, no una lista de cifras: plantea una comparación que el público pueda ver, de dónde sale y qué no demuestra. Pon junto a la locución un enlace directo a la figura o imagen y otro al respaldo cuando sean distintos. Si hubo un modelo y de verdad ayuda a contestar la pregunta, explica en dos frases qué vio y qué intentó averiguar, con un ejemplo aplicado; deja siglas, fórmulas y resultados secundarios para la guía científica. Nunca añadas un modelo por llenar el bloque. En locución y pantalla escribe los números con cifras (por ejemplo, 381, 2 y 37). Si un contraste exige explicar el mecanismo estadístico para entender por qué importa, no recites el método en voz: muestra primero la transformación o comparación y su resultado concreto; el detalle reproducible va en la guía. Con modelos exploratorios, distingue el patrón que se puede mostrar de lo que no se validó: un eje útil no es un estilo descubierto ni demuestra que una representación sea mejor para cualquier tarea.

**Entrega de Fase 2:** locución completa que se pueda leer de corrido; storyboard con tiempos aproximados, imagen/acción y enlace visual junto a cada momento decisivo; fuentes, activos y permisos en anexo separado. Como rutas de trabajo se pueden usar `storytelling/video_script.md`, `storytelling/storyboard.md` y `storytelling/evidence.md`; son nombres sugeridos, no archivos ya existentes ni un nuevo estándar de validación.

**E3. Doble pase obligatorio antes de entregar un script al presentador (solo video):** registra por pieza «entra», «ajustar» o «fuera» con motivo y enlace a su tarjeta. Cambiar la trama no cambia las notas de pregunta o hallazgo. Si cambió la evidencia o la pregunta, aplica la [reevaluación acotada](shared/EVALUATION_GATES.md#cambió-algo-revisa-solo-lo-afectado).

1. Jake aplica [Revisión de retención](shared/skills/video-retention-review/SKILL.md) a la versión completa: gancho, ritmo, fricciones, momentos memorables reales, visuales y CTA comprobable.
2. Un revisor ajeno a la escritura aplica [Ojos frescos de audiencia](shared/skills/fresh-eyes-audience/SKILL.md) sin ver el informe ni la crítica anterior. Debe devolver de memoria qué se prometió, qué se demostró y qué acción se pidió. Un agente independiente es una lectura simulada, no un test de públicos.
3. Reescribir lo que bloquee la comprensión, duplicar la lectura de los fragmentos afectados y registrar versión, cambios y veredictos. No entregar en crudo ni maquillar un fallo con una nota media. Si el guion promete una descarga, verifica que existe antes de la entrega. Las ideas de momentos fuertes se pueden anotar al cerrar investigación sin aplicar estas skills a la guía científica.

**Control de calidad antes de pedir aprobación:**

- [ ] Una lectura en voz alta funciona para la audiencia: gancho al inicio, frases hablables, palabras comunes y ejemplos concretos; no hace falta leer un informe para seguirla.
- [ ] Se identifican los siete actos, la apuesta precede a la respuesta y las incógnitas se pagan o quedan explícitamente abiertas. El caso central no se rellena con hallazgos laterales.
- [ ] Un segundo revisor puede rastrear cada afirmación relevante, comprobar el giro y distinguir hecho, interpretación y duda. No se usa una crítica favorable para compensar una afirmación falsa.
- [ ] Cada imagen o gráfica tiene enlace probado, una función y estado de derechos. Si el recurso no se puede usar, hay una referencia rotulada o una alternativa legítima. Todavía no se buscan clips.
- [ ] Queda registrada la aprobación del script/storyboard específico. Sin ella no se graba, renderiza ni publica. No confundir este visto bueno con el de la guía científica.

### Quién hace qué y qué habilidad aplica

| Paso | Habilidad que usaría | Quién la aplica |
| --- | --- | --- |
| Elegir tema y verificar fuente | Integrar fuentes públicas: procedencia, muestra y licencia. | **Jake** propone y comprueba; el presentador decide el enfoque si hay alternativas. |
| Paquete y preguntas | [Question Forge](shared/skills/question-forge/SKILL.md): preguntas contrastables, banco único y prioridades. | **Jake** al preparar el episodio, o el agente que haga ese paso; Jake verifica el traspaso. |
| Investigación, gráficas e informe | [Scientific Visual Storytelling](shared/skills/scientific-visual-storytelling/SKILL.md) para comparaciones que se puedan inspeccionar; investigación documental para cronología, versiones y fuentes contradictorias. | **Jake** audita evidencia y enlaces; quien implementa el análisis deja código y resultados reproducibles. |
| Aprendizaje del presentador, antes de preguntas | Investigación documental para contexto social y polémicas, exploración de usos del dataset, edición PDF y síntesis de voz. | **Jake** prepara y comprueba el material; el **presentador** hace preguntas y explica el hallazgo con sus palabras. |
| Guion y storyboard | Receta de siete actos, Apertura de video, Desenlace de video y Scientific Visual Storytelling para el bloque Datos. | **Jake** arma y revisa el texto; un **revisor** distinto contrasta afirmaciones y comprensión; el **presentador** da el visto bueno de la versión. |
| Revisión del script | Revisión de retención y Ojos frescos de audiencia. | **Jake** hace retención; **otro revisor** hace ojos frescos. |
| Selección tardía de clips | Búsqueda multimedia específica, prueba técnica y verificación de derechos. | **Jake o el agente multimedia**, solo con lista de tomas concreta y aprobación aplicable. |

Las skills se leen y aplican en el paso indicado; no se cargan automáticamente por mencionarlas. Los agentes no sustituyen una decisión humana ni aprueban su propio guion.

### Traspaso al final: cuándo se obtienen los videos de apoyo

Solo cuando existan **guion concreto, storyboard revisado y lista cerrada de tomas**, y se cumpla la aprobación aplicable, buscar, verificar y descargar los clips necesarios. Por toma: propósito, escena exacta, fuente, duración útil, resolución, titular, condiciones de uso y alternativa. Si falta un clip o su uso no está claro, registrar el hueco, no llenarlo con un video sin relación. Obtener clips no implica autorización para renderizar o publicar.

## 4. Comprobaciones que ya existen

Desde la raíz del repositorio, sustituye el slug y la versión por archivos **reales**:

~~~bash
SLUG=mi-episodio
python discovery_labs/shared/validators/validate_entry_pack.py \
  --entry-pack "discovery_labs/episodes/$SLUG/entry_pack" \
  --guide "discovery_labs/episodes/$SLUG/research_guide.html"

python -m unittest discover -s discovery_labs/shared/validators/tests -v
~~~

Ejecuta el [validador de revisión humana](shared/validators/validate_human_feedback.py) con `--checkpoint <ruta-de-la-instancia>` y `--ready` antes de publicar una revisión completada; no sobre una plantilla vacía. Aplica los tests del episodio y del visor cuando existan. **Estos controles no juzgan si el guion engancha ni aprueban su contenido.** Si un control falla, se vuelve al paso que produjo el problema; se registra qué quedó bloqueado.

## 5. Referencia: Bob Ross, no una plantilla temática

El [episodio Bob Ross](episodes/bob-ross/README.md) muestra el [paquete inicial](episodes/bob-ross/entry_pack/README.md), el [estado científico](episodes/bob-ross/research/CURRENT_STATUS.md) y un [storyboard histórico de siete actos](episodes/bob-ross/STORYBOARD.md). Sirve para ver por qué una historia sobre pinturas no se cuenta leyendo resultados: una montaña real abre una pregunta, las etiquetas del agua complican la respuesta y una atribución distinta obliga a volver a comprobarla. No copiar sus variables, gráficas, duración ni estado de aprobación a otros temas. No usar esta mención como permiso para producir ese video.

**Para iniciar con un agente nuevo:**

> Lee este README, las reglas del proyecto y el START_HERE del episodio, si ya existe. Empieza en la primera etapa sin evidencia suficiente. Para el tema [tema], audiencia [audiencia] y ruta [negocio / México / ambos / divulgación], entrega el siguiente artefacto permitido con fuentes y límites comprobables. Si falta una aprobación o acceso, informa qué falta y detente en esa puerta. No generes los dos guiones de una vez si la investigación aún no está aprobada.
