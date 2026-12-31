"""Dibujos propios, en una caja de 400×400 centrada en (0, 0). Cada estilo les pone su paleta y su grosor de línea.

Una paleta trae: base (el cuerpo), claro, oscuro, acento, luz y linea (o None si no lleva contorno) con su grosor.
Para agregar uno: una función nueva con @dibujo y sus opciones con valor por defecto. Nada de logos, personajes ajenos ni
cuadros de nadie.
"""
import inspect

CATALOGO = {}


def dibujo(f):
    CATALOGO[f.__name__] = f
    return f


def catalogo():
    """Lo que un modelo necesita saber para usarlos."""
    return {n: {"que": inspect.getdoc(f), "opciones": {k: v.default for k, v in inspect.signature(f).parameters.items() if k != "p"}}
            for n, f in CATALOGO.items()}


def _t(p, extra=""):
    return f' stroke="{p["linea"]}" stroke-width="{p["grosor"]}" stroke-linejoin="round" stroke-linecap="round"{extra}' if p["linea"] else extra


def _r(x, y, w, h, color, p, rx=0, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{color}"{_t(p, extra)}/>'


def _c(x, y, r, color, p, extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"{_t(p, extra)}/>'


def _d(d, color, p, extra=""):
    return f'<path d="{d}" fill="{color}"{_t(p, extra)}/>'


def _paisaje(p, x, y, w, h):
    """Un paisaje genérico de bandas: no copia ningún cuadro."""
    return (f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 260 200" preserveAspectRatio="none">'
            f'<rect width="260" height="200" fill="{p["luz"]}"/><circle cx="186" cy="58" r="26" fill="{p["acento"]}"/>'
            f'<path d="M0 120L60 62L112 116L160 84L260 142V200H0Z" fill="{p["base"]}"/><path d="M60 62L112 116L84 122L66 98Z" fill="{p["oscuro"]}" opacity=".45"/>'
            f'<path d="M0 150Q90 122 170 148T260 146V200H0Z" fill="{p["oscuro"]}"/></svg>')


@dibujo
def caballete(p, lienzo="paisaje"):
    """Caballete de pintor. lienzo: paisaje, vacio, tapado o fantasma (solo el contorno)."""
    patas = "".join(f'<path d="{d}" fill="none" stroke="{p["oscuro"]}" stroke-width="17" stroke-linecap="round"/>'
                    for d in ("M0 -196L8 186", "M-22 -170L-122 196", "M22 -170L122 196"))
    x, y, w, h = -146, -156, 292, 218
    if lienzo == "fantasma":
        tela = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{p["claro"]}" fill-opacity=".12" stroke="{p["claro"]}" stroke-width="7" stroke-dasharray="22 16"/>'
    elif lienzo == "tapado":
        tela = _d("M-160 -168Q0 -196 160 -168L176 74Q132 52 96 80Q48 52 0 82Q-52 52 -100 80Q-136 54 -176 74Z", p["claro"], p) + \
            f'<path d="M-96 -170Q-84 -40 -104 66M-20 -182Q-6 -40 -8 70M70 -180Q66 -60 92 66" fill="none" stroke="{p["oscuro"]}" stroke-width="7" opacity=".3" stroke-linecap="round"/>'
    else:
        tela = _r(x - 9, y - 9, w + 18, h + 18, p["claro"], p, 4) + (_paisaje(p, x, y, w, h) if lienzo == "paisaje" else "")
    return patas + tela + _r(-160, 66, 320, 20, p["oscuro"], p, 5)


@dibujo
def lienzo(p, pintado=True):
    """Un lienzo de frente, sin caballete. pintado: con paisaje genérico o en blanco."""
    return _r(-155, -119, 310, 238, p["claro"], p, 4) + (_paisaje(p, -139, -103, 278, 206) if pintado else "")


@dibujo
def silla(p):
    """Una silla vacía, de frente."""
    patas = "".join(f'<path d="{d}" fill="none" stroke="{p["oscuro"]}" stroke-width="20" stroke-linecap="round"/>' for d in ("M-84 40L-96 192", "M84 40L96 192", "M-52 44L-58 150", "M52 44L58 150"))
    return patas + _r(-92, -190, 184, 150, p["base"], p, 26) + _r(-20, -44, 40, 54, p["oscuro"], p) + _r(-112, 0, 224, 50, p["acento"], p, 18)


@dibujo
def barras(p, uno=98.0, dos=12.7):
    """Dos barras a escala real, de 0 a 100. uno y dos son los valores: tienen que estar en el guion."""
    a, b = 3.6 * uno, 3.6 * dos
    return (f'<path d="M-220 188H220" stroke="{p["oscuro"]}" stroke-width="18" stroke-linecap="round"/>' + _r(-190, round(180 - a, 1), 176, round(a, 1), p["base"], p)
            + _r(14, round(180 - b, 1), 176, round(b, 1), p["acento"], p) + f'<rect x="14" y="{180 - a:.1f}" width="176" height="{a - b:.1f}" fill="none" stroke="{p["oscuro"]}" stroke-width="6" stroke-dasharray="16 14" opacity=".7"/>')


@dibujo
def lienzo_reves(p):
    """Un lienzo visto por detrás: bastidor de madera y tela."""
    tela, madera = p["claro"], p["base"]
    return (_r(-170, -130, 340, 260, madera, p, 5) + _r(-138, -98, 276, 196, tela, p, 2)
            + _r(-13, -98, 26, 196, madera, p) + "".join(f'<path d="{d}" stroke="{p["oscuro"]}" stroke-width="5" opacity=".55"/>'
                                                          for d in ("M-170 -130L-138 -98", "M170 -130L138 -98", "M-170 130L-138 98", "M170 130L138 98")))


@dibujo
def ojo(p, mira=0.0):
    """Un ojo enorme. mira va de -1 (izquierda) a 1 (derecha)."""
    dx = 74 * max(-1, min(1, mira))
    return (_d("M-196 8Q-92 -128 10 -124Q118 -120 196 8Q104 118 0 116Q-108 116 -196 8Z", p["claro"], p)
            + _c(dx, -4, 76, p["acento"], p) + f'<circle cx="{dx}" cy="-4" r="38" fill="{p["oscuro"]}"/><circle cx="{dx - 20}" cy="-28" r="15" fill="{p["claro"]}"/>'
            + f'<path d="M-196 8Q-92 -128 10 -124Q118 -120 196 8Q96 -76 0 -76Q-100 -74 -196 8Z" fill="{p["oscuro"]}"/>')


@dibujo
def moneda(p, giro=0.62):
    """Una moneda en el aire. giro: 1 de frente, 0.2 casi de canto."""
    rx = 168 * giro
    return (f'<ellipse cx="26" cy="0" rx="{rx}" ry="168" fill="{p["oscuro"]}"{_t(p)}/><ellipse cx="0" cy="0" rx="{rx}" ry="168" fill="{p["acento"]}"{_t(p)}/>'
            f'<ellipse cx="0" cy="0" rx="{rx * .76}" ry="128" fill="none" stroke="{p["oscuro"]}" stroke-width="9" opacity=".55"/>'
            f'<path d="M{-rx * .3} 62V-62L{rx * .3} 62V-62" fill="none" stroke="{p["oscuro"]}" stroke-width="22" stroke-linejoin="round"/>')


@dibujo
def faro(p, encendido=True):
    """Un faro. encendido agrega el haz de luz."""
    haz = f'<path d="M14 -150L460 -262V-20Z" fill="{p["luz"]}" opacity=".55"/><path d="M-14 -150L-330 -226V-66Z" fill="{p["luz"]}" opacity=".3"/>' if encendido else ""
    franjas = "".join(f'<path d="M{-a} {y}L{a} {y}L{b} {y + 52}L{-b} {y + 52}Z" fill="{p["acento"]}"/>' for a, b, y in ((46, 52, -76), (59, 66, 28), (73, 80, 134)))
    return (haz + _d("M-40 -112H40L82 196H-82Z", p["claro"], p) + franjas + _r(-34, -172, 68, 48, p["luz"], p) + _r(-54, -126, 108, 17, p["oscuro"], p, 4)
            + _d("M-46 -172L0 -204L46 -172Z", p["oscuro"], p) + _d("M-150 200Q-90 168 -20 182T160 200Z", p["oscuro"], p))


@dibujo
def cabana(p, chimenea=False, ventana=True):
    """Una cabaña. ventana: luz prendida adentro. chimenea: con o sin ella."""
    return ((_r(74, -168, 44, 92, p["oscuro"], p) if chimenea else "") + _r(-140, -30, 280, 190, p["base"], p)
            + "".join(f'<path d="M-140 {y}H140" stroke="{p["oscuro"]}" stroke-width="5" opacity=".4"/>' for y in (8, 46, 84, 122))
            + _d("M-190 -22L0 -168L190 -22L166 0L0 -126L-166 0Z", p["claro"], p) + _d("M-140 -30L0 -138L140 -30Z", p["base"], p)
            + _r(-96, 44, 62, 116, p["oscuro"], p) + _r(10, 28, 90, 72, p["luz"] if ventana else p["oscuro"], p)
            + f'<path d="M55 28V100M10 64H100" stroke="{p["oscuro"]}" stroke-width="8"/>')


@dibujo
def arbol(p):
    """Un pino de triángulos."""
    return _r(-15, 120, 30, 76, p["oscuro"], p) + "".join(
        _d(f"M0 {y}L{a} {y + h}H{-a}Z", p["base"], p) + f'<path d="M0 {y}L{a} {y + h}H{a * .1}Z" fill="{p["oscuro"]}" opacity=".35"/>'
        for y, a, h in ((-20, 126, 150), (-110, 102, 140), (-196, 74, 130)))


@dibujo
def celular(p, pantalla="listo"):
    """Un teléfono. pantalla: listo (palomita), mensaje, pregunta, espera o vacia."""
    tapa = _r(-104, -198, 208, 396, p["oscuro"], p, 34) + _r(-90, -176, 180, 352, p["claro"], p, 18)
    dentro = {
        "listo": f'<circle cx="0" cy="-20" r="66" fill="{p["acento"]}"/><path d="M-32 -20L-8 6L36 -46" fill="none" stroke="{p["oscuro"]}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<rect x="-60" y="82" width="120" height="18" rx="9" fill="{p["oscuro"]}" opacity=".5"/><rect x="-40" y="114" width="80" height="18" rx="9" fill="{p["oscuro"]}" opacity=".3"/>',
        "mensaje": f'<rect x="-72" y="-140" width="116" height="62" rx="20" fill="{p["base"]}"/><rect x="-30" y="-56" width="102" height="54" rx="20" fill="{p["acento"]}"/><rect x="-72" y="22" width="126" height="84" rx="20" fill="{p["base"]}"/>',
        "pregunta": f'<rect x="-72" y="-126" width="144" height="98" rx="22" fill="{p["base"]}"/><rect x="-72" y="6" width="144" height="58" rx="29" fill="{p["acento"]}"/><rect x="-72" y="84" width="144" height="58" rx="29" fill="none" stroke="{p["oscuro"]}" stroke-width="8"/>',
        "espera": "".join(f'<circle cx="{x}" cy="0" r="17" fill="{p["oscuro"]}" opacity="{o}"/>' for x, o in ((-48, 1), (0, .6), (48, .3))),
        "vacia": ""}[pantalla]
    return tapa + dentro


@dibujo
def plato(p, alerta=False):
    """Un plato con cubiertos visto desde arriba. alerta: lleva una etiqueta de advertencia."""
    etiqueta = (_d("M112 -196Q124 -196 130 -184L204 -56Q212 -36 192 -34H32Q12 -36 20 -56L94 -184Q100 -196 112 -196Z", p["acento"], p)
                + f'<path d="M112 -148V-94" stroke="{p["oscuro"]}" stroke-width="22" stroke-linecap="round"/><circle cx="112" cy="-60" r="12" fill="{p["oscuro"]}"/>') if alerta else ""
    return (_c(0, 0, 146, p["claro"], p) + f'<circle r="100" fill="none" stroke="{p["oscuro"]}" stroke-width="6" opacity=".25"/>'
            + _d("M-62 24Q-70 -46 0 -52Q72 -46 62 24Q30 58 0 54Q-34 56 -62 24Z", p["base"], p) + f'<circle cx="-20" cy="-6" r="15" fill="{p["acento"]}"/><circle cx="24" cy="12" r="12" fill="{p["luz"]}"/>'
            + "".join(f'<path d="{d}" fill="none" stroke="{p["oscuro"]}" stroke-width="{g}" stroke-linecap="round"/>'
                      for d, g in (("M-184 -30V146", 15), ("M-200 -140V-70Q-184 -30 -168 -70V-140M-184 -140V-60", 8), ("M184 20V146", 15), ("M184 20Q206 -70 184 -140Z", 14)))
            + etiqueta)


@dibujo
def boton(p):
    """Un botón enorme sobre su base."""
    return (f'<ellipse cx="0" cy="112" rx="190" ry="66" fill="{p["oscuro"]}"{_t(p)}/><path d="M-190 92V112A190 66 0 0 0 190 112V92Z" fill="{p["oscuro"]}"/><ellipse cx="0" cy="88" rx="190" ry="66" fill="{p["base"]}"{_t(p)}/>'
            + _d("M-134 80V6A134 46 0 0 1 134 6V80A134 46 0 0 1 -134 80Z", p["acento"], p) + f'<ellipse cx="0" cy="4" rx="134" ry="46" fill="{p["luz"]}"{_t(p)}/>')


@dibujo
def estafeta(p):
    """La estafeta de un relevo, en diagonal."""
    return (f'<g transform="rotate(-28)">{_r(-186, -34, 372, 68, p["acento"], p, 34)}<rect x="-96" y="-34" width="38" height="68" fill="{p["claro"]}"/><rect x="58" y="-34" width="38" height="68" fill="{p["claro"]}"/>'
            f'<rect x="-168" y="12" width="336" height="16" rx="8" fill="{p["oscuro"]}" opacity=".3"/></g>')


@dibujo
def mano(p, robot=False):
    """Una mano que señala hacia la derecha. robot: con articulaciones."""
    piel = p["base"]
    dedos = "".join(_r(x, y, w, 46, piel, p, 23) for x, y, w in ((-6, 76, 78), (0, 34, 92), (4, -8, 98)))
    pulgar = _d("M-96 -20C-84 -84 -30 -98 14 -92C40 -88 40 -52 14 -50C-14 -48 -26 -34 -40 -6Z", piel, p)
    juntas = "".join(f'<circle cx="{x}" cy="{y}" r="10" fill="{p["oscuro"]}"/>' for x, y in ((66, -26), (134, -26), (-66, 60), (-14, -72))) if robot else ""
    pliegues = "" if robot else f'<path d="M74 4v22M70 46v20M50 88v18" stroke="{p["oscuro"]}" stroke-width="5" stroke-linecap="round" opacity=".45"/>'
    return (_r(-250, -48, 128, 170, p["acento"], p, 12) + _r(-142, -56, 190, 178, piel, p, 56) + dedos + _r(-30, -52, 236, 52, piel, p, 26)
            + pulgar + pliegues + juntas)


@dibujo
def persona(p, mira=0.0, gesto="nada", cuerpo="busto"):
    """Una figura sin rasgos de nadie. cuerpo: busto o pie (de pie, de espaldas). gesto: nada, mirada o alarma. mira va de -1 a 1."""
    if cuerpo == "pie":
        return (_d("M-40 60L-46 196H-10L0 84L10 196H46L40 60Z", p["oscuro"], p)
                + _d("M-24 -106Q-74 -100 -80 -40L-92 62Q-88 78 -72 74L-60 0L-66 118Q0 134 66 118L60 0L72 74Q88 78 92 62L80 -40Q74 -100 24 -106Z", p["base"], p)
                + _r(-15, -126, 30, 34, p["base"], p, 8) + _d("M0 -200C34 -200 44 -172 40 -148C36 -122 20 -110 0 -110C-20 -110 -36 -122 -40 -148C-44 -172 -34 -200 0 -200Z", p["oscuro"], p))
    dx = 26 * max(-1, min(1, mira))
    cara = "" if gesto == "nada" else "".join(
        f'<circle cx="{s * 30 + dx * .6}" cy="-96" r="{22 if gesto == "alarma" else 18}" fill="{p["claro"]}"/><circle cx="{s * 30 + dx}" cy="-96" r="9" fill="{p["oscuro"]}"/>' for s in (-1, 1))
    return (_d("M-180 200C-180 74 -118 30 -44 14L-34 -20H34L44 14C118 30 180 74 180 200Z", p["base"], p)
            + _d("M0 -186C52 -186 78 -146 74 -96C70 -40 40 -2 0 -2C-40 -2 -70 -40 -74 -96C-78 -146 -52 -186 0 -186Z", p["base"], p) + cara)


@dibujo
def fulano(p, gesto="sospecha", mira=0.8):
    """El personaje de los memes: un huevo con ojos. gesto: sospecha, panico, orgullo o cansancio."""
    dx = 17 * max(-1, min(1, mira))
    arriba = {"sospecha": 24, "panico": 0, "orgullo": 14, "cansancio": 34}[gesto]
    r = 46 if gesto == "panico" else 40
    ojos = ""
    for s in (-1, 1):
        cx, corte = s * 48, -52 - r + arriba  # el párpado corta el ojo en línea recta
        medio = (r * r - (corte + 52) ** 2) ** .5
        blanco = f"M{cx - medio:.1f} {corte}A{r} {r} 0 1 0 {cx + medio:.1f} {corte}Z" if arriba else f"M{cx - r} -52a{r} {r} 0 1 0 {2 * r} 0a{r} {r} 0 1 0 {-2 * r} 0Z"
        pupila = 12 if gesto == "panico" else 17
        ojos += _d(blanco, "#ffffff", p) + f'<circle cx="{cx + dx:.0f}" cy="{max(-46, corte + pupila + 3):.0f}" r="{pupila}" fill="{p["oscuro"]}"/>'
    boca = {"sospecha": "M-34 46Q4 34 40 50", "panico": "M-38 58Q-20 28 0 56T40 54", "orgullo": "M-40 34Q0 76 42 34", "cansancio": "M-30 52H30"}[gesto]
    gota = _d("M128 -128Q156 -86 130 -72Q102 -84 128 -128Z", p["acento"], p) if gesto == "panico" else ""
    cejas = "".join(f'<path d="{d}" fill="none" stroke="{p["oscuro"]}" stroke-width="12" stroke-linecap="round"/>' for d in ("M-92 -118L-22 -104", "M22 -128L88 -140")) if gesto == "sospecha" else \
            "".join(f'<path d="{d}" fill="none" stroke="{p["oscuro"]}" stroke-width="12" stroke-linecap="round"/>' for d in ("M-90 -112L-30 -138", "M30 -138L90 -112")) if gesto == "panico" else ""
    return (_d("M0 -196C92 -196 142 -92 142 14C142 128 84 196 0 196C-84 196 -142 128 -142 14C-142 -92 -92 -196 0 -196Z", p["base"], p)
            + ojos + cejas + f'<path d="{boca}" fill="none" stroke="{p["oscuro"]}" stroke-width="13" stroke-linecap="round"/>' + gota)


@dibujo
def cuenta(p, largo=1.0):
    """Un recibo larguísimo. largo multiplica la altura."""
    h = 340 * largo
    y0 = -190
    dientes = "".join(f"L{88 - 22 * i} {y0 + h + (18 if i % 2 else 0):.0f}" for i in range(9))
    renglones = "".join(f'<path d="M-62 {y0 + 46 + 34 * i:.0f}H{(20, 40, 6)[i % 3]}M48 {y0 + 46 + 34 * i:.0f}H66" stroke="{p["oscuro"]}" stroke-width="9" stroke-linecap="round" opacity=".55"/>' for i in range(int((h - 90) / 34)))
    return _d(f"M-88 {y0}H88V{y0 + h:.0f}{dientes}Z", p["claro"], p) + renglones + f'<rect x="-62" y="{y0 + h - 44:.0f}" width="128" height="22" fill="{p["acento"]}"/>'


@dibujo
def globo(p, puntos=True):
    """Un globo de diálogo sin texto."""
    dentro = "".join(f'<circle cx="{x}" cy="-30" r="19" fill="{p["oscuro"]}"/>' for x in (-66, 0, 66)) if puntos else ""
    return _d("M-130 -140H130Q186 -140 186 -84V20Q186 76 130 76H20L-66 156L-52 76H-130Q-186 76 -186 20V-84Q-186 -140 -130 -140Z", p["claro"], p) + dentro


@dibujo
def cadena(p, rota=True):
    """Tres eslabones en horizontal. rota: el de en medio está abierto."""
    def eslabon(x, abierto=False):
        d = (f"M{x - 34} -52H{x - 62}A52 52 0 0 0 {x - 62} 52H{x - 34}M{x + 34} -52H{x + 62}A52 52 0 0 1 {x + 62} 52H{x + 34}" if abierto else
             f"M{x - 62} -52H{x + 62}A52 52 0 0 1 {x + 62} 52H{x - 62}A52 52 0 0 1 {x - 62} -52Z")
        color = p["acento"] if abierto else p["base"]
        borde = f'<path d="{d}" fill="none" stroke="{p["linea"]}" stroke-width="{44 + 2 * p["grosor"]:.1f}" stroke-linecap="round"/>' if p["linea"] else ""
        return borde + f'<path d="{d}" fill="none" stroke="{color}" stroke-width="44" stroke-linecap="round"/>'
    return eslabon(-186) + eslabon(186) + eslabon(0, rota)


@dibujo
def abismo(p, hueco=150):
    """Dos plataformas y un hueco entre ellas. El borde de arriba queda en y = 0."""
    h = hueco / 2
    return (_d(f"M-460 0H{-h}L{-h - 26} 70L{-h - 8} 130L{-h - 40} 230H-460Z", p["base"], p) + _d(f"M460 0H{h}L{h + 20} 60L{h + 4} 140L{h + 34} 230H460Z", p["base"], p)
            + f'<path d="M-460 0H{-h}v16H-460ZM460 0H{h}v16H460Z" fill="{p["claro"]}"/>')
