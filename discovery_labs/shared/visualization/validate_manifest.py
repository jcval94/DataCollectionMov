#!/usr/bin/env python3
"""Offline validation of visual modules using the canonical HF chart item schema.

This is structural/provenance QA, not scientific validation or approval.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import sys
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[3]
SCHEMA = "discovery_labs/shared/templates/HUMAN_FEEDBACK_CHECKPOINT_SCHEMA.json"
STATES = {"DRAFT", "MEASURED", "BLOCKED", "PLAN_ONLY"}
SHA1 = re.compile(r"[0-9a-f]{40}")
SHA256 = re.compile(r"(?:sha256:)?([0-9a-f]{64})")


def read_json(path: Path):
    def unique_pairs(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"duplicate JSON key {key}")
            result[key] = value
        return result

    def invalid(value):
        raise ValueError(f"non-finite JSON value {value}")

    def finite_float(value):
        result = float(value)
        if not math.isfinite(result):
            raise ValueError(f"non-finite JSON value {value}")
        return result

    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_pairs,
                      parse_constant=invalid, parse_float=finite_float)


def _type_ok(value, kind):
    return {
        "string": lambda: isinstance(value, str),
        "integer": lambda: type(value) is int,
        "boolean": lambda: type(value) is bool,
        "object": lambda: isinstance(value, dict),
        "array": lambda: isinstance(value, list),
        "null": lambda: value is None,
        "number": lambda: type(value) in (int, float),
    }[kind]()


def validate_schema(value, schema, path, errors):
    """Evaluate only the keywords used by the live HF item; fail on schema drift."""
    supported = {"type", "properties", "required", "additionalProperties",
                 "enum", "minimum", "minLength", "description", "title", "$comment"}
    unknown = set(schema) - supported
    if unknown:
        errors.append(f"{path}: unsupported HF schema keywords {sorted(unknown)}")
        return
    kinds = schema.get("type", [])
    kinds = [kinds] if isinstance(kinds, str) else kinds
    try:
        typed = not kinds or any(_type_ok(value, kind) for kind in kinds)
    except KeyError as exc:
        errors.append(f"{path}: unsupported HF schema type {exc}")
        return
    if not typed:
        errors.append(f"{path}: expected {kinds}")
        return
    if "enum" in schema and value not in schema["enum"]:
        errors.append(f"{path}: expected one of {schema['enum']}")
    if isinstance(value, str) and "minLength" in schema:
        if len(value.strip()) < schema["minLength"]:
            errors.append(f"{path}: empty/too short")
    if type(value) in (int, float) and "minimum" in schema:
        if value < schema["minimum"]:
            errors.append(f"{path}: below minimum")
    if isinstance(value, dict):
        props = schema.get("properties", {})
        for key in schema.get("required", []):
            if key not in value:
                errors.append(f"{path}.{key}: required")
        for key, item in value.items():
            if key in props:
                validate_schema(item, props[key], f"{path}.{key}", errors)
            elif schema.get("additionalProperties") is False:
                errors.append(f"{path}.{key}: unknown field in HF chart item")


def resolve_ref(ref: str, module: Path, repo: Path, *, local_only=False):
    """Resolve an explicit offline file path; #fragment is recorded, not dereferenced."""
    if not isinstance(ref, str) or not ref.strip():
        raise ValueError("expected explicit offline file reference")
    if ref.startswith("repo:"):
        if local_only:
            raise ValueError("chart_path must be relative to the module")
        loc, base = ref[5:], repo
    else:
        loc, base = ref, module
    target, _, _fragment = loc.partition("#")
    if not target or "\\" in target or ":" in target or "?" in target:
        raise ValueError("expected local relative path or repo:path, no URL")
    posix = PurePosixPath(target)
    if posix.is_absolute() or ".." in posix.parts:
        raise ValueError("absolute paths or traversal are forbidden; use repo:path")
    path = (base / target).resolve()
    if not path.is_relative_to(base.resolve()):
        raise ValueError("reference escapes its root (including symlinks)")
    if not path.is_file():
        raise ValueError(f"missing file {target}")
    return path


