# Hilo del episodio · inventario previo al cambio

27 dic 2026 · base d9384611 · sin modelos ni producción. Se revisaron #123 y #127 integrados, #125 y #126 abiertos. No asumir que una rama abierta está instalada.

| Responsable y consumidor | En la base | Cambio previsto y frontera |
|---|---|---|
| shared/editorial → router/catalog_examples + preparar.py → agentes ADL | El selector automático lee originales JC-001 y JC-002. JC-003/004 son atribuciones históricas. #126 conserva dos propuestas IA, no originales | Conservar la selección. Aplicar aprendizajes con enlace inmutable al índice de esa rama, sin incorporar descartes ni atribuir al autor la prosa de IA |
| shared/skills/lenguaje-de-los-datos y primer-espectador → investigador y JC | Extracción de lenguaje guiada y ronda de preguntas con voto y replay. No hay elección automática de trama | Misma decisión humana. Reutilizar decisiones_editoriales de la entrada para votos. #125 evalúa empaque en otra rama |
| shared/skills/video-opening y packages/guion/skill → Claude, Codex, agentes por prompt | Dos opciones, dos o tres o tres más favorita según entrada. #123 avisa si faltan nombres. El soldado de JC-003 ni siquiera tiene nombre | Una ronda ciega y un catálogo. Separar el primer gancho de la introducción |
| shared/methodology/capitulos → planificador JS y guion mapa | Dependencias documentadas/editoriales, permutaciones y ablación reales. C5 exige reparto, R1 trunca a 60 s | Mantener mediciones históricas y ofrecer perfil explícito de investigación por partes con tensión sin reparto |
| capitulos/partes → lector y montajista | Revisa rótulos, pendientes y retorno, genera TRANSICIONES.md. Compartir palabras no prueba necesidad | Conservar ensayo de cortes. Añadir la unión literal en el plan de escritura |
| guion/fichas.py y guion.py → redactor, revisor, T10 | Ya existen abre/paga, claims, orden, ritmo, curva y T13. Sin prueba de aristas completas, extremos conjuntos ni motivo para dejar abierta una pregunta | Extensión privada del plan, independiente del contrato de producción |
| video-retention-review, fresh-eyes-audience, video-ending y reflexiones-finales → lectores | Revisiones humanas. Alarmas de ritmo y de nombres en CLI no miden retención ni significado | Preguntas, regreso de imagen y lectura independiente. No puntuar por coincidencia de palabras |
| packages/narrative_dna y ytb_history → analista | Análisis local y corpus externo. FEC documenta 56 de 58 cortes con pendiente y lagunas de transcripción | Aprender el relevo, no copiar prosa ni inferir efectos en audiencia |
| packages/montaje → harness-video | Plan y ensayo aquí, edición y producción allá | Cambio de escena en cada puente. Sin generación de medios |
| sincronizar.py → instalación .claude | Exportación por árbol Git con hashes. Los productos externos mantienen versiones fijadas. AI-News-Daily/AGENTS aún cita harness-video en el apartado manual | Actualizar solo instalación activa. Respetar redirecciones, perfil de noticias y copias históricas |

