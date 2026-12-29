"""Exact examples for the branching and one-transverse-direction arguments."""

from collections import Counter
from itertools import product
import platform
import sympy as sp


def quartic_flag():
    z, w = sp.symbols("z w")
    f = z**4 + 4*z*w**3
    generators = [z*sp.diff(f, w), w*sp.diff(f, z),
                  z*sp.diff(f, z) - w*sp.diff(f, w)]
    cols = sp.Matrix([[sp.expand(g).coeff(z, 4-i).coeff(w, i)
                       for g in [f] + generators] for i in range(5)])
    a, b, c, d, e = (cols[i, 0]/sp.binomial(4, i) for i in range(5))
    assert a*e-4*b*d+3*c*c == 0
    assert sp.gcd(f.subs(w, 1), sp.diff(f, z).subs(w, 1)) == 1
    assert cols.rank() == 4
    print("TR principal SO(3) quartic: invariant form zero, "
          "projective tangent rank", cols.rank()-1)


def alternant(a, b):
    result = Counter()
    for (u, v), parity in [((a, b), 1), ((b, a), -1)]:
        for e, f in product([-1, 1], repeat=2):
            result[2*e*u + f*v] += parity*e*f
    return {i: val for i, val in result.items() if val}


def principal_dim(a, b):
    # Positive roots of B2, fundamental orthogonal coordinates, with doubled
    # frequency for the half-sum. The vector module restricts to spin two.
    num = alternant(2*a+3, 2*b+1)
    den = alternant(3, 1)
    top = max(den)
    low = min(num) - min(den)
    coeff = {}
    while num:
        deg = max(num) - top
        assert deg >= low and den[top] == 1
        value = num[deg+top]
        coeff[deg] = value
        for i, v in den.items():
            left = num.get(i+deg, 0) - v*value
            if left:
                num[i+deg] = left
            elif i+deg in num:
                del num[i+deg]
    assert all(q >= 0 for q in coeff.values())
    assert sum(coeff.values()) == ((2*a+3)*(2*b+1)*(a+b+2)*(a-b+1))//6
    # An SO(3) irreducible of positive spin contributes equally to weights
    # zero and one. The spin-zero dimension is their difference.
    trivial = coeff.get(0, 0) - coeff.get(2, 0)
    assert trivial >= 0
    return trivial


def principal_scan():
    assert principal_dim(0, 0) == 1
    assert principal_dim(1, 0) == principal_dim(1, 1) == 0
    examples = [(2*m, m) for m in (1, 2, 3, 6, 12, 24, 48, 96)]
    print("TR SO(5) principal SO(3) invariant dimensions:",
          [(ab, principal_dim(*ab)) for ab in examples])


def other_transverse_tests():
    # The extra dimension-seven stabilizers in the real vector representation.
    e = sp.eye(5)
    plane = e[:, :2] + sp.I * e[:, 3:5]
    assert plane.T * plane == sp.zeros(2)
    tangent = []
    for i, j in ((0, 1), (1, 2), (0, 2)):
        A = e[:, i]*e[:, j].T - e[:, j]*e[:, i].T
        tangent.append((A * plane).reshape(10, 1))
    # Each tangent has last two rows zero, so none can move the plane
    # internally except by the zero matrix.
    assert sp.Matrix.hstack(*tangent).rank() == 3
    generators = [sp.Matrix([[0, 1], [0, 0]]), sp.Matrix([[0, 0], [1, 0]]),
                  sp.diag(1, -1)]
    quart = sp.eye(2).reshape(4, 1).col_join(sp.Matrix([sp.I]))
    action = [g.reshape(4, 1).col_join(sp.Matrix([0])) for g in generators]
    assert sp.Matrix.hstack(quart, *action).rank() == 4
    assert sp.eye(2).det() + sp.I**2 == 0
    print("Seven: both other SO(5) terminal stabilizers have rank-three tangent test")
    # Missing roots of G2 vs its long-root A2, in a short/long simple basis,
    # and C3 vs C2 + C1, in the ordinary orthogonal basis.
    for name, roots in [
        ("G2/A2", [(1, 0), (1, 1), (2, 1)]),
        ("C3/(C2+C1)", [(1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1)])]:
        mat = sp.Matrix(roots)
        assert mat.rank() == mat.cols and mat.rows - mat.rank() == 1
        print("SB", name, "missing root rank", mat.rank(), "of", mat.rows)


def diagonal():
    arr_signs = set()
    count = 0
    for degrees in product(range(5), repeat=4):
        a, b, c, d = degrees
        js = set(range(abs(a-b), a+b+1, 2)) & set(range(abs(c-d), c+d+1, 2))
        if a == b == c == d:
            assert len(js) == a + 1
        for j in js:
            for signs in product((-1, 1), repeat=4):
                weights = tuple(v*s for v, s in zip(degrees, signs))
                arr_signs.add(degrees + weights + (j,))
            count += 1
    rows = sp.Matrix(sorted(arr_signs))
    rank = rows.rank()
    assert rank == 9
    print("BR1 SU(2)^4 diagonal: coupled paths", count,
          "sampled arrays", rows.rows, "exact linear rank", rank)
    for first in range(5):
        for second in range(5):
            for j in range(abs(first-second), first+second+1, 2):
                for p, q in product(range(4), repeat=2):
                    for r in range(abs(p-q), p+q+1, 2):
                        assert abs((first+p)-(second+q)) <= j+r <= first+p+second+q
                        assert (first+p+second+q-j-r) % 2 == 0
    print("BR1 finite Clebsch-Gordan addition checks passed")


if __name__ == "__main__":
    print("Python", platform.python_version(), "SymPy", sp.__version__)
    quartic_flag()
    principal_scan()
    other_transverse_tests()
    diagonal()
