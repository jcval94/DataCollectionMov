---
name: algorithm-discovery
description: Ampliación de Question Forge para proponer diseños O1 sin mirar resultados.
version: 0.1.0
---

## Activación explícita

Para nuevas primeras rondas, seleccionar directamente desde `catalog.json` (ALG, no familias M) después del aprendizaje, sin agregar otra etapa. Leer [Question Forge](../../skills/question-forge/SKILL.md), [E1](../../EVALUATION_GATES.md) y [Model Set](../../model_catalog/MODEL_SET.md). Invocar tras aprendizaje y contexto, antes de medir. No activar para analizar resultados, editar bancos reales, aprobar o reabrir. No requiere red, modelo, permisos de escritura o librerías externas. Solo perfiles autorizados sin datos identificables. El JSON de salida incluye la muestra de entrada, mantenerlo local.

Desde este directorio, con Node 20+:

```sh
node test.cjs
node index.cjs --md
node index.cjs perfil.json
```

Sin archivo se usa una población **hipotética** de postales. El archivo es un objeto con profile (dataset_profile P00) y design (v0.1, ejemplo abajo). Copiar ambos de la salida de demo para probar. Exportaciones plan(profile,design), demo(), mobile(resultado), draw(dataset_id,round,ids) y catalog.

```json
{"binary":["bosque","luna","río","casa"],"group":"serie","clock":"día","version":"v1","n":400,"round":1,"prior":[]}
```

1. Declarar n útil, versión, indicadores binarios independientes por definición en orden semántico predefinido (el tercero se propone como etiqueta oculta), grupo y reloj real opcionales, value numérico opcional para serie, ronda y claves científicas previas. Verificar significado y elegibilidad externamente. Excluir proxies y variables posteriores con design.exclude. La detección por nombre es parcial. No convertir ID en reloj ni usar cobertura bruta como n efectivo. El corte de 40 es triage experimental, jamás prueba de potencia.
2. JSON inválido, campos inexistentes, etiqueta incompatible o derechos desconocidos sin bloqueo explícito fallan. Poca información o bloqueo dejan gates y cero o pocas opciones. Ejemplo negativo: una serie irregular sin etiquetas no habilita redes recurrentes. Un reloj y medición admiten solo un diseño de nivel local condicionado al protocolo de muestreo.
3. Revisar bank (plantilla ejecutable en add), excluded y metro. Cada diseño conserva modelo M y ejercicio distinto. Registro E1 **provisional por plantilla**, niveles 0–2, 15I + 15D + 10V + 10P. El revisor debe recalificar intriga, desenlace, visual y prueba para el contexto real sin ver resultados. Las prioridades automáticas usan E1 y desempate por ID dentro de rutas, una simplificación frente a las dos rúbricas de afinidad y sorpresa v03. Antes de congelar, valorar 0–2 ajuste, datos y validación para natural, inversión de intuición, claridad y utilidad del nulo para sorpresa. Registrar cambios. Sin entrenar.
4. Comodín: pool de puentes viables por esquema, orden lexical, FNV-1a UTF-8 de dataset_id|0.3|round, primer índice módulo tamaño. Revisar supuestos antes de aceptar el puente. Si falla, documentar y avanzar circularmente sin resorteo. El motor no ejecuta ese segundo paso. No completar cinco a la fuerza. Revisar redundancia semántica contra el banco y reutilizar IDs heredados. Mostrar solo questions, JC escoge hasta tres. Congelar versión, margen, dirección, potencia, multiplicidad y reserva. O2/O3, HF y aprobación siguen sujetos a las reglas vigentes.
5. No interpretar el simulador como pronóstico. Para objetivos sin etiquetas, ocultar un atributo observable, evaluar sin proxies y exigir segunda anotación. Si no hay etiqueta defendible, condicionar a recolección. El modo de confirmación requiere reserva independiente.

## Reconciliación y límites

catalog.json normaliza las cinco columnas de CATALOGO_ALGORITMOS_DISCOVERY_LABS_v03.md (SHA256 ccdb50cf07c4029c8098a221c35c83c91b6b23349314aa539382eec0dc7527c2), 104 herramientas y 8 resultados. direct indica familia aplicable (24 filas del repertorio original), related afinidad parcial sin equivalencia (31), none sin equivalente (57). M19 permanece independiente, beta-binomial jerárquico ya tiene familia M04. PCA no es MCA. El diseño axes usa PCA como disparador y compara con M09, sin renumerar nada. Extender solo con nuevo puente revisado y tests. Para dominios fuera del motor binario y temporal consultar needs y prompt por etiqueta, diseñar un puente manual y bloquear si falta modelo pertinente.

