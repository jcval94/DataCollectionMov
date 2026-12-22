# QA de transferencia · 21 diciembre 2026

Base y método: PR #77, commit a37ac2b9f70cdc2a4e40f67de906e7a8ddd35dbd. Python 3.12.16, biblioteca estándar. Se usó el código exacto de la revisión base en copia de archivos recuperados; no un generador paralelo.

## Pruebas ejecutadas

- [x] Generación de ambos Markdown por el reproductor.
- [x] `--check` local.
- [x] Repetición en un directorio temporal con solo JSON y reproductor; comparación byte a byte de las dos salidas. `--check` allí correcto.
- [x] Alteración de salida en la copia: `--check` falla.
- [x] Cinco mutaciones rechazadas: ID duplicado, referencia desconocida, desenlaces iguales, viable solo con metadatos, nota /100 en escena.
- [x] Recuento: 7 IDs únicos, 7 viabilidades condicionales, menú sin notas, pruebas ni respuestas previstas. El texto de las preguntas es fuente única JSON y los Markdown se reconstruyen.
- [x] Revisión de lectura del menú: cada escena se entiende sin la anterior, propone apuesta y revelación; temas independientes. Se evita prometer resultados, se distingue ejercicio hipotético/documento.
- [x] Inventario y fuentes declaradas, sin cuerpos descargados, sin imágenes copiadas, derechos de edición pendientes.
- [ ] Voto de JC, revisión histórica independiente, cotejo paleográfico y factibilidad científica: pendientes. No ejecutar investigación todavía.

Hashes SHA-256 de los archivos de ronda:
- JSON `afcf16272cd87f6327bb19ccdf100121ce44a8f7e1c60e65e42f5326e1135c24`
- Menú `24e0a7f42122ba01b75490a6682ce0759e7c27a76541b3415bdec0ec5f8110f3`
- Pruebas `578983d34512f3da0c81ec788e41fe532028ac9cca0bcfe64bdf729591122adb`

## Deficiencias observadas y propuestas (no modificar metodología compartida en este PR)

1. **Contrato no exige cardinalidad de primera ronda.** Mutación a una sola pregunta fue aceptada por render(), aunque la ruta pide 6–8 salvo justificación de calidad. Propuesta: modalidad de primera ronda con cardinalidad y campo de excepción motivada; mantener fixture de una pregunta para test unitario. Verificar rechazo de 5/9 sin excepción.
2. **Fuente estructural vs fuente real.** Mutar la URL F1 a `x` fue aceptado: campo no vacío satisface validador. La incidencia de F7 (inserción aparente en Wikisource) y F2b (procedencia anterior dudosa) muestra por qué el estado declarativo no basta. Propuesta: URL válida, fecha, editor/edición, localizador y estado de cotejo separados; comprobación offline del registro, no forzar red en replay.
3. **Viabilidad parcialmente validada.** El código permite viable si alguna fuente tiene pasaje aunque otra necesaria esté pendiente. Nuestra ronda tiene las siete en condicional; anexo describe faltantes. Propuesta: campos separados `insumos_requeridos` (estado por fuente) y `dato_faltante`, no tratar un texto aislado como suficiente para comparación. Test de viable con un insumo requerido ausente.
4. **Rúbrica y datos de pruebas no estructurados.** E1 va aparte por diseño; no existe enlace verificable entre IDs de E1 y JSON ni un campo de dato faltante a renderizar. Propuesta: pequeña sidecar versionada opcional con IDs, niveles, fórmula y razón; validar identidad y recomputar aritmética sin mostrar notas. El anexo de esta ronda incorpora faltantes dentro de prueba, visuales de contraste y límites.
5. **Representación documental y aprendizaje.** Un mismo manuscrito puede traer fecha de lectura, revisiones y variantes editoriales; catálogo F8 identifica el impreso del 24 de febrero pero la transcripción alternativa cierra el 21. Propuesta: entidad `historical_document` y entidad `edition_or_witness`, unidad explícita; nunca agregar variantes al denominador como obras independientes. No cambiar el manifiesto aquí.
6. **Complementos personales portables.** El README pide PDF y voz adecuada; el entorno no dispuso de TTS español verificado. Propongo una receta portable de voz + atempo y prueba de decodificación, con estado opcional. Conservar textos y fuentes, no binarios personales en Git.

El ahorro de IA está demostrado sólo para ensamblaje/reproducción (cero solicitudes al modelo); no existe telemetría comparable para cuantificar ahorro de ideación ni evaluación humana de calidad. Este es el primer ensayo independiente de transferencia, no prueba de generalización a todos los corpus.
