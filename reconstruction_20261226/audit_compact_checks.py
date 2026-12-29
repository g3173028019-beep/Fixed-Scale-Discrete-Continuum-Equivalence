"""Finite independent checks on the Lorentz-endpoint construction.

The common tail cap changes the normalized columns. Compensation is algebraically
exact also for these finite columns. No extrapolation of the slowly converging
infinite tail is used as evidence for an asymptotic theorem.
"""

import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
import numpy as np
from numpy.polynomial.legendre import leggauss, legvander
from scipy.linalg import eigh


def truncation_columns(top, offset, cap=24000):
    k = np.arange(top + 1)[None, :]
    n = np.arange(cap + 1)[:, None]
    a, b = n + offset, k + offset
    ratio = np.maximum(1., a/b)
    v = np.where(n >= k, (1-b/a + 1/np.sqrt(b)) /
                 (np.sqrt(a)*(1+np.log(ratio))), 0.)
    norms = np.linalg.norm(v, axis=0)
    assert np.all((norms > .15) & (norms < 3.))
    u = v/norms
    T = u/u[:, :1]
    assert np.max(T/(1+np.log(k+1))) < 4
    assert np.max(abs(np.sum(u*u,axis=0)-1)) < 1e-12
    return u


def dyadic_basis(top, degree):
    """Common scaled evaluation basis via exact-degree Gauss quadrature."""
    x0, w0 = leggauss(degree + 3)
    cells = np.repeat(np.arange(2**top), len(x0))
    x = (cells + np.tile((x0+1)/2, 2**top))/2**top
    w = np.tile(w0/2**(top+1), 2**top)
    bases = []
    for k in range(top+1):
        B = np.zeros((len(x),(degree+1)*2**k))
        for cell in range(2**k):
            select = np.flatnonzero(np.floor(x*2**k)==cell)
            local = 2*(x[select]*2**k-cell)-1
            V = legvander(local,degree) * np.sqrt((2*np.arange(degree+1)+1)*2**k)
            B[select,cell*(degree+1):(cell+1)*(degree+1)] = V*np.sqrt(w[select,None])
        assert np.max(abs(B.T@B-np.eye(B.shape[1]))) < 1e-12
        bases.append(B)
    fine = bases[-1]
    proj = []
    for basis in bases:
        Z = fine.T@basis
        proj.append(Z@Z.T)
    detail = [proj[0]]+[proj[k]-proj[k-1] for k in range(1,top+1)]
    return x,w,fine,proj,detail


def check_compensation(offset, top=5, degree=6):
    u = truncation_columns(top,offset)
    x,w,F,Pi,E = dyadic_basis(top,degree)
    probes = (x,x*x)
    M = [F.T@(y[:,None]*F) for y in probes]
    initial = [F.T@(np.sqrt(w)*y) for y in (np.ones_like(x),*probes)]
    U0 = u[:,0]
    T = u/U0[:,None]
    W = U0**2
    moments = T.T@(W[:,None]*T)
    approx = [sum(moments[k,j]*(E[k]@mi@E[j])
                  for k in range(top+1) for j in range(top+1)) for mi in M]
    max_local, max_white = 0.,0.
    for n in range(1,top+1):
        for j in range(n):
            s = n-j
            beta = 7/8**s
            defect = .5*np.linalg.norm(u[:,n]-u[:,j])**2
            coeff = defect/(beta*u[n,n]*u[n,j])
            assert coeff < 100*(1+s)**4*8**s
            corrected = []
            for a,ma in enumerate(M):
                correction = coeff*(E[n]@ma@E[j]+E[j]@ma@E[n])
                corrected.append(Pi[n]@ma@Pi[n]+correction)
                # Use both independent truncation factors in the weighted sum.
                approx[a] += W[n]*beta*T[n,n]*T[n,j]*correction
            assert np.linalg.norm(corrected[0]@initial[2]-corrected[1]@initial[1]) < 1e-8
            for i,C in enumerate(corrected):
                assert np.linalg.norm(C@initial[0]-initial[i+1]) < 1e-8
            level = max(0,j-1)
            for cell in range(2**level):
                mask = np.floor(x*2**level) == cell
                sel = np.flatnonzero(np.sum(F[mask]**2,axis=0)>.5)
                other = np.setdiff1d(np.arange(len(M[0])),sel)
                for C in corrected:
                    if len(other):
                        leak = np.linalg.norm(C[np.ix_(sel,other)])
                        max_local = max(max_local,leak)
                mu = (w[mask] @ np.array(probes)[:,mask].T)/w[mask].sum()
                st = np.array(probes)[:,mask]-mu[:,None]
                cov = (st*w[mask])@st.T/w[mask].sum()
                white = np.linalg.inv(np.linalg.cholesky(cov))
                comb = [C[np.ix_(sel,sel)]-u0*Pi[n][np.ix_(sel,sel)]
                        for C,u0 in zip(corrected,mu)]
                for r in white:
                    eig = np.linalg.eigvalsh(r[0]*comb[0]+r[1]*comb[1])
                    max_white = max(max_white,abs(eig).max())
    err = max(np.max(abs(a-b)) for a,b in zip(approx,M))
    assert err < 1e-10 and max_local < 1e-10
    print(f"A={offset}: full compression error={err:.3g}, off-box norm={max_local:.3g}, "
          f"largest normalized norm={max_white:.5g}")


def check_scalar_trace():
    x = (np.arange(256)+.5)/256
    z = x[:,None]-x[None,:]
    for eps in [.2,.05,.01]:
        D = z/(z*z+eps*eps)/len(x)
        comm = x[:,None]*D-D*x[None,:]
        err = np.linalg.norm(comm-1/len(x))
        norm = eigh(1j*D, eigvals_only=True)[-1]
        assert 0 < norm < np.pi and np.min(comm)>-1e-15
        print(f"eps={eps}: scalar kernel norm={norm:.5f}, "
              f"commutator Hilbert-Schmidt error={err:.5f}")


if __name__ == "__main__":
    for shift in (1,9,97):
        check_compensation(shift)
    check_scalar_trace()
