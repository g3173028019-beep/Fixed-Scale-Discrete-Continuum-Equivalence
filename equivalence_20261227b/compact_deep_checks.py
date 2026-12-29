"""Finite checks on CI2, CI7, the CR8 flow and the CE5 forward cone."""
from collections import defaultdict
from fractions import Fraction
import numpy as np


def angle(t):
    return np.pi * (1 - 4*np.abs(np.mod(t, 1) - 0.5))


def check_figure():
    t = np.arange(1024) / 1024
    worst, minimum, count = 0., np.inf, 0
    for w in np.arange(0, 1, 1/16):
        for u in np.arange(0, 1.01, 1/16):
            a = np.pi * min(1., 5*u, 5*(1-u))
            theta = (1-u)*angle(t) + u*angle(t+w) + a*np.cos(4*np.pi*t)
            assert np.ptp(theta) > np.pi
            v = np.column_stack((np.cos(theta), np.sin(theta)))
            lam = np.zeros(2)
            for _ in range(32):
                density = np.exp(v @ lam)
                tangent = v * density[:, None]
                grad = tangent.mean(axis=0)
                if np.linalg.norm(grad) < 1e-12:
                    break
                lam -= np.linalg.solve(tangent.T @ v / len(t), grad)
            worst = max(worst, np.linalg.norm(grad))
            minimum = min(minimum, np.min(density))
            if u in (0., 1.):
                assert np.linalg.norm(lam) < 1e-10
            count += 1
    assert worst < 1e-12 and minimum > 0
    print("CI2", count, "deformations, maximum gradient", worst, "minimum density", minimum)
    m = 1024
    def taper(j):
        if j in (0, 1):
            return 1
        return Fraction(2*(m-j), m-2) if 2 <= j <= m else 0
    assert all(taper(j+2)-taper(j) == 1 for j in (-2, -1, 0))
    assert min(taper(j+2)-taper(j) for j in range(-5,m+2)) == -Fraction(4,m-2)
    assert 2.02*np.exp(1/25)/(9/20) < 4.7


def check_flow():
    r = 16
    rng = np.random.default_rng(473)
    charges = {}
    for label in (0, 1):
        for y in range(-r, r+1, label+1):
            charges[label,y] = (rng.normal(size=(3,3)) +
                                1j*rng.normal(size=(3,3))) / 16.**abs(y)
    charges[0, 0] -= sum(charges.values())
    flows = defaultdict(lambda: np.zeros((3,3), complex))
    for (label,y), charge in charges.items():
        if label:
            flows[y,y] -= charge
        while y:
            z = y - (1 if y>0 else -1)
            bridge = y if y % 2 == 0 else z
            flows[y,bridge] += charge
            flows[z,bridge] -= charge
            y = z
    for (y,b), matrix in flows.items():
        assert abs(y-b) <= 1
        assert np.linalg.norm(matrix)*16.**abs(y) < 500
    worst = 0.
    for (label,y), charge in charges.items():
        values = [matrix if label == 0 else matrix.conj().T
                  for pair,matrix in flows.items() if pair[label] == y]
        target = charge if label == 0 else -charge.conj().T
        worst = max(worst, np.linalg.norm(sum(values)-target)*16.**abs(y))
    assert worst < 1e-10
    print("CR8", len(charges), "charges, weighted total residual", worst)


def check_cone():
    support = {(0,0)}
    for length in range(1, 33):
        support = {(v+s,w+length*s) for v,w in support for s in (-1,0,1)}
        if length % 2 == 0:
            t = length//2
            assert all((0,j) in support for j in range(-t*t,t*t+1))
    for t in range(1, 32):
        pairs = [(t+i, 2*t+i, 3*t+2*i) for i in range(1, t+1)]
        assert len({j for triple in pairs for j in triple}) == 3*t
        assert all(a+b == c for a,b,c in pairs)
    print("CE5 zero-endpoint weighted ranges through t=16, displacement schedules to t=31")


def check_currents():
    # Integer component formulas used by CE10 and CE16.
    rng = np.random.default_rng(4173)
    def multiply(x, y):
        b, v, w = x
        c, u, z = y
        return b+c, v+u, w+z+c*v
    cases = 0
    for d in range(1, 5):
        signs = np.vstack([np.eye(d, dtype=int), -np.eye(d, dtype=int),
                           np.zeros((1, d), dtype=int)])
        for _ in range(16):
            b = int(rng.integers(-100, 101))
            v, w = rng.integers(-100, 101, size=(2,d))
            start = b, v, w
            a = paired = start
            steps = [signs[-1], *signs[rng.integers(len(signs), size=32)]]
            steps += [-s for s in steps[1:]] + [signs[-1]]
            displacement = np.zeros(d, int)
            moment = np.zeros(d, int)
            for k, s in enumerate(steps[1:]):
                nxt = multiply((1,s,s), a)
                if k:
                    predicted = (2*(moment-k*steps[k]) + k*steps[k]
                                 + (k+1)*s + b*(steps[k]+s))
                    assert np.array_equal(nxt[2]-paired[2], predicted)
                    assert np.array_equal(nxt[1]-paired[1], steps[k]+s)
                    assert nxt[0]-paired[0] == 2*k+1
                    cases += 1
                paired = multiply((-1, steps[k], np.zeros(d,int)), paired)
                displacement += s
                moment += (k+1)*s
                a = nxt
            assert not np.any(displacement)
            assert np.array_equal(a[1], paired[1])
            assert np.array_equal(a[2]-w, moment)
            assert np.array_equal(w-paired[2], moment)
    print("CE10", cases, "edge gap tests, 64 terminal midpoint tests")


if __name__ == "__main__":
    check_figure()
    check_flow()
    check_cone()
    check_currents()
