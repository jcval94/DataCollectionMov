# Diseño de una herramienta abierta de rescate y distribución alimentaria para México

La evidencia operativa, financiera y científica revisada sugiere que **no es recomendable desarrollar una nueva aplicación móvil orientada al consumidor ni competir con marketplaces comerciales o bancos de alimentos consolidados**; el mayor retorno social y técnico radica en diseñar una **capa modular de código abierto de inteligencia logística, asignación equitativa y resiliencia** que fortalezca las operaciones de redes existentes en México (como los 59 bancos afiliados a Red BAMX, centros públicos como ITACATE en la Central de Abasto, bancos independientes y redes de albergues). Las aplicaciones de descuento comercial como Cheaf resuelven monetización de mermas minoristas para consumidores con poder de compra y conectividad, mientras que las plataformas SaaS de rescate voluntario como Food Rescue Hero implican cuotas mensuales en dólares diseñadas para ecosistemas con alta densidad de voluntarios motorizados. En contraste, el principal cuello de botella en México —especialmente en contextos de alta carencia alimentaria, infraestructura fría limitada o disrupciones climáticas— reside en decidir **qué alimento asignar a quién bajo criterios de equidad y nutrición, cómo despachar perecederos bajo caducidad FEFO y cómo enrutar flotas heterogéneas con datos incompletos y presupuestos restringidos**.

Este reporte integra un análisis comparativo de soluciones mexicanas, globales y de código abierto, un catálogo técnico de 15 métodos y algoritmos de investigación de operaciones orientados a contextos de baja infraestructura, la arquitectura de un producto mínimo viable (MVP) interoperable y un plan de implementación diferenciada y piloto para cinco ciudades objetivo: Ciudad de México (CDMX), Tapachula, Acapulco, Puebla y Tijuana. A lo largo del documento se distinguen explícitamente los datos primarios verificados de las estimaciones de terceros, reportes de prensa o testimonios comunitarios, y se señalan los vacíos de evidencia pública encontrados.

---

## A. Benchmark de soluciones existentes en México y el mundo

El panorama del desperdicio alimentario en México presenta discrepancias metodológicas relevantes entre fuentes institucionales: el portal de Red BAMX reporta 31 millones de toneladas perdidas y desperdiciadas al año frente a más de 48 millones de personas con algún grado de inseguridad alimentaria, mientras que el portal de ITACATE cita 20.4 millones de toneladas anuales (170 kg por persona) y 7.4 millones de personas en pobreza y carencia alimentaria. Por su parte, un estudio conjunto de Red BAMX y SIPRA difundido en prensa en 2025 estima un promedio de 80 kg de comida desperdiciada por persona al año. En cuanto a carencias estructurales, los informes de CONEVAL confirman la concentración de la pobreza extrema por ingresos en entidades como Chiapas (36.6%), Guerrero (27.2%) y Puebla (19.1%), mientras que la pobreza multidimensional total alcanzó en 2022 un 67.4% en Chiapas y 60.4% en Guerrero (frente a 66.4% registrado en Guerrero en el corte de 2020).

A continuación se presenta la matriz comparativa de las principales iniciativas mexicanas, globales y de código abierto analizadas. Donde no existe evidencia pública verificable en las fuentes consultadas (por ejemplo, costos logísticos internos exactos o auditorías externas de resultados), se indica explícitamente.

