"""Finite checks of the mixed-time upper construction, not infinite metric tests."""

import numpy as np
from scipy import sparse as sp


rng = np.random.default_rng(1227)


def err(A, B, tol=1.e-10):
    residual = A-B
    vals = residual.data if sp.issparse(residual) else np.asarray(residual)
    value = float(np.max(abs(vals), initial=0.))
    assert value < tol, value
    return value


def path(l, theta, gamma):
    p = .3*np.exp(-.043*np.arange(l+1)**gamma)
    p[0] = 1.
    b = p[1:]/p[:-1]
    y = np.ones(l+1)
    partial = 0.
    for v in range(l):
        partial += p[v]**2*y[v]
        y[v+1] = y[v]-theta*partial/p[v+1]**2
    d = theta+y[l-1]/y[l]-1
    assert 0 <= d <= 1 and y.min() > .95
    x = p*y
    x /= np.linalg.norm(x)
    E = np.eye(l, l+1, k=1)-np.diag(b) @ np.eye(l, l+1)
    H = E.T @ E
    H[-1,-1] += d
    err(H @ x, theta*x)
    assert np.linalg.eigvalsh(H).min() >= -1.e-12
    return H, x


def stable_swaps():
    worst, cases = 0., 0
    for q in (1, 2, 4):
        n = 5*(q+1)
        theta = np.linspace(.1, .97, n)
        F = rng.uniform(.87, .99, n)
        seeds = F[:, None]*rng.normal(size=(n, q))
        seq = []
        for j in range(5):
            for k in range(q):
                seq.append((0, seeds[:, k]*theta**j))
            seq.append((j+1, np.eye(n)[j]))
        assert np.linalg.matrix_rank(np.column_stack([v for i,v in seq])) == n
        previous = None
        for depth in range(5*q+1):
            Q = np.linalg.qr(np.column_stack([v for i,v in seq]))[0].T
            if previous is not None:
                G = Q @ previous.T
                worst = max(worst, err(np.tril(G, -2), 0.), err(np.triu(G, 2), 0.))
            A = (Q*theta) @ Q.T
            worst = max(worst, err(np.triu(A, q+2), 0.))
            for pos, (mark, _) in enumerate(seq):
                if mark:
                    assert pos+1 == max(mark, (q+1)*mark-depth)
                    if depth >= q*mark:
                        err(abs(Q[mark-1]), np.eye(n)[mark-1])
            previous = Q
            swaps = [j for j in range(n-1) if seq[j][0]==0 and seq[j+1][0]!=0]
            for j in swaps:
                seq[j], seq[j+1] = seq[j+1], seq[j]
            cases += 1
    print("FMU finite stable-swap layers:", cases, "worst leakage", "%.3g" % worst)


def rotations(O, B, q, lengths):
    n, m = O.shape
    R0 = np.column_stack((O, np.linalg.qr(O, mode="complete")[0][:, m:]))
    A = O.copy()
    schedule = [np.eye(n) for _ in range(1+max(lengths))]
    for j in range(m):
        last = min(n, B*(q+j+1))-1
        err(A[last+1:, j], 0.)
        for i in range(last, j, -1):
            a, b = A[i-1:i+1, j]
            if np.hypot(a, b) < 1.e-15:
                continue
            G = np.array([[a, b], [-b, a]])/np.hypot(a,b)
            A[i-1:i+1] = G @ A[i-1:i+1]
            t = B*q+(B+2)*(j+1)-i
            err(schedule[t][i-1:i+1, i-1:i+1], np.eye(2))
            schedule[t][i-1:i+1, i-1:i+1] = G
    R = [R0]
    for t in range(1, len(schedule)):
        R.append(schedule[t] @ R[-1])
        for j in range(m):
            if t >= lengths[j]:
                err(abs(R[t][j]), np.eye(n)[j])
    return R


def simultaneous(gamma):
    m, B, q = 4, 2, 1
    n = m*B
    lengths = (B+2)*np.arange(1,m+1)+B*(q+1)
    # The extra columns mimic the common complement, truncated at the final layer.
    lengths = np.r_[lengths, np.repeat(max(lengths), n-m)]
    lam = np.linspace(17., 22., m)
    spectrum = np.exp(-np.outer([1., np.sqrt(2.)], lam))
    blocks = [[], []]
    coords, Q, F = [], [], []
    for i, l in enumerate(lengths):
        H, x = path(l, spectrum[0,i] if i<m else 0., gamma)
        K, y = path(l, spectrum[1,i] if i<m else 0., gamma)
        I = sp.eye(l+1)
        blocks[0].append(sp.kron(H, I, format="csr"))
        blocks[1].append(sp.kron(I, K, format="csr"))
        coords.extend((i, j, k) for j in range(l+1) for k in range(l+1))
        Q.append(np.kron(x, y)[:,None])
        F.append(x[0]*y[0])
    Q = sp.block_diag(Q, format="csr")[:, :m]
    coords = np.asarray(coords)
    F = np.asarray(F[:m])
    z = rng.normal(size=m)
    X = rng.normal(size=(m, m))
    G = X.T @ X
    G *= .8/np.linalg.norm(G, 2)
    factors = []
    for effect in (G, np.eye(m)-G):
        L = np.linalg.cholesky(effect).T
        basis = np.column_stack((L @ (F*z), L))
        U = np.linalg.qr(basis, mode="complete")[0].T
        factors.append(U @ L)
    O = np.stack(factors, axis=1).reshape(n,m)
    err(O.T @ O, np.eye(m))
    err((O @ (F*z))[B:], 0.)
    R = rotations(O, B, q, lengths)
    entries, rows, cols = [], [], []
    for j in range(1+max(lengths)):
        for k in range(1+max(lengths)):
            ids = np.where((coords[:,1] == j) & (coords[:,2] == k))[0]
            active = coords[ids,0]
            r = R[max(j,k)][np.ix_(active,active)]
            rows.extend(np.repeat(ids, len(ids)))
            cols.extend(np.tile(ids, len(ids)))
            entries.extend(r.ravel())
    W = sp.csr_matrix((entries, (rows, cols)), shape=(len(coords),)*2)
    worst = err(W.T @ W, sp.eye(len(coords)))
    T = [(W @ sp.block_diag(H, format="csr") @ W.T).tocsr() for H in blocks]
    Q = (W @ Q).toarray()
    for j in range(2):
        worst = max(worst, err(T[j] @ Q, Q*spectrum[j]))
        x, y = (abs(T[j])>1.e-12).nonzero()
        assert np.max(abs(coords[x]-coords[y])) <= 1
    worst = max(worst, err(T[0] @ T[1], T[1] @ T[0]))
    fingers = np.where((coords[:,1]==0) & (coords[:,2]==0))[0]
    Y = Q[fingers]
    worst = max(worst, err(Y, O*F), err((Y @ z)[B:], 0.))
    d = np.tile([.52, -.67], m)
    target = F[:,None]*(.52*G-.67*(np.eye(m)-G))*F[None,:]
    worst = max(worst, err(Y.T @ (d[:,None]*Y), target))
    print("FMU two-generator cube:", len(coords), "slots, gamma", gamma,
          "max identity residual", "%.3g" % worst)


if __name__ == "__main__":
    stable_swaps()
    simultaneous(1.)
    simultaneous(.5)
