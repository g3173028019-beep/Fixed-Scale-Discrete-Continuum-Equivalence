"""Exact finite diagnostics for moving flat filters and Jacobi schedule filters."""
from fractions import Fraction as F
from itertools import product
from math import prod
from collections import defaultdict


def flat():
    # Signed units, dihedral square group, and an off-center endpoint.
    group = [(a, b, swap) for a, b, swap in product((-1,1),(-1,1),(0,1))]
    def act(g, p):
        a, b, swap = g
        x, y = p[::-1] if swap else p
        return a*x, b*y
    def dot(x,y):
        return x[0]*y[0]+x[1]*y[1]
    def mon(x,w):
        return F(2)**(-2*dot(x,w))
    def add(x,y):
        return (x[0]+y[0], x[1]+y[1])
    units = [(1,0),(0,1)]
    identity = (1,1,0)
    count = 0
    for u in product(range(-4,5), repeat=2):
        coeff = {(0,0): F(1)}
        for g in group:
            if g == identity:
                continue
            s = next(w for w in units if act(g,w) != w)
            new = defaultdict(F)
            for j, d in coeff.items():
                new[add(j,s)] += d
                new[j] -= mon(u,act(g,s)) * d
            coeff = new
        for v in [(3,1),(-2,1)]:
            for g in group:
                # In the polynomial's output evaluation g acts inversely.
                shifted = add(u, act(g,(-v[0],-v[1])))
                result = sum(c * mon(v,j) * mon(shifted,act(g,j))
                             for j,c in coeff.items())
                if g != identity:
                    assert result == 0
                if g == identity and abs(u[0]) != abs(u[1]) and 0 not in u:
                    assert result != 0
                count += 1
    print("CTF orbit separation:", count, "tests")
    letters = (-2,-1,1,2)
    def heat(p):
        return F(2)**(-p*p)
    def value(p):
        return F(3*p+7, 1+p*p)
    for q,s in product(range(-8,9), letters):
        d = [F(1)]
        for a in letters:
            if a == s:
                continue
            h = heat(q-a)
            d = [x-h*y for x,y in zip([0]+d, d+[0])]
        lhs = sum(d[i] * sum(abs(a)*heat(q-a)**(i+1)*value(q-a)
                              for a in letters) for i in range(len(d)))
        rhs = abs(s) * heat(q-s)*value(q-s)*prod(
                   heat(q-s)-heat(q-a) for a in letters if a != s)
        assert lhs == rhs
    print("CTF3 initial displacement: 68 exact identities")


def shell():
    count = kept = 0
    for k, b in product((1,2),(-1,0,3)):
        template = (1,)*k+(-1,)*(2*k)+(1,)*k
        m = 2*k+3
        def q(x):
            return 2*x*x + b*x
        base = [6+13*i+k*(i//k) for i in range(4*k)]
        assert sum(t*j for t,j in zip(base,template)) == 0
        for path in product((-1,0,1), repeat=4*k):
            steps = [0]*(4*k)
            h = m
            for i in reversed(range(len(path))):
                steps[i] = q(h+path[i])-q(h)
                h += path[i]
            passes = all(steps) and all(
                 (steps[i]+steps[i+1] != 0) if template[i] == template[i+1]
                 else (steps[i]-steps[i+1] != 4)
                 for i in range(4*k-1))
            assert passes == (path == template or path == tuple(-t for t in template))
            if passes:
                kept += 1
                assert h == m
                constant = [e - s*(4*m+b) for e,s in zip(steps,path)]
                for j in range(0,4*k,2*k):
                    assert path[j:j+k] == tuple(-s for s in reversed(path[j+k:j+2*k]))
                if path[0] < 0:
                    prev = constant
                else:
                    assert constant == prev
            count += 1
    print("CTJ paths:",count,"tested,",kept,"retained")


if __name__ == "__main__":
    flat()
    shell()
