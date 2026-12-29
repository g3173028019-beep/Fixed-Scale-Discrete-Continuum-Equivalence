"""Finite identities for Theorems D and E, without truncating any heat semigroup.

Run with Python and NumPy. The integer and rational checks are exact. The
conditional moment test uses float64 and reports its observed errors.
"""

from collections import Counter, defaultdict, deque
from fractions import Fraction
from itertools import product
from math import comb, isqrt
import platform
import random

import numpy as np


def sup_distance(x, y):
    return max(abs(a - b) for a, b in zip(x, y, strict=True))


def valuation(z):
    return (z & -z).bit_length() - 1 if z else -1


def dyadic(t, lattice):
    if t <= 1:
        return 0, 0
    b = t // 2 if lattice else t - 1
    q = 1 << (b.bit_length() - 1)
    return q, t - (2 * q if lattice else q + 1)


def spatial(x, u, lattice):
    q, s = dyadic(max(u), lattice)
    if not q:
        return x
    h = [a // (2 * q) for a in x]
    direction = [1 if a % 2 == 0 else -1 for a in h]
    center = [(2 * a + 1) * q for a in h]
    offset = [0] * (2 if lattice else 1) + [b - u[-1] for b in u[:-1]]
    offset += [0] * (len(x) - len(offset))
    moves = [s] * len(x)
    if lattice:
        moves = [min(q, s)] * len(x)
        moves[1] = max(0, s - q)
    return tuple(a + d * b + c for a, d, b, c in
                 zip(center, direction, moves, offset, strict=True))


def check_inverse(x, u, y, lattice):
    """Decode using the moving coordinates and a candidate cell and scale."""
    q, s = dyadic(max(u), lattice)
    h = [a // (2 * q) for a in x]
    center = [(2 * a + 1) * q for a in h]
    direction = [1 if a % 2 == 0 else -1 for a in h]
    if lattice:
        if s < q:
            assert (1 << valuation(y[1])) == q
            recovered_s = direction[0] * (y[0] - center[0])
        else:
            assert (1 << valuation(y[0])) == 2 * q
            recovered_s = q + direction[1] * (y[1] - center[1])
        radius = 2 * q + recovered_s
        motion = min(q, recovered_s)
        start = 2
    else:
        recovered_s = direction[0] * (y[0] - center[0])
        radius = q + 1 + recovered_s
        motion = recovered_s
        start = 1
    assert recovered_s == s
    diffs = [y[i] - center[i] - direction[i] * motion
             for i in range(start, start + len(u) - 1)]
    last = radius - max([0] + diffs)
    assert tuple([last + d for d in diffs] + [last]) == tuple(u)


def prefix_data(levels=64):
    # The exact choice L(2^k)=(1+k)^2. By the estimate following (4)
    # in E, the infinite reciprocal sum is <2+4*sum_{j>=2} j^-2 < 6.
    b = [0]
    for k in range(1, levels + 1):
        b.append(min(b[-1] + 1, ((k + 1) ** 2).bit_length() - 1))
    words, assigned = [], [[] for _ in range(6)]
    for m in b:
        def available():
            for tree in assigned:
                for v in range(1 << m):
                    if all((v & ((1 << j) - 1)) != w for j, w in tree):
                        yield tree, v
        tree, v = next(available())
        tree.append((m, v))
        words.append(v)
    overlap = max(sum((v & ((1 << m) - 1)) == w for m, w in zip(b, words))
                  for v in range(1 << b[-1]))
    assert overlap <= 6
    return b, words, overlap


def masks(b, words, x1):
    k = valuation(x1) - 1
    if k < 0:
        return ()
    mask = words[k] ^ (words[k + 1] & ((1 << b[k]) - 1))
    result = [mask] if mask else []
    if b[k + 1] > b[k]:
        result.append(1 << b[k])
    return tuple(result)


def check_spatial():
    rng = random.Random(20261227)
    b, words, overlap = prefix_data()
    print(f"E prefix check: {len(b)} scales, {b[-1]} final bits, "
          f"maximum overlap {overlap}/6")
    for lattice in (True, False):
        checks = scale_crossings = bit_moves = max_cost = 0
        for r in (1, 2, 4, 7):
            n = r + int(lattice)
            for k in range(41):
                q = 1 << k
                for _ in range(50):
                    last_t = (4 * q - 1) if lattice else 2 * q
                    t = rng.choice([last_t, last_t - 1,
                                    2 * q if lattice else q + 1,
                                    rng.randint(2, last_t)])
                    axis = rng.randrange(r)
                    u = [rng.randint(0, t) for _ in range(r)]
                    u[axis] = t
                    v = [max(0, j + rng.randint(-1, 1)) for j in u]
                    v[axis] = t + 1
                    x = tuple(rng.randint(-10 * q, 10 * q) for _ in range(n))
                    y, z = spatial(x, u, lattice), spatial(x, v, lattice)
                    cost = sup_distance(y, z)
                    assert cost <= 3
                    if t >= 2:
                        check_inverse(x, u, y, lattice)
                    check_inverse(x, v, z, lattice)
                    if lattice:
                        assert sup_distance(y, x) <= 2 * t
                    else:
                        assert sup_distance(y, x) <= 4 * t
                    old = max(0, dyadic(t, lattice)[0].bit_length() - 1)
                    new = dyadic(t + 1, lattice)[0].bit_length() - 1
                    if old != new:
                        assert new == old + 1
                        scale_crossings += 1
                        if not lattice:
                            original = rng.getrandbits(48)
                            start = (original >> b[old] << b[old]) | words[old]
                            goal = (original >> b[new] << b[new]) | words[new]
                            options = masks(b, words, z[0])
                            choices = {start: 0}
                            for bit in options:
                                for state, d in list(choices.items()):
                                    choices.setdefault(state ^ bit, d + 1)
                            cost += choices[goal]
                            bit_moves += choices[goal]
                            assert cost <= 5
                    checks += 1
                    max_cost = max(cost, max_cost)
        print(f"{'D' if lattice else 'E'} forward/inverse checks: {checks}, "
              f"scale transitions {scale_crossings}, bit moves {bit_moves}, "
              f"max neighbor cost {max_cost}")
    ball_sizes = []
    for origin in [0, 33, -(1 << 34)]:
        seed = (origin, 0)
        queue, seen = deque([(seed, 0)]), {seed}
        counts = Counter()
        while queue:
            (x, bits), d = queue.popleft()
            counts[d] += 1
            if d == 128:
                continue
            neighbors = [(x + 1, bits), (x - 1, bits)]
            neighbors.extend((x, bits ^ p) for p in masks(b, words, x))
            for y in neighbors:
                if y not in seen:
                    queue.append((y, d + 1))
                    seen.add(y)
        total = 0
        for radius in range(129):
            total += counts[radius]
            m = (1 + radius).bit_length() - 1
            assert total <= (2 * radius + 1) * 4 * (1 << b[m + 1])
            if m >= 5:
                assert total >= (2 * (radius // 2) + 1) * (1 << b[m - 4])
        ball_sizes.append(total)
    print("E binary graph, exact 128-balls from 0, 33, -2^34:", ball_sizes)


def check_mass_and_faces(r):
    """A finite periodic test of the local D2 identities and (5),(13).

    This uses a finite list of shells with the corresponding total mass Z.
    Its only purpose is to check the routing, grouping and transfer algebra.
    """
    n, side, top = r + 1, 8, 7
    X = tuple(product(range(side), repeat=n))
    types = tuple(product(range(top + 1), repeat=r))
    star = (1,) + (0,) * (r - 1)
    mu = {x: 16 ** (4 * n - sum(min(j, side - j) for j in x)) for x in X}
    base = 1 << (40 * n)
    p = {u: base ** (top - max(u)) for u in types}
    Z = sum(p.values())
    flows = defaultdict(Counter)
    sites = defaultdict(Counter)

    def anchor(x, u):
        q, _ = dyadic(max(u), True)
        size = max(1, 2 * q)
        return tuple(j - j % size for j in x)

    def wrap(x):
        return tuple(j % side for j in x)

    for u in types:
        if u == star:
            continue
        for x in X:
            loc = spatial(x, u, True)
            weight = p[u] * mu[x]
            sites[u][(anchor(x, u), wrap(loc))] += weight
            z = list(loc)
            for i, goal in enumerate(x):
                while z[i] != goal:
                    a = wrap(z)
                    z[i] += 1 if goal > z[i] else -1
                    flows[a][wrap(z)] += weight

    for x in X:
        available = p[star] * mu[x]
        out = sum(flows[x].values())
        assert 2 * out <= available
        sites[star][x, x] += available - out
        for y, mass in flows[x].items():
            sites[star][x, y] += mass
    location_mass = Counter()
    by_type = {}
    for u in types:
        by_type[u] = sum(sites[u].values())
        assert by_type[u] == sum(mu.values()) * p[u]
        for (_, loc), weight in sites[u].items():
            location_mass[loc] += weight
    assert all(location_mass[x] == Z * mu[x] for x in X)
    print(f"D2 r={r}: {len(X)} exact location balances, {len(types)} type "
          f"marginals, {sum(len(v) for v in flows.values())} flow edges")

    faces = []
    for n0 in range(top + 1):
        faces.append((n0,))
        if n0 < top:
            faces.append((n0, n0 + 1))
    groups = comparisons = 0
    for limits in product(faces, repeat=r):
        A = tuple(product(*limits))
        u_max = max(A, key=max)
        records = defaultdict(Counter)
        for u in A:
            for (x, _), mass in sites[u].items():
                records[anchor(x, u_max)][u] += mass
        # Unit vectors w on A for all 0-, 1- and 2-dimensional faces.
        coeffs = {1: [Fraction(1)], 2: [Fraction(3, 5), Fraction(4, 5)],
                  4: [Fraction(1, 2)] * 4}[len(A)]
        w = dict(zip(A, coeffs))
        assert sum(c * c for c in coeffs) == 1
        pA = sum(p[u] for u in A)
        assert all(isqrt(p[u]) ** 2 == p[u] for u in A)
        alpha = {u: w[u] / isqrt(p[u]) for u in A}
        for terms in records.values():
            group_mass = sum(terms.values())
            assert all(terms[u] * pA == group_mass * p[u] for u in A)
            # Test W_A alpha_i=<w_A,w_i> alpha_A on a coordinate basis.
            for u in A:
                out = pA * terms[u] * alpha[u] / (group_mass * isqrt(p[u]))
                assert out == w[u]
                comparisons += 1
            groups += 1
    print(f"D face projections r={r}: {groups} conditional groups and "
          f"{comparisons} exact transfer coefficients")


def check_conditionals():
    # Conditional real cubature and all triple slots for p=1,2. Index 2
    # appears as an output of p=1 times itself. Higher shifts require a
    # non-unit compensation between the unobserved profiles.
    eps = 1 / 8
    c = ((1 + eps**2)**1.5 - 1) / (3 * eps**2)
    kap = (1 - c)**1.5 * eps**3 / (1 + eps**2)**1.5
    modes = np.arange(1, 7)
    y = np.arange(29) * (2 * np.pi / 29)
    phi = np.sqrt(2) * np.cos(y[:, None] * modes[None, :])
    triple = np.einsum('ap,ai,aj->pij', phi[:, :2], phi, phi) / len(y)
    triple[np.abs(triple) < 1e-14] = 0
    ang = np.array([0, 0, 0, 0, 1, 2]) * np.sqrt(kap) / 10
    omega = 1 / np.cos(ang[:, None] - ang[None, :])
    expected = triple * omega[None, :, :]
    cov = np.zeros((6, 6))
    recovered = np.zeros_like(triple)
    actual_fourth = np.zeros(2)
    maxrow = 0
    for signs in product((-1., 1.), repeat=7):
        common, xi, sigma = signs[0], np.array(signs[1:3]), np.array(signs[3:])
        F = np.einsum('p,pij->ij', xi, triple[:, 2:, 2:])
        F *= (omega[2:, 2:] - 1) / kap
        maxrow = max(maxrow, np.linalg.norm(F, ord=np.inf))
        v, W = np.linalg.eigh(np.eye(4) + F)
        high = (W * np.sqrt(v)) @ W.T @ sigma
        V = np.concatenate([xi, high])
        A = ((1 + eps * np.sqrt(c) * common) * phi
             + eps * np.sqrt(1 - c) * V[None, :]) / np.sqrt(1 + eps**2)
        cov += A.T @ A
        recovered += np.einsum('ap,ai,aj->pij', A[:, :2], A, A)
        actual_fourth += (A[:, :2] ** 4).sum(axis=0)
    normalizer = 128 * len(y)
    cov_error = np.max(np.abs(cov / normalizer - np.eye(6)))
    triple_error = np.max(np.abs(recovered / normalizer - expected))
    compensation = np.max(np.abs(expected - triple))
    actual_fourth /= normalizer
    assert maxrow < 0.5 and max(cov_error, triple_error) < 5e-14
    assert compensation > 1e-7 and np.min(actual_fourth) > 1.5
    print("D conditional signs: max row %.6g, covariance err %.3g, "
          "triple err %.3g, nontrivial compensation %.6g" %
          (maxrow, cov_error, triple_error, compensation))
    print("D conditional fourth moments (smooth=1.5):", actual_fourth)


def check_dimensions():
    """Enumerate the complex branching labels on S^5 and on its Hopf quotient."""
    cutoff = 12
    sphere = Counter()
    quotient = Counter()
    retained = Counter()
    for k1, k2, k3 in product(range(-cutoff, cutoff + 1), repeat=3):
        for ell2 in range(abs(k1) + abs(k2), cutoff + 1, 2):
            for ell3 in range(ell2 + abs(k3), cutoff + 1, 2):
                sphere[ell3] += 1
                if k1 + k2 + k3 == 0:
                    quotient[ell3] += 1
                    retained[abs(k1), abs(k2), ell2, ell3] += 1
    for ell in range(cutoff + 1):
        assert sphere[ell] == comb(ell + 5, 5) - comb(ell + 3, 5)
        expected = 0 if ell % 2 else (1 + ell // 2) ** 3
        assert quotient[ell] == expected
    assert max(retained.values()) <= 4
    print("D Hopf quotient CP^2: multiplicities at sphere degrees 0,2,...,12",
          [quotient[ell] for ell in range(0, cutoff + 1, 2)],
          "max four-label fiber", max(retained.values()))

    # R: for the unit and eight signed basis frequencies on a 4-torus,
    # the half-word rank is the size of the iterated sum set.
    letters = [(0, 0, 0, 0)]
    letters.extend(tuple(sign * (i == j) for i in range(4))
                   for j in range(4) for sign in (-1, 1))
    sums = {letters[0]}
    ranks = []
    for k in range(8):
        count = sum((2 ** i) * comb(4, i) * comb(k, i) for i in range(5))
        assert len(sums) == count
        ranks.append(count)
        sums = {tuple(a + b for a, b in zip(x, y))
                for x in sums for y in letters}
    print("R first four-torus half-word ranks at lengths 0..7:", ranks)

    # R1: exact independent-rounding identity for an oblique positive form.
    Q = ((4, 1, 0, 1), (1, 4, -1, 0), (0, -1, 4, 1), (1, 0, 1, 4))
    expected, total = Fraction(), Fraction()
    for nums in product(range(5), repeat=4):
        p = tuple(Fraction(a, 4) for a in nums)
        expected = sum(4 * z * (1 - z) for z in p)
        total, best = Fraction(), None
        for bits in product((0, 1), repeat=4):
            weight = Fraction(1)
            for b, z in zip(bits, p):
                weight *= z if b else 1 - z
            if not weight:
                continue
            residual = [z - b for z, b in zip(p, bits)]
            norm = sum(residual[i] * Q[i][j] * residual[j]
                       for i in range(4) for j in range(4))
            best = norm if best is None else min(norm, best)
            total += weight * norm
        assert total == expected and best <= expected <= 4
    print("R1 oblique four-dimensional rounding: 625 exact mean and bound checks")


if __name__ == "__main__":
    print("Python", platform.python_version(), "NumPy", np.__version__)
    check_spatial()
    for rank in (1, 2):
        check_mass_and_faces(rank)
    check_conditionals()
    check_dimensions()
    print("All stated finite checks passed.")
