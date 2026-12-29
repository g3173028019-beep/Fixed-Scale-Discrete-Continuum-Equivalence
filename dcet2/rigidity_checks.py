"""Exact finite diagnostics for RQ and RS. They do not test smooth lifting."""

from fractions import Fraction
from itertools import combinations


def span(rows):
    values = {0}
    for row in rows:
        if row not in values:
            values |= {x ^ row for x in values}
    return frozenset(values)


def orthogonal(group, size):
    return frozenset(x for x in range(1 << size)
                     if all((x & y).bit_count() % 2 == 0 for y in group))


def all_subspaces(size):
    previous = {frozenset({0})}
    for dim in range(size):
        extra = 1 << dim
        extended = set(previous)
        for space in previous:
            for x in range(extra):
                extended.add(space | frozenset(extra + (v ^ x) for v in space))
        previous = extended
    return sorted(previous, key=lambda x: (len(x), sorted(x)))


def direct_fiber_cost(group, size):
    antipode = (1 << size) - 1
    fixed = group - {0, antipode}
    if not fixed:
        return 0
    if size == 3 and all(y.bit_count() % 2 == 0 for y in group):
        # The tangent circle action on the two-sphere.
        return 1
    for character in range(1 << size):
        if all((x & character).bit_count() % 2 for x in fixed):
            return 1
    return 2


def predicted_cost(group, size, degree):
    antipode = (1 << size) - 1
    if group <= {0, antipode}:
        return 0
    if len(group) == 2 or (len(group) == 4 and antipode in group):
        return 1
    if size == 3 and (group == {0, 3, 5, 6} or
                      (len(group) == 8 and degree == 2)):
        return 1
    return 2


def check_groups():
    count = 0
    costs = [0, 0, 0]
    for size in range(3, 7):
        groups = all_subspaces(size)
        assert len(groups) == [16, 67, 374, 2825][size - 3]
        codes = {group: orthogonal(group, size) for group in groups}
        direct = {g: direct_fiber_cost(g, size) for g in groups}
        for degree in range(2, size + 1):
            short = {g: frozenset(x for x in code if x.bit_count() <= degree)
                     for g, code in codes.items()}
            best = {}
            for g in groups:
                key = short[g]
                best[key] = min(direct[g], best.get(key, 2))
            quotient = {key: orthogonal(span(key), size) for key in best}
            for group in groups:
                key = short[group]
                largest = quotient[key]
                assert group <= largest and short[largest] == key
                answer = predicted_cost(largest, size, degree)
                assert best[key] == answer, (group, degree, largest)
                costs[answer] += 1
                count += 1
    print("Sign groups and cutoff degrees:", count, "costs", costs)


def moment(exponents):
    """Normalized spherical moment using integer double factorials."""
    if any(x % 2 for x in exponents):
        return Fraction(0)
    total = sum(exponents)
    out = Fraction(1)
    for v in exponents:
        for j in range(1, v, 2):
            out *= j
    for j in range(len(exponents), len(exponents) + total, 2):
        out /= j
    return out


def check_spectral():
    count = 0
    for size in range(3, 13):
        def energy(k):
            return k * (k + size - 2)

        assert energy(4) > Fraction(4, 3) * energy(2)
        for k in range(1, size + 1):
            for i in {0, size - 1}:
                squared = tuple(2 * (j < k) for j in range(size))
                mixed = tuple(v + 2 * (j == i) for j, v in enumerate(squared))
                fourth = tuple(v + 4 * (j == i) for j, v in enumerate(squared))
                b0, b1, b2 = map(moment, (squared, mixed, fourth))
                c = Fraction(2 + 4 * (i < k), energy(k + 2) - energy(k))
                assert b1 == c * b0
                residual = b2 - c ** 2 * b0
                assert residual > 0
                product_energy = (energy(k) - 4) * b2 + 4 * b1
                assert product_energy == (energy(k) * c ** 2 * b0
                                          + energy(k + 2) * residual)
                count += 1
    print("Exact square-free residual norms and energies:", count)


def check_stars():
    for h in range(4, 13):
        starts = [1 << i for i in range(3 * h)]
        stars = [starts[b * h + i] ^ starts[b * h + (i-1) % h]
                 ^ starts[2 * h + i] for b in range(2) for i in range(h)]
        # Edges are incidence vectors of the rows of this star matrix.
        incidence = [sum(1 << j for j, v in enumerate(stars) if v & (1 << i))
                     for i in range(3 * h)]
        assert all(v.bit_count() == 2 for v in incidence)
        assert len(set(stars)) == 2 * h
        # Row basis with leading set bits, allowing fast membership of short cuts.
        basis = {}
        for row in stars:
            while row and row.bit_length() in basis:
                row ^= basis[row.bit_length()]
            if row:
                basis[row.bit_length()] = row
        assert len(basis) == 2 * h - 1
        short = set()
        for weight in range(1, 4):
            for combo in combinations(starts, weight):
                v = sum(combo)
                while v and v.bit_length() in basis:
                    v ^= basis[v.bit_length()]
                if not v:
                    short.add(sum(combo))
        assert short == set(stars)
    print("Prism star codes, delayed lengths 8 through 24 in steps of two: passed")


if __name__ == "__main__":
    check_groups()
    check_spectral()
    check_stars()
