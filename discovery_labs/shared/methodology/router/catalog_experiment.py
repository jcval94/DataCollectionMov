"""Experimentos offline de Ross. No ejecuta modelos, publica ni concede permisos."""

import json
import math
from dataclasses import dataclass
from decimal import Decimal
from pathlib import Path

from catalog import digest
from catalog_examples import BLOB, FUNCTIONS, prompt, select
from catalog_trace import now, run


@dataclass(frozen=True)
class Observation:
    output: object
    used_refs: tuple[str, ...] = ()
    cost_usd: float | None = None


def number(value):
    return type(value) in (int, float) and math.isfinite(value)


class Profile:
    def __init__(self, request, exposure, functions, result_id):
        self.request = request
        self.exposure = exposure
        self.functions = functions
        self.result_id = result_id
        self.examples = []

    def start(self, record):
        controls = record["controls"]
        if not all(
            controls.get(k)
            for k in ("model", "reasoning", "prompt_id", "adapter_revision")
        ):
            raise ValueError(
                "Falta modelo, razonamiento, prompt o revisión de los adaptadores"
            )
        if (
            not {"seed", "attempt", "evidence_revision", "duration_s", "voice"}
            <= controls.keys()
        ):
            raise ValueError("Faltan controles del experimento")
        if not self.result_id or not self.request.strip() or not record["planned"]:
            raise ValueError("Falta resultado, pedido o plan")
        if self.exposure != "control" and self.exposure not in record["planned"]:
            raise ValueError("Etapa de consulta desconocida")
        if any(ref["kind"] != "external" for ref in record["refs"]):
            raise ValueError("Las referencias narrativas deben ser externas")
        record.update(
            schema="adl-experiment/1",
            request_sha256=digest(self.request),
            index_blob=BLOB,
            functions=list(self.functions),
            exposure=self.exposure,
            consulted=[],
            narrative_used=[],
            result_id=self.result_id,
            human_rating=None,
            currency="USD",
        )

    def apply(self, record, event, adapter, payload, save):
        if event["skill_id"] == self.exposure:
            self.examples = select(self.functions)
            record["consulted"] = [
                {k: v for k, v in item.items() if k != "quote"}
                for item in self.examples
            ]
        request = prompt(self.request, self.examples)
        event.update(
            examples=[e["id"] for e in self.examples], prompt_sha256=digest(request)
        )
        save()
        # Send only the request, previous output and external references. No ratings or traces.
        known = {r["id"] for r in record["refs"]}
        answer = adapter(payload, request, [dict(r) for r in record["refs"]])
        if not isinstance(answer, Observation):
            raise TypeError("El adaptador debe devolver una observación")
        if answer.cost_usd is not None and (
            not number(answer.cost_usd) or answer.cost_usd < 0
        ):
            raise ValueError("Coste no válido")
        event["cost"] = answer.cost_usd
        if not set(answer.used_refs) <= known:
            raise ValueError("Referencia no declarada")
        event["used_refs"] = list(answer.used_refs)
        record["narrative_used"] = sorted(
            set(record["narrative_used"]) | set(answer.used_refs)
        )
        json.dumps(answer.output, allow_nan=False)
        return answer.output

    def finish(self, record):
        values = [event.get("cost") for event in record["events"]]
        if all(value is not None for value in values):
            record["cost"] = float(sum(Decimal(str(value)) for value in values))


def experiment(
    catalog,
    plan,
    adapters,
    payload,
    path,
    *,
    run_id,
    request,
    result_id,
    controls,
    references=(),
    functions=tuple(FUNCTIONS),
    exposure="auto",
    synthetic=True,
):
    """Default: consult #101 before the first step. A control requires explicit opt-out."""
    if exposure == "auto" and plan:
        exposure = plan[0]
    if (
        not functions
        or len(set(functions)) != len(functions)
        or set(functions) - FUNCTIONS.keys()
    ):
        raise ValueError("Función no verificada")
    return run(
        catalog,
        plan,
        adapters,
        payload,
        path,
        run_id=run_id,
        refs=list(references),
        controls=controls,
        synthetic=synthetic,
        experiment=Profile(request, exposure, functions, result_id),
    )


def factor(a, b):
    """Reject comparisons with more than one changed factor or incomplete execution."""
    for row in (a, b):
        if (
            row["schema"] != "adl-experiment/1"
            or row["status"] != "complete"
            or row["planned"] != row["applied"]
        ):
            raise ValueError("Se necesitan dos ejecuciones completas")
    if a["run_id"] == b["run_id"] or a["result_id"] == b["result_id"]:
        raise ValueError("Se requieren intentos independientes")
    for key in (
        "catalog_sha256",
        "available",
        "input_sha256",
        "controls",
        "request_sha256",
        "index_blob",
        "functions",
        "refs",
        "synthetic",
    ):
        if a[key] != b[key]:
            raise ValueError(f"Cambia otro control: {key}")
    left, right = a["applied"], b["applied"]
    if left == right and a["exposure"] != b["exposure"]:
        return (
            "presence"
            if "control" in (a["exposure"], b["exposure"])
            else "example_order"
        )
    if (
        left != right
        and a["consulted"] == b["consulted"]
        and set(left) == set(right)
        and [x["examples"] for x in a["events"]] == [x["examples"] for x in b["events"]]
    ):
        return "skill_order"
    raise ValueError("Comparación sin contraste aislado")


def rate(trace, destination, *, score, reviewer, blind, keep_watching, comment):
    """Append a separate human ballot, keyed to one immutable completed result."""
    raw = Path(trace).read_bytes()
    row = json.loads(raw)
    if row["schema"] != "adl-experiment/1" or row["status"] != "complete":
        raise ValueError("Ejecución incompleta")
    if (
        not number(score)
        or not 0 <= score <= 10
        or not reviewer.strip()
        or type(blind) is not bool
        or keep_watching not in ("yes", "no", "maybe")
    ):
        raise ValueError("Valoración inválida")
    ballot = {
        "schema": "adl-rating/1",
        "kind": "human_rating",
        "run_id": row["run_id"],
        "result_id": row["result_id"],
        "output_sha256": row["output_sha256"],
        "trace_digest": digest(row),
        "score": score,
        "reviewer": reviewer,
        "blind": blind,
        "keep_watching": keep_watching,
        "comment": comment,
        "recorded": now(),
    }
    with Path(destination).open("x", encoding="utf8") as handle:
        json.dump(ballot, handle, ensure_ascii=False, indent=2)
    return ballot


def paired_delta(left, right, left_vote, right_vote):
    """Return B minus A for a matched, blinded reader. No population inference."""
    contrast = factor(left, right)
    for row, vote in ((left, left_vote), (right, right_vote)):
        if (
            vote.get("schema") != "adl-rating/1"
            or vote.get("blind") is not True
            or vote.get("trace_digest") != digest(row)
            or vote.get("output_sha256") != row["output_sha256"]
            or vote.get("run_id") != row["run_id"]
            or vote.get("result_id") != row["result_id"]
            or not number(vote.get("score"))
            or not 0 <= vote["score"] <= 10
        ):
            raise ValueError("Valoración ciega ausente o incompatible")
    if not left_vote.get("reviewer") or left_vote["reviewer"] != right_vote.get(
        "reviewer"
    ):
        raise ValueError("Se requiere el mismo lector")
    return {
        "factor": contrast,
        "points_b_minus_a": right_vote["score"] - left_vote["score"],
        "synthetic": left["synthetic"],
        "pairs": 1,
    }
