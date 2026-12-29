"""Exact checks of representative finite claims in torus.md, simplex.md and G3.
Run using Python with SymPy and assertions enabled.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product, permutations
from math import comb, prod
from fractions import Fraction as F
from functools import lru_cache
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form

if not __debug__:
    raise RuntimeError("Run without -O")


def add(x, y):
    return tuple(i+j for i,j in zip(x,y))


def quot(k):
    return tuple(x-k[-1] for x in k[:-1])


def labels(d, s):
    return [k for k in product((-1,0,1), repeat=d) if sum(abs(t) for t in k) <= s]


def checks(A, modulus, rank, parity):
    # Form every pair sum. Checking injectivity on this set compares every polarized coefficient.
    P = {add(k,l) for k,l in combinations_with_replacement(A, 2)}
    assert len({tuple(x % modulus for x in k) for k in P}) == len(P)
    assert len({tuple(x % 2 for x in k) for k in A}) == parity
    zero = (0,)*len(A[0])
    A = [zero]+sorted(set(A)-{zero})
    # Exact row elimination over Q, enough for the free rank.
    pivots, reps = {}, {}
    for i,j in combinations_with_replacement(range(len(A)), 2):
        z = add(A[i],A[j])
        if z not in reps:
            reps[z] = i,j
            continue
        a,b = reps[z]
        v = Counter([i,j])
        v.subtract([a,b])
        w = {t:F(c) for t,c in v.items() if t and c}
        while w:
            key = max(w)
            s = w[key]
            if key not in pivots:
                pivots[key] = {i:c/s for i,c in w.items()}
                break
            for t,c in pivots[key].items():
                w[t] = w.get(t,0)-s*c
                if not w[t]:
                    del w[t]
    assert len(A)-1-len(pivots) == rank
    print(f"{len(A)} labels, {len(P)} pair sums, rank {rank}, {parity} parity classes, modulus {modulus}.")


def square():
    A = labels(4, 4)
    checks(A,5,4,16)
    checks(labels(4,2),5,4,11)
    checks(labels(4,3),7,4,15)
    P = {add(k,l) for k,l in product(A, repeat=2)}
    encode = lambda k: sum(v*5**j for j,v in enumerate(k))
    assert len({encode(p) % 625 for p in P}) == len(P) == 625
    assert encode((5,-1,0,0)) == encode((0,0,0,0))
    # Exact eigenvalue comparison for an M=5 cycle product.
    # The positive contributions in units of lambda are 1 and (3+sqrt(5))/2 > 2.
    spectrum = Counter()
    for k in product(range(5),repeat=4):
        if not any(t in (2,3) for t in k):
            spectrum[sum(i != 0 for i in k)] += 1
    assert [spectrum[j] for j in range(3)] == [1,8,24]
    # M=7, 4 cos²(pi/7)>3 since pi/7<pi/6.
    # Verify the transverse curvature trace and determinant of T7 at t=0.
    e=sp.symbols("e")
    A=sp.Matrix([[1,e,0],[e,1,0],[0,0,1]])
    B=sp.Matrix([[0,0,e],[0,0,0],[e,0,0]])
    assert A.det()==1-e**2
    assert sp.simplify(sp.trace((B*A.inv())**2)-2*e**2/(1-e**2))==0
    print("Square: exact cyclic encoding, spectrum counts and transverse trace verified.")


def simplex():
    first = labels(5,1)
    assert len({quot(add(k,l)) for k,l in product(first,repeat=2)}) == len(set(add(k,l) for k,l in product(first,repeat=2)))
    # Opposite labels share a parity class, so the first band has 1+5 classes.
    checks([quot(k) for k in first],5,5,6)
    triple = {add(add(x,y),z) for x,y,z in combinations_with_replacement(first, 3)}
    qtriple = {quot(k) for k in triple}
    assert len(qtriple) < len(triple)
    assert len({tuple(x%7 for x in k) for k in qtriple}) == len(qtriple)
    bits = list(product(range(2),repeat=3))[1:]
    assert all(any(sum(row[j] for row in S)%2 for j in range(3)) for S in combinations(bits,5))
    P = sp.eye(5)-sp.ones(5)/5
    z = sp.eye(5)
    a, b = z[:,0]-z[:,1],z[:,2]-z[:,3]
    D = a*b.T+b*a.T
    t = sp.symbols('t')
    assert D*sp.ones(5,1) == sp.zeros(5,1) and D.diagonal() == sp.zeros(1,5)
    assert sp.factor((P+t*D)[:4,:4].det()/P[:4,:4].det()-(1-4*t**2)) == 0
    print("S4: sixth-norm collision, 21 binary subsets and metric determinant ratio verified.")
    B = {quot(k) for k in product((0,1), repeat=5)}
    checks(list(B),5,4,16)
    assert len(B) == 31
    # For M=5, the two possible nonzero squared sine ratios are 1 and (3+sqrt(5))/2.
    counts = Counter()
    low = set()
    for u in product(range(5),repeat=4):
        k=u+(0,)
        ds=[min((x-y)%5,(y-x)%5) for x,y in combinations(k,2)]
        n,m=ds.count(1),ds.count(2)
        counts[n,m] += 1
        if m:
            # n + m * (3+sqrt(5))/2 >= 6 + (3+sqrt(5))/2
            assert F(n)+(m-1)*F(5,2)>=6
        else:
            assert n in (0,4,6)
            low.add(u)
    assert low == {tuple(t%5 for t in k) for k in B}
    assert [counts[x] for x in [(0,0),(4,0),(6,0),(6,1)]] == [1,10,20,20]
    costs = Counter(sum((x-y)**2 for x,y in combinations(k,2))
                    for k in product(range(3),repeat=5) if min(k)==0)
    assert [(cost,costs[cost]) for cost in sorted(costs)[:4]] == [(0,1),(4,10),(6,20),(10,20)]
    print("Simplex: all 625 characters, 31 retained, exact next shell and first-band ambiguity verified.")


def torsion():
    A = [0,1,2,4,8,16]
    assert len({(x-y)%31 for x,y in permutations(A[1:],2)}) == 20
    for d in range(2,len(A)+1):
        for S in combinations(A,d):
            C=Counter((x-y)%31 for x,y in permutations(S,2))
            assert min(C.values()) == 1
    R = []
    for a,b,c,d in product(range(6),repeat=4):
        if (A[a]+A[b]-A[c]-A[d])%31 == 0:
            R.append([(a==i)+(b==i)-(c==i)-(d==i) for i in range(1,6)])
    D = smith_normal_form(sp.Matrix(R),domain=sp.ZZ)
    assert [abs(D[i,i]) for i in range(5)] == [1,1,1,1,31]
    print("Torsion: 57 nonsingleton supports and Smith invariants 1,1,1,1,31 verified.")


@lru_cache(None)
def one(m,j):
    if j%2:
        return F(0)
    return F(prod(range(1,j,2)),prod(range(m,m+j,2)))


def sphere_product():
    # Exact Gaussian quadrature by reduction modulo the monic node polynomial.
    # No radicals or approximate weights are needed.
    x = sp.symbols('x')
    P = {}
    for m in [3,4,5]:
        M = sp.Matrix(5,5,lambda i,j:sp.Rational(one(m,i+j)))
        rhs = sp.Matrix([-sp.Rational(one(m,i+5)) for i in range(5)])
        P[m]=sp.Poly(x**5 + sum(c*x**i for i,c in enumerate(M.inv()*rhs)),x,domain=sp.QQ)
        assert sp.polys.polytools.count_roots(P[m], -1,1)==5

    @lru_cache(None)
    def step(m,j,k):
        rem = sp.Poly(x**j*(1-x*x)**k,x,domain=sp.QQ).rem(P[m])
        return sum(F(rem.nth(i))*one(m,i) for i in range(5))

    @lru_cache(None)
    def evaluate(E):
        m=len(E)
        if m==2:
            # Constant term of cos^i sin^j is exactly the nine-cycle average up to degree 8.
            i,j=E
            if j%2 or (i+j)%2:
                return F(0)
            return F(sum(comb(i,k)*comb(j,l)*(-1)**(l+j//2) for k in range(i+1)
                         for l in range(j+1) if 2*(k+l)==i+j),2**(i+j))
        rem=sum(E[1:])
        if rem%2:
            return F(0)
        return step(m,E[0],rem//2)*evaluate(E[1:])

    n=0
    for j in range(9):
        for ind in combinations_with_replacement(range(5),j):
            E=tuple(ind.count(i) for i in range(5))
            target=F(0) if any(e%2 for e in E) else F(prod(prod(range(1,e,2)) for e in E),prod(range(5,5+j,2)))
            assert evaluate(E)==target
            n+=1
    assert n == 1287
    print("G3: 1287 ambient monomials through degree 8 verified for the 1125-site rule.")


if __name__ == "__main__":
    square()
    simplex()
    torsion()
    sphere_product()
