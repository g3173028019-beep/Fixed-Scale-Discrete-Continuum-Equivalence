"""Finite tests of JW near zero and of the scale-separated exponential filters."""

from fractions import Fraction as F
from itertools import product
from math import prod

import mpmath as mp


def cosine_average(freq):
    return F(sum(sum(s*k for s,k in zip(sign,freq)) == 0
                 for sign in product((-1,1), repeat=len(freq))), 2**len(freq))


def moving_mode(n, k):
    # Derivatives for the unnormalized cosine, avoiding the resonant k=2n.
    assert k != 2*n
    return [(abs(k-n), F(k*n, (k-n)**2-n*n)), (k+n, -F(k*n,(k+n)**2-n*n))]


def derivative(n, m, k):
    # Return the derivative of <phi_1 phi_n,phi_m> divided by 2 sqrt(2).
    original = (1, n, m)
    total = 2*cosine_average((k,)+original)
    for j, r in enumerate(original):
        for s, coeff in moving_mode(r, k):
            total += coeff*cosine_average(original[:j]+(s,)+original[j+1:])
    return total


def cosine_tests():
    for k in range(3, 101):
        assert derivative(1, k, k) == F(2, k*k-4)
    for n in range(1, 101):
        if n != 2:
            assert derivative(1, n, n+2) == F(1, n*(2-n))
    for k in (89, 1024, 10**6):
        for j in range(1, 31):
            for n in range(1, j+1):
                m = k+j+1
                target = -F(n*(k+n+1), (k+2)*(k+2*n)*(k+2*n+2)) if j == n else F(0)
                assert derivative(n, m, k) == target
    print("JW: 197 exact low derivatives and 3 triangular 30x30 high minors.")


def asmp(x):
    return mp.mpf(x.numerator)/x.denominator


def filters():
    mp.mp.dps = 180
    R, gap = 12, 10**9
    m = R//2
    x = [1+F(i,2*R)+F(i*i,3*R*R) for i in range(R)]
    y = [1+F(i,R)+F(i*i,2*R*R) for i in range(R)]
    d = []
    for first in range(R-m):
        inds = list(range(first, first+m+1))
        col = [F(0)]*R
        for i in inds:
            col[i] = 1/prod(x[i]-x[j] for j in inds if j != i)
        for k in range(m):
            assert sum(c*t**k for c,t in zip(col,x)) == 0
        norm = mp.sqrt(sum(asmp(c)**2 for c in col))
        d.append([asmp(c)/norm for c in col])
    Q,_ = mp.qr(mp.matrix(d).T)
    basis = Q[:,:m]
    errors = []
    for k in range(m):
        residual = mp.matrix([[asmp(t)**k for t in x]])*basis
        errors.extend(abs(value) for value in residual)
    assert max(errors) < mp.mpf('1.e-150')
    A = mp.matrix(3*R,3*m)
    cross = mp.mpf(0)
    sdiag = mp.inf
    for a,b in product(range(3),repeat=2):
        ratio = mp.mpf(gap)**(a-b)
        mat = mp.matrix([[mp.exp(-R*ratio*asmp(t)*asmp(u)) for t in x] for u in y])
        block = mat*basis
        A[a*R:(a+1)*R,b*m:(b+1)*m] = block
        if a == b:
            sig = mp.svd(block,compute_uv=False)
            sdiag = min(sdiag, sig[m-1])
        else:
            cross = max(cross, mp.norm(block))
    sfull = mp.svd(A,compute_uv=False)[3*m-1]
    assert cross < sdiag/100 and sfull > sdiag/2
    print("JI: 36 exact moment cancellations; 3 scales, 18 retained directions.")
    print("JI: diagonal minimum",mp.nstr(sdiag,8),"largest off-block norm",mp.nstr(cross,8))
    print("JI: joint minimum",mp.nstr(sfull,8))


if __name__ == "__main__":
    cosine_tests()
    filters()
