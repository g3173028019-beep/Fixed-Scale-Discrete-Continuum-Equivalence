"""Finite checks supporting GM and GE. No graph truncation is a proof of either.

Use Python 3 and NumPy. The transport check uses a finite periodic test system,
and reports its exact integer marginal identities separately from the analysis.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import comb, log2, ceil
from random import Random
import numpy as np


def types(d, j):
    if d == 1:
        yield (j,)
    else:
        for i in range(j + 1):
            for rest in types(d - 1, j - i):
                yield (i,) + rest


def center(s, x):
    return 2 * s * (x // s) + s


def advance(s, q, x):
    c = center(s, x)
    return c + q if c < center(2 * s, x) else c - q


def anchor(u, x):
    j = sum(u)
    s = 1 << ((j // 2 + 1).bit_length() - 1)
    q = j - 2 * (s - 1)
    assert 0 <= q < 2 * s
    r = min(s, q)
    z = [advance(s, r, x[0]), advance(s, max(0, q - s), x[1])]
    z += [advance(s, r, x[i + 2]) + a for i, a in enumerate(u[:-1])]
    z += [2 * a + 1 for a in x[len(u) + 1 :]]
    return tuple(z)


def cell(z):
    return tuple((a - 1) // 2 for a in z)


def supdist(x, y):
    return max(abs(a - b) for a, b in zip(x, y))


def unit_shift(x, i, delta):
    return x[:i] + (x[i] + delta,) + x[i + 1 :]


def check_arrivals():
    for d, n, jmax, radius in ((1, 2, 62, 16), (2, 3, 14, 4), (4, 5, 8, 2)):
        grid = list(product(range(-radius, radius), repeat=n))
        seen = defaultdict(set)
        records = 0
        for j in range(jmax + 1):
            for u in types(d, j):
                for x in grid:
                    z = anchor(u, x)
                    seen[z].add(u)
                    records += 1
                    if j == 0:
                        assert cell(z) == x
                    assert supdist(cell(z), x) <= j + 1
        mx = max(map(len, seen.values()))
        assert mx <= 2**d
        print(f"GM1 signed d={d} n={n} arrivals={records} max types/anchor={mx} <= {2**d}")

    rng = Random(271226)
    count = 0
    for d in (1, 2, 4, 7):
        for k in range(23):
            s = 1 << k
            for q in (0, s - 1, s, 2 * s - 1):
                for _ in range(20):
                    j = 2 * (s - 1) + q
                    cuts = [0] + sorted(rng.randint(0, j) for _ in range(d - 1)) + [j]
                    u = tuple(b - a for a, b in zip(cuts, cuts[1:]))
                    v = tuple(max(0, a + rng.choice((-1, 0, 1))) for a in u)
                    x = tuple(rng.randint(-5 * s, 5 * s) for _ in range(d + 3))
                    assert supdist(anchor(u, x), anchor(v, x)) <= abs(sum(u) - sum(v)) + supdist(u, v)
                    z = anchor(u, x)
                    # The parent interval is identified after subtracting type shifts.
                    for i in range(d + 1):
                        adjusted = z[i] - (u[i - 2] if i >= 2 else 0)
                        assert adjusted // (4 * s) == x[i] // (2 * s)
                        assert adjusted % (4 * s) != 0
                    count += 1
    print(f"GM1 boundary clocks, signed coordinates and cube tags: {count} tests")


def check_constants():
    # Explicit d=4,n=5 reserves for (4),(6). Bound the infinite positive
    # series by its first term divided by one minus a ratio upper bound.
    d, n = 4, 5
    b, r = Fraction(1, 2**12), Fraction(1, 2**224)
    p0 = (1 - r) ** d
    reserve = d * p0 * r / (1 - p0)
    first = comb(d + 1, d - 1) * p0 * r**2 * 7**n / ((1 - p0) * b ** (3 * n))
    ratio = Fraction(d + 2, 3) * r * Fraction(9, 7) ** n * b ** (-n)
    total = first / (1 - ratio)
    child = 2 * n * b + d * 25**n * r
    assert ratio < 1 and total < reserve and child < Fraction(1, 64)
    print(f"GM2 exact d=4,n=5: flow/reserve <= {float(total/reserve):.4g}, child sum <= {float(child):.6g}")


def check_periodic_transport():
    # j<=6, so all stages fit a periodic length-8 test in every coordinate.
    # We use integer multiples of mu and q, then multiply all marginal targets
    # by d to split the return flow among the d level-one types exactly.
    d, n, period, last = 2, 3, 8, 6
    heads = list(product(range(period), repeat=n))
    mass = {x: 1024 ** (n * (period // 2) - sum(min(a, period - a) for a in x)) for x in heads}
    tweight = {u: 2 ** (180 * (last - j)) for j in range(1, last + 1) for u in types(d, j)}
    assert 2 * (1 << ((last // 2 + 1).bit_length() - 1)) <= period

    def mod(x, size=period):
        return tuple(a % size for a in x)

    def pdist(a, b, size=period, norm=sum):
        return norm(min((x - y) % size, (y - x) % size) for x, y in zip(a, b))

    resets, expected, flow = Counter(), Counter(), Counter()
    for u, q in tweight.items():
        for x in heads:
            amount = q * mass[x]
            z = anchor(u, x)
            cluster = (u, mod(z, 2 * period))
            expected[cluster] += d * amount
            if sum(u) == 1:
                continue
            y = cell(z)
            resets[cluster, mod(y)] += d * amount
            at = x
            for i in range(n):
                while at[i] != y[i]:
                    nxt = unit_shift(at, i, 1 if at[i] < y[i] else -1)
                    flow[mod(at), mod(nxt)] += amount
                    at = nxt
            assert at == y

    incoming = defaultdict(dict)
    for (y, x), value in flow.items():
        incoming[x][y] = value
        assert pdist(x, y) == 1
    for u in types(d, 1):
        for x in heads:
            cluster = (u, mod(anchor(u, x), 2 * period))
            remain = d * tweight[u] * mass[x] - sum(incoming[x].values())
            assert remain > 0
            resets[cluster, x] += remain
            for y, value in incoming[x].items():
                # Reverse the path contribution, not the original high assignment.
                resets[cluster, y] += value

    actual, target_heads = Counter(), Counter()
    representatives = {}
    for (cl, y), value in resets.items():
        assert value > 0
        actual[cl] += value
        target_heads[y] += value
        representatives[cl] = y
        assert pdist(cl[1], tuple(2 * a + 1 for a in y), 2 * period, max) <= 4
    assert actual == expected
    assert all(target_heads[x] == d * mass[x] * sum(tweight.values()) for x in heads)
    print(f"GM2 periodic exact integer transport: {len(heads)} heads, {len(expected)} nonheads, {len(resets)} allowed pairs")

    # For every pair of sites in equal/adjacent cells, exhibit the path via the
    # selected positive reset edges, then the positive grid edges, then resets.
    # Equal outcomes need no reset at the heads. Do not use a spectral proxy.
    cells = {x: {(x, 0)} for x in heads}
    for cluster, y in representatives.items():
        x = mod(cell(cluster[1]))
        assert pdist(x, y) <= 2 * n
        cells[x].add((y, 1))
    longest, pairs = 0, 0
    for x in heads:
        for y in [x] + [mod(unit_shift(x, i, 1)) for i in range(n)]:
            for a, cost1 in cells[x]:
                for b, cost2 in cells[y]:
                    length = cost1 + pdist(a, b) + cost2
                    assert length <= 3 + 4 * n
                    longest = max(longest, length)
                    pairs += 1
    print(f"GM9 periodic connectivity: {pairs} same/adjacent-cell head path classes; max witness length {longest}")


def check_conditional_operators():
    mu = np.arange(1.0, 21.0)
    mu /= mu.sum()
    maps = [
        np.arange(20) // 4,
        np.arange(20) % 4,
        (7 * np.arange(20) + 2) % 6,
        (3 * np.arange(20) + 4) % 5,
    ]
    p = np.array([0.8, 0.1, 0.08, 0.02])
    profiles = [np.sqrt(p), np.array([0.5, 0.5, 0.5, 0.5]), np.array([0.0, 0.6, 0.8, 0.0])]
    incidence = [np.eye(t.max() + 1)[t] for t in maps]
    marginal = [mu @ inc for inc in incidence]
    pi = np.concatenate([p[i] * marg for i, marg in enumerate(marginal)])
    residual = 0.0
    for w in profiles:
        blocks = []
        for i in range(len(p)):
            row = []
            for j in range(len(p)):
                t = ((incidence[i].T * mu) @ incidence[j]) / marginal[i][:, None]
                row.append(w[i] * w[j] * np.sqrt(p[j] / p[i]) * t)
            blocks.append(row)
        W = np.block(blocks)
        sym = np.sqrt(pi[:, None] / pi[None, :]) * W
        assert np.max(np.abs(sym - sym.T)) < 1e-13
        values = np.linalg.eigvalsh(sym)
        assert values[0] > -1e-13 and values[-1] < 1 + 1e-13
        def amplitudes(profile):
            return np.concatenate([np.full(len(marg), profile[i] / np.sqrt(p[i])) for i, marg in enumerate(marginal)])
        for other in profiles:
            err = W @ amplitudes(other) - np.dot(w, other) * amplitudes(w)
            residual = max(residual, np.max(np.abs(err)))
    assert residual < 1e-13
    print(f"GM12-14 nonnested conditional merge matrices: max transfer residual {residual:.2g}")


def check_signed_moments():
    # p=(1,0). Include v=(-1,10),m=(0,10) across opposite lexicographic
    # signs and v=(0,10),m=(1,10) on the same side; also test p+p.
    p = (1, 0)
    neg = lambda v: (-v[0], -v[1])
    high = [(0, 10), (1, 10), (1, -10), (2, 0)]
    signed = high + list(map(neg, high))
    roots = (1 + 0j, 1j, -1 + 0j, -1j)
    eps = 1 / 8
    c = ((1 + eps**2) ** 1.5 - 1) / (2 * eps**2)
    kappa = (1-c)**1.5 * eps**3 / (1+eps**2)**1.5
    tests = [(p, (2, 0), 1), ((-1, 10), (0, 10), 1 + kappa / 16), ((0, 10), (1, 10), 1 + kappa / 16)]
    accum = np.zeros(len(tests), dtype=complex)
    cov = np.zeros((len(signed), len(signed)), dtype=complex)
    count = 0
    for low in roots:
        V = {p: low, neg(p): low.conjugate()}
        F = np.zeros_like(cov)
        for i, v in enumerate(signed):
            for j, m in enumerate(signed):
                diff = (m[0]-v[0], m[1]-v[1])
                if diff in V:
                    F[i, j] = V[diff].conjugate()/16
        val, vec = np.linalg.eigh(np.eye(len(F)) + F)
        sqrt = (vec * np.sqrt(val)) @ vec.T.conjugate()
        for z, *sigma in product(roots, repeat=1 + len(high)):
            hv = sqrt @ np.array(sigma + [a.conjugate() for a in sigma])
            assert np.max(abs(hv[:len(high)] - hv[len(high):].conjugate())) < 1e-12
            cov += np.outer(hv, hv.conjugate())
            V.update(zip(signed, hv))
            R = {}
            for v in [p] + high:
                R[v] = (1 + eps * (np.sqrt(c)*z + np.sqrt(1-c)*V[v])) / np.sqrt(1+eps**2)
                R[neg(v)] = R[v].conjugate()
            for i, (v, m, _) in enumerate(tests):
                accum[i] += R[p] * R[v] * R[m].conjugate()
            count += 1
    err = max(abs(accum/count - [v[2] for v in tests]))
    assert err < 1e-12 and np.max(abs(cov/count - np.eye(len(cov)))) < 1e-12
    print(f"GM15-17 signed conditional cubic test: {count} outcomes, max residual {err:.2g}")


def check_gate_graph():
    # Near-critical logarithmic example, L(2^k)=(k+1)^2. Store the first
    # string bit at the least significant binary position for low-mask writes.
    m = [0] + [1 + ceil(2 * log2(k + 1)) for k in range(1, 70)]
    tags = [0]
    mask = lambda length: (1 << length) - 1
    for k in range(1, len(m)):
        q = next(i for i in range(1 << m[k])
                 if all((i & mask(m[h])) != tags[h] for h in range(1, k)))
        tags.append(q)
    A = max(b - a for a, b in zip(m, m[1:]))

    def tag(k, string):
        return (string & ~mask(m[k])) | tags[k]

    def gate_coordinate(g):
        a = abs(g + 1)
        return (a & -a).bit_length() - 1

    def flips(g, string):
        k = gate_coordinate(g)
        if k < 0:
            return set()
        values = {string ^ (1 << i) for i in range(m[k], m[k+1])}
        if string == tag(k, string):
            values.add(tag(k+1, string))
        if string == tag(k+1, string):
            for q in range(1 << (m[k+1]-m[k])):
                values.add((string & ~mask(m[k+1])) | (q << m[k]) | tags[k])
        return values

    def arrival(u, x, string):
        j = sum(u)
        k = (j + 1).bit_length() - 1
        s = 1 << k
        q = j + 1 - s
        z = tuple(advance(s, q, a) + b for a, b in zip(x, (0,) + u[:-1]))
        return cell(z), tag(k, string)

    rng = Random(271227)
    comparisons = 0
    for d in (1, 2, 4):
        for k in range(22):
            s = 1 << k
            for _ in range(50):
                j = 2 * s - 2  # final tick before the gate
                cuts = [0] + sorted(rng.randint(0, j) for _ in range(d - 1)) + [j]
                u = tuple(b-a for a, b in zip(cuts, cuts[1:]))
                x = tuple(rng.randint(-7 * s, 7 * s) for _ in range(d))
                string = rng.randrange(1 << 18)
                y, first = arrival(u, x, string)
                y2, next_string = arrival(unit_shift(u, rng.randrange(d), 1), x, string)
                assert supdist(y, y2) <= 1
                assert gate_coordinate(y2[0]) == k
                assert next_string in flips(y2[0], first) and first in flips(y2[0], next_string)
                comparisons += 1
    print(f"GE2 signed dyadic gate arrivals and inverses: {comparisons} tests")

    # Complete finite-radius BFS on the infinite gate graph. In particular
    # center on an extremely high gate and permit reverse/forward repetitions.
    tests, max_suffix, max_ball = 0, 0, 0
    for center in (-1, 0, 2**20 - 1, -2**31 - 1):
        high_gate = max(0, gate_coordinate(center))
        for string in (0, 15467, tags[high_gate], tags[high_gate + 1]):
            seen = frontier = {(center, string)}
            for r in range(1, 34):
                candidates = set()
                for g, t in frontier:
                    candidates.update(((g-1, t), (g+1, t)))
                    candidates.update((g, v) for v in flips(g, t))
                frontier = candidates - seen
                seen = seen | frontier
                K = (2*r).bit_length()
                tails = {t >> m[K] for _, t in seen}
                assert len(tails) <= 3 * 2**A
                assert len(seen) <= (2*r + 1) * 3 * (2**(m[K]+A))
                max_suffix = max(max_suffix, len(tails))
                max_ball = max(max_ball, len(seen))
                tests += 1
    print(f"GE1 exact d=1 BFS to radius 33: {tests} ball tests, max size={max_ball}, max suffix count={max_suffix}")


def check_phase_tags():
    # A noncentral self-opposite component around a square annulus, as well
    # as translated components spaced by an exact multiple of the grid order.
    H, L = 2, 1
    low = set(product(range(-H, H+1), repeat=2))
    ring = {(i, j) for i, j in product(range(-6, 7, 2), repeat=2) if max(abs(i), abs(j)) == 6}
    K = len(low) + len(ring) + 8
    Q = H * (K - 1) + L + 1
    codes = {v: 0 for v in low | ring}
    for g in (-2, -1, 1, 2):
        for i in (0, 1):
            codes[(g*Q, (1 if g > 0 else -1) * i)] = g
    assert len(codes) == K
    count = 0
    for p in product(range(-L, L+1), repeat=2):
        for m, v in product(codes, repeat=2):
            residual = (p[0]+v[0]-m[0], p[1]+v[1]-m[1])
            resonance = residual == (0, 0)
            retained = (codes[p]+codes[v]-codes[m]) % (2*K+1) == 0 and all(a % Q == 0 for a in residual)
            assert resonance == retained
            count += 1
    print(f"GM10 exact phase codes: {count} products, including grid aliases and a self-opposite annulus")


if __name__ == "__main__":
    check_arrivals()
    check_constants()
    check_periodic_transport()
    check_conditional_operators()
    check_signed_moments()
    check_gate_graph()
    check_phase_tags()
