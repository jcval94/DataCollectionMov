"""Recalculate a frozen editorial score; never infer audience reaction."""
import argparse
import hashlib
import json
from pathlib import Path

WEIGHTS = {"H": 30, "D": 25, "C": 20, "V": 15, "B": 10}


def git_blob(text):
    data = text.encode("utf-8")
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


def rank(data, bank_text):
    if data["rubric"] != "discovery-editorial-v1":
        raise ValueError("wrong rubric version")
    if git_blob(bank_text) != data["bank_blob"]:
        raise ValueError("bank content differs from the frozen snapshot")
    required = {q["id"] for q in json.loads(bank_text)["questions"]}
    covered, seen = set(), set()
    rows = []
    for card in data["cards"]:
        key = card["id"]
        if key in seen:
            raise ValueError(f"duplicate candidate: {key}")
        seen.add(key)
        origins = set(card["bank_ids"])
        if not origins <= required:
            raise ValueError(f"unknown canonical question for {key}")
        covered.update(origins)
        if not all(card.get(k, "").strip() for k in ("title", "source", "limit", "reason")):
            raise ValueError(f"incomplete evidence card: {key}")
        if card["status"] == "hold":
            if card.get("bits") is not None:
                raise ValueError(f"held candidate has score: {key}")
            rows.append((card, None, "En espera"))
            continue
        if card["status"] != "bounded":
            raise ValueError(f"unknown status: {key}")
        bits = card["bits"]
        if set(bits) != set(WEIGHTS) or any(type(v) is not bool for v in bits.values()):
            raise ValueError(f"non-binary or missing criterion: {key}")
        if bits["H"] and card.get("transition") not in data["transitions"]:
            raise ValueError(f"unfrozen transition: {key}")
        if bits["D"] and card.get("decision") not in data["decisions"]:
            raise ValueError(f"unfrozen decision: {key}")
        if bits["B"]:
            brief = card.get("brief", [])
            if len(brief) != 2 or not all(str(s).strip() for s in brief) or sum(len(s.split()) for s in brief) > 60:
                raise ValueError(f"missing or lengthy two-sentence pitch: {key}")
        number = sum(weight for k, weight in WEIGHTS.items() if bits[k])
        grade = "Escena candidata" if number >= 75 and bits["H"] else "Apoyo" if number >= 50 else "Ficha"
        rows.append((card, number, grade))
    if covered != required:
        raise ValueError(f"unaccounted bank questions: {sorted(required - covered)}")
    rows.sort(key=lambda r: (r[1] is None, -(r[1] or 0), tuple(not r[0]["bits"][k] for k in WEIGHTS) if r[1] is not None else (), r[0]["id"]))
    return rows, len(required)


def markdown(data, bank_text):
    rows, coverage = rank(data, bank_text)
    lines = [
        "# Ross · selección editorial reproducible", "",
        f"**Corte:** {data['cutoff']} · **Cobertura:** {coverage}/{coverage} líneas canónicas · **{len(rows)} tarjetas**.",
        "",
        f"**Pregunta de video:** {data['question']}", "",
        "Puntaje para este enfoque, no para valor científico general, permisos ni retención medida. Borrador editorial: no cambia HF-02/HF-04.", "",
    ]
    for k, desc in data["transitions"].items():
        lines.append(f"- **{k}:** {desc}")
    lines += ["", "| ID · candidato | H/D/C/V/B | Total | Decisión y motivo |",
              "| --- | :---: | ---: | --- |"]
    for card, score, grade in rows:
        bits = "/".join("1" if card["bits"][k] else "0" for k in WEIGHTS) if score is not None else "—"
        n = str(score) if score is not None else "—"
        lines.append(f"| {card['id']} · [{card['title']}]({card['source']}) | {bits} | {n} | **{grade}.** {card['reason']} |")
    lines += ["", "## Alcance, selección y control de consistencia", "", *data["notes"], ""]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--bank", required=True, type=Path)
    args = parser.parse_args()
    print(markdown(json.loads(args.manifest.read_bytes()), args.bank.read_bytes().decode("utf-8")), end="")


if __name__ == "__main__":
    main()
