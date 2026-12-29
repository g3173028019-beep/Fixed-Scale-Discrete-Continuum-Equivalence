"""Exact checks of the spectral endpoint and finite signed concentrations.

Interpreted parameters: p=5/2, u=p log r, floor ell = h−2 a0 sqrt(rho).
We choose r an integer square, and use rational weights throughout.
"""
import sympy as sp
from itertools import product
from collections import defaultdict

def check_constants():
    z = sp.symbols('z', positive=True)
    c = sp.Rational(3,5)
    C = lambda n: (z**n+z**(-n))/2
    S = lambda n: (z**n-z**(-n))/2
    B = c*S(3)/S(5)
    A = (1+C(3)-B*(1+C(5)))/2
    cap = 2/(1+C(5))
    b = (1+C(3))/(1+C(5))
    assert sp.cancel(A*cap+B-b)==0
    for w in (2,3,4,6,8):
        val = sp.Integer(w)
        M = sp.Matrix([[1,1,1],[1,C(3),C(5)],[0,3*S(3),5*S(5)]]).subs(z,val)
        assert M.det() != 0
        coeff = M.inv()*sp.Matrix([1,C(1),S(1)]).subs(z,val)
        assert M*coeff == sp.Matrix([1,C(1),S(1)]).subs(z,val)
        for r in (val**2, 1/val**2):
            assert sp.Matrix([[1,1,1],[1,r,r**sp.Rational(5,2)],
                              [1,1/r,r**sp.Rational(-5,2)]]).det() != 0

def model(z, level, fraction):
    r = sp.Integer(z)**2
    rho = r**-5
    # Choose a holding probability from zero through the PSD case.
    hmax = 2*sp.sqrt(rho)/(1+sp.sqrt(rho))**2
    h = fraction*hmax
    a0 = (1-h)/(1+rho)
    ae = a0*(1-rho*r)
    L = lambda s: h + a0*(r**(-s)+rho*r**s)
    cap = L(sp.Rational(5,2))
    floor = h-2*a0*sp.sqrt(rho)
    assert 0 <= h < 1 and -1 <= floor <= 0 and cap < L(2) == L(3) < L(1) < 1
    states = [(v,k) for v in (2,-1) for k in range(level+1)]
    law = {2: sp.Rational(1,3), -1: sp.Rational(2,3)}
    w = {(v,k):law[v]*rho**k*(a0/ae if k==level else 1) for v,k in states}
    g = {(v,k):v*r**k for v,k in states}
    P = defaultdict(dict)
    for v,k in states:
        if k == 0:
            P[v,k][v,1] = a0*rho
            for u in law:
                P[v,k][u,0]=(h+a0/r)*int(v==u)+a0*(1-1/r)*law[u]
        elif k < level:
            P[v,k][v,k-1],P[v,k][v,k],P[v,k][v,k+1] = a0,h,a0*rho
        else:
            P[v,k][v,k-1],P[v,k][v,k] = ae,1-ae
    def action(V):
        return {x:sum(b*V[y] for y,b in P[x].items()) for x in states}
    assert action(g)=={x:L(1)*v for x,v in g.items()}
    for x in states:
        assert sum(P[x].values())==1 and min(P[x].values())>=0
        for y,b in P[x].items():
            assert w[x]*b == w[y]*P[y][x]
    powers = [{x:v*v for x,v in g.items()}]
    for j in range(4):
        powers.append(action(powers[-1]))
    diff = []
    for i,j in product(range(1,5),repeat=2):
        for x in states:
            if max(i,j) <= x[1] <= level-max(i,j):
                assert powers[i][x]*powers[j][x] == L(2)**(i+j)*g[x]**4
        diff.append(sum(w[x]*g[x]*(powers[i][x]*powers[j][x]-L(2)**(i+j)*g[x]**4) for x in states))
    return diff, sum(w[x]*g[x]**5 for x in states)

if __name__ == '__main__':
    check_constants()
    count=0
    for z,frac in product((2,3,5),(sp.Integer(0),sp.Rational(1,3),sp.Integer(1))):
        rows=[model(z,k,frac) for k in (10,14,22)]
        assert rows[0][0]==rows[1][0]==rows[2][0]
        assert rows[2][1]-rows[0][1] == 120
        count += len(rows)*16
    print("PS cosine identity and nondegenerate interpolation systems verified.")
    print(count, "signed array entries checked exactly in 27 finite birth-death models.")
    print("Unnormalized endpoint remainders independent of length. Signed slopes equal 10.")
