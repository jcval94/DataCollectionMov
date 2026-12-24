---
name: planear-montaje
description: Planea los efectos de un video de AI Discovery Labs a partir del guion, con las preferencias que JC eligió a ciegas, y avisa qué escena se queda sin efecto o se encima con otra. Úsala cuando pida planear, combinar, ordenar o revisar efectos, textos, transiciones, gráficos o sonidos de un episodio, ensayar el ritmo antes de grabar o preparar los comandos de edición. No edita video.
version: 0.1.0
---

# Planear el montaje

La fuente es [`discovery_labs/packages/montaje`](../../../discovery_labs/packages/montaje/README.md). Lee ese archivo antes de empezar.

**No usar** para cortar silencios, dibujar, renderizar o abrir Resolve: eso se hace en harness-video.

1. **Antes de grabar.** `python discovery_labs/packages/montaje/ensayo.py guion.md -o ensayo/`. Si se detiene por afirmaciones en borrador, dilo. Usa `--suponer-aprobado` solo para ver el ritmo y aclara que no aprueba nada.
2. **Lee lo omitido y lo bloqueado.** Casi siempre se arregla en el guion: más pausa después de un rótulo, una frase más corta o un medio que falta. No quites reglas para que pase.
3. **Con el primer corte.** Sigue la cadena del README: contrato, alinear, vincular, intención y plan.
4. **Entrega** el plan, los avisos que quedan y los medios que faltan. Los comandos `recetas.…` se corren en harness-video.

`montaje/preferencias.json` guarda las elecciones de JC con sus palabras. Cámbialo solo si él elige otra cosa en una revisión, con la fecha. Sus preferencias salen como «nota», nunca como error.

El guion privado y el ensayo quedan fuera de Git. Este paso no aprueba ciencia, guion, voz, imágenes ni publicación.
