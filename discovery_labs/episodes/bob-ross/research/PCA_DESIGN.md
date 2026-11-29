# Pregunta pendiente obligatoria — PCA e interpretación de los paisajes

Estado: PLAN_ONLY / NO EJECUTADO. Subpregunta de BR-09, conectada con BR-07; no crea una investigación principal número 15. Solicitada expresamente por JC al cerrar esta conversación.

## Pregunta

**Si aplicamos análisis de componentes principales (PCA) a las etiquetas de los episodios, ¿qué representa cada vector principal? ¿Son ejes interpretables del repertorio de paisajes, contrastes entre motivos, cantidad de etiquetas positivas o efectos de cómo se construyeron los datos?**

Pregunta asociada: ¿la diversidad del catálogo se describe mejor mediante gradientes continuos que mediante grupos separados?

## Qué debe explicarse

- Una fila es un episodio y una columna es un indicador de presencia/ausencia; no se está aplicando PCA a píxeles, colores o estados emocionales.
- Cada dirección principal v_j es un vector de pesos de variables, de longitud uno. El score t_ij = (x_i - media) · v_j sitúa al episodio i sobre ese eje. Si se estandariza, sustituir por z_i y explicitar el cambio.
- No confundir direcciones (eigenvectores/components_), scores por episodio, autovalores ni cargas. Exportar direcciones V y, si se usan cargas V sqrt(Lambda) o correlaciones variable-score, nombrar cada matriz según su definición y escala.
- La primera dirección maximiza la varianza de la representación elegida; las siguientes maximizan varianza restante con ortogonalidad. Esto no garantiza significación artística ni independencia estadística.
- El signo global de un eje es arbitrario; positivos/negativos describen polos de la representación centrada, no juicios de valor. Invertir todos los signos no cambia el resultado.
- No asignar títulos como «Alaska», «felicidad» o «enfermedad» por intuición. Nombrar los ejes después de examinar pesos, scores, ejemplos de ambos extremos, contraejemplos y estabilidad; aceptar «sin interpretación estable».
- Si autovalores son cercanos, los vectores individuales pueden rotar/intercambiarse: evaluar el subespacio, no atribuir significado fijo a PC1/PC2 tras alinear solamente signos.

## Diseño acotado, sin resultados anticipados

1. **Población y variables:** 381 episodios GUEST=0 como referencia; sensibilidad explícita con 378 al retirar S09E10/S15E04/S26E10, cuyas etiquetas son todas cero. No inferir que los cuadros están vacíos. Usar las 64 etiquetas sin flags de autoría, excluir constantes registrando cuáles, y auditar subtipos, redundancias y columnas compartidas. EPISODE/TITLE, autoría y temporada no entran como motivos; temporada e invitado pueden usarse después como anotaciones externas descriptivas.
2. **Representaciones:** comparar etiquetas auditadas y 12 familias. SNOWY_MOUNTAIN activa tanto montaña como nieve en las familias: documentar el solapamiento. Una familia agregada no es una variable independiente por construcción. Evitar que el mismo contenido cuente varias veces sin evaluación explícita.
3. **Escala:** comparar PCA centrado sin escalar y PCA centrado y estandarizado. En una variable binaria la varianza es p(1-p): estandarizar cambia el peso relativo de motivos raros. No aplicar normalización automáticamente ni escoger la versión por una historia más atractiva. No confundir whitening posterior con estandarización de variables.
4. **Modelo:** PCA lineal como descripción exploratoria. Mostrar un contraste categórico adecuado, por ejemplo MCA (M09 del catálogo), si es factible y aporta una comparación interpretable. PCA queda identificado por su nombre, sin inventar un ID del catálogo compartido. MCA usa otra geometría: sus inercias no se comparan directamente con porcentajes de varianza de PCA.
5. **Contraste independiente:** análisis paralelo con un nulo definido de antemano (por ejemplo permutación de cada motivo dentro de temporada sobre una representación sin dependencias lógicas incompatibles) y remuestreo por temporadas reajustando PCA. El nulo preserva prevalencias por temporada; especificar qué dependencias rompe y cómo se tratan las tautologías. No interpretar los 31 bloques como una muestra aleatoria de toda la producción de Ross.
6. **Estabilidad:** alinear componentes/signos cuando estén identificados; si hay autovalores cercanos, comparar ángulos/subespacios. Medir estabilidad de las variables dominantes y del significado; no basta con una varianza explicada alta.
7. **Explicación por eje:** varianza explicada individual/acumulada; pesos positivos y negativos dominantes, prevalencias, episodios de ambos extremos y del centro, incertidumbre de estabilidad y un nombre provisional justificado. Publicar todos los coeficientes; interpretar solo las dimensiones defendibles, no forzar narrativa en las de baja señal.
8. **Utilidad y cierre:** comprobar si los scores siguen sobre todo cantidad de etiquetas, tres filas de ceros o redundancias. Si predominan efectos de codificación, decirlo. Si hay gradientes estables, contrastarlos con agrupamientos y combinaciones sin circularidad: PCA y clusters sobre el mismo CSV no se validan artísticamente entre sí.

## Entregables al ejecutar en la siguiente etapa

- Matriz de variables y transformaciones, exclusiones justificadas, código, versiones y manifiesto.
- CSV separados de direcciones, scores, autovalores/varianza y cargas si se calculan, con diccionario.
- Figura de varianza explicada frente al nulo; mapa de pesos; plano de episodios con n y ejes etiquetados; comparativa de sensibilidad.
- Inspector accesible con episodio, título, etiquetas, score y pertenencias a grupos. Pinturas solo con derechos verificados; sin ellos, ficha de atributos y enlaces autorizados.
- Texto que responda la pregunta original en lenguaje claro: qué significa cada eje interpretable y qué no permite concluir.
- No hay resultados de PCA en este documento; este diseño no autoriza audiovisual ni equivale a aprobación científica.

## Fuentes metodológicas

- [Documentación oficial de PCA](https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.PCA.html): centra sin escalar automáticamente; direcciones, varianza y proyección.
- [Ejemplo oficial sobre escalado](https://scikit-learn.org/stable/auto_examples/preprocessing/plot_scaling_importance.html): el escalado puede cambiar los ejes.
