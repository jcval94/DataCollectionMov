"""Nested season-block validation. Run python -B train.py NEW_RESULTS.json"""
import itertools
import json
from pathlib import Path
import sys
import numpy as np
from scipy.special import expit
from scipy.optimize import minimize

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "t25"))
from temporal import read_inputs
from pca import matrix

SEEDS = (20261223, 41, 173)
EPOCHS = (5, 10, 20, 40, 80, 120)
BLOCKS = np.array_split(np.arange(1, 32), 5)
WIDTH = 64
KEEP = .8


def network(seed):
    rng = np.random.default_rng(seed)
    sizes = [29] + [WIDTH] * 9 + [1]
    params = []
    for i, j in zip(sizes, sizes[1:]):
        params.extend([rng.normal(size=(i, j)) / np.sqrt(i), np.zeros(j)])
    return params


def forward(x, params, rng=None):
    cache = []
    for i in range(0, len(params), 2):
        z = x @ params[i] + params[i+1]
        if i == len(params)-2:
            return z[:, 0], (cache, x)
        a = np.tanh(z)
        mask = 1. if rng is None else (rng.random(a.shape) < KEEP) / KEEP
        cache.append((x, a, mask))
        x = a * mask if i == 0 else x + .35 * a * mask


def backward(params, state, grad):
    cache, x = state
    out = [None] * len(params)
    out[-2:] = [x.T @ grad[:, None], np.array([grad.sum()])]
    dx = grad[:, None] @ params[-2].T
    for j in reversed(range(len(cache))):
        x, a, mask = cache[j]
        dz = dx * (1 - a*a) * mask * (.35 if j else 1.)
        out[2*j:2*j+2] = [x.T @ dz, dz.sum(0)]
        dx = dz @ params[2*j].T + (dx if j else 0.)
    return out


def groups(y):
    # Equal weight for each season pair within each held-out block.
    return [(np.flatnonzero(y == b), np.flatnonzero(y == a))
            for a, b in itertools.combinations(np.unique(y), 2)]


def rank_score(y, p):
    scores = []
    for hi, lo in groups(y):
        d = p[hi, None] - p[lo]
        scores.append(((d > 1e-10) + .5*(abs(d) <= 1e-10)).mean())
    return float(np.mean(scores))


def comparisons(y):
    pairs = []
    for block in BLOCKS:
        ids = np.flatnonzero(np.isin(y, block))
        for hi, lo in groups(y[ids]):
            pairs.append((np.repeat(ids[hi], len(lo)), np.tile(ids[lo], len(hi))))
    a, b = map(np.concatenate, zip(*pairs))
    w = np.concatenate([np.full(len(i), 1/(len(i)*len(pairs))) for i, _ in pairs])
    return a, b, w


def loss_grad(pred, target, pairs):
    res = pred - target
    weight = 1. if pairs is None else .15
    loss = weight * np.mean(res**2)
    grad = 2 * weight * res / len(res)
    if pairs is not None:
        a, b, w = pairs
        d = pred[b] - pred[a]
        loss += np.logaddexp(0, d) @ w
        g = expit(d) * w
        grad += np.bincount(b, g, len(pred)) - np.bincount(a, g, len(pred))
    return loss, grad


def fit(x, y, z, seed, pairwise, epochs):
    rng = np.random.default_rng(seed + 1)
    mean = x.mean(0)
    scale = x.std(0).clip(.2)
    x, z = (x-mean)/scale, (z-mean)/scale
    target = (y-y.mean())/y.std()
    pairs = comparisons(y) if pairwise else None
    params = network(seed)
    m, v = [[np.zeros_like(q) for q in params] for _ in range(2)]
    for step in range(1, epochs+1):
        pred, state = forward(x, params, rng)
        _, grad = loss_grad(pred, target, pairs)
        grads = backward(params, state, grad)
        norm = np.sqrt(sum((g*g).sum() for g in grads))
        lr = .0001 + .00065*(1+np.cos(np.pi*step/EPOCHS[-1]))
        for i, (p, g) in enumerate(zip(params, grads)):
            g /= max(1., norm/2)
            m[i] = .9*m[i] + .1*g
            v[i] = .999*v[i] + .001*g*g
            if i % 2 == 0:
                p *= 1 - lr*.01
            p -= lr*(m[i]/(1-.9**step))/(np.sqrt(v[i]/(1-.999**step))+1e-8)
        if step in EPOCHS:
            yield forward(z, params)[0]*y.std()+y.mean()


