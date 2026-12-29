"""Exact finite checks for UD3. No manifold or asymptotic inference is tested here."""
from itertools import product
from sympy import I, Matrix, Rational, diff, expand, simplify, symbols


def check_scalar_curvature():
    rho, p, r = symbols("rho p r", real=True)
    A = Matrix.eye(4)
    A[0, 1] = A[1, 0] = rho
    dA = Matrix.zeros(4)
    dA[0, 2] = dA[2, 0] = rho * p
    ddA = Matrix.zeros(4)
    ddA[0, 1] = ddA[1, 0] = -rho * p**2
    ddA[0, 2] = ddA[2, 0] = rho * r
    g = A.inv()
    dg = -g * dA * g
    ddg = 2 * g * dA * g * dA * g - g * ddA * g
    assert A.det() == 1 - rho**2

    def christoffel(inv, jet, i, j, k):
        def derivative(v, s, t):
            return jet[s, t] if v == 3 else 0
        return sum(inv[i, l] * (
            derivative(j, k, l) + derivative(k, j, l) - derivative(l, j, k)
        ) for l in range(4)) / 2

    G, dG = {}, {}
    for idx in product(range(4), repeat=3):
        G[idx] = christoffel(A, dg, *idx)
        dG[idx] = christoffel(dA, dg, *idx) + christoffel(A, ddg, *idx)
    scalar = 0
    for j, k in product(range(4), repeat=2):
        ric = dG[3, j, k]
        if j == 3:
            ric -= sum(dG[i, i, k] for i in range(4))
        ric += sum(G[i, i, h] * G[h, j, k] - G[i, j, h] * G[h, i, k]
                   for i, h in product(range(4), repeat=2))
        scalar += A[j, k] * ric
    expected = -rho**2 * p**2 / (2 * (1 - rho**2))
    assert simplify(scalar - expected) == 0
    print("Direct 4D Christoffel contraction gives", simplify(scalar))


def check_formal_jacobian():
    z, b = symbols("z b")
    h = 1 - z**2
    p = b * h
    z0 = Rational(1, 2)
    columns = []
    for ell in range(6):
        h0 = diff(h, z).subs(z, z0)
        p0 = p.subs(z, z0)
        assert expand(p0).coeff(b, 2 * ell + 1) == (-1)**ell * (1 - z0**2)**(ell+1)
        columns.append((h0, p0))
        matrix = Matrix([[hval] + [pval.subs(b, j) for j in range(1, ell + 1)]
                         for hval, pval in columns])
        determinant = matrix.det()
        assert determinant != 0
        print("k =", ell, "test determinant =", determinant)
        h = expand(-(1 - z**2) * diff(h, z, 2) + z * diff(h, z))
        p = expand(-(1-z**2) * (diff(p, z, 2) + 2*b*diff(p, z) + b**2*p)
                   + z * (diff(p, z) + b*p))
    # Positive integer b here tests a polynomial determinant only.
    # The proof chooses rationally independent b in an open nonzero set.


def check_fourier():
    rho = Rational(1, 3)
    def plus(m, i):
        return tuple(x + int(j == i) for j, x in enumerate(m))

    def coefficients(m):
        return (sum(x*x for x in m), rho*m[0]*(m[1]-I*m[2]),
                rho*m[0]*(m[1]+I*m[2]))

    count = 0
    for m in product(range(-1, 2), repeat=4):
        for i, j in product(range(4), repeat=2):
            # Frequencies after the two generator multiplications are common.
            # The three entries are shifts by 0, +e4 and -e4.
            a = coefficients(plus(plus(m, i), j))
            c = coefficients(plus(m, i))
            d = coefficients(plus(m, j))
            e = coefficients(m)
            delta = tuple(expand(q-r-s+t) for q, r, s, t in zip(a, c, d, e))
            if i == j:
                expected = (2, 0, 0)
            elif {i, j} == {0, 1}:
                expected = (0, rho, rho)
            elif {i, j} == {0, 2}:
                expected = (0, -I*rho, I*rho)
            else:
                expected = (0, 0, 0)
            assert delta == expected
            count += 1
    print("Exact Fourier double commutators checked =", count)


if __name__ == "__main__":
    check_scalar_curvature()
    check_formal_jacobian()
    check_fourier()
