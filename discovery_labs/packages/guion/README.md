# Guion de AI Discovery Labs

## Investigación larga por partes

Lee [hilo](skill/references/hilo.md), el [catálogo](skill/references/aperturas.md) y la
[bitácora con inventario, casos y resultados](BITACORA_HILO.md). El plan privado extiende
[fichas](FICHAS.md). La elección de JC, la evaluación semántica y las aprobaciones se mantienen humanas.

Desde la raíz de un clon del PR, sin red, con Python 3.11+ y Node 20. No se usa un proveedor de IA.

```sh
python discovery_labs/packages/guion/sincronizar.py --revisar
python .claude/skills/guion/scripts/guion.py revisar discovery_labs/packages/guion/ejemplos/youtube/ejemplo_video.md --hilo discovery_labs/packages/guion/ejemplos/youtube/hilo.json
python .claude/skills/guion/scripts/guion.py prompt discovery_labs/packages/guion/ejemplos/youtube/ejemplo_video.md --tarea apertura
```

El primer ejemplo debe terminar con GO técnico y lectura pendiente. El segundo imprime el pedido privado,
que incluye los aprendizajes y el catálogo. Un agente escribe las cinco opciones. La CLI no genera prosa sola.
Para encargos de ADL usa preparar.py como indica AGENTS.md. En la comparación con control se mantiene la misma
guía general y solo cambia la inyección de originales JC-001/002.

### Ronda con memoria

Congela un archivo ronda.json con tema, duracion y voz como texto y opciones como lista de cinco objetos
con id estable, mecanismo y texto. Usa IDs exclusivos por ronda. Reserva la clave, el expediente y la huella.

```sh
python .claude/skills/guion/scripts/guion.py ciega ronda.json > lectura.md
python .claude/skills/guion/scripts/guion.py ciega ronda.json --votos notas.json --registro recibo.json
```

El primer comando escribe solo la lectura en stdout y muestra ronda_sha256 en stderr. Conserva esa huella.
En notas.json pon ronda_sha256, fuente como texto y votos como lista ordenada de cinco objetos con numero
(1 a 5), valor (1 a 5, admite decimales) y motivo opcional literal. El segundo comando verifica el orden
y la huella, confirma y crea un recibo nuevo con decisiones_editoriales compatible con capítulos.
Vuelve a leer el recibo para recuperar los motivos y decide qué explorar. Conserva los archivos autorizados
en la bitácora versionada, con otro nombre por revisión. No publiques la clave antes del voto. No hay
sincronización de cuenta ni escritura automática en el índice positivo. Para probar sin votos humanos
usa el caso sintético test_ciega_registro_literal_inmutable en test_guion_hilo.py.

