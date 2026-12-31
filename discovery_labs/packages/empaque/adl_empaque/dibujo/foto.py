"""Estilo F: foto real con luz de cine. Toma fotos con licencia registrada, las recorta, las oscurece y les pone un foco.

Las coordenadas de recorte, sombras, insertos y zonas difuminadas son píxeles de la foto original. Las de luz, haz y anillo
son del lienzo de 1280×720. Nada sale de una foto que no esté en recursos.json con autor, licencia, página y huella.
"""
import base64
import io

from ..comun import ErrorEmpaque
from ..fotos import abrir

W, H = 1280, 720


def _perspectiva(origen, destino):
    """Coeficientes de PIL para llevar el rectángulo `origen` al cuadrilátero `destino`."""
    import numpy as np
    a = []
    for (x, y), (u, v) in zip(destino, origen):
        a += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]
    b = np.array([c for p in origen for c in p], float)
    return np.linalg.solve(np.array(a, float), b)


def _oleo(im):
    """Acerca una foto a una pintura: manchas en vez de detalle. No imita a ningún pintor."""
    from PIL import ImageEnhance, ImageFilter
    im = im.filter(ImageFilter.ModeFilter(9)).filter(ImageFilter.MedianFilter(5))
    return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.35)).enhance(1.08)


def _insertar(base, i):
    from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter
    im = abrir(i["foto"])
    x, y, w, h = i.get("recorte", (0, 0, *im.size))
    im = im.crop((x, y, x + w, y + h)).resize((720, round(720 * h / w)))
    efecto = i.get("efecto", "oleo")
    im = _oleo(im)
    if efecto == "tele":
        rayas = Image.new("L", (1, im.height), 255)
        rayas.putdata([255 if y % 6 < 4 else 205 for y in range(im.height)])
        im = Image.composite(im, Image.blend(im, Image.new("RGB", im.size, "#0a1530"), .5), rayas.resize(im.size))
        im = Image.blend(im, Image.new("RGB", im.size, "#7db4ff"), .14)
    im = ImageEnhance.Brightness(im).enhance(i.get("brillo", 1))
    ancho, alto = im.size
    mascara = Image.new("L", im.size, 255)
    if efecto == "tele":  # pantalla de bulbo: esquinas muy redondas y bordes que se apagan
        mascara = Image.new("L", im.size, 0)
        ImageDraw.Draw(mascara).rounded_rectangle((3, 3, ancho - 3, alto - 3), radius=int(alto * .27), fill=255)
        mascara = mascara.filter(ImageFilter.GaussianBlur(5))
    coef = _perspectiva([(0, 0), (ancho, 0), (ancho, alto), (0, alto)], i["cuadro"])
    puesta = im.transform(base.size, Image.Transform.PERSPECTIVE, coef, Image.Resampling.BICUBIC)
    m = mascara.transform(base.size, Image.Transform.PERSPECTIVE, coef, Image.Resampling.BICUBIC)
    forma = Image.new("L", base.size, 0)
    ImageDraw.Draw(forma).polygon([tuple(p) for p in i["cuadro"]], fill=255)
    m = ImageChops.multiply(m, forma.filter(ImageFilter.GaussianBlur(.8)))
    base.paste(puesta, (0, 0), m)


def _clonar(base, c):
    """Tapa una zona con otra igual de grande de la misma foto: [x, y, ancho, alto, desde_x, desde_y]."""
    from PIL import Image, ImageDraw, ImageFilter
    x, y, w, h, dx, dy = c
    parche, m = Image.new("RGB", base.size), Image.new("L", base.size, 0)
    parche.paste(base.crop((dx - 12, dy - 12, dx + w + 12, dy + h + 12)), (x - 12, y - 12))
    ImageDraw.Draw(m).rectangle((x, y, x + w, y + h), fill=255)
    base.paste(parche, (0, 0), m.filter(ImageFilter.GaussianBlur(4)))


