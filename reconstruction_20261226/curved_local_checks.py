"""Check the local transition, its small Fourier blocks, and continuum diagnostics.

The finite layer blocks below are assembled from the probabilities of individual
displacements. The circle exponential uses a separate numerical Fourier
collocation and is only a diagnostic. Exact bounds are in curved_local.md.
"""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import cos, log1p, pi, sin, sqrt

import numpy as np
from scipy.linalg import eigvalsh
from scipy.optimize import brentq


X, Y, Z, W, C0, K0, s, eps, qstar = .5, .75, 1.25, 1.125, 1.6, 1.925, .125, 1/16, .12


def exact_bounds():
    t = F(1, 1600)
    # Logarithmic error uniformly for 0 <= v <= 2.
    assert 2*t/(1-2*t) < F(2, 1000)
    Bmin, Bmax, Dmax, Emin, Emax = map(F, ("0.75", "0.752", "1.252", "1.125", "1.127"))
    bmin, bmax = map(F, ("0.182", "0.217"))
    assert F("0.199")-F("0.502")/30 > bmin
    assert F("0.202")+F("0.502")/34 < bmax
    assert Emax*(F("0.085")-bmin**2/Bmax) < F("0.216")**2
    assert Emin*(F("0.085")-bmax**2/Bmin) > F("0.157")**2
    assert Emin*(F("0.12")-bmax**2/Bmin) > F("0.25")**2
    b0, Amax = F("0.202"), F("0.502")
    low = Emax*(F("0.002")+((b0+Amax/34)**2-(b0-Amax/960)**2)/Bmin)
    assert low < F("0.11")**2
    assert Emax*(bmax**2-bmin**2)/Bmin < F("0.021")
    assert F("0.227")**2 + F("0.021") < F("0.270")**2
    assert (Amax+Bmax+Dmax+Emax)/4+(bmax+F("1.188"))/2 < F("1.62")
    assert Dmax*Emax < F("1.188")**2
    # A geometric bound for the tail of the exponential series.
    z = 2*t*F("0.216")
    assert z**3/(6*(1-z)) < F(1, 10**6)*t
    assert F("0.125")**2 * F("0.216")**2 / (2*(1-z)) < F("0.0004")
    assert Amax*(2*(2*F("0.13"))**2+2*F("0.51")) < F("0.58")
    print("Exact rational checks: logarithm, spectral and geometric bounds, covariance brackets.")


def layer_rules(N):
    theta = 2*pi/N
    p = 1+eps*np.cos(theta*np.arange(N))
    avg = (np.roll(p, 1)+np.roll(p, -1))/2
    damp = p + s*(Z-Y)*(avg-p)
    u = s*X
    b = (.2+X/2*(damp-1)/p-u*Y)/(1-u)
    all_rows = []
    for i in range(N):
        row = defaultdict(float)
        for dx, px in ((0, 1-u), (1, u/2), (-1, u/2)):
            if dx == 0:
                yz = [(1, -1, s*b[i]), (1, 0, s*(Y-b[i])), (0, 1, s*(Z-b[i]))]
            else:
                yz = [(1, -1, s*Y), (0, 1, s*(Z-Y))]
            oriented = [(0, 0, 1-sum(val for _, _, val in yz))]
            oriented += [(s0*y, s0*z, v/2) for y, z, v in yz for s0 in (-1, 1)]
            for y, z, pyz in oriented:
                for dw, pw in ((0, 1-s*W), (-1, s*W/2), (1, s*W/2)):
                    row[(dx, y, z, dw)] += px*pyz*pw
        for dz, dw in product((-1, 1), repeat=2):
            row[(0, 0, dz, dw)] += dz*dw*s*qstar/4
        assert abs(sum(row.values())-1) < 2e-15
        assert len(row) == 51 and min(row.values()) > 0
        assert row[(0, 0, 0, 0)] > .5
        cov = sum(val*sin(dz*theta)*sin(dw*theta) for (_, _, dz, dw), val in row.items())
        assert abs(cov-s*qstar*sin(theta)**2) < 1e-17
        all_rows.append(row)
    for i, row in enumerate(all_rows):
        for step, val in row.items():
            reverse = tuple(-k for k in step)
            assert val == all_rows[(i+step[0]) % N][reverse]
    return all_rows, p


