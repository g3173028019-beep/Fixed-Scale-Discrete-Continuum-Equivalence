"""Exact Fourier perturbation checks for GE/GEA, independent of the entropy proof."""
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from collections import defaultdict
import sympy as sp


def bil(k, B, l):
    return sum(F(B[i,j])*a*b for i,a in enumerate(k) for j,b in enumerate(l))


def add(*vectors):
    out = defaultdict(F)
    for vector in vectors:
        for k,x in vector.items():
            out[k] += x
    return {k:x for k,x in out.items() if x}


def shift(k,l):
    return tuple(a+b for a,b in zip(k,l))


def multiply(v,w):
    z = defaultdict(F)
    for k,x in v.items():
        for l,y in w.items():
            z[shift(k,l)] += x*y
    return z


def cosines(k,n):
    return {tuple(s*a for a in k)+(t*n,):F(1)
            for s,t in product([-1,1],repeat=2)}


def variation(v,field,B):
    z = defaultdict(F)
    for k,x in v.items():
        for l,y in field.items():
            target = shift(k,l)
            z[target] += x*y*bil(k[:-1],B,target[:-1])
    return z


def angular_variation(v,field):
    z = defaultdict(F)
    for k,x in v.items():
        for l,y in field.items():
            z[shift(k,l)] += x*y*(k[-1]**2+F(k[-1]*l[-1],2))
    return z


def energy(j,G):
    return bil(j[:-1],G,j[:-1])+j[-1]**2


def inverse(v,E,G):
    return {k:x/(E-energy(k,G)) for k,x in v.items() if x and E!=energy(k,G)}


def middle(u,v):
    # Central letter is 2 cos y. This tests sqrt(2) times the normalized letter.
    return sum(x*v.get(k[:-1]+(k[-1]+s,),F(0)) for k,x in u.items() for s in (-1,1))


def test_fourier(k,n,l,r,q,G,B,horizontal=False):
    m=len(k)
    e=(q,)+(0,)*(m-1)
    C=B*G.inv()*B
    h=shift(k,l)
    norm = 1 if horizontal else F(1,2)
    f=lambda x,a:{k:norm*t for k,t in cosines(x,a).items()}
    A=energy(k+(n,),G)
    b=energy(l+(r,),G)
    X=A-b-2*r-1
    Y=b-A-2*n-1
    yshift = 0 if horizontal else q
    U=A-energy(shift(k,e)+(n+yshift,),G)
    V=b-energy(shift(l,e)+(r+yshift,),G)
    W=A-energy(shift(l,e)+(r+yshift+1,),G)
    Z=b-energy(shift(k,e)+(n+yshift+1,),G)
    factor = F(1,2) if horizontal else F(1)
    dk,zk=bil(k,B,shift(k,e)),bil(l,B,shift(k,e))
    dl,zl=bil(l,B,shift(l,e)),bil(k,B,shift(l,e))
    target = (-bil(k,C,l)*(1/X+1/Y)
              -dk*zk*(1/(X*U)+1/(Y*Z)+1/(U*Z))
              -dl*zl*(1/(X*W)+1/(Y*V)+1/(W*V)))
    if horizontal:
        # For n=r=0 and the test field 2 cos((q e1+h)x) cos y,
        # the two sign paths in y double the formula with a factor 1/2.
        alt=(1/X+1/Y)*(-bil(k,C,l)-dk*zk/U-dl*zl/V)
        assert target==alt
    D=cosines(e,yshift)
    for mismatch in (False,True):
        h1=shift(h,(0,1)+(0,)*(m-2)) if mismatch else h
        trial={k:factor*v for k,v in cosines(shift(e,h1),yshift+n+r+1).items()}
        DV=multiply(D,trial)
        def derivatives(u,E):
            d=inverse(variation(u,D,B),E,G)
            v=inverse(variation(u,trial,B),E,G)
            dv=inverse(add(variation(u,DV,C),variation(v,D,B),variation(d,trial,B)),E,G)
            return u,d,v,dv
        u,d1,v1,x1=derivatives(f(k,n),A)
        w,d2,v2,x2=derivatives(f(l,r),b)
        actual = middle(x1,w)+middle(u,x2)+middle(d1,v2)+middle(v1,d2)
        if horizontal:
            actual/=2
        assert actual==(0 if mismatch else target),(actual,target)

    if not horizontal:
        pure=lambda a,x:{(0,)*m+(s*a,):F(x) for s in (-1,1)}
        f1=pure(1,1)
        free=f(k,n)
        derivative=inverse(angular_variation(f1,free),F(1),G)
        second=inverse(angular_variation(pure(2,F(1,2)),free),F(4),G)
        got=middle(free,derivative)-sum(v*second.get(j,0) for j,v in free.items())
        assert got==-2*bil(k,G,k)/(A*A-4*n*n)


def check_newton():
    # Repetitions are deliberate, since no lower bound on the node gaps is used.
    z=sp.symbols('z')
    nodes=[sp.Rational(1,7),sp.Rational(2,5),sp.Rational(2,5),sp.Rational(9,10),sp.Rational(1)]
    for degree in [11,15,17]:
        residual=degree-5
        interpolant=0
        for j in range(len(nodes)):
            dd=sum(sp.prod(terms) for terms in
                   combinations_with_replacement(nodes[:j+1],residual-j))
            interpolant+=dd*sp.prod(z-x for x in nodes[:j])
        remainder=z**degree-z**5*interpolant
        assert sp.rem(remainder,sp.prod(z-x for x in nodes),z)==0
        assert sp.rem(remainder,z**5,z)==0


if __name__=="__main__":
    G=sp.Matrix([[17,sp.Rational(1,3)],[sp.Rational(1,3),19]])
    B=sp.diag(17,-19)
    for q in (201,331,1259):
        for n,r in [(16,16),(16,24),(24,16)]:
            test_fourier((5,12),n,(6,19),r,q,G,B)
    print("X5 and X6: nine angular mixed coefficients and nine off-group zeros, exact")
    G=sp.Matrix([[17,1,1],[1,19,2],[1,2,19]])
    B=sp.diag(0,1,-1)
    for q in (201,331,1259):
        test_fourier((5,12,2),0,(6,19,1),0,q,G,B,True)
        test_fourier((5,12,2),0,(5,12,2),0,q,G,B,True)
    print("F6: six horizontal coefficients (including three diagonal) and six off-group zeros, exact")
    check_newton()
    print("Newton recovery: three repeated-node and vanishing-order identities, exact")
