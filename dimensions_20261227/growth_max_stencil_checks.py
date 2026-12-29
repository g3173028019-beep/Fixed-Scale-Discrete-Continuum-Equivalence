"""Finite diagnostics for GA, GB, GK and GJ. No finite truncation of an
infinite measurement realization is asserted. All checks use exact arithmetic.
"""

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import ceil, isqrt
import sympy as sp


def check_metric_selector():
    # The shape is irrational, with V=span(e1) and L(V)=span(e3,e4).
    # h=2 > dim V=1. Remove the offset column factors as in GA1.
    A = sp.Matrix([
        [2, sp.sqrt(2)/4, 0, 0],
        [sp.sqrt(2)/4, 3, sp.sqrt(3)/4, 0],
        [0, sp.sqrt(3)/4, 2, 1],
        [0, 0, 1, 2],
    ])
    assert A.is_positive_definite
    B = sp.eye(4)[:, 2:4]
    V = sp.eye(4)[:, 0]
    assert B.T*A*V == sp.zeros(2, 1)
    gram = B.T * A * B
    offsets = [sp.Matrix(v) for v in product(range(-1, 2), repeat=2)]
    G = sp.Matrix([[sp.Integer(2)**(2*(k.T * gram * m)[0]) for m in offsets] for k in offsets])
    rhs = sp.Matrix([int(k == sp.zeros(2, 1)) for k in offsets])
    solution = G.inv() * rhs
    assert G * solution == rhs and G.det() > 0
    print(f"GA1 exact irrational metric: h=2, rank V=1, residual zero on {len(offsets)} tested differences")


def check_two_slopes():
    # Prototype of the GU8 two-shift determinant with a nontrivial offset.
    # First recurrence a_p=(1+X^-2)a_(p-1)+X^3 a_(p-2).
    X, Y = sp.symbols("X Y")
    eta, xi = sp.Rational(1, 2), sp.Rational(3, 7)
    B = [1 + X**2, X**(-24), X**(-48)*(1+X**4), Y * X**(-78)]
    state = {2: sp.Matrix([[1, 0]]), 3: sp.Matrix([[0, 1]])}
    for k in (1, 0):
        Z = X*eta**(-k)
        state[k] = (1+Z**(-2))*state[k+1] + Z**3*state[k+2]
    Z = X*eta**(-2)
    state[4] = (state[2] - (1+Z**(-2))*state[3])/Z**3
    rows = []
    for i in (0, 1):
        at = {X: X*eta**(-i), Y: Y * eta**(i*i)*xi**(-i)*X**(-2*i)}
        coeff = [c.subs(at, simultaneous=True) for c in B]
        rows.append(sum((c*state[i+j] for j,c in enumerate(coeff)), sp.zeros(1, 2))/coeff[2])
    mat = sp.Matrix.vstack(*rows)
    normalized = mat.subs(Y,0).applyfunc(lambda v: sp.limit(v, X, 0))
    assert normalized == sp.eye(2)
    assert sp.factor(mat.det()) != 0
    print("GU8 offset recurrence: normalized two-by-two limit is identity, determinant nonzero")


def weight(k):
    return F(1, 2)**abs(k)


@lru_cache(None)
def base_row(k):
    if k == 0:
        return {-1:F(1,8), 0:F(3,4), 1:F(1,8)}
    sign = 1 if k > 0 else -1
    return {k-sign:F(1,4), k:F(5,8), k+sign:F(1,8)}


@lru_cache(None)
def power_row(k, r):
    if r == 0:
        return {k:F(1)}
    row = defaultdict(F)
    for l, a in base_row(k).items():
        for p, b in power_row(l, r-1).items():
            row[p] += a*b
    return dict(row)


@lru_cache(None)
def corrected_row(k, lo, hi, r):
    assert lo <= -r <= r <= hi and r >= 1
    # Infinite geometric law. Compute a row by enumerating every extra
    # cycle that touches k. No wrapping and no artificial endpoint.
    row = defaultdict(F, power_row(k, r))
    alpha = F(1, 2**24)
    for z in range(lo, hi+1):
        if abs(z) <= r:
            continue
        sign = 1 if z > 0 else -1
        for i in range(abs(z)+1):
            start = k-i*sign
            a = alpha * min(weight(start), weight(start+z))/weight(k)
            row[k+z if i == 0 else k-sign] += a
            row[k] -= a
    assert set(row) == set(range(k+lo,k+hi+1))
    assert min(row.values()) > 0 and sum(row.values()) == 1
    return dict(row)