def linear_fit(x, y, z, penalties):
    mean, scale = x.mean(0), x.std(0).clip(.2)
    x = (x - mean) / scale
    target, pairs = (y-y.mean()) / y.std(), comparisons(y)
    for reg in penalties:
        def objective(beta):
            loss, grad = loss_grad(x @ beta, target, pairs)
            return loss + reg * (beta @ beta) / 2, x.T @ grad + reg * beta
        opt = minimize(objective, np.zeros(x.shape[1]), jac=True, method='L-BFGS-B')
        assert opt.success
        yield ((z - mean) / scale @ opt.x) * y.std() + y.mean()


def experiment(args):
    x, y, seed, pairwise, i = args
    test = np.isin(y, BLOCKS[i])
    linear = seed is None
    grid = (.001, .01, .1, 1., 10., 100.) if linear else EPOCHS

    def predict(tr, val, candidates):
        if linear:
            return linear_fit(x[tr], y[tr], x[val], candidates)
        return fit(x[tr], y[tr], x[val], seed, pairwise, candidates[-1])

    losses = []
    for j, block in enumerate(BLOCKS):
        if i == j:
            continue
        val = np.isin(y, block)
        tr = ~(test | val)
        assert not np.any(test & val)
        losses.append([1-rank_score(y[val], p) if pairwise else np.mean(abs(y[val]-p))
                       for p in predict(tr, val, grid)])
    curve = np.mean(losses, axis=0)
    chosen = grid[np.argmin(curve)]
    p = list(predict(~test, test, [chosen]))[-1]
    return dict(block=i+1, selected=chosen, inner_loss=curve.tolist(),
                order=rank_score(y[test], p), mae=float(abs(y[test]-p).mean()),
                predictions=p.tolist())


def check():
    x = np.random.default_rng(4).normal(size=(6, 29))
    y = np.arange(1, 7)
    params = network(3)
    for pairs in (None, comparisons(y)):
        def cost():
            p, state = forward(x, params, np.random.default_rng(42))
            loss, grad = loss_grad(p, y, pairs)
            return loss, backward(params, state, grad)
        _, grads = cost()
        for q, g in zip(params, grads):
            k = np.argmax(abs(g))
            old = q.flat[k]
            q.flat[k] = old + 1e-5
            plus = cost()[0]
            q.flat[k] = old - 1e-5
            minus = cost()[0]
            q.flat[k] = old
            np.testing.assert_allclose((plus-minus)/2e-5, g.flat[k], atol=1e-7)
    assert [rank_score(y, p) for p in (y, -y, y*0)] == [1, 0, .5]


def main():
    from multiprocessing import Pool
    check()
    rows, defs = read_inputs(HERE.parents[1])
    host = [r for r in rows if r['GUEST'] == '0']
    x = matrix(host, defs)
    y = np.array([int(r['EPISODE'][1:3]) for r in host])
    assert x.shape == (381, 29)
    tasks = [(x, y, s, pair, i) for pair in [False, True] for s in SEEDS for i in range(5)]
    tasks.extend((x, y, None, True, i) for i in range(5))
    results = []
    with Pool(4) as pool:
        for k, fold in enumerate(pool.imap(experiment, tasks)):
            if k % 5 == 0:
                results.append(dict(seed=tasks[k][2], pairwise=tasks[k][3], folds=[]))
            results[-1]['folds'].append(fold)
    for r in results:
        central = r['folds'][1:4]
        p = np.concatenate([f['predictions'] for f in central])
        actual = np.concatenate([y[np.isin(y, b)] for b in BLOCKS[1:4]])
        assert len(actual) == len(p) == 225 and np.isfinite(p).all()
        scores = [f['order'] for f in central]
        r.update(order=float(np.mean(scores)), mae=float(abs(actual-p).mean()),
                 middle=int(((p>=10.5)&(p<20.5)).sum()), block_range=[min(scores),max(scores)])
        print(r['pairwise'], r['seed'], r['order'], r['mae'], r['middle'], scores)
    summary = [{**r, 'folds': [{k:v for k,v in f.items() if k != 'predictions'}
                               for f in r['folds']]} for r in results]
    reference = HERE / 'metrics.json'
    if reference.exists():
        expected = json.loads(reference.read_text())
        assert len(expected) == len(summary)
        for a, b in zip(expected, summary):
            assert (a['seed'], a['pairwise']) == (b['seed'], b['pairwise'])
            for key in ('order', 'mae', 'middle'):
                np.testing.assert_allclose(a[key], b[key], atol=1e-6)
            for f, g in zip(a['folds'], b['folds']):
                assert f['selected'] == g['selected']
                np.testing.assert_allclose(f['inner_loss'], g['inner_loss'], atol=1e-6)
    with open(sys.argv[1], 'x') as f:
        json.dump(results, f, allow_nan=False, indent=2)


if __name__ == '__main__':
    main()
