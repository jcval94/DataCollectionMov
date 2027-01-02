"""Publica la carpeta multimedia del proyecto de Resolve abierto en Windows."""
import hashlib
import json
import os
import re
import sys
import time
from pathlib import Path

BASE = Path(os.environ["LOCALAPPDATA"]) / "EpisodiosOBS"
MEDIA = Path.home() / "Videos" / "Episodios"
CARPETAS = ("grabaciones/obs", "audio", "archivo", "graficos", "proyectos", "exportaciones")


def directorio(nombre, raiz=MEDIA, aliases=None):
    slug = (aliases or {}).get(nombre)
    if slug is None:
        etiqueta = re.sub(r"[^a-z0-9-]+", "-", nombre.casefold()).strip("-")[:64]
        slug = f"{etiqueta}-{hashlib.sha256(nombre.encode()).hexdigest()[:10]}"
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,79}", slug):
        raise ValueError("Identificador de episodio inválido")
    for carpeta in CARPETAS:
        (raiz / slug / carpeta).mkdir(parents=True, exist_ok=True)
    return raiz / slug / CARPETAS[0]


def registrar(proyecto, episodio, base=BASE, raiz=MEDIA):
    """Hace que otra versión del proyecto grabe en la carpeta de un episodio que ya existe."""
    if not (raiz / episodio).is_dir():
        raise ValueError(f"No existe el episodio {episodio}")
    archivo = base / "episodios.json"
    aliases = json.loads(archivo.read_text(encoding="utf-8-sig")) if archivo.exists() else {}
    if aliases.get(proyecto, episodio) != episodio:
        raise ValueError(f"{proyecto} ya apunta a {aliases[proyecto]}")
    aliases[proyecto] = episodio
    base.mkdir(parents=True, exist_ok=True)
    temporal = archivo.with_suffix(".tmp")
    temporal.write_text(json.dumps(aliases, ensure_ascii=False, indent=2), encoding="utf8")
    temporal.replace(archivo)


def observar():
    api = Path(os.environ["PROGRAMDATA"]) / "Blackmagic Design/DaVinci Resolve/Support/Developer/Scripting/Modules"
    sys.path.insert(0, str(api))
    os.environ.setdefault("RESOLVE_SCRIPT_LIB", str(Path(os.environ["ProgramFiles"]) / "Blackmagic Design/DaVinci Resolve/fusionscript.dll"))
    import DaVinciResolveScript as resolve
    BASE.mkdir(parents=True, exist_ok=True)
    destino = BASE / "actual.txt"
    temporal = BASE / f"{os.getpid()}.tmp"
    while True:
        try:
            app = resolve.scriptapp("Resolve")
            proyecto = app.GetProjectManager().GetCurrentProject() if app else None
            if proyecto:
                archivo = BASE / "episodios.json"
                aliases = json.loads(archivo.read_text(encoding="utf-8-sig")) if archivo.exists() else {}
                ruta = directorio(proyecto.GetName(), aliases=aliases)
                temporal.write_text(f"{int(time.time())}\n{ruta.as_posix()}\n", encoding="utf8")
                temporal.replace(destino)
        except (AttributeError, OSError, RuntimeError, ValueError):
            pass  # Una conexión que se cierra puede volver en el siguiente ciclo.
        time.sleep(3)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--registrar"] and len(sys.argv) == 4:
        registrar(sys.argv[2], sys.argv[3])
    else:
        observar()
