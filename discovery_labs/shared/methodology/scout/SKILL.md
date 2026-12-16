---
name: episode-scout
description: Evalúa ideas antes de E1 y separa promesa, acceso y viabilidad.
version: 0.1.0
---

# P01 · Elegir un episodio

El coordinador lee este archivo explícitamente antes de comprometer investigación. Para preguntas científicas, pasar a Question Forge después de la elección. No activar para mejorar una nota con resultados ya vistos ni para reabrir episodios.

1. Partir de una pregunta, lista de fuentes o dataset. Crear una ficha por ángulo en la plantilla [examples.json](examples.json), versión 0.1.0. Buscar una intuición local, otra población y un posible contraste que enseñe algo aunque falle. Para divulgación identificar intuición, para Business Cases decisor, opciones y métrica, para Ayudar a México población, lugar y actor. Conservar contexto cultural, audiencia, riesgo narrativo, dos visuales distintos y promesa interrogativa. Si no hay fuente dejar fuera dataset. No inventar filas.
2. Revisar origen, versión, licencia, comprobante de acceso y muestra desidentificada permitida. Documentar cobertura, tamaño útil o null, unidad, campos y sesgos. Solo marcar complete si la cobertura permite el contraste. Registrar referencias verificables sin tokens. Los comprobantes de ejemplos son escenarios simulados. El programa verifica presencia, la autenticidad requiere inspección independiente. No pegar datos privados. Sin permiso ni siquiera para la muestra, omitirla con [].
3. Puntuar antes de analizar. Para cada dimensión 0 significa ausente, 1 plausible y 2 concreto y defendible. Justificar curiosidad (duda), sorpresa (intuición rival), originalidad (diferencia frente al banco), visual (contraste visible), humanidad (a quién afecta), relevancia (por qué importa) y enseñanza (qué se aprende). Curiosidad y humanidad pesan doble para privilegiar una pregunta accesible. Los otros pesos valen uno. Reportar también pesos iguales y revisar empates o inversiones con JC. Separar esfuerzo, contraste defendible y producción posible. No premiar tamaño ni complejidad.
4. Desde este directorio ejecutar `node index.cjs examples.json` y `node test.cjs`. Node local sin paquetes. JSON inválido detiene la ejecución. ranking incluye motivos y sensibilidad. shortlist exige ambas notas ≥70/100 y ningún bloqueo. Descartar si ambas <50, faltan curiosidad y humanidad juntas o hay prohibición. El resto queda condicionado. Los umbrales son propuestas. bundle incluye solo perfiles y candidatos P00 en borrador o bloqueados. Antes de transferir a P02 revisar los comprobantes y limitarse a seleccionados. Sin autorización de E1, gasto o uso audiovisual.

La prueba exige cuatro decisiones correctas y cero promociones indebidas. Frente a ordenar por media simple, la escena del cielo gana por interés pero está prohibida. Bicicletas gana con filtros. Agua necesita cobertura y permisos. Inventario necesita otra historia. Son casos de desarrollo. El ranking depende de juicios previos, no estima audiencia ni sustituye una comparación ciega de prompts. Para cambios de pesos versionar, repetir el benchmark y pedir revisión externa con casos inéditos.
