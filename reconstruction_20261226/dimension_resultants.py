"""Exact no-exception certificates for the jump obstruction, q = 3,...,12."""
from math import comb
import sympy as sp


t, z = sp.symbols("t z")


def divided_difference(f):
    return sp.div(f - f.subs(t, z), t - z, z)[0]


def resultant(q):
    # H is a multiset. Its repeated central exponent is intentional.
    H = [2*j for j in range(1, q+1)] + [q+1]
    s = sum(t**(j-1) for j in H)
    a = sum(t**(i+j-4) for k, i in enumerate(H) for j in H[:k])
    r = sp.resultant(divided_difference(s), divided_difference(a), z)
    return sp.Poly(r, t, domain=sp.ZZ)


def same_sign(coeffs):
    return min(coeffs) >= 0 and max(coeffs) > 0


def check(q):
    r = resultant(q)
    assert not r.is_zero
    if r.LC() < 0:
        r = -r
    if same_sign(r.all_coeffs()):
        print(q, r.degree(), "direct", flush=True)
        return
    # x/(1+x) takes (0,infinity) onto (0,1).
    # Expand (1+x)^degree r(x/(1+x)) with exact integer coefficients.
    d = r.degree()
    b = [0] * (d+1)
    for (i,), a in r.terms():
        a = int(a)
        for j in range(d-i+1):
            b[i+j] += a * comb(d-i, j)
    assert same_sign(b) or same_sign([-v for v in b])
    print(q, d, "unit-interval transform", flush=True)


if __name__ == "__main__":
    for q in range(3, 13):
        check(q)
