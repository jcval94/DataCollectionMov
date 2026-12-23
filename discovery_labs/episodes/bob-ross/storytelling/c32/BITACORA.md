# Bitácora de intentos · C32 · 23 dic 2026 · CDMX

Claude (Opus 5.5, razonamiento muy alto), encargo de JC preparado por Astra en el [issue #65](https://github.com/jcval94/DataCollectionMov/issues/65#issuecomment-8012227826). Rama `ross/c32-puentes` desde main `cde111a`. Única ruta editada: `discovery_labs/episodes/bob-ross/storytelling/c32/`.

## 0 · Antes de empezar (inicio 17:21)

- Leí la cabecera vigente de #65, el `AGENTS.md` raíz, `discovery_labs/AGENTS.md` y el del episodio. No hay `CLAUDE.md` en el repositorio.
- **Colisiones:** no existe la rama `ross/c32-puentes` ni un PR equivalente. #96 (`claude/capitulos-orden`, abierto) cambia la capacidad compartida `capitulos` a 0.2.0 y dice expresamente que no actualiza el caso Ross con T25–T31: no hay colisión de rutas. No lo toqué; lo usé una vez como contraste exploratorio desde una copia temporal (punto 6). #89 sigue abierto; J32 y A33 son de Jake y Astra y no los toqué.
- **Borrador de Jake del 23 dic** (`Bob_Ross_Guion_2026-12-23.md`): no está en el repositorio ni en sus ramas, y una búsqueda en Google Drive por título y por texto modificado desde el 22 dic no devolvió nada. Trabajé solo con materiales versionados.
- Línea base: `node discovery_labs/shared/methodology/capitulos/test.cjs` → 16/16 en `cde111a`.

## 1 · Lectura

CURRENT_STATUS, execution_registry, votos y montaje R02, alcance T23, T25–T28, T30, T31, season32, atlas_visual, la auditoría del PCA, la cartera E2 y las skills capitulos, guion (oficio, auditoría), primer espectador, lenguaje de los datos y reflexiones finales. No existe carpeta t29.

Tres hallazgos de lectura que cambiaron la cadena, todos sobre archivos ya versionados, sin análisis nuevos:

1. **Persona y fuego son la misma columna.** En la tabla, PERSON y FIRE valen 1 solo en S03E10; la auditoría del PCA ya lo señalaba como duplicado exacto entre los episodios sin invitado.
2. **Campfire no es raro.** No aparece en ninguna de las 16 listas de diez de T30 (cuatro variantes por tres métodos y el conteo). En la representación principal ni siquiera existe la columna persona.
3. **Night Light es raro y extremo.** Encabeza el árbol y los vecinos en T30 y es el primer caso del polo bajo de la segunda dirección en la auditoría archivada del PCA; Rowboat, primero por frecuencia independiente, está en el mismo polo.

Para explicar el punto 2 reproduje el atlas: `python -B research/atlas_visual/explain.py SALIDA_NUEVA.json` desde la carpeta del episodio → 120 comprobaciones contra el informe de T30. **Desviación:** usé Python 3.13.18, NumPy 2.5.3 y SciPy 1.18.1 (las fijadas son 3.12.16, 2.3.5 y 1.17.0); las 120 puntuaciones coincidieron con error menor a 1e-8. Guardé solo el extracto de Campfire en `medicion/campfire_desglose.json`.

## 2 · Intento 1 · siete capítulos con la apertura apuntando a Alaska

- Entrada con 8 preguntas, 8 resultados (uno pendiente con ramas) y 9 aristas. Las 8 citas se encontraron.
- `armar` eligió la cadena de siete como primera (38.64). 20/21 no críticos; falla V3 en el capítulo 1 (100 s con una visual).
- **Correcciones de texto antes de seguir:** «casi toda su sorpresa viene del fuego» era falso (el fuego es 54 % en la variante principal y 31 % con 64 etiquetas): lo quité del resultado y dejé la cifra exacta en las notas. «Aprendió en Alaska durante sus 20 años» podía leerse como 20 años en Alaska: separé servicio y destino.

## 3 · Intento 2 · apertura honesta

- **Problema:** la apertura deja abierta la apuesta «¿hay alguien más?», no la pregunta de Alaska. Apuntarla a Alaska le daba a la cadena de siete 3 puntos que no le correspondían.
- **Cambio:** `apertura.pregunta = Q-PERSONAS`. Ahora la regla de pesos prefiere la cadena de seis sin Alaska (36.4, C1 0.80) sobre la de siete (35.64, C1 0.75).
- **Decisión:** entrego la de siete con `--alternativa 1` en `salida/` y guardo la de seis en `salida-sin-alaska/`. La razón y la elección quedan para JC (decisión 1 de la escaleta). Ambas: cinco críticos pasan, 20/21.

## 4 · Presupuesto y quitar capítulos

- `node c32.cjs presupuesto`: 720 s = 505 s de voz + 215 s de visual exclusivo; 409 s de visual dentro de la voz, sin sumarse. Diferencia con el audio de referencia de 509.99 s: −4.99 s.
- `node c32.cjs quitar`: quitar Alaska sube C1 a 0.80 y no rompe ningún criterio; quitar orden o T26 deja un «y luego»; quitar Hankins rompe el cierre (C4). Lectura narrativa en la escaleta.

## 5 · Variante con #89

`node c32.cjs variante` genera `variante-89/` desde la entrada: solo cambia el resultado del capítulo 4 (Ridge 50.24 % y red 51.40 %, meta 60 %), rotulado provisional y con la fuente fijada al head `c392645`. La cita del puente sigue en T28, local. Cinco críticos pasan, 20/21. El reintento de CI de #89 terminó verde a las 23:23 UTC.

## 6 · Contraste exploratorio con capitulos 0.2.0 (#96, sin fusionar)

Copia temporal de `9cc8045` fuera del repositorio, `armar --alternativa 1` y `orden` sobre esta entrada: de 5 040 órdenes, solo el propuesto respeta las dependencias documentadas; ninguno de los siete capítulos sale prescindible; O1 pasa. Salida en `medicion/orden_capitulos_0.2.0_pr96.json`. No forma parte de la aceptación de C32 y la copia se borró.

## 7 · Skill guion

- `guion.py auditar auditoria/preguntas.md`: 4 preguntas sostenidas y 4 a medias. La primera versión marcaba «sin sostén» porque las cifras de las respuestas no estaban en sus afirmaciones; las añadí. Lo que queda a medias depende de fuentes externas que no abrí (VA, Smithsonian, WRAL, PBS, la copia de Kowalski): pendientes para J32.
- `guion.py revisar salida/escaleta.md`: REVISAR, como se esperaba en una escaleta sin locución (sin acción final, 4.8 min de notas, afirmaciones en borrador porque la Fase 1 no está aprobada).
- `guion.py curva`: todo en 4–5 por la intención «revelación»; no sirve para leer altos y bajos de una escaleta. Lectura a mano en la escaleta.

## 8 · Cierre de la sesión

- `node discovery_labs/shared/methodology/capitulos/test.cjs` → 16/16 después de los cambios; los archivos protegidos del episodio no cambiaron (`git status` solo muestra `storytelling/c32/`).
- `node c32.cjs todo` → 20 comprobaciones de hechos, presupuesto, quitar y variante: salida 0.
- Sin gastos, sin red durante los cálculos (salvo leer GitHub y buscar el borrador en Drive), sin medios, sin merge.

## Bloqueos y pendientes

- Verificación primaria de fuentes externas: J32.
- Revisión independiente: A34. Yo escribí la entrada y la escaleta; la medición la escribió otra sesión de Claude.
- Minuto, versión y permiso de Campfire, Morning Walk y los siete diseños.
- Alineación medida de la voz: no existe; la velocidad de 2.5 palabras por segundo es un supuesto.
- T19 (#71) sigue bloqueado hasta A34 y `RESEARCH_APPROVED`.
