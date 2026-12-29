"""Finite arithmetic for U1–U4. No claim to test all quotient subspaces."""

from itertools import combinations
from math import comb

import sympy as sp


def first_band_checks():
    blocks = {(0, 0)}
    for k in range(101):
        if k:
            blocks |= {
                (r + i, m + s)
                for r, m in blocks
                for i, s in ((-1, 0), (1, 0), (0, 1), (0, -1))
                if r + i >= 0
            }
        assert sum((r + 1) ** 2 for r, _ in blocks) * 6 == (
            (k + 1) * (k + 2) * (k**2 + 3 * k + 3)
        )
    print("U8 ranks by tensor-product recursion for k=0..100: pass")


def pole_checks():
    """Residue rank and direct calculation of second-order eigenvectors."""
    count = 0
    b = sp.Rational(5, 7)
    for j in range(1, 11):
        d = 2 * j + 1
        adj = sp.diag(*range(-j, j + 1))
        x = sp.zeros(d)
        for i in range(d - 1):
            x[i, i + 1] = x[i + 1, i] = sp.sqrt((d - i - 1) * (i + 1)) / 2
        v = -2 * (adj * x + x * adj)
        w = 4 * (x * x - adj * adj)
        poles = set()
        residue = sp.zeros(2 * (d - 1), 2 * d)
        for a in (0, 1):
            for r in range(d - 1):
                pole = -(2 * (r - j) + 1) / b - a
                assert pole not in poles
                poles.add(pole)
                line = a * (d - 1) + r
                col = a * d + r
                residue[line, col] = -(v[r + 1, r] ** 2) / b
                residue[line, col + 1] = (v[r + 1, r] ** 2) / b
            m = 50 + a
            diag = adj**2 + b * m * adj
            for r in range(d):
                delta = diag[r, r]
                vector = sp.eye(d)[:, r]
                corr = sp.Matrix(
                    [0 if i == r else v[i, r] / (delta - diag[i, i]) for i in range(d)]
                )
                assert (diag - delta * sp.eye(d)) * corr + v * vector == sp.zeros(d, 1)
                second = (w * vector + v * corr)[r]
                check = w[r, r]
                if r > 0:
                    check += v[r, r - 1] ** 2 / (2 * (r - j) - 1 + b * m)
                if r + 1 < d:
                    check -= v[r, r + 1] ** 2 / (2 * (r - j) + 1 + b * m)
                assert second == check
                count += 1
        assert residue.rank() == 2 * (d - 1)
    print(f"U15 checked {count} branch coefficients and both residue ranks for j=1..10: pass")


def matrix_basis(n, skew):
    out = []
    for i, k in combinations(range(n), 2):
        m = sp.zeros(n)
        m[i, k] = 1
        m[k, i] = -1 if skew else 1
        out.append(m)
    if not skew:
        for i in range(n - 1):
            m = sp.zeros(n)
            m[i, i] = 1
            m[n - 1, n - 1] = -1
            out.append(m)
    return out


def commutant(basis, selectors):
    constraints = sp.Matrix.hstack(*[
        sp.Matrix.vstack(*[(a * b - b * a).reshape(16, 1) for b in selectors])
        for a in basis
    ])
    return [
        sum((co * mat for co, mat in zip(c, basis)), sp.zeros(4))
        for c in constraints.nullspace()
    ]


def fourth_tensor_checks():
    z = sp.Matrix([[0, -1], [1, 0]])
    cz = sp.diag(z, z)
    cx = sp.kronecker_product(z, sp.diag(1, -1))
    assert cz * cx + cx * cz == sp.zeros(4)
    assert cz**2 == cx**2 == -sp.eye(4)
    sym = matrix_basis(4, False)
    assert len(sym) == comb(5, 2) - 1
    centr = commutant(sym, [cz])
    assert len(centr) == 3
    recovered = commutant(matrix_basis(4, True), centr)
    assert len(recovered) == 1 and recovered[0] in (cz, -cz)
    for t in (sp.Integer(0), sp.Rational(1, 10), sp.Rational(1, 2), sp.Integer(1), sp.Integer(2)):
        expected = (1 - t**2) / (1 + t**2)
        ca = (2 * t * cx + (1 - t**2) * cz) / (1 + t**2)
        mixed = sp.kronecker_product(ca, z)
        assert mixed**2 == sp.eye(8) and mixed.trace() == 0
        recovered_ca = sp.Matrix(4, 4, lambda i, k: mixed[2 * i + 1, 2 * k])
        assert (recovered[0].T * recovered_ca).trace() ** 2 == 16 * expected**2
    print("U4 trace-free centralizer, skew recovery and five mixed angles: pass")


if __name__ == "__main__":
    first_band_checks()
    pole_checks()
    fourth_tensor_checks()