A4 · [Coordinación](https://github.com/jcval94/DataCollectionMov/issues/102). La fuente está en skill/. La copia instalada se compara con el árbol Git de la fuente. Para cualquier encargo de Jake o Astra, leer AGENTS.md, discovery_labs/AGENTS.md y la guía del episodio antes de abrir la skill. Claude usa su descripción y CLAUDE.md. Las reglas del episodio y T10 tienen prioridad. Una revisión de texto no aprueba la investigación, T19 ni la producción.

## Uso y recuperación

Desde la raíz con Git, Python 3.12 y Node 20 o posterior (probado en Linux con 3.12.16 y 24.24). Sin instalaciones Python externas. El adaptador de guion es único y el router del catálogo es el existente. Integrar [#105](https://github.com/jcval94/DataCollectionMov/pull/105) antes de A4. Sin el coordinador el pedido falla de manera explícita. El control requiere el mismo coordinador.

```sh
P=discovery_labs/packages/guion
python "$P/sincronizar.py" --revisar
python -m unittest discover -s discovery_labs/tests -p 'test_guion_adl.py' -v
node discovery_labs/shared/methodology/capitulos/test.cjs
python -m unittest discover -s discovery_labs/shared/methodology/router -p 'catalog*test.py'
```

Ensayo privado de revisión con un texto sintético. El pedido completo sale por la salida estándar. Evita registrarlo en Actions. La traza guarda identificadores y huellas. Para cada intento conserva en Git la traza revisada y la bitácora, y mantén el borrador y el pedido fuera del repositorio. No sobrescribir trazas ni mezclar votos y guiones. Para otro intento usar una ruta nueva.

```sh
tmp=$(mktemp -d)
echo "Texto sintético." > "$tmp/borrador.md"
python "$P/preparar.py" "$tmp/borrador.md" "$tmp/A.json" > "$tmp/pedido-A.json"
python "$P/preparar.py" "$tmp/borrador.md" "$tmp/B.json" --control > "$tmp/pedido-B.json"
```

La revisión predeterminada consulta JC-001 y JC-002 en el índice fijado de #101. Ni el control ni el pedido personal consultan notas para decidir el texto. No inferir imitación, creatividad o retención a partir de una consulta. El comando genérico guion.py prompt permanece disponible para los consumidores históricos y por sí solo no instrumenta la revisión. Para un estudio de orden usar [el protocolo](../../shared/methodology/router/catalog_experiment.md).

### Instalación y reversión

Tras confirmar cambios en la fuente, generar con `python "$P/sincronizar.py" --exportar "$tmp/nueva"`. Comparar contra la instalación anterior y su constancia antes de aplicar un diff revisado. El exportador solo acepta una ruta inexistente y escribe desde objetos Git de esta distribución, con revisión del árbol independiente del checkout. El copiador anterior queda en el historial y en el origen. Aquí solo admite comparar. No actualizar otros productos. Para volver a la versión anterior abrir un worktree separado en c79309ca48af85f65f373caa593e7fe2797e6afd y usar su CLI instalada. Sin borrar ni reemplazar trabajo local.

## Bitácora del 24 de diciembre

- A4.1. Desde la instalación pública de c79309c se recuperaron 11 archivos idénticos. El [primer commit](https://github.com/jcval94/DataCollectionMov/commit/46fd301c3c5e4d370a954cf9c594090200301b49) conserva el árbol 4b37df7050ead41c37ebd4de48091a792386ee3e. 39/39 casos idénticos, incluyendo 8 salidas distintas de cero. La paridad conserva incluso los fallos previos de plantilla y no es certificación editorial.
- A4.2. [C4 en origen](https://github.com/jcval94/harness-video/pull/30) fijado a 0ec590045935472133911a6001e33cbd49becf9b. Para repetir, desde ese checkout ejecutar `python docs/transferencia-adl/paridad_guion.py --destino ../DataCollectionMov/discovery_labs/packages/guion/skill`. En el árbol final cambiaron solo SKILL.md y scripts/copiar.py. 34/39 iguales contra origen y cinco cambios previstos de salida en prompt al incluir la guía. Al comparar con la instalación local mediante --origen se esperan 39/39. Sin alterar el editor ni el contrato T13.
- A4.3. En una copia temporal con tests/datos/guion del origen, exponer la carpeta skill como .claude/skills/guion. Ejecutar test_guion y test_guion_orden excluyendo test_exporta_contrato_t13_valido_y_lo_lee_contrato_t13 y test_copia_del_contrato_es_la_fijada, que necesitan al editor. Primer intento 33/34 por omitir dos insumos de ensayo_ani. Con episode_plan.json y production_script.md, 34/34 antes y después. Los insumos privados se quedan en origen.
- A4.4. Las cinco pruebas públicas cubren instalación, deriva, protección de edición local, descubrimiento documental y pedido. El descubrimiento comprueba las instrucciones que reciben Claude, Astra y Jake. Falta observar sesiones reales independientes. La prueba de pedido comprueba bloqueo sin #105 y compara control y tratamiento al instalarlo. Prueba local conjunta con #105 sobre c79309c, 5/5 y 21/21 del catálogo tras corregir la prueba de procedencia en #105. Capítulos 22/22. Ruff señaló imports y check explícito en subprocess, ya corregidos. No se ejecutaron modelos, voz ni publicación.

## Activación por episodio · 24 de diciembre de 2026

El pedido privado sin entrada explícita usa la arquitectura de Ross FEC01. Para otros temas declara
`episodio` en el encabezado y pasa la entrada correspondiente. La ruta debe estar en
`discovery_labs/episodes/<id>/` o en los ejemplos de capítulos. Se valida la entrada y se transmite
su pregunta central. La verificación del texto contra el mapa completo sigue siendo un paso aparte.

```sh
D=discovery_labs
G=.claude/skills/guion/scripts/guion.py
tmp=$(mktemp -d)
printf '%s\n' '---' 'episodio: demo-bicis' '---' 'Ejemplo inventado.' > "$tmp/ejemplo.md"
python "$D/packages/guion/preparar.py" "$tmp/ejemplo.md" "$tmp/demo.json" \
  --entrada "$D/shared/methodology/capitulos/ejemplos/sintetico/entrada.json" > "$tmp/pedido.json"
python "$G" revisar "$tmp/ejemplo.md" --adl --json  # se espera REVISAR, faltan las partes
python -m unittest discover -s discovery_labs/tests -p 'test_guion*'
node discovery_labs/shared/methodology/router/test.cjs
```

El coordinador envía la guía completa, incluso en el contraste sin originales de JC. El control
técnico `prompt --sin-skill` conserva el aislamiento. La CLI activa la revisión de ADL por
`proyecto: ADL`, por ubicación en `discovery_labs/episodes/` o mediante `--adl`. Un archivo
privado sin esas señales necesita `estilo: partes` para activar los controles de forma voluntaria.
No se infiere el proyecto por el tema. El experimento de anunciar cada rótulo sigue siendo opcional.

### Bitácora de activación

- En d0b98db, las nueve pruebas de guion pasaban aunque faltaba el contenido de la referencia en el
  pedido, el coordinador fijaba el ejemplo de Ross y la revisión podía omitir las reglas sin encabezado.
- Con la nueva ruta, bicicletas y rachas de básquetbol conservan su pregunta y duración. Un borrador
  con otro identificador se rechaza antes de crear traza. El caso de panadería detecta numeración
  repetida, saltos y pregunta ausente. Una petición de episodio por el nombre del estilo inicialmente
  pedía aclaración. Se incorporó al enrutamiento con prueba de regresión.
- La comprobación del catálogo rechazó correctamente un cambio local sin confirmar en el router.
  Repetir desde un checkout limpio de la revisión que se mide.
- Entorno Linux, Python 3.12.16 y Node 24.24.0. Pruebas locales sobre archivos versionados,
  13 de guion, 21 del catálogo, 22 de capítulos, 27 de partes y 66 de montaje. Sin proveedores.
  Esto mide enrutamiento, entrega de contexto y estructura. Quedan fuera la adopción por un modelo,
  la calidad de la historia, el ensayo del guion privado y la revisión independiente de JC.
