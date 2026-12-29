"""Finite diagnostics for FP1--FP5. No infinite model is truncated and called a proof."""
from fractions import Fraction as F
from itertools import product
from math import prod, log, exp

import numpy as np
import sympy as sy


def odd_sums():
    a = {0}
    for t in range(1, 65):
        a = {j+k*(2*t-1) for j in a for k in (-1, 0, 1)}
        assert a == set(range(-t*t, t*t+1))
    print("FP1 zero-endpoint signed sums complete through t=64")


def interpolation():
    # Q(p)=log(2)*|p|^2 gives z_i=4**(-p_i).
    # k=2, t=4. Cubes of radius 4 at (0,0) and (9,0).
    y = list(range(-4, 5))
    x = y + list(range(5, 14))

    def cardinal(points, target, v):
        a, z = F(4)**(-target), F(4)**(-v)
        # Mark 18 distinct nodes in x. Center polynomial support at -8,
        # giving exponents in [-8,9], within the loop budget [-16,16].
        return (z/a)**(-8)*prod((z-F(4)**(-w))/(a-F(4)**(-w))
                                for w in points if w != target)

    # Evaluate both polynomials on the tested frequency differences.
    xb = {(i, p): cardinal(x, i, p) for i in (0, 9) for p in x}
    yb = {p: cardinal(y, 0, p) for p in y}
    V = [(a, b) for a, b in product(range(-2, 3), repeat=2) if abs(a)+abs(b) <= 2]
    tags = list(product((0, 9), V))
    for i, (a, b) in tags:
        for j, (c, d) in tags:
            f = xb[i, j+c-a] * yb[d-b]
            assert f == int((i, a, b) == (j, c, d))
    print("FP1 exact diagonal tests =", len(tags), "restricted inputs =", len(tags))

    # The multiplier matrix in (FP26), up to invertible phase factors.
    axes = [(a, b) for a in range(4) for b in range(4-a)]
    G = sy.Matrix([[sy.Rational(1, 2)**(19*((a-c)**2+(b-d)**2))
                    for a, b in axes] for c, d in axes])
    rank = G.rank()
    assert rank == len(axes)
    print("FP5 exact Gaussian block rank =", rank, "amplified rank =", rank*len(tags))


def prefix_checks():
    for K, h in [(8, 0), (15, 0), (8, 1), (5, 2)]:
        if not h:
            sizes = [min(k, K.bit_length()) for k in range(K+1)]
        else:
            sizes = [h*k+min(k, K-k) for k in range(K+1)]
        counts = np.zeros(2**sizes[-1], dtype=int)
        for k, b in enumerate(sizes):
            assert k == 0 or 0 <= b-sizes[k-1] <= h+1
            blocks = counts.reshape((1 << b, -1))
            if k == 0:
                times = 1
            else:
                times = 2**(h*(k+1))
            for _ in range(times):
                blocks[blocks[:, 0].argmin()] += 1
        assert counts.max() <= 4*2**h+1
        print("FP2 (last stage, hidden digit count) =", (K, h),
              "prefix occupancy <=", counts.max())


def small_and_middle_range(x, y, z, u, j, h, A):
    # d=2. Return the first and second horizontal coordinates and the clock.
    first = j < 2*(h-1)
    size = np.where(first, j//2+1, j-h+2)
    scale = 1 << np.floor(np.log2(np.maximum(size, 1))).astype(int)
    t = np.where(first, j-2*(scale-1), j-scale-h+2)

    def move(a, l):
        c = 2*scale*(a//scale)+scale
        parent = 4*scale*(a//(2*scale))+2*scale
        return c + np.sign(parent-c)*l

    s = np.minimum(t, scale)
    x1 = ((move(x, s)-1)//2) % A
    x2 = ((move(y, s)+u-1)//2) % A
    z1 = np.where(first, ((move(z, np.maximum(0, t-scale))-1)//2) % h,
                  (h-1)//2 + np.rint(np.log2(scale/h)).astype(int))
    return x1, x2, z1


def finite_geometry():
    # h=128, A=256, U=600 exercise three ranges, a non-constant
    # ramp and an integer high part after horizontal wraparound.
    h, A, U = 128, 256, 600
    B = 2+U//A
    assert B**2 <= h//8
    u, v = np.indices((U+1, U+1))
    j = u+v
    t = j-(A+h-2)
    last = t >= 0
    max_delta = [0, 0, 0]
    max_multiplicity = 0
    canonical = None
    for xyz in [(0, 0, 0), (A-1, A-1, h-1), (137, 35, 101)]:
        i1, i2, i3 = small_and_middle_range(*xyz, u, j, h, A)
        i1 = np.where(last, ((A+t-1)//2) % A, i1)
        i2 = np.where(last, ((A+u-1)//2) % A, i2)
        i3 = np.where(last, (h-1)//2+1+np.minimum(t, A)*(t+B*u)//(2*A*A), i3)
        assert [a[0, 0] for a in (i1, i2, i3)] == list(xyz)
        packed = (i1*A+i2)*h+i3
        if canonical is not None:
            assert np.array_equal(packed[last], canonical)
        canonical = packed[last]
        for i, (a, period) in enumerate(zip((i1, i2, i3), (A, A, h))):
            assert 0 <= a.min() <= a.max() < period
            for axis in range(2):
                diff = abs(np.diff(a, axis=axis))
                max_delta[i] = max(max_delta[i], int(np.minimum(diff, period-diff).max()))
        max_multiplicity = max(max_multiplicity,
                               int(np.unique(packed, return_counts=True)[1].max()))
    assert max(max_delta) <= 2
    assert max_multiplicity <= 100
    print("FP3", (U+1)**2, "types per test leaf, cyclic increments", max_delta,
          "maximum multiplicity on each tested leaf", max_multiplicity)


def mass_checks():
    # d=1, n=4. A concrete T=(1,1/A,1/A^2) separates every
    # nonzero integer v with |v|<A^3 modulo A in the sup metric.
    A = 16
    for v in range(1, A**3):
        vals = [F(v, A**j) % A for j in range(3)]
        assert max(min(x, A-x) for x in vals) >= 1
    p = 1/16
    entropy = -p*log(p)-(1-p)*log(1-p)
    union = exp(1+12*entropy)*0.5**(12*15/16-1)
    assert union < 0.1
    print("FP4 high digits separated =", A**3, "permutation failure series ratio <=", union)


if __name__ == "__main__":
    odd_sums()
    interpolation()
    prefix_checks()
    finite_geometry()
    mass_checks()
