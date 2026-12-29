"""Finite checks of the interval jet obstruction and equal-length interpolation."""
from fractions import Fraction as Q
from math import factorial
from itertools import product


def coefficient(m, ell):
    return Q(factorial(2*m),factorial(2*m+2*ell+1))*sum(
        Q(factorial(2*i+2*ell-1),factorial(2*i-1)) for i in range(1,m+1))


def jet_check():
    def transform(v,h):
        result=[Q(0)]*len(v)
        for i in range(1,len(v)):
            if i>=2:
                result[i-2]+=i*(i-1)*v[i]
            for j,b in h.items():
                if i+j-1<len(v):
                    result[i+j-1]+=i*b*v[i]
        return result
    count=0
    for m,ell in product(range(1,14),range(7)):
        n=2*m+2*ell+1
        a=coefficient(m,ell)
        b=coefficient(m+1,ell)
        assert b==Q((2*m+2)*(2*m+1),(n+2)*(n+1))*a+Q(2*m+2,(n+2)*(n+1))
        assert b-a<coefficient(1,ell)
        v=[Q(0)]*(n+1)
        h={2*ell:Q(3,7), 1:Q(-5,6), 3:Q(1,3)}
        v[2*m]=Q(1)
        v[n]=-a*h[2*ell]
        for j in range(m+ell):
            v=transform(v,h)
            assert v[1]==0
        count+=1
    print("GI3, GI4:",count,"exact boundary jets and recurrences")


def time_check():
    # The first power of 2 is the heat gap parameter, the opposite sign is
    # the energy increment. All powers used as actual waits are nonnegative.
    increments=[(-3,1,2), (0,2,-1),(-2,0,1)]
    weights=[]
    for i,gaps in enumerate(increments):
        nodes=[Q(2)**(-x) for x in gaps]
        start=3*i
        co=[Q(0)]*3
        for j,x in enumerate(nodes):
            p=[Q(1)]
            for y in nodes:
                if x==y:
                    continue
                p=[(a-y*b)/(x-y) for a,b in zip([0]+p,p+[0])]
            for k,b in enumerate(p):
                co[k]+=gaps[j]*b/x**start
        weights.append(co)
    for d in product(*increments):
        total=Q(0)
        for picks in product(range(3),repeat=3):
            coeff=Q(1)
            factors=[]
            for i,k in enumerate(picks):
                coeff*=weights[i][k]
                factors.append(3*i+k)
            assert 0<=factors[0]<factors[1]<factors[2]<10
            # Apply the actual word from the right to left.
            energy=15
            prev=10
            exponent=0
            for gap,pos in reversed(list(zip(d,factors))):
                exponent+=(prev-pos)*energy
                energy+=gap
                prev=pos
            exponent+=prev*energy
            total+=coeff*Q(2)**(-exponent)
        assert total==Q(2)**(-150)*d[0]*d[1]*d[2]
    print("GS6, GS7: 27 increment paths, 729 exact schedules")


if __name__=="__main__":
    jet_check()
    time_check()
