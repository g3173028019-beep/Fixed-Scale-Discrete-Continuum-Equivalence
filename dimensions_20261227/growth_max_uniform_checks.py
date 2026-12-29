"""Finite diagnostics for GU, GUS, and the local denominator witness."""

from fractions import Fraction
from itertools import product
from math import isqrt
import os

for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"

import numpy as np


def check_phase_rule():
    M, K, J = 192, 37, 2
    t = (np.indices((M, M)).reshape(2, -1).T / M)
    x, y = t.T
    q, r = np.maximum(0, 2*t-1).T
    b00 = 1-np.maximum(q, r)
    b10 = np.maximum(0, q-r)
    b01 = np.maximum(0, r-q)
    b11 = np.minimum(q, r)
    denom = b00 + 0.5*b10 + 2*b01 + b11
    assert np.max(abs(b00+b10+b01+b11-1)) < 1e-14
    def mask(i):
        ok = ((8*x >= i) & (8*x < i+1) & (8*y >= 1) & (8*y < 2))
        return (16/3)*ok*(1-np.cos(16*np.pi*x))*(1-np.cos(16*np.pi*y))
    h0, h1 = mask(1), mask(2)
    assert abs(np.mean(h0*h0)-1) < 1e-12 and abs(np.mean(h0)-2/(3*8)) < 1e-12
    weights = np.column_stack([np.ones(len(x)), q, b00*b10/denom, b01*b11/denom,
                               b00*b00/denom, h0, h0*h0, h1, h1*h1])
    W = np.linalg.qr(weights)[0] * M
    psi = x*(1-x)*y*(1-y)
    base = 2*np.pi*K*x
    jac_columns = np.column_stack([W * (psi * trig(j*base))[:, None]
                                   for j in range(1, J+1) for trig in (np.cos, np.sin)])
    coeff = np.zeros(jac_columns.shape[1])
    for iteration in range(10):
        phase = base + jac_columns@coeff
        rows, factors = [], []
        for j in range(1, J+1):
            cs, sn = np.cos(j*phase), np.sin(j*phase)
            rows.extend([W.T @ cs, W.T @ sn])
            factors.extend([(W * (-j*sn)[:, None]).T, (W * (j*cs)[:, None]).T])
        residual = np.concatenate(rows)/len(x)
        err = np.max(abs(residual))
        if iteration == 0:
            initial = err
        if err < 4e-13:
            break
        jac = np.vstack(factors)@jac_columns/len(x)
        coeff -= np.linalg.solve(jac, residual)
    tests = weights.T@np.exp(1j*phase[:, None]*np.arange(1, J+1))/len(x)
    residual = np.max(abs(tests))
    assert residual < 1e-11 and initial > 1e-8
    print(f"GUS1 2D weighted phase: M={M}, weights={W.shape[1]}, harmonics={J}, Newton steps={iteration}, initial={initial:.3g}, final={residual:.3g}")


def check_threshold_motion():
    # Finite periodic test of spatial interpolation only. The full operator
    # also has a countable list of Fourier channels, absent in this diagnostic.
    size, m = 8, 4
    X = np.arange(size)
    law = 0.5**np.minimum(X, size-X)
    law /= law.sum()
    D = np.zeros((size, size))
    for x in X:
        for y in ((x+1) % size, (x-1) % size):
            D[x, y] = 0.25 * min(1, law[y]/law[x])
        D[x, x] = 1-D[x].sum()
    mu = np.kron(law, law)
    K = np.kron(D, D)
    K3 = np.linalg.matrix_power(K, 3)
    coords = np.indices((size*m, size*m)).reshape(2, -1).T
    y, t = coords // m, coords % m
    q = np.maximum(0, 2*t-m)
    Ts = []
    for i in range(m):
        dest = (y + (q > i)) % size
        dest = size*dest[:, 0]+dest[:, 1]
        T = np.zeros((size**2, len(y)))
        T[dest, np.arange(len(y))] = 1/m**2
        assert np.max(abs(T.sum(axis=1)-1)) == 0
        Ts.append(T)
    T = sum(Ts)/m
    pi = mu@T
    def weighted(T, K):
        return ((T.T * mu) @ K @ T)/pi[:, None]
    B = weighted(T, K)
    shared = sum(weighted(Tu, K3) for Tu in Ts)/m
    for mat in (B, shared):
        assert np.max(abs(mat.sum(axis=1)-1)) < 1e-13
        flows = pi[:, None]*mat
        assert np.max(abs(flows-flows.T)) < 1e-14
    assert shared[B>0].min() > 0
    # All periodic functions have identical mean output with either motion.
    modes = np.exp((2j*np.pi/m)*(t[:, 0, None]*np.arange(m)[None, :]))
    # A zero-mean variation supported inside the fixed membership region of
    # one cell can vary from cell to cell.
    inside = np.all(q==0, axis=1)
    sparse = np.zeros(len(y))
    sparse[inside] = (1+np.sum(y[inside], axis=1))*(t[inside, 0]-1)
    modes = np.column_stack([modes, sparse])
    diff = np.max(abs((shared-B)@modes))
    assert diff < 1e-12
    print(f"GUS2 periodic threshold: sites={len(y)}, B edges={np.count_nonzero(B)}, shared edges={np.count_nonzero(shared)}, equal-action residual={diff:.3g}")