def _letrero(base, r):
    """Vuelve a escribir un letrero de la foto en español, con el tono de su propio papel."""
    from PIL import Image, ImageDraw, ImageFilter, ImageFont

    from .letra import FUENTE
    ancho, alto = r.get("tamano", (640, 260))
    esquinas = Image.new("RGB", (2, 2))
    for i, (x, y) in enumerate((r["cuadro"][0], r["cuadro"][1], r["cuadro"][3], r["cuadro"][2])):
        zona = base.crop((int(x) - 5, int(y) - 5, int(x) + 6, int(y) + 6)).resize((1, 1), Image.Resampling.BOX)
        esquinas.putpixel((i % 2, i // 2), zona.getpixel((0, 0)))
    papel = esquinas.resize((ancho, alto), Image.Resampling.BILINEAR)
    tam = 200
    while ImageFont.truetype(str(FUENTE), tam).getlength(r["texto"]) > ancho * .9:
        tam -= 4
    ImageDraw.Draw(papel).text((ancho / 2, alto / 2), r["texto"], font=ImageFont.truetype(str(FUENTE), tam), fill=r.get("tinta", "#2a201c"), anchor="mm")
    coef = _perspectiva([(0, 0), (ancho, 0), (ancho, alto), (0, alto)], r["cuadro"])
    m = Image.new("L", base.size, 0)
    cx, cy = (sum(p[i] for p in r["cuadro"]) / 4 for i in (0, 1))
    ImageDraw.Draw(m).polygon([(x + (6 if x < cx else -6), y + (6 if y < cy else -6)) for x, y in r["cuadro"]], fill=255)
    base.paste(papel.filter(ImageFilter.GaussianBlur(1.2)).transform(base.size, Image.Transform.PERSPECTIVE, coef, Image.Resampling.BICUBIC), (0, 0), m.filter(ImageFilter.GaussianBlur(2)))


def fondo(ficha):
    """La foto ya recortada, limpia e iluminada, a 1280×720."""
    from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter
    base = abrir(ficha["foto"])
    for i in ficha.get("insertar", []):
        _insertar(base, i)
    for c in ficha.get("clonar", []):
        _clonar(base, c)
    for r in ficha.get("letreros", []):
        _letrero(base, r)
    for x, y, w, h in ficha.get("difuminar", []):  # marcas y letreros ajenos: no se leen
        zona = Image.new("L", base.size, 0)
        ImageDraw.Draw(zona).rectangle((x, y, x + w, y + h), fill=255)
        base.paste(base.filter(ImageFilter.GaussianBlur(ficha.get("difuso", 13))), (0, 0), zona.filter(ImageFilter.GaussianBlur(4)))
    for s in ficha.get("sombras", []):
        zona = Image.new("L", base.size, 0)
        ImageDraw.Draw(zona).polygon([tuple(p) for p in s["poligono"]], fill=int(255 * s.get("fuerza", .9)))
        base.paste(Image.new("RGB", base.size, s.get("color", "#05070d")), (0, 0), zona.filter(ImageFilter.GaussianBlur(s.get("difuso", 24))))
    x, y, w = ficha["recorte"]
    h = w * 9 / 16
    if x < 0 or y < 0 or x + w > base.width + 1 or y + h > base.height + 1:
        raise ErrorEmpaque(f"el recorte se sale de la foto {ficha['foto']} ({base.width}×{base.height})")
    im = base.resize((W, H), Image.Resampling.LANCZOS, box=(x, y, min(x + w, base.width), min(y + h, base.height)))
    if ficha.get("espejo"):
        im = im.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    im = ImageEnhance.Color(im).enhance(ficha.get("saturacion", .92))
    im = ImageEnhance.Contrast(im).enhance(ficha.get("contraste", 1.12))
    luz = ficha.get("luz", {})
    cx, cy, rx, ry = (luz.get(k, d) for k, d in (("x", 800), ("y", 340), ("rx", 430), ("ry", 330)))
    foco = Image.new("L", (W, H), 0)
    ImageDraw.Draw(foco).ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=255)
    foco = foco.filter(ImageFilter.GaussianBlur(luz.get("difuso", 120)))
    dentro, fuera = ImageEnhance.Brightness(im).enhance(luz.get("dentro", 1.18)), ImageEnhance.Brightness(im).enhance(luz.get("fuera", .3))
    im = Image.composite(dentro, fuera, foco)
    tono = ficha.get("tono", {})
    frio, calido, f = tono.get("sombras", "#0b1c3d"), tono.get("luces", "#ffcf8a"), tono.get("fuerza", .22)
    gris = im.convert("L")
    tinte = Image.composite(Image.new("RGB", im.size, calido), Image.new("RGB", im.size, frio), gris)
    im = Image.blend(im, ImageChops.overlay(im, tinte), min(1, f * 2.2))
    return im


def foto(ficha):
    """Cuerpo SVG con la foto incrustada, el texto en trazos y, si se piden, haz de luz, polvo y un anillo que señala."""
    import random

    from .estilos import _grano, _texto
    im, b = fondo(ficha), io.BytesIO()
    im.save(b, "JPEG", quality=93)
    datos = base64.b64encode(b.getvalue()).decode("ascii")
    acento = ficha.get("color_acento", "#fdaa3e")
    texto, cajas, _ = _texto(ficha, ficha.get("caja_texto", (64, 380, 600, 280)), ("#ffffff", acento), tope=210, sombra=(0, 6, "#000000"), alinea=ficha.get("alinea", "izq"))
    x0, y0 = min(c["x"] for c in cajas), min(c["y"] for c in cajas)
    x1, y1 = max(c["x"] + c["ancho"] for c in cajas), max(c["y"] + c["alto"] for c in cajas)
    tx, ty = (x0 + x1) / 2, (y0 + y1) / 2
    velo = (f'<radialGradient id="velo" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="1" gradientTransform="translate({tx:.0f} {ty:.0f}) scale({(x1 - x0) * .92:.0f} {(y1 - y0) * 1.25 + 60:.0f})">'
            f'<stop offset="0" stop-color="#03050b" stop-opacity="{ficha.get("velo", .72)}"/><stop offset=".55" stop-color="#03050b" stop-opacity="{ficha.get("velo", .72) * .72:.2f}"/><stop offset="1" stop-color="#03050b" stop-opacity="0"/></radialGradient>')
    extra = ""
    if ficha.get("haz"):
        hx, ancho = ficha["haz"].get("x", 800), ficha["haz"].get("ancho", 330)
        extra += f'<path d="M{hx - 40} -40H{hx + 40}L{hx + ancho} 700H{hx - ancho}Z" fill="url(#cono)" filter="url(#b24)" opacity="{ficha["haz"].get("fuerza", .55)}"/>'
        azar = random.Random(11)
        extra += "".join(f'<circle cx="{hx + azar.gauss(0, ancho * .5):.0f}" cy="{azar.randint(40, 640)}" r="{azar.choice((1.5, 2, 3, 4.5))}" fill="#fff1d6" opacity="{azar.uniform(.12, .6):.2f}"/>' for _ in range(60))
    if ficha.get("anillo"):
        ax, ay, rx, ry = (*ficha["anillo"], ficha["anillo"][-1])[:4]
        extra += (f'<ellipse cx="{ax}" cy="{ay}" rx="{rx * 1.9:.0f}" ry="{ry * 1.9:.0f}" fill="url(#brillo)" opacity="{ficha.get("resplandor", 1)}"/>'
                  f'<ellipse cx="{ax}" cy="{ay}" rx="{rx}" ry="{ry}" fill="none" stroke="{acento}" stroke-width="12"/>')
    return (f'<defs>{_grano("grano", 1.0)}{velo}<linearGradient id="cono" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff0cf" stop-opacity=".8"/><stop offset="1" stop-color="#fff0cf" stop-opacity="0"/></linearGradient>'
            f'<radialGradient id="brillo"><stop offset="0" stop-color="{acento}" stop-opacity=".6"/><stop offset="1" stop-color="{acento}" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="bordes" cx=".5" cy=".5" r=".75"><stop offset=".5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".8"/></radialGradient>'
            f'<filter id="b24" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="24"/></filter></defs>'
            f'<image id="foto" width="{W}" height="{H}" href="data:image/jpeg;base64,{datos}"/>{extra}'
            f'<rect width="{W}" height="{H}" fill="url(#velo)"/><rect width="{W}" height="{H}" fill="url(#bordes)"/><rect width="{W}" height="{H}" filter="url(#grano)" opacity=".13"/>{texto}'), cajas
