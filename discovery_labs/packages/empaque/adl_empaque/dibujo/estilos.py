"""Los cuatro estilos y la plantilla Señal. Cada uno pone fondo, paleta, luz y acomodo; los dibujos vienen de motivos.py.

Un elemento es {"dibujo", "x", "y", "escala", "gira", "opciones"} en un lienzo de 1280×720. Si la ficha no dice dónde va,
el estilo lo acomoda. `papel` elige otra paleta del mismo estilo para una sola pieza de la composición.
"""
import random

from .letra import bloque, mejor_corte, tamano
from .motivos import CATALOGO

W, H = 1280, 720
TINTA, HUESO = "#15110f", "#fff6e8"


def _pal(base, claro, oscuro, acento, luz, linea=None, grosor=0):
    return dict(base=base, claro=claro, oscuro=oscuro, acento=acento, luz=luz, linea=linea, grosor=grosor)


def _poner(e, paleta, extra=""):
    escala = e.get("escala", 1)
    p = {**paleta, **e.get("colores", {})}
    if p["linea"]:
        p["grosor"] = p["grosor"] / escala
    return (f'<g transform="translate({e["x"]} {e["y"]}) rotate({e.get("gira", 0)}) scale({-escala if e.get("espejo") else escala} {escala})"'
            f'{extra}>{CATALOGO[e["dibujo"]](p, **e.get("opciones", {}))}</g>')


def _acomodar(elementos, lugares):
    """Completa posición y escala con los lugares del estilo."""
    return [{**lugares[min(i, len(lugares) - 1)], **e} for i, e in enumerate(elementos)]


def _texto(ficha, caja, colores, **op):
    """Letra lo más grande posible dentro de la caja (x, y, ancho, alto)."""
    t = ficha.get("texto_en", {})
    x, y, ancho, alto = (t.get(k, v) for k, v in zip(("x", "y", "ancho", "alto"), caja))
    lineas = ficha["texto"]
    if op.pop("libre", False):
        lineas = mejor_corte(lineas, ancho, alto)
    tam = tamano(lineas, ancho, alto, tope=t.get("tope", op.pop("tope", 230)))
    alinea = op.pop("alinea", "izq")
    n = min(ficha.get("acento", len(lineas)), len(lineas))
    cs = [colores[1] if i + 1 == n else colores[0] for i in range(len(lineas))]
    return (*bloque(lineas, x if alinea == "izq" else x + ancho / 2, y, tam, cs, alinea=alinea, **op), tam)


def _grano(ident, fuerza):
    return (f'<filter id="{ident}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="7"/>'
            f'<feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 {fuerza} -{fuerza * .42:.2f}"/></filter>')


# ---------------------------------------------------------------- A. Arte contemporáneo

# campo, claro, tinta, acento y color de la letra
PAPELES_A = {"coral": ("#ff5b3a", HUESO, TINTA, "#ffc93c", TINTA), "azul": ("#2747ff", "#ffe9d6", "#0d1033", "#ff7a59", "#ffe9d6"),
             "rosa": ("#ffb3c7", "#fff6e8", "#3a0f2b", "#e5352b", "#3a0f2b"), "mostaza": ("#f7b52c", "#fff6e8", "#2b1409", "#e5352b", "#2b1409"),
             "lila": ("#b8a4ff", "#fff6e8", "#1d1147", "#ff5b3a", "#1d1147")}


def contemporaneo(ficha):
    """Una sola idea, enorme y recortada, sobre dos planos de color y mucho aire."""
    campo, claro, tinta, acento, letra = PAPELES_A[ficha.get("papel", "coral")]
    es = _acomodar(ficha["elementos"], [dict(x=930, y=372, escala=1.62), dict(x=1130, y=150, escala=.5)])
    cx, cy, r = ficha.get("disco", (930, 360, 400))
    ancho = 560 if letra == tinta else max(300, cx - r - 72)  # letra clara: no se mete en el disco
    texto, cajas, _ = _texto(ficha, (72, 84, ancho, 552), (letra, letra), tope=210)
    pal = _pal(tinta, claro, tinta, acento, claro)
    pal_int = _pal(campo, claro, tinta, acento, "#ffe2b8")
    return (f'<defs>{_grano("grano", 1.1)}<clipPath id="disco"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath></defs>'
            f'<rect width="{W}" height="{H}" fill="{campo}"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="{claro}"/>'
            f'<g clip-path="url(#disco)"><rect x="{cx - r}" y="{cy + r * .52:.0f}" width="{2 * r}" height="{r}" fill="{acento}"/></g>'
            + "".join(_poner(e, pal if e.get("plano") else pal_int) for e in es)
            + f'<rect width="{W}" height="{H}" filter="url(#grano)" opacity=".16"/>' + texto), cajas