| Iniciativa | Problema que resuelve | Modelo operativo y cadena (dona / recoge / recibe) | Financiamiento y costos conocidos | Cobertura y resultados verificados | Indicadores, datos y tecnología | Limitaciones, críticas y transferibilidad a México |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Red BAMX (incl. Al Rescate) | Inseguridad alimentaria y pérdida/desperdicio en toda la cadena de valor. | 59 bancos físicos; acopio, clasificación, armado de paquetes y distribución comunitaria. Donan campo, industria, aduanas, centrales de abasto, 3,532 autoservicios (cifra 2024), hoteles y restaurantes. Recoge flota propia/bancos; reciben familias e instituciones. Al Rescate redirige comida preparada vía app. | Donativos, alianzas corporativas (PepsiCo 6.7 mdp según prensa; Bank of America/CMR/Hilton en Al Rescate) y créditos de carbono con CoreZero. Referencia institucional: 300 MXN financian un paquete alimentario para 4 personas. Costo logístico total interno no público. | Nacional (59 bancos). En 2024, nota de prensa reporta 2.5M personas y entrega de 182,143 t (con discrepancia interna en la misma nota: 182,413 t). En 2025, el portal oficial reporta 204,858 t y apoyo a >2M personas (mencionado tanto mensual como semanalmente). Al Rescate (informe 2023): 904,119 porciones y 29,709 beneficiados. Meta 2028: 5M beneficiarios. | Trazabilidad interna de donativos y beneficiarios; app móvil en Al Rescate; evaluaciones nutricionales y antropométricas en bancos locales (ej. BAMX Xalapa). Datos detallados no abiertos. | Dependencia de infraestructura física y donaciones en especie; operación tradicionalmente reactiva ante desastres. Alta transferibilidad: es el socio ancla principal en México. |
| ITACATE (CEDA CDMX) | Merma masiva de frescos en la Central de Abasto y abasto a comedores sociales. | Centro de acopio y recuperación en CEDA. Recupera excedentes de locatarios; coordina con SIBISO CDMX hacia 600 comedores sociales. | Público/institucional (vinculado a FICEDA y SIBISO). Presupuesto operativo y costos por tonelada no publicados en fuentes consultadas. | Ciudad de México; ~80,000 raciones alimenticias diarias reportadas a través de la red de comedores. Sin cifra anual verificada de toneladas propias en el portal. | Publica porcentajes de desperdicio por categoría (57% frutas, 54% pescados/mariscos, 34.8% carne de res, 30% cereales, 22% legumbres, 20% lácteos). Sin API ni software abierto documentado. | Alcance estrictamente local (CDMX) y poca transparencia en datos operativos públicos. Muy transferible como modelo replicable en otros mercados mayoristas. |
| Pacto por la Comida | Falta de coordinación sectorial y medición del desperdicio en la cadena. | Alianza voluntaria multiactor liderada por Red BAMX con apoyo de WRAP y asesoría de SIPRA (desde 2021). Fomenta prevención, educación y medición. | Patrocinios/alianza institucional; sin costos operativos públicos. | Nacional. En 2024 sumó firmantes (Grupo Presidente, Tetra Pak) y presentó caso Grupo Bimbo en COP29. Realizó estudio de desperdicio en hogares 2024 con respaldo de INEGI. | Medición directa (pesaje 7 días) + encuestas en hogares. No es plataforma logística de ruteo ni de emparejamiento en tiempo real. | No resuelve la operación táctica de recolección/entrega. Aliado normativo y de estándares de datos relevante para el proyecto. |
| Cheaf | Merma comercial en retail, panaderías, cafeterías y restaurantes. | Marketplace B2C con descuento (50–70% OFF). Negocios suben paquetes; plataforma cobra comisión; usuarios compran y recogen en tienda. Desde oct 2026, prensa reporta apertura de tiendas físicas propias. | Capital de riesgo (ronda semilla de 3 MDD en nov 2021) + comisiones por venta. En oct 2026, nota de *El CEO* reporta proyección de >200 MDD de facturación hacia 2030. | México, Chile, Colombia y Argentina (~7M usuarios; 2.7M en México según *El Cronista*). ~1,500 tiendas reportadas en 2023. La nota de oct 2026 señala meta anual de ~1M de unidades/kilos rescatados (la redacción omite unidad explícita tras citar kilos). | Apps iOS/Android (`Cheaf` y `Cheaf Partner`), algoritmo de empaquetado e integración con puntos de venta, panel en tiempo real. Código cerrado. | No atiende población en inseguridad alimentaria severa (requiere pago, smartphone y traslado). Riesgo financiero al asumir costos fijos en tiendas físicas. Ficha Google Play advierte datos no encriptados y no borrables. Baja transferibilidad para asistencia gratuita. |
| Too Good To Go | Excedentes minoristas y de restaurantes en Europa/Norteamérica. | Similar a Cheaf: venta de paquetes sorpresa con descuento y retiro por consumidor. | Comisiones comerciales. Sin datos primarios de reportes anuales o costos en las fuentes consultadas. | No se hallaron reportes primarios con cifras auditadas de impacto en los materiales disponibles. | App propietaria cerrada. | Investigación académica de UC Berkeley Haas (Prof. Luyi Yang) advierte posibles consecuencias no intencionadas en esquemas de precios que priorizan la ganancia de la tienda. No resuelve pobreza alimentaria. |
| OLIO | Excedentes domésticos y merma minorista de bajo volumen. | Red P2P vecinal + voluntarios que retiran en supermercados y redistribuyen localmente. | Un blog cita que ~30% de ingresos provienen de supermercados (ej. Tesco, Iceland) que pagan por evitar costos de disposición; testimonios en foros reportan alertas movidas a suscripción y promociones. | Principalmente Reino Unido y otros mercados urbanos; sin auditoría pública reciente en las fuentes revisadas. | App móvil propietaria con alertas y geolocalización. | Quejas comunitarias en foros de Reino Unido (2025): paywall en alertas rápidas, anuncios no deseados, priorización de caridades sobre voluntarios, baneos automatizados y desgaste de la red voluntaria. Transferibilidad media-baja sin gobernanza local justa. |
| Food Rescue Hero (412 Food Rescue) | Excedentes frescos/pequeños de difícil captura para bancos tradicionales. | Logística tipo *ridesharing*: negocios donan; voluntarios cercanos aceptan alertas push y entregan en <1 hora a organizaciones o domicilios. | SaaS para ciudades/ONG: plan Basic desde 500 USD/mes, Intermedio desde 1,000 USD/mes y Premium desde 1,250 USD/mes (0 USD costo inicial en Basic/Intermedio). | >40M libras rescatadas (artículo de TechSoup); escala a más de dos docenas de ciudades norteamericanas con meta de 100 ciudades. En Chicago, 2 empleados sin choferes dedicados movieron 88,000 comidas en <1 año. | GPS, alertas push, geolocalización, reportes con IA (SpotIQ/Spotter) y Tableau. Cuenta con 8 repositorios en GitHub (`412FoodRescue`), aunque la plataforma comercial es SaaS. | Nivel de servicio reportado por la fundadora de 99%; estudios citados de Stanford y Pittsburgh asocian su uso a mejoras en seguridad alimentaria y dieta. Limitación en México: cuota en USD y dependencia de voluntarios con vehículo propio. Transferibilidad parcial (zonas urbanas densas). |
| Feeding America | Inseguridad alimentaria masiva en EE. UU.. | Red nacional de bancos de alimentos con subsidios, procuración y distribución masiva. | Donativos privados, corporativos y programas federales. Sin cifras detalladas de costos/ingresos en las fuentes consultadas. | Cobertura nacional en EE. UU. (cita estudio USDA: 47M personas y 14M niños en inseguridad alimentaria). Reporte anual 2025 referenciado sin desglose numérico en los resultados. | Sistemas propios y colaboración académica amplia en optimización matemática (datos usados en `arXiv:2111.05839`). | No es software reutilizable ni plataforma de descarga directa; su valor radica en la literatura científica y estándares derivados. |
| The Global FoodBanking Network (GFN) | Apoyo institucional y técnico a bancos de alimentos en países emergentes. | Red paraguas internacional (incluye a Red BAMX); impulsa incubación, políticas y medición climática. | Filantropía global y alianzas corporativas. Sin datos de costos operativos en fuentes. | En 2026 reporta 2 mil millones de comidas entregadas por sus miembros. En 2021 evitó 1.7M toneladas de emisiones de carbono (vs. 1,487M kg en 2019). | Impulsa metodología FRAME (metano evitado) y herramientas de IA con Microsoft, advirtiendo brechas de adopción en mercados con baja infraestructura. | Marco metodológico útil para contabilidad de carbono y estándares de inocuidad; no sustituye un motor abierto local. |
| FoodCloud / Foodiverse | Rescate retail/agrícola a escala con trazabilidad ESG. | Modelo híbrido: 3 centros físicos (*Hubs*) en Irlanda + plataforma *Foodiverse* que conecta tiendas con organizaciones locales. | Fondos UE (FEAD/ESF+), EPA Irlanda (€100,000 para calculadora de carbono) y patrocinios corporativos (ej. AIB). | 2023: 27,885 t (66.4M comidas; 89,232 tCO2e evitadas; >1.15M donaciones desde >4,000 tiendas). 2024: 33,230 t (+19%). 2025: 648 ONG en Irlanda + red internacional (UK, Rep. Checa, Eslovaquia, Kenia) con 6,281 tiendas y 3,820 ONG (~1.5M comidas/semana). | Plataforma *Foodiverse* con seguimiento en vivo, reportes ESG y calculadora de CO2e por categoría. Cerrada/por licencia a socios. | Demuestra que un modelo híbrido (hub + enlace directo tienda-ONG) escala incluso en Kenia. No es código abierto libre. Transferibilidad conceptual muy alta. |
| FareShare (UK) | Pobreza alimentaria en Reino Unido y excedente de la industria. | Red de 17 socios regionales y 34 depósitos; 723 socios alimentarios. Entrega a organizaciones de base (90% ofrece apoyo integral adicional). | Donativos, alianzas corporativas y apoyo gubernamental. Costos en aumento por inflación/energía. | Nacional en Reino Unido; demanda insatisfecha estimada en 830M comidas/año. | Sistemas de inventario/red regional; apoyo con refrigeradores y congeladores a miembros. | Lección operativa documentada (2023–2024): al volverse más eficientes los minoristas, disminuye el excedente fácil y suben los costos de rescate agrícola. FareShare Midlands cerró 2 almacenes y recortó 15% de su plantilla. |
| Karrot (open source) | Coordinación autónoma de grupos locales y rescate comunitario. | Grupos independientes autogestionados con turnos (*slots*) de recolección, ofertas, chat contextual y gobernanza basada en confianza entre pares. | Gratuito, mantenido por voluntarios y donativos; código abierto (migrado a Codeberg). | Usado por iniciativas comunitarias europeas y globales (no hay métrica total auditada de toneladas). | Web abierta multilingüe (`karrot.world`), Docker, sin comercialización de datos. | Útil para grupos voluntarios locales y colectas barriales, pero carece de optimización matemática de rutas, inventario FEFO o trazabilidad nutricional/fiscal mexicana. Alta transferibilidad como capa de coordinación voluntaria. |
| foodsharing.de (open source) | Desperdicio en hogares y comercios en países germanoparlantes. | *Foodsharers* (intercambio P2P *Essenskorb*) y *Foodsavers* (superan examen de higiene para recoger en comercios y depositar en puntos públicos *Fairteiler*). | Sin fines de lucro, financiado por donativos; 1 empleado pagado y 145,362 voluntarios según perfil en vostel.de. | >500,000 usuarios en Alemania, Austria, Suiza y otros países europeos. | Plataforma y app beta de código abierto, mapas OpenStreetMap/Geoapify. | Requiere cultura de cumplimiento voluntario y confianza social en puntos abiertos; riesgo sanitario y de seguridad en México si no se vincula a centros cerrados/comunitarios. |
| Open Food Network (open source) | Logística y venta de cadenas cortas agroalimentarias. | Tiendas en línea independientes que conectan productores agrícolas con *food hubs* y grupos de compra. | Open source comunitario. | Red internacional de *food hubs* (sin cifras de rescate gratuito verificadas). | Código abierto en GitHub (`openfoodfoundation/openfoodnetwork`). | Diseñado para comercialización ética/venta, no para rescate de donativos perecederos ni ruteo humanitario, aunque sirve como referencia para nodos agrícolas (ej. Tapachula). |
| Mustard Seed Database (MSDB) | Gestión interna de despensas y elegibilidad de beneficiarios. | Registro de elegibilidad, escaneo de donaciones/SKU y distribución tipo caja de supermercado. | Gratuito y open source (GitHub). | Sin métricas de adopción activa reciente. | Ruby 1.9.3, Rails, SQLite/Postgres/MySQL. | Stack tecnológico obsoleto (Ruby 1.9.3); alto riesgo de abandono y deuda de seguridad. **No se recomienda adoptarlo como base.** (PantrySOFT es SaaS propietario, no open source). |

### Diagnóstico de actores locales en las cinco ciudades objetivo

