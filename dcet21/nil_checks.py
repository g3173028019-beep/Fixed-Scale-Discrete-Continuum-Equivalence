"""Finite rational checks of NI, NQ and NT.

This is a diagnostic on small matrices. It does not certify the asymptotic
estimates or construct a discrete realization of the whole smooth source.
"""
from fractions import Fraction as F
from itertools import combinations, product


def trans(a):
    return [list(row) for row in zip(*a)]


def mul(a, b):
    assert len(a[0]) == len(b)
    return [[sum(v*w for v, w in zip(row, col)) for col in trans(b)] for row in a]


def col(v):
    return [[i] for i in v]


def act(a, v):
    return [r[0] for r in mul(a, col(v))]


def inner(v, w):
    return sum(a*b for a, b in zip(v, w))


def scale(t, a):
    return [[t*x for x in row] for row in a]


def add(a, b):
    return [[x+y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def outer(v, w):
    return [[x*y for y in w] for x in v]


def identity(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def orthogonal(v):
    x, y = v
    return [-y, x]


def transport(s, t, strength):
    # Send s to t, adjoint sends t to s. The complementary channel may grow.
    return add(outer(t, s), scale(strength, outer(orthogonal(t), orthogonal(s))))


types = [(0, 0), (0, 1), (1, 0), (1, 1)]
sigmas = [[F(3, 5), F(4, 5)], [F(5, 13), F(12, 13)],
          [F(8, 17), F(15, 17)], [F(20, 29), F(21, 29)]]
assert all(inner(s, s) == 1 for s in sigmas)
R = {}
for i, j in combinations(range(4), 2):
    if sum(abs(a-b) for a, b in zip(types[i], types[j])) == 1:
        R[j, i] = transport(sigmas[i], sigmas[j], F(i+j+6, 2))
        R[i, j] = trans(R[j, i])
for (j, i), a in R.items():
    assert act(a, sigmas[i]) == sigmas[j]
    assert min(min(row) for row in a) < 0
# Distinct lifts round the unit square disagree as operators but agree on
# the one distinguished vector. The construction needs only this agreement.
ab = mul(R[0, 1], R[1, 3])
ba = mul(R[0, 2], R[2, 3])
assert ab != ba and act(ab, sigmas[3]) == act(ba, sigmas[3]) == sigmas[0]


def V(w, H):
    return [[w[j]*H[j][a][b] for j in range(4) for b in range(2)] for a in range(2)]


def amplitude(w):
    return [w[j]*sigmas[j][a] for j in range(4) for a in range(2)]


profiles = [F(1, 2)]*4, [F(3, 5), F(4, 5), F(0), F(0)], \
    [F(9, 25), F(12, 25), F(12, 25), F(16, 25)]
assert all(inner(w, w) == 1 for w in profiles)
tested = 0
for path in (ab, ba):
    H = [identity(2), R[0, 1], R[0, 2], path]
    for w in profiles:
        op = V(w, H)
        a = amplitude(w)
        assert act(trans(op), sigmas[0]) == a
        channel = mul(trans(op), op)
        assert act(channel, a) == a
        for v in profiles:
            assert act(channel, amplitude(v)) == [inner(w, v)*x for x in a]
            tested += 1
print("NI signed edges", len(R), "two unequal chamber paths and", tested,
      "profile transfers exact")


# A transport for which positive flow of the same support is impossible.
left = [F(4, 5), F(3, 5)]
right = [F(3, 5), F(4, 5)]
flow = [[F(16, 25), F(-7, 25)], [F(0), F(16, 25)]]
capacity = [[abs(x) for x in row] for row in flow]
assert [sum(row) for row in flow] == [x*x for x in right]
assert [sum(c) for c in trans(flow)] == [x*x for x in left]
assert left[0]**2 > right[0]**2  # first left vertex reaches only first right
def check_cut(cap):
    count = 0
    for E in product((0, 1), repeat=2):
        for U in product((0, 1), repeat=2):
            diff = sum(e*x*x for e,x in zip(E,left))-sum(u*y*y for u,y in zip(U,right))
            cross = sum(cap[j][i] for i in range(2) for j in range(2) if E[i]!=U[j])
            count += abs(diff) > cross
    return count
assert check_cut(capacity) == 0
deficient = [row[:] for row in capacity]
deficient[0][1] -= F(1, 25)
assert check_cut(deficient) > 0
print("NT positive flow impossible on this support, signed cuts pass 16/16,",
      "lower one capacity and", check_cut(deficient), "cuts fail")

# Cosine quotient of the rank-two rational quadratic lattice. Project a
# character onto its simultaneous sign-reversal orbit. Use single-letter
# diagonal filtering in both directions on a patch of a deep chamber.
S = [(1, 0), (-1, 0), (0, 1), (0, -1)]
def plus(p, q):
    return tuple(a+b for a,b in zip(p,q))
def neg(p):
    return tuple(-a for a in p)
def heat(p):
    x, y = p
    return F(1, 2**(x*x+y*y))
def evaluate_at(v, target, others):
    b = heat(v)
    t = heat(target)
    val = b/t
    for z in others:
        assert t != heat(z)
        val *= (b-heat(z))/(t-heat(z))
    return val
def filtered(p, e):
    q = plus(p, e)
    v0 = {p:F(1, 2), neg(p):F(1, 2)}
    data = {}
    for start, weight in v0.items():
        for s in S:
            z = plus(start,s)
            competitors = [plus(p, a) for a in S if a!=e]
            data[z] = data.get(z,F(0))+weight*evaluate_at(z,q,competitors)
    assert {k:v for k,v in data.items() if v} == {q:F(1, 2), neg(q):F(1, 2)}
tested = 0
for p in product(range(9, 16), range(2, 6)):
    for e in S:
        filtered(p,e)
        filtered(plus(p,e),neg(e))
        tested += 2
print("NQ real orbit filters and reverse filters", tested, "exact")



# NY. Check each coordinate trajectory through all local and transit
# clocks, including the angular reflection and both sides of each portal.
# Testing coordinates independently avoids exponentially many cube points.
def merge(l, s, j, kind, offset):
    if j == 0:
        return l
    if j >= 2*s-2:
        q = j-(2*s-2)
        if kind == 'a':
            return 2*s+2*q
        return 2*s-2*q+offset
    t = 1 << (((j+2)//2).bit_length()-1)
    q = j-(2*t-2)
    u = min(s-1, l//4)
    center = lambda n: 4*n*(u//n)+2*n
    move = min(q,t) if kind!='b' else max(0,q-t)
    w = center(t)+2*move*(1 if center(2*t)>center(t) else -1)
    return min(w+offset,8*s-w-offset)


maxdiff = 0
max_t = 0
maxoffset = 0
for s in [1,2,4,8,16,32,64]:
    phases = {}
    for j in range(0,3*s-1):
        lvals = range(4*s+1)
        base_slots = {kind:{merge(l,s,j,kind,0) for l in lvals} for kind in 'ab'}
        if 0 < j < 2*s-2:
            for aa, bb in product(base_slots['a'],base_slots['b']):
                phases.setdefault((aa,bb),set()).add(j)
        for kind in ('a','b','z'):
            for l in lvals:
                val = merge(l,s,j,kind,0)
                assert 0 <= val <= 4*s
                if j:
                    old = merge(l,s,j-1,kind,0)
                    maxdiff = max(maxdiff,abs(val-old))
                    assert abs(val-old) <= 4
            if kind=='z':
                if j:
                    pcount={}
                    for val in base_slots['a'] if j<2*s-2 else [2*s-2*(j-(2*s-2))]:
                        for u in range(j+1):
                            x = min(val+u,8*s-val-u)
                            assert 0<=x<=4*s
                            pcount.setdefault(x,set()).add(u)
                    maxoffset = max(maxoffset,max(map(len,pcount.values())))
                    assert maxoffset <= 4
            if j==3*s-2:
                assert all(merge(l,s,j,kind,0)==(4*s if kind=='a' else 0) for l in lvals)
    max_t = max([max_t]+[len(v) for v in phases.values()])
    assert max_t <= 2
    if s>=2:
        j0,j1 = 3*s//2-1,3*s-2
        path = [4*s*(j-j0)//(j1-j0) for j in range(j0,j1+1)]
        assert path[0]==0 and path[-1]==4*s and all(0<y-x<=4 for x,y in zip(path,path[1:]))
print('NY all dyadic scales through 64, max base jump, local clocks, offsets',
      maxdiff,max_t,maxoffset)
