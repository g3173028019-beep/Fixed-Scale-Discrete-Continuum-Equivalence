"""Finite exact checks for Q, L, GQ, MH, NH. No infinite model is truncated."""

from collections import defaultdict, deque
from itertools import permutations, product
from math import comb
import platform

import sympy as sp


def add(a, b):
    return tuple(x + y for x, y in zip(a, b, strict=True))


def minus(a):
    return tuple(-x for x in a)


def form(A, u, v):
    return sum(u[i] * A[i][j] * v[j]
               for i in range(len(u)) for j in range(len(u)))


def energy_increments(A, path):
    base = (0,) * len(A)
    result = []
    for w in reversed(path):
        after = add(base, w)
        result.append(form(A, after, after) - form(A, base, base))
        base = after
    return list(reversed(result))


def check_q3():
    S = tuple(tuple(sign * (j == axis) for j in range(3))
              for axis in range(3) for sign in (1, -1))
    short = list(S)
    tests = []
    for v in S:
        tests.append((len(short), len(short) + 1))
        short.extend([v, v])
    for v, w in product(S, repeat=2):
        tests.append((len(short), len(short) + 2))
        short.extend([v, w, v])
    assert all(short.count(x) == 3 + 3 * len(S) for x in S)
    template = short + [S[0]]
    assert tuple(map(sum, zip(*template))) == S[0]
    for name, A, expected in [
            ("square", ((1, 0, 0), (0, 1, 0), (0, 0, 1)), 48),
            ("skew", ((5, 1, -1), (1, 6, 2), (-1, 2, 8)), 2)]:
        a = energy_increments(A, template)
        count = 0
        survivors = set()
        for perm in permutations(S):
            g = dict(zip(S, perm))
            b = energy_increments(A, [g[v] for v in template])
            ok = all(a[i] - a[j] == b[i] - b[j] for i, j in tests)
            isometry = all(form(A, g[u], g[v]) == form(A, u, v)
                           for u, v in product(S, repeat=2))
            assert ok == isometry
            count += 1
            if ok:
                survivors.add(perm)
        assert len(survivors) == expected
        print(f"Q3 {name} metric: {len(survivors)}/{count} permutations "
              "survive exactly the local norm and pairing tests")

    # A different letter picked at one position must match one of the six
    # anchor entries with the wrong template value. The short comparison
    # scalar is independent of the entire suffix and of the starting state.
    checked = 0
    for j in range(len(S), len(template)):
        for idx, replacement in enumerate(S):
            if template[j] == replacement:
                continue
            W = template[:]
            W[j] = replacement
            expected = 2 * form(A, replacement,
                                tuple(map(sum, zip(*W[idx+1:j+1]))))
            for extra in [[], [(10, -17, 31)]]:
                a = energy_increments(A, W + extra)
                assert a[idx] - a[j] == expected
            checked += 1
    print(f"Q3 wrong-letter comparisons: {checked} substitutions with two suffixes")


def check_escape():
    # Several different lengths, with some collinear weights.
    pos = [(1, 0), (1, 1), (0, 2), (3, 0)]
    S = tuple(pos + [minus(v) for v in pos])
    diffs = sorted({add(u, minus(v)) for u, v in product(S, repeat=2) if u != v})
    A = ((3, -1), (-1, 2))

    def good(p, T):
        return min(abs(form(A, p, h)) for h in diffs) > T

    def allowed(p, u):
        q = add(p, u)
        energy = form(A, p, p)
        return all(form(A, add(q, minus(v)), add(q, minus(v))) != energy
                   for v in S if v != u)
    for T in (1, 4, 12):
        total = longest = 0
        for source in product(range(-6, 7), repeat=2):
            queue, visited = deque([(source, 0)]), {source}
            while queue:
                p, n = queue.popleft()
                if good(p, T):
                    break
                assert n < 100
                for v in S:
                    q = add(p, v)
                    if q not in visited and allowed(p, v):
                        queue.append((q, n + 1))
                        visited.add(q)
            else:
                raise AssertionError("no regular frequency")
            total += 1
            longest = max(longest, n)
        print(f"Q2 nonshell skew test T={T}: {total} starting points, "
              f"max shortest length {longest}")


