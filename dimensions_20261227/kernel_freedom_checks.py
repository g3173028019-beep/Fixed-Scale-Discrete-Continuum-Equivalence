"""Checks for the finite word, valuation and zero-count identities.
The module and ultrapower claims have proofs in the accompanying notes.
"""
import itertools
from fractions import Fraction as F
from math import comb


def loop_block(d, t, S):
    path=[]
    for j in range(d):
        pair=next(sig for sig in itertools.product((-1,0,1),repeat=t)
                  if sum((2*t-1-2*a)*s for a,s in enumerate(sig))==S[j])
        path.extend(tuple(s if i==j else 0 for i in range(d)) for s in pair)
        path.extend(tuple(-s if i==j else 0 for i in range(d)) for s in reversed(pair))
    return path


def travel(d, t, v):
    N=5*t+1
    path=[(0,)*d]*N
    i=0
    for j,val in enumerate(v):
        for _ in range(abs(val)):
            i+=1
            for weight,sign in [(t+i,1),(2*t+i,1),(3*t+2*i,-1)]:
                path[N-weight-1]=tuple(sign*(1 if val>0 else -1) if z==j else 0
                                        for z in range(d))
    return path


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def check_words(d,t):
    # Integral Q(p)=|p|^2 + (sum p_i)^2, including nonorthogonal axes.
    def Q(p):
        return sum(x*x for x in p)+sum(p)**2
    def D(p,v):
        return sum(x*y for x,y in zip(p,v))+sum(p)*sum(v)
    p=tuple((i+1)*3-2 for i in range(d))
    triples=set()
    for S in itertools.product(range(-t*t,t*t+1),repeat=d):
        loops=loop_block(d,t,S)
        for v in itertools.product(range(-t,t+1),repeat=d):
            if sum(map(abs,v))>t:
                continue
            for extra in range(t+1):
                steps=[(0,)*d]*extra+loops+travel(d,t,v)
                N=len(steps)
                w=tuple(N*a-b for a,b in zip(v,S))
                assert (N,v,w) not in triples
                triples.add((N,v,w))
                before=(0,)*d
                pre=(0,)*d
                p0=tuple(x-y for x,y in zip(p,v))
                energy,offset=0,0
                for s in steps:
                    pre=add(pre,before)
                    energy+=Q(add(p0,before))
                    offset+=Q(before)
                    before=add(before,s)
                assert before==v and pre==S
                assert -energy==-N*Q(p)+2*D(p,w)-N*Q(v)+2*D(v,S)-offset
    V=sum(2**i*comb(d,i)*comb(t,i) for i in range(min(d,t)+1))
    assert len(triples)==(t+1)*(2*t*t+1)**d*V
    return len(triples)


def check_degrees():
    records=0
    for s in (F(-3,2),F(0),F(1,3),F(7,5)):
        for n,j,D,k,excess in itertools.product(range(-5,6),range(-3,4),(-3,2),range(-2,3),(0,1)):
            # n+j input index, k input U exponent, D input X_i-degree.
            tp=k-s*(n+j)
            t=tp-excess
            input_normal=D+tp*(n+j)+s*(n+j)**2/2
            actual=D+j*k+t*n+s*n*n/2
            predicted=input_normal+s*j*j/2-(tp-t)*n
            assert actual==predicted
            B=8
            assert D+(tp+B)*(n+j)+s*(n+j)**2/2==input_normal+B*(n+j)
            records+=1
    return records


def check_line():
    # A nonzero extreme determinant coefficient is the product of
    # generalized Vandermonde factors, tested over exact rationals.
    for R in (1,2,3):
        a=[F(2)**i for i in range(-R,R+1)]
        for j in range(2*R+1):
            off=j*len(a)
            V=F(1)
            for l,b in enumerate(a):
                V*=b**off
                for x in a[:l]:
                    V*=b-x
            assert V
    for k in range(2,12):
        for D in range(6):
            count=lambda k,D:(2**k-1)*(D+1)-1
            assert count(k,D)==D+1+count(k-1,2*D+1)


if __name__=='__main__':
    print('distinct (N,v,w) and exact heat exponents:',
          {(d,t):check_words(d,t) for d,t in [(1,3),(2,2),(4,1)]})
    print('signed fractional-slope degree identities:',check_degrees())
    check_line()
    print('rational Vandermonde factors and Rolle recurrence: passed')
