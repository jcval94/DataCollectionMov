"""Vincula el paquete de medios con las escenas alineadas: fotos, clips, gráficos desde datos y créditos, cada uno en
su intervalo del primer corte. Sin red y sin modelos.

    python -m montaje.vincular escenas.json paquete.json -o escenas_vinculadas.json
    python -m montaje.vincular escenas.json library.json --episodio multimedia/2026-12-30 -o ...

Entra:
- `escenas.json`: las escenas con `tiempos.primer_corte` (lo deja `alinear`) y, si quieres, `medios: [ids]`.
- `paquete.json`: «paquete/0» (docs/CONTRATO_PAQUETE.md), el que deja `contrato_t13` desde el paquete de T12
  (script.json + media.json) o uno escrito a mano. El `library.json` de T06 sólo sirve para revisar: no da permisos.

Sale el mismo documento de escenas con:
- `recursos`: los medios que pasaron las comprobaciones, con la ruta relativa a la salida (lo que lee `intencion`).
- `insertos` en cada escena: qué foto o clip se ve, de qué segundo a qué segundo del primer corte, desde qué segundo
  del clip, cómo se ajusta y con qué crédito. `intencion` los vuelve el momento «inserto» de `armar`.
- `grafico.tabla` hecha desde el CSV del paquete cuando la escena trae `grafico.datos`.
- `creditos`: la lista para la pantalla final, sin repetidos.
- `<salida>.vinculos.json`: procedencia de cada intervalo (archivo, sha256, licencia, autor, fuente) y cada decisión.

Reglas (iguales para todos los medios):
- El archivo tiene que estar dentro de la carpeta del paquete, existir y dar el sha256 escrito. Sin sha256 escrito,
  la evidencia se bloquea y el contexto entra con aviso.
- Permiso válido (autorizado, propio, dominio_publico, licenciado) y estado listo; licencia escrita; si la licencia
  pide atribución, autor y licencia para el crédito.
- Un clip tiene que durar lo que se va a ver. El audio del clip no se usa salvo `audio: "permitido"` y `volumen`.
- Si un medio falla se prueba su `alternativa` (como en el contrato T13: opcional, del mismo uso y sin otra
  alternativa; una evidencia sólo se cambia por otra evidencia). Sin alternativa que sirva, un medio opcional se deja
  fuera y uno obligatorio o una evidencia bloquean la escena. Una evidencia de stock no sirve.
- READY_FOR_LOCAL_EDIT de T06 no es permiso: con library.json nada se usa; hace falta el paquete de T12.
- Un gráfico desde datos (`grafico.datos`, paquete/0) usa los valores del CSV tal cual; si la escena es una cifra y su
  `valor` no está en los datos, se bloquea. Con el contrato T13 la tabla del guion manda: el CSV (`grafico.respaldo`)
  se comprueba y queda en la procedencia, sin mostrarse.
"""
from __future__ import annotations

import csv
import hashlib
import json
import os
from pathlib import Path

from montaje._base import A, cli, registrar_salida

FICHA = dict(area="Combinaciones", nombre="Vincular medios, gráficos y créditos a las escenas (paquete → escenas)",
             nivel="Script", diferencial=True,
             resolve="Deja escenas con insertos y créditos; de ahí intencion, armar y ejecutar.",
             que="Cada foto, clip o tabla del paquete queda en su intervalo del primer corte, con su crédito y su "
                 "procedencia; un hash distinto o un permiso quitado bloquean la evidencia.",
             prueba="montaje/ejemplos/vincular/escenas.json "
                    "montaje/ejemplos/vincular/paquete.json -o {O}/escenas_vinculadas.json")

CONTRATO = "paquete/0"
PERMISOS = {"autorizado", "propio", "dominio_publico", "licenciado"}
LISTO = {"listo", "ready_for_local_edit"}
IMAGEN = (".png", ".jpg", ".jpeg", ".webp", ".bmp")
VIDEO = (".mp4", ".mov", ".mkv", ".webm", ".m4v")
DUR_IMAGEN = 4.0          # cuánto se ve una foto si la escena no dice otra cosa
DUR_MIN = 1.5             # menos que esto no se alcanza a ver
ARRANQUE = 0.3            # el primer inserto entra un instante después de que empieza la escena
NOMBRE_TIPO = {"imagen": "Imagen", "video": "Video", "datos": "Datos"}


class Bloqueo(Exception):
    pass


