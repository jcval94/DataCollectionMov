"""Rutas, huellas y lectura del guion con el mismo programa que usa la skill `guion`."""
import hashlib
import importlib.util
import json
import re
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PAQUETE = AQUI.parent
RAIZ = PAQUETE.parents[2]
P07 = RAIZ / "discovery_labs/shared/methodology/story/index.cjs"
OFICIO = PAQUETE.parent / "guion/skill/references/oficio.md"

_ficha = importlib.util.spec_from_file_location("guion_empaque", PAQUETE.parent / "guion/skill/scripts/guion.py")
guion = importlib.util.module_from_spec(_ficha)
sys.modules[_ficha.name] = guion
_ficha.loader.exec_module(guion)

VACIAS = set("a al algo ante como con cual cuando de del desde donde e el ella en era es esa ese eso esta este esto fue ha "
             "hay la las le les lo los mas me mi muy no nos o para pero por porque que quien se si sin sobre son su sus te "
             "ti tu tus un una uno y ya".split())


class ErrorEmpaque(ValueError):
    """Algo que detiene el proceso y se explica a la persona."""


def huella(datos):
    return hashlib.sha256(datos if isinstance(datos, bytes) else datos.encode("utf-8")).hexdigest()


def canonico(objeto):
    return json.dumps(objeto, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def leer_json(ruta):
    try:
        return json.loads(Path(ruta).read_text("utf-8"))
    except json.JSONDecodeError as error:
        raise ErrorEmpaque(f"{Path(ruta).name} no es JSON válido: línea {error.lineno}, {error.msg}") from error


def escribir_json(ruta, objeto):
    Path(ruta).write_text(json.dumps(objeto, ensure_ascii=False, indent=1) + "\n", "utf-8")


def plano(texto):
    return guion._plano(texto)


def aplanar(texto):
    """Para comparar citas: sin acentos, sin comillas tipográficas, espacios sencillos."""
    texto = plano(texto).translate(str.maketrans({"“": '"', "”": '"', "«": '"', "»": '"', "’": "'", "‘": "'"}))
    return re.sub(r"\s+", " ", texto).strip()


def palabras(texto):
    return guion._palabras(texto)


def raices(texto):
    """Raíces cortas de las palabras con contenido: «chimenea» y «chimeneas» cuentan como la misma."""
    return {w[:5] for w in map(plano, palabras(texto)) if w not in VACIAS and len(w) > 1}


def parecido(a, b):
    a, b = raices(a), raices(b)
    return len(a & b) / len(a | b) if a | b else 0.0


def bloques_narrados(texto):
    """Markdown editorial con introducción, bloques numerados y créditos.
    Conserva literalmente la locución y sus IDs; las acotaciones no se narran.
    No presupone la duración de los cortes visuales.
    """
    grupos = []
    for linea in texto.splitlines():
        linea = linea.strip()
        if linea == "## Introducción":
            grupos.append(("INTRO", []))
        elif linea == "## Créditos":
            grupos.append(("CREDITOS", []))
        elif re.fullmatch(r"\*\*\d+\*\*", linea):
            grupos.append((f"B{int(linea[2:-2]):02d}", []))
        elif linea.startswith("#") or re.fullmatch(r"\*[^*]+\*", linea):
            continue
        elif grupos:
            grupos[-1][1].append(linea)
    ids = [i for i, _ in grupos]
    esperados = ["INTRO", *[f"B{i:02d}" for i in range(1, len(ids)-1)], "CREDITOS"]
    if len(ids) < 3 or ids != esperados:
        raise ErrorEmpaque("marcadores de bloques narrados incompletos o fuera de orden")
    escenas = []
    for i, lineas in grupos:
        intencion = "apertura" if i == "INTRO" else "cierre" if i == "CREDITOS" else "explicacion"
        escenas.append((intencion, i, [("id", i)], "\n".join(lineas).strip(), None))
    return guion._md({"episodio": "bloques-narrados", "revision": 1, "idioma": "es-MX", "formato": "video"}, escenas, {})


def leer_guion(ruta, lectura=None):
    """guion.md, o texto suelto (un párrafo por escena, como lo importa la skill guion)."""
    ruta = Path(ruta)
    texto = ruta.read_text("utf-8")
    if lectura not in (None, "bloques_narrados"):
        raise ErrorEmpaque(f"lectura desconocida: {lectura}")
    if not lectura and ruta.suffix == ".md" and re.search(r"(?m)^## \[", texto):
        return guion.leer(ruta)
    with tempfile.TemporaryDirectory() as d:
        copia = Path(d) / "guion.md"
        copia.write_text(bloques_narrados(texto) if lectura else guion.importar_texto(texto, "suelto", "video"), "utf-8")
        return guion.leer(copia)


def segundo_de(g, cita):
    """Segundo estimado en que se dice la cita, o None si no está en la locución."""
    buscada, vel = aplanar(cita), guion.velocidad(g)
    if not buscada:
        return None
    for escena, _, inicio, _ in guion.tiempos(g, vel):
        dicho = aplanar(escena.texto)
        if buscada in dicho:
            return round(inicio + len(palabras(dicho[:dicho.index(buscada)])) / vel, 1)
    return None


def duracion(g):
    return guion.relojes(g, guion.velocidad(g))["total_s"]


def locucion(g):
    return "\n\n".join(e.texto for e in g.escenas if e.texto.strip())
