"""Pure diagnostic functions for synthetic contract tests, NOT an execution runner.

No data loader, fitting, publication or approval bypass. A subsequent reviewed
adapter may reuse these functions after explicit HF-02 activation.
"""
from collections import Counter
from itertools import combinations
import math

from audit_pr20 import ari, archived_pair


def require(ok, message):
    if not ok:
        raise ValueError(message)


def pending_gate(registry):
    """Fail closed at the current episode gate; not sufficient for activation.

    A future adapter must separately validate the official checkpoint, its
    recorded human decision, scope, hashes, and source commit. This module
    deliberately provides no path that returns authorization.
    """
    if registry.get("HF02") == "PENDING":
        raise PermissionError("HF-02 pending: fitting and promotion withheld")
    raise PermissionError("No reviewed execution adapter or explicit activation in BR-09")


def _labels(mapping):
    require(mapping and all(isinstance(i, str) and i for i in mapping), "stable IDs required")
    require(all(type(x) is int and x >= -1 for x in mapping.values()), "invalid label; -1 only noise")


def compare(a, b):
    """Compare on matched episode IDs, not position or cluster numbering.

    ARI on both assigned is conditional and may hide abstention. A sensitivity
    treats each noise episode as its own singleton (not one artificial cluster).
    Never give a degenerate comparison a perfect-agreement scientific meaning.
    """
    _labels(a)
    _labels(b)
    shared = sorted(a.keys() & b.keys())
    require(len(shared) >= 2, "fewer than two shared episode IDs")
    x, y = [a[i] for i in shared], [b[i] for i in shared]
    conditional, n = archived_pair(x, y)
    full = lambda v: [("assigned", c) if c >= 0 else ("noise", i)
                      for i, c in enumerate(v)]
    u, v = full(x), full(y)
    sensitivity = ari(u, v) if min(len(set(u)), len(set(v))) >= 2 else None
    transition = Counter(zip(x, y))
    return {
        "shared": len(shared), "only_a": sorted(a.keys() - b.keys()),
        "only_b": sorted(b.keys() - a.keys()),
        "assigned_a": sum(t >= 0 for t in x), "assigned_b": sum(t >= 0 for t in y),
        "assigned_both": n, "joint_coverage": n / len(shared),
        "assigned_ari": conditional, "singleton_noise_ari": sensitivity,
        "both_noise": sum(i == j == -1 for i, j in zip(x, y)),
        "noise_disagreement": sum((i == -1) != (j == -1) for i, j in zip(x, y)),
        "transitions": [{"a": i, "b": j, "n": count}
                        for (i, j), count in sorted(transition.items())],
    }


def consensus(partitions):
    """Pair coassignment across mechanisms, equal vote per mechanism.

    Caller supplies one predeclared representative per mechanism (average
    linkage primary, complete sensitivity separately). Missing or noise does
    not become evidence for or against coassignment. Report pair support and
    disagreement; not a posterior probability or artistic ground truth.
    """
    require(len(partitions) >= 2, "need at least two mechanisms")
    for mapping in partitions.values():
        _labels(mapping)
    universe = sorted(set.union(*(set(v) for v in partitions.values())))
    output = []
    for i, j in combinations(universe, 2):
        votes = [mapping[i] == mapping[j] for mapping in partitions.values()
                 if i in mapping and j in mapping and mapping[i] >= 0 and mapping[j] >= 0]
        support = len(votes)
        p = sum(votes) / support if support else None
        output.append({"i": i, "j": j, "votes": support, "available_mechanisms": len(partitions),
                       "consensus": p,
                       "disagreement": 4*p*(1-p) if support >= 2 else None})
    return output


def posterior_summary(probabilities):
    """Full Bernoulli-mixture posterior, not maximum-confidence alone."""
    require(len(probabilities) >= 1 and all(math.isfinite(p) and 0 <= p <= 1 for p in probabilities),
            "invalid probabilities")
    require(math.isclose(sum(probabilities), 1, abs_tol=1e-8), "posterior not normalized")
    ordered = sorted(probabilities, reverse=True)
    k = len(ordered)
    entropy = -sum(p * math.log(p) for p in ordered if p > 0)
    return {"max_probability": ordered[0],
            "margin": ordered[0] - ordered[1] if k > 1 else 1.0,
            "normalized_entropy": max(0.0, entropy/math.log(k)) if k > 1 else 0.0}
