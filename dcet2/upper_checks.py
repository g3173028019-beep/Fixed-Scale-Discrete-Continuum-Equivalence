"""Finite diagnostics for UF, UD and the product shell identity in UPT."""

from collections import Counter
from itertools import combinations_with_replacement, product
from math import cos, floor, pi, sin


def distance(x, y):
    return max(abs(a - b) for a, b in zip(x, y))


def fold(x):
    x = sorted(x)
    h = len(x)
    if x[-1] == 0:
        return (0,) * (h + 1)
    s = x[-1] ** (1 / (h + 1))
    y = [a / s**h for a in x]
    return tuple(floor(s**h * abs(a - 2 * round(a / 2))) for a in y) + (
        floor(sum(s**i * a for i, a in enumerate(y))),
    )


def test_fold(h, width):
    positions = {x: fold(x) for x in product(range(width), repeat=h)}
    fibres = Counter(positions.values())
    longest = 0
    for x, z in positions.items():
        for i in range(h):
            if x[i] + 1 < width:
                other = x[:i] + (x[i] + 1,) + x[i + 1 :]
                longest = max(longest, distance(z, positions[other]))
        assert max(z) <= h * (1 + max(x)) ** (h / (h + 1)) + 1
    assert longest <= 2 * h + 3
    return len(positions), max(fibres.values()), longest


def triangle(m, t):
    return min(t % (2 * m), 2 * m - t % (2 * m))


def test_delay(r):
    # Three input lines, three rotations. The upper row in each pair is listed.
    n, m, hh, base = 3, 16, 9, 4
    rotations = (2, 1, 2)
    stop = hh + len(rotations) * (m + 1)
    assert base >= max(stop / m, len(rotations))
    # Sorted depth increments affect at most one coded digit at a time.
    assert base ** (r - 1) <= m

    def address(d, k):
        v = d[-1]
        if v <= hh:
            x = k * m + (hh - v if k == n else triangle(m, hh - v))
            y = (hh - v) // m
        elif v == stop:
            x, y = k * m, len(rotations)
        else:
            i, t = divmod(v - hh, m + 1)
            x = k * m + (-1 if k == rotations[i] + 1 else 1) * min(t, m + 1 - t)
            y = i
        y += sum((base**i) * u for i, u in enumerate(d[:-1], 1)) // m
        return (-x, y, *(triangle(m, u) for u in d[:-1]))

    points = {
        (d, k): address(d, k)
        for d in combinations_with_replacement(range(stop + 1), r)
        for k in range(1, n + 1)
    }
    transitions = {hh + i * (m + 1) + m // 2: j for i, j in enumerate(rotations)}
    edges, crossed = 0, 0
    for (d, k), z in points.items():
        for i in range(r):
            if d[i] == stop or (i + 1 < r and d[i] == d[i + 1]):
                continue
            other = d[:i] + (d[i] + 1,) + d[i + 1 :]
            assert distance(z, points[other, k]) <= 1
            edges += 1
            j = transitions.get(d[-1])
            if i == r - 1 and j is not None and k in (j, j + 1):
                assert distance(z, points[other, 2 * j + 1 - k]) <= 1
                crossed += 1
    assert crossed > 0
    return len(points), edges, crossed, max(Counter(points.values()).values())


def test_shells(p=3, w=4):
    # Local levels -1,0,...,w represent low, ordinary shells, and the final tail.
    theta = [0.17 + (pi / 2 - 0.17) * j / w for j in range(w + 1)]
    high = [x for x in product(range(-1, w + 1), repeat=p) if max(x) >= 0]
    rectangles = {}
    for x in high:
        candidates = [
            (j, b)
            for j in range(w + 1)
            for b in range(p)
            if x[b] == j and all(k < j for k in x[:b]) and all(k <= j for k in x[b + 1 :])
        ]
        assert len(candidates) == 1
        rectangles[x] = candidates[0]
    error = 0.0
    for x, y in product(high, repeat=2):
        j, b = rectangles[x]
        k, c = rectangles[y]
        if j >= k + 2:
            assert x[b] >= y[b] + 2
        if k >= j + 2:
            assert y[c] >= x[c] + 2
        u, v = theta[j], theta[k]
        multiplier = 1 + (1 - cos(u - v)) / (sin(u) * sin(v))
        error = max(error, abs(cos(u) * cos(v) + sin(u) * sin(v) * multiplier - 1))
    assert error < 1e-13
    return len(high) ** 2, error


if __name__ == "__main__":
    for h, width in ((1, 10000), (2, 220), (3, 39), (4, 16)):
        print("UF", h, "points, max fibre, max jump", *test_fold(h, width))
    for r in (1, 2, 3):
        print("UD", r, "sorted slots, edges, rotated edges, max fibre", *test_delay(r))
    print("UPT rectangular pairs, max scalar residual", *test_shells())
