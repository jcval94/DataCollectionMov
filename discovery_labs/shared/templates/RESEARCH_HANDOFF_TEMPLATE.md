# Traspaso verificable y cierre de un episodio · AI Discovery Labs

Complementa el [Paquete de Entrada](ENTRY_PACK_TEMPLATE.md), [Human Feedback](HUMAN_FEEDBACK_CHECKPOINT_TEMPLATE.md) y el [contrato visual](VISUAL_DESIGN_TEMPLATE.md); no crea otro banco de preguntas, otro registro de ejecución ni nuevas aprobaciones. Usar en un cambio de integrador, después de trabajo en paralelo y antes del cierre. Apunta a que una persona nueva pueda continuar sin repetir un análisis.

## Primero, contexto y resumen

En un párrafo: problema humano o histórico, conjunto y unidad de datos, qué se sabe, qué falta, y la decisión que se prepara. Describir el hallazgo principal en lenguaje llano; si no existe, decir qué sigue indeterminado. Anotar fecha, rama/base inspeccionada y si el estado cambia por rama.

## Después, un mapa de cuatro estados independientes

| Pregunta canónica o módulo | Evidencia exacta (ruta + commit/PR, muestra/denominador) | Implementación (plan, ejecutado, integrado) | QA, visibilidad y derechos | Decisión humana y siguiente acción |
| --- | --- | --- | --- | --- |
| Una línea por aportación | Fuente primaria, manifest/hash, prueba o acta enlazada | Separar `main`, rama borrador, lector publicado y artefacto privado | Señalar qué se probó y qué no, dónde se puede ver y qué se puede reutilizar | Nombre de quien decide, alcance y evidencia; «pendiente» cuando aplique |

- Un resultado ejecutado en una rama no está integrado por existir, un test que pasa no es una aprobación y un visor privado actualizado no vuelve público el material.
- Un hallazgo negativo puede cerrar la pregunta. Conservar límites, filtros, fechas, versiones y comparaciones, no solo la cifra que sorprende.
- Enlazar resultados privados **solo** en su destino privado autorizado. En el traspaso público anotar la existencia, el alcance y el dueño del entregable, no hallazgos retenidos, datos restringidos ni enlaces de acceso.
- Evitar dos resúmenes vigentes: poner este índice de estado en el punto de entrada y marcar las bitácoras anteriores como históricas. Mantener la trazabilidad y no reescribir decisiones previas.

## Checklist de entrega

1. Confirmar commits/PR y archivos reales. Enlazar pruebas, snapshots, registro canónico y actas del checkpoint; marcar explícitamente enlaces rotos y vacíos de evidencia.
2. Cotejar alcance y derechos, cobertura, unidad, controles, reproducibilidad y accesibilidad. Indicar qué módulos quedaron en rama, qué ejecución se reprodujo y qué cobertura visual pasó. Reusar evidencia para el mismo commit; hacer QA diferencial al cambiar código, datos o exposición.
3. Priorizar el hilo editorial y hasta tres decisiones realmente bloqueantes. Para cada una, anotar alternativa recomendada, costo, evidencia contraria y qué ocurre si se aplaza.
4. Antes de cerrar, registrar por separado estado técnico, estado científico, alcance de difusión y aprobaciones por versión/commit. No activar profundizaciones ni pasar a audiovisual sin las puertas del episodio.
5. Aplicar esta plantilla al siguiente episodio con una fuente ajena al piloto antes de hacerla requisito de CI: medir qué pasos evitan rehacer trabajo y dejar fuera supuestos propios de un dataset.
