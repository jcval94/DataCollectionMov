# P11 · Bitácora por episodio, etapa e intento

**Antes:** `plan()` daba estimación inicial, real y restante por fase, más una recomendación.
No conservaba intentos ni impedía que un consumidor iniciara otro. La salida `budget` y su CLI
no cambian. **Ahora:** `runAttempt()` actúa antes de un callback y `usageBudget()` produce
`budget_usage` 1.0.0, un registro separado del plan. No sumar ambos: son perspectivas de lo mismo.
No modifica ciencia, guion, derechos ni aprobaciones.

| Campo | Medición primaria |
|---|---|
| `input_tokens`, `output_tokens` | Conteos nuevos del proveedor o runtime; no repetir tokens del resultado guardado |
| `api_usd_micros` | Costo facturable confirmado; dividir entre 1,000,000 para USD; sin tarifarios inferidos |
| `cpu_ms` | Tiempo de CPU medido, no tiempo de pared |
| `human_ms` | Tiempo humano medido; dividir entre 60,000 para minutos |
| `cache_reads`, `cache_hits` | Lecturas y reutilizaciones confirmadas; medir CPU/tiempo humano de la lectura aparte |

Usar enteros no negativos o `null` por recurso. Cero significa que se sabe que no se consumió
ese recurso. El total de episodio y el de cada etapa incluyen intentos iniciados, pendientes,
fallidos, lecturas y aciertos de caché. `actual` conserva `null` si falta una medición;
`known` es la suma mínima conocida y `unknown` cuenta mediciones faltantes. Un intento fallido
puede haber consumido recursos. No sumar costos de episodios distintos como si sus techos
fueran compartidos.

## Integración local, sin paquetes

Requiere Node ≥20. Ejecutar desde `discovery_labs/shared/methodology`:

```sh
node optimizer/test.cjs
node --test optimizer/ledger.test.cjs
node validate.cjs --self-test
```

La [prueba ejecutable](ledger.test.cjs) muestra un consumidor completo con almacenamiento y
callback ficticios, incluidos costo perdido, recuperación de una copia JSON y concurrencia.
No se conectó ningún proveedor; los importes y tiempos de esos casos son simulados.

1. El operador conserva una política por episodio: `episode_id`, modo `offline`,
   `max_attempts_per_stage` y `caps` explícitos (costo API 0 y `api_authorization_ref: null`).
   Un techo no monetario `null` significa que no se exige techo para ese recurso. No cambiar
   la política de una bitácora existente ni resetearla al reintentar. Modo `authorized`
   exige techo de API positivo y referencia a permiso **verificado externamente**; el texto
   no autentica a JC. Ese modo existe para un consumidor autorizado, no para edición.
2. Cargar la bitácora canónica de ese episodio y llamar
   `runAttempt({policy,events,request,append,execute})`. El pedido fija `stage`, `attempt_id`,
   `kind` (`local`, `cache`, `api`) y `upper` (cotas de consumo). Conservar el mismo ID al
   repetir un envío, y usar uno nuevo solo para trabajo realmente nuevo. Una lectura de
   caché no quema un intento de ejecución y su costo API y tokens nuevos son 0.
3. `append(event, expectedCount)` debe comparar y persistir de forma atómica y durable en
   un almacén exclusivo del episodio, bajo bloqueo o transacción; no basta leer y escribir
   un JSON compartido sin bloqueo. Leer de nuevo después de una escritura concurrente.
   `execute(request)` solo corre tras persistir la reserva y devuelve `{outcome,actual}`;
   `outcome` es `ok` o `failed`. Guardar referencias a los comprobantes fuera de la bitácora,
   sin tokens de acceso, datos personales ni respuestas completas del proveedor. La función
   no crea almacenes ni llama a proveedores. El adaptador debe garantizar que `local` y
   `cache` no hacen red facturable y que el cliente respeta las cotas que reserva.
4. Si el ID ya está cerrado y el pedido es idéntico, devuelve `duplicate` sin ejecutar
   ni contar otra vez. Si sigue abierto, devuelve `unresolved_attempt`, incluso para un ID nuevo.
   Una excepción después de reservar exige reconciliar la ejecución original, no
   reintentar a ciegas. Un operador puede cerrar la reserva con un evento `finish` del mismo
   ID, después de verificar el resultado y antes de reanudar. Si no se puede recuperar un
   costo, registrar `null`; no borrar el intento para desbloquear. No hay reescritura
   automática de recibos históricos en 1.0.0.
5. Si una cota o medición faltante impide demostrar que queda margen, el recurso con límite
   bloquea antes del callback. Costo desconocido bloquea nuevas llamadas API, no trabajo
   local sin costo. Igualar un techo está permitido; excederlo no. El presupuesto no puede
   deshacer una llamada ni un sobrecargo real, que queda registrado y bloquea nuevas
   llamadas. Modo offline bloquea todo callback identificado como API, incluso gratuito;
   no es un firewall contra un consumidor que clasifique mal sus llamadas.
6. `usageBudget({policy,events,revision,synthetic})` genera el artefacto. El validador P00
   vuelve a calcular totales y rechaza reservas inválidas, eventos duplicados y
   totales alterados. Conserva el registro en un almacén operativo privado; solo subir a Git
   ejemplos sintéticos o reportes no sensibles. Los estados de presupuesto no equivalen a
   `RESEARCH_APPROVED` ni `STORY_APPROVED`.

**Límite:** no hay adaptador productivo, autorización de gasto, persistencia distribuida ni
verificación de una factura real en T11. No hay sustitución retroactiva de datos faltantes
por estimaciones. El límite por etapa cuenta ejecuciones locales/API, incluidas fallidas;
la caché es una lectura, no un reintento de cómputo.