def validate_manifest(path: Path, repo_root: Path = ROOT, *, ready=False):
    path, repo = path.resolve(), repo_root.resolve()
    errors, warnings = [], []
    try:
        doc = read_json(path)
        hf_schema = read_json(repo / SCHEMA)["properties"]["charts"]["items"]
    except (OSError, ValueError, KeyError, TypeError) as exc:
        return [f"cannot load manifest or canonical HF schema: {exc}"], warnings
    if not path.is_relative_to(repo):
        return ["manifest must be within repository root"], warnings
    if not isinstance(doc, dict):
        return ["manifest must be a JSON object"], warnings
    for field in ("episode_id", "module_id", "source_commit", "status"):
        if not isinstance(doc.get(field), str) or not doc[field].strip():
            errors.append(f"{field}: nonempty string required")
    commit = doc.get("source_commit")
    if not isinstance(commit, str) or not SHA1.fullmatch(commit):
        errors.append("source_commit: full lowercase 40-hex Git SHA required")
    status = doc.get("status")
    if not isinstance(status, str) or status not in STATES:
        errors.append(f"status: expected {sorted(STATES)}")
    limitations = doc.get("limitations")
    if not ((isinstance(limitations, str) and limitations.strip()) or
            (isinstance(limitations, list) and limitations and
             all(isinstance(x, str) and x.strip() for x in limitations))):
        errors.append("limitations: nonempty text or list of nonempty strings required")
    charts = doc.get("charts")
    if not isinstance(charts, list):
        errors.append("charts: array required")
        return errors, warnings
    if status == "MEASURED" and not charts:
        errors.append("MEASURED requires at least one evidence chart")
    if status in ("BLOCKED", "PLAN_ONLY") and charts:
        errors.append("BLOCKED/PLAN_ONLY must not present charts as measured evidence")
    if ready and (status != "MEASURED" or not charts):
        errors.append("--ready requires MEASURED with at least one chart")
    seen = set()
    for i, chart in enumerate(charts):
        label = f"charts[{i}]"
        validate_schema(chart, hf_schema, label, errors)
        if not isinstance(chart, dict):
            continue
        ident = chart.get("chart_id")
        if isinstance(ident, str):
            if ident in seen:
                errors.append(f"{label}.chart_id: duplicate {ident}")
            seen.add(ident)
        sources = {}
        for key in ("chart_path", "data_source", "evidence_ref", "code_ref"):
            try:
                sources[key] = resolve_ref(chart.get(key), path.parent, repo,
                                           local_only=(key == "chart_path"))
            except (ValueError, OSError) as exc:
                errors.append(f"{label}.{key}: {exc}")
        digest = chart.get("dataset_hash")
        if digest is None:
            warnings.append(f"{label}: dataset_hash not provided; source integrity is unverified")
        elif not isinstance(digest, str) or not SHA256.fullmatch(digest):
            errors.append(f"{label}.dataset_hash: expected lowercase SHA-256")
        elif "data_source" in sources:
            actual = hashlib.sha256(sources["data_source"].read_bytes()).hexdigest()
            if actual != SHA256.fullmatch(digest).group(1):
                errors.append(f"{label}.dataset_hash: does not match data_source bytes")
        if chart.get("rights_status") == "BLOCKED":
            errors.append(f"{label}: blocked rights cannot render evidence")
        if ready and (chart.get("mobile_checked") is not True or
                      chart.get("desktop_checked") is not True):
            errors.append(f"{label}: mobile and desktop checks required for --ready")
    if ready and any("integrity is unverified" in w for w in warnings):
        errors.append("--ready requires verifiable source hashes")
    return errors, warnings


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--manifest", required=True, type=Path)
    ap.add_argument("--repo-root", type=Path, default=ROOT)
    ap.add_argument("--ready", action="store_true",
                    help="stricter evidence/render metadata gate (not human approval)")
    args = ap.parse_args()
    errors, warnings = validate_manifest(args.manifest, args.repo_root, ready=args.ready)
    for msg in warnings:
        print(f"WARN: {msg}")
    for msg in errors:
        print(f"ERROR: {msg}", file=sys.stderr)
    print("FAIL" if errors else "PASS: structural/provenance validation only")
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
