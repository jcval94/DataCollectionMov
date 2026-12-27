"""De fichas.json a varias miniaturas: SVG editable, JPG de 1280×720 y vistas de 320 y 168 px."""
import copy
import tempfile
from pathlib import Path

from .. import VERSION
from ..comun import ErrorEmpaque, aplanar, escribir_json, huella, leer_json
from ..entrada import abrir as _entrada
from ..fotos import registro, usadas
from ..rondas import cargar, revisar_reparto
from . import estilos, medir
from .motivos import CATALOGO, catalogo as _dibujos

PARECIDO_MAX = 0.8
PROPIOS = ("A", "B", "C", "D", "F")


def catalogo():
    return {"dibujos": _dibujos(), "papeles": estilos.PAPELES,
            "fotos": {i: {"medida": r["medida"], "cuidado": r.get("cuidado", "")} for i, r in registro().items()}}


def componer(ficha, estilo):
    """Devuelve (svg completo, cajas del texto)."""
    ficha = copy.deepcopy(ficha)
    for e in ficha.get("elementos") or []:
        if e.get("dibujo") not in CATALOGO:
            raise ErrorEmpaque(f"{estilo}: no existe el dibujo «{e.get('dibujo')}»; hay: {', '.join(CATALOGO)}")
    if not ficha.get("foto" if estilo == "F" else "elementos"):
        raise ErrorEmpaque(f"{estilo}: la ficha no trae {'foto' if estilo == 'F' else 'elementos'}")
    try:
        cuerpo, cajas = estilos.ESTILOS[estilo](ficha)
    except (TypeError, KeyError, ValueError) as error:
        raise ErrorEmpaque(f"{estilo}: ficha que no se puede dibujar ({type(error).__name__}: {error})") from error
    if ficha.get("capa"):  # trazos propios que se agregan debajo del texto
        cuerpo = cuerpo.replace('<g id="texto"', f'<g id="capa">{ficha["capa"]}</g><g id="texto"', 1)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {estilos.W} {estilos.H}">{cuerpo}</svg>\n', cajas


def _sin_texto(svg):
    i = svg.index('<g id="texto"')
    return svg[:i] + svg[svg.index("</g>", i) + 4:]


def _hechas(destino, archivo, hay):
    """Lo que ya se convirtió y no ha cambiado, por huella del SVG."""
    previo = leer_json(destino / archivo) if (destino / archivo).is_file() else {}
    if (previo.get("version"), previo.get("conversor")) != (VERSION, hay):
        return {}
    return {p["sha256"]: p for p in previo["piezas"] if p["jpg"] and all((destino / p[k]).is_file() for k in ("jpg", "chica", "mini"))}


def _pieza(ficha, estilo, nombre, destino, hay, hechas):
    """Dibuja, convierte y mide una miniatura."""
    svg, cajas = componer(ficha, estilo)
    (destino / f"{nombre}.svg").write_text(svg, "utf-8")
    previa = hechas.get(huella(svg))
    if previa and previa["id"] == nombre:
        return {**previa, "idea": ficha.get("idea")}
    errores, avisos = medir.revisar_svg(svg, cajas)
    pieza = {"id": nombre, "estilo": estilo, "idea": ficha.get("idea"), "svg": f"{nombre}.svg", "jpg": None, "chica": None, "mini": None,
             "sha256": huella(svg), "contraste": None, "cajas": cajas, "fotos": usadas(ficha)}
    if not hay:
        return {**pieza, "errores": [*errores, "falta un conversor de SVG: instala librsvg (rsvg-convert) o Chrome"], "avisos": avisos}
    from PIL import Image
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        medir.a_png(destino / f"{nombre}.svg", d / "p.png")
        (d / "s.svg").write_text(_sin_texto(svg), "utf-8")
        medir.a_png(d / "s.svg", d / "s.png", 640)
        e, a, pieza["contraste"] = medir.revisar_imagen(d / "s.png", cajas)
        im = Image.open(d / "p.png").convert("RGB")
        pieza.update(jpg=f"{nombre}.jpg", chica=f"{nombre}_320.jpg", mini=f"{nombre}_168.jpg")
        im.save(destino / pieza["jpg"], quality=92)
        im.resize((320, 180), Image.LANCZOS).save(destino / pieza["chica"], quality=90)
        im.resize((168, 94), Image.LANCZOS).save(destino / pieza["mini"], quality=90)
    return {**pieza, "errores": errores + e, "avisos": avisos + a}


def _repetidas(piezas, destino):
    """Pares de piezas con la misma composición aunque cambie el color."""
    vistas, juntas = [p for p in piezas if p["jpg"]], []
    for i, p in enumerate(vistas):
        for q in vistas[:i]:
            r = medir.parecido(destino / p["jpg"], destino / q["jpg"])
            if r > PARECIDO_MAX:
                juntas.append(f"{q['id']} y {p['id']} tienen casi la misma composición ({r:.2f}); cambia el acomodo, no solo el color")
    return juntas


