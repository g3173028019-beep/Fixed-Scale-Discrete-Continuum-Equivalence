"""Algebra checks for FT, PV and PFT. The infinite-dimensional steps are analytic."""
from fractions import Fraction as Q
import numpy as np


def check_tail_channel():
    count = 0
    for r in (Q(11, 10), Q(5, 4), Q(3), Q(10)):
        for critical in (5, 6, 7, 9):
            a, rho = r**2, r**(-critical)
            p = 1 / (1 + rho)
            b, H = p * (1/r + rho*r), p * (1/a + rho*a)
            c = p * (1 - 1/r) * (1 - rho/r)
            mean = (1-rho)/(1-rho*a)
            if critical == 6:
                assert b*b*(1+3*H) == H*(1+H)**2
            assert b*b < H < b < 1
            for k in (0, 1, 2, 7, 14):
                down, up = p*(1-a**(-k)), rho*p*(1-a**(-k-1))
                hold = 1-down-up
                assert hold >= c*a**(-k)
                assert (down/r+hold+up*r-c*a**(-k)) == b
                assert (down/a+hold+up*a)*a**k == H*a**k+(1-H)*mean
                count += 1
    print("FT exact rational level checks", count)


def check_crossing():
    def polynomial(y):
        c = [256, 2560, 10816, 25024, 34240, 27712, 12276, 2244, -99, -55, -3]
        p = Q(0)
        for v in c:
            p = y*p+v
        return y*p

    def chebyshev_values(y):
        x = y + 1
        return 4*x**3-3*x, 16*x**5-20*x**3+5*x

    for i in range(12):
        # Both polynomials have degree at most 11.
        y = Q(i, 10)
        t, z = chebyshev_values(y)
        assert t*t*(z+3)-(z+1)**2 == polynomial(y)
    lo, hi = Q(1, 100), Q(1)
    assert polynomial(lo) < 0 < polynomial(hi)
    for _ in range(100):
        u = (lo+hi)/2
        if polynomial(u) < 0:
            lo = u
        else:
            hi = u
    def b(y):
        t, z = chebyshev_values(y)
        return (t/z)**2
    assert Q('0.132896342633072392') < b(hi) < b(lo) < Q('0.132896342633072394')
    print("PFT crossing certified in (0.132896342633072392, 0.132896342633072394)")


def check_potential_convexity():
    rng = np.random.default_rng(712)
    count = 0
    for n in (3, 5, 7, 11):
        adjacency = np.roll(np.eye(n), 1, 0) + np.roll(np.eye(n), -1, 0)
        pair = adjacency - np.linalg.eigvalsh(adjacency)[0]*np.eye(n)
        pair /= pair.sum()
        for _ in range(50):
            U, Z = rng.normal(size=(2, n))
            x, y = np.subtract.outer(U,U), np.subtract.outer(Z,Z)
            M = np.sum(pair*np.cosh(x))
            d = np.sum(pair*y*np.sinh(x))
            dd = np.sum(pair*y*y*np.cosh(x))
            assert (2*M-1)*d*d <= 2*M*(M-1)*dd + 1e-12
            count += 1
    print("PV finite Hessian comparisons", count)


if __name__ == '__main__':
    check_tail_channel()
    check_crossing()
    check_potential_convexity()
