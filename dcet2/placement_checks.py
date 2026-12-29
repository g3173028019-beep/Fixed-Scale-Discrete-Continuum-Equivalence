"""Finite exact tests of the annular Walsh lift in placement_lift.md.

This checks two different rational reversible path steps, exterior cutoffs,
every Walsh matrix entry, and one mixed word. It does not certify growth.
"""

from fractions import Fraction as F


N = 39
radius = 25
widths = (1, 0, 2, 1)
blocks = [((1 << b) - 1) << sum(widths[:j]) for j, b in enumerate(widths)]


def height(x):
    return max(0, x - radius)


def labels(x):
    return range(1 << sum(widths[:height(x).bit_length()]))


sites = [(x, u) for x in range(N) for u in labels(x)]
mass = {(x, u): F(1, N * len(labels(x))) for x, u in sites}


def step(edges):
    P = {x: {} for x in range(N)}
    for x, p in enumerate(edges):
        P[x][x+1] = P[x+1][x] = p
    for x in P:
        P[x][x] = 1 - sum(P[x].values())
        assert P[x][x] >= F(1, 2)
    return P


def check_cutoff(P, beta):
    # The centered linear function gives a nonconstant direction above beta.
    f = [x - (N-1)//2 for x in range(N)]
    energy = sum(P[x][x+1] for x in range(N-1))
    assert energy < (1 - beta) * sum(v*v for v in f)
    # Positive pivots of beta I - P on the entire exterior.
    prev = None
    for x in range(radius+1, N):
        pivot = beta - P[x][x]
        if prev is not None:
            pivot -= P[x][x-1]**2 / prev
        assert pivot > 0
        prev = pivot


def lift(P):
    Q = {}
    for x, u in sites:
        row = Q[x, u] = {}
        for y, p in P[x].items():
            t, s = height(x), height(y)
            if t == s:
                row[y, u] = p
                continue
            high = max(t, s)
            selected = (high & -high).bit_length() - 1
            keep = ~blocks[selected]
            targets = [w for w in labels(y) if (w & keep) == (u & keep)]
            assert 1 <= len(targets) <= 2**max(widths)
            for w in targets:
                row[y, w] = p / len(targets)
        assert sum(row.values()) == 1
    for x, row in Q.items():
        for y, p in row.items():
            assert mass[x] * p == mass[y] * Q[y][x]
    return Q


def chi(mask, label):
    return (-1)**((mask & label).bit_count() % 2)


def check_walsh(P, Q):
    entries = 0
    for (x, u), row in Q.items():
        for y, p in P[x].items():
            # Independently test membership of two heights in the same
            # half-open slabs between consecutive cuts of each active block.
            for mask in labels(y):
                observed = sum(q * chi(mask, v)
                               for (z, v), q in row.items() if z == y)
                preserve = mask in labels(x)
                for j, block in enumerate(blocks):
                    if mask & block:
                        slab_x = (height(x) + (1 << j)) >> (j+1)
                        slab_y = (height(y) + (1 << j)) >> (j+1)
                        preserve &= slab_x == slab_y
                expected = p * chi(mask, u) if preserve else 0
                assert observed == expected
                entries += 1
    return entries


def apply(P, f):
    return {x: sum(p * f[y] for y, p in row.items()) for x, row in P.items()}


def run_checks():
    matrices = (step([F(1, 4)] * (N-1)),
                step([F(2 + (x % 2), 16) for x in range(N-1)]))
    cutoffs = (F(399, 400), F(1997, 2000))
    lifted = [lift(P) for P in matrices]
    entries = 0
    for P, Q, beta in zip(matrices, lifted, cutoffs):
        check_cutoff(P, beta)
        entries += check_walsh(P, Q)
    f, g = {x: F(1) for x in range(N)}, {s: F(1) for s in sites}
    for i in (1, 0, 1, 1, 0):
        f = apply(matrices[i], {x: a * (x - 17) for x, a in f.items()})
        g = apply(lifted[i], {s: a * (s[0] - 17) for s, a in g.items()})
        assert all(a == f[x] for (x, _), a in g.items())
    assert sum(f.values()) / N == sum(mass[s] * g[s] for s in sites)
    print(f"PL passed: {N} vertices, {len(sites)} lifts, 2 exterior cutoffs, "
          f"{entries} Walsh entries, 1 mixed word (rational arithmetic).")


if __name__ == "__main__":
    run_checks()
