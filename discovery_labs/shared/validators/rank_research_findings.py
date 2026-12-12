"""Rank frozen research and learning cards without taking a plot as input."""
import argparse
import hashlib
import json
from pathlib import Path

HALF_WEIGHTS = dict(E=15, N=12, V=10, A=8, B=5)
SCORED = {"bounded": "Comprobado en su alcance", "provisional": "Provisional", "excluded": "Fuera por decisión editorial", "exercise": "Contexto de aprendizaje; no evidencia"}


def digest(s):
    return hashlib.sha1(f"blob {len(s)}\0".encode() + s).hexdigest()


def score(bundle, bank):
    if set(bundle) != {"rubric", "cutoff", "bank_blob", "cards", "notes"}:
        raise ValueError("Unexpected input: no plot or selection fields")
    if bundle["rubric"] != "discovery-intrinsic-v2" or digest(bank) != bundle["bank_blob"]:
        raise ValueError("Version or question bank snapshot mismatch")
    canonical = {v["id"] for v in json.loads(bank)["questions"]}
    covered, seen, rows = set(), set(), []
    for card in bundle["cards"]:
        k = card["id"]
        if k in seen:
            raise ValueError(f"Duplicate {k}")
        seen.add(k)
        for field in ("title", "source", "limit", "type", "rationale"):
            if not card[field].strip():
                raise ValueError(f"Missing {field} for {k}")
        if set(card["bank_ids"]) - canonical:
            raise ValueError(f"Unknown question ID in {k}")
        covered.update(card["bank_ids"])
        state = card["status"]
        if state == "hold":
            if "criteria" in card:
                raise ValueError(f"Cannot rank unsupported finding {k}")
            rows.append((card, None))
            continue
        if state not in SCORED:
            raise ValueError(f"Unknown status in {k}")
        vals = card["criteria"]
        if set(vals) != set(HALF_WEIGHTS) or any(type(n) is not int or n not in (0, 1, 2) for n in vals.values()):
            raise ValueError(f"Invalid criterion in {k}")
        if (state == "bounded" and vals["E"] != 2) or (state == "provisional" and vals["E"] != 1):
            raise ValueError(f"Score exceeds evidence class in {k}")
        rows.append((card, sum(vals[f] * w for f, w in HALF_WEIGHTS.items())))
    if covered != canonical:
        raise ValueError(f"Unreviewed questions: {sorted(canonical - covered)}")
    return sorted(rows, key=lambda r: (
        r[1] is None, -(r[1] or 0),
        tuple(-r[0]["criteria"][f] for f in HALF_WEIGHTS) if r[1] is not None else (), r[0]["id"]
    )), len(canonical)


def markdown(bundle, bank):
    rows, n = score(bundle, bank)
    scored = sum(total is not None for _, total in rows)
    out = ["# Ross · puntajes de investigación y contexto, sin trama", "",
           f"**Corte:** {bundle['cutoff']} · **{n}/{n} líneas canónicas** · **{scored} tarjetas puntuadas y {len(rows)-scored} sin nota**.",
           "", "E/N/V/A/B son niveles de 0 a 2 según [rúbrica v2](../../../shared/RESEARCH_FINDING_SCORE.md). El orden ayuda a idear una trama; no aprueba el episodio ni equivale a decidir escenas.", "",
           "| Candidato y fuente | Tipo | E/N/V/A/B | /100 | Estado y razón |",
           "| --- | --- | :---: | ---: | --- |"]
    for card, total in rows:
        cols = "/".join(str(card["criteria"][f]) for f in HALF_WEIGHTS) if total is not None else "—"
        value = str(total) if total is not None else "—"
        state = SCORED[card["status"]] if total is not None else "Sin nota"
        out.append(f"| {card['id']} · [{card['title']}]({card['source']}) | {card['type']} | {cols} | {value} | **{state}.** {card['rationale']} |")
    out.extend(["", "## Cómo leer esta cartera", "", *bundle["notes"], ""])
    return "\n".join(out)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("manifest", type=Path)
    p.add_argument("--bank", required=True, type=Path)
    a = p.parse_args()
    print(markdown(json.loads(a.manifest.read_bytes()), a.bank.read_bytes()), end="")
