"""Finite checks on the algebraic support obstruction and its pointwise example."""
from fractions import Fraction
from itertools import product

import numpy as np


def times(g, h):
    b, v, w = g
    a, z, t = h
    return b+a, v+z, w+t+a*v


def inverse(g):
    b, v, w = g
    return -b, -v, b*v-w


def check_group():
    count = 0
    rng = np.random.default_rng(1247)
    for d in (1, 2, 4, 7):
        for b, a in product(range(-8, 9), repeat=2):
            v, w, z, t = rng.integers(-100, 100, (4, d))
            g, l = (b,v,w), (a,z,t)
            bc, vc, wc = times(inverse(l), times(g,l))
            assert bc == b and np.array_equal(vc,v)
            assert np.array_equal(wc, w+a*v-b*z)
            for i in range(d):
                for sign in (-1,1):
                    nu = sign*np.eye(d, dtype=int)[i]
                    b2,v2,w2 = times((1,nu,nu), g)
                    assert np.array_equal(w2-b2*v2, w-b*v-v)
                    count += 1
    print("CL3", count, "conjugation and right-normal update checks")


def check_blocks():
    rho = Fraction(3,2)
    kappa = Fraction(1,17)
    x, y = Fraction(0), Fraction(0)
    for level in range(100):
        xn = kappa/rho-y/rho**2
        yn = -x/rho**2
        assert rho*xn+y/rho == kappa
        assert rho*yn+x/rho == 0
        assert abs(xn) <= kappa/rho/(1-rho**-4)
        x,y = xn,yn
    print("CL5 100 exact coefficient pairs")
    residual = 0.
    for d in (1,2,4,7):
        n = 2*d+1
        v = np.exp(2j*np.pi*np.outer(np.arange(n),np.arange(-d,d+1))/n)
        for i in range(n):
            mat = np.outer(np.ones(n),v[:,i].conj())/n
            target = np.zeros_like(v)
            target[:,i] = 1.
            real = np.block([[mat.real,-mat.imag],[mat.imag,mat.real]])
            residual = max(residual, np.max(abs(real @ np.vstack([v,-1j*v])
                                                - np.vstack([target,-1j*target]))))
    assert residual < 1e-12
    print("CL5 maximum phase selector and realification residual",residual)


if __name__ == "__main__":
    check_group()
    check_blocks()
