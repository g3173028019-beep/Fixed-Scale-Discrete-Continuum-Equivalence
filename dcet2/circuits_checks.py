"""Finite exact checks for CS, CU and CPV. Only the Python standard library."""
from fractions import Fraction
from itertools import product
from math import comb


def rank(rows):
    pivots = {}
    for row in rows:
        row = {k: Fraction(v) for k, v in row.items() if v}
        while row:
            col = min(row)
            leading = row[col]
            if col not in pivots:
                pivots[col] = {k: v / leading for k, v in row.items()}
                break
            for k, val in pivots[col].items():
                row[k] = row.get(k, 0) - leading * val
                if row[k] == 0:
                    del row[k]
    return len(pivots)


def axis_difference(poly, axis):
    out = {}
    for exponent, val in poly.items():
        for i in range(exponent[axis]):
            key = exponent[:axis] + (i,) + exponent[axis + 1 :]
            if any(key):
                out[key] = out.get(key, 0) + val * comb(exponent[axis], i)
    return out


def filtration(polys, dim):
    layers = [polys]
    while layers[-1]:
        layers.append([row for p in layers[-1] for i in range(dim)
                       if (row := axis_difference(p, i))])
    ranks = [rank(row for tail in layers[i:] for row in tail)
             for i in range(len(layers))]
    return tuple(a - b for a, b in zip(ranks, ranks[1:]))


def example_checks():
    dim = 4
    def powers(a):
        return {tuple(a * (i == j) for j in range(dim)): 1 for i in range(dim)}
    quartic = powers(4)
    radial = dict(quartic)
    for i in range(dim):
        for j in range(i):
            radial[tuple(2 * (k in (i, j)) for k in range(dim))] = 2
    test = [(powers(2), (1, 4)), (quartic, (1, 4, 4, 4)),
            (radial, (1, 4, 10, 4)), (powers(6), (1, 4, 4, 4, 4, 4))]
    values = []
    for poly, expected in test:
        dims = filtration([poly], dim)
        assert dims == expected
        values.append(dim + sum(a * c for a, c in enumerate(dims, 1)))
    assert values == [13, 41, 59, 85]
    return values


def univariate_translate(poly, shift):
    """P(x + shift) - P(shift), indexed by positive powers."""
    return tuple(sum(poly[a - 1] * comb(a, b) * shift ** (a - b)
                     for a in range(b, len(poly) + 1))
                 for b in range(1, len(poly) + 1))


def mul(left, right):
    f, v = left
    h, w = right
    return tuple(x + y for x, y in zip(f, univariate_translate(h, v))), v + w


def value(poly, k):
    return sum(v * k**i for i, v in enumerate(poly, 1))


def word_checks():
    unit = ((0, 0, 0, 0), 0)
    poly = (0, 1, 0, 1)
    def times(u, t):
        result = unit
        for _ in range(t):
            result = mul(result, u)
        return result
    count = 0
    for t in (1, 2, 3, 5, 11):
        a, b = times((poly, 0), t), unit
        z, rev = times((poly, 1), t), times((poly, -1), t)
        ref = poly
        for depth in range(1, 5):
            assert a[1] == b[1] == 0
            diff = tuple(x - y for x, y in zip(a[0], b[0]))
            assert diff[4-depth:] == tuple(t ** depth * x for x in ref[4-depth:])
            ref = tuple(x - y for x, y in zip(ref, univariate_translate(ref, 1)))
            a, b = (mul(mul(a, z), mul(b, rev)), mul(mul(b, z), mul(a, rev)))
            count += 1
    for v, shift, k in product(range(-3, 4), (-1, 0, 1), (41, 45, 62)):
        f, star = (5, 1, 4, 2), 12
        for energy in (poly, (0, 3, 0, 0)):
            nxt, nv = mul((f, v), (energy, shift))
            assert nv == v + shift
            assert value(f, k) - value(f, star) + value(energy, k + v) == (
                value(nxt, k) - value(nxt, star) + value(energy, star + v))
            count += 1
    return count


def charge_checks():
    """Exact Fourier trace via coefficients of the zero exponent mod grid size."""
    grid = 16
    shifts = (-1, 0, 1)
    count = wrapped = 0
    # A terminal charge uses conjugate(f_i(k') * phase_i(s)) * f_i(k).
    # Either velocity endpoint is allowed to move by one in this test.
    for k, kp, s, dv, dw in product(range(grid), range(grid), shifts, shifts, shifts):
        if abs((k + dv) - (kp + dw)) <= 3:
            continue
        trace = int((k - kp - s) % grid == 0)
        if 1 <= k < grid - 1 and 1 <= kp < grid - 1:
            assert trace == 0
            count += 1
        elif trace:
            wrapped += 1
    assert wrapped > 0  # the same test really needs the guard
    return count, wrapped


if __name__ == "__main__":
    print("CS four-dimensional filtration weights", example_checks())
    print("CS word and CU reference exponent identities", word_checks())
    print("CPV guarded cancellations and unguarded failures", charge_checks())