def sha256(ruta: Path) -> str:
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def duracion_video(ruta: Path) -> float | None:
    from montaje._base import info
    try:
        return info(str(ruta)).duracion
    except Exception:
        return None


# ---------- paquete ----------

def desde_biblioteca(lib: dict) -> dict:
    """library.json de la biblioteca de edición de AI-News-Daily (T06) → paquete/0, sólo para revisar cobertura.
    READY_FOR_LOCAL_EDIT de T06 es un dictamen técnico, no un permiso de uso: ningún recurso sale con permiso (se
    bloquea con ese motivo). Para editar, exporta el paquete con T12 y léelo con `contrato_t13`."""
    recursos = []
    for c in lib.get("cues", []):
        d = c.get("details") or {}
        listo = c.get("status") == "READY_FOR_LOCAL_EDIT"
        recursos.append(dict(
            id=c["cue_id"], archivo=c.get("file") or "", sha256=d.get("sha256"),
            tipo="video" if d.get("kind") == "video" else "imagen", duracion=d.get("duration_seconds"),
            ancho=d.get("width"), alto=d.get("height"),
            uso="evidencia" if c.get("visual_role") == "evidence" or c.get("evidence_ids") else "contexto",
            permiso="sin_decision_t12", estado="listo" if listo else str(c.get("status", "")).lower(),
            licencia=c.get("license") or "", autor=c.get("creator") or "", proveedor=c.get("provider") or "",
            fuente=c.get("source_url") or "", requiere_atribucion=bool(c.get("requires_attribution")),
            audio="no", opcional=c.get("visual_role") != "evidence", problemas=c.get("problems") or []))
    return {"contrato": CONTRATO, "origen": "biblioteca T06", "recursos": recursos}


def cargar_paquete(ruta: Path, episodio: Path | None) -> tuple[dict, Path]:
    d = json.loads(ruta.read_text(encoding="utf-8"))
    if "cues" in d and "contrato" not in d:
        if not episodio:
            raise SystemExit("Para leer library.json di la carpeta del episodio con --episodio.")
        return desde_biblioteca(d), episodio.resolve()
    if d.get("contrato") != CONTRATO:
        raise SystemExit(f"{ruta.name}: no es un paquete «{CONTRATO}» ni un library.json de T06.")
    if episodio:
        return d, episodio.resolve()
    return d, (ruta.parent / d.get("raiz", ".")).resolve()


# ---------- vinculador ----------

