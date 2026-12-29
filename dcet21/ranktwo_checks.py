"""Small finite checks for RK, RL, RM, RCp and RPw.

The estimates for unbounded energy, propagation and spectral windows are proved
in the accompanying notes. These finite examples only check algebraic steps.
"""
import math
from fractions import Fraction
import mpmath as mp
import numpy as np
from numpy import linalg as la

def clusters():
    checked = 0
    for h in (1, 2):
        for q in (2, 3, 7, 51):
            for b in (3, 11, 1e3, 1e7):
                for v in (q, 2*q, 10*q, q*q+1):
                    D = v**((h+2)/h)
                    if math.log(v) >= b:
                        continue
                    K = min(v*v, (D*q*(1+D/b))**(h/(h+1)))
                    T = D/K**(1/h)
                    ell = max(1, int(min(T/q, 1+D/b)/40))
                    assert K / 81 <= T*q*ell <= 1.000001*K
                    assert (ell-1)*b <= D
                    if h == 1:
                        r = K*K
                        predicted = max(r**.75, (2*r/q)/(math.sqrt(1+4*r/(b*q))+1))
                        assert abs(predicted/D-1) < 1e-10
                    checked += 1
    print("RK scales checked", checked)

def annihilator():
    mp.mp.dps = 260
    eps = mp.mpf("1e-18")
    lo = mp.mpf(4)
    s = [mp.mpf(k)+eps*(k%3) for k in (2,3,5,6,8,9)]
    s[2] = s[1] + mp.mpf("1e-14")
    energies = [lo+j*eps for j in range(len(s))]
    late = mp.mpf(90)
    mat = mp.matrix([[mp.exp(-u*x) for u in s] for x in energies])
    rhs = mp.matrix([mp.exp(-late*x) for x in energies])
    d = mp.lu_solve(mat, rhs)
    for i,u in enumerate(s):
        bound = mp.exp((u-late)*lo) * mp.fprod(abs((late-v)/(u-v)) for v in s if v != u)
        assert 0 < abs(d[i])/bound < 1
    err = mp.norm(mat*d-rhs)/mp.norm(rhs)
    assert err < mp.mpf("1e-150")
    print("RM Cramer test, relative residual",mp.nstr(err,6))

def product():
    n=6
    U=np.arange(1,n+1)*0.25
    S=np.arange(1,n+1)*0.15
    e=np.linspace(1.,2.,n)
    h=np.linspace(1.1,2.1,n)
    a=np.cos(e)
    b=np.sin(h)
    f=1.15
    actual = np.array([[a[i]*b[j]*math.exp(-u*e[i]-(u+s)*h[j]-s*f)
                      for u in U for s in S] for i in range(n) for j in range(n)])
    mat = lambda x,y: np.exp(-np.outer(x,y))
    left=np.kron(a[:,None]*mat(e,U),np.eye(n))
    mid=np.diag(mat(U,h).ravel())
    right=np.kron(np.eye(n),b[:,None]*mat(h,S)*np.exp(-S[None,:]*f))
    err=la.norm(actual-left@mid@right)
    assert err<1e-13
    print("RL product columns",n*n,"factor residual",err)

def fractional():
    rng=np.random.default_rng(20261229)
    q,_=la.qr(rng.normal(size=(18,18)))
    w,_=la.qr(rng.normal(size=(18,18)))
    x,y=rng.uniform(-.6,.6,size=(2,18))
    X=(q*x)@q.T
    Y=(w*y)@w.T
    coeff={(0,4):1.,(3,1):-.5,(2,3):1.7,(0,0):.4}
    M=sum(c*la.matrix_power(X,a)@la.matrix_power(Y,b) for (a,b),c in coeff.items())
    Z1=q[:,np.abs(x)<.4]
    Z2=w[:,np.abs(y)<.5]
    left=Z1@Z1.T
    right=Z2@Z2.T
    data=sum(c*x[:,None]**a*y[None,:]**b for (a,b),c in coeff.items())
    assert la.norm(left@M@right-left@q@(data*(q.T@w))@w.T@right)<1e-12
    power=la.matrix_power(M.T@M,4)
    err=la.norm(la.svd(power,compute_uv=False)-la.svd(M,compute_uv=False)**8)
    assert err<1e-12
    print("RPw noncommuting power residual",err)

def jacobi():
    # Multiplication by x in the orthonormal polynomial basis.
    a=.45
    n=26
    b=.87
    y=np.r_[b*(1+np.cos(np.linspace(0,math.pi,n)))/2,1.]
    weights=np.r_[np.full(n,(1-a)/n),a]
    V=np.zeros((n+1,n+1))
    V[:,0]=np.sqrt(weights)
    for j in range(1,n+1):
        r=y*V[:,j-1]
        for _ in range(2):
            r-=V[:,:j]@(V[:,:j].T@r)
        V[:,j]=r/la.norm(r)
    J=V.T@(y[:,None]*V)
    assert la.norm(J-np.triu(np.tril(J,1),-1))<1e-12
    assert V[-1,:].min()>0
    v=V[-1,:]
    P=(J*v[None,:])/v[:,None]
    assert np.max(abs(P.sum(1)-1))<1e-6
    assert la.norm((v[:,None]**2)*P-(v[None,:]**2)*P.T)<1e-10
    for k in range(1,n):
        bound=1/math.cosh(k*math.acosh(2/b-1))
        assert la.norm(v[k+1:]) <= math.sqrt((1-a)/a)*bound+1e-12
    print("RCp Jacobi finite recurrence levels",n,"tail tests",n-1)

if __name__=="__main__":
    clusters()
    annihilator()
    product()
    fractional()
    jacobi()
