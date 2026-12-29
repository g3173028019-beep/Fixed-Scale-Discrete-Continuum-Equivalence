"""Finite checks of TB and TA. No truncation of the countable chain."""

from fractions import Fraction as F
from itertools import product
from math import asin, comb, cos, pi, sin, sqrt

import numpy as np
import sympy as sp


def tb_parameters(L):
    S = (L+1)**2 - 1
    d = F(1, 2**20*S*S)
    r = d/(1-d)
    p = F(1, 2) + F(1, 32*S)
    delta, u = F(1, 128*S), F(1, 512*S)
    h = (1-F(1, 8*S))/2
    assert r + 2*d < u*u
    assert d*(r+d)+d*(1-d) == d*(1+r) == r
    assert 1 - p*(1+u)**2 > 0
    theta = (1-delta)*(1-p*(1-u)**2) + delta
    assert theta < F(1, 2)
    assert (1-delta)*(1-p*(1+4*d)) > h
    assert (1-delta)*p > F(1, 2)
    D = 6*L
    H = 2**15 * D**3 * S
    J = 2*(64*H*H*((128*S)**2+1)-1).bit_length()
    assert 16*H**2*((128*S)**2 * F(1, 2)**J + F(4, 7)**J) <= F(1, 4)
    assert (1-F(1, 8*S))**S >= F(7, 8)
    assert 9*D**3*3075*S <= H
    assert 4*F(1, 2)**J < 1
    return S, J


def tb_coefficients(L):
    # Check all possible signed output pairs on several cluster types.
    def block(n):
        return (abs(n)-1)//L + 1

    def coefficient(a, b, h, cluster):
        assert a+b+h == 0 and 0 < abs(a) <= L
        if not b or not h or block(b) == block(h):
            return "one"
        i, j = sorted((block(b), block(h)))
        assert j == i+1
        return i if i == cluster else "zero"

    for cluster in [1, 2, 3, 4, 17]:
        active = {0}
        for i in (1, cluster, cluster+1):
            for k in range((i-1)*L+1, i*L+1):
                active.update({k, -k})
        assert len(active)-1 <= 6*L
        for p in range(1, L+1):
            for n in active:
                h = -p-n
                if h not in active:
                    continue
                val = coefficient(p, n, h, cluster)
                assert val == coefficient(-p, -n, -h, cluster)
                if 0 < abs(n) <= L:
                    assert val == coefficient(n, h, p, cluster)
                if 0 < abs(h) <= L:
                    assert val == coefficient(h, p, n, cluster)
        if cluster == 2:
            assert coefficient(1, L, -L-1, cluster) == "zero"


L, S, N, H, T = 2, 8, 90, 5, 1024
d = F(1, 256)
b = H+L
M = b+T+L
Kmax = M+2*T
Q = 2*Kmax+2*L+1


def ta_bounds():
    eta, eps = F(1, 32), F(1, 8)
    C = 10*(1+d)/d * 2**(N-1)
    assert F(724375, 1000000)**N < eta**S
    # 3 < t=log(32) < 4, pi^2<10 and e<11/4 give c_* > .3.
    assert F(86, 100)**2 < F(3, 4)
    assert F(86,100)*F(4,11) > F(3,10)
    assert 2*(1+4*C)*eta**((H+1)**2)/(1-eta) < F(3, 40)
    assert 18*eps*eta/(1-eta) < F(3, 40)
    # kappa^2 >= (1/5)^3 eps^6 / (1+eps^2)^3 and sec(x)-1 <= x^2.
    kappa2_min = F(1,5)**3 * eps**6 / (1+eps**2)**3
    assert ((F(22,7)*L/(2*T))**2 * (4*L))**2 < kappa2_min
    counts = [sum(sum(x*x for x in v) <= j for v in product(range(-L,L+1), repeat=4))
              for j in range(1, S+1)]
    print("TA parameters", L, S, N, H, T, "cumulative shell dimensions", counts)


