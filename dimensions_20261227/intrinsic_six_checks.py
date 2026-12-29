"""Exact finite identities and a high-order numerical endpoint diagnostic."""

from itertools import product
import mpmath as mp
import sympy as sp


def weighted_transport():
    x = sp.Symbol("x")
    rho = 1-x**4
    q = (1-x**2)*(2+x**2)/(6*(1+x**2))
    assert sp.cancel(sp.diff(rho*q,x)+x*rho) == 0
    assert sp.diff(q,x).subs(x,1) == -sp.Rational(1,2)
    tested = 0
    for m, j in product(range(1, 10), range(1, 8)):
        v = x**(2*j)
        hv = x*sp.diff(v,x)-q*sp.diff(v,x,2)
        bv = q*sp.diff(v,x)/x
        integral = sp.cancel(x**(2*m)*rho*(hv-2*m*bv))
        assert sp.cancel(integral+sp.diff(x**(2*m)*q*rho*sp.diff(v,x),x)) == 0
        assert sp.integrate(integral,(x,0,1)) == 0
        tested += 1
    print(f"Nonquadratic rho proportional to 1-x^4, k=4: {tested} exact weighted transport identities.")


def spectral_slice():
    # A bounded non-eigenfunction with nonzero mean tests the B_0b0 slice.
    v = [sp.Matrix(col) for col in ((1,1,1), (1,-1,0), (1,1,-2))]
    proj = [u*u.T/u.dot(u) for u in v]
    eta = sp.Rational(1,3)
    K = sum((eta**j*p for j,p in enumerate(proj)),sp.zeros(3))
    g = sp.Matrix([1,-2,4])
    A = sp.diag(*g)
    h = A*K*g
    coeff = {(i,j,k): (h.T*proj[i]*A*proj[j]*A*proj[k]*h)[0]/3
             for i,j,k in product(range(3),repeat=3)}
    d = (g.T*K*g)[0]/3
    assert d**3 == sum(eta**j * coeff[0,j,0] for j in range(3))
    for j in range(3):
        assert coeff[0,j,0]/d**2 == (g.T*proj[j]*g)[0]/3
    for n in range(1,5):
        val = (g.T*K*A*K**n*A*K**(n**2)*A*K**(n**3)*A*K*g)[0]/3
        assert val == sum(c*eta**(n*i+n**2*j+n**3*k)
                          for (i,j,k),c in coeff.items())
    print("Sixth-order schedule: exact triple expansion at n=1..4 and all spectral mass identities.")


def endpoint_estimator():
    mp.mp.dps = 65
    # M_m / 3^m for rho=5(1-x^4)/8 and y=(2+x)/3.
    def scaled(m):
        return mp.mpf(15)/8*sum(c*(1-mp.mpf(3)**(-m-j-1))/(m+j+1)
                              for j,c in enumerate((-15,96,-216,216,-81)))
    for m in (100,1000,10000):
        s = scaled(m)
        k = 2*mp.log(s*scaled(3*m)/scaled(2*m)**2)/mp.log(mp.mpf(4)/3)
        print(f"m={m}: estimated k={float(k):.8f}, estimated leading factor={float(s*m*m):.8f}.")
    assert abs(k-4) < mp.mpf(".01")
    assert abs(s*m*m-mp.mpf("22.5")) < mp.mpf(".05")


if __name__ == "__main__":
    weighted_transport()
    spectral_slice()
    endpoint_estimator()
