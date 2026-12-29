"""Finite analytic, matrix and censoring checks for the line notes."""
import itertools

import numpy as np


def censoring():
    rnd = np.random.default_rng(5087)
    for D in (1, 2, 3):
        size = 33
        index = np.arange(size)
        z = rnd.uniform(.1, 1., size=(size, size))
        edge = np.abs(index[:, None] - index[None, :]) <= D
        sym = (z + z.T) * edge / 2
        sym += np.diag(sym.sum(axis=1))
        w = sym.sum(axis=1)
        P = sym / w[:, None]
        root = np.sqrt(w)
        B = np.arange(8, 24)
        E = np.setdiff1d(index, B)
        Q = P[np.ix_(B,B)] + P[np.ix_(B,E)] @ np.linalg.solve(
            np.eye(len(E))-P[np.ix_(E,E)], P[np.ix_(E,B)])
        def to_symmetric(W, d):
            return W * d[:,None] / d[None,:]
        A = to_symmetric(P, root)
        C = to_symmetric(Q, root[B])
        vals, vecs = np.linalg.eigh(A)
        assert np.max(abs(Q[~edge[np.ix_(B,B)]])) < 1e-14
        assert np.max(abs(C-C.T)) < 1e-13
        assert np.max(abs(Q.sum(axis=1)-1)) < 1e-13
        assert np.linalg.eigvalsh(C)[0] > 0
        for rank in (1, 3, 5):
            U = np.linalg.qr(vecs[B,-rank:], mode='complete')[0][:,rank:]
            assert np.linalg.eigvalsh(U.T @ C @ U)[-1] <= vals[-rank-1] + 1e-13
    print('LC: three censored chains, nine restricted Rayleigh tests passed')


def conditional_and_pairing():
    rnd = np.random.default_rng(573)
    # Three low labels, two observed, four high slots in an LF cell.
    sig = .25
    virtual = [(0.,.5), (np.sqrt(2),.25), (-np.sqrt(2),.25)]
    pairs = [(0,0),(0,1),(0,2),(1,1),(1,2)]
    Fmat = .03 * rnd.standard_normal((4,5))
    gamma = Fmat @ Fmat.T
    B = .001 * rnd.standard_normal((2,4,4))
    B = B+B.transpose(0,2,1)
    cov = np.zeros((4,4))
    triple = np.zeros((2,4,4))
    cross = np.zeros((4,5))
    for selection in itertools.product(virtual, repeat=3):
        v = np.array([x[0] for x in selection])
        p = np.prod([x[1] for x in selection])
        t = np.array([v[i]*v[j]-(i==j) for i,j in pairs])
        F = Fmat @ t
        a = np.eye(4)-gamma+np.einsum('j,jkl->kl',v[:2],B)/sig
        eig, O = np.linalg.eigh(a)
        assert eig[0] > .5
        S = (O * np.sqrt(eig)) @ O.T
        for signs in itertools.product((-1,1), repeat=4):
            c = F+S@signs
            cc = np.outer(c,c)*p/16.
            cov += cc
            triple += (sig*v[:2])[:,None,None] * cc
            cross += sig**2 * np.outer(c,t)*p/16.
    err = max(abs(cov-np.eye(4)).max(), abs(triple-B).max(), abs(cross-sig**2 * Fmat).max())
    assert err < 5.e-14
    # Fold a general block tridiagonal compression into the two pair partitions.
    sizes = [3,2,3,1,2,1]
    labels = np.repeat(np.arange(len(sizes)),sizes)
    raw = rnd.normal(size=(len(labels),len(labels)))
    H = (raw+raw.T)*(abs(labels[:,None]-labels[None,:]) <= 1)
    folded = np.zeros_like(H)
    for parity in [0,1]:
        cells = (labels+parity)//2
        split = (cells[:,None]==cells[None,:])
        factor = 1+(labels[:,None]!=labels[None,:])
        folded += H * split * factor / 2
    assert np.max(abs(folded-H)) == 0
    print(f'LF: 432 outcomes, conditional residual {err:.2g}, paired compression exact')


def analytic_fourier():
    # Finite periodic sample of the PDE, with two selected columns and two rows.
    n = 128
    x, y = np.meshgrid(2*np.pi*np.arange(n)/n, 2*np.pi*np.arange(n)/n, indexing="ij")
    kx, ky = np.meshgrid(np.fft.fftfreq(n)*n, np.fft.fftfreq(n)*n, indexing="ij")
    energy = kx*kx+np.sqrt(2)*ky*ky
    def der(a, multiplier):
        return np.fft.ifft2(np.fft.fft2(a)*multiplier).real
    def lap(a):
        return der(a,-energy)
    F = np.ones_like(x)
    eps = 4.e-6
    for j, k in enumerate((7,14), start=1):
        for i in (1,2):
            for sign in (-1,1):
                F += 4*eps*(1+(i==j))*np.cos((k+sign*i)*x)*np.cos(2*y)
    u = np.ones_like(F)
    divisor = 4*energy.copy()
    divisor[0,0] = np.inf
    for _ in range(12):
        grad = der(u,1j*kx)*der(F,1j*kx)+np.sqrt(2)*der(u,1j*ky)*der(F,1j*ky)
        rhs = (2*grad+lap(F)*u)/F
        mu = -np.mean(rhs)
        u = 1 + der(rhs+mu*u,1/divisor)
    u /= np.sqrt(np.mean(u*u))
    Q = lap(u)/u
    assert np.max(abs(Q)) < .01 and abs(mu) < .01
    err = np.max(abs(-lap(u*F)-3*Q*u*F-mu*u*F))
    test = np.array([[np.mean(np.sqrt(2)*np.cos(i*x)*2*np.cos(k*x)*np.cos(2*y)*F)
                      for k in (7,14)] for i in (1,2)])
    assert err < 1.e-10
    assert np.max(abs(test-2*np.sqrt(2)*eps*(np.eye(2)+1))) < 1e-14
    print(f'L4A: {n}x{n} sample, ground equation residual {err:.3g}, '
          f'Fourier coefficient matrix condition number {np.linalg.cond(test):.8f}')


if __name__ == '__main__':
    censoring()
    conditional_and_pairing()
    analytic_fourier()
