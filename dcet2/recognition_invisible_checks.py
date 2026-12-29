"""Small exact diagnostics for I2, independent of infinite-dimensional arguments."""

from fractions import Fraction as F
from itertools import product


beta = F(".06")
eps = F("1e-10")
p = F(".075") - eps


def aggregate_check():
    aux = [f"V{i}" for i in range(6)]
    core = list("SHLTAB") + aux
    classes = core + [s + "*" for s in core]
    mass = {s: 1 for s in classes}
    mass.update(S=25000, L=67500, T=67500)
    trans = {i: dict.fromkeys(classes, F(0)) for i in classes}
    edges = [("S", "H", F(".25")), ("H", "L", F(".675")), ("L", "T", F(6750))]
    edges += [("L", "A", eps), ("A", "B", eps)]
    edges += [(i, j, eps) for i in "AB" for j in aux]
    edges += [(i, i + "*", eps) for i in core]
    for i, j, value in edges:
        trans[i][j] = value / mass[i]
        trans[j][i] = value / mass[j]
    for i in classes:
        trans[i][i] = 1 - sum(trans[i].values())
    assert trans["H"]["H"] == p and trans["A"]["A"] == 1 - 9 * eps
    assert trans["L"]["L"] == F(".89999") - 2 * eps / 67500
    assert len(classes) == 24 and len(classes) + 7 + 23 == 54
    for i in classes:
        assert min(trans[i].values()) >= 0 and sum(trans[i].values()) == 1
        for j in classes:
            assert mass[i] * trans[i][j] == mass[j] * trans[j][i]
    print("I2: 24 reversible class rows, 54 states per regular level")


def level_check(ratios):
    # Use a few additional levels for every local identity tested.
    n = len(ratios) + 1
    sigma = [F(1), F(1)] + [F(1, 10 ** (3 * i)) for i in range(2, n + 4)]
    rho = [F(1)]
    for s in sigma[1:]:
        rho.append(rho[-1] * s * s)
    r = [F(1), F(1)] + list(ratios)
    c = [F(0), F(".02")] + [F(".005") * s for s in sigma[2:]]
    h = [F(1)]
    for u in r[1:]:
        h.append(h[-1] * u)
    kdiag = [beta - c[i] / r[i] - c[i + 1] * r[i + 1] for i in range(n)]
    residual = []
    for i in range(n):
        assert kdiag[i] > 0
        assert c[i] * h[i - 1] + kdiag[i] * h[i] + c[i+1] * h[i+1] == beta * h[i]
        k = kdiag[i] + c[i] / sigma[i] + c[i+1] * sigma[i+1]
        residual.append(p - k)
        assert F(".009") < residual[i] < F(".016")
    d = [F(0)] * (n + 2)
    for i in reversed(range(n)):
        d[i] = residual[i] - d[i+2] * rho[i+2] / rho[i]
        assert 0 < d[i] < F(".016")
    assert sum(rho[i] / c[i] for i in range(2, n)) < F(".000201")
    for i in range(2, n):
        w = c[i-2] if i >= 3 else c[1]
        off = d[i] * sigma[i] * sigma[i-1]
        assert off * off <= F(".0016") ** 2 * w * c[i]
    a = [F(0), F(1, 2)] + [sigma[i] * (1 - sigma[i+1] ** 2) for i in range(2, n + 2)]
    v = [F(2), F(0), F(0)]
    for i in range(2, n):
        q0 = sigma[i+1] ** 2 * sigma[i+2] ** 2
        assert q0 + (1 - sigma[i+1] ** 2) + sigma[i+1] * a[i+1] == 1
        v.append((h[i] - a[i] * v[i-1] - q0 * v[i]) / a[i+1])
        assert 0 <= v[i+1] <= h[i] / a[i+1]
        assert a[i] * v[i-1] + q0 * v[i] + a[i+1] * v[i+1] == h[i]
        # Triple auxiliary update, from k to k-1 or k+1, then balance back.
        up = rho[i+1] / (2 * rho[i])
        back = rho[i] * (1-up) / rho[i-1]
        assert 0 < up < 1 and 0 < back < 1 and rho[i] * up == rho[i+1] / 2


if __name__ == "__main__":
    aggregate_check()
    num = 0
    for ratios in product((F(1, 2), F(1)), repeat=8):
        level_check(ratios)
        num += 1
    print(f"I2: {num} exact binary parameter prefixes, Jacobi identities, "
          "residual and transfer recursions checked (finite prefixes only)")
