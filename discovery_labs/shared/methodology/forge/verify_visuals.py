"""Check mechanism and validation coverage against the active catalog."""
import json
from pathlib import Path

base = Path(__file__).resolve().parent
catalog = json.loads((base/'catalog.json').read_text(encoding='utf8'))
rows = {}
for line in (base/'VISUALES.md').read_text(encoding='utf8').splitlines():
    if line.startswith('| ALG-'):
        key, name, mechanism, check = [s.strip() for s in line.strip('|').split('|')]
        assert key not in rows and min(len(mechanism), len(check)) >= 45, key
        rows[key] = (name, mechanism, check)
assert len(rows) == len(set(v[1] for v in rows.values())) == len(set(v[2] for v in rows.values()))
for item in catalog:
    assert rows[item['id']][0] == item['name'], item['id']
extras = set(rows) - {item['id'] for item in catalog}
assert extras <= {f'ALG-{i}' for i in range(113,121)}, extras
print(len(catalog), 'active,', len(extras), 'reserved,', len(rows), 'visual guides')
