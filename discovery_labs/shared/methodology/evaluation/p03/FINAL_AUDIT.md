# P03 · Auditoría final de 1,000 frases

19 de diciembre de 2026 · [resultado reproducible](FINAL_AUDIT.json) · [protocolo](protocol.md) · [lotes D–G](transfer/README.md)

## Decisión

**Restringir.** El corpus contiene 1,000 frases sintéticas únicas: 480 pruebas históricas congeladas y 520 frases de transferencia D–G. No existe validación humana y ninguna salida queda autorizada para publicación. Los resultados históricos se conservan por separado; no se suman a D–G porque corresponden a bloques y decisiones de priorización distintas.

## Resultado por lote

|Lote|Sensibilidad de la unión|Precisión de la unión|Falsas alarmas|Meta del lote|
|---|---:|---:|---:|---|
|D|100%|80.25%|16|No|
|E|100%|95.59%|3|Sí|
|F|100%|89.04%|8|No|
|G|100%|97.01%|2|Sí|

La unión D–G detectó 260/260 positivos y produjo 29 falsas alarmas: **100% de sensibilidad y 89.965% de precisión**. Incumple el mínimo global de 90%; no debe redondearse como aprobado.

## Métodos agregados en D–G

|Método|TP|Omisiones|Falsas alarmas|Sensibilidad|Precisión|Cumple 95% / 90%|
|---|---:|---:|---:|---:|---:|---|
|Reglas iniciales|84|176|13|32.31%|86.60%|No|
|Reglas ampliadas|121|139|28|46.54%|81.21%|No|
|Lector 1|260|0|0|100%|100%|Sí|
|Lector 2|260|0|1|100%|99.62%|Sí|
|Unión de lectores|260|0|1|100%|99.62%|Sí|
|Unión conservadora|260|0|29|100%|89.965%|No|

Las reglas ampliadas aumentaron F1 en 0.121 frente a las iniciales y conservaron precisión superior a 80%, pero solo alcanzaron 46.54% de sensibilidad. Por tanto, incumplen el objetivo secundario. El desempeño casi perfecto de lectores se limita a pares sintéticos construidos con el mismo criterio; no demuestra rendimiento humano ni generalización a guiones reales.

## Cobertura técnica

- Los 1,000 textos son únicos después de normalizar NFC, espacios y mayúsculas. Huella del corpus: `218d4504fcdb1ed143c134a4eb9d6829a4a97c96fd4736854a17f2f4ca545324`.
- Los cuatro manifiestos conservan las mismas versiones de reglas, lector combinado y umbrales.
- El arnés detectó 60 perturbaciones de 17 códigos y siete fallos de extracto.
- Tres recorridos binarios sintéticos —categórico, temporal y de negocio— reprodujeron denominadores, positivos y límites sin faltantes. Los tres quedaron en `review`, nunca en aprobación o publicación.
- Los 520 expedientes D–G continúan pendientes de revisión humana; cero de las 1,000 frases tiene certificación humana.

## Errores y muestra propuesta

Las 29 falsas alarmas de la unión incluyen 28 alertas exclusivas de reglas y una del segundo lector. Para revisión humana se propone una muestra pequeña que cubre los patrones principales:

- D001: examinar si ocurrió un efecto frente a afirmarlo.
- D024: atribución y compromiso de la voz.
- E020: afirmación atribuida a un vecino.
- F078: pregunta con explicaciones rivales, marcada por un lector.
- G073: asociación entre tutorías y desempeño.
- G086: cambio temporal débil después de una intervención.

No se propone ajustar reglas o umbrales con estos mismos datos. El siguiente paso requiere revisión humana de discrepancias y, si se cambia el detector, un conjunto nuevo reservado antes de evaluarlo.
