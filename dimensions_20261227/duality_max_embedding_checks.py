"""Exact finite checks for the placement and routing lemmas in Theorem F."""

from itertools import combinations, product
import random


def order(bits, masks):
    pivots = {}
    for mask in masks:
        for p in sorted(pivots, reverse=True):
            if mask & (1 << p):
                mask ^= pivots[p]
        if mask:
            p = mask.bit_length() - 1
            for j in pivots:
                if pivots[j] & (1 << p):
                    pivots[j] ^= mask
            pivots[p] = mask
    basis = [pivots[p] for p in sorted(pivots, reverse=True)]
    basis.extend(1 << i for i in range(bits) if i not in pivots)
    result = [-1] * (1 << bits)
    for output in range(1 << bits):
        value = 0
        for i, w in enumerate(basis):
            if output & (1 << i):
                value ^= w
        assert result[value] == -1
        result[value] = output
    width = 1 << len(pivots)
    for v in masks:
        assert all(abs(result[i] - result[i ^ v]) < width
                   for i in range(len(result)))
    for j in range(bits + 1):
        size = 1 << j
        for i in range(0, len(result), size):
            sub = result[i:i + size]
            assert max(sub) - min(sub) < width * size
    return result


def compare_layers(keys):
    """Sort a chunk by disjoint adjacent swaps, yielding the swapped indices."""
    for layer in range(2 * len(keys)):
        swaps = []
        for i in range(layer % 2, len(keys) - 1, 2):
            if keys[i] > keys[i + 1]:
                keys[i], keys[i + 1] = keys[i + 1], keys[i]
                swaps.append(i)
        yield swaps
    assert keys == sorted(keys)


def route(start, finish, D):
    """The state is a list of object names, in order of current block slots."""
    state = start[:]
    target = {tag: j for j, tag in enumerate(finish)}
    n = len(state)
    assert all(abs(i - target[x]) <= D for i, x in enumerate(start))
    for parity in (0, 1, 2):
        pieces = []
        first = (parity % 2) * D
        step = D if parity == 2 else 2 * D
        for i in range(first, n, step):
            block = state[i:i + step]
            if parity == 2:
                dest = [target[x] for x in block]
            else:
                left = [k for k in range(min(D, len(block)))
                        if target[block[k]] >= i + D]
                right = [k for k in range(D, len(block))
                         if target[block[k]] < i + D]
                assert len(left) == len(right)
                dest = list(range(len(block)))
                for j, k in zip(left, right):
                    dest[j], dest[k] = dest[k], dest[j]
            pieces.append((i, compare_layers(dest)))
        for _ in range(step * 2):
            for i, layers in pieces:
                for j in next(layers, ()):
                    state[i + j], state[i + j + 1] = state[i + j + 1], state[i + j]
            yield state[:]
    assert state == finish


def check_sorting():
    ncases = 0
    for m in range(1, 13):
        for binary in product((0, 1), repeat=m):
            keys = list(binary)
            list(compare_layers(keys))
            ncases += 1
    print(f"F2 binary sorting: {ncases} words through length 12")
    rng = random.Random(20261227)
    cases = 0
    for Q in (2, 4, 8):
        M = 2 * Q + 1
        D = (Q + 2) * M
        B = 32 * Q
        assert 10 * (Q + 2) + 2 <= B
        for _ in range(4):
            count = 5 * D + rng.randrange(D)
            start = list(range(count))
            rng.shuffle(start)
            dest = start[:]
            # Shuffle inside randomly shifted intervals of D positions, then
            # apply one disjoint swap phase. The resulting displacement is ≤D.
            shift = rng.randrange(1, D)
            for left in range(shift - D, count, D):
                a, b = max(0, left), min(count, left + D)
                chunk = dest[a:b]
                rng.shuffle(chunk)
                dest[a:b] = chunk
            for j in range(0, count - 1, 2):
                if rng.getrandbits(1):
                    dest[j], dest[j + 1] = dest[j + 1], dest[j]
            last = {tag: i for i, tag in enumerate(start)}
            kept = 0
            for layer, state in enumerate(route(start, dest, D), 1):
                if layer % M == 0:
                    assert max(abs(last[tag] - i) for i, tag in enumerate(state)) <= M
                    last = {tag: i for i, tag in enumerate(state)}
                    kept += 1
            assert state == dest and kept + 2 <= B
            cases += 1
    print(f"F2 three-phase routes: {cases} bounded permutations, Q=2,4,8")


def check_columns():
    # A complete interval of the F2 construction with A=6, u=1. Two rounds
    # of refinement meet at one endpoint of higher B-adic valuation.
    B, Q = 64, 2
    M, D = 2 * Q + 1, (2 * Q + 1) * (Q + 2)
    n = 128
    masks = [(), (1,), (2, 1), (4, 3)]
    a = [0, 1, 2, 3]
    s = [1 << j for j in a]
    R = [order(j, masks[j]) for j in a]

    def perm(level, blocks):
        result = [-1] * n
        z = s[level]
        for index, original in enumerate(blocks):
            for digit, val in enumerate(R[level]):
                result[original * z + digit] = index * z + val
        assert sorted(result) == list(range(n))
        return result

    def rounded(level, endpoint):
        z = s[level]
        blocks = list(range(n // z))
        blocks.sort(key=lambda k: min(endpoint[z * k:z * (k + 1)]))
        rounded_perm = perm(level, blocks)
        assert distance(rounded_perm, endpoint) <= M * z
        return blocks

    def distance(left, right):
        return max(abs(a - b) for a, b in zip(left, right))

    lo, hi = B**3 - B**2, B**3
    columns = {lo: perm(2, range(n // s[2])), hi: perm(3, range(n // s[3]))}

    def fill(left, i):
        step = B ** i
        right = left + B * step
        assert distance(columns[left], columns[right]) <= M * s[i + 1]
        start, end = rounded(i, columns[left]), rounded(i, columns[right])
        orders = [perm(i, start)]
        for k, state in enumerate(route(start, end, D), 1):
            if k % M == 0:
                orders.append(perm(i, state))
        assert len(orders) <= B - 1
        orders += [orders[-1]] * (B - 1 - len(orders))
        for k, value in enumerate(orders, 1):
            columns[left + k * step] = value
        if i > 0:
            for point in range(left, right, step):
                fill(point, i - 1)
    fill(lo, 1)
    assert len(columns) == hi - lo + 1
    max_jump = max_bit = 0
    for x in range(lo, hi + 1):
        i, v = 0, x
        while v % B == 0:
            i += 1
            v //= B
        for mask in masks[i]:
            max_bit = max(max_bit, max(abs(columns[x][j] - columns[x][j ^ mask])
                                       for j in range(n)))
        if x > lo:
            max_jump = max(max_jump, distance(columns[x - 1], columns[x]))
    assert max_bit <= 2 * Q - 1 and max_jump <= M
    print(f"F2 interval: {len(columns)} columns x {n} heights, "
          f"max spatial displacement {max_jump}/{M}, max bit displacement "
          f"{max_bit}/{2 * Q - 1}")


if __name__ == '__main__':
    count = 0
    for d in range(1, 6):
        for k in (1, 2, 3):
            for choices in combinations(range(1, 1 << d), k):
                order(d, choices)
                count += 1
    print(f"F1 mask orders and all lower subblocks: {count} lists")
    check_sorting()
    check_columns()
    print("All stated integer placement and routing checks passed.")
