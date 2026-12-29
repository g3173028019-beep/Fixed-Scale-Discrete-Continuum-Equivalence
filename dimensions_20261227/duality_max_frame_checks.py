"""Finite checks of the sparse extension and the occupation-space filter."""

from fractions import Fraction
from itertools import product
from math import comb, factorial, sqrt
import platform
import numpy as np
import scipy
from scipy.sparse import coo_matrix


def check_sf():
    # A small exact commutative representation plus two noncommuting hidden
    # directions. Rotation mixes the redundant high rows. No continuum claim
    # is made for the finite physical multiplication table in this check.
    theta = 2 * np.pi * np.arange(5) / 5
    phi = np.column_stack([np.ones_like(theta),
                           np.sqrt(2) * np.cos(theta), np.sqrt(2) * np.sin(theta),
                           np.sqrt(2) * np.cos(2*theta), np.sqrt(2) * np.sin(2*theta)])
    physical = [phi.T @ (phi[:, i, None] * phi) / 5 for i in (1, 2)]
    hidden = [np.diag([1., -1.]), np.array([[0., 1.], [1., 0.]])]
    rng = np.random.default_rng(20261227)
    rotation = np.eye(7)
    rotation[3:, 3:] = np.linalg.qr(rng.normal(size=(4, 4)))[0]

    def extension(i, active):
        mat = np.zeros((7, 7))
        mat[:5, :5] = physical[i]
        if active:
            mat[5:, 5:] = hidden[i]
        return rotation @ mat @ rotation.T
    T = [extension(i, True) for i in (0, 1)]
    C = [extension(i, False) for i in (0, 1)]
    comm = T[0] @ T[1] - T[1] @ T[0]
    W = np.linalg.matrix_power(np.eye(7) - 3 * (comm.T @ comm) / 16, 4)
    Q = rotation[:, :5]
    B = [W @ t @ W for t in T]
    intertwining = max(np.max(abs(B[i] @ Q - Q @ physical[i])) for i in range(2))
    correction = max(np.linalg.norm(B[i] - C[i], 2) for i in range(2))
    assert abs(np.linalg.norm(comm, 2) - 2) < 1e-13
    assert abs(correction - 4**(-8)) < 1e-13
    assert intertwining < 1e-13
    print("SF hidden commutator norm 2, exact target correction 4^-8, "
          f"physical action residual {intertwining:.2g}")

    baseline = []
    for row in phi:
        for signs in product((-1., 1.), repeat=2):
            baseline.append((rotation @ np.concatenate([row, signs]))[1:])
    psi = np.array(baseline)
    C_triples = np.einsum('ap,ai,aj->pij', psi[:, :2], psi, psi) / len(psi)
    assert np.max(abs(C_triples - np.array(C)[:, 1:, 1:])) < 1e-13
    eps = 1 / 8
    common = ((1 + eps**2)**1.5 - 1) / (3 * eps**2)
    kappa = ((1 - common)**1.5 * eps**3) / (1 + eps**2)**1.5
    gram, triple = np.zeros((6, 6)), np.zeros((2, 6, 6))
    hidden_adjust = np.array([b-c for b, c in zip(B, C)])[:, 3:, 3:]
    for signs in product((-1., 1.), repeat=7):
        Z, xi, zeta = signs[0], np.array(signs[1:3]), np.array(signs[3:])
        F = np.einsum('p,pij->ij', xi, hidden_adjust) / kappa
        assert np.linalg.norm(F, 2) < 0.25
        eig, U = np.linalg.eigh(np.eye(4) + F)
        V = np.concatenate([xi, (U * np.sqrt(eig)) @ U.T @ zeta])
        A = ((1 + eps * np.sqrt(common) * Z) * psi
             + eps * np.sqrt(1-common) * V[None, :]) / np.sqrt(1 + eps**2)
        gram += A.T @ A
        triple += np.einsum('ap,ai,aj->pij', A[:, :2], A, A)
    gram_error = np.max(abs(gram / (128*len(psi)) - np.eye(6)))
    triple_error = np.max(abs(triple / (128*len(psi)) - np.array(B)[:, 1:, 1:]))
    assert max(gram_error, triple_error) < 1e-12
    print(f"SF conditional covariance residual {gram_error:.2g}, "
          f"triple residual {triple_error:.2g}")


def occupations(n):
    return [(a, b, n-a-b) for a in range(n + 1) for b in range(n+1-a)]


def size(n):
    return comb(n+2, 2) if n >= 0 else 0


def normalized_maps(n):
    """Bosonic annihilation maps on Sym^n C^3 in normalized occupations."""
    occ = occupations(n)
    idx = {v: k for k, v in enumerate(occupations(n-1))}
    maps = []
    for j in range(3):
        row, col, values = [], [], []
        for k, v in enumerate(occ):
            if v[j]:
                w = list(v)
                w[j] -= 1
                row.append(idx[tuple(w)])
                col.append(k)
                values.append(sqrt(v[j]))
        maps.append(coo_matrix((values, (row, col)),
                               shape=(size(n-1), size(n))).tocsr())
    return maps