def check_residues():
    for j in (1, 2, 3, 5, 131):
        if j == 1:
            residue = {n:n for n in range(1, M+T)}
        else:
            residue = {n:n for n in range(1, b+T)}
            for n in range(M+(j-2)*T+1, M+j*T):
                residue[n] = n-(j-2)*T
        assert len(residue) <= Kmax
        residue.update({-i:-v for i, v in residue.items()})
        residue[0] = 0
        inverse = {v % Q: n for n, v in residue.items()}
        assert len(inverse) == len(residue)
        for n, v in residue.items():
            for p in range(-L, L+1):
                target = inverse.get((v+p) % Q)
                assert target == (n+p if n+p in residue else None)


def profile(n):
    """First five types plus one coordinate aggregating all higher types."""
    w = np.zeros(6)
    if n < b+T:
        a = asin(sqrt(float(d))) * (1-max(0,n-b)/T)
        w[0] = cos(a)
        w[1:5] = sin(a) * np.sqrt([float((1-d)*d**j) for j in range(4)])
        w[5] = sin(a) * float(d)**2
    elif n < M:
        w[0] = 1
    else:
        j, k = divmod(n-M, T)
        w[j:j+2] = [cos(pi*k/(2*T)), sin(pi*k/(2*T))]
    return w


def profile_checks():
    for m in range(1, M+3*T):
        wm = profile(m)
        assert abs(wm@wm-1) < 1.e-13
        for n in range(max(1,m-L),m+L+1):
            wn = profile(n)
            inner = wm@wn
            assert inner >= cos(pi*L/(2*T))-1.e-13
            if m <= H:
                assert np.array_equal(wn, wm)
            elif m < b+T:
                # Conditional star using the head's mass and the total tail mass.
                star = wm[0]*wn[0] + np.linalg.norm(wm[1:])*np.linalg.norm(wn[1:])
                assert abs(inner-star) < 1.e-13
            else:
                idx = np.flatnonzero(wm)
                assert len(idx) <= 2
                assert abs(wm[idx] @ wn[idx] - inner) < 1.e-13


def cubic_example():
    """Test a local conditional covariance block, including repeated harmonics.

    The covariance is the principal block from a nontrivial vertical rotation.
    Its projected square root provides a finite independent check of the first
    three conditional moments; the complete law uses the full active matrix.
    """
    eps = 1/8
    c = ((1+eps**2)**1.5-1)/(2*eps**2)
    kappa = (1-c)**1.5 * eps**3/(1+eps**2)**1.5
    ids = [1, 2, M+1, M+2, M+3]
    rows = []
    for z0, index in product((1, 1j, -1, -1j), range(10)):
        xi = np.exp(2j*np.pi*index*np.array([1,3])/10)
        mat = np.eye(3, dtype=complex)
        for i, n in enumerate(ids[2:]):
            for j, m in enumerate(ids[2:]):
                if m <= n:
                    continue
                val = (1/(profile(m)@profile(n))-1)/kappa
                mat[i,j] = val * np.conj(xi[m-n-1])
                mat[j,i] = np.conj(mat[i,j])
        lam, V = np.linalg.eigh(mat)
        assert lam.min() > .5
        root = (V * np.sqrt(lam)) @ V.conj().T
        for i in range(14):
            signs = np.exp(2j*np.pi*i*np.array([1,3,5])/14)
            vals = np.r_[xi, root@signs]
            Z = sqrt(c)*z0 + sqrt(1-c)*vals
            rows.append((1+eps*Z)/sqrt(1+eps**2))
    out = np.asarray(rows)
    assert np.max(abs(np.mean(abs(out)**2,axis=0)-1)) < 1.e-12
    assert np.mean(abs(out[:,0])**4) > 1+1.e-4
    assert np.max(abs(out-1)) < 3*eps
    for p in [1,2]:
        for n in ids:
            if n+p not in ids:
                continue
            vi, vj = ids.index(n),ids.index(n+p)
            v = np.mean(out[:,p-1]*out[:,vi]*out[:,vj].conj())
            target = 1/(profile(n)@profile(n+p))
            assert abs(v-target) < 1.e-12
    print("TA signed residues, profile boundaries and cubic test passed.")