def check_orbit_ranks():
    # The first four-dimensional quotient of Section 8 with c=1.
    # Full invariant functions of the three horizontal coordinates under
    # all signed permutations are constant on the frequency orbits below.
    # Recursion uses actual Fourier coefficients and heat 2^(-sum p_i^2).
    # The reachable span can be strictly smaller than the number of orbits.
    maximum = 10
    states = sorted((x for x in product(range(maximum + 1), repeat=3)
                     if sum(x) <= maximum and x[0] >= x[1] >= x[2]),
                    key=lambda x: (sum(x), x))
    index = {x: i for i, x in enumerate(states)}
    dim = len(states)
    letters = [tuple(sign * (j == i) for j in range(3))
               for i in range(3) for sign in (1, -1)]
    H = [sp.Rational(1, 2 ** sum(a*a for a in m)) for m in states]
    shifts = defaultdict(int)
    for target in states:
        for v in letters:
            source = tuple(sorted(map(abs, add(target, v)), reverse=True))
            if source in index:
                shifts[index[target], index[source]] += 1
    heat = sp.diag(*H)
    obs = sp.SparseMatrix(dim, dim, shifts)
    W = sp.eye(dim)[:, 0]
    ranks = [1]
    for k in range(1, maximum+1):
        KW = heat * W
        columns = KW.row_join(obs * KW)
        reduction, pivot = columns.T.rref()
        W = reduction[:len(pivot), :].T
        ranks.append(W.cols)
        assert all(not W[j, i] for j in range(dim) if sum(states[j]) > k
                   for i in range(W.cols))
        assert W.cols <= sum(sum(m) <= k for m in states)
    print("Q free quotient c=1, exact dyadic heat half-word ranks k=0..10:", ranks)


