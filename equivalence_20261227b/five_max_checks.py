"""Finite algebraic and geometric diagnostics for Theorem FE, not a heat simulation."""

from fractions import Fraction as F
from itertools import product

import numpy as np


rng = np.random.default_rng(271828)


def close(left, right, tol=2e-11):
    err = np.max(abs(np.asarray(left) - np.asarray(right)), initial=0.)
    assert err < tol, err
    return err


def orth(n):
    return np.linalg.qr(rng.normal(size=(n, n)))[0]


def complete(O):
    Q = np.linalg.qr(O, mode="complete")[0]
    return np.column_stack((O, Q[:, O.shape[1]:]))


def localize(X):
    return np.linalg.qr(X, mode="complete")[0].T


def layers(O):
    """Record sequential QR and reschedule the adjacent rotations."""
    n = len(O)
    A = O.copy()
    rot = [np.eye(n) for _ in range(2 * n + 1)]
    for c in range(n):
        for r in range(n - 1, c, -1):
            x, y = A[r - 1:r + 1, c]
            norm = np.hypot(x, y)
            if not norm:
                continue
            G = np.array([[x, y], [-y, x]]) / norm
            A[r - 1:r + 1] = G @ A[r - 1:r + 1]
            t = n - 1 - r + 2 * c
            rot[t][r - 1:r + 1, r - 1:r + 1] = G
    close(A, np.diag(np.diag(A)))
    factors = [np.diag(np.sign(np.diag(A)))]
    factors.extend(G.T for G in rot[-2::-1])
    total = np.eye(n)
    for G in factors:
        close(np.triu(G, 2), 0.)
        close(np.tril(G, -2), 0.)
        total = G @ total
    close(total, O)
    return factors


def exact_paths():
    cases = 0
    for n, D in product((1, 3, 8, 17), (7, 91, 10**7)):
        l = 2 * n + 1
        for den in (4, 11, 91):
            theta = F(1, den * (D + 1) * l * l)
            x = [F(0)] * (l + 1)
            x[l], x[l - 1] = 1, 1 - D * l * theta
            for k in range(l - 1, 0, -1):
                x[k - 1] = (2 - theta) * x[k] - x[k + 1]
            d0 = theta + (x[1] - x[0]) / x[0]
            assert 0 <= d0 <= 1 and all(F(3, 4) <= t <= 1 for t in x)
            assert (1 + d0 - theta) * x[0] == x[1]
            assert all((2 - theta) * x[k] == x[k - 1] + x[k + 1]
                       for k in range(1, l))
            assert F(D * l, 1) / (D * l + sum(t*t for t in x[:-1])) >= F(D, D+1)
            cases += 1
    print("FE exact path identities:", cases)


def rotated(O, spectrum, D, row_shift):
    """Counting matrix, embedding divided by terminal entries, and spatial coordinates."""
    n, active = O.shape
    l = 2 * n + 1
    N = (l + 1) * n
    theta = np.pad(spectrum, (0, n - active))
    assert np.max(theta) * (D + 1) * l*l <= .25
    x = np.ones((l + 1, n))
    x[l - 1] = 1 - D * l * theta
    for k in range(l - 1, 0, -1):
        x[k - 1] = (2 - theta) * x[k] - x[k + 1]
    d0 = theta + (x[1] - x[0]) / x[0]
    x[l] = np.sqrt(D * l)
    x /= x[l]
    S = np.zeros((N, N))
    Q = np.zeros((N, active))
    R = np.eye(n)
    edges = layers(complete(O))
    coords = []
    for k in range(l + 1):
        rows = slice(k*n, (k+1)*n)
        coords += [(j + row_shift, l - k) for j in range(n)]
        S[rows, rows] = np.diag(d0 + 1) if k == 0 else np.eye(n) * (
            1/(D*l) if k == l else 2.)
        if k > 0:
            prev = slice((k-1)*n, k*n)
            G = edges[k-1]
            S[rows, prev] = -G / (np.sqrt(D*l) if k == l else 1.)
            S[prev, rows] = S[rows, prev].T
            R = G @ R
        Q[rows] = R[:, :active] * x[k, :active]
    close(S @ Q, Q * spectrum)
    close(Q[-n:], O)
    assert np.linalg.norm(Q[:-n], ord=2) <= 1/np.sqrt(D) + 1.e-12
    return S, Q, coords


