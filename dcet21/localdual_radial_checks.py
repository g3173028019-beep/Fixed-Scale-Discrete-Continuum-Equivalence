"""Finite diagnostics for the radial bijection in LA2. No network is used."""
from itertools import product
from collections import deque


def inverse_step(r, P, n):
    B = 2**r
    scale = 1
    residue = [0] * r
    carry = P
    bound = max(abs(P), *(abs(x) for x in n))
    while scale <= bound:
        left = carry
        for i in range(r):
            digit = (n[i] // scale) % B
            if ((left >> i) - digit) % 2:
                digit = B - 1 - digit
            residue[i] += digit * scale
            left -= digit << i
        assert left % B == 0
        carry = left // B
        scale *= B
    assert 1 - B <= carry <= 0
    m = [x - scale * ((-carry >> i) & 1) for i, x in enumerate(residue)]
    assert max(abs(x) for x in m) <= scale <= B * max(1, bound)
    assert P == sum(x << i for i, x in enumerate(m))
    for u, v in zip(m, n):
        while max(abs(u), abs(v)) > 1:
            assert u % B in (v % B, B - 1 - v % B)
            u //= B
            v //= B
        assert u % B in (v % B, B - 1 - v % B)
    return m


def neighbors(x):
    for d in (-1, 0, 1):
        for e in (-1, 0, 1):
            if d or e:
                yield x[0] + d, x[1] + e


def ordered_vertices(points, u, v):
    parent = {u: None}
    todo = deque([u])
    while todo:
        a = todo.popleft()
        for b in neighbors(a):
            if b in points and b not in parent:
                parent[b] = a
                todo.append(b)
    assert len(parent) == len(points)
    path = [v]
    while path[-1] != u:
        path.append(parent[path[-1]])
    path.reverse()
    backbone = set(path)
    children = {a: [] for a in points}
    for x, y in parent.items():
        if x not in backbone:
            children[y].append(x)
    def order(a):
        events = [(a, 0, False)]
        output = []
        while events:
            b, depth, exiting = events.pop()
            if (depth % 2 == 1) == exiting:
                output.append(b)
            if not exiting:
                events.append((b, depth, True))
                events.extend((child, depth+1, False) for child in children[b])
        return output
    result = []
    for a in path:
        chunk = order(a)
        if a == v:
            chunk.reverse()
        result.extend(chunk)
    assert result[0] == u and result[-1] == v
    assert len(result) == len(points) and set(result) == points
    jumps = [max(abs(a-c), abs(b-d)) for (a,b), (c,d) in zip(result, result[1:])]
    assert max(jumps) <= 3
    return max(jumps)


def upper_cross(B, h):
    pairs = [(0,0)]
    for j in range(h):
        pairs = [(B*u+k, B*v+l) for u,v in pairs for k in range(B)
                 for l in (k, B-1-k)]
    cut = B**h//2
    return {(x,v) for u,v in pairs if u<cut and v<cut for x in (u,-u-1)}


if __name__ == "__main__":
    for r, height in [(1,7), (2,5), (3,4), (4,3), (5,3)]:
        B = 2**r
        u0 = upper_cross(B,height-1)
        u1 = upper_cross(B,height)
        assert len(u0)*2 == (2*B)**(height-1)
        assert len(u1)*2 == (2*B)**height
        assert u0 <= u1
        lo, hi = B**(height-1)//2, B**height//2
        j = ordered_vertices(u1-u0,(lo,lo),(hi-1,hi-1))
        print("LA2 rank", r, "upper shell", len(u1-u0), "max jump", j)
    for r, a in [(1,22), (2,13), (3,5), (4,3), (5,2)]:
        count = 0
        for numbers in product(range(-a,a+1), repeat=r+1):
            inverse_step(r, numbers[0],numbers[1:])
            count += 1
        print("LA2 inverse rank", r, "checks", count)