def real_cubic_and_sphere():
    # A real conditional example with two low and two high variables.
    # Centered orthonormal functions on the uniform three-sign cube.
    # Sign products here give phi3 * phi4 = phi1.
    eps = 1/8
    c = ((1+eps**2)**1.5-1)/(3*eps**2)
    kappa = (1-c)**1.5 * eps**3/(1+eps**2)**1.5
    rows, base = [], []
    for a,b,z,r,s,t,u,v in product((-1,1),repeat=8):
        phi = np.array([a,b,z,a*z],dtype=float)
        mat = np.array([[1., s/4], [s/4, 1.]])
        eig, vec = np.linalg.eigh(mat)
        high = ((vec*np.sqrt(eig))@vec.T) @ [u,v]
        V = np.r_[s,t,high]
        rows.append((phi+eps*(sqrt(c)*r*phi+sqrt(1-c)*V))/sqrt(1+eps**2))
        base.append(phi)
    rows, base = np.array(rows),np.array(base)
    assert np.max(abs(rows.T@rows/len(rows)-np.eye(4))) < 1.e-12
    for p in (0,1):
        target = base.T@(base[:,[p]]*base)/len(base)
        target[2,3] *= 1+kappa/4
        target[3,2] *= 1+kappa/4
        actual = rows.T@(rows[:,[p]]*rows)/len(rows)
        assert np.max(abs(target-actual)) < 1.e-12
    # Harmonic extensions of Re((x+i y)^k) from 2 to 3 variables.
    x,y,z = sp.symbols("x y z",real=True)
    for m in range(7):
        for k in range(m+1):
            c0 = sp.Integer(1)
            a = 0
            coeff = 0
            while 2*a <= m-k:
                coeff += c0 * z**(m-k-2*a)*(x*x+y*y)**a
                c0 *= -sp.Rational((m-k-2*a)*(m-k-2*a-1),2*(a+1)*(2*k+2*a+2))
                a += 1
            h = sp.re((x+sp.I*y)**k).expand()
            assert sum(sp.diff((h*coeff).expand(),v,2) for v in (x,y,z)).expand() == 0
    def dimension(j,m):
        return comb(m+j,j) - (comb(m+j-2,j) if m >= 2 else 0)
    for j in range(2,8):
        for m in range(20):
            assert dimension(j,m) == sum(dimension(j-1,k) for k in range(m+1))
    print("TN real cubic, harmonic extension and branching checks passed.")


def permutation_lift():
    # A free order-three action on a 4-torus. The first two axes use
    # an integral order-three matrix which is not a signed permutation.
    M = np.array([[0,-1,0,0],[1,-1,0,0],[0,0,1,0],[0,0,0,1]],dtype=int)
    A = np.array([[2,1,0,0],[1,2,0,0],[0,0,1,0],[0,0,0,1]],dtype=int)
    I = np.eye(4,dtype=int)
    assert np.array_equal(M@M@M,I) and np.array_equal(M@A@M.T,A)
    pi_map = np.hstack([I,M,M@M])
    shift = np.roll(np.eye(12,dtype=int),4,axis=0)
    assert np.array_equal(pi_map@shift,M@pi_map)
    # Coordinates here are in units of one third of a full turn.
    tr = np.array([0,0,1,0])
    b = np.r_[tr,np.zeros(8,dtype=int)]
    assert np.array_equal(pi_map@b,tr)
    for i,j in product(range(3),repeat=2):
        x = i*b + np.linalg.matrix_power(shift,i)@(j*b)
        assert not np.any((pi_map@x-(i+j)*tr)%3)
    assert np.array_equal(shift.T@pi_map.T,pi_map.T@M.T)
    print("TF non-permutation holonomy and affine lift checks passed.")


if __name__ == "__main__":
    for cutoff in (1, 2, 3, 11, 64):
        s, j = tb_parameters(cutoff)
        tb_coefficients(cutoff)
        print("TB: L, S, J =",cutoff,s,j)
    ta_bounds()
    check_residues()
    profile_checks()
    cubic_example()
    real_cubic_and_sphere()
    permutation_lift()
