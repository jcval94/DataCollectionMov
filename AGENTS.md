# Handoff y portabilidad

Aplica a todo el repositorio. Respeta los AGENTS.md de alcance más estrecho, el estado de aprobación de cada episodio y las ramas ajenas. Git es la fuente de verdad de las capacidades del proyecto; un entorno de IA o un chat no sustituye a Git.

Antes de solicitar revisión, incluye esta lista en el PR. Marca solo lo comprobado; usa «no aplica» y la razón para lo demás.

- [ ] El código/configuración no sensible y los insumos necesarios están versionados, o existe un mecanismo documentado para recuperarlos.
- [ ] No se añadieron secretos, tokens, datos personales, material sin permiso, cachés ni rutas de una máquina; los ejemplos son ficticios.
- [ ] Cada dependencia nueva declara versión o rango, gestor e instalación. Registra el entorno probado y los límites de soporte.
- [ ] Cada capacidad nueva tiene un ejemplo ejecutable, un criterio de aceptación y evidencia de prueba desde un clon o copia de solo archivos versionados.
- [ ] Cada servicio externo identifica dueño/rol, permisos mínimos, configuración no secreta, pasos manuales, validación y sustituto local cuando exista.
- [ ] Los datos, modelos y artefactos importantes tienen estrategia de persistencia/regeneración, fuente, versión, licencia y comprobación.
- [ ] Las decisiones de arquitectura y el conocimiento operativo específico están en documentos del repositorio, no solo en un chat o skill propietaria.
- [ ] Revisé diffs, archivos no seguidos/ignorados, commits locales, stashes pertinentes y artefactos de la IA; no transferí trabajo ajeno sin permiso.
- [ ] No declaré completo nada que dependa de un supuesto implícito. Expuse las brechas de portabilidad y lo no probado.
- [ ] Confirmé que el PR no activa gastos, publicación, migraciones o despliegues fuera del alcance aprobado.

Para transferir AI Discovery Labs, empieza en [su README](discovery_labs/README.md) y sigue el [runbook de portabilidad](discovery_labs/PORTABILIDAD.md).

## Guiones de video

Primero lee [las instrucciones locales](discovery_labs/AGENTS.md) y las del episodio.
Después de E2 y antes de P05 y del guion, aplica [capítulos](discovery_labs/shared/methodology/capitulos/SKILL.md).
En revisión comprueba esa arquitectura. Prevalecen las aprobaciones científicas y las reglas locales.
No redactes el guion formal sin aprobación científica ni sustituyas el exportador T10.
Al escribir, reescribir, potenciar, acortar, cronometrar o revisar un guion de video, lee y aplica
[guion](.claude/skills/guion/SKILL.md) aunque el pedido diga solo libreto, escaleta, gancho, apertura,
cierre, locución o teleprompter. Sigue el flujo de la skill según el encargo.
Al responder preguntas, audita la evidencia antes de redactar. Para revisar un borrador completo,
ejecuta por separado desde la raíz `python .claude/skills/guion/scripts/guion.py` con
`revisar guion.md`, `auditar guion.md` y `curva guion.md` sobre el archivo correspondiente.
Informa el resultado de cada prueba o qué no pudiste ejecutar. El GO de revisar no valida la evidencia.
Si la versión instalada ofrece `orden`, ejecuta también `orden guion.md`. Si acepta todos los órdenes,
comprueba las dependencias contra la evidencia antes de proponer cambios. No inventes vínculos para pasar la prueba.
Para formato `datos`, cuando esté disponible `mapa`, usa `mapa guion.md --mapa arquitectura.json`
con la arquitectura de esa revisión. Si falta, indica el bloqueo. Distingue voz, visual sin voz y pausas.
Al importar texto suelto señala qué metadatos se perdieron. No confundas esa pérdida con un fallo editorial.
Interpreta la curva según el formato, sin exigir drama a un ensayo.

## Obtención de multimedia

Al juntar imágenes, video o audio para un episodio, lee y aplica [obtención de multimedia](discovery_labs/shared/multimedia/OBTENCION.md).
Regla de JC (29 dic 2026): si el original no se puede usar, Jake o Duet buscan alternativas en este orden: recreación con IA muy parecida al original, fan art con licencia que lo permita y otras opciones (código, contexto con licencia, gráficas, material propio).
Toda alternativa va rotulada como tal, nunca como obra auténtica ni evidencia, con autor, fuente y licencia en el manifiesto.
Lo que se parece a una persona real o copia casi idéntica una obra protegida queda «no publicable» hasta que JC decida.

## Montaje

Para planear o revisar efectos, transiciones, textos, gráficos o sonidos de un episodio, o ensayar su ritmo antes de grabar,
lee y aplica [planear-montaje](.claude/skills/planear-montaje/SKILL.md). No edita ni renderiza video.

## Título y miniatura

Para proponer, comparar o elegir títulos y miniaturas lee y aplica [empaque](.claude/skills/empaque/SKILL.md); para dibujarlas,
[miniaturas](.claude/skills/miniaturas/SKILL.md), con fotos de [fotos-reales](.claude/skills/fotos-reales/SKILL.md). Cuando JC ya votó,
[segunda-ronda](.claude/skills/segunda-ronda/SKILL.md). JC elige a ciegas. Nada de esto publica.
