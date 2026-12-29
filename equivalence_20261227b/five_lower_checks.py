"""Finite algebra diagnostics for F5d, independent of the smooth-source and Baire proofs."""
from decimal import Decimal as D, localcontext
from itertools import product
from math import sqrt

import numpy as np


def chain_check(beta):
    """Use a finite reflected core with two sign outcomes and the actual new junctions."""
    h = beta / 3

    def tail(rho):
        p, r = (1 - h) / (1 + rho), rho ** (-2 / 9)
        return p, r, h + 2 * p * sqrt(rho), h + p / r + p * rho * r

    lo, hi = 0.0, 1.0
    for _ in range(90):
        rho = (lo + hi) / 2
        p, r, eta, upper = tail(rho)
        if eta + upper < 2 * beta:
            lo = rho
        else:
            hi = rho
    c, pe = beta / upper, p * (1 - rho * r)
    assert eta < beta < upper and rho * r**4 < 1 < rho * r**5
    s = min(beta / 64, (beta - eta) / 8, (1 - beta) / 20)
    eps = (1 - c) / 4
    delta = min(((beta - eta) / 8)**2, (1 - pe) * (1 - c * (1 + eps)) / 3)
    omega = min(0.1, sqrt(beta / (2 * c * r)))
    rho0, p0 = s * s, (1 - 4 * s) / (1 + s * s)
    # Indices 0,...,N in this finite check correspond to k=-N,...,0 in the proof.
    N, L = 2, 8
    e = N + L
    B = np.zeros((e + 2, e + 2))
    for j in range(e + 2):
        if j <= N:
            if j:
                B[j, j - 1] = p0
            B[j, j + 1] = p0 * rho0
        elif j < e:
            B[j, j - 1], B[j, j + 1] = p, p * rho
        elif j == e:
            B[j, j - 1], B[j, j + 1] = pe, delta
        else:
            B[j, j - 1] = p0
        B[j, j] = 1 - B[j].sum()
    w = np.r_[1.0, np.cumprod(B.diagonal(1) / B.diagonal(-1))]
    w /= w.sum()
    C = np.zeros_like(B)
    C[:N+1, :N+1] = beta * B[:N+1, :N+1]
    C[N, N] += p0 * rho0 * (beta - c * omega**2 * r)
    C[N, N+1], C[N+1, N] = c * omega * B[N, N+1], c * omega * B[N+1, N]
    C[N+1:e+1, N+1:e+1] = c * B[N+1:e+1, N+1:e+1]
    C[e, e] += c * delta
    a = np.r_[np.ones(N + 1), omega * r**np.arange(1, L+1), 0.0]
    assert np.allclose(C @ a, beta * a, atol=3e-14, rtol=3e-14)
    Z = []
    Y = []
    for j in range(e + 2):
        if j <= N:
            Y.append(np.array([-1.0, 1.0]))
            Z.append(np.zeros((2, 2)))
        elif j == e + 1:
            Y.append(np.zeros(1))
            Z.append(np.zeros((1, 2)))
        else:
            X, H, xi1, xi2 = np.array(list(product([-1., 1.], repeat=4))).T
            y = X * np.sqrt(1 + eps * H)
            mu = (-1)**j / 9
            p1 = np.sqrt(1 - 1/8 + mu * y) * (xi1 + xi2) / 2
            p2 = np.sqrt(1 - mu * y) * (xi1 - xi2) / 2
            Y.append(y)
            Z.append(np.stack([H/4 + p1 + p2, H/4 + p1 - p2], axis=1))
    us = min(h, 1 - pe - delta) * (1 - c * (1 + eps) * (1 - pe)/(1 - pe - delta)) / 72
    uv = np.array([us / 2, us / 3])
    blocks = []
    for j, y in enumerate(Y):
        cells = []
        for k, z in enumerate(Y):
            block = B[j, k] + C[j, k] * np.outer(y, z)
            if j == k:
                block += (Z[j] * uv) @ Z[j].T
            if B[j, k] > 0:
                assert np.min(block) > 0
            cells.append(block / len(z))
        blocks.append(cells)
    Q = np.block(blocks)
    masses = np.concatenate([np.full(len(y), w[j] / len(y)) for j, y in enumerate(Y)])
    g = np.concatenate([a[j] * y for j, y in enumerate(Y)])
    S = Q * np.sqrt(masses[:, None] / masses[None, :])
    P = Q @ Q
    # In a zero-amplitude exterior row the signed dot product cancels inputs
    # as large as 2e8. Report the raw absolute error as well as row scaling.
    raw = abs(P @ g - beta**2 * g)
    errors = [np.max(abs(Q.sum(1)-1)), np.max(abs(S-S.T)),
              np.max(raw / np.maximum(1, P @ abs(g)))]
    eig = np.linalg.eigvalsh(S @ S)
    errors += [abs(eig[-1] - 1), abs(eig[-2] - beta**2)]
    assert max(errors) < 5e-13 and eig[0] > -1e-13 and eig[-3] < beta**2
    return max(errors), beta**2 - eig[-3], max(raw)


def conditional_fifth():
    """Test (E4) and (E5) with high precision so the tiny signed signal survives."""
    with localcontext() as context:
        context.prec = 155
        eps, u, v = D('0.037'), D('0.00031'), D('0.00017')
        errors = []
        for mu in [D('0.11'), D('-0.104')]:
            for i, j in product(range(1, 4), repeat=2):
                total = D(0)
                for X, H, a, b in product([-1, 1], repeat=4):
                    y = X * (1 + eps * H).sqrt()
                    plus = (D('0.875') + mu * y).sqrt() * (a + b) / 2
                    minus = (1 - mu * y).sqrt() * (a - b) / 2
                    z, w = D(H)/4 + plus + minus, D(H)/4 + plus - minus
                    x1 = D(2) + eps / 4 * (u**(2*i) * z + v**(2*i) * w)
                    x2 = D(3) + eps / 4 * (u**(2*j) * z + v**(2*j) * w)
                    total += y * x1 * x2 / 16
                expected = eps**2 / 16 * mu * (u**(2*i)*v**(2*j) + v**(2*i)*u**(2*j))
                errors.append(abs(total / expected - 1))
        assert max(errors) < D('1e-95')
        return max(errors)


if __name__ == "__main__":
    for half_multiplier in [0.05, 0.4, 0.9, 0.995]:
        error, gap, raw = chain_check(half_multiplier)
        print(f"beta={half_multiplier:g} scaled_residual={error:.3g} "
              f"raw_eigen_residual={raw:.3g} cutoff_margin={gap:.3g}")
    print(f"18 conditional fifth identities, max relative error={conditional_fifth():.3E}")
