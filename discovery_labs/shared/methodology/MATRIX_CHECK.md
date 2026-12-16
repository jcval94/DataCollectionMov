# Verificación independiente de referencias • 15 dic 2026

Se extrajeron 55 URL únicas de [la matriz](REUSE_MATRIX.md). Las 50 rutas de archivo se leyeron en GitHub mediante fetch_file, con el SHA exacto del árbol respectivo de los cinco citados. Todas devolvieron identificador de blob y contenido. Se inspeccionaron las primeras tres líneas y se contrastaron en detalle seis ejemplos.

| Repo | Commit abreviado | Archivos leídos | Comprobación dirigida |
|---|---|---:|---|
| DataCollectionMov | 60329f2073 | 16/16 | validate_entry_pack.py acepta entry_pack, catálogo y guía opcional. |
| AI-News-Daily | a1fc777645 | 19/19 | preview_render.py separa build_preview_plan y render_preview, además de _watermark. context_budget.py implementa optimize_agent_state. |
| ADNarrativa | 7cfb0ff633 | 7/7 | chain_detector.py combina relation_based_chains y sequence_based_chains. |
| mvp-agent-factory | 077130bfef | 4/4 | SKILL_CONTRACTS.md describe contratos dedicados a diseño de evaluaciones y harness. |
| narrative | 904d0276ee | 4/4 | NARRATIVE_PRINCIPLES.md distingue principios y prueba de lectura. |

La revisión respalda la existencia de las rutas en esos commits y los ejemplos de correspondencia. Quedan fuera los cambios posteriores en las ramas, la reproducción de evaluaciones externas, el recuento histórico de árboles y cualquier inferencia de licencia o permiso. Solo se consultaron las fuentes. No se transfirieron implementaciones.

Para repetir, deduplicar los enlaces de archivo en el Markdown, separar propietario, repo, SHA y ruta tras /blob/, comprobar que el SHA coincide con el de /tree/ del mismo repo y leer cada ruta en ese SHA. Registrar por separado enlaces rotos, contenido vacío y divergencias funcionales.
