"""El registro de fotos reales: de dónde salió cada una, con qué licencia y su huella visual. El archivo no va a Git."""
import os
import re
from datetime import date
from pathlib import Path
from urllib.parse import quote

from .comun import PAQUETE, ErrorEmpaque, escribir_json, leer_json

REGISTRO = PAQUETE / "recursos.json"
LICENCIAS = ("Unsplash License", "Pexels License", "CC0", "Dominio público", "CC BY", "CC BY-SA", "Propia de JC")
OBLIGATORIOS = ("autor", "licencia", "pagina", "firma")
PARECIDA = 20  # bits de 256 que pueden cambiar entre dos descargas de la misma foto


def carpeta():
    """Por defecto, tmp/empaque/fotos; se cambia con EMPAQUE_FOTOS."""
    return Path(os.environ.get("EMPAQUE_FOTOS") or PAQUETE.parents[2] / "tmp/empaque/fotos")


def registro():
    return {r["id"]: r for r in leer_json(REGISTRO)["recursos"]}


def firma(im):
    """Huella visual de 256 bits: cambia poco si la misma foto se vuelve a bajar con otra compresión u otro tamaño."""
    from PIL import Image
    g = im.convert("L").resize((17, 16), Image.Resampling.LANCZOS)
    bits = "".join("1" if g.getpixel((x, y)) > g.getpixel((x + 1, y)) else "0" for y in range(16) for x in range(16))
    return f"{int(bits, 2):064x}"


def _distancia(a, b):
    return bin(int(a, 16) ^ int(b, 16)).count("1")


def problemas(r):
    """Por qué una foto no se puede usar todavía."""
    e = [f"falta {c}" for c in OBLIGATORIOS if not r.get(c)]
    if r.get("licencia") and r["licencia"] not in LICENCIAS:
        e.append(f"licencia sin revisar: {r['licencia']}")
    return e


def abrir(ident):
    from PIL import Image
    r = registro().get(ident)
    if not r:
        raise ErrorEmpaque(f"la foto «{ident}» no está en recursos.json: regístrala con `fotos registrar`")
    if problemas(r):
        raise ErrorEmpaque(f"la foto «{ident}» no se puede usar: {', '.join(problemas(r))}")
    ruta = carpeta() / r["archivo"]
    if not ruta.is_file():
        raise ErrorEmpaque(f"falta {r['archivo']} en {carpeta().name}/: corre `fotos bajar` o guárdala desde {r['pagina']}")
    im = Image.open(ruta).convert("RGB")
    if _distancia(firma(im), r["firma"]) > PARECIDA:
        raise ErrorEmpaque(f"{r['archivo']} no es la foto registrada")
    return im if im.size == tuple(r["medida"]) else im.resize(r["medida"], Image.Resampling.LANCZOS)  # las fichas usan los píxeles de esa medida


def registrar(ident, archivo, autor, licencia, pagina, imagen="", cuidado="", borde=False):
    """Copia la foto a la carpeta de trabajo (máximo 1920 px de ancho) y anota su origen."""
    from PIL import Image, ImageChops, ImageOps
    if not re.fullmatch(r"[a-z0-9-]+", ident):
        raise ErrorEmpaque("el id lleva solo minúsculas, números y guiones")
    datos, ruta = leer_json(REGISTRO), carpeta() / f"{ident}.jpg"
    if ident in registro():
        raise ErrorEmpaque(f"ya hay una foto «{ident}»")
    im = ImageOps.exif_transpose(Image.open(archivo)).convert("RGB")
    if borde:  # captura de un visor: quita el marco casi negro
        caja = ImageChops.subtract(im, Image.new("RGB", im.size, (26, 26, 26))).getbbox()
        im = im.crop(caja) if caja else im
    if im.width < 1200:
        raise ErrorEmpaque(f"mide {im.width} px de ancho; hacen falta 1200 para que no se vea borrosa")
    im.thumbnail((1920, 1920))
    fila = {"id": ident, "archivo": ruta.name, "autor": autor, "licencia": licencia, "pagina": pagina, "imagen": imagen,
            "obtenida": date.today().isoformat(), "firma": firma(im), "medida": list(im.size), "cuidado": cuidado}
    if problemas(fila):
        raise ErrorEmpaque(", ".join(problemas(fila)))
    ruta.parent.mkdir(parents=True, exist_ok=True)
    im.save(ruta, quality=95)
    datos["recursos"].append(fila)
    escribir_json(REGISTRO, datos)
    return ruta, im.size


def bajar(abrir_url=None):
    """Vuelve a bajar las que falten desde la dirección anotada. Devuelve {id: "ok" o el motivo}. Es el único paso que usa red."""
    from urllib.request import Request, urlopen
    abrir_url = abrir_url or (lambda url: urlopen(Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=60))
    salida = {}
    for ident, r in registro().items():
        ruta = carpeta() / r["archivo"]
        if ruta.is_file() or problemas(r):
            continue
        if not r.get("imagen"):
            salida[ident] = f"guárdala a mano desde {r['pagina']}"
            continue
        ruta.parent.mkdir(parents=True, exist_ok=True)
        try:
            with abrir_url(r["imagen"] + (f"?{r['parametros']}" if r.get("parametros") else "")) as respuesta:
                ruta.write_bytes(respuesta.read())
            abrir(ident)
            salida[ident] = "ok"
        except (OSError, ErrorEmpaque) as error:
            ruta.unlink(missing_ok=True)
            salida[ident] = str(error)
    return salida


def usadas(ficha):
    """Las fotos que lleva una pieza, para anotar su crédito."""
    if not ficha.get("foto"):
        return []
    r = registro()
    return [{k: r[i][k] for k in ("id", "autor", "licencia", "pagina")} for i in dict.fromkeys([ficha["foto"], *(x["foto"] for x in ficha.get("insertar", []))])]


def buscar(tema):
    """Dónde buscar. No descarga nada: la licencia se lee en la página de cada foto."""
    q = quote(tema)
    return [f"https://unsplash.com/s/photos/{quote(tema.replace(' ', '-'))}?license=free&orientation=landscape",
            f"https://www.pexels.com/search/{q}/?orientation=landscape",
            f"https://commons.wikimedia.org/w/index.php?search={q}&title=Special:MediaSearch&type=image",
            f"https://images.nasa.gov/search?q={q}&media=image"]