def check_branching():
    # Full complex flags in dimension 3, using right torus fixed weights.
    # In particular each top (m,0,-m) has m+1 independent zero-weight lines.
    arrays, mult = [], []
    for top in product(range(-4, 5), repeat=3):
        if sum(top) or not top[0] >= top[1] >= top[2]:
            continue
        rows = [(a, b, c) for a in range(top[1], top[0]+1)
                for b in range(top[2], top[1]+1) for c in range(b, a+1)]
        fixed = [r for r in rows if r[2] == r[0] + r[1] == 0]
        if top[1] == 0:
            assert len(fixed) == top[0] + 1
            mult.append(len(fixed))
        arrays.extend(top + left + right for left in rows for right in fixed)
    independent = sp.Matrix(arrays).T.rref()[1]
    assert len(independent) == 6
    print("NH3 U(3)/T^3: exact span of", len(arrays),
          "two-sided arrays has rank", len(independent), "multiplicities", mult)
    for N in range(2, 23):
        for p in range(1, N//2 + 1):
            assert p + comb(N, 2) - comb(N - 2*p, 2) == 2*p*(N-p)
            assert sum(min(p, j//2) for j in range(2, N+1)) == p*(N-p)
    print("GQ real and complex branching slot counts checked through N=22")


def check_nh_matrices():
    # Finite algebra test of (3)-(5), not a homogeneous manifold simulation.
    # The four labels represent the characters of (Z/2)^2, with multiplicities
    # 2,3,3,4. A rotation of the two letters produces actual interfering paths.
    sizes = [2, 3, 3, 4]
    indices = [range(sum(sizes[:i]), sum(sizes[:i+1])) for i in range(4)]
    n = sum(sizes)
    projectors = [sp.diag(*[int(i in group) for i in range(n)]) for group in indices]
    K = sum(((j + 1) * P for j, P in enumerate(projectors)), sp.zeros(n)) / 4
    letters = [sp.zeros(n), sp.zeros(n)]
    for bit in (1, 2):
        A = letters[bit - 1]
        for left in range(4):
            right = left ^ bit
            if left > right:
                continue
            for i in indices[left]:
                for j in indices[right]:
                    A[i, j] = A[j, i] = (((i+1) * (j+2) + bit) % 11) - 5
    plus, minus_letter = letters[0] + letters[1], letters[0] - letters[1]
    D = [K * B * K for B in (sp.eye(n), plus, minus_letter)]
    target = projectors[3]
    direct, split = sp.zeros(n), sp.zeros(n)
    interference = 0
    for A, B in product(D, repeat=2):
        W = target * B * A
        full = W.T * W
        parts = sp.zeros(n)
        for middle in projectors:
            path = target * B * middle * A
            parts += path.T * path
        direct += full
        split += parts
        if parts != full:
            interference += 1
    assert interference > 0 and direct == split
    for P, R in permutations(projectors, 2):
        assert P * direct * R == sp.zeros(n)
    print("NH1 projected squared norms: exact matrix equality after summing,",
          interference, "individual words with interference")

    def transition(start, end):
        return [T.extract(indices[end], indices[start]) for T in D]

    # A two-edge path and its exact reverse on an entire multiplicity block.
    C = [B * A for A in transition(0, 1) for B in transition(1, 3)]
    assert sp.Matrix.vstack(*C).rank() == sizes[0]
    image = sum((A * A.T for A in C), sp.zeros(sizes[3]))
    loop = sum((A.T * image * A for A in C), sp.zeros(sizes[0]))
    assert loop.is_positive_definite and loop[0, 1] != 0
    print("NH palindrome matrix positive definite, nonscalar, determinant", loop.det())


def check_nh_short_patterns():
    # In rank 2 some possible letters are extra and are not in the guaranteed
    # template. Verify the local kernel witness dichotomy on a short test.
    S = [(1, 0), (0, 1)]
    Sigma = S + [(-1, 0), (0, -1), (0, 0), (1, -1), (-1, 1)]
    A = ((4, 1), (1, 6))
    # The first two positions are a spanning anchor. Cases where the anchor
    # is singular have an integer null vector that already detects mismatch.
    # All other positions are tested against these pivots.
    counts = defaultdict(int)
    for u, v in product(Sigma, repeat=2):
        det = u[0]*v[1] - u[1]*v[0]
        if not det:
            witness = ((v[0], -u[0]) if v[0] or u[0] else
                       (v[1], -u[1]) if v[1] or u[1] else (1, 0))
            assert witness != (0, 0)
            assert all(witness[0] * u[j] + witness[1] * v[j] == 0 for j in (0, 1))
            counts["singular"] += 1
            continue
        for wanted, actual in product(S, Sigma):
            a = actual[0]*v[1] - actual[1]*v[0]
            b = u[0]*actual[1] - u[1]*actual[0]
            assert all(a*u[j] + b*v[j] == det * actual[j] for j in (0, 1))
            mismatch = any((a, b)[j] != det * wanted[j] for j in (0, 1))
            assert mismatch == (actual != (u if wanted == S[0] else v))
            counts["null witness" if mismatch else "consistent"] += 1
        gram = (form(A, u, u), form(A, v, v), form(A, u, v))
        pos = [(u, u), (v, v), (u, v, u)]
        tests = [energy_increments(A, path) for path in pos]
        passed = [t[0] - t[-1] for t in tests] == [8, 12, 10]
        assert passed == (gram == (4, 6, 1))
        counts["isometry" if passed else "broken pairing"] += 1
    print("MH1 / NH2 extra-move local tests:", dict(counts))


def check_indefinite():
    # Berger t=2 has quadratic form ((1,7),(7,1))/4 on (a,b).
    # For the exponent test use integers after a common time scaling.
    A = sp.Matrix([[1, 7], [7, 1]])
    assert A.det() < 0
    M = 61
    offsets = list(product(range(-8, 9), repeat=2))
    inverse = A.inv()
    ws = [tuple(round(x) for x in M * inverse * sp.Matrix(v)) for v in offsets]
    assert len(set(ws)) == len(offsets)
    max_err = 0
    for v, w in zip(offsets, ws):
        residual = A * sp.Matrix(w) - M * sp.Matrix(v)
        max_err = max(max_err, *(abs(int(x)) for x in residual))
    # For every nonzero integer difference h, |h|_1 <= |h|_2^2.
    # Hence each off-diagonal entry is at most exp(-margin).
    margin = M - 2 * max_err
    assert margin >= 1 and 2 ** margin > len(offsets) - 1
    print("IH1 indefinite Berger interpolation:", len(offsets),
          "distinct exponent columns, exact off-diagonal exponent <=", -margin)
    for m in (2, 3, 5):
        energy = {(a, b): 4 * (a+b) * (a+b+2*m-2) - 3 * (a-b)**2
                  for a, b in product(range(15), repeat=2) if a+b}
        assert {v for v in energy if energy[v] == min(energy.values())} == {(1, 0), (0, 1)}
    print("IH Berger t=2 first shells checked at m=2,3,5 through bidegrees 14,14")


if __name__ == "__main__":
    print("Python", platform.python_version(), "SymPy", sp.__version__)
    check_q3()
    check_escape()
    check_orbit_ranks()
    check_branching()
    check_nh_matrices()
    check_nh_short_patterns()
    check_indefinite()
    print("All stated finite checks passed.")
