"""Finite exact checks for CG, CS, CS-P and CE. No truncation of a Markov model."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb

import sympy as sp


def shadows():
    tested = 0
    for r, width in [(1, 5), (2, 3), (3, 2), (4, 2)]:
        points = list(product(range(width), repeat=r))
        marks = {p: i for i, p in enumerate(product(range(width+1), repeat=r))}
        moves = []
        for p in points:
            one = 1 << marks[p]
            for j in range(r):
                t = list(p)
                t[j] += 1
                one |= 1 << marks[tuple(t)]
            moves.append(one)
        for size in range(1, len(points)+1):
            # Integral thresholds in (2). No floating-point inversion is used.
            k = 0
            while comb(k + 1 + r, r) <= size:
                k += 1
            for indices in combinations(range(len(points)), size):
                expanded = 0
                for i in indices:
                    expanded |= moves[i]
                assert expanded.bit_count() >= comb(k + r + 1, r)
                tested += 1
        for k in range(5):
            simplex = {p for p in product(range(k+1), repeat=r) if sum(p) <= k}
            output = set(simplex)
            for p in simplex:
                for j in range(r):
                    q = list(p)
                    q[j] += 1
                    output.add(tuple(q))
            assert len(simplex) == comb(k+r, r)
            assert len(output) == comb(k+r+1, r)
    print("CG:", tested, "finite shadows and 20 equality cases")


def jacobi_loop():
    t = sp.symbols("t")
    # (D,f), f=0 for a sphere, otherwise 1,2,4 for projective factors.
    factors = [(2,0), (4,0), (2,1), (3,1), (4,1), (2,2), (4,2), (6,2), (4,4), (8,4)]
    tested = 0
    for D, f in factors:
        alpha, beta = F(D,2)-1, F(f or D,2)-1
        c, delta = alpha+beta+1, alpha-beta
        J = [sp.jacobi(i, alpha, beta, t) for i in range(8)]
        J = [u/u.subs(t, 1) for u in J]
        for m in range(7):
            s = 2*m+c
            up = (s+c)*(s+delta+1)/(2*s*(s+1))
            low = (s-c)*(s-delta-1)/(2*s*(s-1)) if m else F(0)
            mid = 1-up-low
            assert sp.expand(t*J[m]-up*J[m+1]-mid*J[m]-low*J[m-1]) == 0
            # exp(h)=4 makes all scalars rational, including half-integral s.
            z, A = F(2)**int(2*s), F(4)
            def heat(j):
                return F(2)**(-int(2*j*(j+c)))
            mu = [low*z**q+up*z**(-q)+mid*A**q for q in range(5)]
            for q in range(1, 5):
                value = low*heat(m-1)**q + mid*heat(m)**q + up*heat(m+1)**q
                assert value / heat(m)**q == mu[q] / A**q
            d = [mu[q+1]-A*mu[q] for q in range(4)]
            S = ((d[2]+d[0])*d[1]+(d[3]+d[1])*d[2])/(d[1]**2+d[2]**2)
            assert S == z+1/z
            if delta*(c-1):
                w = (mu[2]-S*mu[1]+1)/(A**2-S*A+1)
                assert w == mid
                s2 = 1-delta*(c-1)/w
                Q = ((c+delta)*s2-c*(delta+1))/(s2-1)
                mixed = s2*((1-w)*S+2*w*A-2*mu[1])/Q
            else:
                s2 = (c+delta)**2*(S**2-4)/(S-2*mu[1])**2
                mixed = s2*(S-2*mu[1])/(c+delta)
            assert s2 == s**2 and mixed == s*(z-1/z)
            tested += 1
    print("CS:", tested, "Jacobi recurrences and rational two-insertion reconstructions")


def evaluation_matrices():
    """A nonzero modular minor is an exact lower rank bound over Q."""
    prime = 1_000_000_007
    counts = []
    for k in range(1, 4):
        J = 2*k
        degrees = [i*(5*k+1)+offset for i in range(k) for offset in range(4*k+1)]
        for twice_c in [1, 2, 4, 6]:
            rows = []
            for m in degrees:
                s = (4*m+twice_c)*pow(2,-1,prime) % prime
                z = pow(2,4*m+twice_c,prime)
                row = [pow(s,2*a,prime) for a in range(J+1)]
                for j in range(1,J+1):
                    x, y = pow(z,j,prime), pow(z,-j,prime)
                    row.extend(pow(s,a,prime)*(x+(-1)**a*y) % prime for a in range(2*J+1))
                rows.append(row)
            rank = 0
            for col in range(len(rows[0])):
                pivot = next((i for i in range(rank,len(rows)) if rows[i][col]), None)
                if pivot is None:
                    continue
                rows[rank], rows[pivot] = rows[pivot], rows[rank]
                inv = pow(rows[rank][col],-1,prime)
                for i in range(rank+1,len(rows)):
                    scale = rows[i][col]*inv % prime
                    rows[i] = [(a-scale*b)%prime for a,b in zip(rows[i],rows[rank])]
                rank += 1
                if rank == len(rows):
                    break
            assert rank == len(degrees)
            counts.append(rank)
    print("CS: full interpolation row ranks over Q", counts)


def projective_lift():
    tested = 0
    def count(n, i, j):
        return comb(i+n-1,n-1)*comb(j+n-1,n-1) if min(i,j) >= 0 else 0
    def dim(n, i, j):
        return count(n,i,j)-count(n,i-1,j-1)
    for n in range(1, 6):
        for p, r in product(range(7), repeat=2):
            assert sum(dim(n,i,j) for i in range(p+1) for j in range(r+1)) == dim(n+1,p,r)
            tested += 1
    z, zb, x, xb, y, yb = sp.symbols("z zb x xb y yb")
    for p, r, a, b in product(range(3), repeat=4):
        # n=2, h=x^p conjugate(y)^r is bihomogeneous harmonic.
        coe = sp.Integer(1)
        u = 0
        for i in range(min(a,b)+1):
            u += coe*x**p*yb**r*(x*xb+y*yb)**i*z**(a-i)*zb**(b-i)
            coe *= -sp.Rational((a-i)*(b-i), (i+1)*(p+r+2+i))
        assert sp.expand(sp.diff(u,z,zb)+sp.diff(u,x,xb)+sp.diff(u,y,yb)) == 0
    print("CS-P:", tested, "dimension identities and 81 bihomogeneous harmonic extensions")


def rank_returns():
    checked = 0
    for b in range(2, 8):
        unit = sp.eye(b)[:,0]
        def sym(u, v):
            return sp.Matrix([u[i]*v[j]+u[j]*v[i] for i in range(b) for j in range(i,b)])
        base = sp.eye(b)
        all_linear = sp.Matrix.hstack(*(sym(unit,base[:,i]) for i in range(b)))
        vectors = [sp.Matrix([(i+1)**j for j in range(b)]) for i in range(b-1)]
        for contains in (False, True):
            for r in range(1, b+int(contains)):
                W = [unit] + vectors[:r-1] if contains else vectors[:r]
                products = sp.Matrix.hstack(*(sym(base[:,i],w) for i in range(b) for w in W))
                rank = products.rank()
                overlap = rank + b - products.row_join(all_linear).rank()
                assert rank == b*r-comb(r,2)
                assert overlap == (b if contains else r)
                checked += 1
    print("CE:", checked, "symmetric-product kernel and return-to-band ranks")


if __name__ == "__main__":
    shadows()
    jacobi_loop()
    evaluation_matrices()
    projective_lift()
    rank_returns()
