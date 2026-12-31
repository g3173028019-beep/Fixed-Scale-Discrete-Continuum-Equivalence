"""Exact 41-node torus check. Run with Python 3 and SymPy."""
from collections import defaultdict
from itertools import product

from sympy import Matrix


N = 41
direction = (1, 4, 11, 17)
blocks = {j: [] for j in range(N)}
pairs = defaultdict(list)
for k in product(range(-3, 4), repeat=4):
    degree = sum(map(abs, k))
    residue = sum(a * b for a, b in zip(k, direction)) % N
    if degree <= 3:
        blocks[residue].append(k)
    if degree <= 2:
        pairs[residue].append(k)

assert blocks[0] == [(0, 0, 0, 0)]
assert sum(map(len, blocks.values())) == 129
assert sum(map(len, pairs.values())) == 41
for block in blocks.values():
    derivatives = Matrix([(1, *k) for k in block])
    assert derivatives.rank() == len(block)

# Entries are Fourier coefficients of the relative weight increment and
# i times the angular increments, averaged against exp(+2 pi i r j/N).
# For a real perturbation the negative residue conjugates the weight
# and negates the conjugated angular entries.
tangent = {}
for r, vector in [(1, (0, 0, 1, 0, 0)), (16, (-2, -2, -1, 5, 0))]:
    tangent[r] = Matrix(vector)
    tangent[N-r] = Matrix([vector[0], *(-x for x in vector[1:])])
for r, vector in tangent.items():
    assert Matrix([(1, *k) for k in blocks[r]]) * vector == Matrix.zeros(len(blocks[r]), 1)

missing = [j for j in blocks if j not in pairs]
collisions = [j for j in blocks if len(pairs[j]) == 2]
assert max(map(len, pairs.values())) == 2
assert missing == [9, 14, 27, 32]
assert collisions == [7, 13, 28, 34]


def entry(target, source):
    k, k_prime = pairs[source]
    diff = Matrix([0, *(b-a for a, b in zip(k, k_prime))])
    coefficient = tangent.get((source-target) % N, Matrix.zeros(5, 1))
    return diff.dot(coefficient)


lift = Matrix([[entry(target, source) for source in collisions] for target in missing])
assert lift.det() != 0
print('Moment differential rank 129. Base evaluation rank 37.')
print('Collision columns', collisions, 'and missing rows', missing)
print(lift)
print('Reduced determinant', lift.det())