def paired():
    worst = 0.
    for nj, nk, q in ((3, 7, 1), (5, 3, 2), (4, 9, 2), (1, 2, 3)):
        M = rng.normal(size=(nj, nk))
        M *= .95 / np.linalg.norm(M, ord=2)
        lo, hi = rng.normal(size=(nj, q)), rng.normal(size=(nk, q))
        Lj = localize(np.column_stack((lo, M @ hi)))
        val, V = np.linalg.eigh(np.eye(nk) - M.T @ M)
        W = (V * np.sqrt(val)) @ V.T
        Lk = localize(W @ hi)
        t = min(q, nk)
        Ok = np.vstack(((Lk @ W)[:t], Lj @ M, (Lk @ W)[t:]))
        a, b = rng.uniform(0, 1.e-8, nj), rng.uniform(0, 1.e-12, nk)
        Sj, Qj, xj = rotated(Lj, a, 100, t)
        Sk, Qk, xk = rotated(Ok, b, 1.e6, 0)
        x = np.array(xj + xk)
        S = np.zeros((len(x), len(x)))
        S[:len(xj), :len(xj)] = Sj
        S[len(xj):, len(xj):] = Sk
        Q = np.zeros((len(x), nj+nk))
        Q[:len(xj), :nj] = Qj
        Q[len(xj):, nj:] = Qk
        D = np.zeros(len(x))
        H = np.array([[1., 1.], [1., -1.]]) / np.sqrt(2)
        for i in range(nj):
            rows = [len(xj)-nj+i, len(x)-nj-nk+t+i]
            assert np.all(x[rows[0]] == x[rows[1]])
            S[rows] = H @ S[rows]
            S[:, rows] = S[:, rows] @ H.T
            Q[rows] = H @ Q[rows]
            D[rows] = (1., -1.)
        err = close(S @ Q, Q * np.r_[a, b])
        Gram = Q.T @ Q
        err = max(err, close(Gram, np.diag(np.diag(Gram))))
        A = np.zeros_like(Gram)
        A[:nj, nj:] = M
        A[nj:, :nj] = M.T
        err = max(err, close(Q.T @ (Q*D[:, None]), A))
        z = Q @ np.vstack((lo, hi))
        err = max(err, close(z[(x[:, 1] == 0) & (x[:, 0] >= 3*q)], 0.))
        i, j = np.where(abs(S) > 1.e-13)
        assert np.max(abs(x[i] - x[j])) <= 1
        assert np.min(np.linalg.eigvalsh(S)) >= -1.e-12
        worst = max(worst, err)
    print("FE unequal terminal circuits, compression/intertwining/locality:", worst)


def finite_alphabet():
    N, q, count = 17, 3, 5
    B = rng.normal(size=(count*N, N))
    B = np.linalg.qr(B)[0].reshape(count, N, N)
    G = B.transpose(0, 2, 1) @ B
    z = rng.normal(size=(N, q))
    O = np.vstack([localize(b @ z) @ b for b in B])
    labels = rng.normal(size=(count, 2))
    close(O.T @ O, np.eye(N))
    close((O @ z).reshape(count, N, q)[:, q:], 0.)
    for f in labels.T:
        close(O.T @ (O * np.repeat(f, N)[:, None]), np.tensordot(f, G, axes=1))
    print("FE finite alphabet rotation:", len(O), "rows,", count*q, "active slots")


def covariance():
    n, s, delta = 7, 4, .1
    points = np.array([[1, 0], [0, 1], [-1, 0], [0, -1]], float)
    coeffs = rng.uniform(size=(s, n))
    coeffs /= coeffs.sum(axis=0)
    A = rng.normal(size=(n, n))
    G = A @ A.T
    G *= .7*delta/np.linalg.norm(G, 2)
    H = np.array([(1-delta)*np.diag(row) + (.25)*(delta*np.eye(n)-G)
                  for row in coeffs])
    assert np.linalg.eigvalsh(H).min() > 0.
    close(H.sum(axis=0), np.eye(n)-G)
    for v in points.T:
        close(np.tensordot(v, H, axes=1), (1-delta)*np.diag(v @ coeffs))
    print("FE simultaneous channel covariance: 7 slots and 4 positive matrices")


def path3(h):
    if h == 1:
        return np.arange(3)[:, None]
    A = path3(h-1)
    return np.vstack([np.column_stack((A[::(-1)**j], np.full(len(A), j)))
                      for j in range(3)])


def fold():
    total = 0
    for h, depth in ((1, 6), (2, 4), (3, 3), (4, 2), (5, 2)):
        A = np.zeros((1, h), int)
        for k in range(depth):
            n = 3**k
            path = path3(h)
            bit = np.zeros(h, int)
            parts = []
            for j, corner in enumerate(path):
                parts.append(n*corner + np.where(bit, n-1-A, A))
                if j + 1 < len(path):
                    step = path[j+1] - corner
                    bit = np.where(step, bit, 1-bit)
            B = np.vstack(parts)
            assert np.array_equal(A, B[:len(A)])
            assert len(np.unique(B, axis=0)) == len(B)
            assert np.all(abs(np.diff(B, axis=0)).sum(axis=1) == 1)
            assert np.all(B.max(axis=1) <= 3*np.arange(1, len(B)+1)**(1/h))
            total += len(B)
            A = B
    print("FE nested cubic traversal:", total, "positions in dimensions 1 through 5")


if __name__ == "__main__":
    exact_paths()
    for size in range(1, 20):
        layers(orth(size))
    paired()
    finite_alphabet()
    covariance()
    fold()
