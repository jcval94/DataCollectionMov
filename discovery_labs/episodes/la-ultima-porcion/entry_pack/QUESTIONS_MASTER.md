# Banco canónico preliminar · pendiente de voto y evidencia

## LP-01 · ¿Cuánto cambia el mapa del hambre al cambiar de código postal a AGEB?
- Método: Interpolación espacial y Monte Carlo (M17, origen libre).
- Datos: Necesidad estimada y población por manzana, SHP CP/AGEB.
- O1: Medir diferencia de cobertura ponderada por población frente a Población ponderada por superficie vs manzana.
- Contraste: Bootstrap por unidades territoriales y sensibilidad a borde.
- Rival: La diferencia puede ser efecto de grano y no de necesidad real.
- Visual: mapas lado a lado con misma escala; panel adversarial de sensibilidad; inspector con ID, fuente, n y límites.
- O2/O3: Solo tras O1 medido con insumos suficientes y revisión contextual pertinente; Solo tras O2 ejecutado y decisión humana explícita; si no, mantener bloqueado.

## LP-02 · ¿Qué pasaría si cada donante entregara al comedor más cercano?
- Método: Dijkstra y asignación por proximidad (M21, ALG-41).
- Datos: Donantes potenciales, receptores, red vial y capacidades verificadas.
- O1: Medir kg factibles y minutos por kg frente a distancia euclidiana / asignación por cercanía.
- Contraste: Contraste pareado de tiempos de red y línea recta con IC por zona.
- Rival: La distancia mínima puede ignorar capacidad y horarios.
- Visual: mapa de rutas y ECDF de tiempos; panel adversarial de sensibilidad; inspector con ID, fuente, n y límites.
- O2/O3: Solo tras O1 medido con insumos suficientes y revisión contextual pertinente; Solo tras O2 ejecutado y decisión humana explícita; si no, mantener bloqueado.

## LP-03 · ¿Puede una red optimizada rescatar más comida que la intuición?
- Método: Flujo de costo mínimo con déficit (M21, ALG-32).
- Datos: Oferta apta, demanda, capacidades, costos de transporte.
- O1: Medir kg adicionales factibles y costo por kg frente a vecino más cercano factible.
- Contraste: Bootstrap por día o escenario de diferencias contra el baseline.
- Rival: La ganancia puede desaparecer con error de oferta.
- Visual: Sankey y barras de diferencia con intervalo; panel adversarial de sensibilidad; inspector con ID, fuente, n y límites.
- O2/O3: Solo tras O1 medido con insumos suficientes y revisión contextual pertinente; Solo tras O2 ejecutado y decisión humana explícita; si no, mantener bloqueado.

## LP-04 · ¿Dónde colocaríamos el primer banco de alimentos si empezáramos desde cero?
- Método: MCLP / p-mediana con SpOpt (M21, ALG-33).
- Datos: Sitios candidatos admisibles, población y matriz de tiempos.
- O1: Medir población cubierta dentro de umbral explícito frente a sitio céntrico y sitio más poblado.
- Contraste: Sensibilidad de cobertura por umbral y remuestreo territorial.
- Rival: Un sitio que maximiza cobertura puede excluir periferias.
- Visual: mapa de cobertura y curva instalaciones-cobertura; panel adversarial de sensibilidad; inspector con ID, fuente, n y límites.
- O2/O3: Solo tras O1 medido con insumos suficientes y revisión contextual pertinente; Solo tras O2 ejecutado y decisión humana explícita; si no, mantener bloqueado.

## LP-05 · ¿Podemos prescindir de los almacenes?
- Método: Simulación discreta y pickup-and-delivery (M21, ALG-81).
- Datos: Flujos directos y con hub, ventanas, conservación, capacidad.
- O1: Medir kg entregados aptos, costo y retrasos frente a operación centralizada factible.
- Contraste: Comparación pareada de escenarios diarios sobre iguales insumos.
- Rival: Consolidación puede ser indispensable para ciertos productos.
- Visual: diagrama de flujos y distribución de retrasos; panel adversarial de sensibilidad; inspector con ID, fuente, n y límites.
- O2/O3: Solo tras O1 medido con insumos suficientes y revisión contextual pertinente; Solo tras O2 ejecutado y decisión humana explícita; si no, mantener bloqueado.

## LP-06 · ¿Cuántas camionetas necesitamos realmente?
- Método: CVRP/VRPTW con OR-Tools (M21, ALG-33).
- Datos: Flota, capacidad, tiempos, horarios, inventarios.
- O1: Medir kg marginales por vehículo y costo frente a ruta fija con misma flota.
- Contraste: Bootstrap por día de curvas marginales y prueba de sensibilidad a capacidad.
- Rival: Más flota puede no mejorar si la capacidad receptora limita.
- Visual: curva de rendimiento marginal; panel adversarial de sensibilidad; inspector con ID, fuente, n y límites.
- O2/O3: Solo tras O1 medido con insumos suficientes y revisión contextual pertinente; Solo tras O2 ejecutado y decisión humana explícita; si no, mantener bloqueado.

