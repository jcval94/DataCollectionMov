# BR-07 · Protocolo acotado (29-11-2026, CDMX)
Base main `77af440ab8efb83ef2e7fe7957412589c985b298` (#29). Este diseño se fija para la nueva descripción, con conocimiento de resultados históricos y del borrador #20; no es un preregistro ciego.

## Población y contrato
Unidad episodio (no obra física ni motivo contado); 381 GUEST=0, sensibilidad de 378 retirando únicamente S09E10/S15E04/S26E10, y 22 invitados aparte (descriptivo). Verificar hash Bronze, 403 IDs, diccionario OR y atlas por ID, sin corregir etiquetas. Se preservan los 66 pares y el contraste separado CABIN–WINTER. No se ejecutan nuevas pruebas Fisher/BH, bootstrap, permutaciones, modelos, comparación inferencial por épocas o análisis O2/O3. Se reutilizan efecto, p, q y el IC archivado de cabaña–invierno. Los otros IC de #20 se citan exclusivamente como auditoría de trabajo no integrado; no se importan como resultados de main ni se recalculan. HF-02 PENDING, O2 bloqueado, O3 condicional, investigación y audiovisual no aprobados.

## Comparación O1 y auditoría
- Reconstruir 2×2 desde el atlas y Bronze para verificar los 66 y CABIN–WINTER; guardar discrepancias, no sobreescribir el archivo original. E = nA*nB/N; lift O/E; exceso = 100*(O-E)/N; soporte O/N. Mostrar q BH de las 66 incluyendo el par compartido; CABIN–WINTER p aislada, no comparar q. Reportar celdas y margen tanto para 381 como 378 y 22 invitados.
- Descomponer O y E_s = nA_s*nB_s/n_s por las 31 temporadas ordinales; delta_s, información (ambos motivos varían), positivos/negativos/empates solo informativas; contar temporadas con coincidencia. Esto es una visualización de aportes a O1 y auditoría de composición, no confirmación entre épocas; sin nueva p, IC estacional o prueba de replicación. No seleccionar ventanas ni afirmar estabilidad inferencial. 
- Auditar #20: leer protocolo, código, manifiesto y payload de pares del HTML fijado por SHA. Comparar 91 tablas y E_s con los datos, 67 contra main. El draft ya trae exacto estratificado, Holm (88), bootstrap de 399 temporadas, sensibilidad 378 y leave-one-season; no repetirlo. El HTML contiene solo 381: registrar límite de acceso de 378. No leer/presentar cifras PCA o clusters.
- Dependencias: intersección de las columnas OR, y jerarquías candidatas del diccionario y #20 (CABIN→STRUCTURE, WINTER→SNOW, etc.). Contar violaciones observadas por ID, no inferir tautologías perfectas ni recodificar. Para montaña–nieve distinguir coincidencias con y sin SNOWY_MOUNTAIN, sin denominar su resto un contraste corregido.
- Casos seleccionados por magnitud absoluta, diversidad de signos y valor explicativo: lago–río, río–cascada, montaña–lago, mar–árboles, mar–lago, cabaña–invierno, montaña–nieve (mecánico), y un nulo con buen soporte (sol–estructuras). Listar atlas IDs en las cuatro celdas, mostrar hasta 3 por celda, enlazar cada ID; coincidencias cero no tienen ejemplos. No inspección visual independiente ni imágenes.

## Tríos O1 descriptivos (lista cerrada a priori)
1. CABIN + WINTER → montañas (generalizar hallazgo histórico).
2. ríos + cascadas → rocas (textura de agua/relieve).
3. mar + nubes → rocas (alternativa costera).
4. lagos + ríos → cascadas (control adversarial de escasez, no búsqueda de éxito).
5. montañas + nieve → árboles (control de dependencia por SNOWY_MOUNTAIN, no candidato).
Solo reportar O123, N, O12 y nC, E_ind = nA*nB*nC/N², E_AB = O12*nC/N, exceso respecto a E_AB y `P(C|AB)` vs `P(C)`; O1 no prueba interacción de tres vías (el segundo baseline conserva SOLO el primer par). Reportar sensibilidad 378 y todas las ocho celdas de 381, sin p, IC nuevo o scoring exhaustivo. Candidato descriptivo a revisión únicamente si O123>=10, E_AB>=5, |O123-E_AB|/N>=.02, sin dependencia de diccionario y mismo signo en 378; si no, conservar como insuficiente/pequeño/mecánico. No ejecutar log-lineal ni búsqueda 220 tríos.

## Decisión
Seguir en HF-02 solo si una relación no mecánica tiene conteo/efecto relevante (|delta|>=2 por 100, soporte esperado o observado >=10), q<.05 archivada (cabaña–invierno p aislada), y ejemplos adversariales útiles. Son candidatos, no aprobación. Priorizar auditoría de codificación (muestra visual con autorización) antes de formalizar replicación por épocas/modelo condicional. Cerrar como interpretación científica si dependencia por diseño, señal escasa, nulo o no discriminable; preservar todos los resultados. Si el control por temporada no conserva dirección/magnitud en futuros O2 aprobados, cerrar como descripción de catálogo. BR-14 cerrado como prioridad, ninguna ejecución de otras rutas.