def check_signed_edge_polynomials():
    # Four independent root variables for two shared edges plus one low,
    # three independent high variables and the common amplitude variable.
    roots = np.array([1, 1j, -1, -1j])
    phases = roots[np.indices((4,)*7).reshape(7, -1)]
    low, s0, s1, s2, e1, e2, common = phases
    # Order v=(-1,10), m=(0,10), w=(1,10), so v is negative and m,w positive.
    a = 1/16
    v = np.sqrt(1-a)*s0 + np.sqrt(a)*e1
    m = np.sqrt(1-2*a)*s1 + np.sqrt(a)*(low*e1+e2)
    w = np.sqrt(1-a)*s2 + np.sqrt(a)*low*e2
    values = np.array([low, v, m, w, low.conjugate(), v.conjugate(), m.conjugate(), w.conjugate()])
    gram = values@values.conjugate().T/values.shape[1]
    assert np.max(abs(gram-np.eye(8))) < 1e-13
    assert abs(np.mean(low*v*m.conjugate())-a)<1e-13
    assert abs(np.mean(low*m*w.conjugate())-a)<1e-13
    eps = 1/8
    c = ((1+eps**2)**1.5-1)/(2*eps**2)
    kappa = (1-c)**1.5*eps**3/(1+eps**2)**1.5
    def amplitude(V, Z=common):
        return (1+eps*(np.sqrt(c)*Z+np.sqrt(1-c)*V))/np.sqrt(1+eps**2)
    A, V, M, W = amplitude(low), amplitude(v, common.conjugate()), amplitude(m), amplitude(w)
    residual = max(abs(np.mean(A*V*M.conjugate())-1-kappa*a), abs(np.mean(A*M*W.conjugate())-1-kappa*a))
    assert residual < 1e-13
    print(f"GUS edge phases: {values.shape[1]} outcomes, 2 signed adjacent resonances, max residual={residual:.3g}")


def check_dyadic_masses():
    levels = 8
    pairs = []
    for l in range(levels):
        t = Fraction(1, 2**(2**l+1))
        A, B = (1-t*t)/(1+t*t), 2*t/(1+t*t)
        assert A*A+B*B == 1
        pairs.append((A,B))
    masses = {}
    for x in range(-2**levels, 2**levels):
        j = x if x>=0 else -x-1
        value = Fraction(1)
        for l, (A,B) in enumerate(pairs):
            if (j >> l) & 1:
                value *= (B/A)**2
        masses[x] = value
    tests = 0
    for k in range(levels+1):
        width = 2**k
        for lo in range(-2**levels, 2**levels, width):
            j = lo if lo>=0 else -lo-1
            root = Fraction(1)
            for l, (A,B) in enumerate(pairs):
                if l<k:
                    root /= A
                elif (j>>l)&1:
                    root *= B/A
            total = sum(masses[x] for x in range(lo,lo+width))
            assert total == root**2
            assert isqrt(total.numerator)**2 == total.numerator
            assert isqrt(total.denominator)**2 == total.denominator
            tests += 1
    for k in range(1, 101):
        power = sum(j*j for j in range(1,k+1))+sum(j*j for j in range(k))
        assert 3*power==2*k**3+k
        assert (power+4*k-1)//(4*k)==(2*k*k+1+11)//12
    print(f"GU5 exact rational aligned intervals={tests}, balanced word exponents and denominator ceilings=100")


def check_slab():
    # Finite propagation of vector-valued null data to a slab, using a skew
    # rational stencil with a unique exposed move. Coefficients sum to one.
    S = [(-2,-1), (-1,1), (0,0), (1,-1), (2,1)]
    h = lambda x: 3*x[0]+x[1]
    exposed = max(S, key=h)
    height = h(exposed)
    assert sum(h(u)==height for u in S) == 1
    known = {}
    def resolve(x):
        if x in known:
            return known[x]
        if abs(h(x)) <= height:
            known[x] = {x:Fraction(1)}
            return known[x]
        direction = 1 if h(x)>0 else -1
        jump = tuple(direction*a for a in exposed)
        out = {}
        for move in S:
            if move==jump:
                continue
            y = tuple(a-b+c for a,b,c in zip(x,jump,move))
            assert abs(h(y)) < abs(h(x))
            for z, v in resolve(y).items():
                out[z] = out.get(z,0)-v
        known[x] = out
        return out
    for x in product(range(-14,15), repeat=2):
        out = resolve(x)
        assert all(abs(h(y))<=height for y in out)
        assert all(max(abs(a-b) for a,b in zip(x,y))<=4*abs(h(x)) for y in out)
    print(f"GU6 exact propagation: 841 target points, {len(known)} total subproblems")


if __name__ == "__main__":
    check_phase_rule()
    check_threshold_motion()
    check_signed_edge_polynomials()
    check_dyadic_masses()
    check_slab()
