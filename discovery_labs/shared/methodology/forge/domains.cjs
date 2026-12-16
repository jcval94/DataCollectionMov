'use strict'

// A role declaration is not proof of provenance, coverage, or sampling quality.
const label = x => typeof x==='string' && x.trim().length>0
function domain(profile,d){
  if(!Object.hasOwn(d,'network')&&!Object.hasOwn(d,'geo'))return null
  if(['binary','group','clock','value'].some(k=>Object.hasOwn(d,k))||
    Object.hasOwn(d,'network')===Object.hasOwn(d,'geo')) throw Error('choose one domain')
  const {sample}=profile.payload
  if(d.network){
    const {from,to,minutes,directed,accessible,context}=d.network
    const node=x=>label(x)||Number.isSafeInteger(x)
    if(directed!==true||accessible!==true||!label(context)||sample.some(r=>
      !node(r[from])||!node(r[to])||typeof r[from]!==typeof r[to]||r[from]===r[to]||
      !Number.isFinite(r[minutes])||r[minutes]<=0))throw Error('network: directed traversable edges with positive minutes')
    return {name:'network',fields:[from,to,minutes],context,
      validation:'Conservar dirección, pesos y pares sin ruta como categoría separada. Replicar sobre otra versión completa de la red. Nunca dividir tramos al azar.',
      limit:'Red estática. Los pares no son viajeros. No estima afluencia ni trayectos con esperas.',
      cards:network}
  }
  if(!d.geo)throw Error('missing geo')
  const {x,y,reading,unit,crs,distanceUnit,synchronized,context}=d.geo
  if(![unit,crs,context].every(label)||distanceUnit!=='m'||synchronized!==true||
    /4326|grados|degrees/i.test(crs)||sample.some(r=>![r[x],r[y],r[reading]].every(Number.isFinite)))
    throw Error('geo: projected metric coordinates and simultaneous finite readings')
  return {name:'geo',fields:[x,y,reading],context,
    validation:'Reservar bloques espaciales contiguos con buffer mayor al alcance estimado solo en entrenamiento. Repetir en otra campaña y variar malla. No extrapolar fuera del soporte.',
    limit:'Cobertura de instrumentos, no de personas. Calibración, proyección métrica y sincronía requieren verificación.',
    cards:spatial(reading,unit)}
}

