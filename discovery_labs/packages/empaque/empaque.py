"""Del guion al título y la miniatura, a ciegas y sin gastar.

    python discovery_labs/packages/empaque/empaque.py nuevo guion.md CARPETA [--ficha pilotos/x.json]
    python discovery_labs/packages/empaque/empaque.py seguir CARPETA [--modelo "COMANDO"] [--corpus titulos.csv]
    python discovery_labs/packages/empaque/empaque.py revisar CARPETA
    python discovery_labs/packages/empaque/empaque.py votar titulos CARPETA [CARPETA ...] -o PAGINA
    python discovery_labs/packages/empaque/empaque.py aprender CARPETA [CARPETA ...]
    python discovery_labs/packages/empaque/empaque.py gustos
    python discovery_labs/packages/empaque/empaque.py ronda CARPETA
    python discovery_labs/packages/empaque/empaque.py fotos buscar "faro de noche"
    python discovery_labs/packages/empaque/empaque.py fotos registrar ID ARCHIVO --autor … --licencia … --pagina …
    python discovery_labs/packages/empaque/empaque.py bocetar CARPETA
    python discovery_labs/packages/empaque/empaque.py dibujar CARPETA
    python discovery_labs/packages/empaque/empaque.py estado CARPETA [CARPETA ...]
    python discovery_labs/packages/empaque/empaque.py entregar CARPETA
    python discovery_labs/packages/empaque/empaque.py respaldar CARPETA -o respaldo.json
    python discovery_labs/packages/empaque/empaque.py recuperar respaldo.json guion.md CARPETA
    python discovery_labs/packages/empaque/empaque.py demo CARPETA

`seguir` hace todo lo que no necesita criterio y dice a quién le toca lo siguiente. Salidas: 0 terminado o avanzó, 2 hay que
corregir algo, 3 le toca a alguien. Solo `fotos bajar` usa red. Solo llama a un modelo si le das el comando.
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from adl_empaque import entrada, fotos, proceso, rondas, votacion  # noqa: E402
from adl_empaque.comun import PAQUETE, ErrorEmpaque, escribir_json, leer_json  # noqa: E402


def _seguir(carpeta, modelo, corpus):
    hechos, sigue = proceso.seguir(carpeta, modelo, corpus)
    for h in hechos:
        print(f"  hecho: {h}")
    print(f"{Path(carpeta).name} · le toca a {sigue['quien']}: {sigue['que']}")
    for a in sigue["archivos"]:
        print(f"  {a}")
    return 0 if sigue["quien"] == "nadie" else 3


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="orden", required=True)
    x = s.add_parser("nuevo")
    x.add_argument("guion")
    x.add_argument("carpeta")
    x.add_argument("--ficha", help="versión, vetos y cuidados del episodio (pilotos/*.json)")
    x.add_argument("--episodio")
    x.add_argument("--modo", choices=entrada.MODOS)
    x.add_argument("--plan", help="episode_plan.json de AI-News-Daily: agrega lo que prohíbe afirmar")
    x = s.add_parser("seguir")
    x.add_argument("carpeta")
    x.add_argument("--modelo", help="comando que recibe el pedido por la entrada estándar y devuelve JSON")
    x.add_argument("--corpus", help="latest_title_metrics.csv de ytb_history, para detectar copias")
    x = s.add_parser("revisar")
    x.add_argument("carpeta")
    x.add_argument("--corpus")
    x = s.add_parser("votar")
    x.add_argument("ronda", choices=votacion.RONDAS)
    x.add_argument("carpetas", nargs="+")
    x.add_argument("-o", "--salida", required=True)
    x.add_argument("--rehacer", action="store_true", help="arma otra aunque ya exista una clave (la anterior se aparta)")
    x = s.add_parser("aprender", help="pasa los votos de JC a gustos.json")
    x.add_argument("carpetas", nargs="+")
    s.add_parser("gustos", help="lo que ha funcionado hasta hoy")
    x = s.add_parser("ronda", help="archiva la ronda votada y prepara otra")
    x.add_argument("carpeta")
    x = s.add_parser("fotos", help="buscar, registrar y revisar fotos reales").add_subparsers(dest="accion", required=True)
    y = x.add_parser("buscar")
    y.add_argument("tema")
    x.add_parser("revisar")
    x.add_parser("bajar", help="trae de su página las que falten; usa red")
    y = x.add_parser("registrar")
    y.add_argument("id")
    y.add_argument("archivo")
    for campo in ("autor", "licencia", "pagina"):
        y.add_argument(f"--{campo}", required=True)
    for campo in ("imagen", "cuidado"):
        y.add_argument(f"--{campo}", default="")
    y.add_argument("--borde", action="store_true", help="quita el marco oscuro de una captura")
    for nombre in ("bocetar", "dibujar", "entregar", "demo"):
        x = s.add_parser(nombre)
        x.add_argument("carpeta")
        if nombre == "entregar":
            x.add_argument("-o", "--salida")
    x = s.add_parser("respaldar")
    x.add_argument("carpeta")
    x.add_argument("-o", "--salida", required=True)
    x = s.add_parser("recuperar")
    x.add_argument("respaldo")
    x.add_argument("guion")
    x.add_argument("carpeta")
    x = s.add_parser("estado")
    x.add_argument("carpetas", nargs="+")
    a = p.parse_args(argv)
    try:
        return _correr(a)
    except (ErrorEmpaque, FileNotFoundError) as error:
        print(f"ALTO: {error}", file=sys.stderr)
        return 2


def _correr(a):
    if a.orden == "nuevo":
        e = entrada.congelar(a.guion, a.carpeta, a.ficha, a.episodio, a.modo, a.plan)
        print(f"{e['episodio']} congelado: SHA-256 {e['sha256'][:12]}…, modo {e['modo']}, {len(e['vetos'])} vetos y {len(e['cuidados'])} cuidados")
        return 0
    if a.orden == "seguir":
        return _seguir(a.carpeta, a.modelo, a.corpus)
    if a.orden == "revisar":
        r, errores = proceso.revisar_titulos(a.carpeta, a.corpus)
        for grupo in ("sistema", "base"):
            print(f"[{grupo}]")
            for f in r[grupo]:
                print(f"  {'NO' if f['errores'] else 'ok'} {f['id']} «{f['titulo']}» | {f['texto']}")
                for t in f["errores"]:
                    print(f"       error: {t}")
                for t in f["avisos"]:
                    print(f"       aviso: {t}")
        for t in r["angulos"]:
            print(f"  ángulos: {t}")
        if r["elegidos"]:
            print("Van a votación: " + ", ".join(x["id"] for g in ("sistema", "base") for x in r["elegidos"][g]))
        return 0 if r["elegidos"] else 2
    if a.orden == "votar":
        for episodio, sha in votacion.armar(a.carpetas, a.ronda, a.salida, rehacer=a.rehacer).items():
            print(f"{episodio}: huella de la clave {sha}")
        print(f"Publica {Path(a.salida) / 'index.html'} como página privada con base de datos.")
        return 0
    if a.orden == "aprender":
        for c in a.carpetas:
            print(f"{Path(c).name}: {len(rondas.aprender(c))} votos anotados en gustos.json")
        print(rondas.en_palabras(rondas.cargar()))
        return 0
    if a.orden == "gustos":
        print(rondas.en_palabras(rondas.cargar()) or "Todavía no hay votos ni pedidos anotados.")
        return 0
    if a.orden == "ronda":
        n, votados = rondas.nueva(a.carpeta)
        print(f"Ronda {n - 1} archivada. Vuelven a servir: " + (", ".join(v["id"] for v in votados if v["clic"] != "no") or "ninguna"))
        return _seguir(a.carpeta, None, None)
    if a.orden == "fotos":
        return _fotos(a)
    if a.orden in ("bocetar", "dibujar"):
        from adl_empaque import dibujo
        r = getattr(dibujo, a.orden)(a.carpeta)
        for x in r["piezas"]:
            print(f"  {'NO' if x['errores'] else 'ok'} {x['id']} {x['jpg'] or x['svg']}" + "".join(f"\n       {t}" for t in x["errores"] + x["avisos"]))
        for t in r["errores"] + r["avisos"]:
            print(f"  {t}")
        return 2 if r["errores"] or any(x["errores"] for x in r["piezas"]) else 0
    if a.orden == "estado":
        for c in a.carpetas:
            print(Path(c).name)
            for k, v in proceso.criterios(c).items():
                print(f"  {'?' if v is None else 'sí' if v else 'NO'}  {k}")
        return 0
    if a.orden == "respaldar":
        escribir_json(a.salida, proceso.respaldar(a.carpeta))
        print(f"Respaldo en {a.salida}. Trae la clave: no lo subas al repo.")
        return 0
    if a.orden == "recuperar":
        print("Recuperado: " + ", ".join(proceso.recuperar(leer_json(a.respaldo), a.guion, a.carpeta)))
        return 0
    if a.orden == "entregar":
        destino, copiados = proceso.entregar(a.carpeta, a.salida)
        print(f"{len(copiados)} archivos en {destino}. Revísalos antes de subirlos: el repo es público.")
        return 0
    return _demo(Path(a.carpeta))


def _fotos(a):
    if a.accion == "buscar":
        print("Lee la licencia en la página de cada foto antes de bajarla:\n" + "\n".join(fotos.buscar(a.tema)))
        return 0
    if a.accion == "bajar":
        r = fotos.bajar()
        print("\n".join(f"  {i}: {m}" for i, m in r.items()) or "No falta ninguna.")
        return 2 if any(m != "ok" for m in r.values()) else 0
    if a.accion == "registrar":
        ruta, medida = fotos.registrar(a.id, a.archivo, a.autor, a.licencia, a.pagina, a.imagen, a.cuidado, a.borde)
        print(f"{a.id}: {medida[0]}×{medida[1]}, anotada en recursos.json. El archivo se queda en {ruta.parent}, fuera de Git.")
        return 0
    malas = 0
    for i, r in fotos.registro().items():
        e, aqui = fotos.problemas(r), (fotos.carpeta() / r["archivo"]).is_file()
        malas += bool(e)
        print(f"  {'NO' if e else 'ok'} {i} · {r['autor']} · {r['licencia']}{'' if aqui else ' · hay que volver a bajarla'}" + "".join(f"\n       {x}" for x in e))
    return 2 if malas else 0


def _demo(carpeta):
    """El proceso completo con un episodio inventado, incluidas las dos votaciones de mentira. Sirve de prueba y de ejemplo."""
    ejemplo = PAQUETE / "ejemplos/inventado"
    entrada.congelar(ejemplo / "guion.md", carpeta, ejemplo / "ficha.json")
    for n in ("propuestas.json", "base.json", "bocetos.json"):
        (carpeta / n).write_bytes((ejemplo / n).read_bytes())
    _seguir(carpeta, None, None)
    _votar_de_mentira(carpeta, "titulos")
    for n in ("fichas.json", "lecturas.json", "rubrica.json"):
        (carpeta / n).write_bytes((ejemplo / n).read_bytes())
    _seguir(carpeta, None, None)
    _votar_de_mentira(carpeta, "miniaturas")
    return _seguir(carpeta, None, None)


def _votar_de_mentira(carpeta, ronda):
    clave = leer_json(carpeta / f"clave_{ronda}.json")
    primera = next(k for k, v in clave["piezas"].items() if v["id"] in ("a1", "m-a"))
    escribir_json(carpeta / f"votos_{ronda}.json", {"votos": {k: {"clic": "tal vez", "nota": 5, "motivo": "voto inventado para la demo"} for k in clave["piezas"]},
                                                    "eleccion": {clave["episodio"]: {"pieza": primera, "motivo": "inventado"}}})


if __name__ == "__main__":
    sys.exit(main())
