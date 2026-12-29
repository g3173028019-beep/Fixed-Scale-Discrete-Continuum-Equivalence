"""Finite checks for FP. The topology, scale estimates and infinite construction are analytic."""

import numpy as np
from scipy.optimize import brentq

rng = np.random.default_rng(27483)


def err(A, B, tol=1.e-10):
    diff = float(np.max(abs(A-B), initial=0.))
    assert diff < tol, diff
    return diff


def jacobian():
    tests = 0
    for n in range(3, 15):
        for q in range(1, n-1):
            model = np.eye(n, k=q, dtype=int) + np.eye(n, k=-q, dtype=int)
            variables = [(i, k) for k in range(q, n) for i in range(k+1, n)]
            J = []
            for i, k in variables:
                X = np.zeros_like(model)
                X[i, k], X[k, i] = 1, -1
                Y = X @ model - model @ X
                J.append([Y[r, c-q] for r, c in variables])
            J = np.array(J).T
            assert np.array_equal(np.triu(J), np.eye(len(J), dtype=int))
            tests += 1
    print("FP exact integer triangular derivatives:", tests)


def setup(n, B, offset, D):
    lengths = offset+(B+2)*np.arange(1, n+1)+2
    coords = np.array([(j, v) for j in range(n) for v in range(lengths[j]+1)])
    terminal = np.cumsum(np.r_[0, lengths[:-1]+1])
    end = terminal+lengths
    L = np.zeros((len(coords), len(coords)))
    J = np.zeros((len(coords), n))
    for j in range(n):
        a, b = terminal[j], end[j]
        J[a:b+1, j] = 1/np.sqrt(D+lengths[j])
        J[a, j] *= np.sqrt(D)
        for i in range(a+1, b+1):
            r = np.zeros(len(coords))
            r[i] = 1
            r[i-1] = -1/np.sqrt(D) if i == a+1 else -1.
            L += np.outer(r, r)
    err(L @ J, 0.)
    assert np.linalg.eigvalsh(L)[n] >= 1./max(lengths)**2
    return lengths, coords, terminal, end, L, J


def invert(T, data, D):
    lengths, coords, terminal, end, L, J = data
    inv = np.sqrt(D+lengths)
    A = T.copy()
    for it in range(1, 30):
        H = L.copy()
        H[np.ix_(end, end)] += A*np.outer(inv, inv)
        val, vectors = np.linalg.eigh(H)
        V = vectors[:, :len(T)]
        Y = V @ (V.T @ J)
        v, G = np.linalg.eigh(J.T @ Y)
        W = Y @ ((G/np.sqrt(v)) @ G.T)
        F = W.T @ H @ W
        if np.linalg.norm(T-F) < 1.e-15:
            break
        A += T-(F+F.T)/2
    else:
        raise AssertionError("inverse did not converge")
    err(W.T @ W, np.eye(len(T)))
    err(H @ W, W @ T, 1.e-13)
    return A, W, H, it


def flagged(n, data, D):
    assert n == 3
    spectrum = np.array([7.e-8, 3.e-8, 1.e-8])
    z = np.array([1., -2., 3.])/np.sqrt(14.)
    seed = np.linalg.qr(np.column_stack((z, rng.normal(size=(n, n-1)))))[0].T

    def evaluate(t):
        c, s = np.cos(t), np.sin(t)
        U = np.array([[1., 0., 0.], [0., c, -s], [0., s, c]]) @ seed
        T = (U * spectrum) @ U.T
        A, W, H, steps = invert(T, data, D)
        return A, W, H, U, T, steps

    t = brentq(lambda v: evaluate(v)[0][2, 0], 0., np.pi, xtol=1.e-13)
    A, W, H, U, T, steps = evaluate(t)
    err((U @ z)[1:], 0.)
    assert abs(A[2, 0]) < 1.e-16
    assert abs(T[2, 0]) > 1.e-13  # The moving-frame condition is genuinely nonlinear.
    err(H @ W @ U, (W @ U)*spectrum, 1.e-13)
    print("FP nonlinear inverse:", steps, "iterations; |A31|, |T31| =",
          "%0.3g, %0.3g" % (abs(A[2, 0]), abs(T[2, 0])))
    return H, W @ U, spectrum


