"""Finite root-line calculation for the binary F4 lemma in review-roots.md.

Run python check_f4.py.  All arithmetic is integral.  No external dependencies.
"""
from collections import Counter
from functools import lru_cache
from itertools import product


# Twice the usual F4 roots, one representative per unoriented line.
vectors = [x for x in product(range(-2, 3), repeat=4)
           if sum(a*a for a in x) in (4, 8) and next(a for a in x if a) > 0]
vectors.sort(key=lambda x: -sum(a*a for a in x))
assert len(vectors) == 24
index = {v: 1 << i for i, v in enumerate(vectors)}
index.update({tuple(-a for a in v): 1 << i for i, v in enumerate(vectors)})
FULL = (1 << 24) - 1
LONG = (1 << 12) - 1
SHORT = FULL ^ LONG


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask -= bit


def subsets(mask):
    s = mask
    while True:
        yield s
        if not s:
            break
        s = (s-1) & mask


def consequences(u, v):
    plus = tuple(x+y for x, y in zip(u, v))
    minus = tuple(x-y for x, y in zip(u, v))
    return index.get(plus, 0) | index.get(minus, 0)


pair = [[consequences(u, v) for v in vectors] for u in vectors]
neighbors = [sum(1 << j for j, v in enumerate(vectors)
                 if sum(x*y for x, y in zip(u, v))) for u in vectors]


@lru_cache(None)
def closure(todo):
    seen = 0
    while todo:
        i = (todo & -todo).bit_length()-1
        todo ^= 1 << i
        for j in bits(seen):
            todo |= pair[i][j] & ~seen
        seen |= 1 << i
    return seen


def irreducible(mask):
    block = mask & -mask
    while True:
        new = block
        for i in bits(block):
            new |= mask & neighbors[i]
        if new == block:
            return block == mask
        block = new


# Every closed subset is reached by adjoining its members successively.
closed = {0}
stack = [0]
while stack:
    mask = stack.pop()
    for i in bits(FULL ^ mask):
        nxt = closure(mask | (1 << i))
        if nxt not in closed:
            closed.add(nxt)
            stack.append(nxt)
assert len(closed) == 447
proper = sorted(t for t in closed if t not in (0, FULL) and irreducible(t))
types = Counter((t.bit_count(), (t & LONG).bit_count()) for t in proper)
assert types == {(1, 0): 12, (1, 1): 12, (3, 0): 16, (3, 3): 16,
                 (4, 2): 18, (6, 6): 12, (9, 3): 12, (9, 6): 12,
                 (12, 12): 1, (16, 12): 3}
print("Proper irreducible counts by (lines, long lines)", sorted(types.items()))
maximal = [t for t in proper if not any(t != u and t & u == t for u in proper)]
assert Counter((t.bit_count(), (t & LONG).bit_count()) for t in maximal) == {
    (16, 12): 3, (9, 3): 12}

# Bad if red and blue both generate this entire subsystem by root addition.
bad = {t: {s for s in subsets(t) if closure(s) == closure(t ^ s) == t}
       for t in proper}
tests = [(t, colors) for t, colors in bad.items() if colors]
frames = [t for t in proper if t.bit_count() == 16]
assert len(frames) == 3 and all((t & LONG) == LONG for t in frames)
assert sum(t & SHORT for t in frames) == SHORT
assert all((u & v & SHORT) == 0 for u in frames for v in frames if u != v)
long_tests = [(t, c) for t, c in tests if not (t & SHORT)]
frame_tests = [[(t, c) for t, c in tests if (t & SHORT) and t & b == t]
               for b in frames]
remaining = [(t, c) for t, c in tests if all(t & b != t for b in frames)]
assert len(remaining) == 12 and all(t.bit_count() == 9 and
                                   (t & LONG).bit_count() == 3
                                   for t, _ in remaining)

# Color swap lets us fix the last long line blue.
candidates = 0
survivors = 0
for red in range(1 << 11):
    if any(red & t in c for t, c in long_tests):
        continue
    options = []
    for b, local_tests in zip(frames, frame_tests):
        options.append([s for s in subsets(b & SHORT)
                        if all(((s | red) & t) not in c for t, c in local_tests)])
    for u, v, w in product(*options):
        mask = red | u | v | w
        if closure(mask) != FULL or closure(FULL ^ mask) != FULL:
            continue
        candidates += 1
        if all((mask & t) not in c for t, c in remaining):
            survivors += 1
            print("Unexpected surviving red lines", [vectors[i] for i in bits(mask)])
print("Candidates before C3", candidates, "survivors", survivors)
assert (candidates, survivors) == (16160, 0)
