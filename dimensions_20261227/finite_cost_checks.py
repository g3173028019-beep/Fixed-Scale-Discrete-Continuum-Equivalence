"""Finite checks of the periodic order threshold and elimination formulas."""
from itertools import permutations
from math import prod

import sympy as sy
from mpmath import iv


def exact_checks():
    u, v, x = sy.symbols('u v x')
    s4 = sum(x**j for j in range(4))
    s9 = sum(x**j for j in range(9))
    R = (u**8 - 5*u**7 + 16*u**6 - 5*u**5*v - 23*u**5
         + 8*u**4*v + 16*u**4 - 8*u**3 - 4*u**2*v + 4*u**2
         - 2*u*v**2 + 4*u*v - 2*u - v**3 + 3*v**2 - 3*v + 1)
    assert sy.expand(R.subs({u: s4, v: s9})) == 0
    poly = sy.Poly(R, u, v)
    assert len(poly.terms()) == 17
    assert [(i, j) for i, j in poly.monoms() if i+2*j >= 8] == [(8, 0)]
    assert sy.expand(s4-(1+x)*(1+x*x)) == 0
    beta = sy.Rational(1, 4)
    p = [(1 + 2*beta*sy.cos(sy.pi*j/3) + 2*beta**4*sy.cos(2*sy.pi*j/3)
          + sy.Rational(1, 8)*(-1)**j)/6 for j in range(6)]
    assert all(z.is_Rational and z > 0 for z in p)
    modes = [sum(p[j]*sy.cos(2*sy.pi*r*j/6) for j in range(6))
             for r in range(6)]
    assert modes == [1, beta, beta**4, sy.Rational(1, 8), beta**4, beta]
    print("E1 elimination verified, weighted degrees through 8")
    print("E2 rational base six-cycle probabilities", p)
    print("E2 rational base multipliers", modes)


perm = [((-1)**sum(a > b for i, a in enumerate(p) for b in p[i+1:]), p)
        for p in permutations(range(5))]


def det(cols):
    return sum(sign*prod(col[i] for i, col in zip(p, cols))
               for sign, p in perm)


def grid_checks():
    iv.dps = 80
    N, q = 41, 4
    t = iv.mpf(1)/100
    angle = 2*iv.pi/N
    target = [iv.exp(-t*j*j) for j in range(q+1)]
    cols = [[iv.cos(angle*k*j) for j in range(q+1)] for k in range(q+1)]
    denom = det(cols)
    assert abs(denom) > iv.mpf("1e-22")
    weights = [det(cols[:j]+[target]+cols[j+1:])/denom for j in range(q+1)]
    assert all(w > iv.mpf("0.000072") for w in weights)
    modes = [sum(w*iv.cos(j*k*angle) for k, w in enumerate(weights))
             for j in range(N//2+1)]
    assert all(z > iv.mpf("0.03") for z in modes)
    assert all(z < iv.mpf("0.961") for z in modes[2:])
    assert target[1] > iv.mpf("0.99")
    mismatch = modes[5] - iv.exp(-25*t)
    assert abs(mismatch) > iv.mpf("1e-15")
    print("C3 N=41 t=1/100")
    print("C3 cosine masses (rounded)", [float(w.a) for w in weights])
    print("C3 minimum multiplier (rounded)", min(float(z.a) for z in modes))
    print("C3 fifth error (rounded)", float(mismatch.a))
    print("C3 d=4 site count", N**4, "destinations per row", 9**4)


if __name__ == "__main__":
    exact_checks()
    grid_checks()
