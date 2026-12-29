"""Exact finite algebra and a direct conditional-law diagnostic for Theorem CF.

The finite test uses a rotated Walsh basis with a nonzero tail. It is a test
of the block calculation, not a surrogate claim about a smooth metric.
"""

from fractions import Fraction as F
from itertools import product

import numpy as np


def rational_block():
    a = F(10**16-1,10**16+1)
    d = F(2*10**8,10**16+1)
    b, e = F(3,5), F(4,5)
    assert a*a+d*d == b*b+e*e == 1
    lam = [F(1,2**i) for i in (3,4,6,20,22,24,26)]
    s = lam[1]/32
    rho = s*s
    pi0 = (1-rho)/(1+rho)
    p = (1-4*s)/(1+rho)
    assert min(p*s, 4*s, 1-2*p*rho) >= s/2
    assert 6*s < lam[1]
    M2 = [1,1,4,9,9,1,1]
    tail = sum(u*v for u,v in zip(lam[3:],M2[3:]))
    total = sum(u*v for u,v in zip(lam,M2))
    cstar = F(1,2)
    # Rational Pythagorean choice so c and zeta are exact.
    eps = F(128,64**2-1)
    norm = F(64**2+1,64**2-1)
    assert norm**2 == 1+eps**2
    c = (norm**3-1)/(3*eps**2)
    zeta = (1-c)*eps**2/norm**2
    assert 0 < c < 1 and 1+3*c*eps**2 == norm**3
    assert 1-total > cstar and 12*eps*total < cstar/4
    assert tail < cstar/4 and 6*lam[3]/s < cstar/4
    # Compare squared values to avoid an irrational sqrt(pi_0).
    assert (18*d/zeta)**2 < pi0/4

    sample = []
    for x,y,z in product((-1,1), repeat=3):
        h = -d*x*y+a*z
        sample.append([1,F(x),F(y),a*x*y+d*z,b*h+e*x*z,-e*h+b*x*z,F(y*z),F(x*y*z)])
    for i,j in product(range(8),repeat=2):
        assert sum(row[i]*row[j] for row in sample) == 8*int(i==j)
    for row in sample:
        assert row[1]*row[2] == a*row[3]+d*(-b*row[4]+e*row[5])

    # In the residual-first basis (-b,e), (e,b), J has a negative edge.
    u, v = lam[3:5]
    J00, J01, J11 = b*b*u+e*e*v, b*e*(v-u), e*e*u+b*b*v
    assert J01 < 0
    h0,h1 = F(1),F(0)
    for k in range(41):
        assert h0 == b*b*u**k+e*e*v**k
        # Test all observed nonconstant pairs independently of a central gap.
        for i,j,l,t in product((1,2), repeat=4):
            expected = sum(
                sum(row[i]*row[j]*row[q] for row in sample)
                * sum(row[l]*row[t]*row[q] for row in sample)
                * ([F(1)]+lam)[q]**k / 64
                for q in range(8)
            )
            actual = F(int(i==j and l==t))
            if i!=j and l!=t:
                actual += a*a*lam[2]**k+d*d*h0
            assert expected == actual
        h0,h1 = J00*h0+J01*h1, J01*h0+J11*h1
    print("CF exact: positivity budgets, Walsh rotations, signed block and 656 pair correlations")
    return sample, d, pi0, eps, c, zeta


def conditional_law(sample,d,pi0,eps,c,zeta):
    rows = []
    for basis, z, v, signs in product(sample, (-1,1), product((-1,0,1),repeat=3),
                                     product((-1,1),repeat=3)):
        weight = np.prod([.5 if x==0 else .25 for x in v]) / (8*2*8)
        y = np.array(basis[1:4],dtype=float)
        v = np.sqrt(2.)*np.array(v,dtype=float)
        a = (y + float(eps)*(float(c)**.5*z*y+(1-float(c))**.5*v))/np.sqrt(1+float(eps)**2)
        tilt = 1+float(d/zeta)/float(pi0)**.5*v[0]*v[1]*signs[0]
        rows.append([weight,tilt,1,*a,*signs])
    rows = np.array(rows)
    test = rows[:,2:]
    worst = 0.
    for tilted in (False,True):
        w = rows[:,0]*rows[:,1] if tilted else rows[:,0]
        assert min(w)>0
        worst = max(worst,np.max(abs(test.T@(w[:,None]*test)-np.eye(7))))
        for i,j in product((1,2),repeat=2):
            factors = test[:,i]*test[:,j]
            moments = (w*factors) @ test
            control = [float(sum(row[i]*row[j]*row[q] for row in sample)/8) for q in range(4)]
            control += [float(d)/float(pi0)**.5 if tilted and i!=j else 0.,0.,0.]
            worst = max(worst,np.max(abs(moments-control)))
    assert worst < 1.e-13
    print(f"CF numerical: {len(rows)} outcomes per cell, root and ordinary Gram/third tensors, max error {worst:.3g}")


if __name__=="__main__":
    conditional_law(*rational_block())
