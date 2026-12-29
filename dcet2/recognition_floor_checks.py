"""Rational diagnostics for Theorem IF. These test local rows, not tail limits."""
from fractions import Fraction as F
from itertools import product


s, beta = F(1, 128), F(1, 4)
zeta, eps = F("1e-4"), F("1e-7")
rho = {i: (F(1, 2) if i < 0 else s**(2*(i+1))) for i in range(-2, 12)}


def index_check(r, a_end):
    a = [F(0)] * len(r) + [a_end]
    r = [1] + list(r)
    for i in reversed(range(1, len(r)-1)):
        a[i] = (1-beta + (r[i+1]-s)*a[i+1]) / (1/s-1/r[i])
        assert F(".0058") <= a[i] <= F(".0061")
        diagonal = beta-a[i]/r[i]-a[i+1]*r[i+1]
        assert diagonal > F(".23")
        assert a[i]/s + diagonal + a[i+1]*s == 1
    deficit = 1-beta + a[1]*(r[1]-s)
    assert F(".75") < deficit < F(".757")
    assert beta-a[1]*r[1] + a[1]*s + deficit == 1
    assert rho[0] * deficit / 2 == rho[-1] * deficit * s**2


def special_check():
    for i in range(7):
        lo = i-1
        k = rho[i] / (rho[i] + rho[i+1])
        assert 0 < 1-k < 1
        assert rho[i]*(1-k) == rho[i+1]*k
        up = s**2/2
        backward = rho[i]*(1-up)/rho[lo]
        assert up <= backward <= 1-up
        assert rho[i+1]/2 == rho[i]*up
        assert rho[lo]*backward == rho[i]*(1-up)
    assert 7*eps < F(".000045") < s * F(".0058")
    assert 14*eps < zeta and 18*zeta < F(".01")
    assert F(".4")*eps*s**2/48 > F("1e-14")
    assert F(".235") + F(".757")*s < beta
    assert beta/3 + 2*F(".0061") + 9*zeta < F(".10")


def conditional_check():
    signs = (-1, 1)
    flips = [(), (0, 2), (1, 2)]
    for x in product(signs, repeat=3):
        for flip in flips:
            y = tuple(-bit if i in flip else bit for i, bit in enumerate(x))
            assert (1-x[0]*y[0])*(1-x[1]*y[1])*(1+x[2]*y[2]) == 0
        for i, j in ((0, 1), (0, 2), (1, 2)):
            target = (1, x[i], x[j])
            for m, n in product(range(3), repeat=2):
                actual = sum(F(3, 6)*(sign*target[m])*(sign*target[n]) for sign in signs)
                assert actual == target[m]*target[n]
    assert F(".499") - F(".235") - 9*F(".025") > F(".03")


if __name__ == "__main__":
    prefixes = 0
    for r in product((F(1, 2), F(1)), repeat=8):
        for a_end in (F(".0058"), F(".0061")):
            index_check(r, a_end)
            prefixes += 1
    special_check()
    conditional_check()
    print(f"IF: {prefixes} rational Jacobi prefixes, root balance, chart transitions, "
          "spectral constants, signs and probability floor passed")
