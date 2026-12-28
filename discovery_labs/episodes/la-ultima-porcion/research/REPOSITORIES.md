# Repositorios externos — candidatos; no dependencias instaladas

| Repositorio | Uso | Decisión inicial |
|---|---|---|
| [OR-Tools](https://github.com/google/or-tools) | Flujo, CP-SAT, VRP | Evaluar como motor principal (Apache-2.0) |
| [Food Rescue Robot](https://github.com/boulder-food-rescue/food-rescue-robot) | Donantes, turnos, recogida directa | Referencia operativa, Rails 3 antiguo |
| [SoS](https://github.com/AnnaLivia/SoS) | Modelo académico de entrega [caso](https://doi.org/10.1287/ited.2023.0042cs) | Auditar dato y simulación; no ejecutar binarios sin revisar |
| [SpOpt](https://github.com/pysal/spopt) | Localización y cobertura | Evaluar |
| [Tobler](https://github.com/pysal/tobler) | Interpolación territorial | Evaluar contra ponderación poblacional |
| [OSRM](https://github.com/Project-OSRM/osrm-backend) | Matriz de red OSM | Evaluar, no tráfico observado |
| [GeoPandas](https://github.com/geopandas/geopandas) | SHP y cruces espaciales | Evaluar |
| [DENUE-MX](https://github.com/Miscloud-Tech/denue-mx) | API oficial y filtros SCIAN | Comparar con conectores propios |
| [VROOM](https://github.com/VROOM-Project/vroom) | Motor VRP alternativo | Benchmark con OR-Tools |
| [PySAL](https://github.com/pysal/pysal) | Ecosistema espacial | Referencia |
| [PyVROOM](https://github.com/VROOM-Project/pyvroom) | API Python | Candidato DR-04 |
| [OpenRouteService](https://github.com/GIScience/openrouteservice) | Alternativa matriz de ruta | Candidato DR-04 |
| [Open Food Network](https://github.com/openfoodfoundation/openfoodnetwork) | Redes de comercialización | Referencia conceptual |
| [Karrot](https://karrot.world/) | Coordinación voluntaria | Investigar repositorio actual y licencia |

Revisar commit, licencia, mantenimiento, documentación, pruebas, costo computacional, modelo de datos y compatibilidad local antes de adoptar. Fijar versiones únicamente tras prueba reproducible. DR-04 contiene literatura y benchmark ampliados. La propuesta transversal Open Source Research Scout sigue como idea, fuera de este PR de episodio.
