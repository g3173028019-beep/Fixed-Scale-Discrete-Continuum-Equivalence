"""Exact supplementary checks for the local audit and the four-torus obstruction."""

import sympy as sp


def metric_identities():
    x, y, z, s = sp.symbols("x y z s", real=True)
    u, v, w = [sp.Function(name, positive=True)(x) for name in ("u", "v", "w")]
    a, b, c = (1 + f.diff(x, 2) / f for f in (u, v, w))
    cross = sp.sqrt(a * b - 1 / (4 * c))
    inverse = sp.diag(1, a, b, c)
    inverse[1, 2] = inverse[2, 1] = cross
    assert sp.simplify(inverse.det() - sp.Rational(1, 4)) == 0
    coords = (x, y, z, s)

    def positive_laplacian(f):
        return -sum(
            sp.diff(inverse[i, j] * sp.diff(f, xj), xi)
            for i, xi in enumerate(coords)
            for j, xj in enumerate(coords)
        )

    probes = [amp * sp.exp(sp.I * arg) for amp, arg in ((u, y), (v, z), (w, s))]
    for f in probes + [sp.exp(sp.I * x)]:
        assert sp.simplify(positive_laplacian(f) - f) == 0
    for f, amp, arg in zip(probes[:2], (u, v), (y, z)):
        pair = f * probes[2]
        residual = -2 * amp.diff(x) * w.diff(x) * sp.exp(sp.I * (arg + s))
        assert sp.simplify(positive_laplacian(pair) - 2 * pair - residual) == 0
    print("Torus: constant inverse determinant 1/4, four eigenfunctions and both cross terms checked.")


def variable_amplitude_identities():
    a, b, c, x1, x2 = sp.symbols("A B C D_1 D_2", real=True)
    det = sp.Rational(1, 4)
    cross = x1 * x2 / c + sp.sqrt((a - x1**2 / c) * (b - x2**2 / c) - det / c)
    fiber = sp.Matrix([[a, cross, x1], [cross, b, x2], [x1, x2, c]])
    assert sp.simplify(fiber.det() - det) == 0
    x = sp.Symbol("x", real=True)
    u, w = [sp.Function(name, positive=True)(x) for name in ("u", "w")]
    lam = sp.Symbol("lambda", positive=True)
    a = 1 + u.diff(x, 2) / u
    c = lam + w.diff(x, 2) / w
    x1 = u.diff(x) * w.diff(x) / (u * w)
    assert sp.simplify(-(u * w).diff(x, 2) + (a + c + 2 * x1 - 1 - lam) * u * w) == 0
    # Laurent coefficients of (1-cos theta)^k multiplied by exp(-a^2 t).
    z = sp.Symbol("z")
    for k in range(1, 9):
        laurent = sp.expand((1 - (z + 1 / z) / 2) ** k)
        for j in range(k + 1):
            coefficient = sum(
                laurent.coeff(z, a) * (-a**2) ** j / sp.factorial(j)
                for a in range(-k, k + 1)
            )
            assert coefficient == (0 if j < k else sp.factorial2(2 * k - 1))
    print("Variant: determinant, mixed cancellation and powers 1 through 8 of the angular test checked.")


def weighted_replacement():
    # The clustered middle site's probability is much smaller than its neighbors'.
    xs = sp.Matrix([-1, 1, -sp.Rational(1, 5), 0, sp.Rational(1, 10**7), sp.Rational(1, 5)])
    phi = sp.Matrix([[1, x, x * x] for x in xs])
    masses = sp.Matrix([7, 9, 2, 3, sp.Rational(1, 10**11), 4])
    masses /= sum(masses)
    local_weights = sp.diag(0, 0, *masses[2:, 0])
    gram = phi.T * local_weights * phi
    hats = local_weights * phi * gram.inv() * phi.T
    u, v = hats[:, 0], hats[:, 1]
    ei, ej = sp.eye(len(xs))[:, 0], sp.eye(len(xs))[:, 1]
    assert (ei - u).T * phi == (ej - v).T * phi == sp.zeros(1, 3)
    assert abs(u[4]) < 1000 * masses[4] and abs(v[4]) < 1000 * masses[4]
    directed = ei * v.T + u * ej.T - u * v.T
    replacement = directed + directed.T
    assert replacement * phi == (ei * ej.T + ej * ei.T) * phi
    for i in range(len(xs)):
        for j in range(len(xs)):
            if replacement[i, j]:
                assert abs(xs[i] - xs[j]) <= sp.Rational(5, 8) * abs(xs[0] - xs[1])
    print("Cloud: one dispersed mass-weighted move, exact quadratic action, and 5/8 support bound checked.")


def local_invertibility():
    xs = sp.Matrix(range(7))
    masses = sp.Matrix([1, 2, 4, 5, 4, 2, 1])
    masses /= sum(masses)
    weight = sp.diag(*masses)
    phi = sp.Matrix([[1, x] for x in xs])
    correction = sp.zeros(len(xs))
    for ids in ((0, 1, 2, 3), (2, 3, 4, 5), (4, 5, 6)):
        restriction = sp.eye(len(xs))[list(ids), :]
        sub = restriction * phi
        local_weight = restriction * weight * restriction.T
        proj = sp.eye(len(ids)) - sub * (sub.T * local_weight * sub).inv() * sub.T * local_weight
        correction += restriction.T * proj * restriction
    assert correction.T * weight == weight * correction
    assert correction * phi == sp.zeros(len(xs), 2)
    assert correction.rank() == len(xs) - 2
    unit = sp.ones(len(xs), 1)
    centered = xs - 3 * unit
    variance = (centered.T * weight * centered)[0]
    half = unit * masses.T + centered * centered.T * weight / (10 * variance)
    assert half.rank() == 2
    perturbed = half + correction / 1000
    assert all(entry.is_positive for entry in perturbed)
    assert perturbed.rank() == len(xs)
    assert perturbed * phi == half * phi
    assert perturbed**2 * phi == half**2 * phi
    assert perturbed**2 * centered == centered / 100
    print("Projectors: rank-2 half-step becomes invertible on seven sites with exact low action preserved.")


if __name__ == "__main__":
    metric_identities()
    variable_amplitude_identities()
    weighted_replacement()
    local_invertibility()