# ---------------------------------------------------------------- B. Meme original

PAPELES_B = {"amarillo": ("#ffd43b", "#ff8fb1", "#fff"), "celeste": ("#8fd0ff", "#ffd43b", "#fff"), "rosa": ("#ff9ec0", "#ffd43b", "#fff"),
             "naranja": ("#ff9f43", "#8fd0ff", "#fff")}


def meme(ficha):
    """Trazo grueso a mano, un personaje que reacciona y el texto arriba, como quien manda un chiste por el chat."""
    fondo, cuerpo, blanco = PAPELES_B[ficha.get("papel", "amarillo")]
    es = _acomodar(ficha["elementos"], [dict(x=330, y=500, escala=1.28), dict(x=905, y=480, escala=1.1), dict(x=1130, y=420, escala=.7)])
    pal = _pal(cuerpo, "#fffdf5", TINTA, "#ff5b3a", "#fff3b0", TINTA, 11)
    texto, cajas, tam = _texto(ficha, (76, 40, 1128, 190), (TINTA, TINTA), tope=176, alinea="centro", libre=True)
    alto = min(c["y"] for c in cajas), max(c["y"] + c["alto"] for c in cajas)
    franja = alto[1] + 34
    azar = random.Random(3)
    rayos = "".join(f'<path d="M640 {franja + 260:.0f}L{640 + 1500 * x:.0f} {franja + 260 + 1500 * y:.0f}L{640 + 1500 * x2:.0f} {franja + 260 + 1500 * y2:.0f}Z" fill="{blanco}" opacity=".28"/>'
                    for x, y, x2, y2 in ((1, -.5, 1, -.3), (1, 0, 1, .22), (.7, 1, .4, 1), (-.4, 1, -.7, 1), (-1, .22, -1, 0), (-1, -.3, -1, -.5), (-.25, -1, .05, -1), (.45, -1, .8, -1)))
    chispas = "".join(f'<path d="M{x} {y}l{azar.randint(-26, 26)} {azar.randint(-40, -24)}" stroke="{TINTA}" stroke-width="10" stroke-linecap="round"/>' for x, y in ficha.get("chispas", []))
    return (f'<defs><filter id="mano" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".012" numOctaves="2" seed="4"/>'
            f'<feDisplacementMap in="SourceGraphic" scale="9"/></filter></defs><rect width="{W}" height="{H}" fill="{fondo}"/>{rayos}<rect width="{W}" height="{franja - 16:.0f}" fill="#fffdf5"/>'
            f'<g filter="url(#mano)"><rect x="-30" y="-40" width="1340" height="{franja + 40:.0f}" fill="#fffdf5" stroke="{TINTA}" stroke-width="11"/>'
            f'<path d="M-20 654Q330 636 640 652T1300 646V760H-20Z" fill="{TINTA}" opacity=".16"/>' + "".join(_poner(e, pal) for e in es) + chispas + "</g>" + texto), cajas


# ---------------------------------------------------------------- C. Cinemático

PAPELES_C = {"noche": ("#0a1026", "#1c2a5e", "#ffb347", "#ffe3ae"), "ocaso": ("#1a0b1e", "#6b1f3f", "#ff7a3d", "#ffd9a0"), "acero": ("#0b0f16", "#28384f", "#8fc3ff", "#e4f1ff")}

PAPELES_CUERPO = {"noche": "#1b2347", "ocaso": "#3a1430", "acero": "#1d2a3d"}


