# Temporada 32 · 23 de diciembre de 2026

¿Puede repetirse un paisaje sin que dos capítulos se sientan iguales? Usamos los 403 episodios de T25, incluidos invitados, para mantener el universo de T26. Comparamos los 78 pares de cada temporada con distancia de Jaccard sobre 29 motivos (0 si ambos conjuntos están vacíos). Para el ritmo usamos los 12 pares consecutivos. Son etiquetas, no píxeles.

|Medida|Mediana de 31 temporadas|Borrador T26|Secuencia elegida|
|---|---:|---:|---:|
|Distancia media|0.739|0.808|0.765|
|Distancia consecutiva|0.781|0.848|0.783|
|Desviación poblacional del número de motivos|1.187|3.067|1.12|

El borrador dejaba un perfil vacío y reunía 12 motivos en otro. En el histórico el máximo fue 8. Fijamos por motivo el entero más cercano al recuento esperado combinado de T26 y distribuimos 62 apariciones de 21 motivos en 13 escenas de 3 a 6. El error medio respecto de esos recuentos baja de 0.708 a 0.207 por construcción. El redondeo deja fuera motivos infrecuentes.

El primer montaje dio 0.879 entre vecinos. Redistribuimos el sendero, las nubes y las rocas y reordenamos las escenas. El corte anterior al último ajuste daba 0.745. Conservamos el eco de 01 en 10 y dejamos el único horizonte sin árboles para 07. La variedad supera el cuartil superior histórico (0.758) y queda dentro del rango 0.622–0.802. Como control, 1000 repartos aleatorios independientes por columna con iguales cuotas dieron una desviación mediana de 1.671 motivos.

## Reproducción

Desde la raíz, Python 3.12 en entorno aislado, con datos de T25 y t26/results/scenario32.json del repositorio.

```sh
python -m pip install numpy==2.3.5 scipy==1.17.0
python -B discovery_labs/episodes/bob-ross/research/season32/season.py /tmp/season.json
```

Temporada_32_Bob_Ross.md fija el montaje editorial. El programa verifica orden, etiquetas, perfiles y prompts únicos y cuotas, y regenera el JSON del atlas. Dos ejecuciones independientes produjeron archivos idénticos. Sin red durante el cálculo. La selección y los textos son propuestas editoriales de IA. No se reconstruyen automáticamente las alternativas descartadas.

07, 10 y 11 coinciden en etiquetas con algún episodio anterior. El MAE retrospectivo combinado de T26 (0.710) sigue por encima del estacional (0.687). No validamos la temporada como predicción ni generamos imágenes. Si se renderiza después, volver a etiquetar los resultados para comprobar las cuotas reales.
