"""Finite exact checks for atomic_rank*.md. Run with assertions enabled."""

from itertools import product

import sympy as sp


R = sp.Rational


def path_statistics():
    """Check the short-path identities on a chain with varying conditional matrices."""
    base = sp.Matrix([[3, 1], [1, 3]]) / 4
    P = sp.kronecker_product(base, base)
    F = [sp.Matrix(x) for x in product([-1, 1], repeat=2)]
    increments = [[y - x for y in F] for x in F]
    M = [
        sum((P[i, j] * v * v.T for j, v in enumerate(row)), sp.zeros(2))
        for i, row in enumerate(increments)
    ]
    assert all(sorted(mat.eigenvals()) == [R(3, 4), R(5, 4)] for mat in M)
    S = D2 = B4 = R1 = R2 = simplex = 0
    for i, j, k, l in product(range(4), repeat=4):
        mass = P[i, j] * P[j, k] * P[k, l] / 4
        a, b, c = increments[i][j], increments[j][k], increments[k][l]
        S += mass * a.dot(a)
        D2 -= mass * a.dot(b)
        B4 += mass * a.dot(a) ** 2
        R1 += mass * a.dot(b) ** 2
        R2 += mass * a.dot(c) ** 2
        simplex += mass * sp.Matrix.hstack(a, b).det() ** 2
    assert (S, D2, B4, R1, simplex) == (2, R(1, 2), 10, R(17, 8), R(15, 8))
    assert S**2 > R1
    variation = sum(
        P[i, j] * ((M[i] - M[j]) ** 2).trace() / 4
        for i, j in product(range(4), repeat=2)
    )
    assert variation == 2 * (R1 - R2) > 0
    print(f"R1-R3: S={S}, drift squared={D2}, B4={B4}, simplex={simplex}, M variation={variation}")


def split_state_chain():
    """Exact three-node spectral measure and a split giving four stochastic states."""
    nodes = sp.Matrix([1, R(1, 4), R(1, 8)])
    prob = sp.Matrix([R(2, 3), R(1, 6), R(1, 6)])
    W = sp.diag(*prob)
    polynomials = []
    for order in range(3):
        row = nodes.applyfunc(lambda x: x**order)
        for f in polynomials:
            row -= f * (f.T * W * row)[0] / (f.T * W * f)[0]
        polynomials.append(row / row[0])
    V = sp.Matrix.hstack(*polynomials).T
    Q = V * sp.diag(*nodes) * V.inv()
    assert Q[0, 2] == Q[2, 0] == 0
    assert all(x >= 0 for x in Q)
    assert Q * sp.ones(3, 1) == sp.ones(3, 1)
    masses = sp.Matrix([prob[0] / (f.T * W * f)[0] for f in polynomials])
    assert sum(masses) == 1 and masses[0] == R(2, 3)
    a = R(1, 2)
    assert Q[0, 0] > a
    P = sp.zeros(4)
    for i, j in product(range(4), repeat=2):
        if max(i, j) <= 1:
            P[i, j] = (Q[0, 0] + (1 if i == j else -1) * a) / 2
        else:
            P[i, j] = Q[max(0, i - 1), max(0, j - 1)] / (2 if j <= 1 else 1)
    pi = sp.Matrix([masses[0] / 2] * 2 + list(masses[1:]))
    weights = sp.diag(*pi)
    assert P * sp.ones(4, 1) == sp.ones(4, 1)
    assert weights * P == P.T * weights
    assert sorted(P.eigenvals()) == sorted(list(nodes) + [a])
    f = sp.Matrix([sp.sqrt(3) / 2, -sp.sqrt(3) / 2, 0, 0])
    p = f.applyfunc(lambda x: x**2)
    assert P * f == a * f
    assert (pi.T * p)[0] == R(1, 2)
    for j in range(12):
        expected = R(3, 8) * sum(s * x**j for s, x in zip(prob, nodes))
        assert (p.T * weights * P**j * p)[0] == expected
    print(f"RW3: four states, one-step active return {Q[0,0]}, exact autocorrelations at waits 0,...,11")


def high_rotation():
    """Check the initial residual rotation and block compression at small rational sizes."""
    c, s = R(12, 13), R(5, 13)
    w = sp.Matrix([1, 0, 0])
    psi = sp.Matrix([0, 1, 0])
    e, r = c * w + s * psi, s * w - c * psi
    assert e.dot(r) == 0 and e.dot(e) == r.dot(r) == 1
    assert c * e + s * r == w
    # A two-column initial block, followed by blocks of sizes 2,2,1.
    T = sp.diag(*[R(i + 3, 20) for i in range(7)])
    for i, j in product(range(7), repeat=2):
        if i != j and abs(i // 2 - j // 2) <= 1:
            T[i, j] = R(1, 100)
    assert T.is_positive_definite
    for order in range(3):
        n = 2 * (order + 1)
        cut = T[:n, :n]
        for j in range(2 * order + 2):
            assert (T**j)[:2, :2] == (cut**j)[:2, :2]
        assert (T ** (2 * order + 2))[:2, :2] != (cut ** (2 * order + 2))[:2, :2]
    print("RH: initial rotation exact; block powers through 2r+1 agree and 2r+2 differ for r=0,1,2.")


if __name__ == "__main__":
    path_statistics()
    split_state_chain()
    high_rotation()
