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

Para escribir, potenciar o revisar un guion de video de YouTube (largo o Short), un gancho, el título o la miniatura, usa la skill [guion](.claude/skills/guion/SKILL.md) (copia fijada desde jcval94/harness-video; escribe videos que enganchan, no ensayos). Si el guion es de un episodio de AI Discovery Labs, manda primero [discovery_labs/AGENTS.md](discovery_labs/AGENTS.md).
