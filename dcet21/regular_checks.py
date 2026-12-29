"""Finite checks of the dyadic interpolation and the tagged parity construction.
Run with Python 3. These checks use only integer arithmetic.
"""
from functools import lru_cache
from itertools import product


@lru_cache(None)
def residue(k, shifted):
    return sum(1 << i for i in range(0, k, 2)) if shifted else 0


def lower(x, k, shifted):
    a = residue(k, shifted)
    return a + ((x - a) // (1 << k)) * (1 << k)


@lru_cache(None)
def marks(b, v, shifted):
    p, q = b + v, b - v
    if not shifted:
        assert p >= 0 and q >= 0
    h = offset = 0
    for k in range(20):
        s = 1 << k
        p0, q0 = lower(p, k, shifted), lower(q, k, shifted)
        p1, q1 = lower(p, k + 1, shifted), lower(q, k + 1, shifted)
        assert (p0-q0) % 2 == (p1-q1) % 2 == (p1+q1) % 2 == 0
        h += (p1+q1)//2 * ((p0-q0)//2 - (p1-q1)//2)
        offset += (p0 + q0 - 2*lower(0, k, shifted))*s
    assert p1 == q1 == lower(0, 20, shifted)
    if not shifted:
        assert offset >= 0
    return h, offset, h-20*offset, h+20*offset


def check_staircase(shifted):
    pairs = [(b, v) for b, v in product(range(-48,49), repeat=2)
             if shifted or b >= abs(v)]
    edges = windows = 0
    smallest_margin = 10**10
    for b, v in pairs:
        h, off, lo, hi = marks(b, v, shifted)
        for step in (-1, 0, 1):
            _, _, lo1, hi1 = marks(b+1, v+step, shifted)
            delta = (b+1)*step
            margin = min(hi1-hi-delta, lo+delta-lo1)
            assert margin >= 0
            smallest_margin = min(smallest_margin, margin)
            edges += 1
        for db, dv in product((-8,-3,-1,0,1,4,7), repeat=2):
            if not shifted and b+db < abs(v+dv):
                continue
            h1, off1, lo1, hi1 = marks(b+db, v+dv, shifted)
            k = next(k for k in range(20) if all(
                lower(b+db+u*(v+dv), k, shifted) == lower(b+u*v, k, shifted)
                for u in (-1,1)))
            scale2 = 4**k
            assert abs(h1-h-b*dv) <= 4*scale2
            assert abs(off1-off) <= 2*scale2
            assert abs(lo1-lo-b*dv) <= 44*scale2
            assert abs(hi1-hi-b*dv) <= 44*scale2
            windows += 1
    print("RW", "shifted" if shifted else "cone",
          "edges", edges, "pairs", windows, "minimum margin", smallest_margin)


def check_parity():
    # A folding map Z -> Z with zero total degree modulo two.
    # Over a target edge far from the origin, the two tagged lifts each survive.
    tests = 0
    for radius in range(1, 18):
        for y in range(1, 88):
            candidates = [x for x in range(-130, 131)
                          if abs(abs(x)-y) <= radius
                          and abs(abs(x)-y-1) <= radius]
            components = []
            for x in candidates:
                if not components or x > components[-1][-1]+1:
                    components.append([])
                components[-1].append(x)
            tags = [sum(a in part and b in part
                        for a, b in [(y,y+1),(-y,-y-1)]) % 2
                    for part in components]
            assert sum(tags) % 2 == 0
            assert tags == ([0] if y+1 <= radius else [1,1])
            tests += 1
    print("RG", tests, "folded-edge degree parity tests")


if __name__ == "__main__":
    check_staircase(False)
    check_staircase(True)
    check_parity()
