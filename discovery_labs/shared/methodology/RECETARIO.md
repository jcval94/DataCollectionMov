# Recetario operativo 0.2 · laboratorio de desarrollo

La misma cifra puede contar dos historias. En el caso inventado de bicicletas, seis de diez estaciones tienen disponibilidad a cada hora. Si vuelves a una que tenía bici, solo dos de las seis conservan disponibilidad en la segunda foto. No se midió el intervalo ni el destino de una bicicleta.

## Cómo reproducirlo

Desde discovery_labs/shared/methodology con Node 20 o posterior. Consultar registry.json en orden, leer el SKILL.md de cada directorio aplicable y comprobar sus condiciones. El ejecutor comprueba versiones y ejecuta funciones, no instala ni carga instrucciones automáticamente en un modelo.

```sh
node validate.cjs --self-test
node validate.cjs --validate fixtures.json
node bench.cjs
node forge/index.cjs --md
node science/index.cjs --html > /tmp/bicis.html
python -B production/test.py
out=$(mktemp -d)
python -B production/preview.py "$out/bicis.mp4"
node pilot.cjs "$out/bicis.mp4" "$out/bicis.json"
```

El último comando compara exactamente la edición archivada. Si cambian códecs, fuentes, orden de serialización o código, revisar el corte y versionar los hashes de forma independiente. No sustituirlos para pasar la prueba. Sin argumentos pilot.cjs comprueba únicamente el intercambio. Requisitos opcionales en [producción](production/SKILL.md). No guardar MP4 en Git.

## Decisiones en orden

1. [Scout](scout/SKILL.md) compara promesa, contexto humano, muestra y fuente. [Optimizer](optimizer/SKILL.md) fija límites antes de investigar. Si el costo se desconoce, medir. Si los derechos fallan, suspender ese uso. Preparar contexto, fuentes y restricciones.
2. Entregar contexto documentado y aprendizaje para JC antes de mostrar resultados. [Forge](forge/SKILL.md) usa el [catálogo](forge/catalog.json) y Question Forge. El perfil bikes declara 100 unidades y muestra una fila de ejemplo. Verificar tamaño efectivo, proxies, orden y objetivo antes de confiar en esa declaración. Revisar cinco tarjetas y escoger tres cuando proceda. Congelar pregunta, split, contraste, criterio de abandono y E1. HF-00 orienta la elección tras QA. HF-01 presenta primeros resultados reproducidos de O1.
3. [Science](science/SKILL.md) revisa evidencia, limitaciones, trazabilidad y contraste visual. El ejemplo de diez pares es un fixture separado, preparado para enseñanza. No es el resultado de las cinco preguntas de diseño. No inferir que dos marginales iguales prueban estabilidad individual. Mantener capas de datos y revisión independiente. HF-02 decide cada O2 tras O1, O3 solo por disparador. HF-03 revisa robustez. HF-04 exige guía, QA y RESEARCH_APPROVED ligado al commit antes de fase audiovisual. Ver [protocolo](../templates/HUMAN_FEEDBACK_CHECKPOINT_TEMPLATE.md). Antes de trama, E2 intrínseco sin ajustar por ritmo.
4. [Story](story/SKILL.md) propone hasta tres rutas con promesas y pagos. Contrastar la versión ciega con cada fragmento y guardar desacuerdos críticos. Identidad para Datos cuando aplique: «Soy JC, maestro en ciencia de datos, y estos son los datos…». E3 y HF-05 en fase audiovisual con STORY_APPROVED ligado al commit antes de producir. El piloto editorial consume únicamente una tarjeta sintética. Los otros casos requieren verificación externa.
5. Prototipar tras autorización, comprobar procedencia por escena, sincronía, derechos, escucha y créditos. Revisión del corte y decisión de publicación aparte. El MP4 del ensayo solo contiene pulsos. [Learning](learning/SKILL.md) separa ausencia de medición, cero y repetición, registra la versión exacta y deja la promoción deshabilitada.

Propuesta para reaperturas, sin modificar la política vigente. Al registrar un incidente separar el origen (control omitido, evidencia nueva, cambio externo, causa incierta) de la persona que lo detectó. Suspender el uso afectado, premiar el aviso oportuno y medir el tiempo hasta la corrección. Aplicar aprendizaje de proceso a omisiones evitables solo después de revisión independiente. No penalizar al informante ni un hallazgo nuevo. Una pregunta diferente conserva expediente propio.
