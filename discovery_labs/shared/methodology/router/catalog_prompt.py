"""Preparar el pedido local de revisión de ADL. Sin escribir guion ni invocar proveedores."""

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

from catalog import HERE, digest, inventory
from catalog_examples import ROOT
from catalog_experiment import Observation, experiment

CHAPTERS = HERE.parent / "capitulos"
EPISODES = ROOT / "discovery_labs/episodes"
ENTRY = EPISODES / "bob-ross/storytelling/fec01/entrada.json"
GUION = ROOT / ".claude/skills/guion/scripts/guion.py"


def prepare(
    catalog,
    text,
    trace,
    run_id,
    *,
    entry=ENTRY,
    exposure="auto",
    functions=("explicacion", "transicion"),
):
    """Return a private prompt and save only provenance. This is a rehearsal, not T19."""
    ids = {key.split("/")[-2]: key for key in catalog["episode_order"]}
    plan = [ids["capitulos"], ids["guion"]]
    entry = entry.resolve(strict=True)
    material = json.loads(entry.read_text("utf8"))
    episode_id = material["episode_id"]
    if entry.is_relative_to(EPISODES):
        episode = EPISODES / entry.relative_to(EPISODES).parts[0]
        if episode.name != episode_id:
            raise ValueError("La entrada no corresponde al episodio")
    elif entry.is_relative_to(CHAPTERS / "ejemplos"):
        episode = entry.parent
    else:
        raise ValueError("Usa una entrada de episodes o capitulos/ejemplos")
    if entry.name != "entrada.json":
        raise ValueError("Se requiere entrada.json")
    result = {}

    def validate(previous, request, refs):
        raw = subprocess.check_output(
            [
                "node",
                str(CHAPTERS / "index.cjs"),
                "validar",
                str(entry),
                "--raiz",
                str(episode),
            ],
            cwd=ROOT,
        )
        report = json.loads(raw)
        if report["errores"]:
            raise ValueError("Entrada de capítulos inválida")
        return Observation({"input": previous, "report": report}, cost_usd=0)

    def compile_prompt(previous, request, refs):
        with tempfile.TemporaryDirectory() as tmp:
            draft = Path(tmp) / "revision.md"
            draft.write_text(previous["input"]["text"], encoding="utf8")
            built = json.loads(
                subprocess.check_output(
                    [
                        sys.executable,
                        str(GUION),
                        "prompt",
                        str(draft),
                        "--tarea",
                        "revisar",
                        "--adl",
                    ],
                    cwd=ROOT,
                    timeout=30,
                )
            )
        built["usuario"] = request + "\n\n" + built["usuario"]
        result.update(built)
        return Observation(built, cost_usd=0)

    record = experiment(
        catalog,
        plan,
        dict(zip(plan, (validate, compile_prompt), strict=True)),
        {"text": text, "entry_sha256": digest(material)},
        trace,
        run_id=run_id,
        request=(
            f"Revisión privada de {episode_id}. Pregunta de la arquitectura seleccionada: "
            f"{material['pregunta_central']} Distingue las referencias de voz de los hechos."
        ),
        result_id=run_id + "/prompt",
        synthetic=material["synthetic"],
        functions=functions,
        exposure=exposure,
        controls={
            "model": "none",
            "reasoning": "none",
            "config": {"task": "revisar"},
            "adapter_revision": catalog["revisions"]["DataCollectionMov"],
            "evidence_revision": digest(material),
            "voice": "silent",
            "duration_s": material["duracion_objetivo_s"],
            "budget": 0,
            "prompt_id": "adl-partes-3-hilo",
            "attempt": 1,
            "seed": None,
        },
    )
    return result, record


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path)
    parser.add_argument("--control", action="store_true")
    args = parser.parse_args()
    _, receipt = prepare(
        inventory([ROOT]),
        "Material sintético para comprobar el pedido.",
        args.trace,
        args.trace.stem,
        exposure="control" if args.control else "auto",
    )
    print(
        json.dumps(
            {
                "status": receipt["status"],
                "result": receipt["output_sha256"],
                "consulted": [e["id"] for e in receipt["consulted"]],
            }
        )
    )
