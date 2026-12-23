---
name: primer-espectador
description: Presentar preguntas rivales antes de elegir trama y explicar su evidencia sin condicionar el voto.
---

# Primer espectador

Usar al generar preguntas y al recuperar un episodio para elegir trama. Leer las [tres evaluaciones](../../EVALUATION_GATES.md) y respetar el banco único, la investigación y las autorizaciones locales. Trabajar con material existente. No requiere servicios, imágenes generadas ni ejecuciones de modelos.

Para una conversación nueva que solo debe llegar a preguntas, seguir [Inicio de un episodio](INICIO_EPISODIO.md). Su contrato y reproductor sirven para corpus, series y tablas; el reproductor de Ross continúa disponible para rondas del CSV de Ross.

## Entrega por etapa

Un Markdown breve por etapa entregada. El nombre sin extensión abre el título. Incluir varias ilustraciones pertinentes de aprendizaje (objetos, personas, mapas, fuentes primarias u otras vistas) con pie y derechos comprobados, o diagramas propios/enlaces cuando no sea legítimo reproducirlas. No preparar multimedia de producción. Enlazar fuentes y anexos en vez de repetir informes.

1. **APRENDIZAJE_01_CONTEXTO.md**. Presentar a la persona, el mundo y una curiosidad comprobada. Explicar brevemente la unidad de datos, sus usos y puntos ciegos, la anécdota y controversias fechadas. Conservar los complementos de aprendizaje del [flujo](../../../README.md). No sembrar una tesis obligatoria.
2. **APRENDIZAJE_02_PREGUNTAS.md**. Antes de leer la trama favorita o el ranking, recuperar frases y escenas del presentador. Conservar texto y procedencia si existen. Identificar reconstrucciones. Crear alternativas independientes desde dimensiones distintas. Partir del catálogo ALG para la mayoría y reservar 2–3 de origen libre, incluida una especulativa si puede explicitar supuestos y contrastes. Método legible después de cada escena; IDs, notas, requisitos y riesgos en anexo. Ver contrato v2. En episodios retomados declarar la revisión retrospectiva en la ficha. No inventar una prueba ciega. Mantener el vínculo con el banco en el documento siguiente.
3. **APRENDIZAJE_03_DECISION.md**. Repetir cada pregunta completa. Explicar la prueba con un ejemplo, resultado o dato faltante, significado, límite y uso concreto con razón. Separar potencial de la pregunta, nota del hallazgo y voto del espectador. Citar la versión evaluada. No heredar una nota para una pregunta nueva. Mostrar las notas sobre 100 y dejar la suma explicada en un desplegable. Sin evidencia, escribir «sin nota». Un veto del espectador descarta la propuesta aunque la evidencia tenga nota alta.
4. En etapas posteriores usar APRENDIZAJE_04_ROBUSTEZ.md para qué cambia al variar supuestos y APRENDIZAJE_05_GUIA.md para qué se puede afirmar. Solo tras las revisiones correspondientes. Son resúmenes para el presentador, sin sustituir informes ni aprobaciones.

## Resolver la promesa antes de abrir otra investigación

- Identificar la respuesta mínima que resolvería la pregunta humana. Buscar primero en el material ya calculado y en los casos de soporte (p. ej. un único registro que cumple una condición, con ID y denominador). Si existe, presentar pregunta → comprobación → respuesta concreta → alcance → uso narrativo. La primera recompensa debe seguir siendo reconocible al quitar anexos y métricas secundarias.
- Una discrepancia de medición acota lo que se afirma. No convierte automáticamente una pregunta de identidad, frecuencia o predicción ya contestada dentro del dataset en una auditoría de otro fenómeno. Abrir esa ampliación sólo si aporta una recompensa nueva o hace falta para la afirmación que se pretende contar. Registrar qué se puede cerrar ya y qué pregunta nueva quedaría abierta.
- Al retomar una pregunta aprobada, comparar la respuesta final con el texto y voto originales. Si el documento responde a otra pregunta, corregir la jerarquía antes de dedicar recursos. Ejemplo de Ross: PERSON=1 identifica Campfire entre 403 fichas. Responder con ese episodio y denominador, acotar a etiquetas, y relegar la auditoría visual a un anexo; no afirmar ausencia de personas en toda la obra.