[Corpus e integridad](https://github.com/jcval94/ytb_history/tree/main/docs/editorial/fec) · [índice local](../../shared/editorial/README.md) · [aperturas evaluadas](https://github.com/jcval94/DataCollectionMov/blob/2eea5c89bc2e76d25b22ba4799fc086992259803/discovery_labs/shared/editorial/README.md) · [voz original](../../episodes/bob-ross/storytelling/antefuturo/guion.md).

## Qué cambió en la lectura

Las frases de la tabla son propuestas de prueba del agente. No son citas de JC ni sustituciones del texto aprobado.

| Antes | Después | Qué comprobar |
|---|---|---|
| Hoy vamos a analizar los datos de un programa de pintura. | Si tapo las fechas de estos dos paisajes, ¿cuánto apostarías a que sabes cuál salió primero en televisión? | El oyente puede jugar antes de saber el resultado. R2-04 orienta la apuesta. |
| En este video veremos una temporada imaginaria. | Habíamos terminado trece paisajes para una temporada que Bob Ross no alcanzó a grabar. ¿Y si todavía pudiéramos comparar nuestra apuesta con la suya? | Reservar el modo de comparación, no prometer una victoria. R2-03 orienta el desfase temporal. |
| Entrenamos una red Y ENTONCES hicimos un mapa. | La red apenas distinguió qué paisaje salió primero PERO eso deja otra duda, ¿puede reconocer qué paisajes se parecen? | El giro cambia la pregunta. El mapa es una elección editorial. La red no lo causó. |
| Hicimos el mapa Y ENTONCES buscamos anomalías. | Dos pinturas se enciman en el mapa POR LO TANTO volvemos a sus ingredientes para ver si coinciden también ahí. | Contrastar la proyección con los motivos originales. Solo usar si existe ese par. |

### Lectura de Ross sin tocar el original

Orden de revisión de este ejercicio: instrucciones locales, índice y fuentes de los PR, corpus FEC, capítulos y partes, guion y fichas, comandos por versión, contraste editorial y científico. Referencias consultadas JC-001 (transformación), JC-002 (secuencia de emisión), R2-03 y R2-04 (interés), #127 (voz directa). No hubo un lector humano nuevo ni voto simulado.

En [FEC01](../../episodes/bob-ross/storytelling/fec01/guion.md) el gesto de mirar a un lado sostiene una pregunta visual y vuelve con el cuadro terminado. En [Antefuturo](../../episodes/bob-ross/storytelling/antefuturo/guion.md) lo que cambia es la medida de una vida. La plaza solemne y el corte a la ardilla nos permiten reírnos de la obsesión por mejorar. Al final, cinco años dejan de ser un plazo para perfeccionarse y pasan a ser tiempo para conocer a alguien. La última imagen narrativa son los caminantes. El regreso de la fogata y la invitación al fanart están en créditos. Conservaría ambos registros de voz.

| Pista y pregunta | Recompensa y soporte | Riesgo o decisión |
|---|---|---|
| Introducción → 18. ¿Contra quién me comparo después de cinco años? | Del yo anterior a la persona que aún no conocía. Retorno de tiempo y perfección, lectura editorial | «Quizás esto sea el dogma…» puede perder al oyente antes del corte. Probar el tiempo cómico con espectadores. No aplanar el discurso por su solemnidad deliberada. |
| Parte 1 → 14. ¿Qué volvió posible una comparación décadas después? | Hankins y los siete diseños. Véase [investigación 11](../../episodes/bob-ross/storytelling/APRENDIZAJE_11_TEMPORADA_QUE_EXISTE.md) | «Y entonces me enteré…» recupera una promesa real. El conector oral no es por sí solo un fallo. 2024 alude a la serie, no a la primera aparición pública ni al descubrimiento. |
| Reto de dos cuadros → moneda. ¿Se puede reconocer el tiempo? | FEC01 usa Ridge, 50.24 %. En el final se cuenta el 51.40 % exploratorio de la red, frente a la meta del 60 % de la [variante 89](../../episodes/bob-ross/storytelling/c32/variante-89/ARQUITECTURA.md) | Orden de emisión entre temporadas, no fecha de pintura. La moneda sirve de remate, no prueba igualdad estadística ni ausencia de evolución. |
| Parte 3 → 15. ¿Se puede anticipar su creatividad? | [Prueba de temporadas](../../episodes/bob-ross/storytelling/APRENDIZAJE_06_TEMPORADA_Y_MAPA.md). La mejora no alcanza el umbral. La galería es imaginación rotulada. | «La cabaña la tengo» es el mayor riesgo. Sin contraste congelado y doble anotación, una semejanza visual no puntúa el pronóstico. Alternativa solo para deliberación de JC: «Me salió la cabaña y hasta el río congelado. Nomás que yo necesité dos cuadros para juntarlos. ¿Eso cuenta? Todavía no lo sabemos». |
| Fogata → 17 y 18. ¿Quién acompaña al vaquero? | El cero de una ficha entra en conflicto con la imagen de dos caminantes. La pregunta humana vuelve al espectador. | Confirmar fuente visual y permiso antes de montaje. Una etiqueta no agota la obra. Los años corresponden a emisiones. No dar por hecho el envío del correo sin confirmación del autor. |

**Mapa editorial de muestra para esa lectura**, fuera del guion. Conservar una transición solo si explica el siguiente paso.

1. El reto deja una diferencia mínima frente al volado PERO falta saber qué sí distinguen los motivos. Al intercambiarlo con el mapa se pierde la pregunta por el parecido. Cortar de la moneda a dos paisajes.
2. La proyección puede ocultar diferencias POR LO TANTO conviene cotejar los motivos de las excepciones. Sin la proyección no se entiende qué se pierde. Del mapa a la fogata.
3. El vaquero destaca en la tabla PERO todavía no sabemos si está solo en los cuadros. Es una rama abierta que se separa al imaginar la siguiente temporada y se reúne en el bloque 17. Conservar la pregunta durante la galería. No sostener que el vaquero motivó entrenar el pronóstico.
4. Ya hay una apuesta de trece escenas PERO ¿contra qué se podría contrastar si Ross no grabó esa temporada? Mostrar lienzos de espaldas. Contar los siete diseños antes quitaría al espectador la posibilidad de apostar sin conocerlos.
5. La ficha no recoge a los caminantes POR LO TANTO volvemos a mirar qué cambió en cinco años. Pasar del cero al detalle y dejar silencio. El giro humano es interpretativo, no un resultado del modelo.

## Experimento reproducible

Base d9384611. Python 3.13.9, Node 20.12.2, Windows, solo biblioteca estándar, sin servicios ni gasto. En la copia local parcial se verificaron los archivos versionados pertinentes. Para repetir desde la raíz de un clon del PR:

```sh
python discovery_labs/packages/guion/comparar_ross.py
python discovery_labs/packages/guion/sincronizar.py --revisar
python -m unittest discover -s discovery_labs/tests -p "test_guion*.py"
python -m unittest discover -s discovery_labs/tests -p "test_montaje_adl.py"
python -m unittest discover -s discovery_labs/tests -p "test_narrative_router.py"
node discovery_labs/shared/methodology/capitulos/test.cjs
node discovery_labs/shared/methodology/capitulos/partes/test.cjs
```

Para comparar, ejecuta el mismo comparar_ross.py también en una copia de d9384611, ubicándolo en el mismo paquete. Imprime código de salida, veredicto si aplica, bloqueos y avisos. No sumar estas cifras para puntuar calidad.

| Caso | Base | Resultado de la revisión |
|---|---|---|
| FEC01, guion anterior | revisar GO 26 avisos, auditar REVISAR 16, curva 0, orden VE EL ORDEN, mapa GO 3 | revisar GO 25 avisos, demás resultados iguales. El mapa corresponde a esta versión solamente. |
| #127 original libre | Los cuatro comandos rechazan la ausencia de encabezados de escena | Igual. La copia temporal conserva voz por bloques y excluye acotaciones y créditos. No se fabrican claims ni mapa. |
| #127 copia de lectura | revisar 1 bloqueo y 17 avisos, auditar REVISAR 3, curva 1, orden CIEGO | revisar 1 bloqueo y 16 avisos, resto igual. Faltan metadatos. Ninguna calificación del autor se deduce de ello. |
| Y ENTONCES, salto, arista omitida o conector solo | No había plan literal | Se rechazan en plan. En locución la marca inicial es solo aviso. |
| Caso ajeno a Ross, luz verde | Ejemplo YouTube pasaba sin contrato de hilo | Cuatro puentes y dos pagos válidos. La luz vuelve con otro sentido antes del CTA. |
| Palomas verdes POR LO TANTO sube el café | Sin prueba semántica | Pasa sintaxis y se rechaza en lectura. No hay motivo que vincule el color y el precio. |
| Cierre de descuentos | Sin cotejo de extremos | Bloqueo si contradice el plan. Si también se cambia el plan pasa estructura y se rechaza en lectura por abandonar la luz. |
| Pregunta abierta, fracaso del modelo e hipótesis contrariada | Sin estado justificado | Mutación sintética del registro. Requiere explicación en el final. No evalúa el rendimiento de un modelo real. |
| Humor y apertura sin personaje, 75 s en capítulos | Aviso por nombre y tope de 60 s | Se conserva el chiste. La entrada por partes mantiene 75 s, exige conflicto y conserva la regla breve para Short. |

La base dio 34/35 en guion. El ensayo de Windows falló por rutas absolutas con barras escapadas. Un primer ajuste sensible a mayúsculas no bastó. Con la corrección separada [#128](https://github.com/jcval94/DataCollectionMov/pull/128) se reprodujo el plan. El conjunto local con ambos cambios dio **47 guion, 7 montaje, 2 activación, 23 capítulos y 27 partes**, todos verdes. Instalación actualizada por exportación de 15 archivos más constancia. En Windows sin #128 sigue aplicando la incidencia de la base.

Huella SHA-256 del texto final antes y después: `91d128790e8c6bed29cf3ddbe9d6f903afd1530312af268739734a0585d17741`. No se cambiaron los episodios, su aprobación, los perfiles externos ni las copias congeladas. No se llamó a YouTube ni se midió retención real. Los ensayos distinguen integridad del plan y juicio editorial. Queda para JC decidir si probar una pausa más corta antes de Peapod y cómo acotar la comparación del bloque 15.
