"""Lo que el planificador usaba del editor: argumentos, palabras y gancho. Sin video, sin red, sin instalar nada."""

import argparse
import json
import math
import subprocess
from pathlib import Path
from types import SimpleNamespace


def A(*nombres, **opciones):
    return nombres, opciones


def cli(doc, *args_spec, argv=None):
    p = argparse.ArgumentParser(description=(doc or "").strip().split("\n\n")[0], epilog=doc,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    for nombres, opciones in args_spec:
        p.add_argument(*((nombres,) if isinstance(nombres, str) else nombres), **opciones)
    return p.parse_args(argv)


def registrar_salida(ruta):
    """En el editor avisa a Resolve. Aquí no hay editor."""
    return ruta


def correr(main):
    main()


def info(ruta):
    """Solo la duración, con ffprobe si está instalado. Medir medios es trabajo del editor."""
    r = subprocess.run(["ffprobe", "-v", "error", "-show_format", "-of", "json", str(ruta)],
                       capture_output=True, text=True, check=True)
    return SimpleNamespace(duracion=float(json.loads(r.stdout)["format"].get("duration", 0)))


def cargar_palabras(ruta) -> list[dict]:
    """Lee palabras con tiempos: [{'palabra'|'word', 'inicio'|'start', 'fin'|'end'}].

    Acepta el JSON de faster-whisper (segments[].words[]) o una lista plana.
    """
    d = json.loads(Path(ruta).read_text(encoding="utf-8"))
    if isinstance(d, dict) and ("segmentos" in d or "conservar" in d):
        raise ValueError("Los tiempos del original no sirven para el primer corte. "
                         "Usa el archivo *_cortado.palabras.json generado por harness.")
    if isinstance(d, dict) and "segments" in d:
        d = [w for s in d["segments"] for w in s.get("words", [])]
    out = []
    for w in d:
        out.append({"palabra": (w.get("palabra") or w.get("word") or "").strip(),
                    "inicio": float(w.get("inicio", w.get("start"))),
                    "fin": float(w.get("fin", w.get("end")))})
    return out


def validar_gancho(desde, hasta, total=None):
    if not (math.isfinite(desde) and math.isfinite(hasta) and 0 <= desde < hasta):
        raise ValueError("El gancho necesita 0 <= desde < hasta.")
    if total is not None and hasta > total + 1e-6:
        raise ValueError("El gancho termina fuera del primer corte.")
    return hasta - desde


def desplazar(palabras, segundos):
    return [dict(p, inicio=p["inicio"] + segundos, fin=p["fin"] + segundos) for p in palabras]