def finite_blocks(N):
    theta = 2*pi/N
    t = s*(1-cos(theta))
    rows, p = layer_rules(N)
    spectrum = []
    omitted = []
    for ky, kz, kw in product((-1, 0, 1), repeat=3):
        P = np.zeros((N, N), complex)
        for i, row in enumerate(rows):
            for (dx, dy, dz, dw), val in row.items():
                P[i, (i+dx) % N] += val*np.exp(1j*theta*(dy*ky+dz*kz+dw*kw))
        assert np.max(abs(P-P.T.conj())) < 2e-15
        if ky == kz == 1 and kw == 0:
            assert np.max(abs(P@p-(1-t*C0)*p)) < 2e-15
        entries = (1-eigvalsh(P))/t
        spectrum.extend(entries[entries <= K0])
        omitted.extend(entries[entries > K0])
    expected = [0]+[X, Y, Z, W, C0]*2
    for v, w in ((X, Y), (X, Z), (X, W), (Y, W)):
        expected += [v+w-t*v*w]*4
    assert len(spectrum) == len(expected) == 27
    np.testing.assert_allclose(sorted(spectrum), sorted(expected), atol=1e-10, rtol=0)
    print(f"N={N}: all layers and 27 small transverse sectors checked, "
          f"max retained scaled cost {max(spectrum):.8f}, min omitted there {min(omitted):.8f}.")


def continuum_diagnostic(N, points):
    theta = 2*pi/N
    t = s*(1-cos(theta))
    A, B, D, E, F0, K = [-log1p(-t*v)/t for v in (X, Y, Z, W, C0, K0)]
    x = 2*pi*np.arange(points)/points
    b = (B+D-F0+A*eps*np.cos(x)/(1+eps*np.cos(x)))/2
    rho_min = max(b)**2/B
    frequencies = np.fft.fftfreq(points, 1/points)
    T = A*np.fft.ifft((frequencies**2)[:, None]*np.fft.fft(np.eye(points), axis=0), axis=0).real
    baseline = (1-t*Z)*(1-t*W)
    target = s*qstar*sin(theta)**2

    def eval_sector(rho, sign):
        q = np.sqrt(E*(rho-b*b/B))
        H = T + np.diag(D+E+sign*2*q)
        levels, frame = np.linalg.eigh(H)
        # Subtract a common unit term before differencing the two near-unit heat entries.
        shift = (frame.sum(axis=0)**2) @ np.expm1(-t*levels) / points
        return levels[0], shift

    def covariance(rho):
        return (eval_sector(rho, -1)[1]-eval_sector(rho, 1)[1])/2

    root = brentq(lambda rho: covariance(rho)-target, rho_min+.002, .085, xtol=2e-12)
    end = brentq(lambda rho: eval_sector(rho, -1)[0]-K, .085, .12)
    shifts = [eval_sector(root, sign)[1] for sign in (-1, 1)]
    half_sum_gap = (1-baseline)+sum(shifts)/2
    kappa = half_sum_gap/(4*(1-cos(theta))**2)
    assert 0 < kappa < .0004
    print(f"N={N}: circle diagnostic with {points} modes, rho_min={rho_min:.9f}, "
          f"rho_N={root:.9f}, rho_*={end:.9f}, kappa={kappa:.9g}.")
    return root, end


if __name__ == "__main__":
    exact_bounds()
    for size in (64, 97):
        finite_blocks(size)
        first = continuum_diagnostic(size, 64)
        second = continuum_diagnostic(size, 128)
        np.testing.assert_allclose(first, second, atol=1e-9, rtol=0)
