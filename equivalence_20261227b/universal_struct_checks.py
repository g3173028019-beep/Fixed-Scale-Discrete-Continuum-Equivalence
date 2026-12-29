"""Exact finite diagnostics of Theorem P and Theorem O on one weighted graph."""

from collections import defaultdict
from itertools import product

import sympy as sp


def test():
    sites = ((0, 0), (1, 0), (0, 1), (1, 1), (2, 1))
    n = len(sites)
    unit = sp.Matrix([1, 2, 3, 4, 5])
    norm2 = unit.dot(unit)
    step = sp.zeros(n)
    for i, x in enumerate(sites):
        for j, y in enumerate(sites):
            if sum(abs(a - b) for a, b in zip(x, y)) == 1:
                step[i, j] = sp.Rational(1, 50)
        step[i, i] = 1 - (step * unit)[i] / unit[i]
    assert step == step.T and step * unit == unit and step.is_positive_definite
    xi = [sp.cancel((a + sp.I) / (a - sp.I)) for a in (2, 10)]

    def phase(x):
        return sp.expand_complex(xi[0] ** x[0] * xi[1] ** x[1])

    z = [phase(x) for x in sites]
    assert len(set(z)) == n
    pieces = defaultdict(lambda: sp.zeros(n))
    for i, j in product(range(n), repeat=2):
        if step[i, j]:
            pieces[sp.expand(z[i].conjugate() * z[j])][i, j] = step[i, j]
    alphabet = list(pieces)
    rank = len(alphabet)
    assert rank == 5
    assert all(pieces[key].T == pieces[key.conjugate()] for key in alphabet)
    palette = [phase(v) for v in product(range(-1, 2), repeat=2)]
    var = sp.Symbol("w")

    def monic(support):
        poly = sp.Poly(sp.expand(sp.prod(var - a for a in support)), var)
        assert all(x.is_rational for x in poly.all_coeffs())
        return sp.Matrix(list(reversed(poly.all_coeffs())))

    def conjugate_step(k):
        return sp.Matrix(n, n, lambda i, j: sp.expand(
            step[i, j] * (z[i].conjugate() * z[j]).expand() ** k
        ))

    matrices = [conjugate_step(j) for j in range(len(palette)+1)]
    c = [sp.cancel(unit.dot(m * unit) / norm2) for m in matrices]
    assert c[0] == 1 and all(x.is_rational for x in c)
    toeplitz = sp.Matrix(len(c), len(c), lambda i, j: c[abs(i - j)])
    assert toeplitz.rank() == rank
    assert toeplitz[:rank, :rank].det() > 0
    assert toeplitz[:rank+1, :rank+1] * monic(alphabet) == sp.zeros(rank+1, 1)
    assert toeplitz * monic(palette) == sp.zeros(len(c), 1)
    orbit = sp.Matrix.hstack(*[m.reshape(n*n, 1) for m in matrices])
    assert orbit * monic(palette) == sp.zeros(n*n, 1)
    for j, m in enumerate(matrices):
        back = sum((sp.expand(key**j) * pieces[key] for key in alphabet), sp.zeros(n))
        assert back == m
    print("One-step Toeplitz rank 5 and both annihilating polynomials: exact pass")

    neutral = 0
    for length in range(1, 5):
        for word in product(alphabet, repeat=length):
            if sp.expand(sp.prod(word)) != 1:
                continue
            mat = sp.eye(n)
            for key in word:
                mat = mat * pieces[key]
            assert mat.is_diagonal() and min(mat.diagonal()) >= 0
            neutral += 1
    print(f"All {neutral} neutral transition words of lengths 1 to 4: diagonal and positive")

    # Nonzero minors over a finite field certify lower ranks over Q(i).
    prime = 1_000_000_009
    imag = next(t for j in range(2, 100)
                if (t := pow(j, (prime-1)//4, prime))**2 % prime == prime-1)

    def reduced(x):
        def rational(value):
            num, den = value.as_numer_denom()
            return int(num) * pow(int(den), -1, prime) % prime
        return (rational(sp.re(x)) + imag * rational(sp.im(x))) % prime

    diag = [reduced(x) for x in z]
    assert len(set(diag)) == n and all(diag)
    P = [[reduced(step[i, j]) for j in range(n)] for i in range(n)]

    def append(basis, row):
        for i, value in enumerate(row):
            if not value:
                continue
            if i not in basis:
                inv = pow(value, -1, prime)
                basis[i] = [x * inv % prime for x in row]
                return
            for j in range(i, n):
                row[j] = (row[j] - value * basis[i][j]) % prime

    count = 0
    for i in range(n):
        ball = {i}
        rows = {i: [int(i == j) for j in range(n)]}
        for k in range(1, 5):
            ball |= {j for r in ball for j in range(n) if P[r][j]}
            for v in list(rows.values()):
                image = [sum(v[t] * P[t][j] for t in range(n)) % prime for j in range(n)]
                for exponent in range(5):
                    append(rows, [image[j] * pow(diag[j], exponent, prime) % prime
                                  for j in range(n)])
            assert set(rows) == ball
            count += 1
    print(f"P6 row rank equals the support ball at all {count} center-depth pairs")


if __name__ == "__main__":
    test()
