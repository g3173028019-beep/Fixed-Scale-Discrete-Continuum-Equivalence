"""Exact arithmetic tests of the two counterexamples in curved_scalar.md."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod


def walks():
    # Energies expressed in units of 1/128.
    G = (((0, 1, 16), (0, 2, 16), (1, 2, 1)),
         ((0, 1, 16), (1, 2, 1), (2, 3, 16)))
    start = (0, 0, 0, 0)
    for r in range(2, 7):
        counts = [Counter(), Counter()]
        values = {k: tuple(128*sum(u*u for u in k)
                           + 2*sum(c*k[i]*k[j] for i, j, c in graph) for graph in G)
                  for k in product(range(-r//2, r//2+1), repeat=4)
                  if sum(map(abs, k)) <= r//2}

        def visit(k, tt, pp, left):
            if not left:
                assert k == start
                counts[0][tt] += 1
                counts[1][pp] += 1
                return
            for i, sign in product(range(4), (-1, 1)):
                nxt = k[:i] + (k[i]+sign,) + k[i+1:]
                if sum(map(abs, nxt)) <= left-1:
                    u, v = values[nxt]
                    visit(nxt, tt+(u,), pp+(v,), left-1)

        visit(start, (), (), r)
        if r < 6:
            assert counts[0] == counts[1]
        else:
            scalar = [Counter(), Counter()]
            for i in range(2):
                for spectrum, multiplicity in counts[i].items():
                    scalar[i][sum(spectrum)] += multiplicity
            witness = 9*128-8*16+2
            assert scalar[0][witness] > scalar[1][witness]
            print("Equal-gap sixth coefficient before common step factors:",
                  "energy", F(witness, 128), "multiplicities", *(c[witness] for c in scalar))
        print("Order", r, "returning walks", sum(counts[0].values()),
              "equal full ordered energy arrays", counts[0] == counts[1])


def chains():
    x = [0, 1, 2, 3, 4, 5, 7]
    w = [F(6, 161), F(5, 23), F(12, 23), F(15, 23), F(10, 23), F(3, 23), F(1, 161)]
    assert all((-1)**i*weight*prod(value-other for other in x if other != value) == F(720, 23)
               for i, (value, weight) in enumerate(zip(x, w)))
    arrays = []
    for offset in [1, 0]:
        y, weights = x[offset::2], w[offset::2]
        assert sum(weights) == 1
        mean = sum(i*p for i, p in zip(y, weights))
        moments = [sum((i-mean)**k*p for i, p in zip(y, weights)) for k in range(7)]
        assert mean == F(65, 23)
        assert moments[2:4] == [F(720, 529), F(240, 12167)]
        arrays.append(moments)

        def dot(a, b):
            return sum(ai*bi*pi for ai, bi, pi in zip(a, b, weights))

        orthogonal = []
        for degree in range(len(y)):
            h = [(F(i)-mean)**degree for i in y]
            for u in orthogonal:
                coeff = dot(h, u)/dot(u, u)
                h = [hi-coeff*ui for hi, ui in zip(h, u)]
            assert dot(h, h) > 0
            orthogonal.append(h)
        for i in range(len(y)):
            for j in range(i):
                offdiag = -500 + sum(deg*u[i]*u[j]/dot(u, u)
                                     for deg, u in enumerate(orthogonal))
                assert offdiag < 0
        if offset == 0:
            assert dot(orthogonal[3], orthogonal[3]) == F(720, 23)
    assert arrays[0][:6] == arrays[1][:6]
    assert arrays[1][6]-arrays[0][6] == F(720, 23)
    print("Chain probability, moment, orthogonal remainder and jump-rate checks passed.")


if __name__ == "__main__":
    walks()
    chains()
