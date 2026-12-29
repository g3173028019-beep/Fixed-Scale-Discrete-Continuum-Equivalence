"""Finite checks for CC, CL, CE4 and CE5. No infinite conclusion uses truncation."""
from fractions import Fraction as Q
import sympy as sp
import numpy as np


def strip(L):
    # Unscaled Hermite multiplication and differentiation on the first L+2 rows.
    n = L+2
    D = sp.zeros(n)
    C = sp.zeros(n)
    for i in range(n-1):
        D[i, i+1] = D[i+1, i] = sp.sqrt(i+1)
        C[i, i+1] = -sp.sqrt(i+1)/2
        C[i+1, i] = sp.sqrt(i+1)/2
    P = sp.diag(*([1]*(L+1)+[0]))
    R = sp.diag(*([1]*L+[0, 0]))
    K = R*C*R
    G = D*K-K*D
    H = D*R-R*D
    tensor = sp.kronecker_product
    A = tensor(P, P)-tensor(R, G)
    B = tensor(H, K)
    M = tensor(R*D, G)-tensor(H, K*D)
    for T in (A,B,M):
        assert T.T == T
        assert T == tensor(P, P)*T*tensor(P, P)
    for x,y in [(sp.Rational(1, 3), sp.Rational(-2, 7)),(0,0)]:
        def pol(z):
            u = [sp.S.One,z]
            for j in range(1,L):
                u.append(sp.simplify((z*u[j]-sp.sqrt(j)*u[j-1])/sp.sqrt(j+1)))
            return sp.Matrix(u+[0])
        t = tensor(pol(x),pol(y))
        err = (M+x*A+y*B)*t-x*t
        assert all(sp.simplify(e)==0 for e in err)
    # Every row of A,B is in the three outermost strips.
    for u in range(max(0,L-2)):
        for v in range(max(0,L-2)):
            assert A.row(u*n+v).is_zero_matrix and B.row(u*n+v).is_zero_matrix
    return M.rows


print("CC exact symmetric pencils on padded slot counts", [strip(L) for L in (2,3,5)])
assert sum(Q(w)*x for w,x in [(Q(1,3),0),(Q(1,2),1),(Q(1,6),3)]) == 1
assert sum(Q(w)*x*x for w,x in [(Q(1,3),0),(Q(1,2),1),(Q(1,6),3)]) == 2
count=0
for d in (Q(1),Q(5,4),Q(2),Q(5)):
    l=-1/d
    T=d+l
    poly=lambda x:x*x-T*x-1
    for a in (Q(1,3),Q(4,5),Q(9,10),Q(99,100)):
        b=a*a
        for bp in (a**3,a**4):
            theta=(1+bp/b)/2
            for x in (d+Q(1,1000),d+Q(1,3),2*d,20*d,100*d):
                m=b*x
                z=d+theta*(x-d)
                c=bp*poly(x)
                assert l<m<z and 0<c<(m-l)*(z-d) and c>poly(m)
                count+=1
print("CL fifth alphabet second and fourth moments exact; CE4 strict chord tests",count)
r1=Q(3,1)*Q(3*5,9*11)
assert r1==Q(5,11) and r1!=Q(3,5)
print("CM1 weighted tetrahedral moment",r1)
rng=np.random.default_rng(439)
largest=0
for N in (4,8,20,50):
    amplitudes=rng.uniform(.1,1,size=N)
    F=np.diag(amplitudes)
    O=np.linalg.qr(rng.normal(size=(N+5,N)))[0]
    z=rng.normal(size=N)
    err=np.linalg.norm((O@F).T@(O@(z/amplitudes))-z)
    largest=max(largest,err)
    assert err<1e-11
    R=rng.normal(size=(N+2,N))
    V=rng.normal(size=(N+2,N+2))
    G=np.linalg.inv(R.T@R)
    Z=(V+V.T)@R
    M=Z@G@R.T+R@G@Z.T-R@G@(R.T@Z)@G@R.T
    assert np.linalg.norm(M@R-Z)<1e-6
    trace_cost=sum(np.exp(-np.arange(1,N+1)))
    assert trace_cost<=1/(np.e-1)+1e-14
