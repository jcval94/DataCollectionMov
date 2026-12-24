"""Trae el planificador de montaje desde un clon de harness-video. Repetible: mismo origen, mismos archivos.

    python discovery_labs/packages/montaje/traer.py ../harness-video --revisar     # ¿coincide lo versionado?
    python discovery_labs/packages/montaje/traer.py ../harness-video --escribir    # genera la primera copia

Se usó una vez para la migración C3. Desde entonces la fuente es este paquete: `--revisar` sirve para comprobar de
dónde salió, no para sobrescribir mejoras. Lee de Git la revisión fijada; no ejecuta nada del origen salvo para leer
la lista de opciones de los gráficos.
"""

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

REVISION = "24a2b28"
ORIGEN = "recetas-edicion/recetas/"
AQUI = Path(__file__).resolve().parent
DESTINO = AQUI / "montaje"
MODULOS = ["alinear", "armar", "biblioteca", "_biblioteca", "contrato_t13", "intencion", "plan", "_reglas", "vincular"]
ORDENES = "alinear|armar|biblioteca|contrato_t13|intencion|plan|vincular"

BASE = '''"""Lo que el planificador usaba del editor: argumentos, palabras y gancho. Sin video, sin red, sin instalar nada."""

import argparse
import json
import math
import subprocess
from pathlib import Path
from types import SimpleNamespace


def A(*nombres, **opciones):
    return nombres, opciones


def cli(doc, *args_spec, argv=None):
    p = argparse.ArgumentParser(description=(doc or "").strip().split("\\n\\n")[0], epilog=doc,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    for nombres, opciones in args_spec:
        p.add_argument(*((nombres,) if isinstance(nombres, str) else nombres), **opciones)
    return p.parse_args(argv)


def registrar_salida(ruta):
    """En el editor avisa a Resolve. Aquí no hay editor."""
    return ruta


def correr(main):
    main()


def info(ruta):
    """Solo la duración, con ffprobe si está instalado. Medir medios es trabajo del editor."""
    r = subprocess.run(["ffprobe", "-v", "error", "-show_format", "-of", "json", str(ruta)],
                       capture_output=True, text=True, check=True)
    return SimpleNamespace(duracion=float(json.loads(r.stdout)["format"].get("duration", 0)))


'''


def leer(clon, ruta):
    return subprocess.check_output(["git", "-C", str(clon), "show", f"{REVISION}:{ruta}"]).decode("utf-8").replace("\r\n", "\n")


def funcion(texto, nombre):
    return re.search(rf"^def {nombre}\(.*?(?=^\S|\Z)", texto, re.S | re.M).group(0).rstrip() + "\n"


def cambia(texto, viejo, nuevo):
    if texto.count(viejo) != 1:
        raise ValueError(f"El origen cambió: {viejo[:70]!r} aparece {texto.count(viejo)} veces")
    return texto.replace(viejo, nuevo)


def adaptar(nombre, t):
    t = t.replace("from recetas._comun import", "from montaje._base import")
    t = t.replace("from recetas.cortes.cold_open import", "from montaje._base import")
    t = t.replace("from recetas.combinaciones import", "from montaje import")
    t = t.replace("from recetas.graficos import spec as S", "from montaje import _graficos as S")
    t = re.sub(rf"recetas\.combinaciones\.(?=(?:{ORDENES})\b)", "montaje.", t)
    t = t.replace("recetas/combinaciones/ejemplos/", "montaje/ejemplos/")
    if nombre == "contrato_t13":  # el contrato ya vive en este repositorio: se usa ese, no otra copia
        t = cambia(t, 'AQUI = Path(__file__).resolve().parent / "contrato_v1"',
                   'AQUI = Path(__file__).resolve().parents[3] / "shared" / "video_contract"')
        t = cambia(t, "if _sha(AQUI / nombre) != esperado:",
                   'if hashlib.sha256((AQUI / nombre).read_bytes().replace(b"\\r\\n", b"\\n")).hexdigest() != esperado:')
        t = cambia(t, "    from recetas.combinaciones.contrato_v1 import validate\n    return validate\n",
                   '    import importlib.util\n    ficha = importlib.util.spec_from_file_location("contrato_video_v1", AQUI / "validate.py")\n'
                   "    validate = importlib.util.module_from_spec(ficha)\n    ficha.loader.exec_module(validate)\n    return validate\n")
    return t


