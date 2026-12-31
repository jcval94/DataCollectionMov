"""Congela lo que entra: qué guion, qué versión, qué se puede prometer y qué no."""
import shutil
from pathlib import Path

from .comun import ErrorEmpaque, duracion, escribir_json, huella, leer_guion, leer_json

MODOS = ("pregunta", "afirmacion")


def _limites_de_plan(ruta):
    """Lo que AI-News-Daily prohíbe afirmar (episode_plan.json → claim_ledger[].prohibited_claims)."""
    return [frase for c in leer_json(ruta).get("claim_ledger", []) for frase in c.get("prohibited_claims", [])]


def congelar(ruta_guion, carpeta, ficha=None, episodio=None, modo=None, plan=None):
    """Copia el guion a la carpeta de trabajo y escribe entrada.json. Falla si el guion no es el que dice la ficha."""
    ruta_guion, carpeta = Path(ruta_guion), Path(carpeta)
    ficha = dict(leer_json(ficha)) if ficha else {}
    datos = ruta_guion.read_bytes()
    sha = huella(datos)
    if ficha.get("sha256", sha) != sha:
        raise ErrorEmpaque(f"{ruta_guion.name} cambió: la ficha espera {ficha['sha256'][:12]}… y es {sha[:12]}…. "
                           "Revisa el cambio y actualiza la ficha antes de seguir.")
    g = leer_guion(ruta_guion, ficha.get("lectura"))
    borradores = [c for c, v in g.claims.items() if v.get("estado", "borrador") != "verificado"]
    modo = modo or ficha.get("modo") or ("pregunta" if borradores or not g.claims else "afirmacion")
    if modo not in MODOS:
        raise ErrorEmpaque(f"modo desconocido «{modo}»; usa {' o '.join(MODOS)}")
    episodio = episodio or ficha.get("episodio") or g.meta.get("episodio") or ruta_guion.stem
    # Una nueva revisión nunca debe heredar opciones, elecciones ni claves viejas.
    if (carpeta / "entrada.json").is_file():
        anterior = leer_json(carpeta / "entrada.json")
        if (anterior["sha256"], anterior["episodio"], anterior.get("lectura")) != (sha, episodio, ficha.get("lectura")):
            raise ErrorEmpaque("la carpeta ya contiene otra revisión; usa una carpeta nueva y conserva los votos anteriores")
    if carpeta.is_dir() and any(p.name not in {"entrada.json", f"guion{ruta_guion.suffix}"} for p in carpeta.iterdir()):
        raise ErrorEmpaque("la carpeta ya tiene una ronda; usa seguir o una carpeta nueva, no nuevo")
    carpeta.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ruta_guion, carpeta / f"guion{ruta_guion.suffix}")
    entrada = {
        "episodio": episodio, "canal": ficha.get("canal", ""), "repo": ficha.get("repo"), "commit": ficha.get("commit"),
        "ruta": ficha.get("ruta", ruta_guion.name), "sha256": sha, "archivo": f"guion{ruta_guion.suffix}",
        "estado": ficha.get("estado", "borrador"), "lectura": ficha.get("lectura"), "modo": modo, "duracion_s": duracion(g),
        "afirmaciones_en_borrador": borradores, "vetos": ficha.get("vetos", []),
        "cuidados": ficha.get("cuidados", []) + (_limites_de_plan(plan) if plan else []),
        "sin_humor": ficha.get("sin_humor", []),
    }
    escribir_json(carpeta / "entrada.json", entrada)
    return entrada


def abrir(carpeta):
    """entrada.json y su guion, comprobando que nadie cambió la copia."""
    carpeta = Path(carpeta)
    if not (carpeta / "entrada.json").is_file():
        raise ErrorEmpaque(f"{carpeta} no tiene entrada.json; empieza con `empaque.py nuevo`")
    entrada = leer_json(carpeta / "entrada.json")
    copia = carpeta / entrada["archivo"]
    if huella(copia.read_bytes()) != entrada["sha256"]:
        raise ErrorEmpaque(f"{copia.name} cambió dentro de la carpeta de trabajo; vuelve a correr `nuevo`")
    return entrada, leer_guion(copia, entrada.get("lectura"))