print("CL7 repair and CE5 private trace checks passed; largest CW3 residual",largest)



for N in (2,8,20,40):
    raw=2.0**(-np.arange(N))
    v=raw/np.linalg.norm(raw)
    u=np.ones(N)/np.sqrt(N)
    c=np.cumsum(v*v-u*u)
    J=np.diag(u*u-np.r_[0,c[:-1]])+np.diag(c[:-1],1)
    D=J/(v[:,None]*u[None,:])
    # Residuals in charge coordinates avoid amplifying roundoff in the small tail.
    assert np.linalg.norm(v*(D@u-v))<2e-13
    assert np.linalg.norm(u*(D.T@v-u))<2e-13
print("CG bidiagonal charge identities checked on sizes 2, 8, 20 and 40")



# A path of energy groups with a localized pair seed. Check the skew repair of CT/CP.
for n in [1,2,4,9]:
    c=3
    d=3
    V0=rng.normal(size=(n*(d+1),d))
    V=np.linalg.qr(V0)[0]
    z=rng.normal(size=(d,c))
    v=rng.normal(size=(n*(d+1),c))
    u=V@z+v-V@(V.T@v)
    T=rng.normal(size=(d,d)); T=(T+T.T)/2
    w=rng.uniform(.02,.03,size=n)
    a=np.sqrt(1-w@w)
    M=[]
    H=[]
    for j in range(n):
        s=slice((d+1)*j,(d+1)*(j+1))
        Qj=np.vstack([a*V[s],w[j]*np.eye(d),np.zeros((c,d))])
        zj=np.vstack([a*u[s],w[j]*z,w[j]*np.eye(c)])
        M.append(np.hstack([Qj,zj]))
        H.append(Qj@T@np.hstack([np.eye(d),z]))
    J=[np.linalg.pinv(P) for P in M]
    D=[P.T@G-G.T@P for P,G in zip(M,H)]
    assert np.max(np.abs(sum(D)))<1e-12
    blocks=d+1+d+c
    S=np.zeros((n*blocks,n*blocks))
    for j in range(n-1):
        F=sum(D[:j+1])
        X=.5*J[j].T@F@J[j+1]
        sl=slice(j*blocks,(j+1)*blocks)
        sr=slice((j+1)*blocks,(j+2)*blocks)
        S[sl,sr]=X
        S[sr,sl]=X.T
    W=np.vstack(M); G=np.vstack(H)
    residual=G-S@W
    for j in range(n):
        sl=slice(j*blocks,(j+1)*blocks)
        Y=residual[sl]; P=M[j]; R=J[j]
        S[sl,sl]=Y@R+R.T@Y.T-R.T@(P.T@Y)@R
    assert np.max(np.abs(S-S.T))<1e-8 and np.max(np.abs(S@W-G))<1e-8
print("CT and CP skew repairs checked at component sizes 1, 2, 4 and 9")



# C1 finite reverse triangular factorization. Completion rows occur at interval starts.
for n in [12,80,128]:
    starts=np.arange(n)
    ends=starts+rng.integers(0,12,size=n)
    slots=[];supports=[]
    for tick in range(n+12):
        ids=np.flatnonzero((starts<=tick)&(ends>=tick))
        for uu in range(2):
            row=np.zeros(n)
            if len(ids):
                chosen=ids[rng.uniform(0,1,size=len(ids))<.65]
                row[chosen]=rng.normal(size=len(chosen))
            slots.append(row);supports.append(tick)
    D=np.vstack(slots);D=D/np.maximum(np.linalg.norm(D,axis=0),1e-10)
    C=np.eye(n)*.99-.01*D.T@D
    W=np.linalg.cholesky(C[::-1,::-1])[::-1,::-1]
    assert np.max(np.abs(W@W.T-C))<1e-12
    idx=np.argwhere(abs(W)>1e-14)
    assert all(i<=j and ends[i]>=starts[j] for i,j in idx)
print("C1 reverse Cholesky support and Gram verified at 12, 80 and 128 intervals")
