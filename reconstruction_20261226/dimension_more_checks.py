"""Exact rational and interval certificates for the 167, 189 and 190 step optima."""

from fractions import Fraction
from math import comb
from sympy import Poly, Rational, Symbol, chebyshevt

from dimension_checks import Interval, M as PERIOD, cosine, lagrange_weight


M = 1024
m = Fraction(9, 10)
c = m**3


def cos_step(j):
    assert PERIOD % M == 0
    return cosine((j % M) * (PERIOD // M))


def lower_certificate():
    x = Symbol("x")
    a = [Fraction(v) for v in ("-1.0002", "7.13546", "-7.04614", "1.177996")]
    p = Poly(chebyshevt(9, x) + sum(a[j] * (10 * (1-x))**j for j in range(4)), x)
    assert p.eval(1) < 0 and p.count_roots(Rational(521, 1000), 1) == 0
    b = [1, 1, (m*m + 2*m + 3)/2, (10 - 15*m + 6*m**4 - m**9)/(4*(1-m)**3)]
    v = sum(s*t for s, t in zip(a, b))
    assert v == Fraction(854154109989, 10**12) and v*v > c and v > 0
    assert cos_step(166).above(Fraction(521, 1000))
    assert cos_step(167).below(Fraction(521, 1000))
    print("Dual bound on r_9:", -v)
    a = [Fraction(v) for v in ("-0.92345036", "3.07553129", "-1.43534046", "0.15472067")]
    d6, d11, d17 = map(Fraction, ("0.95713425", "-0.03832482", "0.00454092"))
    p = Poly(sum(a[j] * (10 * (1-x))**j for j in range(4)) +
             d6 * chebyshevt(6, x) + d11 * chebyshevt(11, x) + d17 * chebyshevt(17, x), x)
    assert p.eval(1) < 0 and p.count_roots(Rational(3996, 10000), 1) == 0
    v = sum(s*t for s, t in zip(a, b)) + d11*c
    assert v == Fraction(113547587237, 400000000000000) and v > 0
    assert cos_step(189).above(Fraction(3996, 10000))
    assert cos_step(190).below(Fraction(3996, 10000))
    print("PSD contradiction margin:", v)
    a = [Fraction(v) for v in ("-1.001", "7.2544364", "-7.28969147", "1.23050559")]
    p = Poly(chebyshevt(9, x) + sum(a[j] * (10 * (1-x))**j for j in range(4)), x)
    assert p.eval(1) < 0 and p.count_roots(Rational(5245, 10000), 1) == 0
    v = sum(s*t for s, t in zip(a, b))
    assert 2*v-1 > m*m
    assert cos_step(166).above(Fraction(5245, 10000))
    print("Unrestricted pair lower bound:", 2*v-1, float(2*v-1))
    a = [Fraction(v) for v in ("-0.92745159", "3.0932345", "-1.44945041", "0.15715663")]
    d6, d11, d17 = map(Fraction, ("0.9592206011", "-0.0367742033", "0.0040051956"))
    p = Poly(sum(a[j] * (10 * (1-x))**j for j in range(4)) +
             d6 * chebyshevt(6, x) + d11 * chebyshevt(11, x) + d17 * chebyshevt(17, x), x)
    assert p.eval(1) < 0 and p.count_roots(Rational(4052, 10000), 1) == 0
    v = sum(s*t for s, t in zip(a, b)) + d11*m*m
    assert v > 0
    assert cos_step(188).above(Fraction(4052, 10000))
    assert cos_step(189).below(Fraction(4052, 10000))
    print("Unrestricted PSD contradiction margin:", v, float(v))


def upper_certificate(fixed, solve, lo, hi, cap=c):
    weights = {s: Interval.value(Fraction(v, 10**6)) for s, v in fixed.items()}
    target = [sum(comb(j, i) * m**((j-2*i)**2)
                  for i in range(j+1)) / (2**j) for j in range(4)]

    def power(x, j):
        result = Interval.value(1)
        for _ in range(j):
            result = result * x
        return result

    moments = [target[j] - sum(w * power(cos_step(s), j) for s, w in weights.items())
               for j in range(4)]
    xs = [cos_step(s) for s in solve]
    for i, s in enumerate(solve):
        weights[s] = lagrange_weight(i, xs, moments)
    assert all(w.above(Fraction(1, 200)) for w in weights.values())
    r = [sum(w * cos_step(s*j) for s, w in weights.items()) for j in range(M//2+1)]
    assert all(r[j].contains(m**(j*j)) for j in range(4))
    assert all(v.above(lo) and v.below(hi) for v in r[4:])
    assert lo**2 < cap and hi < cap
    print("Four solved masses:", [(s, weights[s].middle()) for s in solve])
    print("Extrema for 4 <= j <= 512:",
          min(v.middle() for v in r[4:]), max(v.middle() for v in r[4:]))


if __name__ == "__main__":
    lower_certificate()
    upper_certificate(
        {22: 17135, 24: 59999, 40: 13705, 45: 36046,
         46: 5117, 56: 61840, 57: 6721, 59: 52813},
        [21, 41, 58, 167], Fraction(-84, 100), Fraction(71, 100))
    upper_certificate(
        {18: 60429, 38: 40760, 68: 36725, 78: 31618,
         88: 58176, 91: 42370, 93: 93382, 94: 35327},
        [0, 48, 95, 190], Fraction(4, 1000), Fraction(725, 1000))
    upper_certificate(
        {18: 6056, 28: 31074, 38: 20581, 58: 28322, 68: 12676,
         78: 13023, 88: 144121, 91: 87369, 93: 14066},
        [0, 48, 92, 189], Fraction(1, 1000), Fraction(809, 1000), m*m)
    print("All exact checks passed.")
