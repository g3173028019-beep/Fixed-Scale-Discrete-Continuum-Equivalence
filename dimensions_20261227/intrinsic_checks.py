"""Finite exact checks for the operator and scalar-interval notes."""
from fractions import Fraction as Q
from itertools import product
from math import gcd
import sympy as s


def mark_averages():
    m, a = s.symbols("m a", positive=True)
    for first in (True, False):
        for x, y, z in product(range(2 if first else 3), repeat=3):
            if z not in (0, 1):
                continue
            # z=0 tests ordinary covariance, z=1 tests the marked multiplier.
            value = 0
            for ysign in (0, 1, -1):
                weight = 1 - m**-2 if ysign == 0 else 1/(2*m**2)
                Y = ysign * m
                for xi, eta in product((-1, 1), repeat=2):
                    if first:
                        labels = (Y, a*(Y**2 - 1)/(m**2-1) + s.sqrt(1-a**2/(m**2-1))*xi)
                        pair = {0, 1}
                    else:
                        labels = (Y, m*abs(ysign)*xi,
                                  m*abs(ysign)*(a/m*ysign*xi + s.sqrt(1-a**2/m**2)*eta))
                        pair = {1, 2}
                    value += weight*labels[x]*labels[y]*Y**z/4
            goal = a*int({x, y} == pair) if z else int(x == y)
            assert s.simplify(value-goal) == 0
    print("All local covariance and marked multiplication entries agree symbolically.")


def tree_constants():
    for k in (4, 5, 100, 10000):
        t = Q(1, 10000*(k+1))
        d, eta, pstar = t*t, (10*t)**8, (1+2*t)**(-2)
        r = d/(1-d)
        assert d*(r+d) + d*(1-d) == r == d*(1+r)
        assert r+2*d < 4*d
        assert (1-t)*(1-pstar*(1+4*d)) >= t
        assert (1-t)*pstar >= t/(1+d)
        assert (9*t)**8 < eta < Q(1, 2)
        m2 = 16*(k+1)/d
        err = 2*m2*(eta/t**2+eta**2/(t**8*(1-eta)))+eta**2/t**8
        assert err < Q(1, 10**6)
    print("Tree mass, motion and positivity bounds checked at K = 4, 5, 100, 10000.")


def radial_moments():
    x, z = s.symbols("x z", positive=True)
    # beta law transformed to support [-sqrt(z+1),sqrt(z+1)]
    def moment(j):
        if j % 2:
            return s.Integer(0)
        return (z+1)**(j//2)*s.rf(s.Rational(1, 2), j//2)/s.rf((z+1)/2, j//2)

    assert s.simplify(moment(2)-1) == 0
    assert s.simplify(moment(4)-1-2*z/(z+3)) == 0
    for j in range(2, 17):
        Ej = j+j*(j-1)/z
        assert s.cancel(Ej*moment(j)-j*(j-1)*(z+1)/z*moment(j-2)) == 0
    q = (z+1-x*x)/z
    for end in (-s.sqrt(z+1), s.sqrt(z+1)):
        assert s.simplify(-2*end/q.diff(x).subs(x, end)-z) == 0
    print("Beta moments, endpoint dimensions and stationarity through degree 16 verified.")


def bundle_periodicity():
    # The two dualities act on residues by reflections, generating a rotation.
    count = 0
    for p in range(2, 24):
        for r in range(p+1, 60):
            for j in range(p-1):
                m = r+j-p
                if m < p:
                    continue
                residues = {0}
                for _ in range(p):
                    residues |= {(m-i) % p for i in residues}
                    residues |= {(j-i) % p for i in residues}
                assert p-gcd(p, r) in residues
                count += 1
    print(f"Duality orbit implies the gcd restriction in {count} admissible index triples.")


def three_sites():
    z = s.Integer(4)
    eta = s.Rational(1, 16)
    b = lambda n: eta**(n+n*(n-1)/z)
    u = s.sqrt(2*z/(z+3))
    R = s.sqrt(1+u**2)
    X = s.Matrix([-R, 0, R])
    w = s.Matrix([1/(2*R**2), u**2/R**2, 1/(2*R**2)])
    y = X.applyfunc(lambda x: (x**2-1)/u)
    P = (s.ones(3, 3)+eta*X*X.T+b(2)*y*y.T)*s.diag(*w)
    assert all(k > 0 for k in P)
    assert P*s.ones(3, 1) == s.ones(3, 1)
    assert P*X == eta*X and P*y == b(2)*y
    # Four polynomial degrees suffice for every return in at most six insertions.
    c2 = [s.Integer(1)] + [(z+1)*(j+1)*(j+z-1)/((2*j+z-1)*(2*j+z+1)) for j in (1, 2)]
    J = s.zeros(4, 4)
    for i, q in enumerate(c2):
        J[i, i+1] = J[i+1, i] = s.sqrt(q)
    K = s.diag(*[b(i) for i in range(4)])
    for length in range(2, 7):
        for gaps in ((0,)*(length-1), (1,)*(length-1), tuple(range(1, length))):
            a = X
            g = J[:, 0]
            for gap in reversed(gaps):
                a = s.diag(*X)*P**gap*a
                g = J*K**gap*g
            missing = g[0] - w.dot(a)
            expected = 0
            if length == 6:
                expected = s.prod(c2)*s.prod(b(i)**n for i, n in zip((1, 2, 3, 2, 1), gaps))
            assert s.simplify(missing-expected) == 0
    print("Three sites at z = 4, eta = 1/16: positivity, eigenvectors, all tested words through order five and exact sixth defects.")


def finite_asymmetric():
    # Raw interval [-p,r] has variance p*r/(1+lambda); standardize it.
    for p, r in ((3, 4), (4, 6), (5, 10), (2, 2), (1, 4)):
        lam = Q(p+r, 2)
        E = 2*(lam+1)
        moments = [Q(1), Q(0)]
        for j in range(2, 5):
            moments.append((j-1)*((r-p)*moments[j-1]+p*r*moments[j-2])/(lam+j-1))
        variance = moments[2]
        skew2 = moments[3]**2 / variance**3
        mass = moments[4]/variance**2 - 1 - skew2
        assert (E-4*lam/3)*mass == 4*lam/3 + lam*skew2/3
        assert (E-lam)*moments[3]/(2*variance) == r-p
        assert 4*lam/(E-2*lam) == p+r
    print("Five beta examples pass the two-delay equality, skew and endpoint-sum identities.")


if __name__ == "__main__":
    mark_averages()
    tree_constants()
    radial_moments()
    bundle_periodicity()
    three_sites()
    finite_asymmetric()
