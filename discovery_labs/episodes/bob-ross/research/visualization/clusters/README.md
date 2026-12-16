# Laboratorio de agrupamientos · BR-09

**DRAFT / O1 parcial · HF-02 PENDING · O2 WITHHELD · audiovisual BLOCKED.**

Complemento independiente reconstruido sobre `main` posterior al PR #28,
commit `14e5be757bc7002c3b1490370df9d0e3e705f93c`. Se solicitó recuperar el
laboratorio local de la rama `viz/ross-clusters` y su `ross-clusters.patch`;
no se localizaron sus bytes en GitHub ni en los artefactos accesibles.
**El parche de este directorio es reconstruido**, no una copia verificada del
original. Las nueve pruebas reportadas originalmente no se contabilizan aquí.

## Alcance y ruta de lectura

- [HTML](index.html): comparación del silhouette Jaccard O1 y tamaños de todos
  los grupos para k=2…6. Escalas fijas −1…1 y 0…381, tablas exactas,
  inspector y CSV/JSON mediante el núcleo compartido ADL. El mayor silhouette
  archivado corresponde a k=2 (~0.333); no demuestra una tipología artística.
- [Vista integrada](../integration/cluster_review.html): se conservan aquí
  perfiles de las doce familias, advertencia de tamaño mínimo, matrices de
  coasignación y representantes k=4. No se recalculan ni duplican en el complemento.
- Representantes archivados para las cinco k; únicamente k=4 cuenta con
  asignaciones por episodio. Las etiquetas numéricas son locales.
- Tres episodios con 67 ceros; 51 episodios GUEST=0 de perfil exacto único según
  el soporte calculado previamente por el [atlas](../atlas/index.html) sobre
  los 403 episodios. No son necesariamente outliers métricos ni cuadros vacíos.
  El atlas conserva sus filtros, selección e inspector; los enlaces identifican
  episodios sin copiar el universo completo.
- [Catálogo](methods.json): k-medoids archivado y tres métodos PLAN_ONLY.
  Se puede añadir una descripción de método PLAN_ONLY sin modificar el
  renderizador. No se permiten artefactos/estados medidos adicionales; las
  comparaciones cuantitativas futuras exigen autorización explícita, protocolo
  y un adaptador revisado con evidencia y universo común.
- [HF-02 v02](../../../human_feedback/HF-02/v02/report.html): único destino
  para los controles O2 históricos de sensibilidad/ARI/LOSO. No se leen,
  reproducen ni exportan tales valores en el complemento. No se importan
  resultados del PR #20, no hay nuevos modelos y no se altera el checkpoint.

## Reproducción y pruebas

Desde la raíz del episodio (Python 3.10+; Node.js para las pruebas JS):

```sh
python research/visualization/clusters/build.py
python research/visualization/clusters/build.py --check
python research/visualization/clusters/tests/test_clusters.py
node --test research/visualization/clusters/tests/configs.test.cjs
python ../../shared/visualization/validate_manifest.py \
  --manifest research/visualization/clusters/manifest.json --repo-root ../../..
python research/render_guide.py
python research/visualization/integration/test_integration.py
```

El manifiesto registra SHA-256 de fuentes, código, catálogo y núcleo.
El generador verifica los hashes previamente archivados en los manifiestos
de ejecución y de atlas, población, asignaciones k=4 y restricciones de gates;
falla ante un cambio de autorización en lugar de promover resultados.
Las pruebas no ejecutan modelos. El HTML es autosuficiente (sin CDN),
con tablas de respaldo graduables, navegación local e IDs estables.

QA real opcional (Playwright + un Chromium funcional):

```sh
python research/visualization/clusters/tests/browser_qa.py --chromium /ruta/a/chromium
```

Validación local: 11 pruebas Python, 2 pruebas Node del complemento; 43 del episodio,
5 de integración, 2 de configs integradas, QA estático de guía y entry pack.
La representación estática en PDF permitió inspeccionar texto y tablas de respaldo,
pero Playwright no pudo arrancar porque falta el ejecutable real de Chromium.
No activar flags de escritorio/móvil hasta verificar visualmente el navegador.
La aprobación científica y la actualización del lector son decisiones separadas.

## Archivo de recuperación

`ross-clusters.patch` es el diff reproducible de este complemento y sus enlaces
de integración respecto de la base citada, incluidas fuentes, HTML generado y
pruebas. El propio archivo se excluye de su contenido para evitar autorreferencia.
Puede verificarse mediante `git apply --check` en un checkout limpio de la base;
no aplicarlo sobre una rama donde ya exista el complemento. No sustituir la
historia del artefacto original ni los checkpoints previamente archivados.
