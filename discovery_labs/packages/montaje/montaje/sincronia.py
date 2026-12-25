#!/usr/bin/env python3
"""Hace que cada frase, cifra o término salga en pantalla cuando se dice, no cuando empieza su escena.

    python -m montaje.sincronia alineadas.json corte.palabras.json -o situadas.json

Va después de `alinear`. Busca en las palabras del corte lo que la escena va a mostrar y anota el segundo en
`se_dice_en`; `intencion` lo usa como inicio. El cierre espera a la última palabra, porque se va a negro.
Si no encuentra lo que se muestra, no adivina: la pieza se queda al inicio de la escena y sale en el informe.
"""
import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

UNIDADES = ("cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciseis "
            "diecisiete dieciocho diecinueve veinte veintiuno veintidos veintitres veinticuatro veinticinco "
            "veintiseis veintisiete veintiocho veintinueve").split()
DECENAS = "x x x treinta cuarenta cincuenta sesenta setenta ochenta noventa".split()
CIENTOS = ("x ciento doscientos trescientos cuatrocientos quinientos seiscientos setecientos ochocientos "
           "novecientos").split()


def limpiar(texto):
    sin = "".join(c for c in unicodedata.normalize("NFD", str(texto).lower()) if unicodedata.category(c) != "Mn")
    return re.findall(r"\w+", sin)


def en_palabras(n):
    if n < 30:
        return UNIDADES[n]
    if n < 100:
        return DECENAS[n // 10] + (f" y {UNIDADES[n % 10]}" if n % 10 else "")
    if n == 100:
        return "cien"
    if n < 1000:
        return CIENTOS[n // 100] + (f" {en_palabras(n % 100)}" if n % 100 else "")
    return str(n)


def formas(valor):
    """Las maneras de decir una cifra, de la más exacta a la más redonda: (texto, exacta)."""
    texto = str(valor)
    entero, _, decimal = texto.partition(".")
    if not entero.isdigit() or (decimal and not decimal.isdigit()):
        return [(texto, True)]
    salida = [(texto, True)]
    if decimal and int(decimal):
        ceros = "cero " * (len(decimal) - len(decimal.lstrip("0")))
        salida.append((f"{en_palabras(int(entero))} punto {ceros}{en_palabras(int(decimal))}", True))
        return salida + [(en_palabras(int(entero)), False)]
    return salida + [(entero, True), (en_palabras(int(entero)), True)]


def buscar(piezas, palabras):
    fichas = [(t, p) for p in palabras for t in limpiar(p["palabra"])]
    for texto, exacta in piezas:
        meta = limpiar(texto)
        for i in range(len(fichas) - len(meta) + 1):
            if meta and [t for t, _ in fichas[i:i + len(meta)]] == meta:
                return float(fichas[i][1]["inicio"]), exacta
    return None, False


def situar(doc, palabras):
    """Añade `se_dice_en` a las escenas y devuelve el informe."""
    informe = []
    for e in doc["escenas"]:
        corte = (e.get("tiempos") or {}).get("primer_corte")
        if not corte or corte[1] is None:
            continue
        a, b = map(float, corte)
        dentro = [p for p in palabras if a - .01 <= float(p["inicio"]) < b]
        tipo = e.get("intencion")
        if tipo == "cierre" and dentro:
            pieza, t, estado = "negro final", float(dentro[-1]["fin"]), "exacta"
        else:
            if tipo == "revelacion" and e.get("frase"):
                pieza, opciones = e["frase"], [(e["frase"], True)]
            elif tipo == "definicion" and e.get("termino"):
                pieza, opciones = e["termino"], [(e["termino"], True)]
            elif tipo == "cifra" and "valor" in e:
                pieza, opciones = str(e["valor"]), formas(e["valor"])
            else:
                continue
            t, exacta = buscar(opciones, dentro)
            estado = "no se dice" if t is None else "exacta" if exacta else "redondeada"
        if t is not None:
            e["se_dice_en"] = round(t, 3)
        informe.append({"escena": e["id"], "pieza": pieza, "estado": estado,
                        "adelanto_evitado_s": None if t is None else round(t - a, 1)})
    return informe


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("escenas", type=Path)
    p.add_argument("palabras", type=Path)
    p.add_argument("-o", "--salida", type=Path, required=True)
    a = p.parse_args(argv)
    doc = json.loads(a.escenas.read_text("utf-8"))
    palabras = json.loads(a.palabras.read_text("utf-8"))
    informe = situar(doc, palabras["palabras"] if isinstance(palabras, dict) else palabras)
    a.salida.write_text(json.dumps(doc, ensure_ascii=False, indent=1), "utf-8")
    for x in informe:
        cuando = "se queda al inicio de la escena" if x["adelanto_evitado_s"] is None else \
            f"sale {x['adelanto_evitado_s']:g} s después del inicio de la escena"
        print(f"  {x['escena']}: «{x['pieza']}» {cuando} ({x['estado']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