## LP-07 · ¿Qué ocurre si mañana desaparece el principal donante?
- Método: Monte Carlo de interrupciones (M17, ALG-73).
- Datos: Serie de donaciones y dependencias, rangos de oferta.
- O1: Medir distribución del déficit posterior al fallo frente a oferta promedio determinista.
- Contraste: Intervalo empírico por bloques y comparación contra donantes aleatorios.
- Rival: La vulnerabilidad puede venir de receptores o logística.
- Visual: abanico de escenarios y pérdidas por donante agregado; panel adversarial de sensibilidad; inspector con ID, fuente, n y límites.
- O2/O3: Solo tras O1 medido con insumos suficientes y revisión contextual pertinente; Solo tras O2 ejecutado y decisión humana explícita; si no, mantener bloqueado.

## LP-08 · ¿Qué sucede si se bloquean las principales vialidades?
- Método: Grafo OSRM y reruteo por escenarios (M21, ALG-41).
- Datos: Vías verificadas, capacidad y escenarios de interrupción.
- O1: Medir cambio en tiempo y demanda no cubierta frente a red intacta.
- Contraste: Sensibilidad por porcentaje de arcos y bloqueos aleatorios comparables.
- Rival: El escenario extremo no equivale a pronóstico de desastre.
- Visual: mapas de accesibilidad antes/después; panel adversarial de sensibilidad; inspector con ID, fuente, n y límites.
- O2/O3: Solo tras O1 medido con insumos suficientes y revisión contextual pertinente; Solo tras O2 ejecutado y decisión humana explícita; si no, mantener bloqueado.

## LP-09 · ¿Cuál es el costo de distribuir los alimentos de manera equitativa?
- Método: Optimización multiobjetivo (M21, ALG-66).
- Datos: Demanda por zona, capacidad, costos y grupos agregados.
- O1: Medir frontera costo-cobertura-equidad frente a minimizar costo sin criterio de equidad.
- Contraste: Sensibilidad a pesos e IC por escenario de la brecha territorial.
- Rival: Equidad depende de definición y calidad de denominador.
- Visual: frontera Pareto con cobertura de zona peor atendida; panel adversarial de sensibilidad; inspector con ID, fuente, n y límites.
- O2/O3: Solo tras O1 medido con insumos suficientes y revisión contextual pertinente; Solo tras O2 ejecutado y decisión humana explícita; si no, mantener bloqueado.

## LP-10 · ¿Qué motor encuentra mejores rutas bajo el mismo presupuesto de cómputo?
- Método: VRPTW OR-Tools vs VROOM (M21, ALG-33).
- Datos: Instancias idénticas, restricciones comunes, semilla y tiempo.
- O1: Medir factibilidad, costo y tiempo de cálculo frente a heurística voraz factible.
- Contraste: Contraste pareado por instancia y repetición de semillas.
- Rival: Resultados no comparables si los motores resuelven problemas distintos.
- Visual: dispersión tiempo-calidad y tabla de restricciones; panel adversarial de sensibilidad; inspector con ID, fuente, n y límites.
- O2/O3: Solo tras O1 medido con insumos suficientes y revisión contextual pertinente; Solo tras O2 ejecutado y decisión humana explícita; si no, mantener bloqueado.

## LP-11 · ¿En qué ciudad ayudaría más una camioneta adicional?
- Método: Optimización marginal por escenario (M21, origen libre).
- Datos: Red, capacidad, demanda y costos homologados de cinco ciudades.
- O1: Medir kg aptos adicionales por vehículo y costo frente a misma capacidad incremental en cada ciudad.
- Contraste: Intervalos por escenarios y sensibilidad a costo y cobertura.
- Rival: La falta de datos no significa rendimiento cero.
- Visual: small multiples de curvas marginales; panel adversarial de sensibilidad; inspector con ID, fuente, n y límites.
- O2/O3: Solo tras O1 medido con insumos suficientes y revisión contextual pertinente; Solo tras O2 ejecutado y decisión humana explícita; si no, mantener bloqueado.

## LP-12 · ¿Qué parte del déficit seguiría existiendo incluso en un mundo ideal?
- Método: Techo de flujo máximo y Monte Carlo (M17, origen libre).
- Datos: Oferta comestible y recuperable por producto, déficit explícito, nutrición.
- O1: Medir límite superior de cobertura del déficit definido frente a oferta total sin restricciones como cota teórica.
- Contraste: Sensibilidad global a fracciones y déficit; comparación de definiciones.
- Rival: El déficit nutricional no se mide directamente en kg.
- Visual: cascada de masa y bandas de incertidumbre; panel adversarial de sensibilidad; inspector con ID, fuente, n y límites.
- O2/O3: Solo tras O1 medido con insumos suficientes y revisión contextual pertinente; Solo tras O2 ejecutado y decisión humana explícita; si no, mantener bloqueado.

## LP-13 · ¿Por qué dos fuentes pueden hablar de millones de toneladas y medir cosas distintas?
- Método: Extracción de afirmaciones con evidencia textual (M27, ALG-117).
- Datos: Informes originales, citas localizadas, alcance, año y denominador.
- O1: Medir exactitud de extracción y proporción de afirmaciones comparables frente a revisión humana con diccionario y recuperación literal.
- Contraste: Muestra doblemente anotada; acuerdo y precisión/recall con IC.
- Rival: Las diferencias pueden corresponder a eslabones y años distintos.
- Visual: matriz de fuente-alcance y pasajes localizados; panel adversarial de sensibilidad; inspector con ID, fuente, n y límites.
- O2/O3: Solo tras O1 medido con insumos suficientes y revisión contextual pertinente; Solo tras O2 ejecutado y decisión humana explícita; si no, mantener bloqueado.
