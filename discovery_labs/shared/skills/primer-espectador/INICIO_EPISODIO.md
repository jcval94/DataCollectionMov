# Inicio de un episodio · hasta las primeras preguntas

Ruta reusable para una conversación nueva. El objetivo inmediato es que JC pueda votar como espectador, sin pagar todavía por una investigación completa. La audiencia del futuro video es curiosa y no ha visto el dataset. Duración de referencia: doce minutos, con espacio para improvisar; no fijar trama aún.

## 0. Fijar el punto de partida

- Leer AGENTS.md, discovery_labs/AGENTS.md y las instrucciones del destino. Fijar commit, dataset_id, episodio, inventario de fuentes y estado de acceso. Reutilizar un episodio existente si ya corresponde al mismo corpus.
- Consultar [Question Forge](../question-forge/SKILL.md), [Primer espectador](SKILL.md), [Lenguaje de los datos](../lenguaje-de-los-datos/SKILL.md), [evaluaciones](../../EVALUATION_GATES.md) y [contrato visual](../../templates/VISUAL_DESIGN_TEMPLATE.md). Consultar únicamente las partes pertinentes del catálogo de modelos.
- Comprobar acceso a una muestra útil y registrar qué se leyó. Para corpus, separar ficha, texto localizado, transcripción completa y original cotejado. Identificar unidad (documento, versión, pasaje/artículo), autoridad de la edición, fecha, género, autoría, cobertura y limitaciones. Las estadísticas sobre fichas son estadísticas del catálogo. Antes de contar palabras o atribuir frases recuperar el cuerpo de la fuente y separar notas, OCR y ediciones. No exigir descargar todo el corpus para plantear una pregunta.
- Si una fuente falla, probar una alternativa pertinente. Con metadatos solamente, las preguntas sobre el contenido se admiten como condicionales y se nombra el insumo ausente. Las preguntas que se responden con el propio catálogo pueden ser viables dentro de ese alcance. Si falta el texto del documento focal, declarar este límite y continuar con preguntas provisionales. Evitar bucles de recuperación.

## 1. Preparar al presentador

Crear **APRENDIZAJE_01_CONTEXTO.md** con una entrada humana verificable, contexto anterior y posterior que permita entender el tema, anécdota sorprendente con fuente, controversia (si se comprueba una reciente, fecharla; si es histórica, identificarla como tal), qué observan los registros y qué no. Incluir una cronología, esquema o ejemplo sencillo. Breve, autónomo y en español. Preparar complementos PDF/audio del aprendizaje según el README cuando sean viables. Audio descargable con storytelling y velocidad 1.3x; informar cualquier limitación concreta sin simular archivos. El usuario puede revisar aprendizaje y primera ronda en la misma entrega; no se presume su aprobación.

Aplicar Lenguaje de los datos. Crear **APRENDIZAJE_01_LENGUAJE.md** con términos, conceptos, expresiones, acciones y contrastes que den identidad al tema. En corpus históricos, extraer también imaginario, fórmulas legales, léxico de época y cambios de sentido; incluir pasaje exacto localizado o marcar paráfrasis. Diferenciar palabras textuales, lenguaje de la edición y recursos del narrador. Evitar trasladar significados actuales sin explicarlos.

## 2. Crear varias historias potenciales

- Generar una primera ronda de 6–8 escenas si hay material suficiente. Probar misterios, juegos de predicción, dilemas, contradicciones entre fuentes, ausencias, cambios temporales y exploración de un mundo. Usar familias de Question Forge como estímulo, sin imponer un algoritmo por moda. Cada opción debe poder sostener un episodio propio, incluso si retiramos todas las demás.
- En cada una especificar para el espectador una pregunta memorable y una escena breve con algo que descubrir. En la ficha técnica indicar dos desenlaces posibles, prueba mínima, dato faltante, límite y potencial visual. Preguntas históricas: distinguir hecho comprobado, interpretación, comparación textual y contrafactual. Un escenario imaginado requiere declarar supuestos. Si solo hay una fuente, no prometer un modelo de predicción ni representatividad de un país.
- Evaluar potencial antes de usar resultados, con los criterios E1 de la metodología. Mantener nota y diseño en archivo técnico separado. Una nota interna no sustituye el voto del espectador. Filtrar preguntas triviales, sin stakes, intercambiables con otro tema o cuya respuesta no cambiaría nada. Elegir una lista diversa, sin privilegiar una tesis. No iniciar entrenamiento, minería masiva, O2/O3, storyboard ni investigación de resultados.
- Guardar el menú provisional único en APRENDIZAJE_02_PREGUNTAS.md y sus entradas en ronda_inicial.json. No crear un segundo banco científico. Si el episodio tiene banco canónico, enlazar cada candidata a la línea existente o marcar posible extensión; si no, el paquete canónico de Question Forge se formalizará después del voto y antes de ejecutar, con los contratos completos. La ronda previa no es ese paquete ni lo sustituye. El flujo completo de E1, permisos y aprobaciones sigue vigente.

## 3. Cerrar la entrega

Usar la plantilla de [contrato de ronda inicial](ronda_inicial.example.json). Completar la fuente, escenas, desenlaces rivales, alcance (catálogo, contenido o mixto), viabilidad y diseño preliminar. El control local verifica estructura y procedencia declarada; la calidad histórica, el interés y la viabilidad real requieren revisión. Guardar puntajes E1 aparte del menú; el reproductor no los calcula. El [validador](ronda_inicial.py) compone el menú y el anexo técnico sin IA ni dependencias. Guardar con el expediente y verificar ambos archivos en una copia de trabajo.

```sh
python discovery_labs/shared/skills/primer-espectador/ronda_inicial.py RUTA/ronda_inicial.json
python discovery_labs/shared/skills/primer-espectador/ronda_inicial.py RUTA/ronda_inicial.json --check
```

El JSON, la revisión de fuentes y el código deben quedar fijados en Git. El generador reproduce la ronda guardada, no genera las ideas. Registrar versión de modelo, configuración disponible, llamadas y consumo si el entorno los reporta; si no, marcar desconocido. Mantener los datos originales/ediciones con su procedencia y licencia. Para reproducir una ronda, recuperar el mismo commit y comparar salidas; no llamar al modelo otra vez.

**Definición de terminado hasta preguntas:** contexto, vocabulario con procedencia, lista de preguntas con escenas legibles, anexo privado de pruebas y límites (sin respuestas inventadas), fuentes y estado de acceso, validación local y petición a JC de nota de 1 a 5 por cada pregunta. Mostrar primero el menú sin calificaciones de la IA. Admitir ninguna, nuevas ideas y notas decimales. Detener el episodio ahí; nunca inferir aprobaciones científicas. La primera entrega puede contener varios documentos, con un Markdown numerado por etapa.

**Presupuesto:** una pasada de lectura, una de ideación y una revisión enfocada. Preferir código local para inventarios, conteos, esquemas y validación. Usar el modelo rápido para preparación y preguntas. Elevar razonamiento si hay contradicción documental concreta o falta claridad sobre una finalista; no pagar por una segunda ronda automática. No copiar los temas de un episodio a otro.