def cinematico(ficha):
    """Profundidad, un solo foco de luz y siluetas: el instante antes de que algo se sepa."""
    fondo, medio, foco, luz = PAPELES_C[ficha.get("papel", "noche")]
    lx, ly = ficha.get("luz", (900, 60))
    es = _acomodar(ficha["elementos"], [dict(x=900, y=420, escala=1.22), dict(x=1140, y=470, escala=.8), dict(x=660, y=480, escala=.7)])
    pal = _pal(PAPELES_CUERPO[ficha.get("papel", "noche")], luz, "#070a14", foco, "#fff4da")
    lejos = _pal(medio, medio, fondo, medio, medio)
    azar = random.Random(11)
    polvo = "".join(f'<circle cx="{lx + azar.gauss(0, 190):.0f}" cy="{azar.randint(70, 600)}" r="{azar.choice((1.5, 2, 3, 5))}" fill="{luz}" opacity="{azar.uniform(.15, .7):.2f}"/>' for _ in range(70))
    texto, cajas, _ = _texto(ficha, (68, 316, 590, 340), ("#ffffff", luz), tope=190, sombra=(0, 7, "#000000"))
    atras = [e for e in es if e.get("lejos")]
    frente = [e for e in es if not e.get("lejos")]
    sombras = "".join(f'<ellipse cx="{e["x"] + (e["x"] - lx) * .12:.0f}" cy="{e["y"] + 196 * e["escala"]:.0f}" rx="{180 * e["escala"]:.0f}" ry="{24 * e["escala"]:.0f}" fill="#000" opacity=".55" filter="url(#b18)"/>' for e in frente if e["y"] + 196 * e["escala"] > 540)
    borde = _pal(*[luz] * 5)

    def iluminado(e):
        corrido = {**e, "x": e["x"] + (4 if lx > e["x"] + 40 else -4 if lx < e["x"] - 40 else 0), "y": e["y"] - 6}
        return _poner({**corrido, "colores": {}}, borde, ' opacity=".8"') + _poner(e, pal)
    return (f'<defs><linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{fondo}"/><stop offset=".72" stop-color="{medio}"/><stop offset=".721" stop-color="#05070e"/><stop offset="1" stop-color="{fondo}"/></linearGradient>'
            f'<radialGradient id="halo" cx="{lx / W:.3f}" cy=".5" r=".55"><stop offset="0" stop-color="{foco}" stop-opacity=".62"/><stop offset=".5" stop-color="{foco}" stop-opacity=".16"/><stop offset="1" stop-color="{foco}" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="cono" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{luz}" stop-opacity=".75"/><stop offset="1" stop-color="{luz}" stop-opacity="0"/></linearGradient>'
            f'<linearGradient id="lado" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#03050b" stop-opacity=".92"/><stop offset=".42" stop-color="#03050b" stop-opacity=".62"/><stop offset=".62" stop-color="#03050b" stop-opacity="0"/></linearGradient>'
            f'<radialGradient id="bordes" cx=".6" cy=".45" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".85"/></radialGradient>'
            f'<filter id="b18" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="18"/></filter><filter id="b5" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="5"/></filter>'
            f'<filter id="b24" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="24"/></filter>{_grano("grano", .9)}</defs>'
            f'<rect width="{W}" height="{H}" fill="url(#cielo)"/><rect width="{W}" height="{H}" fill="url(#halo)"/>'
            f'<g filter="url(#b5)" opacity=".8">{"".join(_poner(e, lejos) for e in atras)}</g>'
            f'<path d="M{lx - 36} {ly - 90}H{lx + 36}L{lx + 330} 640H{lx - 330}Z" fill="url(#cono)" filter="url(#b24)" opacity=".8"/>'
            f'<ellipse cx="{lx}" cy="614" rx="350" ry="52" fill="{foco}" opacity=".42" filter="url(#b18)"/>{sombras}'
            + "".join(map(iluminado, frente)) + polvo
            + f'<rect width="{W}" height="{H}" fill="url(#lado)"/><rect width="{W}" height="{H}" fill="url(#bordes)"/><rect width="{W}" height="{H}" filter="url(#grano)" opacity=".12"/>' + texto), cajas