def coherent(n, u):
    return np.array([sqrt(factorial(n) / np.prod([float(factorial(i)) for i in v]))
                     * np.prod(u**np.array(v)) for v in occupations(n)],
                    dtype=complex)


def check_fo(a, b):
    # SU(3) highest labels (a,b). The two colors are the standard module
    # and its dual. The top kernel is the trace-free bihomogeneous tensor
    # space, killed by D = sum_j annihilate_xj * annihilate_yj.
    # D^*D on its t-th component is t(a+b+2-t). The output (a+1,b)
    # first leakage eigenvalue is a+b+2. One prefix is irreducible, so
    # the only nonzero Casimir loss is proportional to D^*D.
    from scipy.sparse import kron, eye
    source = normalized_maps(a)
    dest = normalized_maps(a+1)
    dual = normalized_maps(b)
    D = sum(kron(X, Y, format="csr") for X, Y in zip(source, dual))
    Dp = sum(kron(X, Y, format="csr") for X, Y in zip(dest, dual))
    R = kron(dest[1].T / sqrt(a+1), eye(size(b)), format="csr")
    h = 1 + max(a, b)
    L, Lp = (D.T @ D)/h, (Dp.T @ Dp)/h
    gap = (a+b+2)/h
    S = R - (Lp @ R - R @ L)/gap
    S.eliminate_zeros()
    # Exact occupation support follows from [D*D,a_j^*]=D* b_j.
    # Floating-point subtraction of the two quadratic terms can leave tiny
    # entries on other displacements. Check that identity independently.
    canonical = R - (Dp.T @ kron(eye(size(a)), dual[1], format="csr")) / (
        sqrt(a+1) * (a+b+2))
    canonical.eliminate_zeros()
    assert np.max(np.diff(canonical.indptr)) <= 3
    comm_error = np.max(np.asarray(abs(S - canonical).sum(axis=1)))
    assert comm_error < 2e-13
    row_bound = np.max(np.asarray(abs(S).sum(axis=1)))
    column_bound = np.max(np.asarray(abs(S).sum(axis=0)))
    norm_bound = sqrt(row_bound*column_bound)
    assert norm_bound < 3
    assert np.max(np.diff(S.indptr)) <= 7

    rng = np.random.default_rng(a*101 + b)
    mat = rng.normal(size=(3, 3)) + 1j*rng.normal(size=(3, 3))
    U = np.linalg.qr(mat)[0]
    u, v = U[:, 0], U[:, 1].conj()
    vec = np.kron(coherent(a, u), coherent(b, v))
    out = np.kron(coherent(a+1, u), coherent(b, v))
    assert max(np.linalg.norm(D @ vec), np.linalg.norm(Dp @ out)) < 2e-12
    raw = np.linalg.norm(Dp @ (R @ vec))
    forward = np.linalg.norm(Dp @ (S @ vec))
    reverse = np.linalg.norm(D @ (S.T @ out))
    same = abs(np.vdot(out, S @ vec) - np.vdot(out, R @ vec))
    assert max(forward, reverse, same) < 2e-12
    assert raw > 1e-4
    print(f"FO SU(3) ({a},{b})->({a+1},{b}) "
          f"shape {S.shape}, gap {gap:.3g}, norm upper {norm_bound:.3g}, "
          f"trace leakage {raw:.3g}->{forward:.2g}, "
          f"reverse {reverse:.2g}, coefficient change {same:.2g}, "
          f"commutator error {comm_error:.2g}")


def check_fo2():
    # Exact ordered-prefix gaps for the SU(3) trace decomposition, with
    # bounded shifts across the equal-size wall and near either coordinate wall.
    minimum = None
    seen = 0
    for a, b in product(range(20), repeat=2):
        for da, db in product(range(-2, 3), repeat=2):
            u, v = a+da, b+db
            if min(u, v) < 1:
                continue
            h = 1 + max(a, b)
            for t in range(1, min(u, v)+1):
                loss = Fraction(t*(u+v+2-t), h)
                minimum = loss if minimum is None else min(minimum, loss)
                seen += 1
                assert loss >= Fraction(1, 3)
    print(f"FO2 exact SU(3) loss checks {seen}, minimum normalized loss {minimum}")


if __name__ == "__main__":
    print("Python", platform.python_version(), "NumPy", np.__version__,
          "SciPy", scipy.__version__)
    check_sf()
    check_fo2()
    for a, b in ((0, 1), (1, 1), (2, 5), (10, 8), (1, 48), (18, 18), (40, 2)):
        check_fo(a, b)
    print("All stated finite checks passed.")
