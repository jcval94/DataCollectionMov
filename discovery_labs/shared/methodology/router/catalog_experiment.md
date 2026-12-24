# Experimentos de orden · Bob Ross

Astra, 24 dic 2026. [Coordinación](https://github.com/jcval94/DataCollectionMov/issues/102) y [catálogo](catalog.md). Solo preparación privada. A4 conectará el productor. T19, publicación y voz conservan sus aprobaciones. Sound es la primera opción futura y está apagado.

## Repetir el ensayo

Desde la raíz con Python 3.11+, Git y Node 20+. Si el índice de #101 aún no está en main, recuperar su revisión de lectura una vez. Las pruebas posteriores no usan red.

```sh
# Solo para un checkout anterior a #101: git fetch --depth=1 origin 6412f359725446b7f74f68a46d01d1e7dbe0a422
R=discovery_labs/shared/methodology/router
python -m unittest discover -s "$R" -p 'catalog*test.py' -v
node "$R/test.cjs"
python "$R/catalog_prompt.py" intento-01.json
python "$R/catalog_prompt.py" intento-02.json --control
```

Los dos últimos comandos usan una frase sintética, la entrada de Ross del módulo de capítulos y el CLI de guion ya instalado. Validan la entrada y preparan un pedido de revisión. No se genera un guion. No se envía contenido a proveedores. Los avisos de evidencia de la entrada original conservan su vigencia. No interpretar la salida de validar como aprobación científica. Cada archivo requiere nombre nuevo. Si falta el índice o cambia su blob la variante con ejemplos se detiene. Nunca sustituirla en silencio por el control.

## Contrato del coordinador

- Para preparar un pedido, llamar a catalog_prompt.prepare con el catálogo, texto autorizado, ruta de traza e identificador. Devuelve el pedido solo en memoria y su comprobante. El camino predeterminado lee el índice verificado y añade JC-001 y JC-002. Para restringir por función usar functions con explicacion o transicion. La única fuente literal es [#101](https://github.com/jcval94/DataCollectionMov/blob/6412f359725446b7f74f68a46d01d1e7dbe0a422/discovery_labs/shared/editorial/README.md). El resto de la plantilla histórica de guion, incluidas sus referencias de oficio, se mantiene fijo en ambos brazos. Este control mide el bloque adicional de originales verificados.
- Para comparar etapas usar catalog_experiment.experiment. El ejecutor de A1 valida dependencias, llama adaptadores de confianza y registra únicamente salidas efectivas. Cada adaptador recibe el resultado anterior, pedido y referencias externas permitidas. Devuelve Observation con un artefacto JSON, IDs externos efectivamente usados y coste observado en USD o null. La lista de disponibles incluye revisión de paquete y conexión. Las consultas de originales quedan separadas de los IDs externos reportados por el adaptador. Una llamada acredita entrega del contexto, sin demostrar que el modelo adoptara un estilo.
- Registrar versión exacta del modelo y adaptador, nivel de razonamiento, configuración, evidencia, presupuesto, duración, voz, semilla o null, número de réplica y versión del pedido en controls. No guardar claves, razonamiento privado, guiones ni valoraciones en el pedido. Usar referencias de resultado que permitan recuperar el artefacto autorizado. Si falta una medición de coste el total es null. Los costes observados por etapa siguen disponibles.
- Cada escritura de traza se hace por reemplazo atómico. Si aparece running tras una interrupción, revisar los eventos completados y el resultado pendiente antes de decidir otro intento. Conservar el intento anterior y usar identificador y archivo nuevos. No reintentar automáticamente operaciones de pago. Versionar el comprobante saneado junto a cada experimento. Mantener artefactos privados y votos separados del repositorio público salvo autorización expresa.

## Comparación

Congelar la mirada de Hankins, evidencia, pregunta, duración y final. Usar la estructura de partes como factor independiente de C2. Para medir solo el orden, intercambiar dos pasos independientes y hacer que cada uno reciba la salida anterior. Para comparar cuándo mostrar JC, mantener las habilidades y pasar exposure con el ID del paso donde se introduce el bloque. Para medir presencia, comparar con exposure='control'. La validación mecánica de capítulos no lee prosa y no sirve para inferir el efecto creativo del orden.

Identificar los textos con códigos aleatorios, alternar el orden de lectura y reservar la clave. Registrar por separado con rate el código de lector, nota sobre 10, continuidad, comentario y condición ciega. El lector recibe únicamente el resultado. paired_delta exige dos trazas completas con controles iguales y votos ciegos del mismo lector ligados a cada traza. Devuelve puntos de B menos A para una pareja. Repetir con semillas emparejadas, publicar todos los pares y declarar incertidumbre. Las valoraciones históricas carecen de orden registrado y quedan fuera.

## Bitácora

- E01. Inventario d5537b6 y ejemplos 6412f35. Tres pruebas de lectura, selección por función y ausencia de fuente. Ninguna apertura atribuida sin cotejar se promueve a cita original.
- E02. Ensayos sintéticos con orden intercambiado, control vacío de ejemplos y exposición diferida. Se inyectaron una interrupción, referencias desconocidas, coste ausente, voto fuera de rango y lector incompatible. El intento interrumpido conserva el paso previo. La verificación del pedido real controla que el sistema y el texto de trabajo sean idénticos y que solo se agregue el bloque de ejemplos al pedido del usuario.
- E03. La revisión inicial de Ruff señaló 17 incidencias de estilo. Se corrigieron en el alcance del PR. Las pruebas no evalúan retención ni creatividad. No hay notas nuevas de JC ni costes de generación.

- E04. Integración local con main c79309c tras #106 y #107. 21 pruebas de catálogo, 51 del router y 27 de partes. Si se incluye partes, exige capítulos antes y bloquea guion si falta su salida. El paquete de A4 se inventaría como fuente, solo el adaptador puede entrar al plan. Para intercambiar el primer paso se compara la posición efectiva de los ejemplos, incluidos sus IDs, aunque cambie el nombre de la primera habilidad.
- E05. Al simular #108, la prueba de deriva seguía exigiendo la procedencia antigua. Ahora se inyecta una divergencia y una alteración de manifiesto contra la procedencia que corresponda al checkout.
