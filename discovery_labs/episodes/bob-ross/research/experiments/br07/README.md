# BR-07 — ¿Gramática compositiva o gramática del catálogo?

Ross tomó clases de pintura durante su destino en Alaska en una carrera de veinte años de servicio militar; su técnica de óleo húmedo sobre húmedo y el formato de The Joy of Painting (1983–1994) hacen interesante preguntar si existe una selección recurrente de motivos. El Smithsonian conserva tres versiones de *On a Clear Day*: el episodio etiquetado no equivale a un único objeto físico. Véase [contexto histórico documentado](../../CONTEXT_BRIEF.md) y [diccionario](../../../DICCIONARIO.md). Las etiquetas no miden intención, posición espacial, emociones ni composición visual validada.

## Resumen ejecutivo · O1, exploratorio, sin aprobación científica

Población anfitrión 381, sensibilidad 378 por tres registros de ceros; invitados 22 aparte. 403 episodios y 31 temporadas. 66 pares archivados (34 q BH <.05), más cabaña–invierno como contraste aislado. El filtro descriptivo de revisión (efecto absoluto ≥2 por 100, conteo observado o esperado ≥10, q nominal ajustada <.05; p aislada para CABIN/WINTER; excluir solapamientos) retiene candidatos, **no confirma relaciones artísticas**.

| Relación | Observado / esperado global / esperado intratemporada | Interpretación |
|---|---|---|
| Lago–río | 3 / 42.64 / 37.53 | Déficit en 31/31 temporadas informativas; S07E06, S25E04 y S29E06 son los únicos tres casos y llevan cascada. Posible frontera de anotación, no imposibilidad. |
| Lago–mar | 0 / 11.69 / 11.36 | Cero anotado en este corpus; no imposible. |
| Árbol–mar | 7 / 30.79 / 30.25 | Déficit 24/24 temporadas informativas; existen siete excepciones. |
| Río–cascada | 34 / 12.37 / 13.61 | 2.75× global; 4 cascadas sin río anotado. |
| Montaña–lago | 74 / 51.57 / 51.40 | Afinidad; 26 positivas, 3 negativas, 2 empates descriptivos. |
| Cabaña–invierno | 28 / 11.96 / 13.14 | Lift 2.34; IC archivado de lift [1.80,2.90], 2,000 remuestreos de temporadas; 17 temporadas positivas y 10 negativas. |
| Montaña–nieve | 102 / 57.48 / 59.27 | 98/102 llevan SNOWY_MOUNTAIN: la misma columna activa ambas familias. No promover. |
| Estructura–sol | 6 / 8.38 / 8.23 | q BH .523: no respaldo de asociación con estos datos. |

**Nuevo O1 acotado:** cinco tríos establecidos en [protocolo](PROTOCOL.md); mar+nubes+rocas 18 vs 3.01 independencia total o 6.27 conservando mar+nubes (18/31=58.1%; 77/381=20.2% base). Es el único que pasa el filtro descriptivo. Cabaña+invierno+montaña: 13 vs 4.71 ingenuo, pero vs 11.02 conservando el par; pequeño. Río+cascada+rocas 14 vs 6.87 conservando el par, exceso 1.87/100 por debajo de umbral; lago+río+cascada 3 vs 0.30, soporte insuficiente; montaña+nieve+árboles mecánico. El segundo baseline **no** preserva las otras dos parejas: no se afirma interacción genuina de tercer orden. Sin pruebas de significancia nuevas para tríos.

