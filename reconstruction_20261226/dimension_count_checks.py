"""Exact finite checks of the analytic countable constructions C4, C5, C7.

No boundary truncation of the Markov chain is used.
"""

from fractions import Fraction as F
from itertools import product

import sympy as sp


def check_budget():
    for L, unit, first, other in [(32, 128, 4, 2**32), (64, 2048, 100, 2**65)]:
        eta = F(3, 4) ** L
        rel = unit * (first * eta + other * eta**4 / (1 - eta**5))
        assert rel < (F(52, 1000) if L == 32 else F(21, 10000))
        print(f"L={L} correction fraction {float(rel):.12g} and cutoff {float(eta):.12g}")
    assert F(1, 2) + F(4, 17) == F(25, 34) < F(3, 4)
    d = F(1, 256)
    r = d / (1-d)
    assert d*(r+d) + d*(1-d) == d*(1+r) == r
    assert r+2*d < F(1, 64)
    p = F(2, 5)
    theta = F(9, 10)*(1 - p*F(7, 8)**2) + F(1, 10)
    assert theta == F(724375, 1000000) < F(3, 4)
    assert 1 - p*F(9, 8)**2 > 0
    assert F(9, 10)*(1-p*(1+r+2*d)) > F(1, 2)
    # Every nonempty head has one source determined by the last zero.
    for k in range(20):
        assert d**(k+2) / (r*d**k) == d*(1-d)


def check_labels(R, C, first, extra_sign=False):
    """Check the two elementary marked-pair types over exact radicals."""
    # The extra sign realizes an unrelated unmarked label in C4.
    size = 1 + (2 if first else 3) + int(extra_sign)
    gram, mult = sp.zeros(size), sp.zeros(size)
    for y in [0, R, -R]:
        mass = (1 - sp.Rational(1, R**2)) if not y else sp.Rational(1, 2*R**2)
        for xi, zeta, chi in product([-1, 1], repeat=3):
            entries = [1, y]
            if first:
                entries += [C * (y*y-1)/(R*R-1) + sp.sqrt(1-C*C/(R*R-1))*xi]
            else:
                entries += [R*int(bool(y))*xi, R*int(bool(y))*(
                    (C/R)*sp.sign(y)*xi + sp.sqrt(1-C*C/(R*R))*zeta)]
            if extra_sign:
                entries += [chi]
            v = sp.Matrix(entries)
            gram += mass/8 * v*v.T
            mult += mass/8 * y * v*v.T
    expected = sp.zeros(size)
    expected[0, 1] = expected[1, 0] = 1
    i, j = (1, 2) if first else (2, 3)
    expected[i, j] = expected[j, i] = C
    assert (gram - sp.eye(size)).applyfunc(sp.simplify).is_zero_matrix
    assert (mult - expected).applyfunc(sp.simplify).is_zero_matrix


def check_transfer():
    d = sp.Rational(1, 16)
    C = (1+d)/sp.sqrt(2*d)
    assert sp.simplify(C/(1+d)-1/sp.sqrt(2*d)) == 0
    assert sp.simplify(C*d/(1+d)-sp.sqrt(d/2)) == 0
    check_labels(8, C, True, True)
    check_labels(8, C, False, True)
    d = sp.Rational(1, 256)
    C1 = sp.sqrt((1+d)/(2*(1-d)))
    C2 = (1+d)/sp.sqrt(2*d)
    assert C1 < 12 and C2 < 12
    check_labels(32, C1, True)
    check_labels(32, C2, False)

    def mass(j):
        return (1-d)*d**(j-1)

    def support(j):
        return sp.Integer(1) if j == 1 else mass(j-1)+mass(j)

    for n in (1, 2, 3, 17):
        C = C1 if n == 1 else C2
        down = C*mass(n)/(support(n)*sp.sqrt(support(n+1)))
        up = C*mass(n)/(support(n+1)*sp.sqrt(support(n)))
        assert sp.simplify(up-1/sp.sqrt(2*support(n+1))) == 0
        assert sp.simplify(down-1/sp.sqrt(2*support(n))) == 0
    print("Exact Gram, centered multiplication, coefficient transfer and mass bounds passed.")


def circle_labels():
    d = sp.Rational(1, 256)
    for j in (1, 2, 3, 17):
        pj = (1-d)*d**(j-1)
        sj = sp.Integer(1) if j == 1 else pj*(1+d)/d
        sj1 = pj*(1+d)
        C = sp.sqrt(sj*sj1)/pj
        assert 0 < C < 17
        assert sp.simplify(C*pj/sj1/sp.sqrt(sj) - 1/sp.sqrt(sj1)) == 0
        assert sp.simplify(C*pj/sj/sp.sqrt(sj1) - 1/sp.sqrt(sj)) == 0
        # Label represents 32 D z^k sigma^b except for the unit.
        labels = {0:(0,0), 1:(1,0), j+1:((2 if j == 1 else 4),1)}
        if j > 1:
            labels[j] = (3,0)
        labels.update({-i:(-k,b) for i,(k,b) in labels.items() if i})
        arrows = {(-1,0):1, (0,1):1, (j,j+1):C, (-j-1,-j):C}
        for (i,(ki,bi)), (l,(kl,bl)) in product(labels.items(),repeat=2):
            assert ((ki-kl)%11 == 0) == (i == l)
            val = 0
            if (ki+1-kl)%11 == 0:
                power = int(i!=0) + int(l!=0) + 1
                val = sp.Rational(32**power,1024) * (C/32 if (bi+bl)%2 else 1)
            assert sp.simplify(val-arrows.get((i,l),0)) == 0
    print("Full-circle residue, multiplication and transfer identities passed.")


if __name__ == "__main__":
    check_budget()
    check_transfer()
    circle_labels()
