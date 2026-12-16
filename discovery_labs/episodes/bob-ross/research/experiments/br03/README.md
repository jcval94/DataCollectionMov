# BR-03 · ¿Cambió el repertorio? O1 descriptivo terminado

Ross llevó la pintura de paisajes a 31 temporadas de televisión. Comparamos el catálogo de episodios, no una serie longitudinal de pinceladas ni fechas de creación. Protocolo congelado antes de calcular; una primera comprobación de esquema corrigió los nombres literales DIANE_ANDRE/STEVE_ROSS antes de obtener resultados.

| Era ordinal | n GUEST=0 | Nubes n/N | Diversidad Jaccard de 12 familias | Diversidad 64 etiquetas | Familias presentes medias |
|---|---:|---:|---:|---:|---:|
| S01–10 | 119 | 64/119 = 53.8% | .649 | .693 | 3.63 |
| S11–20 | 125 | 65/125 = 52.0% | .670 | .718 | 3.62 |
| S21–31 | 137 | 38/137 = 27.7% | .697 | .732 | 3.34 |

Las nubes bajan **26.0 puntos porcentuales**, mayor diferencia absoluta de las 12 familias; cascadas suben 7.3 pp (7/119 a 18/137). En la última era, dos episodios al azar del catálogo tienden a diferir más en sus perfiles aun con menos familias registradas en promedio. La distancia Jaccard media aumenta .048 en familias y .039 en 64 etiquetas; con los tres ceros fuera, .643 a .692 y .688 a .728, respectivamente. No es prueba de cambio estilístico, quiebre, independencia de los motivos ni diversificación de todas las temporadas. Las eras son ventanas ordinales fijadas previamente; la estimación por era incluye pares entre temporadas de esa era. El HTML muestra también diversidad dentro de cada temporada.

**Cierre de O1 descriptivo:** no buscar otros cortes significativos ni ajustar beta-binomial sin revisión. Se conserva el diseño original BR-03 para una posible O2, no aprobada. GUEST=0 es población por flag, no autoría verificada; véase el contraste documental de S29E06 en el informe de cierre.

## Reproducir
`python analyze.py`; `python analyze.py --check`; `python -m unittest -v test_br03` desde esta carpeta. Dependencias: Python 3.11+ y stdlib, snapshot original. Los dos ficheros gzip conservan todos los conteos, denominadores, intervalos Wilson descriptivos y diversidad por temporada/era para las tres poblaciones y dos representaciones. HTML autónomo con tabla de calor y sensibilidad, sin imágenes protegidas. QA estática y tests; navegador pendiente por falta de binario y CDN 403. No publicado en lector; sin O2/O3, HF-02 PENDING.