### Qué aporta respecto del PR #20
El [PR #20](https://github.com/jcval94/DataCollectionMov/pull/20) sigue abierto como borrador no fusionado; head `5b9af7aec4df4bc7802a95d07dcf9f9dd7b658cb`. Se leyeron CONTINUATION_PROTOCOL.md, CONTINUATION.md, run_continuation.py, render_continuation.py, continuation_manifest.json y continuation_guide.html. La tabla incrustada permite comprobar 91/91 tablas 2×2 y esperados globales/estratificados contra Bronze y 67/67 contra archivo de main, incluyendo 3 exclusiones de diccionario y 22 candidatos de 88 contrastados. Su pipeline ya contiene convolución exacta estratificada, Holm, 399 remuestreos por temporada y omit-one-season, además de sensibilidad 378; **no se reejecuta**. Los resultados derivados completos no están versionados y HTML materializa solo 381; no se verifica numéricamente su sensibilidad 378 ni se certifican p/IC. No se importan como evidencia integrada: `pr20_audit_input.json` contiene exclusivamente la tabla pública en su rama con SHA de fuente; `audit_report.json` contiene el cotejo y los valores de incertidumbre del borrador, explícitamente separados de la evidencia en main. No se lee/promueve PCA ni clustering de ese PR.

### Reproducibilidad
Desde esta carpeta con Python ≥3.11 (stdlib, sin red):
```sh
python -B analyze.py
python -B render.py
python -B -m unittest discover -s tests -p 'test_*.py' -v
# QA browser opcional (requiere Playwright + Chromium instalado)
python -B tests/browser_qa.py
```
Antes del cálculo exige SHA del CSV original/coincidencia con manifiesto archivado, identidad 403 registros atlas/Bronze, familia OR y flags, 66 parejas, gates HF-02 PENDING y audiovisual BLOCKED. No modifica fuentes ni resultados históricos. Rebuild alternativo con `--out /tmp/br07-rebuild` para ambas etapas. `manifest.json` da SHA-256 de insumos, código, resultados y metadatos de figuras.

| Archivo | Contrato |
|---|---|
| `pairs.csv` | 67 pares, celdas 2×2 y marginales, lift, exceso/100, q y p **archivadas**, contribución agregada por temporada, sensibilidad 378 e invitados. |
| `seasons.csv` | 2,077 celdas (67×31), cada n, márgenes, esperado y diferencia: detalle descriptivo, no p, ni replicación temporal. |
| `ontology.csv` | Nueve jerarquías candidatas auditadas, violaciones por ID; el n=0 nunca prueba implicación. |
| `cases.csv` | Cuatro celdas completas por par preseleccionado, IDs + título + flag cero; no se validan físicamente. |
| `triples.csv` | Cinco tríos; ocho celdas, E total y E condicionado al par, sensibilidad 378 y casos positivos. |
| `pr20_audit_input.json` / `audit_report.json` | Fuente congelada y auditoría **solo lectura** de #20; incertidumbre separada del archivo principal, sin promoción. |
| `index.html` | Informe con tres SVG inline, tabla completa, muestras de cuatro celdas y deep-links al atlas, descargas CSV. Vista estática offline si están los archivos vecinos y atlas existente. |

### QA y límites
10 tests PASS (verificación independiente de datos decisivos desde etiquetas crudas, 67 2×2, 2,077 celdas, 91 tablas #20, reglas, cinco tríos, links, gates, hashes y reconstrucción byte a byte). El intento local de Playwright falló: no existe el ejecutable chromium_headless_shell. Se incluye script para 360/390/768/1280/1440 y teclado; no se marcan aprobados escritorio/móvil antes de QA real. No se acredita la interpretación artística de las etiquetas por reproducir un número. No se ha descargado ni redistribuido pintura o video; licencia CC BY 4.0 aplica a datos de FiveThirtyEight/Walt Hickey.

### Decisión de continuación/cierre
1. **Prioridad:** auditoría lago–río y sus tres excepciones contra imágenes autorizadas y muestra de casos con una sola etiqueta. Si el patrón es una convención de anotación, cerrar la interpretación compositiva; si se conserva tras auditoría, llevar diseño de replicación temporal y modelo condicional a HF-02.
2. **Trío costero:** proponer control log-lineal completo que conserve TODOS los pares, validación por temporadas retenidas y corrección por lista preespecificada solo tras gate. Si no hay señal incremental, cerrar como coocurrencia descriptiva.
3. **Cabañas–invierno:** preservar evidencia y valor docente; no buscar significancia adicional. Los tríos con escaso soporte y efectos pequeños quedan archivados. Montaña–nieve dependiente del diccionario no es descubrimiento y estructura–sol no muestra señal ajustada.
4. **No activar** O2 (replicación formal por épocas, modelos multietiqueta) u O3 (validación artística y rivales adicionales) hasta la decisión humana específica. No cambia banco, guía integrada, checkpoints, registro, ni BR-14. Preguntas para HF-02: ¿autorizar revisión acotada de anotación lago/río? ¿priorizar evidencia costera si los permisos y medición lo permiten? Sin decisión, mantener borrador y evidencia.
