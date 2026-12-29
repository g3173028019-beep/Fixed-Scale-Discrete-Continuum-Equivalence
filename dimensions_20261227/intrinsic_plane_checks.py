"""Finite checks of the Jacobi interpolation and common planar construction."""
from itertools import combinations, product
from math import sqrt
from fractions import Fraction as Q
import numpy as np


PRIME = 1_000_000_007


def modular_rank(matrix):
    """A nonzero minor modulo PRIME certifies a nonzero rational minor."""
    a = [list(row) for row in matrix]
    h = 0
    for c in range(len(a[0])):
        i = next((i for i in range(h, len(a)) if a[i][c] % PRIME), None)
        if i is None:
            continue
        a[i], a[h] = a[h], a[i]
        inv = pow(a[h][c], -1, PRIME)
        for i in range(h+1, len(a)):
            scale = a[i][c]*inv % PRIME
            a[i] = [(v-scale*w) % PRIME for v, w in zip(a[i], a[h])]
        h += 1
    return h


def modular_row(i, schedule, length):
    # Heat b_j=2^(-j^2-2j), Jacobi a_j=(j+2)/(j+1), diagonal (-1)^j/5.
    row = {i: 1}
    for step in range(length, 0, -1):
        if step in schedule:
            tmp = {}
            for j, v in row.items():
                for k, c in ((j+1, (j+2)*pow(j+1, -1, PRIME)),
                             (j-1, (j+1)*pow(j, -1, PRIME)),
                             (j, (-1)**j*pow(5, -1, PRIME))):
                    tmp[k] = (tmp.get(k, 0)+v*c) % PRIME
            row = tmp
        row = {j: (v*pow(2, -j*j-2*j, PRIME)) % PRIME for j, v in row.items()}
    return row


def interpolation():
    length, indices = 18, (11, 18, 28, 42, 56, 71, 90)
    rows = []
    for n in (2, 3):
        by_sum = {sum(length-i for i in a): a for a in combinations(range(1, length+1), n)}
        assert len(by_sum) == 1+n*(length-n)
        for sch in by_sum.values():
            entries = []
            for i in indices:
                row = modular_row(i, sch, length)
                entries.extend(row.get(i+offset, 0) for offset in (-3, -2, 2, 3))
            rows.append(entries)
    rank = modular_rank(rows)
    assert rank == 4*len(indices)
    print(f"Jacobi outer diagonals: exact rational rank {rank} certified modulo {PRIME}.")


def c(j, z):
    return 1.0 if j == 0 else sqrt((z+1)*(j+1)*(j+z-1)/((2*j+z-1)*(2*j+z+1)))


def local_covariance(u):
    # Full two-factor active lists. Integrate the auxiliary signs by their exact
    # identity covariance, taking their square root numerically on every outcome.
    z = (3.25, 7.)
    M = 200.
    delta = .001
    p0 = (1-delta)**2/(1+delta)
    modes = [(1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]
    axis = lambda i: range(5) if i == 0 else range(2*i+2, 2*i+5)
    modes.extend(i for i in product(*map(axis, u)) if sum(i) >= 3)
    b, h = len(modes), len(modes)-2
    T = np.zeros((2,b,b))
    for i, left in enumerate(modes):
        for j, right in enumerate(modes):
            if sum(abs(l-r) for l,r in zip(left, right)) != 1:
                continue
            k = 0 if left[0] != right[0] else 1
            lo = left if sum(left)<sum(right) else right
            if sum(lo) == 1:
                ov = 1.
            elif sum(lo) == 2:
                ov = sqrt(p0)
            else:
                ov = 1. if lo[k]<3 else sqrt(.5)
            T[k,i,j] = c(lo[k],z[k])/ov
    pairs = ((0,0),(0,1),(1,1))
    Gamma = np.array([T[i,j,2:] for i,j in pairs]).T
    G = M*M*np.eye(3)+(M*M-1)*np.outer([1,0,1],[1,0,1])
    B = Gamma @ np.linalg.inv(G)
    C = B @ Gamma.T
    cov = np.zeros((b,b))
    triples = np.zeros_like(T)
    means = np.zeros(b)
    for rare, r1, r2 in product((0,1), (-1,0,1), (-1,0,1)):
        w = (M**-2 if rare else 1-M**-2)*(.25 if r1 else .5)*(.25 if r2 else .5)
        zv = sqrt(2)*np.array([r1,r2])
        Y = M*rare*zv
        Q = np.array([Y[i]*Y[j]-int(i==j) for i,j in pairs])
        base = np.concatenate((Y,B@Q))
        R = np.eye(h)-C+np.einsum("i,ijk->jk",zv,T[:,2:,2:])/M
        vals, vecs = np.linalg.eigh(R)
        assert vals.min() > .5 and vals.max() < 1.5
        root = (vecs*np.sqrt(vals)) @ vecs.T
        cc = np.outer(base,base)
        cc[2:,2:] += (M*rare)**2 * (root@root.T)
        means += w*base
        cov += w*cc
        triples += w*np.einsum("i,jk->ijk",Y,cc)
    errors = (np.max(abs(means)),np.max(abs(cov-np.eye(b))),np.max(abs(triples-T)))
    assert max(errors)<1e-10, errors
    print(f"Type {u}, {b} active labels, max mean/covariance/third error = {max(errors):.3g}.")


def finite_quartics():
    # Use eta = 2^-12 so both 2+2/3 and 2+2/4 give rational rates.
    z = (3, 4, 4)
    eta = Q(1, 2)**12
    for n in (1, 2):
        rate = eta**(2*n)
        scalar = [Q(2*q, q+3)*Q(1, 2)**((24+24//q)*n) for q in z]
        for v in product(range(-2, 3), repeat=3):
            norm4 = sum(i*i for i in v)**2
            centered = sum(k*i**4 for k, i in zip(scalar, v))
            centered += 4*rate*sum(i*i*j*j for i,j in combinations(v, 2))
            diagonal = sum((2*rate-k)*i**4 for k,i in zip(scalar,v))
            assert diagonal == 2*rate*norm4-centered
    for d in (Q(-1, 3), Q(0), Q(1, 2)):
        a, b = eta**2, Q(1, 2)**30
        v1, v2 = a-d*b/2, a*a-d*b*b/2
        assert (1+d)*v2-v1*v1 == d*(a*a+a*b-b*b/2)-3*d*d*b*b/4
    print("Two fourth-form diagonalizations for 125 vectors each and the mixed Cauchy defect agree rationally.")


if __name__ == "__main__":
    interpolation()
    for u in ((0,0),(0,2),(1,1),(100,150)):
        local_covariance(u)
    finite_quartics()
