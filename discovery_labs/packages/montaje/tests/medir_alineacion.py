"""Mide la alineación del guion con el primer corte en un caso sintético con tiempos conocidos.

Arma una locución de 11 escenas (el ejemplo de la mediana; nada es de un video real) con lo que de verdad «se dijo»:
cifras en palabras, acentos perdidos, improvisación, una frase repetida en otra escena, una retoma que quedó en el
corte y una cifra omitida. Le da a cada palabra un tiempo de habla y le suma el error de borde que tienen los
reconocedores de voz (normal, sigma configurable). Corre `montaje.alinear` y compara el inicio de
cada escena con el tiempo real.

    python herramientas/medir_alineacion.py salida_medicion                  # 25 semillas, sigma 40 ms
    python herramientas/medir_alineacion.py salida_medicion --sigma 0.08 --semillas 50
    python tests/medir_alineacion.py --ejemplo montaje/ejemplos

Escribe `medicion.json` y `medicion.md`. Con `--ejemplo` escribe `guion_anclas.json`,
`primer_corte.palabras.json` y `guion_anclas.conocidos.json` (semilla 1) para la ficha de la receta.

Lo que esto NO mide: la precisión de los tiempos que da Whisper en tu equipo. Eso se mide con un video real y sus
tiempos anotados a mano (ver docs/video-plan/T14.md).
"""
from __future__ import annotations

import argparse
import json
import random
import re
import statistics
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

from montaje.alinear import Alineador, desviaciones, resumen  # noqa: E402

# El guion: lo que se planeó decir. `ancla` es la frase con que empieza cada escena.
GUION = {
    "contrato": "escenas/0", "revision": "ejemplo-alineacion-1", "video": "corte.mp4", "tema": "mediana",
    "claims": {"c1": {"texto": "Pedidos de ejemplo (ficticios)", "estado": "aprobado"},
               "c2": {"texto": "Un valor extremo mueve el promedio", "estado": "aprobado"},
               "c3": {"texto": "Cita de George Box", "estado": "verificado"}},
    "escenas": [
        {"id": "e1", "intencion": "apertura", "gancho_ancla": "Un solo pedido mueve el promedio",
         "titulo": "LA MEDIANA", "promesa": "el promedio que no se deja engañar"},
        {"id": "e2", "intencion": "seccion", "ancla": "Empecemos por el problema", "titulo": "EL PROBLEMA"},
        {"id": "e3", "intencion": "cifra", "ancla": "El 73 % de los pedidos queda por debajo del promedio",
         "valor": 73, "sufijo": " %", "claims": ["c1"]},
        {"id": "e4", "intencion": "explicacion", "ancla": "Imagina una taquería que vende tacos todos los días"},
        {"id": "e5", "intencion": "definicion", "ancla": "A ese valor de en medio se le llama mediana",
         "termino": "Mediana", "definicion": "El valor que queda justo en medio cuando ordenas los datos"},
        {"id": "e6", "intencion": "cita", "ancla": "Como decía George Box, todos los modelos están mal",
         "texto": "Todos los modelos están mal, pero algunos son útiles", "autor": "George Box", "claims": ["c3"]},
        {"id": "e7", "intencion": "revelacion", "ancla": "Un solo pedido mueve el promedio",
         "frase": "Un *solo* pedido mueve el promedio", "claims": ["c2"]},
        {"id": "e8", "intencion": "revelacion", "ancla": "Los datos no deciden: te ayudan a decidir",
         "frase": "Los datos no *deciden*: te ayudan a *decidir*", "claims": ["c2"]},
        {"id": "e9", "intencion": "seccion", "ancla": "¿Y qué pasó después?", "titulo": "DESPUÉS"},
        {"id": "e10", "intencion": "cifra", "ancla": "El pedido grande fue de 2,400 pesos", "valor": 2400,
         "prefijo": "$", "claims": ["c1"]},
        {"id": "e11", "intencion": "cierre", "ancla": "La mediana no se deja engañar",
         "frase": "La mediana no se deja *engañar*"},
    ],
}

# Lo que de verdad se dijo, por escena. «|» marca dónde empieza de verdad la escena (en una retoma, la última).
DICHO = {
    "e2": "Bueno, | empecemos por el problema. Cuando sacamos el promedio de algo creemos que vemos lo típico, "
          "y casi nunca es así.",
    "e3": "| El setenta y tres por ciento de los pedidos queda por debajo del promedio. Casi tres de cada cuatro.",
    "e4": "| Imagina, no sé, una taquería que vende tacos todos los días. ¿Y qué pasó después? Eso me preguntaron "
          "en clase. La mayoría pide dos o tres tacos, y de vez en cuando llega alguien con un pedido para toda "
          "la oficina.",
    "e5": "| A ese valor de en medio se le llama la mediana. Ordenas los pedidos y te quedas con el de en medio.",
    "e6": "| Como decia Jorge Box todos los modelos estan mal, pero algunos son útiles.",
    "e7": "Un solo pedido mueve el pro... | Un solo pedido mueve el promedio. Uno solo.",
    "e8": "| Los datos no deciden, te ayudan a decidir. Y eso cambia cómo lees cualquier reporte.",
    "e9": "| ¿Y qué pasó después? La taquería dejó de mirar el promedio y empezó a mirar la mediana.",
    "e10": "| El pedido grande fue de pesos, muchísimo más que los demás.",
    "e11": "| La mediana no se deja engañar. Nos vemos en el siguiente.",
}