// Each design binds a trigger to a canonical model, a separate check and its sampling unit.
const network=[
 ['return',41,21,'natural','2222','¿Se tarda lo mismo de ida que de vuelta?',
  'Optimizar las dos rutas por separado hace visibles un conjunto de conexiones de un solo sentido.',
  'mediana de la diferencia absoluta de minutos y fracción con un solo sentido','red simétrica con el menor costo por par',
  'permutar orientaciones de enlaces unidireccionales bajo intercambiabilidad local, conservar los bidireccionales y recalcular ambas métricas',
  'dos relojes sobre rutas opuestas y un tercer estado sin regreso','La asimetría de las flechas podría importar poco para el trayecto.',
  'ambos extremos son destinos admisibles y las orientaciones son fiables','pares no ordenados con al menos una ruta, minutos solo si existen ambas'],
 ['detour',41,21,'natural','2122','¿Puedes llegar antes aunque recorras un tramo más?',
  'Minimizar tiempo con una conexión adicional permitida frente al recorrido de menos tramos.',
  'mediana de minutos ahorrados al permitir un tramo extra','ruta más rápida entre las de menos tramos',
  'sensibilidad con penalizaciones por conexión fijadas previamente y cuantiles por origen',
  'frontera entre número de tramos y minutos','La ruta más sencilla podría bastar.',
  'tiempos aditivos y conexiones posibles, sin espera observada','pares dirigidos alcanzables'],
 ['quiet',73,17,'surprise','2222','¿Puede un tramo con pocas conexiones aislar más destinos que uno muy conectado?',
  'Simular una interrupción por vez y contrastar pérdida de conectividad con el grado de los extremos.',
  'máxima fracción de pares perdidos al cerrar un enlace periférico','pérdida máxima en enlaces con grado de extremos por encima de la mediana',
  'distribución nula del máximo bajo recableado dirigido con grados conservados, verificar mezcla y conectividad inicial',
  'apagar un tramo y resaltar destinos que desaparecen','El grado podría servir de primera alerta en esta red.',
  'definir periferia por suma de grados antes de simular, con soporte en ambos grupos','pares dirigidos inicialmente alcanzables'],
 ['rush',33,21,'surprise','2122','¿Qué cambia si aceleras tres tramos para bajar el promedio o para mejorar el 10 % más lento?',
  'Comparar los tríos que minimizan la media y el percentil 90 de los tiempos medios por origen bajo el mismo descuento hipotético del 10%.',
  'diferencia de p90 del tiempo medio por origen entre planes, con destinos alcanzables fijos','selección que minimiza la media global',
  'simular tríos aleatorios de igual presupuesto y variar descuento y ponderación de orígenes',
  'tres tramos encendidos con dos colas de tiempos','Ambos criterios podrían favorecer la misma intervención.',
  'costos de mejora iguales y al menos diez orígenes con destinos','orígenes con rutas, promediando destinos alcanzables por origen'],
 ['wander',16,14,'wild','2221','Si eliges al azar en cada cruce, ¿dónde es más fácil volver al punto de partida?',
  'Cadena de Markov uniforme sobre salidas. Medir retorno al origen antes de diez pasos sin confundirlo con demanda.',
  'probabilidad media de retorno en diez pasos','red dirigida recableada con los mismos grados',
  'contrastar el promedio con permutaciones de aristas válidas y variar horizonte a cinco y veinte pasos',
  'ondas de probabilidad que vuelven o terminan en un punto sin salida','El número de salidas podría explicar los retornos.',
  'una salida elegible por destino y parada en sumideros','orígenes con salida equiprobables'],
 ['relay',32,21,'wild','2122','¿Elegir siempre el punto más cercano deja algún nodo sin pareja?',
  'Asignación ficticia uno a uno entre dos mitades de nodos preasignadas, priorizando cobertura y luego minutos.',
  'asignaciones adicionales con ruta','voraz por tiempo creciente sin reposición',
  'repetir con particiones equilibradas aleatorias y variar desempates',
  'parejas cruzadas y puntos aislados','El algoritmo local podría bastar para esta red.',
  'roles simulados y capacidad unitaria, sin inferir demanda','nodos de la mitad de origen'],
 ['cascade',47,21,'wild','1221','¿Se atasca el mensaje si cada nodo solo avisa a una vecina?',
  'Simular agentes que informan a una salida al azar por ronda frente a avisar a todas.',
  'fracción alcanzada a cinco rondas','difusión simultánea por todas las salidas',
  'intervalos Monte Carlo por semilla y sensibilidad a rondas y puntos iniciales',
  'dos olas con idéntico origen','La capacidad de aviso podría no limitar el alcance.',
  'mensajes persistentes y rondas síncronas hipotéticas','destinos alcanzables en cinco saltos por origen'],
 ['hubs',65,21,'wild','2121','¿Dónde pondrías dos puntos de encuentro para acortar el viaje desde el punto más lejano?',
  'Buscar con algoritmo genético dos nodos que minimicen primero la exclusión y luego el máximo tiempo.',
  'cobertura y máximo de minutos al punto más cercano','dos nodos de mayor grado entrante',
  'comparar semillas con enumeración exacta en redes pequeñas y variar costos',
  'reloj del último origen y contador de excluidos','Un criterio sencillo podría igualar la búsqueda.',
  'puntos hipotéticos sin capacidad limitada y comparación sobre cobertura equivalente','todos los nodos de origen, tiempos solo entre cubiertos']
]

