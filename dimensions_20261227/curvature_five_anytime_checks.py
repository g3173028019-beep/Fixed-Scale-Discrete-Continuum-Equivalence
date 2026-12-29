"""Finite algebraic diagnostics of CV-A. Neither the manifold nor its heat is truncated."""

from fractions import Fraction as F
from itertools import product

import numpy as np


def paths():
    count = 0
    for l, D, den in product((2,4,9,16,25), (7,99,4999), (4,5,100)):
        theta = F(1,den*(D+1)*l*l)
        x = [F(0)]*(l+1)
        x[l] = F(1)  # represents actual x_l divided by sqrt(D*l)
        x[l-1] = 1-D*l*theta
        for k in range(l-1,0,-1):
            x[k-1] = (2-theta)*x[k]-x[k+1]
        d = theta+(x[1]-x[0])/x[0]
        F2 = D*l/(D*l+sum(t*t for t in x[:-1]))
        assert min(x) >= F(3,4) and max(x)<=1 and 0<=d<=1
        assert F2 >= F(D,D+1)
        assert 1-x[l-1] == D*l*theta and (1+d-theta)*x[0]==x[1]
        assert all((2-theta)*x[j]==x[j-1]+x[j+1] for j in range(1,l))
        count += 1
    print("CV-A exact:",count,"weighted terminal path identities")


def cross_and_compression():
    rng = np.random.default_rng(314159)
    n, m = 16, 2
    angles = np.minimum(np.pi/2,.047+np.arange(n)*.16)
    u, v = np.cos(angles),np.sin(angles)
    u[angles==np.pi/2]=0
    w = np.zeros((n,6))
    for i in range(n):
        k,b = divmod(i,4)
        w[i,k:k+2] = np.cos(b*np.pi/8),np.sin(b*np.pi/8)
    data = rng.normal(size=(n,n))
    A = (data + data.T)/5
    B = A*(1-np.outer(u,u))/np.outer(v,v)
    E = B - (w@w.T)*A
    error = np.max(abs(np.outer(u,u)*A+np.outer(v,v)*((w@w.T)*A+E)-A))
    pi = .99987
    for i in range(6):
        h = rng.normal(size=n)
        R = np.zeros(n)
        if i<m:
            R=u*h/np.sqrt(pi)
        else:
            R[u>0]=h[u>0]
            R[0] /= u[0]*np.sqrt(pi)
        z=(h-np.sqrt(pi)*u*R)/v
        if i<m:
            error = max(error,np.max(abs(z-v*h)))
        else:
            error = max(error,abs(z[0]))
        error = max(error,np.max(abs(np.sqrt(pi)*u*R+v*z-h)))
    assert error<1.e-12
    print("CV-A numerical: overlapping compression and root cross residual",error)


def labels():
    eps = .125
    c = ((1+eps**2)**1.5-1)/(3*eps**2)
    sigma = eps*np.sqrt(1-c)/np.sqrt(1+eps**2)
    r = (1+eps*np.sqrt(c))/np.sqrt(1+eps**2)
    pairs = [(i,j) for i in range(2) for j in range(i,4)]
    basis = []
    svals = []
    pvals = []
    for (x,y,z), z0, xi, s, om in product(product((-1,1),repeat=3),(-1,1),
            product((-1,0,1),repeat=2),product((-1,1),repeat=2),product((-1,1),repeat=3)):
        basis.append([x,y,z,x*y,x*z,y*z,x*y*z])
        svals.append([z0,*xi,*s,*om])
        pvals.append(np.prod([.5 if j==0 else .25 for j in xi])/512)
    p = np.array(pvals)
    basis = np.asarray(basis,dtype=float)
    s = np.asarray(svals,dtype=float)
    V = s[:,1:5].copy()
    V[:,:2]*=np.sqrt(2.)
    T = np.column_stack([V[:,i]*V[:,j]-(i==j) for i,j in pairs])
    a = np.random.default_rng(42).normal(size=(len(pairs),3))*.06
    G = a.T@a
    eig,Q = np.linalg.eigh(np.eye(3)-G)
    assert min(eig)>.5
    W = T@a+s[:,5:]@((Q*np.sqrt(eig))@Q.T)
    A = ((1+eps*np.sqrt(c)*s[:,0,None])*basis/np.sqrt(1+eps**2)
         + sigma*np.column_stack([V,W]))
    err = max(abs(p.sum()-1),np.max(abs(p@A)),np.max(abs(A.T@(p[:,None]*A)-np.eye(7))))
    for i in range(2):
        target = basis.T@((p*basis[:,i])[:,None]*basis)
        for j in range(4):
            delta = sigma**3*a[pairs.index(tuple(sorted((i,j))))]
            target[j,4:] += delta
            target[4:,j] += delta
        test = A.T@((p*A[:,i])[:,None]*A)
        err = max(err,np.max(abs(test-target)))
    # Force the nonroot conditional expectation near an extreme point.
    weights = ((s[:,0]==1)&(V[:,0]==0)&(V[:,1]==0)&
               (basis[:,0]==1)&(basis[:,1]==-1)).astype(float)
    weights /= p@weights
    coeff = a[:,0]*.25
    Fv = T@coeff
    v = p@(Fv**2)
    C = Fv + np.sqrt((1-v)*weights)*s[:,5]
    err = max(err,abs(p@C),abs(p@(C**2)-1),np.max(abs((p*C)@A[:,:4])))
    err = max(err,np.max(abs((p*C**2)@A[:,:2]-(1-v)*r*np.array([1,-1]))))
    for k,(i,j) in enumerate(pairs):
        err = max(err,abs((p*C*A[:,i])@A[:,j]-sigma**2*coeff[k]))
    assert err<1.e-12
    print("CV-A numerical:",len(p),"outcomes, simultaneous conditional moment max error",err)


if __name__=="__main__":
    paths()
    cross_and_compression()
    labels()
