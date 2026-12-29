"""Finite diagnostics for UB, UT and UV. No asymptotic assertion is inferred."""
from collections import Counter, defaultdict
from itertools import product
from math import isqrt
from sympy import Matrix, Rational, eye, zeros


def lattice_shells(d, E):
    r = isqrt(E)
    return [p for p in product(range(-r, r + 1), repeat=d)
            if sum(x*x for x in p) <= E]


def path_test(d=4, E=33):
    """Enumerate all signs, outcomes and input frequencies at finite depth."""
    pts = lattice_shells(d, E)
    supports, first, patterns = defaultdict(set), defaultdict(set), defaultdict(set)
    for p in pts:
        val = sum(x*x for x in p)
        levels = set()
        for j in range(d):
            for eps in (-1, 1):
                mu = val + 1 + 2*eps*p[j]
                first[val].add(mu)
                levels.add(mu)
        patterns[(val, tuple(sorted(levels)))].add(p)
        for signs in product((-1, 1), repeat=d):
            path = [val]
            for j in range(d):
                path.append(path[-1] + 1 + 2*signs[j]*p[j])
            supports[tuple(path)].add(p)
    for (initial, *energies), active in supports.items():
        assert len(active) <= 2**d
        assert len({tuple(map(abs, p)) for p in active}) == 1
        label = tuple(map(abs, next(iter(active))))
        assert all((b-a-1)**2 == 4*x*x
                   for a, b, x in zip([initial] + energies, energies, label))
    assert all(len(pts) <= len(S)**d for (_, S), pts in patterns.items())
    print('UB/UP inputs, paths, max path support, max first valence, max pattern dimension',
          len(pts), len(supports), max(map(len,supports.values())),
          max(map(len,first.values())), max(map(len,patterns.values())))


def signed_resolution_test():
    """A redundant, genuinely signed resolution without orthogonal slots."""
    W = Matrix([[1,0],[0,1],[Rational(3,5),Rational(4,5)],
                [Rational(-4,5),Rational(3,5)],[1,0]])
    B = Matrix.diag(1,2,-1,-1,1)
    A = W * W.T
    assert W.T * B * W == eye(2)
    sigma = Rational(1,6)
    K = 6
    # Exact polynomial interpolation for u and g, only for the finite test.
    u = K*(eye(5)-A/2)*(eye(5)-A/3)
    g = (eye(5)*3-A)*(Rational(1,2)-sigma)**Rational(1,2) + (A-eye(5)*2)*(Rational(1,3)-sigma)**Rational(1,2)
    p = eye(5) - A*(g*g+u*u+sigma*eye(5))
    q = p-u/K
    assert q.applyfunc(lambda z:z.simplify()) == zeros(5)
    Q = (g*g+(u+B/(2*K))**2 + sigma*eye(5)-B*B/(4*K*K))
    assert (W.T*Q*W).applyfunc(lambda z:z.simplify()) == eye(2)
    # Perturb g to make the terminal edge correction nonzero.
    g = g+Rational(1,10000)*eye(5)
    p = eye(5) - A*(g*g+u*u+sigma*eye(5))
    q = p-u/K
    Z = ((B*q+q*B)/2).applyfunc(lambda z:z.simplify())
    assert any(Z[i,j]!=0 for i in range(5) for j in range(i))
    assert all(sum(abs(float(Z[i,j])) for j in range(5)) < sigma/4
               for i in range(5))
    Q = g*g+(u+B/(2*K))**2 + sigma*eye(5)-B*B/(4*K*K)+Z
    assert (W.T*Q*W).applyfunc(lambda z:z.simplify()) == eye(2)
    print('UT exact zero and nonzero terminal correction on 5 signed slots verified')


def derivative_test():
    """For the angular letters the leading forms contain all pure K-th powers."""
    d,K=4,3
    J=d*(K-1)+1
    good=Counter()
    for exponents in product(range(J+1),repeat=d):
        k=sum(exponents)
        if k>J or max(exponents)>=K:
            continue
        good[k]+=1
    assert good[J]==0 and sum(good.values())==K**d
    print('UV finite-type degree, surviving monomials',J,sum(good.values()))


if __name__=='__main__':
    path_test()
    signed_resolution_test()
    derivative_test()