def dibujar_bocetos(bocetos, pares, destino, gustos=None):
    """Una miniatura por par, para votar título e imagen juntos. Cada una con su idea y el estilo que mejor la cuenta."""
    destino, hay = Path(destino), medir.conversor()
    destino.mkdir(parents=True, exist_ok=True)
    hechas, piezas, errores = _hechas(destino, "bocetos.json", hay), [], []
    faltan = [p["id"] for p in pares if p["id"] not in bocetos["piezas"]]
    if faltan:
        raise ErrorEmpaque(f"faltan bocetos: {', '.join(faltan)}")
    for par in pares:
        ficha = bocetos["piezas"][par["id"]]
        if ficha.get("estilo") not in PROPIOS:
            raise ErrorEmpaque(f"{par['id']}: el estilo tiene que ser {', '.join(PROPIOS)}")
        if aplanar(" ".join(ficha["texto"])) != aplanar(par["texto"]):
            raise ErrorEmpaque(f"{par['id']}: el boceto cambió el texto; el par dice «{par['texto']}»")
        piezas.append(_pieza({"acento": len(ficha["texto"]), **ficha}, ficha["estilo"], par["id"], destino, hay, hechas))
    errores += revisar_reparto([p["estilo"] for p in piezas], gustos or {"pedidos": [], "votos": []})
    salida = {"version": VERSION, "conversor": hay, "piezas": piezas, "errores": errores + _repetidas(piezas, destino), "avisos": []}
    escribir_json(destino / "bocetos.json", salida)
    return salida


def dibujar_fichas(fichas, texto_elegido, titulo, destino, gustos=None):
    """Varias imágenes para el mismo título y el mismo texto: la plantilla Señal y cuatro o más piezas.

    Sin votos previos, una por estilo. Con votos, al menos la mitad en lo que ha funcionado. Si un estilo se repite, la pieza
    lleva su propia clave y dice su estilo: "C2": {"estilo": "C", ...}."""
    destino, hay = Path(destino), medir.conversor()
    destino.mkdir(parents=True, exist_ok=True)
    if aplanar(" ".join(fichas["texto"])) != aplanar(texto_elegido):
        raise ErrorEmpaque(f"las fichas cambiaron el texto: JC eligió «{texto_elegido}»")
    propias = [f.get("estilo", c) for c, f in fichas["piezas"].items() if c != "senal"]
    if "senal" not in fichas["piezas"] or len(propias) < 4:
        raise ErrorEmpaque("faltan fichas: hacen falta la plantilla «senal» y al menos cuatro piezas más")
    hechas, piezas = _hechas(destino, "piezas.json", hay), []
    for clave, ficha in fichas["piezas"].items():
        estilo = ficha.get("estilo", clave)
        if estilo not in estilos.ESTILOS or not clave.isalnum():
            raise ErrorEmpaque(f"{clave}: no sé con qué estilo dibujarla; agrega \"estilo\"")
        ficha = {"texto": fichas["texto"], "acento": fichas.get("acento", len(fichas["texto"])), **ficha}
        if aplanar(" ".join(ficha["texto"])) != aplanar(texto_elegido):
            raise ErrorEmpaque(f"{clave}: el texto tiene que ser el mismo en todas las piezas")
        piezas.append(_pieza(ficha, estilo, f"m-{clave.lower()}", destino, hay, hechas))
    ideas, avisos = [f.get("idea") for c, f in fichas["piezas"].items() if c != "senal"], []
    if None in ideas or len(set(ideas)) < len(ideas):
        avisos.append("cada pieza necesita su propia idea escrita, no la misma repetida")
    salida = {"version": VERSION, "titulo": titulo, "texto": texto_elegido, "conversor": hay, "piezas": piezas,
              "errores": revisar_reparto(propias, gustos or {"pedidos": [], "votos": []}) + _repetidas([p for p in piezas if p["estilo"] != "senal"], destino),
              "avisos": avisos}
    escribir_json(destino / "piezas.json", salida)
    return salida


def bocetar(carpeta):
    carpeta = Path(carpeta)
    elegidos = leer_json(carpeta / "revision.json")["elegidos"]
    if not elegidos:
        raise ErrorEmpaque("todavía no hay pares elegidos: corrige propuestas.json")
    return dibujar_bocetos(leer_json(carpeta / "bocetos.json"), [p for g in ("sistema", "base") for p in elegidos[g]], carpeta / "bocetos",
                           cargar(_entrada(carpeta)[0]))


def dibujar(carpeta):
    carpeta = Path(carpeta)
    if not (carpeta / "eleccion_titulos.json").is_file():
        raise ErrorEmpaque("las miniaturas finales se dibujan después de que JC elija el par")
    par = leer_json(carpeta / "eleccion_titulos.json")["par"]
    return dibujar_fichas(leer_json(carpeta / "fichas.json"), par["texto"], par["titulo"], carpeta / "piezas", cargar(_entrada(carpeta)[0]))
