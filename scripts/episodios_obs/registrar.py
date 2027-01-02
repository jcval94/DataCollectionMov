"""Inscribe el script en las colecciones locales y conserva una copia previa."""
import json
import os
import shutil
from pathlib import Path

destino = Path(os.environ["LOCALAPPDATA"]) / "EpisodiosOBS"
colecciones = Path(os.environ["APPDATA"]) / "obs-studio/basic/scenes"
lua = destino / "episodio.lua"
for archivo in colecciones.glob("*.json"):
    datos = json.loads(archivo.read_text(encoding="utf-8-sig"))
    scripts = datos.setdefault("modules", {}).setdefault("scripts-tool", [])
    if any(Path(item["path"]) == lua for item in scripts):
        continue
    respaldo = destino / "colecciones-previas" / archivo.name
    respaldo.parent.mkdir(exist_ok=True)
    if not respaldo.exists():
        shutil.copy2(archivo, respaldo)
    scripts.append({"path": lua.as_posix(), "settings": {}})
    temporal = archivo.with_suffix(".episodio.tmp")
    temporal.write_text(json.dumps(datos, ensure_ascii=False, indent=2), encoding="utf8")
    temporal.replace(archivo)
