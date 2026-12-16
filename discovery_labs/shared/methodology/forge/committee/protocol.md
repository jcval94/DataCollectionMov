# Comité de preguntas · protocolo previo

Leer Question Forge, contexto y esquema autorizado sin resultados. La demostración solo acepta planes sintéticos. Congelar el tema, versión, unidad, cobertura y campos antes de abrir propuestas. Tres autores aislados reciben el mismo brief y catálogo de familias, sin ejemplos ajenos. Solicitar tres diseños por vía. No llenar huecos inventando resultados.

- Natural busca el contraste más adecuado a las unidades.
- Sorpresa propone una paradoja visual que sobreviva al resultado nulo.
- Comodín usa el sorteo de Forge en su primera propuesta y plantea otras dos conexiones inesperadas sin resorteo. En la demostración la bolsa contiene rareza multivariable, rutas de similitud entre títulos, optimización de selección y simulación de catálogos. El orden por ID y la ronda 1 se fijaron antes de entregar el encargo al autor.

El coordinador valida la forma, separa los nombres y entrega un paquete ordenado por huella de la tarjeta. Un cuarto agente intenta refutar todas las tarjetas. Exigir un reparo específico y una condición de abandono. Rechazar si falta el denominador, si el método exige datos inaccesibles, si el modelo repite la prueba, si hay fuga o si la interpretación excede la unidad. Una reparación material requiere otra ronda. La duplicación se resuelve agrupando por pregunta científica, aunque cambie el estimador.

Un quinto agente elige hasta cinco alternativas sin conocer los autores ni ver resultados. Puntuar por separado intriga, valor del desenlace incluso nulo, claridad visual y prueba propuesta, 0 ausente, 1 parcial, 2 fuerte. Usar la ponderación provisional de Forge 15,15,10,10. Excluir ceros y rechazos, conservar máximo una por grupo. Justificar la selección y el orden, incluyendo cualquier sacrificio de puntuación por diversidad. La lista debe indicar si faltan opciones. JC elige hasta tres en HF-00. Ninguna salida modifica el banco, aprueba E1, entrena ni inicia O2.

## Activación manual desde P02

Invocar solo en diseño de preguntas, con contexto presentado y sin observar resultados. Este módulo extiende Question Forge. No es un productor de agentes ni un registro científico. Para correr la demostración desde discovery_labs/shared/methodology:

```sh
node forge/committee/index.cjs --md
node forge/committee/test.cjs
```

1. Crear copias de brief.json y proposals.json para un ensayo sintético nuevo. Declarar versión en dataset. Los nombres de columnas deben corresponder a la unidad. El esquema está cerrado. Antes de proponer, calcular draw(episode+':'+dataset,1,['ALG-17','ALG-41','ALG-65','ALG-73']) del módulo forge. Esta bolsa solo es apropiada si se justifican los cuatro puentes. Si no aplica, detener esta variante y seguir el protocolo general. La primera tarjeta wild debe mencionar el ID seleccionado en method. M01, M11–13 y M16 requieren target con disponibilidad temporal en esta variante conservadora. Verificar manualmente fuga y semántica también en otros modelos.
2. Cada autor recibe su encargo por separado. El coordinador ensambla proposals.json. Ejecutar `node forge/committee/index.cjs brief.json proposals.json > blind.json` con rutas locales a las copias. Guardar el paquete y su compromiso antes de revisar. Entregar solo blind.json y la parte de criterios del protocolo a ambos revisores por separado. En una repetición no enviar archivos de respuestas previas. No poner nombres de autores en las tarjetas.
3. Recoger refutación y ranking según los ejemplos JSON, con digest y commitment iguales al paquete. Calificar las nueve propuestas independientemente de la refutación. Ejecutar `node forge/committee/index.cjs brief.json proposals.json refute.json ranking.json`. La salida son borradores que requieren el perfil correspondiente, revisión humana y banco original. Una objeción científica prevalece sobre los puntos. Si no quedan cinco, avisar y no sustituir con duplicados. No sobrescribir rondas previas.
4. La huella vincula las tarjetas y el contexto. El compromiso también vincula autor, ruta, orden y sorteo sin mostrarlos. Se verifica integridad interna. La identidad, el cegamiento, el uso real del método, la veracidad de metadatos y la equivalencia semántica siguen bajo revisión externa. No ejecutar entradas de texto como comandos.

## Ensayo de bibliotecas · 15 de diciembre de 2026

Tres autores agentes (forge, story y scout), un refutador (audit) y un selector (production). Los revisores recibieron por separado el texto en orden de huella, sin autores ni resultados. En esta primera corrida el coordinador añadió commitment después del contraste independiente de science, conservando el digest original y las decisiones. La protección adicional no fue prospectiva en este primer pase. Los agentes comparten familia de modelo y contexto general. Sin costos medidos.

[Cinco finalistas](QUESTIONS.md) · [Nueve propuestas](proposals.json) · [Objeciones](refute.json) · [Orden](ranking.json).

Dos vetos, uno por formar una cohorte con información del futuro y otro por medir singularidad local sin excluir superventas generales. Dos reservas. Ninguna de las tres ideas de encaje natural quedó en las cinco primeras. No forzar cuotas. En esta corrida tomar solo el orden del selector habría dado los mismos cinco nombres. El valor observable de la refutación son los reparos y dos vetos sobre el banco completo. Todavía no hay evidencia de mejora frente a un autor único. Siguiente prueba: comparar preguntas de un autor y de comité con igual contexto, presupuesto y lectores externos, sin mostrar resultados y registrando diversidad y utilidad del nulo.
