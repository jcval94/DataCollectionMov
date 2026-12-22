#!/usr/bin/env python3
"""Retrieve selected historical sources on demand; raw captures remain outside Git.

Review each edition's permissions first. Run with an explicit list of IDs and an
output directory outside the repository. No credentials, retries, or schedules.
A successful fetch is not a validation of the full historic text or its rights.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

from probe_catalog_sources import fetch, Page, decode

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "data/corpora/independencia_mexico/manifest.json"


def main() -> int:
    docs = {d["id"]: d for d in json.loads(MANIFEST.read_text())["documents"]}
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--list", action="store_true", help="List documents without accessing the network")
    p.add_argument("--only", nargs="+", choices=sorted(docs))
    p.add_argument("--output", type=Path)
    p.add_argument("--rights-reviewed", action="store_true", help="Confirm you reviewed rights for the selected digital editions")
    p.add_argument("--timeout", type=int, default=15)
    p.add_argument("--max-bytes", type=int, default=32 * 1024 * 1024)
    args = p.parse_args()
    if args.list:
        for d in docs.values():
            print(f"{d['id']}\t{d['date']}\t{d['title']}\t{d['source']['url']}")
        return 0
    if not args.only or not args.rights_reviewed or args.output is None:
        p.error("Use --only ID ... --rights-reviewed --output OUTSIDE_REPO")
    if args.timeout <= 0 or args.max_bytes <= 0:
        p.error("Timeout and maximum bytes must be positive")
    target = args.output.expanduser().resolve()
    if target == ROOT or ROOT in target.parents:
        p.error("Choose a destination outside the repository")
    if target.exists():
        p.error("Choose a new output directory; captures are never overwritten")
    target.mkdir(parents=True)
    receipts = []
    for key in dict.fromkeys(args.only):
        source = docs[key]["source"]
        rec = {"id": key, "requested_url": source["url"], "publisher": source["publisher"],
               "edition": source["edition"], "locator": source["locator"],
               "rights_reviewed_by_operator": True,
               "checked_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds")}
        try:
            raw, meta = fetch(source["url"], args.timeout, args.max_bytes)
            rec.update(meta)
            if meta["truncated"]:
                raise ValueError("Exceeded byte limit; no file persisted")
            is_pdf = source["format"] == "pdf"
            if is_pdf and not raw.startswith(b"%PDF-"):
                raise ValueError("Expected PDF signature")
            if not is_pdf:
                if "html" not in meta["content_type"].lower():
                    raise ValueError("Expected HTML content type")
                parser = Page()
                parser.feed(decode(raw))
                if len(parser.text()) < 80:
                    raise ValueError("HTML has insufficient readable text")
                rec["page_title"] = "".join(parser.title).strip()
            path = target / f"{key}.{source['format']}"
            path.write_bytes(raw)
            assert hashlib.sha256(path.read_bytes()).hexdigest() == meta["sha256"]
            rec.update(status="CAPTURED_UNVALIDATED_CONTENT", local_path=path.name,
                       note="Original response bytes; edition identity, full text and OCR not yet audited.")
        except Exception as exc:
            rec.update(status="FAILED", detail=f"{type(exc).__name__}: {exc}"[:300], local_path=None)
        receipts.append(rec)
        (target / "receipts.json").write_text(json.dumps(receipts, ensure_ascii=False, indent=2)+"\n")
        print(key, rec["status"])
    return int(any(r["status"] == "FAILED" for r in receipts))


if __name__ == "__main__":
    raise SystemExit(main())
