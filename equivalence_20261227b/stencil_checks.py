"""Exact finite diagnostics for the transverse elimination in stencil_quotient.md."""

from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations


def multiply(a, b):
    c = defaultdict(int)
    for i, x in a.items():
        for j, y in b.items():
            c[i + j] += x * y
    return {i: x for i, x in c.items() if x}


def power(a, n):
    result = {0: 1}
    for _ in range(n):
        result = multiply(result, a)
    return result


# f has a maximizing transverse face containing three longitudinal letters.
tau = 3
top = {-1: 1, 0: 3, 1: -2}
letters = {1: top, 0: {-1: 2, 1: 2}, -1: {-i: v for i, v in top.items()}}
joint = power(top, tau)


def elimination(active):
    # Three endpoint lines. Active offsets may belong to different endpoints.
    owners = {z: i % 3 for i, z in enumerate(active)}
    excluded = {-10, 0, 8}
    probe = -3 + sum(active)

    def row(u, z, j):
        if owners.get(z) == u:
            return (u + 2) * (z + 3) + (j % 7) ** 2
        if j in excluded:
            return 13 + z - u
        return 0

    def defect(u, z, j):
        return probe * row(u, z, j) - sum(
            c * row(u, z - b, j - a)
            for b, poly in letters.items() for a, c in poly.items()
        )

    @lru_cache(None)
    def expand(u, z, j, remaining):
        # Drop only the inactive arrays. The dropped terms are checked below.
        if z not in owners:
            return 0
        assert remaining > 0
        t = remaining - 1
        return (probe * expand(u, z + 1, j, t)
                - sum(c * expand(u, z + 1 - b, j - a, t)
                      for b in (0, -1) for a, c in letters[b].items())
                - sum(c * defect(u, z + 1, j - a)
                      for a, c in power(top, t).items()))

    count = 0
    for u in range(3):
        for j in range(-21, 22):
            if any(abs(j - a) <= tau for a in excluded):
                continue
            direct = sum(c * row(u, 0, j - d) for d, c in joint.items())
            assert direct == expand(u, 0, j, tau)
            count += 1
    return count


def interpolation():
    # Every target and every neighbor are on one strict side of the center.
    targets = (7, 22, 37)
    d0 = 0
    indices = [j + d0 - d for j in targets for d in joint]
    assert len(indices) == len(set(indices))
    x = {j: Q(1, 4) ** j for j in indices}
    nodes = {j: y + 1 / y for j, y in x.items()}
    assert len(nodes) == len(set(nodes))
    for target in targets:
        # Form the cardinal polynomial, then substitute Z = X + X^(-1).
        polynomial = {0: Q(1)}
        for j in indices:
            if j != target:
                den = nodes[target] - nodes[j]
                polynomial = multiply(polynomial, {0: -nodes[j] / den, 1: 1 / den})
        assert max(polynomial) == len(indices) - 1
        symmetric = defaultdict(Q)
        for i, c in polynomial.items():
            for ell, coeff in power({1: 1, -1: 1}, i).items():
                symmetric[ell] += c * coeff
        assert all(symmetric[-ell] == c for ell, c in symmetric.items())
        value = {j: sum(c * x[j] ** ell for ell, c in symmetric.items())
                 for j in indices}
        assert all(value[j] == int(j == target) for j in indices)
        convolved = [sum(c * value[j + d0 - d] * (j + d0 - d + 5)
                         for d, c in joint.items()) for j in targets]
        assert convolved == [int(j == target) * joint[d0] * (j + 5) for j in targets]
    print(f"SQ interpolation: {len(indices)} distinct nodes, "
          f"{len(targets)} independent convolved tests, exact rationals")


if __name__ == "__main__":
    tests = sum(elimination(active) for n in range(tau + 1)
                for active in combinations(range(2 * tau + 1), n))
    print(f"SQ transverse elimination: {tests} exact coefficient comparisons")
    interpolation()