En **Ciudad de México**, existe el ecosistema más denso de rescate formal: Red BAMX opera oficinas nacionales y al menos tres nodos físicos concentrados en Iztapalapa (BAMX CDMX 1 en Tamemes #23, BAMX CDMX 3 en Ejidos del Moral y BAMX CDMX 4 dentro de la Central de Abasto). En esa misma zona convergen ITACATE (CEDA), Alimento Para Todos (APT, Tamemes 30/23), Sólo Por Ayudar (en CEDA desde 1994) y Banco de Alimentos AMA, además de albergues de población migrante como CAFEMIN y SEPAMI.

En **Puebla**, opera BAMX Puebla (Coronango, Corredor Industrial Ocotlán; comparte dirección con BAMX Tlaxcala), cuyo portal institucional reporta más de 1,400 toneladas rescatadas, complementado por asociaciones locales como Construyendo Alianzas Dignas A.C. (en Puebla y región San Martín Texmelucan).

En **Tapachula**, opera BAMX Tapachula desde dos locales en el Mercado Laureles Calpan, enfocado en reducir la desnutrición y anemia infantil (reporta en su sitio web 37% en menores de 11 meses a 12 años en su área objetivo) y en el rescate agrícola en la costa del Soconusco. La ciudad presenta además una presión crítica de población en movilidad atendida por albergues como Hospitalidad y Solidaridad.

En **Tijuana**, opera BAMX Tijuana (Col. Florido II) y existe una amplia red de albergues para personas migrantes y desplazadas (incluidos seis refugios listados por ACNUR y dos albergues adicionales reportados en prensa para desplazados tras el huracán Otis en Guerrero). Esta ciudad se beneficia directamente del programa de Rescates Transfronterizos de frutas y verduras entre México y EE. UU..

En **Acapulco**, se identifica una **brecha institucional severa**: en el directorio nacional de Red BAMX consultado no aparece un banco afiliado con sede en Acapulco. Ante emergencias como el huracán Otis, la respuesta alimentaria reportada dependió de acopios externos (ej. CANACO CDMX), envíos bancarios (BBVA) y ayuda multilateral de emergencia (950 mil USD). Considerando que Guerrero registra entre 60.4% (2022) y 66.4% (2020) de pobreza y 27.2% de pobreza extrema por ingresos, Acapulco requiere un diseño logístico resiliente que opere sin depender de una bodega permanente consolidada.

---

## B. Catálogo de papers, repositorios y algoritmos de optimización

La literatura reciente de investigación de operaciones en bancos de alimentos ha evolucionado desde minimizar distancia o costos hacia maximizar la **equidad en la distribución**, el **valor nutricional** y la **resiliencia ante desastres** bajo incertidumbre en la oferta.

### Papers clave y código abierto reutilizable

| Referencia / Repositorio | Dominio y aporte principal | Relevancia directa para México |
| :--- | :--- | :--- |
| *Mathematics* (MDPI, 2024), 12(20), 3238 | Modelos estocásticos de dos etapas para redes de bancos de alimentos (operación regular + desastres). Evalúa decisión reactiva (RDM) vs. anticipativa (ADM) con **datos inspirados en BAMX**. | Altísima: cuantifica el valor de planear bajo incertidumbre de donaciones y choques climáticos (ej. huracanes en Acapulco). |
| `arXiv:2111.05839` | Optimización lineal de la frontera eficiencia–equidad en asignación de donativos (comparada con Orgut et al., 2016b, 2017, 2018) con datos de Feeding America. | Alta: permite ajustar un único parámetro de penalización para equilibrar cero desperdicio y equidad entre agencias. |
| Suárez et al., *Operations Research Perspectives* (2024), Vol. 12 | Optimización multiobjetivo para despacho de productos perecederos bajo política FEFO en un solo almacén, equilibrando perfil nutricional y merma. | Muy alta: implementable con hojas de inventario sencillas incluso en bancos pequeños (Tapachula, Puebla). |
| Pérez-Lechuga et al., *Mathematics* (MDPI, 2024), 12(2), 332 | Modelo de ruteo para perecederos en cadena de frío verde con doble nivel (ruta primaria y secundaria), deterioro y ventanas de tiempo. | Alta: aplicable a esquemas CEDA → microcentros → comedores en CDMX y Puebla. |
| Orgut et al. (2018) / revisión en ResearchGate | Enfoques de optimización robusta para distribución equitativa y efectiva de alimentos donados bajo incertidumbre. | Alta: protege contra fallas de donadores sin requerir distribuciones de probabilidad exactas. |
| Yavari et al., *PMC7486877* (2020) | Problema integrado Localización–Inventario–Ruteo (LIRP) para productos perecederos ante disrupciones de rutas. | Alta: marco conceptual para Acapulco y zonas con bloqueos viales. |
| Mohammadi et al., *PLoS ONE* (2023), 18(7):e0288915 | Modelo multiobjetivo localización–inventario de perecederos con tasas de deterioro según fecha de caducidad (programación por metas difusa). | Media-alta: útil para planificación estratégica de cuartos fríos. |
| Shaabani (2022), *Asian J. Shipping and Logistics* 38(3) | Revisión de 89 artículos sobre Perishable Inventory Routing Problem (PIRP), destacando heurísticas *inventory-first-route-second*. | Alta: guía para elegir heurísticas tractables en Python. |
| *Int. J. Food System Dynamics* (2023), 14(1), 110–127 | Diseño de red de frutas perecederas en periodos de excedente con pérdidas por temperatura y nodos intermedios. | Muy alta: directamente trasladable a rescate agrícola en Tapachula/Soconusco. |
| Paul & Davis (2022), *Annals of Operations Research* 319(1) | Pronóstico con ensambles (*ensemble forecasting*) para predecir aportaciones de donantes según su comportamiento histórico. | Media: útil en fase 2 cuando ya exista historial limpio de donaciones. |
| `VROOM-Project/pyvroom` | Wrapper Python del motor C++ VROOM para resolver CVRP, VRPTW y PDPTW en tiempos cortos. | Crítica: base del motor de ruteo gratuito del MVP. |
| `openrouteservice` (ORS) | API y servidor open source para matrices de distancia/tiempo (auto, camión, bici, peatón) e isócronas sobre OpenStreetMap. | Crítica: evita pagar Google Maps API. |
| Google `OR-Tools` | Biblioteca open source (C++/Python) para flujo a costo mínimo, programación entera mixta y ruteo vehicular. | Crítica: motor de optimización central para asignación y VRP. |
| `karrot-dev` / Codeberg | Software open source de coordinación comunitaria, mapas y turnos de recolección. | Alta: reutilizable para coordinar voluntariado sin programar una app desde cero. |

### Ficha técnica de los 15 algoritmos y metodologías

A continuación se documentan los 15 métodos requeridos bajo los 10 criterios solicitados, priorizando su adaptabilidad a contextos con información incompleta, baja infraestructura y presupuesto limitado.

#### 1. Minimum Cost Flow (MCF)

1. Qué pregunta responde: cómo enviar la máxima cantidad posible de alimentos desde múltiples orígenes (donadores/bancos) hacia destinos (comedores/albergues) pasando por nodos de transbordo al menor costo logístico o de pérdida.
2. Datos necesarios: nodos de oferta ($s_i > 0$), demanda ($s_i < 0$) o transbordo ($s_i = 0$), arcos factibles $(i,j)$, capacidades $u_{ij}$ y costo unitario $c_{ij}$ (distancia, combustible o merma estimada).
3. Variables de decisión: flujo $x_{ij} \ge 0$ (kg o toneladas enviadas por el arco $(i,j)$).
4. Función objetivo: $$\min \sum_{(i,j) \in A} c_{ij} x_{ij}$$
5. Restricciones: conservación de flujo en cada nodo $\sum_j x_{ij} - \sum_k x_{ki} = s_i$ y límites de capacidad $0 \le x_{ij} \le u_{ij}$.
6. Complejidad computacional: polinomial ($O(|V||E| \log |V|)$ o similar con *network simplex*); resuelve miles de nodos en fracciones de segundo.
7. Alternativas sencillas de comparación: asignación voraz (*greedy*) del donador más cercano al comedor con mayor déficit.
8. Implementaciones en Python: `ortools.graph.python.min_cost_flow`, `networkx.min_cost_flow`, `scipy.optimize.linprog`.
9. Casos de uso reales: redistribución regional entre almacenes de Red BAMX o entre CEDA y comedores sociales.
10. Limitaciones y riesgos: ignora consolidación vehicular (asume costo lineal por kg) y no incorpora equidad salvo que se agreguen penalizaciones o cotas mínimas por nodo; sensible a estimaciones erróneas de oferta.

#### 2. Maximum Coverage Location Problem (MCLP)

1. Qué pregunta responde: dónde ubicar p centros de acopio, refrigeradores comunitarios o puntos móviles de entrega para cubrir al máximo número de personas en inseguridad alimentaria dentro de una distancia o tiempo umbral S.
2. Datos necesarios: ubicación y población vulnerable w_i por AGEB/localidad (INEGI/CONEVAL), sitios candidatos j, matriz de distancias/tiempos d_ij y presupuesto p de sitios.
3. Variables de decisión: $y_j \in \{0,1\}$ (abrir sitio j) y $z_i \in \{0,1\}$ (demanda i cubierta por al menos un sitio dentro de S).
4. Función objetivo: $$\max \sum_{i \in I} w_i z_i$$
5. Restricciones: cobertura $z_i \le \sum_{j \in N_i} y_j$ (donde $N_i = \{j : d_{ij} \le S\}$) y límite de instalaciones $\sum_{j \in J} y_j \le p$.
6. Complejidad computacional: NP-hard en general, aunque en ciudades mexicanas medianas se resuelve de forma exacta en segundos con MILP moderno.
7. Alternativas sencillas de comparación: heurística voraz de selección iterativa (abrir siempre el sitio que cubre más población aún descubierta).
8. Implementaciones en Python: `pulp`, `pyomo`, `scipy.optimize.milp`, `ortools.sat.python.cp_model` y librería geoespacial `spopt` (PySAL).
9. Casos de uso reales: selección de comedores o puntos móviles de entrega en Acapulco o periferias de Tijuana con alto rezago social.
10. Limitaciones y riesgos: ignora capacidad máxima de cada sitio y degradación de cobertura más allá de S; un hogar justo fuera del umbral cuenta igual que uno completamente aislado.

#### 3. Facility Location (Uncapacitated / Capacitated Facility Location)

1. Qué pregunta responde: cuántos centros de acopio/frío abrir, dónde ubicarlos y cómo asignar flujos desde donadores hasta beneficiarios equilibrando costos fijos de infraestructura y costos variables de transporte.
2. Datos necesarios: costos fijos f_j (renta, cámara fría, operación), capacidades K_j, demandas d_i y matriz de costos de transporte c_ij.
3. Variables de decisión: $y_j \in \{0,1\}$ (abrir instalación j) y $x_{ij} \ge 0$ (fracción o volumen de demanda i atendida por j).
4. Función objetivo: $$\min \sum_{j \in J} f_j y_j + \sum_{i \in I}\sum_{j \in J} c_{ij} x_{ij}$$
5. Restricciones: satisfacción de demanda $\sum_j x_{ij} = d_i$ (o con variable de déficit penalizado), capacidad $\sum_i x_{ij} \le K_j y_j$ y dominio binario/no negativo.
6. Complejidad computacional: NP-hard (especialmente la versión capacitada con asignación única).
7. Alternativas sencillas de comparación: abrir sitios en los nodos con mayor densidad de donadores (ej. mercados municipales) y asignar por distancia mínima.
8. Implementaciones en Python: `ortools` (MIP/CBC/SCIP), `pulp`, `pyomo` (con solver abierto HiGHS vía `highspy`).
9. Casos de uso reales: diseño de micro-hubs o centros de consolidación de perecederos en regiones productoras.
10. Limitaciones y riesgos: altamente sensible a supuestos de costo fijo f_j y demanda futura; si los excedentes caen (como ocurrió en FareShare), la infraestructura sobredimensionada se vuelve insostenible.

#### 4. P-Median Problem

1. Qué pregunta responde: dónde ubicar exactamente p depósitos o puntos de distribución para minimizar la distancia promedio ponderada que deben recorrer los beneficiarios o camiones de reparto.
2. Datos necesarios: nodos de demanda con peso w_i (población con carencia alimentaria), sitios candidatos j, número de instalaciones p y matriz de tiempos/distancias d_ij.
3. Variables de decisión: $y_j \in \{0,1\}$ (seleccionar sitio j) y $x_{ij} \in \{0,1\}$ (asignar demanda i al sitio j).
4. Función objetivo: $$\min \sum_{i \in I}\sum_{j \in J} w_i d_{ij} x_{ij}$$
5. Restricciones: cada demanda se asigna a un sitio $\sum_j x_{ij} = 1$, solo a sitios abiertos $x_{ij} \le y_j$ y exactamente $\sum_j y_j = p$.
6. Complejidad computacional: NP-hard para p variable; polinomial si p es constante pequeña.
7. Alternativas sencillas de comparación: *k-medoids* / *k-means* ponderado sobre coordenadas de AGEBs.
8. Implementaciones en Python: `spopt.locate.PMedian`, `ortools`, `pulp` + HiGHS.
9. Casos de uso reales: optimización de sedes de reparto semanal o cocinas comunitarias en ciudades policéntricas como Puebla o Tijuana.
10. Limitaciones y riesgos: favorece eficiencia agregada (zonas densas) y puede dejar muy lejos a comunidades rurales o marginadas aisladas; conviene complementarlo con equidad (p-center o cotas máximas).

#### 5. Vehicle Routing Problem (CVRP)

1. Qué pregunta responde: qué secuencia de paradas debe seguir una flota de vehículos con capacidad limitada (peso/volumen) partiendo de un depósito para recolectar o entregar alimentos minimizando distancia, tiempo o combustible.
2. Datos necesarios: depósito, coordenadas de paradas, carga estimada q_i (kg o cajas), capacidad Q_k por vehículo k y matriz de tiempos/distancias (ej. de ORS).
3. Variables de decisión: $x_{ijk} \in \{0,1\}$ (vehículo k viaja de i a j) y variables de carga/orden u_i para eliminar subciclos.
4. Función objetivo: $$\min \sum_{k \in K}\sum_{(i,j) \in A} c_{ij} x_{ijk}$$
5. Restricciones: cada parada visitada exactamente una vez, conservación de flujo en cada vehículo, salida/regreso al depósito y capacidad $\sum_i q_i \sum_j x_{ijk} \le Q_k$.
6. Complejidad computacional: NP-hard; instancias exactas grandes (>100 nodos) se vuelven intratables rápidamente.
7. Alternativas sencillas de comparación: heurística de ahorros de Clarke–Wright o *sweep* por ángulo polar desde el almacén.
8. Implementaciones en Python: `pyvroom`, `ortools.constraint_solver.routing_enums_pb2`, `pyvrp`.
9. Casos de uso reales: rutas diarias de recolección en supermercados/mercados o reparto de despensas desde BAMX.
10. Limitaciones y riesgos: en México, los tiempos de viaje reales (tráfico en CDMX o vías dañadas en Acapulco) difieren drásticamente de la distancia euclidiana; no modela deterioro ni recogida+entrega simultánea.

#### 6. Pickup and Delivery Problem (PDP)

1. Qué pregunta responde: cómo asignar y secuenciar vehículos que recogen alimentos directamente en donadores (sin pasar necesariamente por bodega) y los entregan a receptores emparejados respetando precedencia y capacidad.
2. Datos necesarios: pares origen–destino (p_r, d_r), volumen q_r, flota heterogénea (ej. camionetas con/sin refrigeración) y matriz vial.
3. Variables de decisión: $x_{ijk} \in \{0,1\}$ y variables de tiempo/carga acumulada t_ik, l_ik en cada nodo.
4. Función objetivo: $$\min \sum_{k,i,j} c_{ij} x_{ijk} + \lambda \sum_{r \in R^{\text{no atend.}}} \pi_r$$ (costo de ruta más penalización por donativos no rescatados).
5. Restricciones: emparejamiento (mismo vehículo recoge en p_r y entrega en d_r), precedencia ($t_{p_r k} \le t_{d_r k}$) y capacidad en todo tramo.
6. Complejidad computacional: NP-hard (más difícil que CVRP por restricciones de precedencia y acoplamiento).
7. Alternativas sencillas de comparación: emparejamiento directo por cercanía (1 donador → 1 albergue cercano, típico de Food Rescue Hero).
8. Implementaciones en Python: `pyvroom` (soporta `shipments`), `ortools` (`AddPickupAndDelivery`).
9. Casos de uso reales: rescate directo de comida preparada (tipo Al Rescate) o perecederos críticos donde evitar el transbordo en bodega alarga la vida útil.
10. Limitaciones y riesgos: muy sensible a cancelaciones o variaciones de volumen de último minuto; si el donador cambia la cantidad prometida, puede saturar el vehículo en ruta.

#### 7. Vehicle Routing Problem with Time Windows (VRPTW)

1. Qué pregunta responde: cómo construir rutas de recolección/entrega respetando los horarios estrictos de cierre de tiendas/restaurantes y apertura de comedores o albergues.
2. Datos necesarios: mismos de CVRP/PDP más ventanas [a_i, b_i] y tiempo de servicio s_i (carga/descarga) por nodo.
3. Variables de decisión: $x_{ijk} \in \{0,1\}$ y hora de llegada $t_{ik} \ge 0$.
4. Función objetivo: minimizar distancia/tiempo total o cantidad de vehículos, más penalización por tardanza en ventanas blandas.
5. Restricciones: además de las de CVRP, $a_i \le t_{ik} \le b_i$ (ventanas duras) y propagación temporal $t_{ik} + s_i + \tau_{ij} - M(1 - x_{ijk}) \le t_{jk}$.
6. Complejidad computacional: NP-hard fuerte; incluso encontrar una solución factible puede ser NP-completo.
7. Alternativas sencillas de comparación: inserción más temprana (*earliest deadline first*, priorizando el donador que cierra primero).
8. Implementaciones en Python: `pyvroom` (altamente veloz en VRPTW), `ortools` (dimensión `Time`).
9. Casos de uso reales: recolección al cierre de panaderías/autoservicios y entrega antes del servicio de comida en comedores comunitarios.
10. Limitaciones y riesgos: las ventanas demasiado rígidas provocan rutas vacías o infactibilidad; con tráfico volátil (CDMX) es preferible usar ventanas blandas con penalización y holgura.

#### 8. Perishable Inventory Routing Problem (PIRP)

1. Qué pregunta responde: cuánto inventario perecedero enviar hoy a cada comunidad o conservar en almacén y qué rutas operar durante un horizonte multiperiodo para minimizar merma por caducidad y costos logísticos.
2. Datos necesarios: horizonte T, lotes con vida útil restante l, demanda por periodo d_it, capacidad de almacenamiento refrigerado/ambiente C_i y tasas de deterioro.
3. Variables de decisión: entrega q_itk por lote/edad, inventario I_it^l, merma w_it y ruteo x_ijkt.
4. Función objetivo: $$\min \sum_{t,k,i,j} c_{ij} x_{ijkt} + \sum_{t,i} \alpha w_{it} + \sum_{t,i} h_i I_{it}$$ (transporte + penalización por desperdicio + costo de conservación).
5. Restricciones: balance de inventario por antigüedad (FEFO), límite físico/frío en destino y restricciones de capacidad/ruteo.
6. Complejidad computacional: NP-hard muy exigente (acopla inventario multiperiodo + VRPTW).
7. Alternativas sencillas de comparación: heurística *inventory-first-route-second* (asignar lotes más próximos a vencer mediante FEFO y luego enrutar con VROOM/OR-Tools).
8. Implementaciones en Python: no existe un solver plug-and-play único; se implementa acoplando MILP (`pyomo`/HiGHS o `ortools`) para la etapa de inventario FEFO con `pyvroom` para el ruteo.
9. Casos de uso reales: distribución semanal de frutas, verduras y lácteos en bancos de alimentos (evita entregar más de lo que un comedor puede refrigerar).
10. Limitaciones y riesgos: exige control exacto de fechas de caducidad; sin disciplina de registro al ingreso, el modelo degrada rápidamente.

#### 9. Optimización estocástica (dos etapas)

1. Qué pregunta responde: qué decisiones estratégicas o de asignación tomar *antes* de conocer el volumen exacto donado (primera etapa) y qué acciones correctivas de redistribución ejecutar *después* de observar las donaciones reales (segunda etapa).
2. Datos necesarios: escenarios discretos $\omega \in \Omega$ con probabilidades p_ω de donación y demanda (basados en históricos o rangos de confiabilidad de donadores).
3. Variables de decisión: primera etapa x (ej. asignación de donador a banco o reserva de camiones) y segunda etapa y(ω) (flujos de recurso o déficit en cada escenario ω).
4. Función objetivo: $$\min_x \; c^\top x + \sum_{\omega \in \Omega} p_\omega Q(x, \omega)$$ donde Q(x, ω) es el costo/déficit óptimo del ajuste reactivo.
5. Restricciones: restricciones estructurales de primera etapa y balance/capacidad acoplados para cada escenario $\omega \in \Omega$.
6. Complejidad computacional: crece lineal o exponencialmente con |Ω|; tractable mediante aproximación promedio muestral (SAA) con 20–100 escenarios o descomposición de Benders.
7. Alternativas sencillas de comparación: modelo determinista evaluado con el percentil conservador (ej. usar 70% de lo prometido por donadores poco confiables) o enfoque reactivo puro (RDM).
8. Implementaciones en Python: `pyomo` + `mpi-sppy` (descomposición estocástica) o formulación explícita de equivalente determinista con HiGHS / `ortools`.
9. Casos de uso reales: planificación de red de BAMX combinando operación normal y respuesta a desastres naturales.
10. Limitaciones y riesgos: si se carece de datos históricos para estimar p_ω, las probabilidades inventadas inducen falsa precisión.

#### 10. Optimización robusta

1. Qué pregunta responde: cómo obtener un plan de asignación o ruteo que siga siendo factible y razonablemente bueno incluso en el peor escenario dentro de un conjunto de incertidumbre U (sin asumir probabilidades exactas).
2. Datos necesarios: valores nominales y cotas de desviación (ej. cada donador puede entregar hasta ±Δ de lo prometido, y a lo sumo Γ donadores fallan simultáneamente, presupuesto de incertidumbre de Bertsimas–Sim).
3. Variables de decisión: variables de decisión del problema base más variables duales auxiliares de la reformulación robusta.
4. Función objetivo: $$\min_{x \in X} \max_{\xi \in \mathcal{U}} f(x, \xi)$$
5. Restricciones: deben cumplirse para todo $\xi \in \mathcal{U}$ (en formulación Bertsimas–Sim se linealiza añadiendo restricciones y variables duales).
6. Complejidad computacional: conserva la misma clase computacional que el modelo base (un LP robusto sigue siendo un LP).
7. Alternativas sencillas de comparación: aplicar un margen de seguridad fijo (buffer) sobre la oferta y tiempos de viaje.
8. Implementaciones en Python: `pyomo`, `cvxpy`, `ortools` (contraparte robusta lineal) o paquetes especializados como `rsome`.
9. Casos de uso reales: distribución equitativa de alimentos donados bajo incertidumbre de oferta y cierres viales.
10. Limitaciones y riesgos: puede resultar excesivamente conservadora (sacrificar demasiada eficiencia o dejar capacidad ociosa) si no se calibra correctamente el parámetro Γ ("precio de la robustez").

#### 11. Optimización multiobjetivo

1. Qué pregunta responde: cómo visualizar y negociar compromisos (*trade-offs*) irreconciliables entre minimizar desperdicio/costo, maximizar cobertura/valor nutricional y asegurar equidad territorial.
2. Datos necesarios: parámetros requeridos por cada objetivo individual (costos, composición nutricional de alimentos, déficit por comunidad) y preferencias/umbrales de los tomadores de decisión.
3. Variables de decisión: heredadas del problema operativo (flujos, asignaciones o rutas).
4. Función objetivo: $$\min_x \; (f_1(x), f_2(x), \dots, f_m(x))$$ (por ejemplo: f_1 = costo/emisiones, f_2 = −volumen/nutrición entregada, f_3 = inequidad).
5. Restricciones: restricciones operativas del modelo más cotas ε_k si se usa el método ε-constraint ($f_k(x) \le \epsilon_k$).
6. Complejidad computacional: genera un conjunto (frente de Pareto) que exige resolver múltiples instancias o emplear algoritmos evolutivos (NSGA-II), multiplicando el tiempo de cómputo.
7. Alternativas sencillas de comparación: suma ponderada simple con 3 perfiles predefinidos ("eficiencia máxima", "equilibrio", "equidad prioritaria") o metas lexicográficas.
8. Implementaciones en Python: `pymoo` (NSGA-II/III), método ε-constraint con `pyomo`/HiGHS o `ortools`.
9. Casos de uso reales: despacho FEFO nutricional en almacén único y diseño de red logística de bancos.
10. Limitaciones y riesgos: entregar decenas de soluciones de Pareto paraliza a operadores sin formación técnica; la interfaz debe traducir el frente en máximo 3 escenarios comprensibles.

#### 12. Equidad territorial

1. Qué pregunta responde: cómo garantizar que los alimentos lleguen de manera proporcional y justa a las zonas con mayor carencia alimentaria, evitando que las rutas se concentren solo en comunidades cercanas al depósito o con mayor capacidad administrativa.
2. Datos necesarios: indicador de necesidad d_i (población en carencia alimentaria o pobreza extrema por AGEB/municipio vía CONEVAL/INEGI) y cantidad recibida y_i.
3. Variables de decisión: asignaciones y_i, tasa de cobertura (*fill rate*) $\rho_i = y_i / d_i$ y desviaciones respecto al ideal e_i.
4. Función objetivo: existen cuatro formulaciones típicas: (a) **Max-Min** ($\max \min_i \rho_i$), (b) **Mínima desviación absoluta respecto al promedio** ($\min \sum_i |\rho_i - \bar{\rho}|$, benchmark Orgut et al.), (c) **Penalización de inequidad** ($\max \sum_i y_i - \beta \sum_i \text{dev}_i$, enfoque `arXiv:2111.05839`), o (d) **Coeficiente de Gini / entropía** aproximados linealmente.
5. Restricciones: límites de oferta total $\sum_i y_i \le S$ y tolerancia máxima de inequidad $|\rho_i - \rho_j| \le \theta$.
6. Complejidad computacional: linealizable (LP polinomial) para Max-Min y desviación absoluta; rápida incluso a escala estatal.
7. Alternativas sencillas de comparación: reparto estrictamente proporcional al padrón de beneficiarios (*fair-share*).
8. Implementaciones en Python: `scipy.optimize.linprog`, `ortools` (GLOP), `pyomo`.
9. Casos de uso reales: asignación semanal entre agencias comunitarias en Feeding America (`arXiv:2111.05839`) y redes tipo BAMX.
10. Limitaciones y riesgos: perseguir equidad perfecta (θ = 0) puede obligar a dejar alimentos sin entregar (desperdicio en almacén) si un nodo remoto no tiene capacidad de recibirlos.

#### 13. Simulación Monte Carlo

1. Qué pregunta responde: qué tan bien se comporta un plan logístico o de inventario (probabilidad de desabasto, merma esperada, horas extra) cuando oferta, demanda, caducidad y tiempos de viaje fluctúan aleatoriamente.
2. Datos necesarios: distribuciones de probabilidad empíricas o triangulares (mínimo, moda, máximo) para cada fuente de incertidumbre (ej. volumen donado, tráfico, falla de refrigeración).
3. Variables de decisión: ninguna directamente (evalúa políticas fijas x propuestas por optimización o heurísticas).
4. Función objetivo: estimación de indicadores esperados $\hat{E}[g(x,\xi)] = \frac{1}{N}\sum_{n=1}^N g(x, \xi^{(n)})$ y cuantiles de riesgo (percentil 95 de merma o déficit).
5. Restricciones: reglas operativas simuladas (ej. si llega tarde, descartar producto o reasignar al día siguiente).
6. Complejidad computacional: $O(N \cdot C_{\text{sim}})$; típicamente N = 1,000 a 10,000 réplicas ejecutables en segundos o minutos en Python vectorizado.
7. Alternativas sencillas de comparación: análisis de sensibilidad de 3 escenarios (pesimista, base, optimista).
8. Implementaciones en Python: `numpy`, `scipy.stats`, `simpy` (simulación de eventos discretos para bodegas/flujos).
9. Casos de uso reales: prueba de estrés de políticas de inventario perecedero y de capacidad de almacén ante picos estacionales (ej. diciembre, donde nota de prensa citada por Red BAMX reporta incremento de 40% en desperdicio) o disrupciones.
10. Limitaciones y riesgos: basura entra, basura sale; distribuciones mal calibradas enmascaran riesgos extremos (colas pesadas como huracanes).

#### 14. Optimización de cadenas de frío

1. Qué pregunta responde: cómo asignar alimentos altamente perecederos a vehículos y almacenes refrigerados (o con contenedores isotérmicos) maximizando vida útil remanente y minimizando consumo energético y emisiones.
2. Datos necesarios: temperatura ambiente y de viaje, sensibilidad térmica por categoría alimentaria (ej. pescados/mariscos vs. granos), vida útil inicial y disponibilidad de equipo frío por vehículo/sede.
3. Variables de decisión: asignación de carga a vehículo refrigerado vs. ambiente, secuencia de paradas y puntos de enfriamiento intermedio.
4. Función objetivo: $$\min \sum \text{costo\_transporte\_frío} + \sum \gamma \cdot \text{pérdida\_calidad}(t_i, T_i)$$
5. Restricciones: compatibilidad térmica (productos críticos solo en flota refrigerada o rutas de duración ≤ t_max) y límites de capacidad térmica.
6. Complejidad computacional: NP-hard (extensión de CVRPTW/PIRP con flota heterogénea y deterioro no lineal).
7. Alternativas sencillas de comparación: regla de segmentación dura (carga fría primero y solo en vehículos con cámara; carga seca para el resto) y ruteo independiente.
8. Implementaciones en Python: `pyvroom` (usando `skills` para compatibilidad frío/seco) + función de deterioro en `numpy` (`scipy`).
9. Casos de uso reales: rescate de perecederos en climas cálidos extremos (Tapachula, Acapulco) y doble ruteo verde.
10. Limitaciones y riesgos: si se carece de sensores de temperatura (IoT), no se puede verificar ruptura térmica real; en baja infraestructura, priorizar tiempos máximos de tránsito (<2–3 h) es más realista que modelos bioquímicos complejos.

#### 15. Redes resilientes ante desastres

1. Qué pregunta responde: cómo diseñar y reconfigurar en tiempo real una red de rescate/ayuda alimentaria para seguir operando cuando fallan carreteras, bodegas o suministro eléctrico (ej. huracanes Otis/John en Acapulco).
2. Datos necesarios: grafos viales alternativos (OpenStreetMap), nodos de resguardo/albergues, probabilidad/escenarios de bloqueo de arcos y oferta extraordinaria de donativos de solidaridad.
3. Variables de decisión: rutas alternativas, activación de nodos temporales/móviles y reasignación de excedentes de estados vecinos.
4. Función objetivo: maximizar población cubierta y alimentos entregados post-desastre minimizando tiempo de respuesta y pérdida de conectividad.
5. Restricciones: restricciones de acceso físico en arcos no dañados, redundancia mínima (cada zona crítica alcanzable desde ≥2 puntos de suministro) y compatibilidad con operación regular.
6. Complejidad computacional: NP-hard (combinación de localización, estocástico/robusto y flujo en red degradada).
7. Alternativas sencillas de comparación: análisis de conectividad de grafos (rutas disjuntas y centralidad de nodos) en `NetworkX` y planes de contingencia preasignados.
8. Implementaciones en Python: `networkx`, `osmnx` (descarga y corte de redes viales OSM), `ortools` / `pyomo`.
9. Casos de uso reales: planificación dual regular + desastres en BAMX y respuesta de emergencia con OpenRouteService (*ResQMesh*).
10. Limitaciones y riesgos: después de un huracán mayor falla la red celular y eléctrica; cualquier herramienta debe permitir exportar listas y mapas estáticos/offline antes o durante la contingencia.

### Estrategias para información incompleta, baja infraestructura y bajo presupuesto

En organizaciones mexicanas pequeñas o de emergencia, la optimización matemática compleja fracasa si exige datos que nadie captura. La literatura y la experiencia de campo respaldan una **jerarquía de degradación elegante**: cuando no hay historial de donaciones, sustituir optimización estocástica por asignación MCF con factor de seguridad conservador o robusta simple; cuando no hay GPS ni celulares inteligentes en campo, reemplazar VRPTW dinámico por ruteo *inventory-first-route-second* en lotes matutinos impresos o enviados por WhatsApp; y cuando no hay cámaras frías ni escáneres de código de barras, aplicar una regla FEFO por categorías amplias (ultra-perecedero ≤48 h, perecedero ≤7 días, seco) usando hojas de cálculo estandarizadas.

---

## C. Arquitectura de un producto mínimo viable abierto

El principio rector de diseño es **no construir una aplicación móvil de consumidor ni un ERP completo**, sino una **herramienta ligera de apoyo a la decisión** (dockerizada y auto-alojable en infraestructura mínima) que consuma los registros que las organizaciones ya llevan (Excel, CSV o Google Sheets), los cruce con datos abiertos oficiales de México y devuelva planes accionables de asignación, rutas y métricas.

| Capa | Función | Tecnologías recomendadas (open source y gratuitas) | Requerimiento mínimo / salida |
| :--- | :--- | :--- | :--- |
| Ingesta de baja fricción | Capturar inventario disponible, donadores prometidos, capacidad vehicular y lista de comedores/albergues sin exigir digitalización total. | Plantillas CSV/XLSX validadas (`pandas`/`pydantic`) + formulario web ligero o bot opcional de WhatsApp/Telegram para reportes rápidos. | Funciona con un archivo subido una vez al día desde una laptop básica o teléfono. |
| Base de datos abiertos | Georreferenciar demanda vulnerable y oferta potencial sin encuestas costosas. | Marco Geoestadístico INEGI (AGEB/localidades), DENUE (comercios de alimentos/restaurantes/hoteles), CONEVAL/INEGI Líneas de Pobreza y OpenStreetMap. | Almacenado en GeoPackage / SQLite (SpatiaLite) o DuckDB local; cero costos de licencia. |
| Motor de enrutamiento vial | Calcular matrices de distancia y tiempo reales (evitando APIs comerciales de pago). | OpenRouteService (ORS) auto-alojado con extracto OSM de México (con respaldo euclidiano ajustado si falla la red). | Corre en contenedor local o servidor VPS económico. |
| Núcleo de optimización | Resolver asignación equitativa (MCF + penalización `arXiv:2111.05839`), despacho FEFO nutricional y ruteo CVRP/VRPTW/PDP. | Python 3.11+, `ortools`, `pyvroom`, `pyomo` + HiGHS (`highspy`), `networkx`. | Resolución en <30 segundos para instancias urbanas típicas (50–200 nodos). |
| Capa de salida offline/baja banda | Entregar planes comprensibles para choferes, voluntarios y coordinadores. | Interfaz ligera (`Streamlit` o FastAPI + HTML estático), exportación a PDF/Excel imprimible, enlaces directos a OpenStreetMap/Google Maps y mensajes resumidos para WhatsApp. | Tolerante a desconexión en campo; sin requerir que choferes instalen apps. |
| Coordinación voluntaria (opcional) | Cuando una localidad desee autoorganizar turnos de recolección barrial. | Integración conceptual o enlace a instancia existente de **Karrot** (no reprogramar su lógica). | Evita duplicar esfuerzos de software comunitario. |

Para prevenir el fracaso habitual de proyectos tecnológicos para el desarrollo (ICT4D) —causados por asumir conectividad constante, soporte TI permanente o diseños importados ajenos a la operación local —, el MVP debe publicarse bajo licencia permisiva (MIT o Apache 2.0), contar con documentación en español y modo demostración con datos sintéticos reproducibles, y evitar dependencias obsoletas (a diferencia de Mustard Seed Database en Ruby 1.9.3).

---

## D. Propuesta diferenciada para las cinco ciudades objetivo

Un error frecuente en logística humanitaria es aplicar una plantilla nacional uniforme. Cada ciudad objetivo posee una estructura de oferta, demanda, clima y vulnerabilidad radicalmente distinta que exige parametrizar algoritmos diferentes.

| Ciudad | Perfil operativo y actores ancla | Riesgo / restricción principal | Algoritmos prioritarios | Modelo operativo recomendado |
| :--- | :--- | :--- | :--- | :--- |
| Ciudad de México | Alta densidad de oferta mayorista y preparada (CEDA, ITACATE, BAMX CDMX 1/3/4, APT, Sólo Por Ayudar) y 600 comedores sociales. | Congestión vial extrema, ventanas de tiempo rígidas en hoteles/retail y alta fragmentación institucional. | VRPTW + PDP (para comida preparada tipo Al Rescate) + MCF multi-almacén para balancear CEDA → comedores. | **Capa de interoperabilidad** entre nodos de Iztapalapa/CEDA y comedores/albergues, generando matrices de horario real y evitando viajes traslapados. |
| Tapachula | Nodo agrícola (Soconusco) y alta presión migratoria. Ancla: BAMX Tapachula (Mercado Laureles) y albergues de ACNUR. | Calor y humedad (ruptura de cadena de frío), desnutrición/anemia infantil (37% en su población objetivo según su portal) y flujos poblacionales variables. | PIRP simplificado (FEFO + restricción de calor/tiempo) + optimización nutricional + MCLP hacia colonias y albergues. | **Rescate agrícola de ciclo corto** + asignación priorizada por perfil proteico/micronutrientes hacia población infantil y albergues. |
| Acapulco | **Sin BAMX afiliado en directorio nacional**; alta pobreza estatal (60.4% en 2022 y 66.4% en 2020 en Guerrero); zona de desastres (Otis/John). | Colapso vial/eléctrico post-huracán, calor intenso e inexistencia de bodega central fija consolidada. | Redes resilientes (`NetworkX`/OSM) + estocástico 2 etapas + MCLP para micro-centros temporales/móviles. | **Red descentralizada de contingencia**: pre-mapear hoteles/comercios donadores, iglesias/escuelas como nodos móviles y rutas de abastecimiento desde estados vecinos con mapas offline. |
| Puebla | Red consolidada en periferia industrial (BAMX Puebla/Tlaxcala en Coronango, >1,400 t) + OSC locales (CAD A.C.). | Dispersión entre zona metropolitana y municipios rurales pobres (Puebla: 19.1% pobreza extrema por ingresos); costo de transporte por kilómetro. | Equidad territorial (`arXiv:2111.05839`) + CVRP/VRPTW de larga distancia + P-Median para puntos de consolidación. | **Optimización de equilibrio eficiencia–equidad**, reduciendo sesgo hacia beneficiarios cercanos al corredor industrial e incorporando rutas consolidadas semanales. |
| Tijuana | Hub fronterizo con BAMX Tijuana, programa Rescates Transfronterizos y alta densidad de albergues migrantes/desplazados. | Incertidumbre en cruces aduanales/donaciones fronterizas y picos súbitos de población en albergues (migración + desplazados Otis). | Optimización robusta (contra retrasos fronterizos) + asignación MCF equitativa hacia red de albergues + VRPTW. | **Coordinación de última milla para albergues** y manejo robusto de lotes transfronterizos con vida útil variable, complementando con alertas ligeras tipo Karrot para excedentes locales. |

---

## E. Experimentos científicos ordenados por valor esperado

Para validar si la optimización matemática realmente mejora las heurísticas manuales en organizaciones mexicanas antes de invertir en software complejo, se propone ejecutar seis experimentos ordenados de mayor a menor relación valor esperado / esfuerzo.

| Orden | Experimento | Hipótesis principal | Datos mínimos necesarios | Línea base (comparador) | Criterio de éxito |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Frontera eficiencia–equidad en asignación de almacén (`arXiv:2111.05839`) | Ajustar un factor de penalización β mejora la equidad (*fill rate* mínimo) con <5% de pérdida en volumen total entregado. | Inventario semanal por categoría, padrón de agencias/comedores y capacidad de recepción de cada una. | Reparto actual del banco o *fair-share* manual. | Reducción de varianza en cobertura entre agencias ≥25% manteniendo ≥95% de aprovechamiento de inventario. |
| 2 | Despacho FEFO nutricional multiobjetivo (Suárez et al., 2024) | Priorizar lotes por caducidad y brecha nutricional reduce merma interna y mejora adecuación dietética. | Inventario con fecha estimada de caducidad, peso por categoría y perfil de edad de beneficiarios. | FIFO/manual por orden de llegada. | Reducción de merma en bodega ≥20% y mejora medible en diversidad/proteína entregada. |
| 3 | Ruteo CVRP/VRPTW con `pyvroom` + ORS vs. rutas empíricas | Reoptimizar secuencias de paradas y consolidación vehicular recorta distancia y tiempo de tránsito de perecederos. | Coordenadas de 20–60 paradas, horarios, carga estimada y capacidad de camiones. | Hojas de ruta manuales históricas de 4 semanas. | Ahorro ≥12–18% en km recorridos y mayor cumplimiento de ventanas de tiempo. |
| 4 | Heurística *inventory-first-route-second* en perecederos (Tapachula/CDMX) | Limitar duración máxima de ruta sin refrigeración reduce pérdidas post-recolección en clima cálido. | Categoría del alimento, tiempos de viaje ORS y registro visual de rechazo/merma al entregar. | Ruteo combinado sin restricción térmica. | Reducción ≥15% en producto descartado al arribo. |
| 5 | Simulación Monte Carlo de confiabilidad de donadores | Incorporar factores de seguridad por donador reduce rutas desperdiciadas (camiones semivacíos). | Promesa vs. recepción real de 8–12 semanas (histórico o bitácora piloto). | Asumir 100% de cumplimiento de promesas. | Disminución ≥20% en kilómetros "en vacío" y desabastos imprevistos. |
| 6 | Modelo estocástico 2 etapas / red resiliente (caso Acapulco) | Pre-identificar nodos alternativos con `NetworkX`/OSM reduce el tiempo de respuesta tras cierres viales simulados. | Grafo OSM de Acapulco + cortes simulados de arcos críticos + sitios públicos candidatos. | Plan reactivo puro (esperar apertura de vía principal). | ≥80% de cobertura en refugios bajo escenarios de bloqueo de 30% de vialidades principales. |

---

## F. Métricas de desempeño e impacto social

Para evitar medir únicamente "kilos entregados" (métrica que incentiva repartir carbohidratos baratos o concentrarse cerca del almacén), el proyecto debe adoptar un tablero balanceado en cinco dimensiones.

| Dimensión | Indicador clave (KPI) | Definición operativa | Fuente / estándar de referencia |
| :--- | :--- | :--- | :--- |
| Eficiencia operativa | Costo logístico por tonelada entregada | (Combustible + mantenimiento + operación) / toneladas aprovechables entregadas. | Reportes internos; comparar contra referencia BAMX (300 MXN/paquete para 4 personas). |
| Eficiencia operativa | Tasa de rescate efectivo y ocupación vehicular | Porcentaje de donaciones ofrecidas efectivamente recogidas y % de capacidad útil del camión. | Benchmark reportado por Food Rescue Hero: 99% de nivel de servicio en micro-rescates. |
| Equidad territorial | Cobertura mínima (*fill rate* mínimo) y desviación equitativa | Mínima proporción recibida/necesaria entre las zonas atendidas y desviación absoluta media. | Literatura Orgut et al. / `arXiv:2111.05839` ponderando con carencia CONEVAL. |
| Calidad y nutrición | Tasa de merma post-rescate y diversidad nutricional | Kg descartados entre acopio y entrega final; proporción de frutas/verduras/proteína sobre total. | Enfoque FEFO nutricional (Suárez et al., 2024) y datos de anemia local (Tapachula). |
| Impacto ambiental | Toneladas de CO2e evitadas | Toneladas rescatadas × factor de emisión conservador − emisiones del transporte logístico. | **Advertencia metodológica obligatoria**: reportar rango y supuesto usado (ver nota abajo). |
| Sostenibilidad y adopción | Tasa de uso autónomo sin desarrolladores | % de semanas donde el equipo local genera e imprime rutas/asignaciones por sí mismo. | Prevención de abandono tecnológico ICT4D. |

Respecto al cálculo de **CO2e evitado**, existe una amplia dispersión en la literatura según si se contabilizan solo emisiones *downstream* (vertedero) o el ciclo de vida completo (*cradle-to-grave*): los resultados anuales de FoodCloud 2023 reportan 27,885 toneladas rescatadas equivalentes a 89,232 tCO2e evitadas, lo que implica un factor efectivo de `89,232 / 27,885 ≈ 3.20 tCO2e/t`. En cambio, la evidencia de *Nature Food* (2025) sobre reciclaje/desvío de relleno sanitario estima mitigaciones cercanas a ~1.0 tCO2e/t, y la Comisión para la Cooperación Ambiental de Norteamérica (CEC) reporta 0.8 tCO2e/t solo *downstream*. A esto se suma que un kilogramo de carne de res (99.48 kg CO2e/kg) tiene un impacto radicalmente distinto al de las papas (0.46 kg CO2e/kg) según Poore y Nemecek (2018). Por rigor científico, el tablero de la herramienta debe **reportar siempre un valor conservador basado en desglose por categoría alimentaria y descontar las emisiones reales de los kilómetros recorridos** en cada ruta optimizada, evitando prometer créditos de carbono inflados.

---

## G. Propuesta de piloto con recursos mínimos

Se recomienda un piloto de **12 semanas** en **un solo sitio operativo** —idealmente un banco regional de escala intermedia con voluntad de colaboración como BAMX Puebla o Tapachula, o una red acotada de 15–25 comedores/albergues en Iztapalapa (CDMX) o Tijuana— antes de escalar a un entorno de emergencia como Acapulco.

1. **Semanas 1–3 (Diagnóstico y línea base)**: acordar protocolo de privacidad (datos agregados por comedor/albergue, nunca datos personales identificables de beneficiarios sin encriptación), mapear donadores/receptores con coordenadas OSM/INEGI y registrar durante 2–3 semanas el desempeño manual actual (km, merma, tiempos y cantidades por categoría).
2. **Semanas 4–6 (Despliegue del MVP en sombra / *shadow mode*)**: ejecutar diariamente el motor abierto (`ortools` + `pyvroom` + ORS) sobre los mismos datos reales *sin alterar aún las decisiones del operador*, comparando las rutas y asignaciones propuestas frente a las manuales (Experimentos 1 y 3). Ajustar ventanas de tiempo y capacidades vehiculares reales.
3. **Semanas 7–10 (Operación asistida en vivo)**: entregar hojas de ruta imprimibles y enlaces de navegación vía WhatsApp al equipo de logística; introducir la regla de asignación equitativa y el etiquetado básico FEFO (ultra-perecedero / perecedero / seco). Medir cumplimiento, rechazo de producto y fricción humana semanalmente.
4. **Semanas 11–12 (Evaluación independiente y decisión Go/No-Go)**: auditar ahorros de kilómetros/merma, equidad entre comunidades y si el coordinador local es capaz de operar la herramienta de forma autónoma sin intervención del equipo investigador.

**Recursos mínimos estimados**: una computadora portátil estándar o un servidor VPS económico para hospedar Docker (ORS regional + Python), conectividad básica para descargar plantillas y enviar PDFs, un investigador/ingeniero de operaciones a tiempo parcial y una contraparte operativa local (2–3 horas/semana).

**Consideraciones legales y de riesgo en México**: el piloto debe alinear sus formatos de trazabilidad de donativos con el **Artículo 125 del Reglamento de la LISR** (reglas para donación de bienes perecederos antes de su destrucción) y con el marco de la **Ley General de la Alimentación Adecuada y Sostenible (LGAAS)** promulgada el 17 de abril de 2024. Para mitigar riesgos de privacidad (contrastando con vulnerabilidades reportadas en apps comerciales), el sistema no requiere almacenar identificaciones, domicilios personales ni fotografías de beneficiarios.

---

## H. Valor adicional del proyecto frente a las soluciones existentes

La revisión integral demuestra que **el mercado mexicano no necesita otra app tipo Cheaf ni un clon de Karrot**. Cada actor existente cubre una pieza específica, dejando descubierto un espacio de alto impacto social donde una herramienta abierta aporta valor genuino y no duplicativo:

| Brecha no resuelta por soluciones actuales | Por qué no la cubren las iniciativas existentes | Valor adicional del proyecto propuesto |
| :--- | :--- | :--- |
| Optimización matemática transparente de equidad y nutrición | Cheaf optimiza margen/descuento comercial; Pacto por la Comida mide y coordina alianzas sin software operativo; los bancos locales suelen operar con hojas de cálculo o ERP cerrados sin modelos de equidad ni FEFO nutricional. | Integra asignación equitativa verificable (`arXiv:2111.05839`), despacho FEFO nutricional y ruteo optimizado en Python abierto y auditable. |
| Accesibilidad gratuita para organizaciones pequeñas e independientes | Food Rescue Hero cuesta entre 500 y 1,250 USD/mes; Foodiverse no es código abierto libre; PantrySOFT es SaaS propietario. | Software 100% gratuito, reproducible y en español, utilizable tanto por bancos afiliados a BAMX como por OSC independientes (ej. CAD A.C., albergues ACNUR). |
| Operación en baja conectividad y datos incompletos | Las apps tipo *ridesharing* exigen alta densidad de smartphones, datos móviles y voluntarios motorizados. | Funciona por lotes diarios con archivos CSV/Excel, matrices offline ORS y salidas imprimibles o por WhatsApp. |
| Preparación logística para emergencias y ciudades sin banco físico | El caso de Acapulco evidenció la ausencia de banco afiliado y la dependencia de envíos reactivos de emergencia. | Incorpora análisis de resiliencia vial (`NetworkX`/OSM) y planeación estocástica dual (regular + desastres) adaptada a la realidad de BAMX y México. |

En conclusión, la estrategia con mayor probabilidad de éxito sostenible consiste en **construir este núcleo abierto como bien público digital interoperable**, validarlo mediante un piloto austero de 12 semanas junto a un actor local establecido y ofrecer sus módulos (equidad, FEFO, ruteo y resiliencia) para **potenciar —y no sustituir—** la infraestructura humana y logística que ya rescata cientos de miles de toneladas de alimentos cada año en México.