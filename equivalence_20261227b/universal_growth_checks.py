"""Finite checks for the three homogeneous operator-growth notes."""
from fractions import Fraction as F
from math import sqrt
import mpmath as mp
import numpy as np
from scipy.linalg import eigh_tridiagonal


def normal_form():
    # H=y-eps D y^2, D=A+C(t^2+t^-2). Coefficients of r^d removed.
    for a, c in ((0, 1), (2, 1), (5, 2)):
        terms = [{0: 1}]
        leading = []
        for d in range(1, 21):
            row = {}
            for v in range(d):
                for i, left in terms[v].items():
                    for j, right in terms[d - 1 - v].items():
                        for power, value in ((0, a), (2, c), (-2, c)):
                            key = i + j + power
                            row[key] = row.get(key, 0) + value * left * right
            leading.append(-row.pop(0, 0))
            terms.append(row)
        assert all(leading[k - 1] < 0 for k in range(2, 21, 2))
        assert leading[1] == -4*c*c
        assert leading[3] == -12*c*c*(2*a*a + 3*c*c)
        # Exact nondegenerate perturbation at eleven distinct weights.
        j = F(23, 2)
        n = 24
        # Work in a raw basis so N and N* have rational entries.
        Q = [[F(0) for _ in range(n)] for _ in range(n)]
        for i in range(n):
            Q[i][i] = a*(i-j)**2
            if i+2 < n:
                Q[i+2][i] = c*(n-1-i)*(n-2-i)
                Q[i][i+2] = c*(i+2)*(i+1)
        eigen = []
        for i in range(11):
            vectors = [[F(int(i == r)) for r in range(n)]]
            evals = [F(0)]
            for h in range(1, 11):
                src = [sum(Q[t][r] * vectors[h-1][r]
                           for r in range(max(0, t-2), min(n, t+3))) for t in range(n)]
                evals.append(src[i])
                vectors.append([
                    F(0) if t == i else (src[t] - sum(evals[h-r]*vectors[r][t]
                                                       for r in range(1, h))) / (i-t)
                    for t in range(n)])
            eigen.append(evals)
        for h in range(2, 10, 2):
            differences = [t[h] for t in eigen]
            for k in range(1, h+2):
                differences = [(x-y)/k for x, y in zip(differences[1:], differences)]
            assert all(x == leading[h-1] for x in differences)
    print("T1: 30 exact leading signs; spin-23/2 leading coefficients by finite differences passed.")


def relative_basis():
    mp.mp.dps = 165
    p = 7
    j = mp.mpf(p) - mp.mpf('0.5')
    weights = [2*i-j for i in range(p)]
    for A, C, b in ((0, 1, 1), (3, 1, 1), (5, 2, 6), (-5, 2, 6)):
        A, C, b = map(mp.mpf, (A, C, b))
        s = mp.mpf(10)**6
        m = mp.diag([A*r*r for r in weights])
        factors = [mp.mpf(1)]
        for i, r in enumerate(weights[:-1]):
            z = mp.sqrt((j-r)*(j-r-1)*(j+r+1)*(j+r+2))
            factors.append(factors[-1]*z)
            m[i, i+1] = m[i+1, i] = C*z

        def frame(frequency):
            _, vectors = mp.eigsy(m+mp.diag([b*frequency*r for r in weights]))
            for i in range(p):
                if vectors[i, i] < 0:
                    for k in range(p):
                        vectors[k, i] *= -1
            return vectors
        coeff = [mp.mpf(1)]
        for k in range(1, p):
            value = (C/(2*b)-A*C*(k-1)/b**2)*coeff[k-1]
            if k > 1:
                value -= C**4*(k-2)/b**4*coeff[k-2]
            coeff.append(value/k)
        P = mp.matrix([[coeff[r-t] if r >= t else 0 for t in range(p)] for r in range(p)])
        D = mp.diag([s**(2*i)/factors[i] for i in range(p)])
        observed = D*(frame(s).T*frame(s+1))*D**-1
        error = mp.norm(observed-P)/(1+mp.norm(P))
        assert error < mp.mpf("0.001"), str(error)
        print("T5: (A,C,b) =", tuple(map(int, (A,C,b))), "relative error", float(error))


def tree_check(p):
    start, links, intervals = 0, [], 0
    color_count = 0
    while start < p:
        depth = (p-start+1).bit_length()-1
        end = start + (1<<depth)-1
        if start:
            links.append((start-1, start))
        for l in range(depth-1):
            spacing = 1 << (depth-l-2)
            parents = [start-1+(2*i+1)*2*spacing for i in range(1<<l)]
            for sign in (-1, 1):
                children = [x+sign*spacing for x in parents]
                assert all(0 <= i < p for i in parents+children)
                # A child is a quarter of one parent spacing away from its parent.
                for x,y in zip(parents, children):
                    assert abs(x-y) == spacing
                    for alt in (x-4*spacing,x+4*spacing):
                        assert abs(alt-y) >= 3*spacing
                    links.append((x,y))
        color_count += 2*depth-1
        intervals += 1
        start = end
    assert len(links) == p-1
    roots = list(range(p))

    def find(i):
        while roots[i] != i:
            roots[i] = roots[roots[i]]
            i = roots[i]
        return i

    for x,y in links:
        a,b=find(x), find(y)
        assert a != b
        roots[a] = b
    assert len({find(x) for x in range(p)}) == 1
    return color_count, intervals


def oscillator():
    # Subtract the scalar a_z j(j+1) from the outset.
    u, v = 2., 1.
    w = sqrt(u*u-v*v)
    expected = -v*v/(4*w)
    errors = []
    for N in (50, 100, 200, 400):
        j=N+0.5
        ell = np.arange(0,2*j+1,2)
        off = ell[:-1]
        diag = u*(j+2*j*ell-ell**2)
        outer = -v/2*np.sqrt((off+1)*(off+2)*(2*j-off)*(2*j-off-1))
        energy = eigh_tridiagonal(diag, outer, select="i", select_range=(0,0),
                                  eigvals_only=True)[0]
        error = abs(j*(energy-w*j-(w-u)/2)-expected)
        errors.append(error)
    assert all(y < 0.6*x for x,y in zip(errors,errors[1:]))
    print("E2: inverse-spin coefficient errors", [float(e) for e in errors])


if __name__ == "__main__":
    normal_form()
    relative_basis()
    tests = [tree_check(p) for p in range(1,1025)]
    print("TR: 1024 ordered binary forests connected; max colors and intervals",
          max(c for c,_ in tests), max(a for _,a in tests))
    oscillator()
