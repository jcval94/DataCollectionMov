"""Export a revision-pinned locution to the shared T13 contract, offline."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "video_contract"))
import validate as t13

ROLES = ["contexto", "pregunta", "datos", "cierre"]
DATA_LINE = "Soy JC, maestro en ciencia de datos, y estos son los datos"


def keys(obj, required, optional=()):
    if not isinstance(obj, dict) or set(required) - obj.keys() or obj.keys() - set(required) - set(optional):
        t13.reject(f"expected fields {', '.join(required)}")


def json_bytes(obj):
    return (json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode("utf-8")


def pin_records(source, approval, source_sha, ledger_sha):
    keys(approval, ("episode_id", "synthetic", "research", "story"))
    if approval["episode_id"] != source["episode_id"] or approval["synthetic"] is not source["synthetic"]:
        t13.reject("approval scope does not match episode")
    references = []
    for name, state in (("research", "RESEARCH_APPROVED"), ("story", "STORY_APPROVED")):
        record = approval[name]
        keys(record, ("state", "revision", "decision_ref", "approved_commit", "ledger_sha256"),
             ("source_sha256",) if name == "story" else ())
        if (type(record["revision"]) is not int or record["revision"] < 1 or
                record["state"] != (f"FIXTURE_{state}" if source["synthetic"] else state) or
                record["ledger_sha256"] != ledger_sha or
                not isinstance(record["decision_ref"], str) or not record["decision_ref"].strip() or
                not isinstance(record["approved_commit"], str) or
                not re.fullmatch(r"[a-f0-9]{40}", record["approved_commit"]) or
                (not source["synthetic"] and (record["approved_commit"] == "0" * 40 or
                                              record["decision_ref"].startswith("fixture:")))):
            t13.reject(f"{name} approval missing, stale or out of scope")
        if name == "story" and (record["revision"] != source["revision"] or record.get("source_sha256") != source_sha):
            t13.reject("story approval does not pin this source/revision")
        references.append(record["decision_ref"])
    if len(set(references)) != 2:
        t13.reject("research and story must have distinct decision records")


def compile_package(source_path, ledger_path, approvals_path, schema):
    source, source_sha = t13.read_json(source_path)
    ledger, ledger_sha = t13.read_json(ledger_path)
    approval, _ = t13.read_json(approvals_path)
    common = ("episode_id", "revision", "language", "synthetic")
    keys(source, (*common, "status", "narration", "scenes"))
    keys(ledger, ("episode_id", "revision", "synthetic", "claims"))
    if source["status"] != "reviewed" or type(source["synthetic"]) is not bool:
        t13.reject("a draft cannot be exported")
    if source["episode_id"] != ledger["episode_id"] or source["synthetic"] is not ledger["synthetic"]:
        t13.reject("ledger scope does not match episode")
    pin_records(source, approval, source_sha, ledger_sha)
    if type(ledger["revision"]) is not int or approval["research"]["revision"] != ledger["revision"]:
        t13.reject("research approval does not pin this ledger revision")
    narration = source["narration"]
    if not isinstance(narration, str) or "\r" in narration:
        t13.reject("narration must be a UTF-8 string with LF separators")
    paragraphs = narration.split("\n\n")
    metadata = source["scenes"]
    if (not isinstance(metadata, list) or len(metadata) != len(paragraphs) or
            any(not p.strip() or p != p.strip() or "\n" in p for p in paragraphs)):
        t13.reject("provide exactly one nonempty single-line paragraph per scene")
    script = {**{k: source[k] for k in common}, "schema_version": t13.VERSION, "kind": "script",
              "claims": ledger["claims"], "scenes": [],
              "budget": {"mode": "offline", "max_api_calls": 0, "max_attempts": 1, "currency": "MXN",
                         "cost_actual": 0, "cost_limit": 0, "stop_rule": "Detener si falta evidencia o aprobación."}}
    storyboard = []
    all_roles = []
    last = 0
    for line, beat in zip(paragraphs, metadata):
        keys(beat, ("id", "anchor", "intention", "visual_purpose", "estimated_s", "claims", "cues", "roles"),
             ("chart", "editorial"))
        roles = beat["roles"]
        if not isinstance(roles, list) or any(role not in ROLES for role in roles):
            t13.reject("unrecognized editorial role")
        all_roles.extend(roles)
        if "datos" in roles and (not line.startswith(DATA_LINE) or not beat["claims"]):
            t13.reject("Datos needs JC's line and evidence")
        anchor = beat["anchor"]
        if (not isinstance(anchor, str) or not anchor.strip() or anchor not in line or
                len(list(re.finditer(f"(?={re.escape(anchor)})", narration))) != 1):
            t13.reject("anchor must occur exactly once in the locution and in its own scene")
        interval = beat["estimated_s"]
        if not isinstance(interval, list) or len(interval) != 2 or interval[0] != last:
            t13.reject("estimated intervals must be contiguous from zero")
        last = interval[1]
        if not isinstance(beat["cues"], list) or not beat["cues"]:
            t13.reject("missing resource cues")
        scene = {k: beat[k] for k in ("id", "anchor", "intention", "visual_purpose", "claims", "chart", "editorial") if k in beat}
        scene.update(narration=line, times={"estimated": interval}, cues=[])
        hints = {}
        for cue in beat["cues"]:
            keys(cue, ("id", "role", "purpose", "required", "claims", "alternative_cue_id", "resource_hint"),
                 ("offset_s", "duration_s"))
            if not isinstance(cue["id"], str) or not isinstance(cue["resource_hint"], str) or not cue["resource_hint"].strip():
                t13.reject("cue needs an ID and a resource description")
            hints[cue["id"]] = cue["resource_hint"]
            scene["cues"].append({k: v for k, v in cue.items() if k != "resource_hint"})
        script["scenes"].append(scene)
        storyboard.append({**scene, "roles": roles, "resource_hints": hints})
    if all_roles != ROLES or "contexto" not in metadata[0]["roles"] or "cierre" not in metadata[-1]["roles"]:
        t13.reject("retain contexto, pregunta, datos and cierre in order")
    # Run T13 itself, not a second interpretation of its schema.
    t13.structural(script, schema)
    claims, _ = t13.validate_script(script, edit=True)
    used = {ref["id"] for scene in script["scenes"] for ref in scene["claims"]}
    if used != claims.keys() or any(not c["limitations"] for c in claims.values()):
        t13.reject("provide the exact used claim set and at least one limit per claim")
    rebuilt = "\n\n".join(scene["narration"] for scene in script["scenes"])
    if rebuilt != narration:
        t13.reject("locution reconstruction failed")
    script_bytes = json_bytes(script)
    summary = {"episode_id": script["episode_id"], "revision": script["revision"],
               "synthetic": script["synthetic"], "timing": "estimated",
               "approval_scope": "synthetic_fixture" if script["synthetic"] else "external_records_not_authenticated",
               "publication_authorized": False, "asset_rights_verified": False,
               "source_sha256": source_sha, "ledger_sha256": ledger_sha,
               "script_sha256": hashlib.sha256(script_bytes).hexdigest(),
               "decisions": {k: approval[k] for k in ("research", "story")},
               "scenes": [{**beat, "evidence": [claims[ref["id"]] for ref in beat["claims"]]} for beat in storyboard]}
    return {"script.json": script_bytes, "locucion.txt": rebuilt.encode("utf-8"),
            "storyboard.json": json_bytes(summary)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--ledger", type=Path, required=True)
    parser.add_argument("--approvals", type=Path, required=True, help="separately verified and trusted decision records")
    parser.add_argument("--out", type=Path, required=True, help="must be a new directory")
    args = parser.parse_args()
    try:
        schema, _ = t13.read_json(t13.HERE / "schema.json")
        outputs = compile_package(args.source, args.ledger, args.approvals, schema)
        # Validate the entire package before creating anything. Exclusive creation never
        # replaces an existing package, including a directory left by an interrupted run.
        args.out.mkdir()
        try:
            for name, content in outputs.items():
                (args.out / name).write_bytes(content)
        except OSError:
            for name in outputs:
                (args.out / name).unlink(missing_ok=True)
            args.out.rmdir()
            raise
        print(json.dumps({"exported": True, "publication_authorized": False, "assets_acquired": 0}))
        return 0
    except (ValueError, OSError, RecursionError) as error:
        print(json.dumps({"exported": False, "error": str(error), "publication_authorized": False}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
