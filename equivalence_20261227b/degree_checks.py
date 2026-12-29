"""Exact finite routing check for degree_sparse.md, Sections 5 through 7.

The inputs are arbitrary compatible integer rows.  This exercises signs,
coincident source and target copies, two-sided splitting and terminal paths.
It does not test infinite bounds or construct a probability chain.
"""
from collections import defaultdict, deque
from itertools import accumulate


def run():
    rows = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1),
            (2, -1, 0, 0), (0, 0, 3, -2), (2, -1, 3, -2),
            (1, 3, 0, 0), (0, 0, -1, 4), (1, 3, -1, 4)]
    split = {4: [(0, 2), (1, -1)], 5: [(2, 3), (3, -2)],
             6: [(4, 1), (5, 1)], 7: [(0, 1), (1, 3)],
             8: [(2, -1), (3, 4)], 9: [(7, 1), (8, 1)]}
    n = len(rows)
    count = [1201 + (137 * j) % 991 for j in range(n)]
    start = list(accumulate(count, initial=0))
    copies = [range(start[j], start[j + 1]) for j in range(n)]
    types = [j for j in range(n) for _ in copies[j]]
    f = [rows[j] for j in types]
    size = len(f)
    # W is symmetric, so F^T G is symmetric even for unequal multiplicities.
    w = defaultdict(int)
    for i in range(n):
        w[i, i] = 2 - i
        j = (i + 1) % n
        w[i, j] = w[j, i] = (-1)**i * (1 + i)
    w[6, 9] = w[9, 6] = -7
    targets = [tuple(sum(w[i, j] * count[j] * rows[j][k] for j in range(n))
                     for k in range(4)) for i in range(n)]
    matrix = [defaultdict(int) for _ in f]

    def edge(a, b, value):
        matrix[a][b] += value
        matrix[b][a] += value

    def verify(pending):
        residual = [list(targets[i]) for i in types]
        for a, neighbors in enumerate(matrix):
            for b, val in neighbors.items():
                assert val == matrix[b][a]
                for k, x in enumerate(f[b]):
                    residual[a][k] -= val * x
        for a, b, val in pending:
            for k, x in enumerate(f[b]):
                residual[a][k] -= val * x
        assert all(not any(r) for r in residual)

    used = [0] * n
    demands = deque()
    for (i, j), weight in w.items():
        if not weight:
            continue
        c = count[j] * weight
        for l, a in enumerate(copies[i], start=1):
            b = copies[j][used[j] % count[j]]
            used[j] += 1
            edge(a, b, l * c)
            if l < count[i]:
                edge(a + 1, b, -l * c)
        demands.append((b, copies[i][0], -count[i] * c))
    verify(demands)
    first_count = len(demands)
    reserved = {a for a, _, _ in demands}
    free = [iter(a for a in group if a not in reserved) for group in copies]
    terminal = []
    while demands:
        a, b, val = demands.popleft()
        i, j = types[a], types[b]
        if max(i, j) < 4:
            terminal.append((a, b, val))
            continue
        for j2, scalar in split.get(j, [(j, 1)]):
            z = next(free[j2])
            edge(a, z, val * scalar)
            demands.append((z, a, -val * scalar))
    verify(terminal)
    by_type = defaultdict(lambda: defaultdict(int))
    for a, b, val in terminal:
        by_type[types[a], types[b]][a] += val
    for i in range(4):
        for a, value in by_type[i, i].items():
            matrix[a][a] += value
        for j in range(i + 1, 4):
            left, right = by_type[i, j], by_type[j, i]
            assert sum(left.values()) == sum(right.values())
            while len(left) < len(right):
                left[next(free[i])] = 0
            while len(right) < len(left):
                right[next(free[j])] = 0
            path = [a for pair in zip(left, right) for a in pair]
            balance = 0
            for k, a in enumerate(path):
                balance = (left if k % 2 == 0 else right)[a] - balance
                if k + 1 < len(path):
                    edge(a, path[k + 1], balance)
            assert balance == 0
    verify([])
    width = max(sum(bool(x) for x in r.values()) for r in matrix)
    print(f"Exact integer routing: {size} copies, {first_count} transpose "
          f"demands, {len(terminal)} terminal demands, maximum row size "
          f"{width}. All three residual checks passed.")


if __name__ == "__main__":
    run()
