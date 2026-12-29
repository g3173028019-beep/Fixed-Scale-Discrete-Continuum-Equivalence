"""Exact finite checks for sphere.md. Run with Python and SymPy."""

from collections import Counter
from itertools import combinations_with_replacement, product
from math import prod

import sympy as sp


def graph_checks():
    r = sp.Symbol("r")
    states = [(i, s) for i in range(5) for s in product((-1, 1), repeat=5)]
    y = {(i, s): tuple(s[j] * (r if i == j else 1) for j in range(5))
         for i, s in states}
    # Multiply generator and target eigenvalue by 2r to keep integer polynomials.
    flip = r**2 + 4*r - 4
    for i, s in states:
        for j in range(5):
            z = y[i, s][j]
            lhs = 2*r * sum(z - y[k, s][j] for k in range(5) if k != i)
            # The only sign flip changing this coordinate is j.
            s2 = s[:j] + (-s[j],) + s[j + 1:]
            lhs += (r if i == j else flip) * (z - y[i, s2][j])
            assert sp.expand(lhs - (10*r - 8)*z) == 0
    # Check the actual 160 rows, including all mixed moments.
    count = 0
    for degree in range(5):
        for idx in combinations_with_replacement(range(5), degree):
            observed = sum(prod(row[j] for j in idx) for row in y.values())
            multiplicities = Counter(idx)
            target = 0
            if all(k % 2 == 0 for k in multiplicities.values()):
                pairings = prod(sp.factorial2(k - 1) for k in multiplicities.values())
                denominator = prod(range(5, 5 + degree, 2))
                target = sp.Rational(160 * pairings, denominator) * (r*r + 4)**(degree//2)
            assert sp.rem(observed - target, r**4 - 6*r**2 - 5, r) == 0
            count += 1
    print(f"Graph: {5*len(states)} eigenvector entries and {count} moments verified.")


def metric_checks():
    z, v, c, B, u, g = sp.symbols("z v c B u g")
    # The three angular eigenvalues z satisfy z(3-4z)^2 = sin^2(3 theta).
    cubic = z**3 - sp.Rational(3, 2)*z**2 + sp.Rational(9, 16)*z - v/16
    V = 3*z - 4*z**2
    # The resultant with a monic cubic is the product on its three roots.
    det_orbit = sp.resultant(cubic, B + c*z + u*V, z)
    difference = det_orbit - B * (B + 3*c/4)**2
    expected = v * (c**3/16 + (3*B*c/4 + 3*c**2/16)*u - 3*B*u**2/4 - v*u**3/4)
    assert sp.expand(difference - expected) == 0
    F = sp.cancel(difference.subs(u, c**2 * g) / (v * c**3))
    assert sp.expand(F - (sp.Rational(1, 16) + (3*B/4 + 3*c/16)*g
                          - 3*B*c*g**2/4 - v*c**3*g**3/4)) == 0
    # Bounds uniform in 0 <= v <= 1 and -1 <= g <= 0.
    cs = sp.Rational(1, 100)
    bs = 1 - 3*cs/8
    assert F.subs({c: cs, B: bs, g: -1, v: 1}) < 0
    assert F.subs({c: cs, B: bs, g: 0}) > 0
    assert 3*bs/4 + 3*cs/16 - 3*cs**3/4 > 0
    assert bs - cs**2 > sp.Rational(9, 10)
    assert 4*bs + 3*cs/2 == 4
    print("Metric: determinant polynomial, scalar equation and uniform bounds verified.")


if __name__ == "__main__":
    graph_checks()
    metric_checks()
