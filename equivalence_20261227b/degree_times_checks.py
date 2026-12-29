"""Exact finite test of the local divided-difference correction in DI1.

The columns of U below are unnormalized eigenvectors. The test is invariant
under column scaling, so rational arithmetic suffices for every equality.
"""
from fractions import Fraction as F


def zeros(n, m):
    return [[F(0) for _ in range(m)] for _ in range(n)]


def transpose(a):
    return list(map(list, zip(*a)))


def mm(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def add(a, b, factor=F(1)):
    return [[x + factor * y for x, y in zip(aa, bb)]
            for aa, bb in zip(a, b)]


def factor(roots):
    out = [F(1)]
    for r in roots:
        out = [-r * x + y for x, y in zip(out + [F(0)], [F(0)] + out)]
    return out


def rem(coeffs, monic):
    result = list(coeffs) + [F(0)] * len(monic)
    while len(result) >= len(monic):
        last = result[-1]
        for j, c in enumerate(reversed(monic)):
            result[-1-j] -= last * c
        result.pop()
    return result


def run():
    n = 10
    ev = [F(1)] + [F(i+1, 16) for i in range(n // 2)]
    p = zeros(n, n)
    u = zeros(n, len(ev))
    for i in range(n):
        k = i // 2
        u[i][0], u[i][k+1] = F(1), F((-1)**i)
        for j in range(n):
            l = j // 2
            if k == l:
                diag = F(7, 8) if k in (0, n // 2 - 1) else F(3, 4)
                p[i][j] = (diag + (-1)**(i+j) * ev[k+1]) / 2
            elif abs(k-l) == 1:
                p[i][j] = F(1, 16)
    assert all(sum(row) == 1 and min(row) >= 0 for row in p)
    assert p == transpose(p)
    assert mm(p, u) == [[a*b for a, b in zip(row, ev)] for row in u]
    spectra = [{ev[k] for k, v in enumerate(row) if v} for row in u]
    powers = [[[F(int(i == j)) for j in range(n)] for i in range(n)]]
    for _ in range(10):
        powers.append(mm(powers[-1], p))
    for exponent in (9, 10, 17):
        q = []
        for x in range(n):
            nodes = set().union(*(spectra[y] for y in range(n) if p[x][y]))
            # Hermite interpolation of r^exponent is its monic remainder.
            vals = rem([F(0)] * exponent + [F(1)], factor(sorted(nodes)*2))
            q.append(vals + [F(0)] * (8-len(vals)))
        direct = zeros(n, n)
        corr = zeros(n, n)
        for x in range(n):
            for y in range(n):
                direct[x][y] = sum(v * powers[a][x][y] for a, v in enumerate(q[x]))
                if not p[x][y]:
                    continue
                for a in range(7):
                    coeffs = [q[x][i] - q[y][i] for i in range(a+1, 8)]
                    for b, c in enumerate(rem(coeffs, factor(sorted(spectra[x])))):
                        if c:
                            for i in range(n):
                                for j in range(n):
                                    corr[i][j] += p[x][y]*c*powers[a][i][y]*powers[b][x][j]
        target = [[a*r**exponent for a, r in zip(row, ev)] for row in u]
        assert mm(direct, u) == target
        assert mm(transpose(direct), u) != target  # correction really needed
        assert mm(corr, u) == add(mm(transpose(direct), u), target, -1)
        assert mm(transpose(corr), u) == zeros(n, len(ev))
        twice = add(add(direct, transpose(direct)), add(corr, transpose(corr)), -1)
        assert twice == transpose(twice)
        assert mm(twice, u) == add(target, target)
        print(f"DI1 exact: r^{exponent}, 10 sites, 6 reached modes, "
              "nonzero transpose error corrected")


if __name__ == "__main__":
    run()
