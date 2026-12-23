"""Audit the fixed editorial proposal against T25 and T26, offline."""
import json
import re
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 't25'))
from temporal import read_inputs


def describe(x):
    counts = x.sum(1)
    shared = x @ x.T
    union = counts[:, None] + counts[None, :] - shared
    d = 1 - np.divide(shared, union, out=np.ones_like(shared, float), where=union > 0)
    return dict(distance=float(d[np.triu_indices(13, 1)].mean()),
                adjacent=float(np.diag(d, 1).mean()), sd=float(counts.std()),
                low=int(counts.min()), high=int(counts.max()), matrix=d.round(5).tolist())


def audit():
    rows, defs = read_inputs(HERE.parents[1])
    assert [r['EPISODE'] for r in rows] == [f'S{s:02}E{i:02}' for s in range(1, 32) for i in range(1, 14)]
    history = np.array([[int(any(int(r[c]) for c in cols)) for cols in defs.values()]
                        for r in rows]).reshape(31, 13, -1)
    base = json.loads((HERE.parent / 't26/results/scenario32.json').read_text())
    target = base['combined_expected_counts']
    assert list(target) == list(defs)
    raw = np.array([[int(k in card['motifs']) for k in defs] for card in base['illustrative_profiles']])
    header, *sections = (HERE / 'Temporada_32_Bob_Ross.md').read_text(encoding='utf8').split('## ')
    ledger = [line.strip('| ').split(' | ') for line in header.splitlines() if re.match(r'^\| .+? \| \d', line)]
    labels = [row[0] for row in ledger]
    cards = []
    for i, section in enumerate(sections, 1):
        title, why, tags, colors, _, prompt = section.strip().split('\n\n')
        assert title.startswith(f'{i:02} · ') and 'Bob Ross' in prompt
        tags = tags.split(' · ')[1].split(', ')
        assert set(tags) <= set(labels)
        cards.append(dict(title=title[5:], why=why, tags=tags, colors=colors.split(' · ')[1:], prompt=prompt))
    x = np.array([[int(k in c['tags']) for k in labels] for c in cards])
    assert x.shape == (13, 29) and len(np.unique(x, axis=0)) == 13
    assert len(set(c['prompt'] for c in cards)) == 13
    for col, (_, forecast, quota, ids), expected in zip(x.T, ledger, target.values(), strict=True):
        assert float(forecast) == round(expected, 3) and col.sum() == int(quota) == round(expected)
        assert ids == (', '.join(f'{i+1:02}' for i in np.flatnonzero(col)) or '—')
    rng = np.random.default_rng(20261223)
    control = [np.column_stack([rng.permutation(c) for c in x.T]).sum(1).std() for _ in range(1000)]
    stats = [describe(a) for a in history]
    med = {k: float(np.median([s[k] for s in stats])) for k in ('distance', 'adjacent', 'sd')}
    return dict(cards=cards, ledger=ledger, stats=stats+[describe(x)], raw=describe(raw),
                median=med, control=float(np.median(control)))


if __name__ == '__main__':
    result = audit()
    Path(sys.argv[1]).write_text(json.dumps(result, ensure_ascii=False), encoding='utf8')
    print(result['median'], result['control'], result['stats'][-1]['distance'])
