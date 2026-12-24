"""Revisa un gráfico pedido en el guion sin dibujarlo. Las opciones salen de graficos_opciones.json."""

import csv
import json
import tempfile
from pathlib import Path

TIPOS = ["barras", "histograma", "linea", "area", "caja", "dispersion", "clustering", "ridgeline", "dona",
         "cascada", "mapa_calor", "carrera"]
SINONIMOS = {"barra": "barras", "bar": "barras", "histogram": "histograma", "line": "linea", "lineas": "linea",
             "línea": "linea", "área": "area", "boxplot": "caja", "box": "caja", "scatter": "dispersion",
             "dispersión": "dispersion", "kmeans": "clustering", "cluster": "clustering", "ridge": "ridgeline",
             "pastel": "dona", "pie": "dona", "donut": "dona", "waterfall": "cascada", "heatmap": "mapa_calor",
             "mapa de calor": "mapa_calor", "mapa-calor": "mapa_calor", "race": "carrera",
             "carrera de barras": "carrera", "bar_race": "carrera"}
# claves del archivo que no son opciones de la receta
PROPIAS = {"tipo", "tabla", "video", "entrada", "salida", "opciones", "efectos", "comentario", "_comentario",
           "pedido"}
# opciones de la línea de comandos que no tiene sentido pedir desde el archivo
INTERNAS = {"help", "a_resolve", "resolve_sin_colocar", "resolve_lut_nodo", "sin_marca", "entrada", "salida", "foto"}


class SpecError(ValueError):
    pass


def normalizar_tipo(t):
    t0 = str(t or "").strip().lower()
    t1 = SINONIMOS.get(t0, t0).replace(" ", "_").replace("-", "_")
    if t1 not in TIPOS:
        raise SpecError(f"tipo '{t}' no existe. Tipos: {', '.join(TIPOS)}")
    return t1


def _llano(spec):
    """Junta opciones de arriba, de 'opciones' y de 'efectos' en un solo diccionario."""
    plano = {}
    for k, v in spec.items():
        if k not in PROPIAS:
            plano[k] = v
    for grupo in ("opciones", "efectos"):
        g = spec.get(grupo) or {}
        if isinstance(g, list):  # [{"nombre": "orden", "valor": "desc"}, ...] (como lo devuelve un modelo)
            g = {d.get("nombre"): d.get("valor") for d in g if isinstance(d, dict) and d.get("nombre")}
        if not isinstance(g, dict):
            raise SpecError(f"'{grupo}' debe ser un objeto {{nombre: valor}}")
        plano.update(g)
    return {str(k).strip().lstrip("-").replace("-", "_"): v for k, v in plano.items()}


def _valor(nombre, op, v):
    if op["tipo"] == "bool":
        if isinstance(v, str):
            v = v.strip().lower() in ("1", "true", "si", "sí", "yes", "verdadero")
        return bool(v)
    if v is None or v == "":
        return None
    if op["tipo"] in ("int", "float"):
        try:
            v = float(str(v).replace(",", "."))
        except ValueError:
            raise SpecError(f"'{nombre}' debe ser un número (recibí {v!r})")
        v = int(round(v)) if op["tipo"] == "int" else v
    elif isinstance(v, list):
        v = "|".join(str(x) for x in v) if nombre == "notas" else ",".join(str(x) for x in v)
    else:
        v = str(v)
    if v == "":
        return None
    if op["opciones"] and v not in op["opciones"]:
        raise SpecError(f"'{nombre}' acepta {op['opciones']} (recibí {v!r})")
    return v


def tabla_a_csv(tabla, carpeta):
    if not isinstance(tabla, list) or len(tabla) < 2 or not all(isinstance(f, list) for f in tabla):
        raise SpecError("'tabla' debe ser una lista de filas (la primera con nombres), con al menos una fila de datos")
    ruta = Path(carpeta) / "tabla.csv"
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows([[("" if c is None else str(c)) for c in fila] for fila in tabla])
    return ruta


def argv_de(spec, video=None, salida=None, extra=(), carpeta=None, base=None):
    """Convierte un spec en (tipo, argv) para la receta. Lanza SpecError con un mensaje que ayuda a corregir."""
    if not isinstance(spec, dict):
        raise SpecError("el archivo debe ser un objeto JSON {...}")
    tipo = normalizar_tipo(spec.get("tipo"))
    ops = opciones_de(tipo)
    plano = _llano(spec)
    argv = []
    fuentes = [k for k in ("tabla", "csv", "datos") if spec.get(k) or plano.get(k)]
    if not fuentes:
        raise SpecError(f"faltan los datos: usa 'tabla', 'csv' o 'datos'. Formato para {tipo}: {ficha(tipo)['datos']}")
    if spec.get("tabla"):
        argv += ["--csv", str(tabla_a_csv(spec["tabla"], carpeta or tempfile.mkdtemp(prefix="spec_")))]
        plano.pop("csv", None)
        plano.pop("datos", None)
    if plano.get("csv") and base and not Path(plano["csv"]).exists() and (Path(base) / plano["csv"]).exists():
        plano["csv"] = str(Path(base) / plano["csv"])  # rutas relativas al archivo .json
    if plano.get("csv") and not Path(str(plano["csv"])).exists():
        raise SpecError(f"no encuentro el CSV {plano['csv']!r}")
    desconocidas = [k for k in plano if k not in ops]
    if desconocidas:
        propias = [k for k, o in ops.items() if o["propia"]]
        raise SpecError(f"opciones que {tipo} no tiene: {desconocidas}. Las suyas: {propias}; "
                        f"las comunes: titulo, subtitulo, eje_x, eje_y, prefijo, sufijo, notas, tema, zoom, fondo, "
                        f"sonidos... (mira --catalogo)")
    for k, v in plano.items():
        op = ops[k]
        v = _valor(k, op, v)
        if op["tipo"] == "bool":
            if v:
                argv.append(op["bandera"])
        elif v is not None:
            argv += [op["bandera"], str(v)]
    video = video or spec.get("video") or spec.get("entrada")
    salida = salida or spec.get("salida")
    if video:
        argv.insert(0, str(video))
    if salida:
        argv += ["-o", str(salida)]
    return tipo, argv + list(extra)


_DATOS = json.loads((Path(__file__).parent / "graficos_opciones.json").read_text("utf-8"))


def opciones_de(tipo):
    return _DATOS[tipo]["opciones"]


def ficha(tipo):
    return _DATOS[tipo]["ficha"]
