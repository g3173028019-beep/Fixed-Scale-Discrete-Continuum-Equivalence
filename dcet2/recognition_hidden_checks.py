"""Exact arithmetic checks for the finite model of Theorem H."""

from fractions import Fraction as F
from itertools import product


signs = (-1, 1)
S = [("S", z) for z in signs]
T = [("T", z) for z in signs]
H = [("H", x, y) for x, y in product(signs, repeat=2)]
L = [("L", j, u, z) for j in (1, 2) for u, z in product(signs, repeat=2)]
sites = S + H + L + T
mass = dict(zip("SHLT", [F(j, 1000) for j in (3, 17, 833, 147)]))
mu = {v: mass[v[0]] / len(C) for C in (S, H, L, T) for v in C}
a, b, p, q, t, d = F(3, 20), F(1, 10), F(3, 20), F(7, 10), F(1, 70), F(117, 140)


def vec(fun):
    return {v: F(fun(v)) for v in sites}


def add(*terms):
    return vec(lambda v: sum(c * f[v] for c, f in terms))


def multiply(f, g):
    return vec(lambda v: f[v] * g[v])


def pair(f, g):
    return sum(mu[v] * f[v] * g[v] for v in sites)


def mark(j, k):
    return vec(lambda v: v[3] * v[2] ** k if v[0] == "L" and v[1] == j else 0)


leaf = [mark(j, k) for j in (1, 2) for k in (0, 1)]
C = vec(lambda v: v[0] in "SH")
D = vec(lambda v: v[0] in "LT")
s, r = (vec(lambda v: v[1] if v[0] == z else 0) for z in "ST")
g = vec(lambda v: dict(zip("SHLT", (833, 343, -7, -17)))[v[0]])
one = vec(lambda v: 1)
X, Y = (vec(lambda v: v[j] if v in H else 0) for j in (1, 2))
U, W = (vec(lambda v: v[2] if v in L and v[1] == j else 0) for j in (1, 2))
selector = vec(lambda v: 3 - 2 * v[1] if v in L else 0)
blank = vec(lambda v: (1 / a if v in S + T else 0) - 1)
e = vec(lambda v: (1 / mass["S"] if v in S else -1 / mass["T"] if v in T else 0))


def run(theta):
    kappa = (p + theta) / 2
    matrix = {v: dict.fromkeys(sites, F(0)) for v in sites}
    for group, target in ((S, H), (T, L)):
        for v in group:
            matrix[v][v] = a
            for w in target:
                matrix[v][w] = (1 - a) / len(target)
                matrix[w][v] = a / 2
    for v in H:
        _, x, y = v
        matrix[v]["H", -x, -y] = kappa
        matrix[v]["H", -x, y] = matrix[v]["H", x, -y] = (p - theta) / 4
        for w in L:
            if v[w[1]] == w[2]:
                matrix[v][w] = q / 4
                matrix[w][v] = t / 2
    for v in L:
        for w in L:
            matrix[v][w] = (d + 2 * b * sum(f[v] * f[w] for f in leaf)) / 8

    def step(f):
        return vec(lambda v: sum(matrix[v][w] * f[w] for w in sites))

    assert sum(mu.values()) == 1
    assert min(x for row in matrix.values() for x in row.values()) >= 0
    assert step(one) == one
    for v in sites:
        for w in sites:
            assert mu[v] * matrix[v][w] == mu[w] * matrix[w][v]
    for value, f in [(F(1, 2), g), (a, s), (a, r), (theta, multiply(X, Y)),
                     (0, selector), (0, blank)] + [(b, v) for v in leaf]:
        assert step(f) == add((value, f))
    for i, (x, u) in enumerate(((X, U), (Y, W))):
        assert step(x) == add((-kappa, x), (t, u))
        assert step(u) == add((q / 2, x))
        assert step(multiply(leaf[2 * i], leaf[2 * i + 1])) == add((q / 2, x))
    assert step(multiply(s, s)) == add((a, C))
    assert step(multiply(r, r)) == add((a, D))
    for f in leaf:
        assert step(multiply(f, f)) == add((F(1, 2), step(D)), (-a / 2, D))
    assert step(e) == add((a / mass["S"], C), (-a / mass["T"], D))
    assert e == add((1 / mass["S"], C), (-1 / mass["T"], D),
                    (1 / (mass["S"] * q), D), (-1 / (mass["S"] * q), step(D)))
    assert pair(e, step(e)) == a * pair(e, e)

    band = [one, g, s, r] + leaf
    generators = [one]

    def orthogonalize(f):
        for v in generators:
            f = add((1, f), (-pair(v, f) / pair(v, v), v))
        if any(f.values()):
            generators.append(f)

    for vector in generators:
        for f in band:
            orthogonalize(step(multiply(vector, f)))
    assert len(generators) == 13
    for dark in (selector, blank, multiply(X, Y)):
        assert all(pair(v, dark) == 0 for v in generators)
    assert F(1, 20) ** 2 + kappa / 20 - q * t / 2 > 0
    print(f"theta={theta}  16 stochastic reversible rows; reached=13; "
          f"hidden multipliers 0, 0, {theta}; identities exact")


if __name__ == "__main__":
    for num in (7, 9, 11):
        run(F(num, 100))
