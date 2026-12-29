"""Pasa el SVG a imagen y mide lo que se puede medir: tamaño y contraste del texto, zonas libres, color y parecido.

Que una pieza pase no quiere decir que sea buena: eso lo dicen los lectores y JC.
"""
import colorsys
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

DURACION = (1090, 610)  # de aquí a la esquina va el tiempo del video en YouTube
MARGEN = (52, 32)
MAYUSCULA_MIN = 69      # ≈9 px en una lista de 168 px
PROHIBIDO = re.compile(r"<(script|foreignObject|text|iframe|use)\b|<image\b(?! id=\"foto\" width=\"1280\" height=\"720\" href=\"data:image/jpeg;base64,)|https?://(?!www\.w3\.org)|\bon\w+=|@import|url\((?!#)", re.I)


def conversor():
    for nombre in ("rsvg-convert", "inkscape", "google-chrome", "chromium", "chromium-browser"):
        if shutil.which(nombre):
            return nombre
    return None


def a_png(svg, png, ancho=1280):
    """Convierte con lo que haya en el equipo. Devuelve False si no hay nada."""
    cual, alto = conversor(), round(ancho * 9 / 16)
    if cual == "rsvg-convert":
        subprocess.run([cual, "-w", str(ancho), "-h", str(alto), "-o", str(png), str(svg)], check=True, capture_output=True)
    elif cual == "inkscape":
        subprocess.run([cual, str(svg), "--export-type=png", f"--export-filename={png}", f"--export-width={ancho}",
                        f"--export-height={alto}"], check=True, capture_output=True, timeout=90)
    elif cual:
        with tempfile.TemporaryDirectory() as d:
            hoja = Path(d) / "x.html"
            hoja.write_text(f'<style>*{{margin:0}}svg{{display:block;width:{ancho}px;height:{alto}px}}</style>{Path(svg).read_text("utf-8")}', "utf-8")
            subprocess.run([cual, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", f"--window-size={ancho},{alto}",
                            f"--user-data-dir={d}/perfil", f"--screenshot={png}", hoja.as_uri()], check=True, capture_output=True, timeout=90)
    else:
        return False
    return True


def _rgb(color):
    color = color.lstrip("#")
    color = "".join(c * 2 for c in color) if len(color) == 3 else color
    return tuple(int(color[i:i + 2], 16) for i in (0, 2, 4))


def _luz(rgb):
    v = [c / 255 / 12.92 if c / 255 <= .03928 else ((c / 255 + .055) / 1.055) ** 2.4 for c in rgb]
    return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]


def contraste(a, b):
    a, b = sorted((_luz(a), _luz(b)), reverse=True)
    return (a + .05) / (b + .05)


def verdes(svg):
    """Colores verdes que se notan. El negro de la marca (#050d0a) no cuenta."""
    malos = set()
    for c in set(re.findall(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b", svg)):
        h, l, s = colorsys.rgb_to_hls(*(x / 255 for x in _rgb(c)))
        if 78 <= h * 360 <= 168 and s > .18 and .12 < l < .95:
            malos.add(c)
    return sorted(malos)


def revisar_svg(svg, cajas):
    errores, avisos = [], []
    m = PROHIBIDO.search(svg)
    if m:
        errores.append(f"el SVG trae «{m[0]}»: solo trazos propios, sin archivos ni enlaces de fuera")
    v = verdes(svg)
    if v:
        errores.append(f"la marca no usa verde: {', '.join(v)}")
    for c in cajas:
        x1, y1 = c["x"] + c["ancho"], c["y"] + c["alto"]
        if c["x"] < MARGEN[0] or c["y"] < MARGEN[1] or x1 > 1280 - MARGEN[0] or y1 > 720 - MARGEN[1]:
            errores.append(f"«{c['linea']}» se sale del margen")
        if x1 > DURACION[0] and y1 > DURACION[1]:
            errores.append(f"«{c['linea']}» queda debajo de la duración del video")
        if c["mayuscula"] < MAYUSCULA_MIN:
            errores.append(f"«{c['linea']}» no se lee a 168 px: la mayúscula mide {c['mayuscula']:.0f} y hacen falta {MAYUSCULA_MIN}")
    return errores, avisos


def revisar_imagen(sin_texto, cajas):
    """Contraste de cada línea contra lo que de verdad tiene detrás."""
    from PIL import Image
    im, errores, avisos, peor = Image.open(sin_texto).convert("RGB"), [], [], 99
    k = im.width / 1280
    for c in cajas:
        zona = im.crop([int(k * v) for v in (c["x"], c["y"], c["x"] + c["ancho"], c["y"] + c["alto"])]).resize((48, 16))
        valores = sorted(contraste(_rgb(c["color"]), zona.getpixel((x, y))) for x in range(48) for y in range(16))
        bajo = valores[len(valores) // 10]
        peor = min(peor, bajo)
        if bajo < 3:
            errores.append(f"«{c['linea']}» se pierde contra el fondo: contraste {bajo:.1f}, mínimo 3")
        elif bajo < 4.5:
            avisos.append(f"«{c['linea']}» tiene contraste {bajo:.1f}; mejor 4.5")
    return errores, avisos, round(peor, 1)


def _firma(ruta):
    from PIL import Image
    im = Image.open(ruta).convert("L").resize((32, 18))
    v = [im.getpixel((x, y)) for y in range(18) for x in range(32)]
    media = sum(v) / len(v)
    return [x - media for x in v]


def parecido(a, b):
    """Correlación de luces y sombras (valor absoluto): 1 es la misma composición aunque cambie el color."""
    a, b = _firma(a), _firma(b)
    norma = (sum(x * x for x in a) * sum(y * y for y in b)) ** .5
    return abs(sum(x * y for x, y in zip(a, b)) / norma) if norma else 1.0
