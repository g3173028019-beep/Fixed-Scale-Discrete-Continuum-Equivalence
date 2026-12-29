"""Independent finite tests for the simultaneous dilation and local-family bounds."""

from fractions import Fraction as F
from itertools import product
import numpy as np


def simultaneous_dilation(p, m, seed):
    """Enumerate all signs for p probes and m remaining coordinates."""
    rng = np.random.default_rng(seed)
    axes = np.array([x for x in product([-1, 0, 1], repeat=p) if any(x)], float)
    axes /= np.linalg.norm(axes, axis=1)[:, None]
    M = len(axes)
    squares = np.einsum("hi,hj->ijh", axes, axes)
    cubes = np.einsum("ijh,hk->ijkh", squares, axes)
    assert np.linalg.matrix_rank(cubes.reshape(-1, M)) == p*(p+1)*(p+2)//6
    gamma = rng.normal(size=M) / 3
    tensor = cubes @ gamma
    v = rng.normal(size=(p,p,m)) / 4
    v = (v+v.swapaxes(0,1))/2
    D = rng.normal(size=(p,m,m)) / 4
    D = (D+D.swapaxes(1,2))/2
    b = np.linalg.lstsq((p/M)*squares.reshape(-1,M), v.reshape(-1,m), rcond=None)[0]
    R = 64.
    weights = np.array([p/(2*M*R**2), p/(8*M*R**2)])
    delta = gamma[:,None] * np.array([-1/3,1/6]) / R**3
    b0 = -weights.sum()*b.sum(axis=0)/(1-M*weights.sum())
    W = np.eye(m) - weights.sum()*b.T@b - (1-M*weights.sum())*np.outer(b0,b0)
    assert np.linalg.eigvalsh(W)[0] > 0.5
    signs = np.array(list(product([-1,1], repeat=m)),float)
    rows = [np.r_[1.,np.zeros(p),b0]]
    masses = [1-M*weights.sum()]
    for h,a in enumerate(axes):
        for j,sign in product(range(2),[-1,1]):
            mass = (weights[j]+sign*delta[h,j])/2
            assert mass > 0
            y = sign*(j+1)*R*a
            if j == 0 and np.sum(a==1) == 1:
                i = int(a.argmax())
                S = (W/p + sign*D[i]/R)/(2*mass)
                vectors = b[h]+signs@np.linalg.cholesky(S).T
            else:
                vectors = b[h:h+1]
            for z in vectors:
                rows.append(np.r_[1.,y,z])
                masses.append(mass/len(vectors))
    A = np.array(rows)
    masses = np.array(masses)
    err = np.max(abs(A.T@(A*masses[:,None])-np.eye(1+p+m)))
    for i in range(p):
        B = np.zeros((1+p+m,1+p+m))
        B[0,i+1]=B[i+1,0]=1
        B[1:p+1,1:p+1] = tensor[i]
        B[1:p+1,p+1:] = v[i]
        B[p+1:,1:p+1] = v[i].T
        B[p+1:,p+1:] = D[i]
        computed = A.T@(A*(masses*A[:,1+i])[:,None])
        err = max(err,np.max(abs(computed-B)))
    assert err < 1e-10
    print(f"p={p}, tail={m}, atoms={len(A)}, max matrix error={err:.3g}")


def local_margins():
    """Check independent derivative and geometric bounds using rational numbers."""
    A,B,E,b,eps = map(F,["0.502","0.75","1.127","0.217","0.0625"])
    bp,bpp = F(".018"), F(".021")
    assert (A/2)*eps/(1-eps)**2 < bp
    assert (A/2)*(eps/(1-eps)**2+2*eps**2/(1-eps)**3) < bpp
    q,qp,qpp = F(".047"),F(".125"),F(".50")
    assert F(".002")*F("1.125") > q*q
    assert E*b*bp/(B*q)<qp
    assert ((E/B)*(bp**2+b*bpp)+qp**2)/q<qpp
    assert bp**2+qp**2<F(".13")**2
    assert bpp**2+qpp**2<F(".51")**2
    j1,j2=F(".185"),F(".58")
    assert A*4*F(".13")**2<j1**2
    assert A*(8*F(".13")**2+2*F(".51"))<j2
    assert j2/2+j1*j1/4<F(1,3)
    s,u,Y,Z,W=map(F,[".125",".0625",".75","1.25","1.125"])
    assert s*(1-u)*(Z-F(".180"))*W>F(".14")
    assert min((1-u)*s*(Z-F(".180"))*(1-s*W)/2,
               (1-u)*(1-s*(Y+Z))*s*W/2)>F(".04")
    margin=F(".143")
    assert (1-2*s*W)*(Z-F(".215"))>margin
    assert (W-margin)*F("3.99")>F("1.925")
    assert (1-W/1600)*Z+W-2*margin>F("1.925")
    assert (1-W/1600)*(Y+Z-2*F(".215"))+W-2*margin>F("1.925")
    print("Exact rational checks passed for derivative, curvature and hopping margins.")


def scalar_supplement(s):
    """Check the polynomial dilation via the standardized uniform law."""
    from numpy.polynomial.legendre import leggauss, legvander
    x,w = leggauss(4*s+4)
    x,w = np.sqrt(3)*x,w/2
    R = 200.
    epsilon = .005
    exceptional = epsilon/(2*R**(2*s))
    j = np.arange(2*s+2)
    target = np.where(j%2,0.,epsilon*R**(j-2*s))
    basis = x[:,None]**j
    Q = basis@np.linalg.solve(basis.T@(w[:,None]*basis),target)
    assert np.max(abs(Q)) < .5
    Y = np.r_[x,-R,R]
    p = np.r_[w*(1-Q),exceptional,exceptional]
    A0 = legvander(Y/np.sqrt(3),s)*np.sqrt(2*np.arange(s+1)+1)
    H = A0[:-2].T@((w*x)[:,None]*A0[:-2])
    h = Y*A0[:,-1]-A0@H[:,-1]
    v = np.array([1.,-.5])
    D = np.array([[.1,.2],[.2,-.4]])
    b = (h/(p@h**2))[:,None]*v
    W = np.eye(2)-b.T@(p[:,None]*b)
    Dprime = D-b.T@((p*Y)[:,None]*b)
    rows = [np.column_stack([A0[:-2],b[:-2]])]
    masses = [p[:-2]]
    for n,sign in [(-2,-1),(-1,1)]:
        L = np.linalg.cholesky((W+sign*Dprime/R)/(2*exceptional))
        z = b[n]+np.array(list(product([-1,1], repeat=2)))@L.T
        rows.append(np.column_stack([np.tile(A0[n],(4,1)),z]))
        masses.append(np.full(4,exceptional/4))
    A,wp = np.vstack(rows),np.concatenate(masses)
    B = np.zeros((s+3,s+3))
    B[:s+1,:s+1],B[-2:,-2:] = H,D
    B[s,-2:],B[-2:,s] = v,v
    err = max(np.max(abs(A.T@(wp[:,None]*A)-np.eye(s+3))),
              np.max(abs(A.T@((wp*A[:,1])[:,None]*A)-B)))
    assert err<1e-10
    assert p@Y**(2*s+2)>w@x**(2*s+2)
    print(f"Scalar static degree={2*s+1}, max matrix error={err:.3g}")


if __name__ == "__main__":
    for p,m in [(1,3),(2,4),(3,6),(4,4)]:
        simultaneous_dilation(p,m,seed=31*p+m)
    for s in (1,2,3,4):
        scalar_supplement(s)
    local_margins()