@lru_cache(None)
def reverse_row(k, lo, hi, r):
    row = {}
    for l in range(k-hi,k-lo+1):
        row[l] = weight(l)*corrected_row(l, lo, hi, r)[k]/weight(k)
    assert min(row.values()) > 0 and sum(row.values()) == 1
    return row


def check_cycles():
    tests = 0
    max_change = F(0)
    for r in (1,2,3):
        for lo, hi in ((-r-1,r), (-r,r+3), (-r-2,r+1), (-r,r)):
            for k in range(-19,20):
                base = power_row(k,r)
                for row in [corrected_row(k, lo, hi, r), reverse_row(k, lo, hi, r)]:
                    change = sum(abs(a - base.get(l,0)) for l,a in row.items())
                    max_change = max(max_change,change)
                    tests += 1
    assert max_change < F(1, 100000)
    print(f"GB1 exact cycle marginals: {tests} infinite-line rows and reversals, max l1 change={max_change}")


def check_box(R, H, m=3):
    # One horizontal index and one vertical physical lattice coordinate.
    # This tests the unrolling identity for a small non-reversible base law,
    # not approximation to a smooth target. Test both odd and even radii.
    a, b = -(R//2), (R+1)//2
    c, d = -(H//2), (H+1)//2
    residues = [[F(v,6) for v in row] for row in ((3,2,1),(1,3,2),(2,1,3))]
    assert m==3
    def v_range(i,j):
        return -((-c+j-i)//m), (d+i-j)//m
    @lru_cache(None)
    def Q(source, adjoint):
        x, i = source
        X = reverse_row(x,a,b,1) if adjoint else corrected_row(x,a,b,1)
        return {(y,j):u*(residues[j][i] if adjoint else residues[i][j])
                for y,u in X.items() for j in range(m)}
    @lru_cache(None)
    def W(source, adjoint):
        x, height = source
        k,i = divmod(height,m)
        row = {}
        for (y,j),u in Q((x,i),adjoint).items():
            if adjoint:
                lo,hi = v_range(j,i)
                V = reverse_row(k,lo,hi,1)
            else:
                lo,hi = v_range(i,j)
                V = corrected_row(k,lo,hi,1)
            for l,v in V.items():
                row[y,m*l+j] = u*v
        sign = -1 if adjoint else 1
        assert set(row) == {(x+sign*u,height+sign*v) for u in range(a,b+1) for v in range(c,d+1)}
        assert sum(row.values()) == 1 and min(row.values())>0
        return row
    def mass(x):
        return weight(x[0])*weight(x[1]//m)
    @lru_cache(None)
    def P(source):
        x,height = source
        k,i = divmod(height,m)
        row = defaultdict(F)
        for y,u in W(source, True).items():
            assert u*mass(source) == W(y,False)[source]*mass(y)
            for z,v in W(y,False).items():
                row[z] += u*v
        assert set(row) == {(x+u,height+v) for u in range(-R,R+1) for v in range(-H,H+1)}
        assert sum(row.values()) == 1 and min(row.values())>0
        projected = defaultdict(F)
        for (z,h),u in row.items():
            projected[z,h%m]+=u
        expected = defaultdict(F)
        for y,u in Q((x,i),True).items():
            for z,v in Q(y,False).items():
                expected[z]+=u*v
        assert projected == expected
        return dict(row)
    tests = list(product(range(-1,2), range(-2*m,2*m)))
    floor = min(min(P(x).values()) for x in tests)
    for x,y in product(tests,repeat=2):
        assert mass(x)*P(x).get(y,0) == mass(y)*P(y).get(x,0)
    print(f"GB exact common box ({R},{H}): {len(tests)} full rows, degree {(2*R+1)*(2*H+1)}, compressed equality, sampled floor={floor}")


def check_extreme_path():
    stencil = ((0,0), (2,1), (-2,-1), (1,-2), (-1,2), (1,0), (-1,0))
    initial = {(0,0):1,(2,0):-2,(1,-1):3,(-2,3):4,(0,-1):-5}
    Z = ((2,1),(1,-2))
    tested = 0
    for z in Z:
        for sign in (-1,1):
            a = tuple(sign*t for t in z)
            ell = lambda v: a[0]*v[0] + a[1]*v[1]
            assert list(map(ell,stencil)).count(max(map(ell,stencil)))==1
            y = max(initial,key=ell)
            values = initial.copy()
            for m in range(1,8):
                new = Counter()
                for (i,j),v in values.items():
                    for x,u in stencil:
                        new[i+x,j+u]+=v
                values = new
                assert values[y[0]+m*a[0], y[1]+m*a[1]] == initial[y]
                tested += 1
    matrix = sp.Matrix.hstack(*[sp.Matrix(z) for z in Z])
    inverse = matrix.inv()
    H = ceil(0.5*sum(max(map(abs,z)) for z in Z))
    for x in product(range(-20,21),repeat=2):
        coeff = [round(v) for v in inverse*sp.Matrix(x)]
        assert max(map(abs,sp.Matrix(x) - matrix*sp.Matrix(coeff)))<=H
    print(f"GJ exact exposed paths={tested}, bounded residue representatives=1681 on index-five skew lattice")


def check_cosine_budgets():
    def low(a):
        return a*(a-1)//2
    def high(a,N):
        return a*(N-1)-low(a)
    def interior(a,b,N):
        return low(a) <= b <= high(a,N)
    cases = 0
    for N in list(range(15,65)) + [80,100]:
        for a in range(3,N-11):
            for b in range(low(a),high(a,N)+1):
                target = max(b,a*(N-1)-b)
                assert interior(a-1,target-(N-1),N-1)
                other = target - 2*(N-1)
                if not interior(a-2,other,N):
                    if a==4:
                        assert other==0 and N>=14
                    else:
                        assert a==3 and other<0 and N>=1+max(12,1-other)
                cases += 1
    for l in range(100,10001):
        a, N = isqrt(l)//2, isqrt(16*l-1)+21
        for u in (a,a-1):
            b = high(u,N)
            assert N>=u+12 and interior(u,b-1,N)
            assert interior(u,b+l-u*N,N) and interior(u,b+l+1-u*N,N)
    print(f"GX1/2 exact centered and reflected index checks={cases}; all large diagonal schedules 100..10000 fit")


def check_transverse_lines():
    # v=(2,1), transverse e=(1,0), endpoints multiples of (-1,2).
    # Simultaneously sample several translates of a parallel frequency line.
    T = 4
    offsets = [12*i for i in range(-4,5)]
    def pt(u,k,j):
        return (-u+k+2*j, 2*u+j)
    def coeff(a,b):
        # Three occupied lines in the v direction, one transverse line.
        return (3*a-7*b+1)*int(a-2*b in (0,1,3-5*offsets[-1])) + (b+5)*int(2*a+b==7)
    def defect(x,y):
        return 5*coeff(x,y)-coeff(x-1,y)-coeff(x+1,y)
    retained = [j for j in range(-100,101)
                if not any(2*pt(u,k,j)[0]+pt(u,k,j)[1]==7 for u in offsets for k in range(2*T+3))]
    def row(fn,k):
        return [fn(*pt(u,k,j)) for u in offsets for j in retained]
    A = [row(coeff,k) for k in range(2*T+3)]
    nz = [k for k,v in enumerate(A) if any(v)]
    assert len(nz)<=T and any(A[0])
    k = next(i for i in range(len(A)-1) if not any(A[i]) and not any(A[i+1]))
    now, nxt = A[k], A[k+1]
    for l in range(k,0,-1):
        prev = [5*a-b-c for a,b,c in zip(now,nxt,row(defect,l))]
        assert prev==A[l-1]
        nxt, now = now, prev
    assert now==A[0]
    print(f"GXC exact transverse reconstruction: arrays={len(A)}, occupied={nz}, simultaneous retained samples={len(A[0])}")


if __name__ == "__main__":
    check_metric_selector()
    check_two_slopes()
    check_cycles()
    check_box(3,11)
    check_box(4,10)
    check_extreme_path()
    check_cosine_budgets()
    check_transverse_lines()
