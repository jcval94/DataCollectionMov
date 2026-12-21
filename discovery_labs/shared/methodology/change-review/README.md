# T05 · Qué revisar cuando cambia un artefacto

El informe local responde **qué revisar, qué lo disparó y por qué ruta llega a cada pieza**. Es de solo lectura. Usa dos snapshots del mismo episodio en el formato existente de [intercambio](../contracts.json). No escribe en el banco, no recalcula estudios ni scores, no cambia HF ni otorga aprobación científica, editorial o de publicación.

## Reproducción sin descargas ni servicios

Con Node 20 o posterior, desde `discovery_labs/shared/methodology`:

```sh
node --test change-review/test.cjs
node change-review/examples.cjs baseline > antes.json
node change-review/examples.cjs editorial > despues.json
node change-review/index.cjs antes.json despues.json > revision.json
```

Cambia `editorial` por `source` o `scientific` para inspeccionar los otros casos. Si comparas `antes.json` consigo mismo, no solicita trabajo en un snapshot completo. Para evitar modificar cualquier expediente, usa un directorio temporal para las salidas.

| Caso ficticio | Resultado esperado |
| --- | --- |
| Redacción de la escena norte | E3 para esa escena; la escena sur, E1 y E2 no se tocan. |
| Cambia la fuente de evidencia norte | E2/HF para evidencia y afirmación; E3 para su escena. Indica la cadena y escala el pin desactualizado; no lo corrige por sí mismo. |
| Nueva evidencia científica, todavía no citada | E2 y verificación del alcance HF. No añade automáticamente un hallazgo a una escena. |
| Mismo contenido, sin dependencias sin resolver | `no_change`, lista de revisión vacía. |

El smoke de portabilidad de CI también ejecuta esta suite. El caso de la fuente verifica que identifica los mismos dependientes que la función previa de ciencia en un snapshot; T05 añade versiones, rutas, incidencias y la comparación entre dos snapshots, sin sustituir ese módulo.

## Cómo interpretarlo

- `changes`: IDs, campos modificados y revisiones previa/siguiente. `review`: candidatos a revisión con ruta de dependencia, motivo y gates. `issues`: enlaces faltantes, vencidos, inválidos o cambios no versionados. Un problema en cualquiera de los snapshots se informa, incluso si sus archivos son idénticos. `unaffected_in_snapshot` solo describe el grafo declarado.
- E1 se revisa cuando cambia la pregunta, sin volver a usar un resultado conocido como si se acabara de predecir. E2 revisa cambios científicos y sus dependientes. E3 revisa las escenas alcanzadas, incluyendo manualmente sus transiciones y, si cambia la promesa, apertura y desenlace. Para HF consulta el checkpoint y la [política de reapertura](../../RESEARCH_REOPEN_POLICY.md): una señal de riesgo no es una reapertura ni una autorización; un cambio editorial no reabre ciencia.
- Mantén IDs estables y aumenta revisiones para cualquier cambio. Modela dependencias mediante los campos del contrato y fija `ref_revisions` por ID (si no hay pin, se interpreta revisión 1). El informe usa enlaces anteriores y nuevos, para no ocultar dependientes al eliminar piezas. Para detectar un cambio de fuente detrás de la misma URL, registra en el payload una versión, huella o manifest de origen; el CLI no consulta fuentes externas. Si sabes que falta una relación, no uses `unaffected_in_snapshot` como prueba de independencia: corrige el export o marca revisión manual en el expediente. No analiza texto por semejanza.
- Para conservar el historial, guarda los dos snapshots autorizados y el informe como evidencia versionada, o sus referencias Git y las huellas que devuelve el informe, junto con la decisión humana por separado. No reemplaces la evidencia previa ni subas contenidos sensibles o con derechos no resueltos. Los ejemplos aquí son ficticios. Aún no hay adaptador al expediente real de Ross ni al futuro contrato T13.
- Código de salida 0: informe calculado sin incidencias de contrato (puede contener revisión de E1–E3); 1: informe con incidencias y revisión manual; 2: JSON, contrato, alcance o argumento no válido, sin informe.

Costos de ejecución: sin API ni dependencias nuevas; operación local. Validado en Linux con Node 24.24.0; sin prueba específica de Windows/macOS.
