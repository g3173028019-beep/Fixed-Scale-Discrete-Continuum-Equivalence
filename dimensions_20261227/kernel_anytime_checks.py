"""Checks for the signed angular law and overlap in kernel_anytime.md.
Finite local identities only. The high shell is a two-level sample.
"""
from itertools import product
import numpy as np

def neg(p):
    return tuple(-x for x in p)
def add(p,q):
    return tuple(x+y for x,y in zip(p,q))
def norm(p):
    return max(abs(x) for x in p)
def w(p,q):
    if norm(p)<=2 and norm(q)<=2:
        return 1.
    if min(norm(p),norm(q))<=2:
        return 1.+1.e-6
    return 1/np.cos(.001*(norm(p)-norm(q)))

def check():
    O=[(1,0),(-1,0),(0,1),(0,-1)]
    I=[p for p in product(range(-4,5),repeat=2) if norm(p)>0]
    U=[p for p in I if p not in O]
    ix={p:j for j,p in enumerate(U)}
    e=.1
    c=((1+e*e)**1.5-1)/(2*e*e)
    kap=e**3*(1-c)**1.5/(1+e*e)**1.5
    triples=[(s,p,neg(add(s,p))) for s in O for p in I if add(s,p) in I]
    req=np.array([w(u,v) for s,u,v in triples])
    cubic=np.zeros(len(triples),complex)
    cov=np.zeros((len(U),len(U)),complex)
    involution=[ix[neg(p)] for p in U]
    maxrows=0.
    for x,y in product((1.,1j,-1.,-1j),repeat=2):
        xi=dict(zip(O,(x,np.conj(x),y,np.conj(y))))
        F=np.zeros_like(cov)
        for (s,p,q),val in zip(triples,req):
            if p in ix and q in ix:
                F[ix[p],ix[neg(q)]]=np.conj(xi[s])*(val-1)/kap
        assert np.allclose(F,F.conj().T)
        assert np.allclose(F[np.ix_(involution,involution)],F.conj())
        maxrows=max(maxrows,np.max(abs(F).sum(axis=1)))
        eig,B=np.linalg.eigh(np.eye(len(U))+F)
        root=(B*np.sqrt(eig))@B.conj().T
        M=root@root.conj().T
        assert np.max(abs(root).sum(axis=1))<2.
        cov+=M/16
        for j,(s,p,q) in enumerate(triples):
            if p in ix and q in ix:
                cubic[j]+=xi[s]*M[ix[p],ix[neg(q)]]/16
    achieved=(1+2*c*e**2)/(1+e**2)**1.5+kap*cubic
    err=np.max(abs(achieved-req))
    cov_err=np.max(abs(cov-np.eye(len(U))))
    print('oriented triples, max covariance row perturbation:',len(triples),maxrows)
    print('third-moment and covariance residual:',err,cov_err)
    assert err<1.e-12 and cov_err<1.e-12 and maxrows<.5
    # Angle overlap and two real shift entries, including the quarter turn.
    angles=np.linspace(0,np.pi/2,201)
    hit=0.
    for t,u in zip(angles,angles[1:]):
        omega=1/np.cos(t-u)
        for c0 in (1/np.sqrt(2),1j/np.sqrt(2)):
            den=np.sin(t)*np.sin(u)
            gamma=(1-1/4096)**2
            remainder=c0*den*(omega-gamma)
            head=c0*np.cos(t)*np.cos(u)*omega
            out=head+c0*gamma*den+remainder
            hit=max(hit,abs(out-c0))
    print('boundary and nonhead overlap error:',hit)
    assert hit<1.e-14

if __name__=='__main__':
    check()
