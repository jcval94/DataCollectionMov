"""La votación a ciegas: página, clave sellada y lectura de los votos de JC.

La página no lleva ninguna pista de origen. La clave se queda en la carpeta de trabajo y afuera solo sale su huella, para
poder probar después de votar que nadie la cambió.
"""
import json
import random
import secrets
import shutil
from pathlib import Path

from .comun import PAQUETE, ErrorEmpaque, canonico, escribir_json, huella, leer_json
from .entrada import abrir
from .pedidos import ESTILOS

RONDAS = ("titulos", "miniaturas")
CLIC = ("si", "tal vez", "no")


class SinEleccion(ErrorEmpaque):
    """JC votó, pero no se quedó con una."""


def _piezas_titulos(carpeta):
    """Cada par con su imagen: en YouTube nadie ve el título solo (JC, 26 dic 2026)."""
    r, b = leer_json(carpeta / "revision.json"), leer_json(carpeta / "bocetos/bocetos.json")
    bocetos = {p["id"]: p for p in b["piezas"]}
    pares = [(o, p) for o in ("sistema", "base") for p in r["elegidos"][o]]
    malas = [p["id"] for _, p in pares if p["id"] not in bocetos or bocetos[p["id"]]["errores"]]
    if malas or b["errores"]:
        raise ErrorEmpaque(f"no se votan opciones sin imagen o con errores: {', '.join(malas) or b['errores'][0]}")
    return [({"titulo": p["titulo"], "texto": p["texto"], "jpg": carpeta / "bocetos" / bocetos[p["id"]]["jpg"]},
             {"origen": o, "id": p["id"], "estilo": bocetos[p["id"]]["estilo"]}, bocetos[p["id"]].get("fotos")) for o, p in pares]


def _piezas_miniaturas(carpeta):
    r = leer_json(carpeta / "piezas/piezas.json")
    malas = [p["id"] for p in r["piezas"] if p["errores"]]
    if malas:
        raise ErrorEmpaque(f"no se votan piezas con errores: {', '.join(malas)}")
    return [({"titulo": r["titulo"], "texto": r["texto"], "jpg": carpeta / "piezas" / p["jpg"]},
             {"origen": "base" if p["estilo"] == "senal" else "sistema", "id": p["id"], "estilo": p["estilo"]}, p.get("fotos")) for p in r["piezas"]]


def armar(carpetas, ronda, destino, semilla=None, rehacer=False):
    """Escribe la página en `destino` y una clave por episodio. Devuelve {episodio: huella de la clave}.

    No pisa una clave que ya existe: si la página ya se publicó, sus votos dejarían de poder abrirse. Con `rehacer` la
    anterior se guarda aparte."""
    if ronda not in RONDAS:
        raise ErrorEmpaque(f"ronda desconocida «{ronda}»; usa {' o '.join(RONDAS)}")
    destino, azar = Path(destino), random.Random(semilla) if semilla is not None else random.SystemRandom()
    destino.mkdir(parents=True, exist_ok=True)
    episodios, huellas, creditos, vuelta = [], {}, set(), 1
    for carpeta in map(Path, carpetas):
        entrada, _ = abrir(carpeta)
        if (carpeta / f"votos_{ronda}.json").exists():
            raise ErrorEmpaque(f"{entrada['episodio']} ya tiene votos de {ronda}: no se arma otra votación encima")
        previa = carpeta / f"clave_{ronda}.json"
        if previa.exists():
            if not rehacer:
                raise ErrorEmpaque(f"{entrada['episodio']} ya tiene una votación de {ronda} armada; usa --rehacer si esa página no se va a votar")
            previa.replace(carpeta / f"clave_{ronda}_{huella(previa.read_bytes())[:8]}.json")
        piezas = (_piezas_titulos if ronda == "titulos" else _piezas_miniaturas)(carpeta)
        azar.shuffle(piezas)
        visibles, clave = [], {}
        for visible, origen, fotos in piezas:
            creditos |= {f"{f['autor']} ({f['licencia']})" for f in fotos or []}
            pid = "p" + (f"{azar.getrandbits(32):08x}" if semilla is not None else secrets.token_hex(4))
            if "jpg" in visible:
                shutil.copyfile(visible.pop("jpg"), destino / f"{pid}.jpg")
                visible["imagen"] = f"{pid}.jpg"
            visibles.append({"id": pid, **visible})
            clave[pid] = origen
        sellada = {"episodio": entrada["episodio"], "ronda": ronda, "entrada_sha256": entrada["sha256"],
                   "sal": f"{azar.getrandbits(128):032x}", "piezas": clave}
        escribir_json(carpeta / f"clave_{ronda}.json", sellada)
        huellas[entrada["episodio"]] = huella(canonico(sellada))
        episodios.append({"id": entrada["episodio"], "canal": entrada["canal"], "piezas": visibles})
        if (carpeta / "arrastre.json").is_file():
            vuelta = max(vuelta, leer_json(carpeta / "arrastre.json")["ronda"])
    datos = json.dumps({"ronda": ronda, "episodios": episodios, "creditos": sorted(creditos), "vuelta": vuelta}, ensure_ascii=False).replace("<", "\\u003c")
    pagina = (PAQUETE / "plantillas/votacion.html").read_text("utf-8").replace("/*DATOS*/", datos)
    (destino / "index.html").write_text(pagina, "utf-8")
    escribir_json(destino.parent / f"{destino.name}_huellas.json", huellas)
    return huellas


