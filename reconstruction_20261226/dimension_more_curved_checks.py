"""Symbolic thresholds and numerical 144-site checks for X19."""

from itertools import product

import numpy as np
import sympy as sp


def thresholds():
    m = sp.Symbol("m")
    s = 1/sp.sqrt(5)
    a = (1+5*m**3)/6
    b = 1-a
    u = (sp.sqrt(sp.Rational(9, 5))-1)/2
    v = (sp.sqrt(3+6*s)-1)/2
    assert sp.simplify((a-m).subs(m, u)) == 0
    assert sp.simplify((m-a-s*b).subs(m, v)) == 0
    assert sp.simplify(6*(m-a) - (1-m)*(5*m**2+5*m-1)) == 0
    assert sp.simplify(6*(m-a-s*b) -
                        (1-m)*((5-sp.sqrt(5))*(m**2+m)-(1+sp.sqrt(5)))) == 0
    return float(u), float(v)


def main():
    low, high = thresholds()
    s = 1/np.sqrt(5)
    phi = (1+np.sqrt(5))/2
    v = np.array([np.roll([0, i, j*phi], k)
                  for i, j, k in product((-1, 1), (-1, 1), range(3))]) / np.sqrt(1+phi**2)
    dot = v@v.T
    orbits = [np.isclose(dot, z).astype(float) for z in (1, s, -s, -1)]
    assert np.all(sum(orbits) == 1)
    for mat, size in zip(orbits, (1, 5, 5, 1)):
        assert np.all(mat.sum(axis=1) == size)
        mat /= size
    for i in range(6):
        for j in range(6-i):
            for k in range(6-i-j):
                e = np.asarray([i, j, k])
                expected = 0 if np.any(e % 2) else (
                    1 if e.sum() == 0 else 1/3 if e.sum() == 2 else
                    1/5 if e.max() == 4 else 1/15)
                assert abs(np.prod(v**e, axis=1).mean() - expected) < 1.e-13
    tol = 2.e-11
    for m, mode in [(0.1, "antipodes"), (low, "antipodes"), (low, "incomplete"),
                    (0.5, "two shells"), (high, "nearest"), (0.8, "impossible")]:
        a = (1+5*m**3)/6
        b = 1-a
        if mode == "impossible":
            assert m-a > s*b
            continue
        z = m/2 if mode == "antipodes" else a
        probs = np.array([a+z, b+(m-z)/s, b-(m-z)/s, a-z])/2
        assert min(probs) > -tol
        if mode == "nearest":
            assert abs(probs[2]) < tol and abs(probs[3]) < tol
        if mode == "two shells":
            assert probs[2] > 0 and abs(probs[3]) < tol
        if mode == "antipodes":
            assert probs[3] > 0
        T = sum(p*mat for p, mat in zip(probs, orbits))
        assert np.max(np.abs(T@v - m*v)) < tol
        quad = (v[:, :, None]*v[:, None, :]-np.eye(3)/3).reshape(12, 9)
        assert np.max(np.abs(T@quad - m**3*quad)) < tol
        P = np.kron(T, T)
        assert np.max(np.abs(P.sum(axis=1)-1)) < tol
        eigs = np.linalg.eigvalsh(P)
        assert eigs.min() > -tol
        count = int(np.sum(eigs >= m-tol))
        assert count == (13 if mode == "incomplete" else 7)
        print(f"m={m:.12f}  {mode:<12}  retained={count}")
    print("Thresholds, orbit counts, fifth-degree cubature and matrix checks passed.")


if __name__ == "__main__":
    main()
