"""F5 and F7. Finite checks using mpmath interval arithmetic.

The equations defining the rule are exact. Interval computations check strict
signs and margins, not exact equalities inferred from small residuals.
No matrix of order N**4*h is assembled.
"""
from itertools import permutations, product
from math import inf, nextafter, prod

from mpmath import iv


iv.dps = 60
N, h, d, m = 64, 8, 4, 5
theta = 2 * iv.pi / N
beta = iv.exp(-theta**2 / 4)
offsets = [2 * (y // 2) - 3 + (-8 if y % 2 == 0 else 8) for y in range(h)]
shifts = sorted({0, *(offsets[(i + t) % h] - offsets[i]
                           for i in range(h) for t in (-1, 1))})
az = tuple(range(-2, 3))
signed_permutations = [
    ((-1) ** sum(a > b for i, a in enumerate(p) for b in p[i+1:]), p)
    for p in permutations(range(5))
]


def determinant(cols):
    return sum(sign * prod(col[i] for i, col in zip(p, cols))
               for sign, p in signed_permutations)


def cramer(s):
    # Five real interpolation equations for z=-2,...,2 and j=0,1,2.
    a = [theta * (z + iv.mpf(s) / 256) for z in az]
    cols = [[1, iv.cos(x), iv.sin(x), iv.cos(2*x), iv.sin(2*x)] for x in a]
    rhs = [1, beta, 0, beta**4, 0]
    det = determinant(cols)
    assert abs(det) > iv.mpf("1e-12")
    return [determinant(cols[:i] + [rhs] + cols[i+1:]) / det
            for i in range(5)]


q = {s: cramer(s) for s in shifts}
assert all(u > 0 for qs in q.values() for u in qs)
assert all(0 in a-b for s in shifts for a, b in zip(q[s], q[-s][::-1]))
# The exact reflection identity also follows from nonsingularity and symmetry.


def symbol(j, s):
    re = sum(u * iv.cos(theta*j*z) for u, z in zip(q[s], az))
    im = sum(u * iv.sin(theta*j*z) for u, z in zip(q[s], az))
    return re, im


def modulus(pair):
    return iv.sqrt(sum(x**2 for x in pair))


def lower(intervals):
    return nextafter(min(float(u.a) for u in intervals), -inf)


def upper(intervals):
    return nextafter(max(float(u.b) for u in intervals), inf)


mins, scalar, shifted_high = [], [], []
for j in range(N // 2 + 1):
    base, im = symbol(j, 0)
    assert 0 in im  # Exactly zero by reflection
    scalar.append(base)
    for s in shifts:
        # Only the first of four base directions has label-dependent shifts.
        # R holds with probability 3/4 and moves by +/-1 with total 1/4.
        absolute = modulus(symbol(j, s))
        mins.append((3*base - absolute)/4)
        if j >= 2:
            shifted_high.append(absolute)


assert all(x > 0 for x in mins)
assert all(x > 0 for x in scalar)
assert all(x < beta for x in shifted_high)
assert all(x > iv.mpf("0.0832") for x in mins)
assert all(x > iv.mpf("0.1665") for x in scalar)
assert all(x < iv.mpf("0.991") for x in shifted_high)
omitted_label = 1 - iv.sin(iv.pi / h)**2 / 2
assert omitted_label < beta and beta**2 < beta
assert len(set(offsets)) == h
assert max(offsets) - min(offsets) < 64
assert min(abs(offsets[y]-offsets[(y+1) % h]) for y in range(h)) >= 10

# Check the frequency bookkeeping of every ordered five-factor tuple.
band = {(0,) * d}
for axis, sign in product(range(d), (-1, 1)):
    band.add(tuple(sign * (i == axis) for i in range(d)))
words = 0
for f in product(band, repeat=m):
    words += 1
    for column in zip(*f):
        assert abs(sum(column[:2])) <= 2 and abs(sum(column[-2:])) <= 2
        total = sum(column)
        assert (total % N == 0) == (total == 0)

print("F5, mpmath interval checks at", iv.dps, "digits")
print("d=4 n=5 N=64 h=8, sites =", N**d*h, "cutoff dimension =", len(band))
print("distinct shift numerators / 256 =", shifts)
print("minimum individual one-axis weight >=", lower(u for qs in q.values() for u in qs))
print("minimum unshifted one-axis symbol >=", lower(scalar))
print("minimum first-axis matrix eigenvalue bound >=", lower(mins))
print("least full eigenvalue bound >", lower([iv.mpf("0.0832")*iv.mpf("0.1665")**3]))
print("maximum absolute one-axis factor (|j|>=2) <=", upper(shifted_high))
print("first omitted label multiplier <=", upper([omitted_label]))
print("largest omitted multiplier bound <=",
      upper(shifted_high + [omitted_label, beta**2]))
print("retention threshold >=", lower([beta]))
print("ordered five-factor frequency lists checked =", words)


def check_subdivision():
    # F7. Construct every hub and interior vertex in fine integer coordinates.
    M, L, H = 8, 8, 32
    hubs = {v for v in product(range(M), repeat=d) if len({x % 2 for x in v}) == 1}
    assert len(hubs) == 512
    points = {tuple(L*a for a in v) for v in hubs}
    signed, edges = [0, 0], 0
    for v in hubs:
        for sig in product((-1, 1), repeat=d):
            w = tuple((a+b) % M for a, b in zip(v, sig))
            assert w in hubs
            if w <= v:
                continue
            edges += 1
            signed[sig[0] == sig[1]] += 1
            for j in range(1, L):
                site = tuple((a*L+b*j) % (M*L) for a, b in zip(v, sig))
                assert site not in points
                points.add(site)
    assert (edges, len(points)) == (4096, 29184)
    assert signed[0] == signed[1]

    # Values on 2e_i and the all-ones vector identify a restricted character.
    def key(v):
        return (*((2*x) % M for x in v), sum(v) % M)

    trivial = key((0,)*d)
    low = {key(v) for v in band} - {trivial}
    assert len(low) == 2*d
    # cos(pi*k/4), expressed as sign times (sqrt(2)/2)**power.
    lookup = [(1,0), (1,1), (0,0), (-1,1), (-1,0), (-1,1), (0,0), (1,1)]
    eig = {}
    for v in product(range(M), repeat=d):
        sign = prod(lookup[x][0] for x in v)
        power = sum(lookup[x][1] for x in v) if sign else 0
        assert eig.setdefault(key(v), (sign, power)) == (sign, power)
    assert len(eig) == len(hubs)
    assert {k for k, t in eig.items() if t == (1, 0)} == {trivial}
    assert {k for k, t in eig.items() if t == (1, 1)} == low
    frequencies = {(0,)*d}
    for _ in range(7):
        frequencies = {tuple(x+y for x, y in zip(u, v)) for u in frequencies for v in band}
    assert all((key(v)==trivial) == (not any(v)) for v in frequencies)
    delta = 2*iv.pi/(M*L)
    gamma = iv.exp(-iv.mpf(1)/H**2)
    eta = (1-gamma)/(1-iv.cos(delta))
    gap = eta*(1-eta)*(1-iv.cos(delta))**2
    assert eta > iv.mpf(1)/8 and eta < iv.mpf(3)/8 and gap > 0
    print("F7, parity subdivision (d,M,L,H)=(4,8,8,32)")
    print("hubs, edges, sites =", len(hubs), edges, len(points))
    print("first multiplicity, frequencies tested through degree 7 =", len(low), len(frequencies))
    print("eta enclosed by", (lower([eta]), upper([eta])))
    print("strict one-gap fourth discrepancy >", lower([gap]))


check_subdivision()