def orthogonal_layers(O, B, offset, lengths):
    N = len(O)
    A = O.copy()
    rotations = [np.eye(N) for _ in range(max(lengths)+1)]
    for c in range(N):
        last = min(N, offset+B*(c+1))-1
        err(A[last+1:, c], 0.)
        for r in range(last, c, -1):
            x, y = A[r-1:r+1, c]
            if abs(x)+abs(y) < 1.e-15:
                continue
            G = np.array([[x, y], [-y, x]])/np.hypot(x, y)
            A[r-1:r+1] = G @ A[r-1:r+1]
            t = offset+(B+2)*(c+1)-r
            err(rotations[t][r-1:r+1, r-1:r+1], np.eye(2))
            rotations[t][r-1:r+1, r-1:r+1] = G
    err(abs(A), np.eye(N))
    layers = [O]
    for k in range(1, len(rotations)):
        layers.append(rotations[k] @ layers[-1])
        for j in np.where(lengths <= k)[0]:
            err(abs(layers[k][j]), np.eye(N)[j])
    err(layers[-1], A)
    return layers


def rotated_array(data, n, B, offset, H, Q, O):
    lengths, coords, term, end, L, J = data
    O = np.column_stack((O, np.linalg.qr(O, mode="complete")[0][:, n:]))
    layers = orthogonal_layers(O, B, offset, lengths)
    R = np.zeros_like(L)
    for v, layer in enumerate(layers):
        rows = np.where(coords[:, 1] == v)[0]
        inds = coords[rows, 0]
        R[np.ix_(rows, rows)] = layer[np.ix_(inds, inds)]
    err(R.T @ R, np.eye(len(R)))
    full = L.copy()
    full[:len(H), :len(H)] = H
    S = R @ full @ R.T
    W = R[:, :len(Q)] @ Q
    edges = np.array(np.where(abs(S) > 1.e-12)).T
    jumps = abs(coords[edges[:, 0]]-coords[edges[:, 1]])
    assert np.max(jumps[:, 0]) <= 1 and np.max(jumps[:, 1]) <= B+2
    tile = 2*(B+3)
    cells = coords//tile
    assert np.max(abs(cells[edges[:, 0]]-cells[edges[:, 1]])) <= 1
    return S, W


def arrays():
    n, B, D = 3, 3, 6400.
    for offset in (0, 5):
        data = setup(n, B, offset, D)
        H, Q, spectrum = flagged(n, data, D)
        P0 = Q[data[2]]
        inv = np.linalg.inv(P0)
        delta = .1
        if not offset:
            raw = rng.normal(size=(n, n))
            G = raw.T @ raw
            G /= 1.2*np.linalg.norm(G, 2)
            effects = [(1-delta/4)*inv.T @ m @ inv for m in (G, np.eye(n)-G)]
            effects.append(np.eye(n)-sum(effects))
            O = np.stack([np.linalg.cholesky(m).T for m in effects], axis=1).reshape(-1, n)
            dvals = np.tile([1., -.5, 0.], n)/(1-delta/4)
            target = G-.5*(np.eye(n)-G)
        else:
            Z = rng.normal(size=(offset, n))
            Z *= .75/np.linalg.norm(Z, 2)
            M = Z @ inv
            O = np.vstack((M, np.linalg.cholesky(np.eye(n)-M.T @ M).T))
            dvals = np.r_[np.ones(offset), np.zeros(n)]
            target = Z.T @ Z
        err(O.T @ O, np.eye(n))
        full = setup(len(O), B, offset, D)
        S, W = rotated_array(full, n, B, offset, H, Q, O)
        a = err(W.T @ W, np.eye(n))
        b = err(S @ W, W*spectrum)
        c = err(W[full[2]], O @ P0)
        d = err(W[full[2]].T @ (dvals[:, None]*W[full[2]]), target)
        assert np.linalg.eigvalsh(S)[0] > -1.e-12
        print("FP staggered array:", len(S), "slots; offset", offset,
              "; max residual", "%0.3g" % max(a, b, c, d))


if __name__ == "__main__":
    jacobian()
    arrays()