## Prueba de lectura antes de entregar

- Ocultar todo excepto las preguntas y sus escenas. ¿Se entiende cada una sin siglas, notas ni contexto de la anterior? ¿El método explica cómo descubrirlo, en lugar de vestir una respuesta ya conocida? ¿Puede el lector apostar algo y visualizar la revelación? Explicar qué cambia con dos desenlaces. Si basta un titular informativo, retirar o rehacer.
- Eliminar la apertura favorita. ¿Siguen existiendo caminos distintos con recompensas distintas? Si todos dependen del mismo objeto o tesis, volver a generar desde otros motivos. No rellenar cupos.
- Presentar la pregunta humana completa antes de cualquier identificador, incluso en chat. Preguntar cuál seguiría viendo. Aceptar «ninguna». Nunca deducir permisos científicos de un voto.
- Comprobar que cada escena tiene una explicación en la decisión y que una limitación de evidencia no borra una promesa creativa. Si todas se rechazan, conservar el material y volver a las preguntas, sin avanzar a guion ni reabrir análisis.

**Ejercicio manual.** Leer [las escenas de Ross](../../../episodes/bob-ross/storytelling/APRENDIZAJE_02_PREGUNTAS.md) sin la tercera. Deben sobrevivir el cambio de pintor, el retrato imaginado y el proceso humano. Abrir la decisión y localizar por qué 90 y 67 pueden coexistir. Rechazar una ficha que solo diga «PCA, 67».

## Rondas reproducibles y presupuesto

1. Antes de idear, aplicar [Lenguaje de los datos](../lenguaje-de-los-datos/SKILL.md). Fijar versión del banco y fuentes, esquema, lenguaje y votos anteriores. El orden de presentación queda congelado. Mantener separadas las ideas de JC sin nota.
2. Si la ronda ya existe y las entradas coinciden, ejecutar solo la verificación local. Cero llamadas. Para una ronda nueva reutilizar lo aprobado y partes relevantes del catálogo ALG, preparar en una pasada alternativas de mecanismos distintos (futuro posible, misterio, recorrido, reto, percepción, voz, anomalía). Eliminar candidatas intercambiables. No imponer siete ni regenerar todo por una mala frase.
3. Puntuar interés del 1 al 5 con decimales permitidos. Guardar notas de JC por ID, texto/versión y comentario literal; ideas propuestas por JC son origen humano, no puntuarlas de oficio. Conservar puntuaciones en rondas separadas, comparar promedios solo descriptivamente, sin atribuir causalidad.  Como criterio de trabajo, 4 o más inspira variantes, 3 se conserva en reserva y menos de 3 se retira de esta ronda. Una objeción de comprensión pide aclaración y se conserva literalmente. No confundir interés con aprobación. El orden y las ideas creativas se revisan antes de congelar, el programa no elige por JC.
4. Fijar textos, origen, prueba rival y límites en un JSON por ronda. Registrar cambios en otra versión de Git. El ejemplo usa una ronda anterior con encabezados de nivel tres y un CSV binario con título e identificador. Usar un directorio separado por ronda al adaptar el ejemplo, pues el generador escribe tres nombres fijos. Preservar la fuente previa. El programa valida, cuenta y compone, no crea ideas nuevas. Para otra estructura adaptar el lector antes de generar.
5. Validar localmente. Reservar revisión avanzada para una contradicción concreta o la finalista. No ejecutar experimentos ni escribir guion por deducción de los votos. Medir llamadas y coste en cada nueva ejecución. La reproducción local utiliza cero solicitudes de IA. El ahorro de la ideación aún no está medido.

Desde la raíz, Python 3.10 o posterior, solo biblioteca estándar. La comprobación no modifica archivos.

```sh
python discovery_labs/shared/skills/primer-espectador/replay.py discovery_labs/episodes/bob-ross/storytelling/ronda02.json --check
```

Sin --check se regeneran los tres Markdown en la carpeta del JSON. Usar en una copia de trabajo. Para repetir exactamente, fijar el mismo commit con su programa, CSV, textos y decisiones. El hash del CSV se calcula en UTF-8 sin BOM con saltos LF. Cambiar los datos o desalinear votos debe interrumpir la ejecución. Generar ideas de cero con los mismos votos no garantiza las mismas palabras.
