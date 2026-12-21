---
name: story-review-lab
description: Proponer rutas, aislar una lectura ciega y comprobar títulos al revisar un borrador de AI Discovery Labs.
version: 0.1.0
---

# P05–P07 · Taller editorial experimental

Invocar expresamente desde este directorio con Node. `node index.cjs` devuelve el caso sintético, ocho escenas estimadas a 8 segundos (lectura de ensayo a unas 2.3 palabras/s), enlaces a bikes:c1, tres rutas, tres parejas SVG tempranas y ensayo final. `node test.cjs` ejecuta la comparación. Sin servicios externos. Los borradores nunca autorizan producción o publicación.

## P05 · Después de E2

1. Cargar [gates](../../EVALUATION_GATES.md), [apertura](../../skills/video-opening/SKILL.md) y [desenlace](../../skills/video-ending/SKILL.md). Rechazar investigación pendiente, resultados sin fuente y uso que exceda el permiso del claim. Si falta evidencia, entregar solo preguntas internas o archivar. No reabrir por ritmo.
2. `node index.cjs caso.json` acepta la estructura siguiente para el simulacro. Para casos reales, llamar a `routes(input, verified)` con función externa de confianza que coteje SHA256 del JSON exacto de cada tarjeta con el manifiesto revisado de E2 y aprobación científica. Por defecto bloquea. Jamás derivar el verificador de datos de entrada. Mantener fixtures aislados, incluso si alguien marca una tarjeta real como sintética. El catálogo se consulta con `require('./index.cjs').catalog`.
   
   ```json
   {"question":"¿Cambio?","cards":[{"id":"demo:c1","synthetic":true,"source":"ensayo v1","question":"¿Cambio?","fit":["layers","sim","simple"],"payoff":"El total se conserva","limit":"dos cortes","promise":"comparar estaciones"}]}
   ```

3. Revisar las condiciones declaradas de cada ruta y descartar por riesgo. Usar sensitive para evitar espectáculo y express para una ruta breve. En bicicletas elegir misterio si interesa la apuesta de llegar, capas si interesa enseñar a emparejar, simulación si interesa el supuesto de dos fotografías. El arco expresa intención, jamás emoción observada. El vínculo exacto por pregunta excluye temas ajenos. Elegir con JC. Añadir contexto o anécdota solo con fuente verificable. Sin ella omitirla. Con un nulo mostrar su intervalo y qué sigue sin poder distinguirse.
4. Escribir escenas como en demo().scenes. Exigir un ID por promesa abierta (open) y su pago posterior (close), fuente, imagen y CTA conectado. Auditar a mano analogías, causalidad, conclusiones intercambiables y transiciones. Los beats P00 de demo deben validarse junto a science.demo().bundle. Las otras rutas son esquemas, no cortes.

## P06 · Antes de entregar

Separar [ojos frescos](../../skills/fresh-eyes-audience/SKILL.md) de [retención](../../skills/video-retention-review/SKILL.md). A cada lector independiente enviar solo blind(scenes, profile), una vez y sin críticas previas. Comprobar que el texto y visual sean públicos. Pedir promesa, respuesta recordada, evidencia memorable, incertidumbre, primer tropiezo, ritmo, emoción expresada, voz y acción final. Tras la lectura vincular la observación a su escena.

```json
{"profile":"general","id":"bikes:s1","quote":"ciudad inventada","severity":"minor","reason":"Puedo olvidar que es ficticia","fix":"Mantener el rótulo de simulación"}
```

arbitrate(reports, scenes) exige citas y escala cualquier critical. Si hay discrepancia, escuchar de nuevo el tramo, separar factualidad (P03) de claridad, solicitar desempate independiente, mantener pendiente E3. diagnose(scenes, ids) aplica reglas léxicas y estructurales y sugiere arreglos. Puede omitir paráfrasis o marcar citas matizadas. Las hipótesis de atención carecen de medición.

## P07 · Empaquetado

pack('early', items) exige preguntas. pack('final', items, scenes, authorized) comprueba escena de pago y exige verificador externo sobre digest de título, SVG, escenas y promesa contra revisión humana de claims y corte. Los hashes de demo solo fijan el ejemplo sintético. El filtro léxico no entiende implicaciones. Revisar en 160×90, comprobar contraste y leer sin ampliar. No afirmar trayectorias individuales con dos instantáneas. Los símbolos son ilustraciones originales. Si se aprueba un experimento futuro, aleatorizar impresiones comparables por fuente y dispositivo, fijar ventana y tamaño antes y contrastar CTR junto a tiempo visto por impresión.

## Criterios y límites

Detener ante cualquier bloqueo de derechos, evidencia, CTA o pago. Rúbrica humana 0 ausente, 1 parcial, 2 claro para curiosidad, legibilidad, precisión, recuerdo, coherencia, voz y utilidad. Exigir ≥85% y todos los críticos. Dos rondas máximo antes de reformular. Sin revisión independiente mantener pendiente. Test local de desarrollo sobre presencia de texto e imagen frente a reglas en siete casos derivados. Primera ejecución 6/7 por límite de palabra tras vocal acentuada, corregido y repetido 7/7 contra 1/7. No mide creatividad, audiencia ni mejora sobre prompts. Faltan casos reservados, lectura independiente y prueba experimental de títulos. Versionar catálogo, regenerar hashes solo tras inspeccionar cambios y volver a evaluar escenas afectadas.

## Después del visto bueno de la revisión

Usar el [exportador local T10](VIDEO_EXPORT.md) para derivar locución, storyboard y contrato T13 de la misma versión aprobada. No usarlo para promover un borrador.
