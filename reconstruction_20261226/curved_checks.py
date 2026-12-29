"""Exact finite moment tests plus independent numerical checks for curved_gap.md."""

from itertools import combinations, permutations, product
from math import factorial, prod

import numpy as np
import sympy as sp


def tuples_of_degree(k):
    return [(i, j, k-i-j) for i in range(k+1) for j in range(k-i+1)]


def exact_checks():
    q = sp.Rational
    t = sp.Symbol("t")
    symbols = sp.symbols("a b c")
    laws = []
    for s in (-1, 1):
        e2 = q(1, 4) + s / sp.sqrt(240)
        e3 = q(1, 60) + q(s, 75)
        f = t**3 - t**2 + e2*t - e3
        disc = sp.expand(sp.discriminant(f, t))
        assert disc.is_positive
        expected = ((360 + 50*s)*sp.sqrt(15) - (1107+480*s))/90000
        assert sp.simplify(disc - expected) == 0
        laws.append((e2, e3))
    tested, matched = 0, 0
    for k in range(5):
        for p, r in product(tuples_of_degree(k), repeat=2):
            tested += 1
            # Average over two fifth-root phases using integer exponents.
            survives = all((p[i]-r[i]) % 5 == 0 for i in (0, 1))
            assert survives == (p == r)
            if not survives:
                continue
            matched += 1
            poly = sum(prod(x**power for x, power in zip(row, p))
                       for row in permutations(symbols)) / 6
            sym, remainder, definitions = sp.symmetrize(poly, *symbols, formal=True)
            assert remainder == 0
            e1var, e2var, e3var = [pair[0] for pair in definitions]
            avg = sum(sym.subs({e1var: 1, e2var: e2, e3var: e3})
                      for e2, e3 in laws) / 2
            target = q(2 * prod(factorial(j) for j in p), factorial(k+2))
            assert sp.simplify(avg - target) == 0
    a, b = q(12, 5), q(8, 25)
    nu = 12 * (4*a/3 - b)/(a-1-b)
    assert nu == 32
    assert (nu + (nu-12)*b)/(nu-16) == a
    t2, t3, t4 = q(1, 6), q(1, 10), q(1, 15)
    projection_energy = 12*q(4, 5)**2*(t2-q(1, 9))
    e = 16*(t4 - t3/3) - projection_energy
    v = t4 - t2**2 - projection_energy/12
    assert (v, e, e/v) == (q(1, 300), q(8, 75), nu)
    print(f"Exact: {tested} balanced monomials, {matched} surviving moments.")
    print("Exact: root discriminants, projective gap and forced quartic verified.")


def numerical_checks():
    # Build the 300-label update directly from its conditional probabilities.
    states = []
    for sign in (-1, 1):
        e2 = 1/4 + sign / np.sqrt(240)
        e3 = 1/60 + sign/75
        roots = np.roots([1, -1, e2, -e3])
        assert np.isreal(roots).all() and np.min(roots) > 0
        for row, phases in product(permutations(roots), product(range(5), repeat=2)):
            states.append((row, (*phases, 0)))
    a = np.array([r[0] for r in states])
    b = np.array([r[1] for r in states])
    n = len(a)
    assert n == 300

    def resample(probabilities):
        posterior = probabilities.T / probabilities.sum(axis=0)[:, None]
        return probabilities @ posterior

    P = resample(a)/10
    for j, k in combinations(range(3), 2):
        for ell in range(5):
            signal = (2*np.sqrt(a[:, j]*a[:, k])
                      * np.cos(2*np.pi*(b[:, j]-b[:, k]-ell)/5))
            answers = np.column_stack(((1+signal)/2, (1-signal)/2))
            assert answers.min() >= 0
            P += 3/50 * resample(answers)
    alpha = 1/40
    beta = alpha**(8/3)
    assert P.min() > 0
    np.testing.assert_allclose(P.sum(axis=1), 1, atol=1e-13, rtol=0)
    np.testing.assert_allclose(np.linalg.eigvalsh(P),
                               [0]*291 + [alpha]*8 + [1], atol=1e-13, rtol=0)
    # Derive the real matrix basis independently of the update.
    basis = [np.diag([1, -1, 0])/np.sqrt(2), np.diag([1, 1, -2])/np.sqrt(6)]
    for j, k in combinations(range(3), 2):
        for x in (1, 1j):
            A = np.zeros((3, 3), dtype=complex)
            A[j, k], A[k, j] = x, x.conjugate()
            basis.append(A/np.sqrt(2))
    basis = np.array(basis)
    z = np.sqrt(a)*np.exp(2j*np.pi*b/5)
    H = np.sqrt(12)*np.einsum("ni,kij,nj->nk", z.conj(), basis, z).real
    np.testing.assert_allclose(H.T@H/n, np.eye(8), atol=1e-13, rtol=0)
    np.testing.assert_allclose(P@H, alpha*H, atol=1e-13, rtol=0)
    cubic = np.einsum("ni,nj,nk->ijk", H, H, H)/n
    cyclic = np.einsum("iab,jbc,kca->ijk", basis, basis, basis)
    target3 = np.sqrt(12)/5 * (cyclic + cyclic.swapaxes(0, 1))
    np.testing.assert_allclose(cubic, target3, atol=1e-13, rtol=0)
    flat = (H[:, :, None]*H[:, None, :]).reshape(n, -1)
    quartic = (flat.T@flat/n).reshape(8, 8, 8, 8)
    pair = np.einsum("ij,kl->ijkl", np.eye(8), np.eye(8))
    target4 = 4/5 * (pair + pair.swapaxes(1, 2) + pair.swapaxes(1, 3))
    np.testing.assert_allclose(quartic, target4, atol=1e-13, rtol=0)
    # Compute the missing-product projector from a numerical spectral frame.
    first = np.linalg.eigh(P)[1][:, -9:]
    products = (first[:, :, None]*first[:, None, :]).reshape(n, -1)
    residual = products - first@(first.T@products)
    U, s, _ = np.linalg.svd(residual, full_matrices=False)
    assert np.sum(s > 1e-12) == 27
    Pi2 = U[:, :27]@U[:, :27].T
    P2 = P + beta*Pi2
    assert P2.min() > 0
    np.testing.assert_allclose(np.linalg.eigvalsh(P2),
                               [0]*264 + [beta]*27 + [alpha]*8 + [1],
                               atol=1e-13, rtol=0)
    residual2 = flat - (np.ones((n, n)) + H@H.T)@flat/n
    np.testing.assert_allclose(P2@residual2, beta*residual2, atol=1e-13, rtol=0)
    axis_square = a[:, 0]**2
    constant_first = 1/36 + 8*alpha/225
    assert abs(axis_square @ P @ axis_square / n - constant_first) < 1e-13
    assert abs(axis_square @ P2 @ axis_square / n - constant_first - beta/300) < 1e-13
    fifth = np.mean((z[:, 0]*z[:, 2].conj())**5)
    assert abs(fifth.imag) < 1e-13 and fifth.real > 0
    print("Numerical: 300-label probabilities, spectra, tensors and degree-two action verified.")
    print(f"Ranks 9 and 36, min corrected entry {P2.min():.10g}, fifth moment {fifth.real:.10g}.")


if __name__ == "__main__":
    exact_checks()
    numerical_checks()
