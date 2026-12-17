"""Independent checks of five pilot stories. Python 3.10+, offline, aggregate output only."""
import csv
import gzip
import hashlib
import io
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

# Compressed and original hashes from the three pilot manifests.
HASHES = {
    "openflights-red-aerea/data/airports.dat.gz": [
        "322dfca0fe60bc85712849b5955a2e75577352de785e87f9bcb31be181495d1b",
        "9387cdb38df5bd664da823f8ccb69fdd9b33a1888f5b7cca09c34a3cd9ff59f9"
    ],
    "openflights-red-aerea/data/routes.dat.gz": [
        "a9377656e009e466db4110aa37306d7ca5753c7ea4161dc2b9190e75f4536507",
        "bd373706238134f619c624c606dccc74c05c2582a977c489c81de501735f2390"
    ],
    "nasa-exoplanetas/data/snapshot.csv.gz": [
        "3f9ab54aa49452e13404bab56868ee8da65e9f6d161a1540f435666339f38c17",
        "3e576b6d1776d1ee292f11b6244885757af746783f06ccef98e45787ab24a01d"
    ],
    "nyc-ratas/data/snapshot.csv.gz": [
        "1885db145a3e57630b06f038bc9737c8fdb4c1f7c433fb67abf9913a86046725",
        "3fc482fefe5f137956dc70e15d4f1aee63666150a92f2bd78aea4bed75146e0d"
    ]
}


def rows(root, name):
    data = (root / name).read_bytes()
    raw = gzip.decompress(data)
    if [hashlib.sha256(x).hexdigest() for x in (data, raw)] != HASHES[name]:
        raise ValueError(f"Unexpected snapshot: {name}")
    return csv.reader(io.StringIO(raw.decode("utf-8-sig"), newline=""))


def outside(graph, removed):
    remaining = set(graph).difference(removed)
    size = len(remaining)
    largest = 0
    while remaining:
        todo = [remaining.pop()]
        count = 0
        while todo:
            node = todo.pop()
            count += 1
            for neighbor in graph[node]:
                if neighbor in remaining:
                    remaining.remove(neighbor)
                    todo.append(neighbor)
        largest = max(largest, count)
    return size - largest


def flights(root):
    coords = {r[0]: (math.radians(float(r[6])), math.radians(float(r[7])))
              for r in rows(root, "openflights-red-aerea/data/airports.dat.gz")}
    graph = defaultdict(set)
    for r in rows(root, "openflights-red-aerea/data/routes.dat.gz"):
        a, b = r[3], r[5]
        if a != b and a in coords and b in coords and r[7] == "0":
            graph[a].add(b)
            graph[b].add(a)
    order = sorted(graph, key=lambda k: (-len(graph[k]), int(k)))
    # A latitude gap alone supplies a lower bound on spherical distance.
    radius = 250 / 6371.0088
    limit = math.sin(radius / 2) ** 2
    pairs = linked = 0
    by_lat = sorted(graph, key=coords.get)
    for i, a in enumerate(by_lat):
        x, y = coords[a]
        for j in range(i + 1, len(by_lat)):
            b = by_lat[j]
            u, v = coords[b]
            if u - x > radius:
                break
            h = math.sin((u-x)/2)**2 + math.cos(x)*math.cos(u)*math.sin((v-y)/2)**2
            if h <= limit:
                pairs += 1
                linked += b in graph[a]
    return dict(nodes=len(graph), outside_before=outside(graph, []),
                outside_after=outside(graph, order[:10]), near=pairs, linked=linked)


def planets(root):
    source = rows(root, "nasa-exoplanetas/data/snapshot.csv.gz")
    header = next(source)
    total = measured = similar = 0
    for row in source:
        r = dict(zip(header, row))
        total += 1
        if r["pl_rade"] and r["pl_radelim"] and float(r["pl_radelim"]) == 0:
            measured += 1
            similar += 0.8 <= float(r["pl_rade"]) <= 1.25
    return dict(total=total, measured=measured, similar=similar)


def inspections(root):
    source = rows(root, "nyc-ratas/data/snapshot.csv.gz")
    next(source)
    borough = dict(zip("12345", ["Manhattan","Bronx","Brooklyn","Queens","Staten Island"]))
    positive = {"Failed for Rat Activity", "Failed for Rat Activity and Other Reason"}
    known = positive | {"Passed", "Failed for Other Reason"}
    season = {1:"W", 2:"W", 12:"W", 6:"S", 7:"S", 8:"S"}
    first, paired = {}, defaultdict(dict)
    counts = Counter()
    seen = set()
    for row in source:
        job, date, kind, area, result, lot = row
        if kind != "Initial" or result not in known or tuple(row) in seen:
            continue
        seen.add(tuple(row))
        flag = int(result in positive)
        period = season.get(int(date[5:7]))
        counts[area] += flag
        if period:
            counts[period] += 1
            counts[period + "+"] += flag
        if len(lot) != 10 or not lot.isdigit() or borough.get(lot[0]) != area:
            continue
        event = (date, job, flag)
        first[lot] = min(first.get(lot, event), event)
        if period:
            paired[lot][period] = min(paired[lot].get(period, event), event)
    out = {}
    for area in ("Bronx", "Brooklyn"):
        flags = [v[2] for k,v in first.items() if borough[k[0]] == area]
        out[area] = [counts[area], sum(flags), len(flags)]
    both = [v for v in paired.values() if len(v) == 2]
    out["events"] = [[counts[s+"+"],counts[s]] for s in ("W","S")]
    out["matched"] = [sum(v[s][2] for v in both) for s in ("W","S")] + [len(both)]
    return out


def results(root):
    return {"flights": flights(root), "planets": planets(root), "nyc": inspections(root)}


if __name__ == "__main__":
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "discovery_labs/pilots")
    actual = results(root)
    print(json.dumps(actual, indent=2))
    expected = {
        "flights": dict(nodes=3214, outside_before=26, outside_after=75, near=10594, linked=1507),
        "planets": dict(total=6090, measured=4542, similar=471),
        "nyc": {"Bronx": [8541, 4217, 16650], "Brooklyn": [13887, 8855, 42528],
                "events": [[7427, 29443], [8796, 42036]], "matched": [3951, 3833, 18007]},
    }
    if actual != expected:
        raise SystemExit("Mismatch against the reviewed pilot counts")