class Vinculador:
    def __init__(self, escenas: dict, paquete: dict, raiz: Path, salida_dir: Path):
        self.doc = escenas
        self.raiz = raiz
        self.salida_dir = salida_dir
        self.items = {}
        for r in paquete.get("recursos", []):
            if r.get("id") in self.items:
                raise SystemExit(f"El paquete repite el id «{r.get('id')}».")
            self.items[r["id"]] = r
        self.decisiones: list[dict] = []
        self.bloqueos: list[str] = []
        self.avisos: list[str] = []
        self.procedencia: list[dict] = []
        self.creditos: list[str] = []
        self._revisados: dict[str, tuple[Path | None, str]] = {}

    # --- comprobaciones de un medio
    def revisar(self, rid: str) -> tuple[Path | None, str]:
        """Devuelve (ruta, '') si sirve o (None, motivo)."""
        if rid in self._revisados:
            return self._revisados[rid]
        r = self.items.get(rid)
        res = (None, f"«{rid}» no está en el paquete") if r is None else self._revisar(r)
        self._revisados[rid] = res
        return res

    def _revisar(self, r: dict) -> tuple[Path | None, str]:
        archivo = str(r.get("archivo") or "")
        if not archivo or "://" in archivo:
            return None, "no es un archivo local"
        ruta = (self.raiz / archivo).resolve()
        try:
            ruta.relative_to(self.raiz)
        except ValueError:
            return None, f"la ruta «{archivo}» sale de la carpeta del paquete"
        if not ruta.is_file():
            return None, f"no existe {archivo}"
        permiso = str(r.get("permiso", "")).lower()
        if permiso == "sin_decision_t12":
            return None, ("READY_FOR_LOCAL_EDIT de T06 no es un permiso; hace falta la decisión explícita del paquete "
                          "de T12")
        if permiso not in PERMISOS:
            return None, f"permiso «{permiso or 'sin permiso'}»"
        if str(r.get("estado", "listo")).lower() not in LISTO:
            return None, f"estado «{r.get('estado')}» (no está listo para editar)"
        if not r.get("licencia"):
            return None, "sin licencia escrita"
        if r.get("requiere_atribucion") and not (r.get("autor") or r.get("credito")):
            return None, "su licencia pide atribución y no dice el autor"
        if self.es_evidencia(r) and str(r.get("procedencia", "")).lower() in ("stock", "unknown"):
            return None, f"procedencia «{r.get('procedencia')}» no sirve como evidencia"
        esperado = str(r.get("sha256") or "").lower()
        if esperado:
            if sha256(ruta) != esperado:
                return None, "el archivo cambió (sha256 distinto al del paquete)"
        elif self.es_evidencia(r):
            return None, "es evidencia y el paquete no trae su sha256"
        else:
            self.avisos.append(f"{r['id']}: sin sha256 en el paquete; no se puede comprobar que sea el mismo archivo")
        return ruta, ""

    @staticmethod
    def es_evidencia(r: dict) -> bool:
        return str(r.get("uso", "contexto")).lower() == "evidencia"

    def elegir(self, rid: str, quien: str) -> tuple[str | None, Path | None]:
        """El medio o, si falla, su alternativa. Como en el contrato T13: la alternativa es un recurso opcional del
        mismo uso (una evidencia sólo se cambia por otra evidencia) y no tiene a su vez alternativa. Sin alternativa
        que sirva, un medio opcional se deja fuera y uno obligatorio (o una evidencia) bloquea. Lanza Bloqueo."""
        r = self.items.get(rid, {"id": rid})
        ruta, motivo = self.revisar(rid)
        if ruta:
            return rid, ruta
        alt = r.get("alternativa")
        if alt:
            a = self.items.get(alt, {})
            ruta_a, motivo_a = self.revisar(alt)
            if ruta_a and not a.get("opcional"):
                ruta_a, motivo_a = None, "una alternativa tiene que ser opcional"
            elif ruta_a and self.es_evidencia(r) != self.es_evidencia(a):
                ruta_a, motivo_a = None, "una evidencia sólo se cambia por otra evidencia"
            elif ruta_a and a.get("alternativa"):
                ruta_a, motivo_a = None, "una alternativa no puede tener otra alternativa"
            if ruta_a:
                self.decidir(quien, "alternativa", f"«{rid}» no sirve ({motivo}); se usa «{alt}»", rid)
                return alt, ruta_a
            motivo = f"{motivo}; su alternativa «{alt}» tampoco ({motivo_a})"
        if self.es_evidencia(r) and not r.get("opcional"):
            raise Bloqueo(f"la evidencia «{rid}» no se puede usar: {motivo}")
        if not r.get("opcional"):
            raise Bloqueo(f"«{rid}» no se puede usar y no es opcional: {motivo}")
        self.decidir(quien, "sin_medio", f"«{rid}» es opcional y no sirve ({motivo}); la escena sigue sin él", rid)
        return None, None

    def decidir(self, escena, decision, motivo, recurso=None):
        self.decisiones.append(dict(escena=escena, recurso=recurso, decision=decision, motivo=motivo))

    # --- créditos
    def credito(self, r: dict) -> str:
        if r.get("credito"):
            return str(r["credito"])          # el crédito que declara el paquete, tal cual
        partes = [p for p in (r.get("autor"), r.get("proveedor")) if p]
        quien = " / ".join(dict.fromkeys(partes)) or "Archivo propio"
        lic = r.get("licencia")
        return f"{NOMBRE_TIPO.get(self.tipo(r), 'Medio')}: {quien}" + (f" ({lic})" if lic else "")

    def tipo(self, r: dict) -> str:
        if r.get("tipo"):
            return r["tipo"]
        a = str(r.get("archivo", "")).lower()
        return "imagen" if a.endswith(IMAGEN) else "video" if a.endswith(VIDEO) else "datos"

    def rel(self, ruta: Path) -> str:
        return Path(os.path.relpath(ruta, self.salida_dir)).as_posix()

    # --- por escena
    def medios_de(self, e: dict) -> list[str]:
        ids = list(e.get("medios") or [])
        ids += [rid for rid, r in self.items.items() if r.get("escena") == e["id"] and rid not in ids]
        return ids

    def vincular(self) -> dict | None:
        escenas = self.doc.get("escenas") or []
        recursos_doc = self.doc.setdefault("recursos", {})
        for e in escenas:
            try:
                self._escena(e, recursos_doc)
            except Bloqueo as b:
                self.bloqueos.append(f"{e['id']}: {b}")
                self.decidir(e["id"], "bloquear", str(b))
        self.doc["creditos"] = list(dict.fromkeys(self.creditos))
        return None if self.bloqueos else self.doc

    def _intervalo(self, e) -> tuple[float, float] | None:
        if "inicio" in e:
            ini = float(e["inicio"])
            fin = float(e["fin"]) if e.get("fin") is not None else None
        else:
            pc = (e.get("tiempos") or {}).get("primer_corte")
            if not pc:
                return None
            ini, fin = float(pc[0]), (float(pc[1]) if pc[1] is not None else None)
        return ini, fin

    def _escena(self, e: dict, recursos_doc: dict):
        ids = self.medios_de(e)
        g = e.get("grafico") if isinstance(e.get("grafico"), dict) else {}
        datos = g.get("datos")
        respaldo = list(g.get("respaldo") or []) + list(e.get("datos") or [])
        if not ids and not datos and not respaldo:
            return
        tiempos = self._intervalo(e)
        if datos:
            self._grafico(e, datos)
        for rid in respaldo:
            self._respaldo(e, rid)
        visuales = []
        for rid in ids:
            r = self.items.get(rid, {})
            if self.tipo(r) == "datos" or rid in respaldo:
                continue
            usado, ruta = self.elegir(rid, e["id"])
            if usado:
                visuales.append((usado, ruta))
        if not visuales:
            return
        if tiempos is None:
            raise Bloqueo("tiene medios pero no dice en qué segundo del primer corte ocurre (alinea antes)")
        ini, fin = tiempos
        if fin is None:
            fin = ini + DUR_IMAGEN * len(visuales) + ARRANQUE
        insertos = []
        t = ini + ARRANQUE
        hueco = (fin - t) / len(visuales)
        for usado, ruta in visuales:
            r = self.items[usado]
            pedido = r.get("intervalo")          # [desde, hasta] relativo al inicio de la escena
            if pedido:
                a, b = ini + float(pedido[0]), ini + float(pedido[1])
            else:
                a, b = t, t + min(hueco, DUR_IMAGEN if self.tipo(r) == "imagen" else hueco)
            if b - a < DUR_MIN:
                raise Bloqueo(f"«{usado}» sólo tendría {b - a:.1f} s en pantalla (mínimo {DUR_MIN:g} s)")
            if a < ini - 1e-6 or b > fin + 1e-6:
                raise Bloqueo(f"«{usado}» ({a:.2f}–{b:.2f} s) se sale de la escena ({ini:.2f}–{fin:.2f} s)")
            desde = float(r.get("desde", 0.0))
            if self.tipo(r) == "video":
                dur = r.get("duracion") or duracion_video(ruta)
                if dur is None or desde + (b - a) > float(dur) + 0.02:
                    raise Bloqueo(f"el clip «{usado}» dura {dur or 0:.2f} s y no alcanza para {b - a:.2f} s "
                                  f"desde {desde:g} s")
            audio = str(r.get("audio", "no")).lower() == "permitido"
            volumen = float(r.get("volumen", 0.0)) if audio else 0.0
            if r.get("volumen") and not audio:
                self.avisos.append(f"{usado}: pide volumen pero su audio no está permitido; va sin su audio")
            credito = self.credito(r)
            recursos_doc[usado] = dict(ruta=self.rel(ruta), permiso=r.get("permiso"), credito=credito,
                                       sha256=r.get("sha256") or sha256(ruta), opcional=bool(r.get("opcional")))
            ins = dict(recurso=usado, inicio=round(a, 3), fin=round(b, 3), desde=desde,
                       ajuste=r.get("ajuste", "auto"), credito=credito)
            if volumen:
                ins["volumen"] = volumen
            insertos.append(ins)
            self.creditos.append(credito)
            fila = self._fila(e, usado, ruta, [ins["inicio"], ins["fin"]])
            fila["audio"] = "con su audio" if volumen else "sin su audio"
            self.procedencia.append(fila)
            self.decidir(e["id"], "usar", f"«{usado}» de {a:.2f} a {b:.2f} s, {credito}", usado)
            t = b
        e["insertos"] = insertos

    def _respaldo(self, e: dict, rid: str):
        """Datos que respaldan el gráfico inline del guion (T13): se comprueban y quedan en la procedencia; la tabla
        del guion no se toca y el CSV no se muestra como medio."""
        usado, ruta = self.elegir(rid, e["id"])
        if not usado:
            return
        r = self.items[usado]
        self.procedencia.append(self._fila(e, usado, ruta, None))
        self.creditos.append(self.credito(r))
        self.decidir(e["id"], "respaldo", f"los datos «{usado}» respaldan el gráfico (no se muestran)", usado)

    def _fila(self, e: dict, usado: str, ruta: Path, intervalo) -> dict:
        r = self.items[usado]
        t = e.get("tiempos") or {}
        return dict(escena=e["id"], recurso=usado, cue=r.get("id"), rol=r.get("rol"), claims=r.get("claims", []),
                    intervalo=intervalo, archivo=self.rel(ruta), sha256=r.get("sha256") or sha256(ruta),
                    tipo=self.tipo(r), uso=r.get("uso", "contexto"), procedencia=r.get("procedencia"),
                    licencia=r.get("licencia"), autor=r.get("autor"), proveedor=r.get("proveedor"),
                    fuente=r.get("fuente"), desde=float(r.get("desde", 0.0)), credito=self.credito(r),
                    tiempo_estimado=t.get("estimado"), tiempo_medido=t.get("primer_corte"))

    def _grafico(self, e: dict, rid: str):
        usado, ruta = self.elegir(rid, e["id"])
        if not usado:
            e.pop("grafico", None)
            return
        with open(ruta, newline="", encoding="utf-8") as f:
            tabla = [fila for fila in csv.reader(f) if any(c.strip() for c in fila)]
        if len(tabla) < 2:
            raise Bloqueo(f"los datos «{rid}» no tienen filas")
        g = dict(e["grafico"])
        g.pop("datos", None)
        if g.get("tabla") and g["tabla"] != tabla:
            self.avisos.append(f"{e['id']}: la tabla escrita a mano se reemplaza por la de los datos «{usado}»")
        g["tabla"] = tabla
        e["grafico"] = g
        if e.get("valor") is not None:
            valores = set()
            for fila in tabla[1:]:
                for c in fila:
                    try:
                        valores.add(float(str(c).replace(",", "").replace("%", "").strip()))
                    except ValueError:
                        pass
            if float(e["valor"]) not in valores:
                raise Bloqueo(f"la cifra {e['valor']} no está en los datos «{usado}»")
        r = self.items[usado]
        credito = self.credito(r)
        self.creditos.append(credito)
        self.procedencia.append(self._fila(e, usado, ruta, None))
        self.decidir(e["id"], "grafico", f"gráfico desde «{usado}» ({len(tabla) - 1} filas)", usado)