### Revisión 3 · uso editorial y corpus
El repertorio original de 112 entradas se preserva por ID (104 herramientas + 8 resultados); se añaden ALG-113–120, con puentes a M25–M29, para 120 entradas. ALG-40 sigue siendo un disparador de extracción LLM: no equivale automáticamente a M27 sin diseño de evaluación. ALG-42 es multimodal, no embedding textual genérico. En primera ronda, cruzar needs contra la cobertura y los insumos, escoger mayoritariamente algoritmos naturales, y reservar 2–3 orígenes libres con al menos un contrafactual o especulación acotable. Registrar método, razón, insumos y rival; aplicar [contrato de ronda v2](../../skills/primer-espectador/CONTRATO_RONDA_V2.md). No ejecutar la ideación otra vez si ya existe una ronda fijada.

El CLI de esta skill continúa siendo una demostración de dominios binario, temporal, red y geográfico: **no es un motor de NLP** ni se amplía automáticamente al agregar filas. Para corpus consultar las entradas ALG directamente, usar diseños manuales de planeación, no simular resultados. La incorporación de algoritmos no autoriza modelos ni red de pago. El paso formal posterior exige familia M y ejercicio independiente; si falta equivalencia, revisión y bloqueo hasta resolver. Preservar los tests de hash y planes existentes al extender catálogo.

QA de desarrollo: 12 diseños hipotéticos, votación, repetición, serie irregular, metadatos insuficientes y permisos. Baseline propuesto: pedir las mismas cinco opciones sin catálogo, misma configuración, tres repeticiones y evaluación ciega externa en dominios retenidos. Rechazar cualquier conclusión, fuga, uso sin derechos o ejercicio ausente. Exigir ≥85% en pertinencia, originalidad, precisión y fuerza narrativa (0–2 cada una) y mejora frente al control. Pendientes comparación generativa, evaluación ciega y validación de dominio. No declarar generalización.

## Extensión de dominio · revisión 2

```sh
node index.cjs --network --md
node index.cjs --geo --md
```

Ver [dos entradas completas](contexts.json) y [catálogo de puentes](domains.cjs). Cada rama usa el mismo catálogo ALG y modelos M sin alterar familias. Por ejemplo, ALG-16 dispara una caminata finita representada por M14, y ALG-37 propone kriging con propagación Monte Carlo M17. No son equivalencias generales. Cada dominio admite ocho opciones, cuatro de ellas para el sorteo. Las preguntas permanecen condicionadas a verificar los supuestos de cada ficha. Consultar JSON sin --md para procedimientos y denominadores.

- network requiere una red dirigida de recorridos transitables con minutos positivos y contexto humano. Los tramos se interpretan como conexiones, comprobar que los tiempos sean aditivos antes de usar detour. No asimilar nodos a pasajeros. No usar para flujos comerciales o seguidores sociales.
- geo requiere sensores sincronizados de una magnitud continua, CRS proyectado local en metros y contexto. Verificar CRS, escala, calibración y bloques en origen. No usar coordenadas sensibles, longitud/latitud ni lecturas de distintas campañas como corte transversal.
- Elegir un solo dominio. El CLI comprueba tipos sobre la muestra y confía en la semántica declarada. No certifica coberturas, conectividad, independencia, potencia, estabilidad de algoritmos o realizabilidad del escenario. Que n supere 40 no demuestra soporte. Un dato no verificable obliga a bloquear la propuesta antes de pasarla al banco. El único anticipo es la pregunta.

### Comparación determinista

El motor previo (SHA256 de index.cjs 9392f412b91a2972ffcb512232dff0b7979897bc5d0f0d4aa06e839a19e57e78) devolvió 0 diseños para routes:data y 0 para heat:data, con exactamente las entradas de contexts.json. Ahora entrega 8 y 8 con cinco opciones cada uno. test.cjs verifica que demo() conserva el hash de salida original. Este ensayo mide cobertura de dos casos de desarrollo con Node local. No constituye comparación de calidad con prompts, ni demuestra generalización. Registrar costo desconocido.

### Revisión de unidad antes de mostrar las tarjetas

Subrayar cada sujeto de la pregunta y localizarlo en la unidad y el denominador. Una red de tramos permite modelar minutos entre puntos. Para hablar de pasajeros perjudicados se necesitarían datos adicionales sobre usuarios, aforo y uso. Un sensor no equivale a una familia. Si la pregunta cambia de población, cambiar el sujeto o detenerla y declarar la ampliación necesaria. Revisar también si el público entiende qué representa la referencia sin leer el modelo.

### Comité creativo experimental

Si se piden alternativas de varios agentes o una refutación independiente antes de HF-00, consultar [protocolo y CLI](committee/protocol.md). Solo ejemplos sintéticos. El coordinador convoca autores y revisores por separado. No se invocan modelos externos automáticamente. Los borradores no sustituyen el banco de preguntas.
