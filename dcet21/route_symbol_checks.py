"""Exact finite checks for RQ4--5, and small Gaussian-binomial ratios."""
from itertools import permutations, product
from fractions import Fraction
from math import prod

def sign(w):
    return (-1)**sum(1 for i,z in enumerate(w) for t in w[i+1:] if z>t)

def test_words():
    tested=0
    for p in range(2,9):
        t=p*(p+1)//2
        r=0
        bs=[2**i for i in range(1,p+1)]
        for perm in permutations(range(1,p+1)):
            exponent=0
            v=0
            for j in perm:
                exponent+=v
                v+=1
                exponent+=v*(j-1)
            assert exponent==t-p+sum(i*l for i,l in enumerate(perm))
            r+=sign(perm)*2**exponent
            tested+=1
        assert r==2**(t-p)*prod(y-x for i,y in enumerate(bs) for x in bs[:i])
    return tested

def poch(q,n):
    return prod(1-q**i for i in range(1,n+1))

def ratio(q,n,d):
    if d<0:
        return 1/ratio(q,n+d,-d)
    return prod((1-q**(n+i) for i in range(1,d+1)),start=Fraction(1))

def gaussian(q,n,j):
    return poch(q,n)/(poch(q,j)*poch(q,n-j))

def test_gauss():
    count=0
    for q in (Fraction(1,2),Fraction(5,3)):
        for n in range(12,21):
            for j in range(5,n-4):
                for x,y in product(range(-2,3),repeat=2):
                    r=ratio(q,n,x)/(ratio(q,j,y)*ratio(q,n-j,x-y))
                    assert gaussian(q,n+x,j+y)==r*gaussian(q,n,j)
                    count+=1
    return count

if __name__=="__main__":
    print("RQ forward exponent and Vandermonde checks",test_words())
    print("Gaussian ratio checks",test_gauss())