def graficos(clon):
    """La validación de gráficos del editor, con sus opciones en un archivo en vez de abrir cada receta."""
    t = leer(clon, ORIGEN + "graficos/spec.py")
    hasta = t.index("# ayudas que faltan")
    trozos = [t[t.index("TIPOS = ["):hasta].rstrip() + "\n\n\nclass SpecError(ValueError):\n    pass\n"]
    trozos += [funcion(t, n) for n in ("normalizar_tipo", "_llano", "_valor", "tabla_a_csv", "argv_de")]
    return ('"""Revisa un gráfico pedido en el guion sin dibujarlo. Las opciones salen de graficos_opciones.json."""\n\n'
            "import csv\nimport json\nimport tempfile\nfrom pathlib import Path\n\n"
            + "\n\n".join(trozos) + '\n\n_DATOS = json.loads((Path(__file__).parent / "graficos_opciones.json").read_text("utf-8"))\n\n\n'
            'def opciones_de(tipo):\n    return _DATOS[tipo]["opciones"]\n\n\ndef ficha(tipo):\n    return _DATOS[tipo]["ficha"]\n')


def opciones(clon):
    programa = ("import json,sys; sys.path.insert(0,'recetas-edicion'); from recetas.graficos import spec as S;"
                "print(json.dumps({t:{'ficha':S.ficha(t),'opciones':S.opciones_de(t)} for t in S.TIPOS},ensure_ascii=False,indent=1,sort_keys=True))")
    return subprocess.check_output([sys.executable, "-X", "utf8", "-c", programa], cwd=clon).decode("utf-8")


def generar(clon):
    comun, frio = leer(clon, ORIGEN + "_comun.py"), leer(clon, ORIGEN + "cortes/cold_open.py")
    out = {"__init__.py": '"""Planificador de montaje de AI Discovery Labs. Decide y revisa; no edita video."""\n',
           "_base.py": BASE + "\n\n".join([funcion(comun, "cargar_palabras"), funcion(frio, "validar_gancho"), funcion(frio, "desplazar")]),
           "_graficos.py": graficos(clon), "graficos_opciones.json": opciones(clon)}
    for m in MODULOS:
        out[m + ".py"] = adaptar(m, leer(clon, f"{ORIGEN}combinaciones/{m}.py"))
    out["preferencias.json"] = leer(clon, ORIGEN + "combinaciones/preferencias.json")
    datos = {k: v.encode("utf-8") for k, v in out.items()}
    rutas = subprocess.check_output(["git", "-C", str(clon), "ls-tree", "-rz", "--name-only", REVISION, ORIGEN + "combinaciones/ejemplos/"])
    for ruta in filter(None, rutas.decode().split("\0")):
        datos["ejemplos/" + ruta.split("/ejemplos/")[1]] = subprocess.check_output(["git", "-C", str(clon), "show", f"{REVISION}:{ruta}"])
    return datos


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("clon", type=Path)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--revisar", action="store_true")
    g.add_argument("--escribir", action="store_true")
    a = p.parse_args()
    datos = generar(a.clon)
    if a.escribir:
        if any(DESTINO.glob("*.py")):
            p.error("Ya hay una copia. La fuente es este paquete; no se sobrescribe.")
        for nombre, d in datos.items():
            (DESTINO / nombre).parent.mkdir(parents=True, exist_ok=True)
            (DESTINO / nombre).write_bytes(d)
        print(f"{len(datos)} archivos desde harness-video@{REVISION}")
        return
    distintos = [n for n, d in datos.items() if not (DESTINO / n).is_file()
                 or hashlib.sha256((DESTINO / n).read_bytes().replace(b"\r\n", b"\n")).digest() != hashlib.sha256(d.replace(b"\r\n", b"\n")).digest()]
    print("Igual que el origen" if not distintos else "Cambiaron desde la migración: " + ", ".join(distintos))
    raise SystemExit(1 if distintos else 0)


if __name__ == "__main__":
    main()
