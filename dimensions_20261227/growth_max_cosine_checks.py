"""Exact ordered-word and signed-energy checks for GC and GP. Python 3 only."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product


def plus(a, b):
    return tuple(x + y for x, y in zip(a, b))


def neg(a):
    return tuple(-x for x in a)


def dot(a, b, matrix):
    return sum(x * matrix[i][j] * y for i, x in enumerate(a) for j, y in enumerate(b))


def linear(*parts):
    out = defaultdict(Fraction)
    for scalar, part in parts:
        for key, value in part.items():
            out[key] += scalar * value
    return {k: v for k, v in out.items() if v != 0}


def weyl(v, b):
    return Counter([(v, b), (neg(v), neg(b))])


def compose(left, right, matrix):
    # Exact X_v Z_b * X_w Z_c using the integer exponent of eta=1/2.
    out = defaultdict(Fraction)
    for (v, b), a in left.items():
        for (w, c), d in right.items():
            out[plus(v, w), plus(b, c)] += a*d * Fraction(1, 2)**(2 * dot(w, b, matrix))
    return {k: v for k, v in out.items() if v != 0}


def check_axis():
    C = lambda a, b: weyl((a,), (b,))
    mul = lambda f, g: compose(f, g, ((1,),))
    eta = Fraction(1, 2)
    rho = eta**4
    D = {}
    for j in range(1, 23):
        D[j] = linear((eta**2, mul(C(1, 1), C(1, j+1))), (-eta**4, mul(C(1, 0), C(1, j+2))))
        assert D[j] == linear((1, C(0, j)), (-rho, C(0, j+2)))
    # D1^2 = (1+rho^2) C0 - 2rho C2 + D2 - rho D4.
    assert mul(D[1], D[1]) == linear((1+rho**2, C(0, 0)), (-2*rho, C(0, 2)), (1, D[2]), (-rho, D[4]))
    assert mul(C(0, 2), D[1]) == linear((1, D[3]), (1-rho, C(0, 1)))
    counts = 0
    for a in range(2, 9):
        T = 2**(a+2)-2
        B = T + 2*(a+12)
        for ell in range(a*B, a*B+2*a+4):
            results = []
            for h in (a, a-1):
                b = h*(h+12)
                z = b+ell
                scale = eta**(2*h*b)
                diff = linear((scale, mul(C(h, b), C(h, z))), (-scale*eta**(2*h), mul(C(h, b-1), C(h, z+1))))
                assert diff == linear((1, C(0, ell)), (-eta**(4*h), C(0, ell+2)))
                results.append(diff)
            recovered = linear((1/(1-rho), results[0]), (-rho/(1-rho), results[1]))
            assert recovered == C(0, ell)
            counts += 1
    print(f"GC1 exact ordered pair differences={len(D)}, amplified two-index eliminations={counts}")


def check_mixed():
    # Path 1--2--3. Generate a mixed diagonal on axes 1 and 3 despite their
    # missing off-diagonal entry, using the connected-component rule.
    matrix = ((5, 1, 0), (1, 6, -2), (0, -2, 7))
    def isolate(v, b, w, c):
        term1 = compose(weyl(v, b), weyl(w, c), matrix)
        term2 = compose(weyl(w, c), weyl(v, b), matrix)
        a = Fraction(1, 2)**(2 * dot(w, b, matrix))
        z = Fraction(1, 2)**(2 * dot(v, c, matrix))
        det = a/z-z/a
        assert det
        total = linear((1/(z*det), term1), (-1/(a*det), term2))
        diff = linear((-z/det, term1), (a/det, term2))
        assert total == weyl(plus(v, w), plus(b, c))
        assert diff == weyl(plus(v, neg(w)), plus(b, neg(c)))
        return total, diff

    v = (1, 1, 1)
    h = (1, 0, 1)
    b = (0, 4, -2)
    b2 = plus(b, h)
    for a in (b, b2):
        isolate((1, 0, 0), (a[0], 0, 0), (0, 1, 0), (0, a[1], 0))
        isolate((1, 1, 0), (a[0], a[1], 0), (0, 0, 1), (0, 0, a[2]))
    _, C = isolate(v, b, v, b2)
    assert C == weyl((0, 0, 0), h)
    print("GC skew commutators: exact diagonal on nonadjacent axes 1 and 3 through axis 2")


def matrices(r):
    # Energies are in units 1/(160r).
    base = [[0] * r for _ in range(r)]
    for i in range(r):
        base[i][i] = 160*r + 16*(i+1)
        base[i][(i+1) % r] = base[(i+1) % r][i] = 5*r
    other = [row[:] for row in base]
    other[0][1] *= -1
    other[1][0] *= -1
    return base, other


def energies(word, waits, A):
    r = len(A)
    if any(word.count(i) % 2 for i in range(r)):
        return Counter()
    # Exact Fourier recursion. Keep signs through all paths ending at zero.
    start = (0,)*r
    states = Counter({(start, 0): 1})
    suffix = Counter(word)
    for i, wait in zip(word, waits + (0,)):
        nxt = Counter()
        suffix[i] -= 1
        for (p, E), count in states.items():
            for sign in (-1, 1):
                q = p[:i] + (p[i]+sign,) + p[i+1:]
                if abs(q[i]) <= suffix[i]:
                    nxt[q, E + wait*dot(q, q, A)] += count
        states = nxt
    return Counter({E: count for (p, E), count in states.items() if p == start})


def check_gp():
    for r in (3, 4):
        A, B = matrices(r)
        tests, nonvanishing = 0, 0
        for n in range(1, 2*r):
            for word in product(range(r), repeat=n):
                for waits in ((1,)*(n-1), tuple((i+1) % 3 for i in range(n-1))):
                    a = energies(word, waits, A)
                    assert a == energies(word, waits, B)
                    tests += 1
                    nonvanishing += bool(a)
        word = tuple(range(r)) + tuple(reversed(range(r)))
        at_cycle = []
        for matrix in (A, B):
            exact = energies(word, (1,)*(2*r-1), matrix)
            c = [2*(r-i)-1 for i in range(r)]
            direct = Counter()
            for sigma in product((-1, 1), repeat=r):
                E = sum(c[i]*matrix[i][i] for i in range(r))
                E += 2*sum(c[j]*matrix[i][j]*sigma[i]*sigma[j] for i in range(r) for j in range(i+1, r))
                direct[E] += 1
            assert direct == exact
            at_cycle.append(direct)
        assert at_cycle[0] != at_cycle[1]
        print(f"GP r={r} exact shorter word/wait tests={tests}, nonzero={nonvanishing}; order {2*r} palindrome energy multisets differ")


if __name__ == "__main__":
    check_axis()
    check_mixed()
    check_gp()