def _duracion(palabra: str, r: random.Random) -> float:
    letras = len(re.sub(r"\W", "", palabra))
    return max(0.12, 0.06 + 0.055 * letras) * r.uniform(0.85, 1.15)


def escenario(semilla: int = 1, sigma: float = 0.04) -> tuple[dict, list[dict], dict]:
    """Devuelve (guion, palabras del primer corte, {id: segundo real de inicio})."""
    r = random.Random(semilla)
    guion = json.loads(json.dumps(GUION))
    palabras, conocidos, t = [], {}, 0.4
    for e in guion["escenas"]:
        texto = DICHO.get(e["id"])
        if not texto:
            continue
        for w in texto.split():
            if w == "|":
                conocidos[e["id"]] = round(t, 3)
                continue
            d = _duracion(w, r)
            palabras.append({"palabra": w, "inicio": round(t, 3), "fin": round(t + d, 3)})
            t += d + r.uniform(0.03, 0.09)
            if w.endswith((".", "?", "!", "...", ",")):
                t += r.uniform(0.25, 0.7) if not w.endswith(",") else r.uniform(0.08, 0.2)
        t += r.uniform(0.4, 1.2)
    # error de borde del reconocedor
    previo = 0.0
    for p in palabras:
        a = max(previo, p["inicio"] + r.gauss(0, sigma))
        b = max(a + 0.05, p["fin"] + r.gauss(0, sigma))
        p["inicio"], p["fin"] = round(a, 3), round(b, 3)
        previo = p["inicio"]
    # la apertura toma el gancho de la revelación e7
    conocidos_eval = {k: v for k, v in conocidos.items()}
    return guion, palabras, conocidos_eval


def medir(semillas: int, sigma: float) -> dict:
    todas, estados, revisar = [], {}, {}
    for s in range(1, semillas + 1):
        guion, palabras, conocidos = escenario(s, sigma)
        al = Alineador(guion, palabras)
        _, informe = al.alinear()
        d = desviaciones(informe, conocidos)
        todas += list(d.get("por_escena", {}).values())
        for k, v in resumen(informe).items():
            estados[k] = estados.get(k, 0) + v
        for i in informe:
            if i["estado"] == "revisar":
                revisar[i["id"]] = revisar.get(i["id"], 0) + 1
    orden = sorted(todas)
    p95 = orden[min(len(orden) - 1, int(round(0.95 * (len(orden) - 1))))] if orden else None
    return dict(semillas=semillas, sigma_s=sigma, mediciones=len(todas),
                mediana_ms=round(statistics.median(todas), 1) if todas else None,
                p95_ms=round(p95, 1) if p95 is not None else None, maxima_ms=round(max(todas), 1) if todas else None,
                estados=estados, revisar=revisar, llamadas_a_modelos=0)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("salida", nargs="?")
    ap.add_argument("--semillas", type=int, default=25)
    ap.add_argument("--sigma", type=float, default=0.04, help="error de borde del reconocedor, en segundos")
    ap.add_argument("--ejemplo", help="carpeta donde escribir el ejemplo de la ficha (semilla 1)")
    a = ap.parse_args(argv)
    if a.ejemplo:
        d = Path(a.ejemplo)
        guion, palabras, conocidos = escenario(1, a.sigma)
        (d / "guion_anclas.json").write_text(json.dumps(guion, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        (d / "primer_corte.palabras.json").write_text(json.dumps(palabras, ensure_ascii=False, indent=1) + "\n",
                                                       encoding="utf-8")
        (d / "guion_anclas.conocidos.json").write_text(json.dumps(conocidos, indent=1) + "\n", encoding="utf-8")
        print(f"Ejemplo escrito en {d}")
    if not a.salida:
        return
    salida = Path(a.salida)
    salida.mkdir(parents=True, exist_ok=True)
    filas = [medir(a.semillas, s) for s in sorted({a.sigma, 0.0, 0.08})]
    (salida / "medicion.json").write_text(json.dumps(filas, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    md = ["| Error de borde (sigma) | Escenas medidas | Mediana | p95 | Máxima | Estados |", "|---|---|---|---|---|---|"]
    for f in filas:
        est = ", ".join(f"{k} {v}" for k, v in sorted(f["estados"].items()))
        md.append(f"| {f['sigma_s'] * 1000:.0f} ms | {f['mediciones']} | {f['mediana_ms']} ms | {f['p95_ms']} ms | "
                  f"{f['maxima_ms']} ms | {est} |")
    (salida / "medicion.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
