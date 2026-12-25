"""Comprueba FEC01 sin red. No modifica el guion, el plan ni sus aprobaciones."""
import csv
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
FILES = {"script_git_blob": "ensayo/script.json", "guion_git_blob": "guion.md",
         "plan_git_blob": "ensayo/plan.json"}


def blob(path):
    raw = path.read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha1(b"blob %d\0" % len(raw) + raw).hexdigest()


def check(ok, message):
    if not ok:
        raise ValueError(message)


def load(path):
    return json.loads(path.read_text(encoding="utf8"))


def verify_pair():
    with (ROOT.parents[1] / "data/elements-by-episode.csv").open(encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    pair = [r for r in rows if r["EPISODE"] in ("S01E05", "S26E09")]
    check(len(rows) == 403 and len(pair) == 2, "catálogo o pareja incompleta")
    pair.sort(key=lambda r: r["EPISODE"])
    check([(r["EPISODE"], r["TITLE"].strip('"')) for r in pair] ==
          [("S01E05", "QUIET STREAM"), ("S26E09", "TRANQUIL WOODED STREAM")], "títulos")
    keys = set(pair[0]) - {"EPISODE", "TITLE"}
    check(len(keys) == 67 and all(pair[0][k] == pair[1][k] in {"0", "1"} for k in keys)
          and sum(int(pair[0][k]) for k in keys) == 5, "fichas diferentes")


def timed(scene, phrase, speed):
    voice = scene["narration"]
    check(phrase.strip() and voice.count(phrase) == 1, "ancla ausente o ambigua: " + phrase)
    pos = voice.index(phrase)
    check(pos == 0 or voice[pos-1].isspace(), "ancla parcial")
    start = scene["times"]["estimated"][0]
    return round(start + len(voice[:pos].split()) / speed, 3)


def verify(m):
    for key, name in FILES.items():
        check(m[key] == blob(ROOT / name), "entrada distinta: " + name + " (requiere #118 y #120)")
    script = load(ROOT / FILES["script_git_blob"])
    plan = load(ROOT / FILES["plan_git_blob"])
    md = (ROOT / "guion.md").read_text(encoding="utf8")
    speed = float(re.search(r"(?m)^velocidad: ([0-9.]+)$", md)[1])
    check(m["episode_id"] == script["episode_id"] == "bob-ross" and
          m["script_revision"] == script["revision"] == 2 and m["schema_version"] == 2, "revisión")
    check(m["mode"] == "preflight_only" and plan["nota"].startswith("ENSAYO") and
          m["approvals"] == dict(research=False, story=False, production=False) and
          all(m[k] == 0 for k in ("paid_calls", "media_downloaded", "media_generated")), "alcance")
    check(len(m["scenes"]) == len(script["scenes"]) == 19, "escenas")
    for key, ref in m["sources"].items():
        urls = [ref.get(k) for k in ("image", "video", "url") if ref.get(k)]
        check(urls and all(urlsplit(u).scheme == "https" and urlsplit(u).hostname for u in urls)
              and ref["limit"].strip() and ref["status"] in {"reference_only", "text_evidence_only"}, key)
    used, count, previous = set(), 0, 0
    for row, scene in zip(m["scenes"], script["scenes"]):
        sid = scene["id"]
        start, end = scene["times"]["estimated"]
        check(row["scene_id"] == sid and row["estimated_s"] == [start, end]
              and start == previous < end and row["anchor"] == scene["anchor"]
              and row["existing_cues"] == len(scene["cues"]), sid)
        previous = end
        check(row["fallback"].strip() and row["request"].strip() and row["permission"] == "not_granted"
              and row["readiness"] == "plan_only" and row["source_window_s"] is None, sid)
        refs = set(row["source_refs"])
        check(refs <= m["sources"].keys(), sid + " fuente")
        used.update(refs)
        last = start - 1
        moments = row["moments"]
        check(bool(moments), sid)
        for cue in moments:
            t = timed(scene, cue["phrase"], speed)
            if sid == "bob-ross:moneda" and t >= start + 6.8:
                t = round(t + 8, 3)
            check(cue["estimated_s"] == t and last < t < end and cue["visual"].strip()
                  and set(cue["refs"]) <= refs, sid + " momento: " + cue["phrase"])
            last = t
            count += 1
        if sid == "bob-ross:s1":
            check("R14" not in refs and row["reveal"] == "offscreen_only", "spoiler")
        if sid in {"bob-ross:s1", "bob-ross:otro", "bob-ross:hankins"}:
            check(row["gesture"] == "unverified", "gesto sin evidencia")
        if sid == "bob-ross:moneda":
            question = scene["narration"].split("\n\n")[0]
            pause = round(start + len(question.split()) / speed, 3)
            check(question.endswith("Tienes ocho segundos.") and pause == 357 and
                  row["proposed_silence_s"] == [pause, pause+8] and
                  moments[1]["estimated_s"] == pause+8 and "S01E05" in moments[1]["visual"]
                  and "S26E09" in moments[1]["visual"], "respuesta o pausa")
            check(round(start + len(scene["narration"].split()) / speed + 8 + 2, 3) == end,
                  "la pausa no cabe")
            graph = next(p for p in plan["momentos"] if "moneda" in p["args"].get("csv", ""))
            check(row["rehearsal_graph_s"] == graph["inicio"] and
                  row["proposed_graph_s"] == round(graph["inicio"] + 8, 3), "recalcular gráfica")
    check(used == m["sources"].keys(), "fuentes huérfanas")
    verify_pair()
    return count


if __name__ == "__main__":
    print(f'{verify(load(HERE / "mapa.json"))} momentos verificados · 19 escenas · solo planificación')
