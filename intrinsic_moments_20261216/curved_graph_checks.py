"""A reproducible finite proof of the arithmetic statements in curved_graph.md.
Python 3.10+, standard library. Run with assertions enabled.
Group-ring convolution and exact pairs a+b sqrt(5). No matrix diagonalization.
"""
from itertools import product
from fractions import Fraction as F
from math import prod
from typing import NamedTuple

if not __debug__:
    raise RuntimeError("Run without -O")


class Q(NamedTuple):
    a: F
    b: F = F(0)

    @staticmethod
    def coerce(x):
        return x if isinstance(x, Q) else Q(F(x))

    def __add__(self, y):
        y = Q.coerce(y)
        return Q(self.a + y.a, self.b + y.b)

    __radd__ = __add__

    def __neg__(self):
        return Q(-self.a, -self.b)

    def __sub__(self, y):
        return self + (-Q.coerce(y))

    def __rsub__(self, y):
        return (-self) + y

    def __mul__(self, y):
        y = Q.coerce(y)
        return Q(self.a*y.a + 5*self.b*y.b, self.a*y.b + self.b*y.a)

    __rmul__ = __mul__

    def __truediv__(self, y):
        y = Q.coerce(y)
        t = self * Q(y.a, -y.b)
        d = y.a*y.a - 5*y.b*y.b
        return Q(F(t.a, d), F(t.b, d))

    def __pow__(self, n):
        assert n >= 0
        return prod([self]*n, start=Q(F(1)))

    def positive(self):
        a, b = self
        if b == 0:
            return a > 0
        if b > 0:
            return a >= 0 or 5*b*b > a*a
        return a > 0 and a*a > 5*b*b


def mul(g, h):
    a, b, c, d = g
    e, f, u, v = h
    return ((a*e+b*u) % 5, (a*f+b*v) % 5, (c*e+d*u) % 5, (c*f+d*v) % 5)


def inv(g):
    a, b, c, d = g
    return (d, -b % 5, -c % 5, a)


def matrix_certificate():
    identity = (1, 0, 0, 1)
    G = [g for g in product(range(5), repeat=4) if (g[0]*g[3]-g[1]*g[2]) % 5 == 1]
    S = {mul(mul(h, (4, 1, 0, 4)), inv(h)) for h in G}
    assert len(G) == 120 and len(S) == 12 and {inv(h) for h in S} == S
    nb = {g: [mul(g, s) for s in S] for g in G}
    root = Q(F(0), F(1))
    ev = [Q.coerce(x) for x in
          (12, 3+3*root, 2+2*root, 3, 0, -2, -3, 3-3*root, 2-2*root)]
    multiplicities = (1, 4, 9, 16, 25, 36, 16, 4, 9)
    delta = {g: Q.coerce(int(g == identity)) for g in G}

    def step(row, k):
        return {g: sum(row[h] for h in nb[g])-k*row[g] for g in G}

    row = delta
    for k in ev:
        row = step(row, k)
    assert all(r == Q.coerce(0) for r in row.values())
    projectors = []
    for i, k in enumerate(ev):
        row = delta
        den = Q.coerce(1)
        for t in ev:
            if t != k:
                row = step(row, t)
                den = den*(k-t)
        normalized = {g: x/den for g, x in row.items()}
        assert 120*normalized[identity] == Q.coerce(multiplicities[i])
        projectors.append(normalized)
    C = {g: 30*x for g, x in projectors[1].items()}
    assert C[identity] == Q.coerce(1)
    xnear = (1+root)/4
    assert {g for g in G if C[g] == xnear} == S
    assert all((xnear - C[g]).positive() for g in G if g != identity and g not in S)
    print("Nearest points: exactly the 12 graph neighbors. Inner product (1+sqrt(5))/4.")
    for g in G:
        assert 120*projectors[2][g] == 3*(4*C[g]**2-1)
    for n in range(1, 9):
        expected = F(0) if n % 2 else F(prod(range(1, n, 2)), prod(range(4, 4+n, 2)))
        assert sum(x**n for x in C.values())/120 == Q(expected)
    print("SL2(F5): 120 matrices, 12 symmetric steps, annihilating polynomial verified.")
    print("Projector ranks:", multiplicities)
    print("Degree-two projector identity verified. Tensor moments 1 through 8 agree.")


def calibration_certificate():
    s = Q(F(0), F(1))
    x, y, v = (1+s)/4, (1+s)/6, (s-1)/4
    pl, ph, ql, qh = (F(n, 1000) for n in (616, 617, 348, 349))
    lazy = lambda p, z: 1 - Q.coerce(p)*(1-z)
    f = lambda p: lazy(p, y)**3 - lazy(p, x)**8
    g = lambda q: lazy(q, v) - lazy(q, x)**4
    assert f(pl).positive() and (-f(ph)).positive()
    assert g(ql).positive() and (-g(qh)).positive()
    # Monotonicity is not needed: strict sign brackets and definition by smallest root.
    for u, r, z, lo, hi in [
            (pl, ph, x, 882, 883), (pl, ph, y, 715, 717),
            (ql, qh, x, 933, 934), (ql, qh, v, 758, 760)]:
        assert (lazy(r, z)-F(lo, 1000)).positive()
        assert (F(hi, 1000)-lazy(u, z)).positive()
    assert (F(54, 100)-lazy(pl, F(1, 4))).positive()
    assert (F(55, 100)-lazy(ql, -v)).positive()
    assert lazy(ph, F(-1, 4)).positive() and lazy(qh, -1).positive()
    assert F(882, 1000)**5 < F(7, 10) and F(883, 1000)**5 < F(7, 10)
    assert F(934, 1000)**9 < F(7, 10)
    cutoff = F(7, 10)
    for j, t in product(range(3), repeat=2):
        low = [1000, 882, 715][j]*[1000, 933, 758][t]
        high = [1000, 883, 717][j]*[1000, 934, 760][t]
        if j+t <= 2:
            assert F(low, 10**6) > cutoff
        else:
            assert F(high, 10**6) < cutoff
    print("Both holding-parameter root brackets and all cutoff inequalities verified exactly.")
    print("Retained dimension:", sum((1,4,9)[j]*(1,2,2)[t]
          for j,t in product(range(3),repeat=2) if j+t <= 2))


if __name__ == "__main__":
    matrix_certificate()
    calibration_certificate()
