"""Fixed-point integer enclosures for the 89-mode example in dimension_time.md.

All comparisons used as certificates are integer or rational inequalities.
The decimal approximations printed at the end are only for readability.
"""

from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb, isqrt

M, h, d = 4096, 64, 6
u = 1 - Fraction(32, M * M)
SCALE = 10**140


class Interval:
    """An outward-rounded interval [lo, hi] / SCALE."""
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi):
        assert isinstance(lo, int) and isinstance(hi, int) and lo <= hi
        self.lo, self.hi = lo, hi

    @staticmethod
    def value(x):
        if isinstance(x, Interval):
            return x
        if isinstance(x, int):
            return Interval(x * SCALE, x * SCALE)
        assert isinstance(x, Fraction)
        n, v = x.numerator * SCALE, x.denominator
        return Interval(n // v, -((-n) // v))

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __add__(self, other):
        other = self.value(other)
        return Interval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-self.value(other))

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):
        other = self.value(other)
        entries = (self.lo * other.lo, self.lo * other.hi,
                   self.hi * other.lo, self.hi * other.hi)
        return Interval(min(entries) // SCALE, -((-max(entries)) // SCALE))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.value(other)
        assert other.lo > 0 or other.hi < 0
        return self * Interval(SCALE**2 // other.hi, -((-SCALE**2) // other.lo))

    def sqrt(self):
        assert self.lo >= 0
        return Interval(isqrt(self.lo * SCALE), 1 + isqrt(self.hi * SCALE))

    def contains(self, x):
        return self.lo <= x * SCALE <= self.hi

    def above(self, x):
        return self.lo > x * SCALE

    def below(self, x):
        return self.hi < x * SCALE

    def middle(self):
        return (self.lo + self.hi) / (2 * SCALE)


@lru_cache(None)
def cosine(j):
    """cos(2 pi j / M) from the exact half-angle recurrence."""
    assert 0 <= j < M and M & (M - 1) == 0
    if j == 0:
        return Interval.value(1)
    if j == M // 2:
        return Interval.value(-1)
    if j in (M // 4, 3 * M // 4):
        return Interval.value(0)
    if j > M // 2:
        return cosine(M - j)
    if j > M // 4:
        return -cosine(M // 2 - j)
    return ((1 + cosine(2 * j)) * Fraction(1, 2)).sqrt()


def lagrange_weight(i, xs, moments):
    # Integrate the cardinal polynomial at xs[i] for the indicated moments.
    coeff = [Interval.value(1)]
    denominator = Interval.value(1)
    for j, x in enumerate(xs):
        if i == j:
            continue
        coeff = [a - x * b for a, b in zip([0] + coeff, coeff + [0])]
        denominator = denominator * (xs[i] - x)
    return sum(a * b for a, b in zip(coeff, moments)) / denominator


def main():
    xs = [cosine(j) for j in range(d + 1)]
    moments = [sum(comb(k, j) * u**((k - 2 * j)**2)
                   for j in range(k + 1)) / (2**k) for k in range(d + 1)]
    weights = [lagrange_weight(i, xs, moments) for i in range(d + 1)]
    assert all(w.above(Fraction(1, 100000)) for w in weights)
    assert sum(weights).contains(1)
    assert (weights[0] * weights[1]).above(Fraction(1, 7))
    r = [sum(w * cosine(k * j % M) for j, w in enumerate(weights))
         for k in range(M // 2 + 1)]
    assert all(r[k].contains(u**(k * k)) for k in range(d + 1))
    assert all(v.above(Fraction(1, 500)) for v in r)
    assert all(v.below(u**4) for v in r[3:])
    error = r[7] - u**49
    assert error.above(Fraction(17, 10**37))
    assert error.below(Fraction(18, 10**37))
    # For the two-layer twist, each T_i has order dividing M.
    assert M % h == 0 and M % 2 == 0
    sin2 = (1 - cosine(M // h)) * Fraction(1, 2)
    assert (sin2 * Fraction(1, 104)).above(1 - u**8)
    # The ordinary graph gap, before the stochastic replacement, also clears 2 lambda.
    assert (sin2 * Fraction(1, 2) - 4 * (1 - cosine(1))).above(0)
    levels = [0] * 5
    for k in product(range(-2, 3), repeat=4):
        j = sum(t*t for t in k)
        if j <= 4:
            levels[j] += 1
    assert levels == [1, 8, 24, 32, 24]
    print("Grid period", M, "hidden period", h, "levels", levels)
    print("Symmetric pair masses including zero:", [w.middle() for w in weights])
    print("Minimum r:", min(v.middle() for v in r))
    print("r_7 - u^49:", error.middle())
    print("Hidden lower bound:", sin2.middle() / 104, "required >", float(1 - u**8))
    print("All interval tests passed.")


if __name__ == "__main__":
    main()
