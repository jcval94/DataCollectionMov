"""Lee el paquete del contrato audiovisual común (T13: script.json + media.json) y lo deja listo para alinear y
vincular: escenas en «escenas/0» y medios en «paquete/0». Sin red y sin modelos.

    python -m montaje.contrato_t13 carpeta_paquete -o trabajo/
    python -m montaje.contrato_t13 carpeta_paquete -o trabajo/ --modo draft     # sólo revisar

Primero valida el par con el validador fijado del contrato (`contrato_v1/`, mismas huellas que T12): mismo episodio
y revisión, `script_sha256` igual a los bytes de script.json, claims verificados y de uso editorial, archivos listos
con permiso explícito y hash correcto, y cada cue obligatorio resuelto (por su archivo, su alternativa o su gráfico
inline). Si algo no pasa, no escribe nada y dice por qué.

Escribe en la carpeta de salida:
- `escenas.json` («escenas/0»): ancla y locución para `alinear`, intención y campos editoriales para `intencion`,
  `tiempos.estimado` (y `primer_corte`/`montaje` si el guion ya los trae), claims con su revisión y evidencia, los
  cues de cada escena tal cual, y el gráfico inline como `grafico` (la tabla del guion manda; el CSV sólo la respalda).
- `paquete.json` («paquete/0»): un recurso por cue con archivo, con su id de cue, escena, rol, procedencia, hash,
  offset, alternativa, claims y política de audio (`mute` → sin audio). Las rutas siguen relativas a la carpeta de
  media.json, que `raiz` señala (relativa a paquete.json): si mueves las dos carpetas juntas, sigue funcionando.
- `origen.json`: episodio, revisión y huella del guion de donde salió todo.

Después: `alinear escenas.json corte_cortado.palabras.json -o alineadas.json`, `vincular alineadas.json
paquete.json -o vinculadas.json` e `intencion vinculadas.json -o momentos.json --plan plan.json`.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path

from montaje._base import A, cli, registrar_salida

FICHA = dict(area="Combinaciones", nombre="Leer el paquete del contrato común T13 (script.json + media.json)",
             nivel="Script", diferencial=False,
             resolve="Deja escenas.json y paquete.json; de ahí alinear, vincular, intencion y ejecutar.",
             que="Valida el guion y sus medios con el contrato común y los pasa al formato de las recetas, "
                 "conservando ids de cue, claims, hashes, offsets, alternativas y audio.",
             prueba="../tests/datos/contrato_t13 -o {O}/contrato_t13")

AQUI = Path(__file__).resolve().parents[3] / "shared" / "video_contract"
HUELLAS = {"schema.json": "46d71eb6ab8ea5832acbafb7f922d4e4bd7c05da1ffae248e58fef1a5b06c202",
           "validate.py": "ab40806697ac9ff0feaa94199e8e0649c1e9f2b202d3d00adb121d44c3338422"}
PERMISO = {"authorized": "autorizado", "own": "propio", "public_domain": "dominio_publico", "licensed": "licenciado",
           "uncertain": "incierto", "denied": "denegado"}
TIPO = {"image": "imagen", "video": "video", "data": "datos", "audio": "audio", "unknown": "desconocido"}
ESTADO = {"ready": "listo", "review": "revisar", "missing": "falta"}
EDITORIAL = {"title": "titulo", "promise": "promesa", "value": "valor", "prefix": "prefijo", "suffix": "sufijo",
             "term": "termino", "definition": "definicion", "quote": "texto", "author": "autor", "phrase": "frase",
             "hook_anchor": "gancho_ancla"}


class ErrorContrato(Exception):
    pass


def _sha(ruta: Path) -> str:
    return hashlib.sha256(ruta.read_bytes()).hexdigest()


def validador():
    """El validador fijado del contrato, después de comprobar que nadie lo cambió."""
    for nombre, esperado in HUELLAS.items():
        if hashlib.sha256((AQUI / nombre).read_bytes().replace(b"\r\n", b"\n")).hexdigest() != esperado:
            raise ErrorContrato(f"contrato_v1/{nombre} no es la copia fijada del contrato 1.0.0")
    import importlib.util
    ficha = importlib.util.spec_from_file_location("contrato_video_v1", AQUI / "validate.py")
    validate = importlib.util.module_from_spec(ficha)
    ficha.loader.exec_module(validate)
    return validate


def leer(script_ruta: Path, media_ruta: Path, edit: bool = True) -> tuple[dict, dict, str, dict]:
    v = validador()
    try:
        script, huella = v.load(script_ruta)
        media, _ = v.load(media_ruta)
        if script.get("kind") != "script" or media.get("kind") != "media":
            raise v.ContractError("script.json y media.json invertidos o de otro tipo")
        informe = v.validate_pair(script, media, huella, root=media_ruta.parent.resolve(), edit=edit)
    except v.ContractError as e:
        raise ErrorContrato(str(e)) from None
    return script, media, huella, informe


def adaptar(script: dict, media: dict, huella: str, raiz_medios: Path, salida_dir: Path) -> tuple[dict, dict]:
    claims = {}
    for c in script["claims"]:
        ok = c["status"] == "verified" and c["allowed_use"] == "editorial"
        claims[c["id"]] = dict(texto=c["text"], estado="verificado" if ok else c["status"], revision=c["revision"],
                               evidencia=c["evidence_id"], evidencia_revision=c["evidence_revision"],
                               fuente=c["source"], limitaciones=c["limitations"], uso=c["allowed_use"])
    activos = {a["cue_id"]: a for a in media["assets"]}
    alternativas = {c["alternative_cue_id"] for s in script["scenes"] for c in s["cues"] if c["alternative_cue_id"]}
    escenas, recursos = [], []
    for s in script["scenes"]:
        e = dict(id=s["id"], intencion=s["intention"], ancla=s["anchor"], locucion=s["narration"],
                 proposito=s["visual_purpose"], claims=[c["id"] for c in s["claims"]],
                 tiempos={"estimado": s["times"]["estimated"]}, cues=s["cues"])
        if "first_cut" in s["times"]:
            e["tiempos"]["primer_corte"] = s["times"]["first_cut"]
            if "montage" in s["times"]:
                e["tiempos"]["montaje"] = s["times"]["montage"]
        for k, v in (s.get("editorial") or {}).items():
            e[EDITORIAL[k]] = v
        if "chart" in s:
            e["grafico"] = dict(s["chart"], origen="inline")
        medios, respaldo = [], []
        for c in s["cues"]:
            a = activos.get(c["id"])
            if a is None:
                continue
            r = dict(id=c["id"], escena=s["id"], archivo=a["path"] or "", sha256=a["sha256"],
                     tipo=TIPO[a["kind"]], duracion=a["duration_s"], desde=a["source_offset_s"],
                     uso="evidencia" if c["role"] == "evidence" else "contexto", rol=c["role"],
                     procedencia=a["provenance_kind"], permiso=PERMISO[a["permission"]], estado=ESTADO[a["status"]],
                     licencia=a["license"], credito=a["credit"], fuente=a["source"],
                     audio="permitido" if a["audio_use"] == "authorized" else "no",
                     opcional=not c["required"], alternativa=c["alternative_cue_id"],
                     claims=[x["id"] for x in c["claims"]], proposito=c["purpose"])
            if "offset_s" in c:
                r["intervalo"] = [c["offset_s"], c["offset_s"] + c["duration_s"]]
            recursos.append(r)
            if c["id"] in alternativas:
                continue             # una alternativa sólo entra si su cue principal falla
            if r["tipo"] == "datos":
                respaldo.append(c["id"])        # el CSV respalda el gráfico; no se muestra como medio
            elif r["tipo"] in ("imagen", "video"):
                medios.append(c["id"])
        if medios:
            e["medios"] = medios
        if respaldo:
            if "grafico" in e:
                e["grafico"]["respaldo"] = respaldo
            else:
                e["datos"] = respaldo
        escenas.append(e)
    origen = dict(contrato="adl-video", version=script["schema_version"], episodio=script["episode_id"],
                  revision=script["revision"], idioma=script["language"], sintetico=script["synthetic"],
                  script_sha256=huella, presupuesto=script["budget"])
    doc = {"contrato": "escenas/0", "revision": f"{script['episode_id']}@{script['revision']}", "origen": origen,
           "claims": claims, "escenas": escenas}
    raiz = Path(os.path.relpath(raiz_medios.resolve(), salida_dir.resolve())).as_posix()
    paquete = {"contrato": "paquete/0", "episodio": script["episode_id"], "raiz": raiz, "origen": origen,
               "recursos": recursos}
    return doc, paquete


def main(argv=None):
    a = cli(__doc__, A("carpeta", help="carpeta con script.json y media.json"),
            A("--script"), A("--media"), A("-o", "--salida", default="trabajo"),
            A("--modo", choices=("edit", "draft"), default="edit",
              help="edit exige todo listo para editar (por defecto); draft sólo revisa la estructura"), argv=argv)
    carpeta = Path(a.carpeta)
    script_ruta = Path(a.script) if a.script else carpeta / "script.json"
    media_ruta = Path(a.media) if a.media else carpeta / "media.json"
    try:
        script, media, huella, informe = leer(script_ruta, media_ruta, edit=a.modo == "edit")
    except ErrorContrato as e:
        raise SystemExit(f"✗ El paquete no cumple el contrato T13: {e}")
    print(f"Contrato T13 válido ({a.modo}): {informe['scenes']} escenas, {informe['cues']} cues, "
          f"{informe['ready_assets']} de {informe['assets']} medios listos")
    if informe["unresolved_required"]:
        print("Cues obligatorios sin resolver: " + ", ".join(informe["unresolved_required"]))
    if a.modo == "draft":
        return
    salida = Path(a.salida)
    salida.mkdir(parents=True, exist_ok=True)
    doc, paquete = adaptar(script, media, huella, media_ruta.parent, salida)
    for nombre, datos in (("escenas.json", doc), ("paquete.json", paquete), ("origen.json", doc["origen"])):
        (salida / nombre).write_text(json.dumps(datos, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(registrar_salida(str(salida / nombre)))


if __name__ == "__main__":
    main()
