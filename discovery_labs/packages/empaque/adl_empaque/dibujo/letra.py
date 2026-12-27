"""Texto convertido en trazos con la letra de la marca: se ve igual en cualquier equipo, tenga o no la fuente instalada."""
from functools import lru_cache

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

from ..comun import PAQUETE

FUENTE = PAQUETE / "fuentes/PlusJakartaSans-ExtraBold.ttf"


@lru_cache
def _fuente():
    f = TTFont(FUENTE)
    return f, f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm


def _linea(texto, tam, espaciado):
    """Trazos de una línea con origen en (0, 0) y su caja real."""
    _, glifos, mapa, em = _fuente()
    k, x, trazos, caja = tam / em, 0.0, [], None
    for c in texto:
        nombre = mapa.get(ord(c))
        if nombre is None:
            raise ValueError(f"la letra de la marca no tiene «{c}»")
        g = glifos[nombre]
        lapiz = SVGPathPen(glifos, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        g.draw(TransformPen(lapiz, (k, 0, 0, -k, x, 0)))
        borde = BoundsPen(glifos)
        g.draw(TransformPen(borde, (k, 0, 0, -k, x, 0)))
        if borde.bounds:
            b = borde.bounds
            caja = b if caja is None else (min(caja[0], b[0]), min(caja[1], b[1]), max(caja[2], b[2]), max(caja[3], b[3]))
        trazos.append(lapiz.getCommands())
        x += g.width * k + espaciado * tam
    return " ".join(t for t in trazos if t), caja or (0, 0, 0, 0)


def tamano(lineas, ancho, alto, tope=260, interlinea=0.98, espaciado=-0.02):
    """El tamaño más grande con el que las líneas caben en la caja."""
    cajas = [_linea(t, 100, espaciado)[1] for t in lineas]
    mayor = max(c[2] - c[0] for c in cajas)
    total = -cajas[0][1] / 100 + interlinea * (len(lineas) - 1) + max(0, cajas[-1][3] / 100)  # con acentos y signos que bajan
    return min(tope, 100 * ancho / mayor, alto / total)


def mejor_corte(lineas, ancho, alto, **op):
    """Reparte las palabras en renglones para que la letra salga lo más grande posible."""
    palabras = " ".join(lineas).split()
    cortes = [[]]
    for i, w in enumerate(palabras):
        cortes = [c + [[w]] for c in cortes] + ([c[:-1] + [c[-1] + [w]] for c in cortes] if i else [])
    return max(([" ".join(r) for r in c] for c in cortes),
               key=lambda c: (round(tamano(c, ancho, alto, **op), 1), -len(c), -max(map(len, c))))


def bloque(lineas, x, y, tam, colores, alinea="izq", interlinea=0.98, espaciado=-0.02, gira=0, contorno=None, sombra=None):
    """Grupo SVG y cajas de cada línea. (x, y) es la esquina superior izquierda (o el centro superior, o la derecha)."""
    partes, cajas = [], []
    subida = -_linea(lineas[0], tam, espaciado)[1][1]
    for i, texto in enumerate(lineas):
        d, (x0, y0, x1, y1) = _linea(texto, tam, espaciado)
        dx = x - x0 if alinea == "izq" else x - (x0 + x1) / 2 if alinea == "centro" else x - x1
        dy = y + subida + i * interlinea * tam
        color = colores[i % len(colores)]
        if sombra:
            partes.append(f'<path transform="translate({dx + sombra[0]:.1f} {dy + sombra[1]:.1f})" d="{d}" fill="{sombra[2]}"/>')
        borde = f' stroke="{contorno[1]}" stroke-width="{contorno[0]}" stroke-linejoin="round" paint-order="stroke"' if contorno else ""
        partes.append(f'<path transform="translate({dx:.1f} {dy:.1f})" d="{d}" fill="{color}"{borde}/>')
        cajas.append({"linea": texto, "x": round(x0 + dx, 1), "y": round(y0 + dy, 1), "ancho": round(x1 - x0, 1), "alto": round(y1 - y0, 1),
                      "color": color, "mayuscula": round(0.7 * tam, 1)})
    giro = f' transform="rotate({gira} {x} {y})"' if gira else ""
    return f'<g id="texto" aria-label="{" ".join(lineas)}"{giro}>{"".join(partes)}</g>', cajas
