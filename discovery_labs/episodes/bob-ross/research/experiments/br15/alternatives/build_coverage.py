"""Generate a fixed-scale, data-driven cover figure from the audit manifest."""
import argparse
import json
from datetime import datetime
from zoneinfo import ZoneInfo
from pathlib import Path

def build(a):
    n = a["catalogue_candidates"]
    stamp = datetime.fromisoformat(a["source_receipts"]["episodes"]["retrieved_utc"]).astimezone(ZoneInfo("America/Mexico_City")).strftime("%d %b %Y")
    rows = [
        ("Season / episode matched", a["matched_positions"], "#14675b"),
        ("Title confirmed", a["title_matches"], "#14675b"),
        ("Valid episode ratings", a["statuses"].get("VALID", 0), "#a7382b"),
    ]
    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="880" height="295" viewBox="0 0 880 295" role="img" aria-label="TVmaze identification versus rating coverage">',
        '<rect width="880" height="295" fill="#faf8f2"/>',
        '<g font-family="Arial,sans-serif" fill="#203e37">',
        '<text x="28" y="34" font-size="22" font-weight="bold">TVmaze: episode identification is not rating coverage</text>',
        f'<text x="28" y="58" font-size="13">Original Joy of Painting catalogue | {n} candidates | {stamp} snapshot</text>',
    ]
    for i, (label, value, color) in enumerate(rows):
        y = 90 + 58*i
        width = 420 * value / n
        out.extend([
            f'<text x="28" y="{y+19}" font-size="15">{label}</text>',
            f'<rect x="263" y="{y}" width="420" height="26" fill="#deded5" rx="3"/>',
            f'<rect x="263" y="{y}" width="{width:.2f}" height="26" fill="{color}" rx="3"/>',
            f'<text x="700" y="{y+19}" font-size="15" font-weight="bold">{value}/{n} ({100*value/n:.1f}%)</text>',
        ])
    out.extend([
        '<text x="28" y="275" font-size="12">Source: TVmaze API (CC BY-SA) and FiveThirtyEight catalogue (CC BY 4.0). Null is not zero.</text>',
        '</g></svg>',
    ])
    return "\n".join(out) + "\n"

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--audit", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    a.output.write_text(build(json.loads(a.audit.read_text())), encoding="utf-8")
