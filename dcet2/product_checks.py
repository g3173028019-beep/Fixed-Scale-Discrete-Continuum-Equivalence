"""Finite algebraic tests for PS4 and PT4, PT7, PT9. No asymptotic tests."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import prod


def sorted_tiles(k, m):
    tile = 4
    points = {
        p for p in product(range(10), repeat=k) if sum(i >= 2 for i in p) <= m
    }

    def address(p):
        return tuple(i // tile for i in sorted(p, reverse=True)[:m])

    # Frozen non-prefix coordinates determine the entire terminal tile.
    terminal = {}
    edges = 0
    for point in points:
        frozen = tuple(i if i >= tile else -1 for i in point)
        image = address(point)
        assert terminal.setdefault(frozen, image) == image
        for shift in product((-1, 0, 1), repeat=k):
            neighbor = tuple(x + y for x, y in zip(point, shift))
            if neighbor not in points:
                continue
            assert all(abs(x - y) <= 1 for x, y in zip(image, address(neighbor)))
            edges += 1
    print(f"PS4 k={k} m={m}: {len(points)} rows, {edges} allowed edges")


def joint_law(k, m):
    # Finite-field version of the index law with nonuniform two-atom marginals.
    prime = 7
    points = product(range(prime), repeat=m)
    counts = Counter(
        tuple(int((p[0] + (i * p[1] if m == 2 else 0)) % prime < i + 1)
              for i in range(k))
        for p in points
    )
    weights = {t: Fraction(n, prime ** m) for t, n in counts.items()}

    def independent_mass(index):
        return prod(Fraction(i + 1 if j else prime - i - 1, prime)
                    for i, j in index.items())

    def actual_mass(index):
        return sum(w for t, w in weights.items()
                   if all(t[i] == j for i, j in index.items()))

    for size in range(1, m + 1):
        for subset in combinations(range(k), size):
            for labels in product((0, 1), repeat=size):
                index = dict(zip(subset, labels))
                assert actual_mass(index) == independent_mass(index)
    assert any(actual_mass({i: 1 for i in subset}) !=
               independent_mass({i: 1 for i in subset})
               for subset in combinations(range(k), m + 1))

    # Local states 0,1,2,3,4 are constant, odd, low even, high even 0,1.
    # A centered odd letter connects only 1 to one of 0,2,3,4.
    states = [s for s in product(range(5), repeat=k)
              if sum(min(x, 2) for x in s) <= 2 * m and max(s) > 2]
    high = {s: {i: x - 3 for i, x in enumerate(s) if x > 2} for s in states}
    interactions = 0
    for e in states:
        a = high[e]
        assert actual_mass(a) / independent_mass(a) == 1
        for f in states:
            changes = [(x, y) for x, y in zip(e, f) if x != y]
            if len(changes) > m or any(1 not in change for change in changes):
                continue
            b = high[f]
            union = a | b
            assert len(union) <= m
            difference = {i: union[i] for i in set(a) ^ set(b)}
            # Square the positive PT10 coefficient to use rational arithmetic.
            assert actual_mass(union) ** 2 == (
                independent_mass(a) * independent_mass(b) *
                independent_mass(difference)
            )
            interactions += 1
    print(f"PT k={k} m={m}: {len(weights)} tuples, "
          f"{len(states)} high states, {interactions} exact matrix entries")


if __name__ == "__main__":
    for order in (1, 2):
        sorted_tiles(4, order)
        joint_law(5, order)
