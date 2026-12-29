"""Checks for (A10), (A13)–(A14) and the series spaces of Lemma A1."""
from fractions import Fraction as F
import mpmath as mp


def product(a, b, modulus=None, length=None):
    n = len(a) + len(b) - 1 if length is None else length
    result = [0] * n
    for i, x in enumerate(a[:n]):
        if x:
            for j, y in enumerate(b[: n - i]):
                result[i + j] += x * y
    return result if modulus is None else [x % modulus for x in result]


def coefficients(c, u, b, n):
    """P' V = P U solved over the rational numbers."""
    if c:
        d = [1, -c * u / (2 * b), -(u**4) / (16 * b**2)]
        right = [0, u * u / (4 * b)]
    else:
        d = [1, -1 / (16 * b**2)]
        right = [1 / (8 * b)]
    left = product(d, d)
    out = [F(1)]
    for j in range(1, n):
        rhs = sum(a * out[j - 1 - i] for i, a in enumerate(right[:j]))
        adjust = sum(left[i] * (j - i) * out[j - i] for i in range(1, min(j, len(left))))
        out.append(F(rhs - adjust) / j)
    return out


def real(a):
    return mp.mpf(a.numerator) / a.denominator


def spin_check(p, cos, sin, b, integer_perpendicular=False):
    """At large real frequency, compare actual spin eigenbases to the series."""
    mp.mp.dps = 220
    c, u, field = real(cos), real(sin), real(b)
    pitch = 1 if c else 2
    n = pitch * p - int(integer_perpendicular)
    spin = mp.mpf(n - 1) / 2
    z = mp.diag([i - spin for i in range(n)])
    x = mp.zeros(n)
    factors = [mp.mpf(1)]
    for i in range(1, n):
        entry = mp.sqrt((n - i) * i)
        x[i - 1, i] = x[i, i - 1] = entry / 2
        factors.append(factors[-1] * entry)
    full = (u * x + c * z) ** 2
    h0 = mp.matrix([[full[i * pitch, j * pitch] for j in range(p)] for i in range(p)])
    field_diag = mp.diag([field * (pitch * i - spin) for i in range(p)])
    s = mp.mpf(10) ** 6

    def frame(delta):
        vals, mat = mp.eigsy(h0 + (s + delta) * field_diag)
        for i in range(p):
            assert abs(mat[i, i]) > mp.mpf("0.999")
            if mat[i, i] < 0:
                for j in range(p):
                    mat[j, i] *= -1
        return mat

    zero = frame(0)
    scale = mp.diag([s ** (pitch * i) / factors[pitch * i] for i in range(p)])
    t = {h: scale * (zero.T * frame(h)) * (scale**-1) for h in (-2, -1, 1, 2)}
    C = coefficients(cos, sin, b, p)
    P = mp.matrix([[real(C[i - j]) if i >= j else 0 for j in range(p)] for i in range(p)])
    error = max(mp.norm(t[h] - P**h) / (1 + mp.norm(P**h)) for h in t)
    assert error < mp.mpf("0.001"), str(error)

    def unit(k):
        return mp.matrix([int(i == k) for i in range(p)])

    I = mp.eye(p)
    A = mp.diag([2**i for i in range(p)])
    diagonal = {
        1: A**-1,
        2: unit(0) * unit(0).T,
        -1: I + unit(p - 1) * unit(p - 1).T,
        -2: I + unit(p - 2) * unit(p - 2).T,
    }
    f = {h: t[h] * diagonal[h] * t[h]**-1 for h in t}
    L2 = f[1] * f[2] * f[1] * A
    U1 = f[-1] * A - A
    U2 = f[-1] * f[-2] * f[-1] * A - 3 * f[-1] * A + 2 * A
    worst = 0
    for i, U in enumerate((U1, U2), 1):
        G = I if i == 1 else f[-1]
        chi = (unit(0).T * t[2]**-1 * f[1] * A * G * t[-i] * unit(p - i))[0]
        reverse = (unit(p - i).T * t[-i]**-1 * G * A * f[1] * t[2] * unit(0))[0]
        assert reverse > 0 and chi > 0
        assert abs(chi * scale[p-i, p-i]**2 / reverse - 1) < mp.mpf("1e-40")
        target = P * (A**-1) * P * unit(0) * unit(p - i).T * P**i * A
        err = mp.norm(L2 * U / chi - target) / (1 + mp.norm(target))
        worst = max(worst, err)
        assert err < mp.mpf("0.001"), str(err)
    print(f"p={p}, j={float(spin)}, c={cos}, frame error {float(error):.3g}, "
          f"normalized rank-one error {float(worst):.3g}")


def integer_coefficients():
    for j in range(2, 101):
        d = j * (j + 1)
        a = [F(-d, 2), F(d, 2) - F(d - 2, 12)]
        for r in range(2, j + 1):
            value = (F(d - r * (r - 1), 4 * (2 * r - 1))
                     - F(d - r * (r + 1), 4 * (2 * r + 1)))
            assert value == F(d + r * r, 2 * (4 * r * r - 1))
            a.append(value)
        assert a[0] < 0 < min(a[1:]) and sum(a) == 0
    print("A15 exact second-order coefficient, sign and trace checks for j=2..100: pass")


def series_check(c, u, b, k):
    """A nonzero minor after modular reduction certifies rational rank."""
    modulus = 1_000_000_007
    q = 17
    l = 2 + 3 * k
    n = 8 * 2**k + 1
    coeff = [a.numerator * pow(a.denominator, -1, modulus) % modulus
             for a in coefficients(c, u, b, n)]
    scaled = [a * pow(q, -j, modulus) % modulus for j, a in enumerate(coeff)]
    ratios = [1]
    for j in range(1, n):
        ratios.append((coeff[j] - sum(scaled[i] * ratios[j-i] for i in range(1, j + 1))) % modulus)
    basis = {0: [1] + [0] * (n - 1)}
    for scale in range(l):
        factor = [a * pow(q, -scale * j, modulus) % modulus for j, a in enumerate(ratios)]
        updated = {}
        for start in basis.values():
            v = start
            for exponent in range(9):
                if exponent:
                    v = product(v, factor, modulus, n)
                row = v[:]
                for pos in range(n):
                    if not row[pos]:
                        continue
                    if pos not in updated:
                        inv = pow(row[pos], -1, modulus)
                        updated[pos] = [a * inv % modulus for a in row]
                        break
                    co = row[pos]
                    for j in range(pos, n):
                        row[j] = (row[j] - co * updated[pos][j]) % modulus
        basis = updated
        if len(basis) == n - int(bool(c)):
            break
    expected = set(range(n)) - ({1} if c else set())
    assert set(basis) == expected
    print(f"c={c}, orders at depth {l}, modulo z^{n}: rank {len(basis)} certified over Q")


if __name__ == "__main__":
    integer_coefficients()
    for cosine, sine in ((F(3, 5), F(4, 5)), (F(0), F(1))):
        strength = F(7, 10)
        for prime in (5, 7):
            spin_check(prime, cosine, sine, strength)
            if not cosine:
                spin_check(prime, cosine, sine, strength, integer_perpendicular=True)
        series_check(cosine, sine, strength, 3)