def main(argv=None):
    a = cli(__doc__, A("escenas", help="escenas alineadas (contrato escenas/0)"),
            A("paquete", help="paquete/0 o library.json de T06"),
            A("--episodio", help="carpeta de los medios (para library.json; por defecto la del paquete)"),
            A("-o", "--salida", default="escenas_vinculadas.json"), argv=argv)
    escenas = json.loads(Path(a.escenas).read_text(encoding="utf-8"))
    paquete, raiz = cargar_paquete(Path(a.paquete), Path(a.episodio) if a.episodio else None)
    salida = Path(a.salida).resolve()
    salida.parent.mkdir(parents=True, exist_ok=True)
    v = Vinculador(escenas, paquete, raiz, salida.parent)
    doc = v.vincular()
    for d in v.decisiones:
        print(f"  {d['escena'] or '-':<6} {d['decision']:<12} {d['motivo']}")
    for x in v.avisos:
        print("! " + x)
    informe = dict(ok=doc is not None, paquete=str(a.paquete), procedencia=v.procedencia, creditos=v.creditos,
                   decisiones=v.decisiones, bloqueos=v.bloqueos, avisos=v.avisos,
                   costo=dict(llamadas_a_modelos=0, red=False))
    det = salida.with_name(salida.stem + ".vinculos.json")
    det.write_text(json.dumps(informe, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(registrar_salida(str(det)))
    if doc is None:
        print("\n✗ Bloqueado:\n  " + "\n  ".join(v.bloqueos))
        raise SystemExit(1)
    salida.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(registrar_salida(str(salida)))


if __name__ == "__main__":
    main()