function spatial(reading,unit){
  return [
   ['blind',37,17,'natural','2222','Si borramos una zona del mapa, ¿podemos recuperar sus mediciones?',
    'Propagar por Monte Carlo la incertidumbre de un kriging ajustado sin la zona reservada.',
    'reducción de MAE en '+unit,'vecino más cercano del entrenamiento',
    'IC pareado de errores por bloques reservados y comprobación de cobertura predictiva',
    'ocultar una zona y revelar errores en '+reading,'Una superficie compleja podría aportar poco frente al sensor más cercano.',
    'variograma identificable y suficientes bloques separados','sensores ocultos agrupados por bloque, pesos iguales por bloque',
    {label:reading,window:'misma campaña, bloque oculto',measurement:'lectura de referencia calibrada',leakage:'reservar zonas antes de estimar variograma o transformar',population:'sensores elegibles'}],
   ['scale',7,17,'natural','2122','¿A qué distancia deja de parecerse la lectura de dos sensores?',
    'Simular un campo sin dependencia espacial tras retirar una tendencia prefijada. Comparar semivarianza por distancia en metros.',
    'primer intervalo de distancia donde la semivarianza alcanza 95% de la meseta','residuos intercambiables en zonas homogéneas',
    'envolvente simultánea por permutación de residuos y sensibilidad al ancho de intervalos',
    'anillos de distancia sobre curva de diferencias','Tal vez no haya una escala identificable para interpolar.',
    'meseta observable y soporte a varias distancias','pares únicos por intervalo, sin tratarlos como independientes'],
   ['grid',73,17,'surprise','2222','¿Cambia el lugar que parece más extremo con solo mover la cuadrícula?',
    'Desplazar aleatoriamente el origen de una malla de lado prefijado manteniendo las lecturas.',
    'Jaccard de sensores dentro del decil superior de celdas por media','malla anclada al origen declarado',
    'intervalo Monte Carlo de solapamiento y sensibilidad a escala y mínimo de sensores por celda',
    'mover las líneas sin mover un solo sensor','Un patrón estable resistiría la elección de malla.',
    'dominio común, suficientes celdas y regla de empates fija','unión de sensores del decil superior en cada comparación'],
   ['voice',17,5,'surprise','2122','¿Qué sensor parece normal en el mapa completo y rarísimo entre sus vecinos?',
    'Isolation Forest en residuos locales fuera de bloque y dispersión vecinal frente a rareza global.',
    'cambio máximo de percentil de rareza','ranking de desviación frente a la mediana global',
    'calibrar el máximo con campos simulados bajo covarianza espacial ajustada y variar radio y contaminación',
    'lupa que alterna mapa completo y entorno local','La posición global podría bastar para priorizar inspecciones.',
    'vecinos suficientes, validación instrumental antes de atribuir fallas','sensores con estimación local fuera de bloque'],
   ['gallery',33,21,'wild','2222','¿Qué tres sensores conservarías si tuvieras que apagar los demás?',
    'Optimizar cobertura de ubicaciones instrumentadas dentro de un radio predefinido.',
    'fracción de ubicaciones a distancia menor al radio','tríos al azar',
    'distribución de cobertura de tríos y sensibilidad al radio y costo desigual',
    'tres círculos que dejan huecos visibles','La geometría permitiría varias soluciones parecidas.',
    'distancia euclidiana interpretable como cobertura geométrica, sin prometer precisión','ubicaciones únicas instrumentadas'],
   ['islands',15,8,'wild','1122','¿Los sensores forman islas aunque el mapa parezca continuo?',
    'HDBSCAN en coordenadas métricas para detectar concentración de instrumentos, sin usar lecturas.',
    'persistencia de grupos por encima del umbral fijado','ubicaciones simuladas uniformes en el casco convexo como escenario geométrico',
    'submuestreo por bloques con matriz de coasignación y sensibilidad a tamaño mínimo',
    'puntos sin interpolación, ruido visible','La impresión de islas podría depender de la escala.',
    'borde documentado y sin interpretar huecos inaccesibles como abandono','ubicaciones distintas, incluyendo ruido'],
   ['route',41,21,'wild','1221','¿Hasta dónde llegaría una alerta si cada sensor hablara solo con sus vecinos?',
    'Construir grafo hipotético de radio fijo y minimizar saltos desde un sensor semilla.',
    'fracción alcanzada en tres saltos','difusión directa en un salto',
    'curva de sensibilidad por radio y distribución sobre todos los orígenes',
    'anillos discretos de alcance en tres pasos','Un solo salto podría cubrir casi lo mismo.',
    'escenario geométrico sin inferir propagación física real','pares ordenados de sensores distintos'],
   ['shuffle',32,21,'wild','2121','¿Se parecen los vecinos si prohibimos usar al mismo sensor dos veces?',
    'Emparejar dos mitades aleatorias por mínima distancia total sin reposición.',
    'mediana de diferencias absolutas en '+unit,'emparejamiento aleatorio entre las mismas mitades',
    'permutación de parejas bajo intercambiabilidad y sensibilidad a la partición inicial',
    'unir pares y comparar longitudes con diferencias','La proximidad podría aportar poca similitud en esta escala.',
    'pares comparables sin tendencias dominantes y exclusión impar aleatoria documentada','parejas disjuntas por partición']
  ]
}
module.exports={domain}
