"""Exact rows and propagated-span lower bounds for Theorem P2."""

from fractions import Fraction as F
from itertools import combinations, product
from math import prod


bits = (-1, 1)
pairs = list(combinations((1, 2, 3), 2))
S, T = [("S",)], [("T",)]
H = [("H", *x) for x in product(bits, repeat=3)]
L = [("L", j, u, w, s) for j in pairs for u, w, s in product(bits, repeat=3)]
sites = S + H + L + T
e = t = F("0.00001")
A, p, q, d, z = map(F, (".25", ".075", ".675", ".89999", ".1"))
c, b = F(".005"), F(".065")
mass = {"S": A / e, "H": 1, "L": q / t, "T": q / t}
mass = {g: x / sum(mass.values()) for g, x in mass.items()}
weights = {x: mass[x[0]] / len(g) for g in (S, H, L, T) for x in g}


def leaves(j, m, y):
    return y[4] * (1, y[2], y[3])[m] if y in L and y[1] == j else 0


def character(indices, x):
    return prod(x[i] for i in indices) if x in H else 0


def leaf_char(indices, j, y):
    return prod(y[2 + j.index(i)] for i in indices) if y in L and y[1] == j else 0


def build(theta):
    P = {x: dict.fromkeys(sites, F(0)) for x in sites}
    P[S[0]][S[0]], P[T[0]][T[0]] = 1 - e, 1 - z
    for x in H:
        P[S[0]][x], P[x][S[0]] = e / 8, A
        for y in H:
            flip = tuple(i for i in (1, 2, 3) if x[i] != y[i])
            if len(flip) % 2:
                P[x][y] = (p - theta) / 8
            elif not flip:
                P[x][y] = (p + theta) / 2 - F(".028")
            elif flip != (1, 2):
                P[x][y] = F(".014")
        for y in L:
            if tuple(x[i] for i in y[1]) == y[2:4]:
                P[x][y], P[y][x] = q / 6, t / 2
    for y in L:
        P[T[0]][y], P[y][T[0]] = z / 24, z
        for w in L:
            gram = 3 * sum(leaves(j, m, y) * leaves(j, m, w)
                           for j in pairs for m in range(3))
            P[y][w] = c * (y == w) + (d - c + (b - c) * gram) / 24
    return P


def span_lower(P):
    # Reduction modulo one prime gives an exact lower bound on rational rank.
    prime = 1000003
    matrix = [[(P[x][y].numerator * pow(P[x][y].denominator, -1, prime)) % prime
               for y in sites] for x in sites]
    band = [[int(y in group) for y in sites] for group in (S, H, L, T)]
    band.extend([leaves(j, m, y) for y in sites] for j in pairs for m in range(3))
    pivots, rows = {}, []

    def add(v):
        for i, a in enumerate(v):
            if a == 0:
                continue
            if i in pivots:
                row = pivots[i]
                for k in range(i, len(v)):
                    v[k] = (v[k] - a * row[k]) % prime
            else:
                scale = pow(a, -1, prime)
                v = [(scale * z) % prime for z in v]
                pivots[i] = v
                rows.append(v)
                break

    add([1] * len(sites))
    for row in rows:
        for mark in band:
            u = [a * b0 for a, b0 in zip(row, mark)]
            add([sum(x * y for x, y in zip(line, u)) % prime for line in matrix])
    return len(rows)


def verify(theta):
    P = build(theta)
    assert sum(weights.values()) == 1
    for x in sites:
        assert min(P[x].values()) >= 0 and sum(P[x].values()) == 1
        for y in sites:
            assert weights[x] * P[x][y] == weights[y] * P[y][x]
    for x in sites:
        for j in pairs:
            for m in range(3):
                assert sum(P[x][w] * leaves(j, m, w) for w in L) == b * leaves(j, m, x)
        xyz = (1, 2, 3)
        assert sum(P[x][w] * character(xyz, w) for w in H) == theta * character(xyz, x)
    lam = {}
    for I in [(1,), (2,), (3,)] + pairs:
        js = [j for j in pairs if set(I) <= set(j)]
        v0 = (p + theta) / 2 - F(".028")
        lam[I] = v0 + F(".014") * sum((-1) ** len(set(I) & set(j)) for j in pairs[1:])
        assert F(".0095") <= lam[I] <= F(".0415")
        for x in sites:
            assert sum(P[x][w] * character(I, w) for w in H) == \
                lam[I] * character(I, x) + t * sum(leaf_char(I, j, x) for j in js)
            for j in js:
                assert sum(P[x][w] * leaf_char(I, j, w) for w in L) == \
                    (q / 3) * character(I, x) + c * leaf_char(I, j, x)
    assert p - lam[1,] - lam[2,] + lam[3,] + lam[1, 2] - lam[1, 3] - lam[2, 3] == -theta
    assert q * t / 3 == F(".0015") ** 2
    assert e * A < F(".0016") ** 2 and q * t < F(".0026") ** 2
    assert p - F(".0016") - F(".0026") > F(".07")
    assert span_lower(P) == 33
    print(f"theta={theta}  rational 34-site rows, eigenblocks and forbidden "
          "move exact; propagated rank >= 33 by reduction, <= 33 by triple character")


if __name__ == "__main__":
    for value in (".056", ".060", ".064"):
        verify(F(value))
