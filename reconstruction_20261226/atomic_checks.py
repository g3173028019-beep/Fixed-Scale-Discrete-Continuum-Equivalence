"""Finite certificates for atomic_criteria.md, atomic_local.md and atomic_projective.md.

Run with assertions enabled. SymPy is used for rational and quadratic-field
arithmetic only. These checks do not validate the analytic uniform estimates.
"""

from itertools import combinations, product

import sympy as sp


R = sp.Rational


def check_eleven_sites():
    """Use the Gram matrix of the centered coordinate evaluations."""
    pair_mass, pent_mass = R(27, 125), R(44, 125)
    lam, beta, gamma = R(3, 5), R(1, 2), R(49, 100)
    assert (lam - beta) / (1 - beta) == R(1, 5)
    assert 3 * pair_mass + pent_mass == 1
    masses = sp.Matrix([pair_mass / 2] * 6 + [pent_mass / 5] * 5)
    weights = sp.diag(*masses)
    gram = sp.zeros(11)
    for i in range(3):
        gram[2 * i : 2 * i + 2, 2 * i : 2 * i + 2] = (
            sp.Matrix([[1, -1], [-1, 1]]) / pair_mass
        )
    cosine = [sp.S.One, (sp.sqrt(5) - 1) / 4, -(1 + sp.sqrt(5)) / 4]
    for i, j in product(range(5), repeat=2):
        gram[6 + i, 6 + j] = 2 * cosine[min(abs(i - j), 5 - abs(i - j))] / pent_mass

    unit = sp.ones(11, 1)
    mean = unit * masses.T
    band = gram * weights
    unseen = sp.eye(11) - mean - band
    assert band * unit == sp.zeros(11, 1)
    assert (band**2 - band).applyfunc(sp.expand) == sp.zeros(11)
    assert band.trace() == 5
    # This is the squared Hilbert-Schmidt norm of the third centered tensor.
    cubic_norm = (masses.T * gram.applyfunc(lambda z: z**3) * masses)[0]
    assert sp.expand(cubic_norm) == 0
    transition = mean + lam * band + gamma * unseen
    assert (transition * unit - unit).applyfunc(sp.expand) == sp.zeros(11, 1)
    assert (weights * transition - transition.T * weights) == sp.zeros(11)
    assert all(z.is_positive for z in transition)
    assert all((z - R(1, 12500)).is_nonnegative for z in transition)
    assert transition[0, 1] == R(1, 12500)
    assert 0 < gamma < beta < lam < 1
    print("11 sites: positive, min transition 1/12500, spectrum 1 + 5*(3/5) + 5*(49/100)")


def check_two_chains():
    """Use exact polynomial identities and interval inclusions for the algebraic root."""
    u, p = sp.symbols("u p")
    root_poly = u**3 + u**2 + u - 2
    lo, hi = R(810, 1000), R(811, 1000)
    assert root_poly.subs(u, lo) < 0 < root_poly.subs(u, hi)
    assert sp.rem(u**4 - (3 * u - 2), root_poly, u) == 0
    p_lo, p_hi = 2 * (1 - hi), 2 * (1 - lo)

    def bounds(expr):
        low = high = sp.S.Zero
        for (k,), coeff in sp.Poly(expr, p).terms():
            low += min(coeff * p_lo**k, coeff * p_hi**k)
            high += max(coeff * p_lo**k, coeff * p_hi**k)
        return low, high

    w = [0, 4 * p - 12 * p**2 + R(3, 8), 6 * p**2 - R(3, 8), R(1, 8)]
    w[0] = 1 - sum(w)
    assert all(bounds(wj)[0] > 0 for wj in w)
    assert sp.expand(sum(j * wj for j, wj in enumerate(w)) - 4 * p) == 0
    assert sp.expand(sum(j * (j - 1) * wj for j, wj in enumerate(w)) - 12 * p**2) == 0
    groups = [
        (subset, w[j] / sp.binomial(4, j))
        for j in range(4)
        for subset in combinations(range(4), j)
    ]
    assert sum(2 ** len(subset) for subset, _ in groups) - 1 == 64

    def fourier(c):
        return sp.expand(
            sum(prob * sp.prod(c[i] for i in subset) for subset, prob in groups)
        )

    for signs in product((-1, 1), repeat=4):
        value = fourier(signs)
        if min(signs) == 1:
            assert value == 1
        else:
            lower, upper = bounds(value)
            assert lower > 0 and upper < R(1, 2)
    assert R(5, 8) < lo**2
    for entries in range(1, 4):
        value = fourier([R(1, 2)] * entries + [1] * (4 - entries))
        difference = sp.expand(value - (1 - p / 2) ** entries)
        if entries <= 2:
            assert difference == 0
        else:
            assert sp.expand(difference - (p**3 - R(1, 32)) / 8) == 0
            assert bounds(difference)[0] > 0
    assert sp.expand(fourier([-R(1, 2), 1, 1, 1]) - (1 - 3 * p / 2)) == 0
    print("6^4 sites: all 16 cube vertices checked, degrees 80 and 64, triple gap positive")


def check_edge_move():
    """Interpolate the two endpoints on five middle sites of the unit circle."""
    parameters = [-1, 1] + [R(i, 64) for i in range(-2, 3)]
    sites = []
    for value in parameters:
        t = sp.sympify(value)
        sites.append(((1 - t**2) / (1 + t**2), 2 * t / (1 + t**2)))
    rows = sp.Matrix([[1, x, y, x * x, x * y, y * y] for x, y in sites])
    middle = rows[2:, :5]
    delta_i, delta_j = sp.eye(7)[:, 0], sp.eye(7)[:, 1]
    u, v = sp.zeros(7, 1), sp.zeros(7, 1)
    u[2:, 0] = (middle.T).inv() * rows[0, :5].T
    v[2:, 0] = (middle.T).inv() * rows[1, :5].T

    def edge(left, right):
        return left * right.T + right * left.T

    original = edge(delta_i, delta_j)
    replacement = original - edge(delta_i - u, delta_j - v)
    assert replacement[0, 1] == replacement[1, 0] == 0
    assert (replacement - original) * rows == sp.zeros(7, 6)
    print("7-site signed replacement: removed the antipodal edge and preserved all quadratic columns")


def check_projective_zonal_polynomials():
    z = sp.Symbol("z")
    for q, j in product((2, 3, 4), range(7)):
        polynomial = sp.expand(
            sum(
                (-1) ** k * sp.binomial(j, k) ** 2 * (1 - z) ** (j - k) * z**k
                * sp.factorial(k) / sp.rf(q, k)
                for k in range(j + 1)
            )
        )
        rho = 4 * j * (j + q)
        radial = (
            4 * ((q + 1) * z - q) * sp.diff(polynomial, z)
            - 4 * z * (1 - z) * sp.diff(polynomial, z, 2)
        )
        assert polynomial.subs(z, 0) == 1
        assert sp.diff(polynomial, z).subs(z, 0) == -R(rho, 4 * q)
        assert sp.expand(radial - rho * polynomial) == 0
    print("CP^q zonal normalization, derivative and eigenvalue: q=2,3,4 and j=0,...,6")


if __name__ == "__main__":
    check_eleven_sites()
    check_two_chains()
    check_edge_move()
    check_projective_zonal_polynomials()
