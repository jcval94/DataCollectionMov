# APRENDIZAJE_07 · ¿Quién encendió la fogata?

En la colección de paisajes televisivos de Ross hay una excepción que sirve como pista. Buscamos PERSON en las 403 fichas de *The Joy of Painting*. **Una sola dio positivo: Campfire (S03E10), la fogata con un vaquero.** Es 1 de 403 (0.25%) y 1 de 381 sin marca de invitado (0.26%). El [canal oficial](https://www.youtube.com/watch?v=L5bXkI0-pEg) identifica al vaquero junto al fuego. Entre esas 381 fichas tampoco hay retratos marcados; los tres retratos del catálogo corresponden a invitados. [Respuesta reproducible](results/answer.json).

## La escena que JC quería encontrar

> ¿Quién encendió esta fogata? Buscamos personas en todo el catálogo. Sólo una ficha nos devolvió una: un vaquero junto al fuego.

La pregunta es retórica: el vaquero es la única persona anotada, no conocemos la acción de encender el fuego ni su identidad. Abrir con el misterio y revelar primero el episodio; después mostrar el recorrido de las 403 fichas hasta que quede una. Los 103 episodios con huellas materiales y ninguna persona ni retrato anotados son apoyo opcional, no reemplazo de la respuesta.

**Límite breve en pantalla:** «según las etiquetas del catálogo». El [reportaje de 2019](https://www.wral.com/archive/18506890/) también describe dos caminantes en Morning Walk (S17E11), ficha con PERSON=0. El [alcance T23](../../storytelling/APRENDIZAJE_04_ALCANCE_ROSS.md) documenta la discrepancia, los tres retratos invitados y sus créditos. No se afirma haber visto los 403 cuadros, ni que Ross nunca pintara otra persona fuera del catálogo. No ocultar la discrepancia si se habla de presencia visual; se puede usar como nota breve sobre límites de datos. No reproducir pintura o vídeo sin permiso.

## Qué falló en la entrega anterior y cómo evitamos repetirlo

El dato decisivo ya existía en T23, pero T27 empezó por los 103 casos con huellas humanas. Convertimos la cautela sobre Morning Walk en otra investigación de omisiones, y diseñamos una muestra de 60 antes de contestar explícitamente al espectador. Confundimos «resolver quién es la excepción del dataset» con «auditar ausencia de personas en todos los lienzos». El muestreo puede ser útil para un objetivo de calidad de anotación, pero no es condición para cerrar el recuento exacto ni para el giro narrativo dentro del catálogo.

JC confirmó el 22 dic que la recompensa buscada era el único registro PERSON, la fogata. La nota 5/5 se conserva. Este ajuste mantiene evidencia, población y límite, cambia la jerarquía de la explicación y retira el bloqueo innecesario. La [skill Primer espectador](../../../../shared/skills/primer-espectador/SKILL.md) recoge el control reutilizable.

## Anexo opcional · auditoría de etiquetas

Se preserva el análisis previo: 103/403 con alguno de doce rastros materiales, 103 sin PERSON o PORTRAIT. Incluir senderos y fuego eleva la unión a 128. Los recuentos de 381 sin flag son 102 y 127. No sumar motivos solapados.

La [muestra](results/sample.csv) y [clave](results/key.csv) permanecen congeladas, sin observaciones ni tasa estimada. Si se abre por separado una auditoría, entregar la muestra a dos revisores ciegos a etiquetas y clave, registrar versión, tiempo, fuente, sí/no/ambiguo/no verificable y adjudicar. Ponderar por 127/399 y 272/399; no tratar los casos sin acceso como ausentes. Los casos seleccionados documentalmente van aparte. No se exige esta fase para la respuesta tabular.

## Comprobación

Desde esta carpeta, Python 3.12.16, NumPy 2.3.5 y SciPy 1.17.0 de T25. Ejecutar `python -B audit.py ../.. salida` en carpeta nueva. Comparar con results por diff. Verificador comprueba el único PERSON, su FIRE=1, ausencia de invitados/retratos en esa ficha y los tres retratos invitados. Cero llamadas pagadas. La revisión científica y permisos del recurso audiovisual siguen separados, de acuerdo con la [definición general de Done](../../../../video-plan/DONE_ROSS.md).