def leer_votos(crudo):
    """Acepta {votos: {id: {...}}, eleccion: {...}} o las listas de documentos tal como salen de la base de la página."""
    def tabla(x):
        if isinstance(x, dict) and isinstance(x.get("docs"), list):
            x = x["docs"]
        if isinstance(x, dict):
            return x
        return {d["id"]: d.get("data", {k: v for k, v in d.items() if k != "id"}) for d in x}
    return tabla(crudo.get("votos", {})), tabla(crudo.get("eleccion", {}))


def abrir_votos(carpeta, ronda):
    """Junta los votos con la clave. No completa lo que JC dejó vacío."""
    carpeta = Path(carpeta)
    entrada, _ = abrir(carpeta)
    clave = leer_json(carpeta / f"clave_{ronda}.json")
    if clave["entrada_sha256"] != entrada["sha256"]:
        raise ErrorEmpaque("la clave es de otra versión del guion")
    votos, eleccion = leer_votos(leer_json(carpeta / f"votos_{ronda}.json"))
    elegida = (eleccion.get(entrada["episodio"]) or {}).get("pieza")
    deducida = False
    if not elegida:
        sies = [p for p in clave["piezas"] if (votos.get(p) or {}).get("clic") == "si"]
        deducida = len(sies) == 1 and all((votos.get(p) or {}).get("clic") for p in clave["piezas"])
        if not deducida:
            raise SinEleccion(f"JC todavía no elige en {entrada['episodio']}" + (f"; dijo que sí a {len(sies)}" if len(sies) > 1 else ""))
        elegida = sies[0]
    if elegida != "ninguna" and elegida not in clave["piezas"]:
        raise ErrorEmpaque(f"la pieza elegida ({elegida}) no es de esta votación")
    filas = []
    for pid, origen in clave["piezas"].items():
        v = votos.get(pid) or {}
        if v.get("clic") not in (None, "", *CLIC):
            raise ErrorEmpaque(f"voto que no entiendo en {pid}: {v['clic']}")
        nota = v.get("nota")
        if nota is not None and not (isinstance(nota, (int, float)) and 0 <= nota <= 10):
            raise ErrorEmpaque(f"nota fuera de 0 a 10 en {pid}: {nota}")
        filas.append({**origen, "pieza": pid, "clic": v.get("clic") or None, "nota": nota, "motivo": v.get("motivo") or None})
    ganador = clave["piezas"].get(elegida)
    return {"episodio": entrada["episodio"], "ronda": ronda, "clave_sha256": huella(canonico(clave)),
            "gana": ganador["origen"] if ganador else "ninguna", "elegida": ganador, "deducida": deducida, "votos": filas,
            "estilos": ESTILOS,
            "motivo": (eleccion.get(entrada["episodio"]) or {}).get("motivo") or None}
