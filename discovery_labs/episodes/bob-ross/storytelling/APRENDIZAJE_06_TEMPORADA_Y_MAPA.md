# APRENDIZAJE 06 · ¿Puede una máquina imaginar los siguientes trece paisajes?

Ross sí dejó trabajo preparado para otra temporada. El contraste con lo que una máquina imagina a partir de los 403 episodios puede convertirse en un momento especial de tu video. Sus pinturas preparadas y la continuación de Hankins se mantienen fuera del entrenamiento.

**Jugamos a no conocer cada una de las temporadas 11 a 30.** En cada ocasión, enseñamos al modelo solamente el pasado. La pregunta es si acierta mejor que una referencia sencilla.

![Tres comparaciones de error](../research/t26/figures/comparacion.svg)

- **Episodio:** el modelo aprende de un máximo de trece fichas anteriores. Brier, error cuadrático de las probabilidades, 0.1002 frente a 0.0996 histórico. No bate el histórico.
- **Temporada:** con las seis anteriores y datos históricos, el error baja de 0.727 a 0.690 apariciones por motivo de 13. Mejora 5.0%; objetivo 10%. No basta.
- **Combinación:** simulamos mil temporadas por origen con cada configuración, usando sus propias predicciones como contexto. MAE 0.710 frente a 0.687 de temporada sola. El árbol de dependencias mejora 7.3% el error de coocurrencias frente a motivos independientes, pero el remuestreo de perfiles existentes es aún más fiel. Variedad no basta para validar la hipótesis.

Por ejemplo, el predictor exploratorio para la primera ficha de S32 indica 89% árboles, 33% montañas y 35% lagos. Estas cifras son salidas del modelo que no superó las reglas de aceptación, no probabilidades validadas de lo que Ross habría hecho. No se generan cuadros atribuidos a él. Una temporada de ficción se puede mostrar como tal.

## En el espacio multidimensional sí ganamos algo

![Utilidad del PCA](../research/t26/figures/pca_utilidad.svg)

Con tres de doce direcciones estandarizadas, la pérdida de reconstrucción se reduce 28.2% vs 100 subespacios aleatorios de igual tamaño. Preservamos parcialmente los diez vecinos de cada ficha (Jaccard medio .443). Sigue habiendo pérdida; no vemos una verdad artística secreta. En el eje más defendible de T25 está el contraste mar ↔ árboles/montañas/nieve. El signo de la dirección es arbitrario.

**Propuesta de continuación:** construir el recorrido visual del mapa y verificar las fuentes de los caminantes; reservar los estudios adicionales si no aportan a los doce minutos. [Plan de todas tus preguntas](../research/t26/PENDIENTES_EDITORIALES.md) · [Métodos y resultados](../research/t26/README.md). Revisión científica pendiente y resultados congelados; no hay difusión ni autorización de guion todavía.
