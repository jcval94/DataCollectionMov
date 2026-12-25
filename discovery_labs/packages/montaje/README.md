# Montaje de AI Discovery Labs

C3 · [Coordinación](https://github.com/jcval94/DataCollectionMov/issues/102). Decide qué efecto va en cada momento del guion y revisa que no se estorben. **No edita video.** Cortar, dibujar y mandar a Resolve sigue en harness-video.

Desde el 24 de diciembre de 2026 las reglas y las preferencias de JC se cambian aquí. No hace falta instalar nada: Python 3.10 o posterior, probado con 3.12 y 3.13 en Linux.

## Del guion al plan

Desde la raíz, antes de grabar:

```bash
python discovery_labs/packages/montaje/ensayo.py guion.md -o ensayo/
```

Exporta el guion al contrato común, reparte las palabras a la velocidad declarada y arma el plan. Avisa qué escena se queda sin efecto y por qué. Una afirmación en borrador detiene el plan, igual que en la edición real. Para ver solo el ritmo, añade `--suponer-aprobado`: el plan sale marcado como «ENSAYO» y no aprueba nada.

Con el primer corte grabado, desde esta carpeta:

```bash
python -m montaje.contrato_t13 PAQUETE -o trabajo/
python -m montaje.alinear trabajo/escenas.json corte.palabras.json -o trabajo/alineadas.json
python -m montaje.sincronia trabajo/alineadas.json corte.palabras.json -o trabajo/situadas.json
python -m montaje.vincular trabajo/situadas.json trabajo/paquete.json -o trabajo/vinculadas.json
python -m montaje.intencion trabajo/vinculadas.json -o trabajo/momentos.json --plan trabajo/plan.json --palabras corte.palabras.json
python -m montaje.plan trabajo/plan.json --palabras corte.palabras.json --comandos armar.sh
```

`plan.json` y los comandos `recetas.…` se ejecutan en harness-video. `python -m montaje.biblioteca` muestra las combinaciones, con las que JC eligió a ciegas.

## Qué hay

| Archivo | Para qué |
|---|---|
| `montaje/` | El planificador, 67 combinaciones y `preferencias.json`, con las elecciones y notas de JC |
| `montaje/_base.py`, `_graficos.py`, `graficos_opciones.json` | Lo único que tomaba del editor: ocho utilidades y las opciones de los gráficos |
| `montaje/sincronia.py` | Muestra cada frase, cifra o término cuando se dice. Nuevo aquí; el editor no lo tiene |
| `ensayo.py` | Del guion al plan, sin grabación |
| `traer.py` | De dónde salió cada archivo: harness-video `24a2b28` |
| `paridad.py` | Compara 169 pedidos con el editor |
| `tests/` | 66 pruebas sin video |

## Comprobado

- **169 de 169** pedidos dan lo mismo aquí y en el editor: el mismo código, texto y archivos. Al cambiar una regla a propósito, la comparación falla.
- 66 de las 70 pruebas de los cinco módulos de origen. Las otras cuatro montan video y se quedan en harness-video.
- El contrato es el de `shared/video_contract`. No se trajo otra copia.
- Un guion de 19 escenas pasa entero por la cadena. El ensayo encontró una gráfica que se encimaba con un rótulo.

```bash
python -m unittest discover -s discovery_labs/packages/montaje/tests
python discovery_labs/packages/montaje/paridad.py ../harness-video     # necesita un clon del editor y numpy
```

## Límites

- No se renderizó nada. El plan dice qué debería pasar, no cómo se ve.
- `graficos_opciones.json` es una foto de las recetas del editor. Si allá cambia un gráfico, hay que volver a leerlas con `traer.py`.
- harness-video conserva su copia del planificador para poder editar. Se retira solo con permiso de JC, cuando el editor consuma este paquete.
- Los tiempos del ensayo son estimados. Los reales salen de alinear la grabación.