# ---------------------------------------------------------------- D. Cartel de propaganda (solo la estética)

PAPELES_D = {"rojo": ("#f3e3c3", "#d62b1f", TINTA), "azul": ("#f3e3c3", "#1f4fa8", TINTA), "naranja": ("#f6ead2", "#ee6c1a", "#1b1330")}


def cartel(ficha):
    """Geometría, diagonal y tres tintas planas. Sin estrellas, puños, banderas, soles con rayos, partidos ni consignas políticas."""
    papel, tinta1, tinta2 = PAPELES_D[ficha.get("papel", "rojo")]
    es = _acomodar(ficha["elementos"], [dict(x=930, y=225, escala=1.15, gira=-8), dict(x=560, y=230, escala=.6, gira=-8)])
    pal = _pal(papel, papel, tinta2, tinta1, papel, tinta2, 9)
    puntos = "".join(f'<circle cx="{x + (9 if (y // 18) % 2 else 0)}" cy="{y}" r="{6.6 - x / 80:.1f}"/>' for y in range(0, 500, 18) for x in range(0, 460, 18))
    texto, cajas, _ = _texto(ficha, (64, 478, 1010, 204), (papel, papel), tope=190, libre=True)
    arriba = min(c["y"] for c in cajas)
    izq, der = arriba - 30, arriba - 104
    return (f'<defs>{_grano("grano", 1.2)}</defs><rect width="{W}" height="{H}" fill="{papel}"/>'
            f'<path d="M560 -20H1300V{der:.0f}L250 {izq:.0f}Z" fill="{tinta1}"/><path d="M1300 -20H1180L700 {izq:.0f}H900L1300 170Z" fill="{papel}" opacity=".9"/>'
            f'<g fill="{tinta2}" opacity=".8">{puntos}</g>' + "".join(_poner(e, pal) for e in es)
            + f'<path d="M-20 {izq:.0f}L1300 {der:.0f}V760H-20Z" fill="{tinta2}"/><path d="M-20 {izq - 26:.0f}L1300 {der - 26:.0f}V{der:.0f}L-20 {izq:.0f}Z" fill="{tinta1}"/>'
            f'<path d="M-20 {izq - 36:.0f}L1300 {der - 36:.0f}v10L-20 {izq - 26:.0f}Z" fill="{papel}"/>'
            f'<rect width="{W}" height="{H}" filter="url(#grano)" opacity=".2"/>{texto}'), cajas


# ---------------------------------------------------------------- Línea base: la plantilla Señal de hoy

def senal(ficha):
    """Lo mismo que recetas.canal.miniatura de harness-video: fondo negro, halo, líneas grandes y la última en ámbar.
    Donde esa receta pone el recorte de JC, aquí va el dibujo."""
    es = _acomodar(ficha["elementos"], [dict(x=1000, y=380, escala=1.35)])
    lineas = ficha["texto"]
    texto, cajas, _ = _texto(ficha, (60, 92, 678, 500), ("#ffffff", "#fdaa3e"), tope=170)
    pal = _pal("#2a302d", "#f7f8f8", "#141a17", "#fdaa3e", "#ffecd0", "#fdaa3e", 6)
    return ('<defs><radialGradient id="halo" cx=".78" cy=".55" r=".5"><stop offset="0" stop-color="#fdaa3e" stop-opacity=".42"/><stop offset="1" stop-color="#fdaa3e" stop-opacity="0"/></radialGradient></defs>'
            f'<rect width="{W}" height="{H}" fill="#050d0a"/><rect width="{W}" height="{H}" fill="url(#halo)"/>' + "".join(_poner(e, pal) for e in es)
            + f'<rect x="60" y="646" width="240" height="10" fill="#fdaa3e"/>{texto}'), cajas


from .foto import foto  # noqa: E402  (usa _texto y _grano de este archivo)

ESTILOS = {"A": contemporaneo, "B": meme, "C": cinematico, "D": cartel, "F": foto, "senal": senal}
PAPELES = {"A": list(PAPELES_A), "B": list(PAPELES_B), "C": list(PAPELES_C), "D": list(PAPELES_D)}
