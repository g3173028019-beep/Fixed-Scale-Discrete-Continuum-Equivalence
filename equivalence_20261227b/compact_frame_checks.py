"""Finite diagnostics of CF2--CF6, not an existence test by truncation."""
from collections import defaultdict
import numpy as np


def rotation(i, t, d):
    c, s = np.cos(2 * np.pi * t), np.sin(2 * np.pi * t)
    out = np.eye(d + 2)
    out[np.ix_([0, i], [0, i])] = [[c, -s], [s, c]]
    return out


def gauge(i, w, u, d):
    # The oriented coordinates in each local 3-space are (e_0,e_i,e_*).
    # A smooth reparametrization near the ends is unnecessary for this check.
    if u < 0.5:
        a, x, y, z = np.cos(np.pi * u), np.sin(np.pi * u), 0, 0
    else:
        alpha = np.pi * (u - 0.5)
        a = np.sin(alpha) * np.cos(np.pi * w)
        x, y, z = np.cos(alpha), 0, np.sin(alpha) * np.sin(np.pi * w)
    v = np.array([x, y, z])
    cross = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]])
    out = np.eye(d + 2)
    indices = [0, i, d+1]
    out[np.ix_(indices, indices)] = (a*a - v @ v)*np.eye(3) + 2*np.outer(v, v) + 2*a*cross
    return out


def torus(t, w, u):
    d = len(t)
    p, h = np.eye(d + 2), np.zeros(d + 2)
    for i in range(1, d + 1):
        p = p @ gauge(i, w[i - 1], u, d) @ rotation(i, t[i - 1], d)
        h += 10.**(-i) * p[:, 0]
    g = np.zeros((2*d + 2, 2*d + 2))
    g[d:, :d] = p[:, 1:d+1]
    g[:d, d+1:2*d+1] = np.eye(d)
    g[d:, [d, 2*d+1]] = p[:, [0, -1]]
    return np.r_[np.zeros(d), h], p, g


def check():
    rng = np.random.default_rng(50221)
    residuals = defaultdict(float)

    def residual(label, val):
        residuals[label] = max(residuals[label], np.max(np.abs(val)))

    for d in (1, 2, 3, 4):
        for _ in range(64):
            t, w = rng.normal(size=(2, d))
            u = rng.random()
            h, p, g = torus(t, w, u)
            for x, y in zip(torus(t, w, 1.), torus(t+w, w, 0.)):
                residual("strip", x-y)
            residual("orthogonal", g.T @ g - np.eye(2*d+2))
            tangents = g[:, :d]
            finer_h, _, finer_g = torus(11**2*t, 11*w, (11*u) % 1.)
            fine_h, _, _ = torus(11**4*t, 11**2*w, (11**2*u) % 1.)
            residual("one_scale", tangents.T @ g @ finer_h)
            residual("two_scales", tangents.T @ g @ finer_g @ fine_h - fine_h[d+1:2*d+1])
            for i in range(d):
                radius = 10.**(-i-1)
                dt = np.eye(d)[i] * 1e-5
                dh = (torus(t+dt, w, u)[0] - torus(t-dt, w, u)[0]) / 2e-5
                coeff = tangents[:, i] @ dh
                residual("derivative", dh - coeff * tangents[:, i])
                assert 8/9 - 1e-6 <= coeff / (2*np.pi*radius) <= 10/9 + 1e-6
                assert abs(h[d+i+1]) <= radius * 10/9 + 1e-15
    print(dict(residuals))
    assert residuals.pop("derivative") < 1e-9
    assert max(residuals.values()) < 1e-12
    assert 80/27 * np.exp(.02) < 3.1
    assert 16*np.pi / 9 > 5


if __name__ == "__main__":
    check()
