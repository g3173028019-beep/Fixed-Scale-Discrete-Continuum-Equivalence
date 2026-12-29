"""Numerical checks of KL recombination, local QR, Hilbert grids and phase margins."""
import numpy as np
from collections import defaultdict

def adj(A):
    return A.conj().T

def sup(A):
    return np.max(abs(A),initial=0)

def circuit(n):
    F = np.exp(2j*np.pi*np.outer(np.arange(n),np.arange(n))/n)/np.sqrt(n)
    A = F.copy()
    out=[]
    for t in range(1,2*n-2):
        B=np.eye(n,dtype=complex)
        for j in range(n-1):
            i=n+2*j-t
            if j<i<n:
                u,v=A[i-1:i+1,j]
                scale=np.hypot(abs(u),abs(v))
                if scale>0:
                    B[i-1:i+1,i-1:i+1]=np.array([[u.conjugate(),v.conjugate()],[-v,u]])/scale
        A=B@A
        out.append(adj(B))
    assert sup(A-np.diag(np.diag(A)))<1.e-13
    out.append(np.diag(np.diag(A)))
    U=np.eye(n,dtype=complex)
    for B in out:
        assert np.max(np.sum(abs(B)>0,axis=0))<=2
        U=U@B
    assert sup(F-U)<1.e-13
    return sup(F-U)

def hilbert(level):
    out=[(0,0)]
    for j in range(level):
        L=2**j
        prev=out
        out=([(v,u) for u,v in prev]+[(u,v+L) for u,v in prev]
            +[(u+L,v+L) for u,v in prev]+[(2*L-1-v,L-1-u) for u,v in prev])
    return out

def phase():
    lo,hi=7.98,8.
    A=2*(16*np.pi)**2/(3*lo)
    lower=1.336*7/32-2/(lo-1)-1.336**2/(4*A)
    assert lower>.003 and 2**(3*.999)>lo and 2**(3*1.001)>hi
    x=np.linspace(.2,.8,30101)
    m1=2*np.sin(np.pi*x)-2/(lo-1)-2*np.pi*x/(hi-1)
    m2=2*np.sin(np.pi*x/4)-np.pi*x/2/(hi-1)-2*np.abs(np.sin(16*np.pi*x))/lo-2/(lo*(lo-1))
    assert m1.min()>.1 and m2.min()>lower
    return lower, m1.min(), m2.min()

def merged():
    # One shift pair. Check scalar recurrence after a Fourier layer is undone.
    # eta near 1 keeps values in floating-point range over all tested products.
    k=np.arange(40,46,dtype=float)
    w=lambda x: np.exp(-.003*(x-41)**2)
    eta=.99991
    e=200.
    amps=[.85**j for j in range(10)]
    def raw(state):
        z,b,v,t=state
        return w(k+z)*eta**(b*(k*k-e)+2*k*t)
    def dest(g,s):
        z,b,v,t=g
        return z,b+1,v+s,t+v
    in_edges={((0,0,0,0),0):[]}
    biggest=0
    maxerr=0.
    for l in range(7):
        next_edges=defaultdict(list)
        for (g,tag),incoming in in_edges.items():
            z,b,v,t=g
            # Terms of the backward and forward recursion, indexed by target states.
            terms=defaultdict(lambda: np.zeros(2,complex))
            terms[dest(g,0)][0]+=amps[l]*eta**(e+v*v)
            for s in (-1,1):
                terms[dest(g,s)][1]+=-1j*s*amps[l]*eta**(e+v*v)/np.sqrt(2)
            expected=defaultdict(lambda: np.zeros((2,len(k)),complex))
            base=amps[l]*raw(g)*eta**((k+v)**2)
            expected[v][0]+=base
            for s in (-1,1):
                expected[v+s][1]+=-1j*s*base/np.sqrt(2)
            for (gp,tagp),a in incoming:
                c=amps[l-1]*a.conjugate()
                terms[gp][0]-=c
                expected[gp[2]][0]-=c*raw(gp)
                if tagp:
                    terms[gp][1]-=c*tagp
                    expected[gp[2]][1]-=c*tagp*raw(gp)
                else:
                    for s in (-1,1):
                        terms[(s,0,s,0)][1]+=1j*s*c/np.sqrt(2)
                        expected[s][1]+=1j*s*c*w(k+s)/np.sqrt(2)
            for go,tot in terms.items():
                for sign in (-1,1):
                    a=(tot[0]+sign*tot[1])/(2*amps[l+1])
                    next_edges[(go,sign)].append(((g,tag),a))
                    expected[go[2]][0]-=a*amps[l+1]*raw(go)
                    expected[go[2]][1]-=sign*a*amps[l+1]*raw(go)
            err=max(sup(x) for x in expected.values())
            maxerr=max(maxerr,err)
        biggest=max(biggest,max(map(len,next_edges.values())))
        in_edges=next_edges
    assert maxerr<1.e-10 and biggest>2
    print('depth-7 nodes, largest merged parent count, max residual:',len(in_edges),biggest,maxerr)

if __name__=='__main__':
    print('largest local unitary reconstruction error:',max(circuit(n) for n in [2,3,4,7,20,32]))
    path=hilbert(8)
    assert len(set(path))==4**8
    assert all(path[:4**s]==hilbert(s) for s in (0,2,4,6))
    assert all(abs(p[0]-q[0])+abs(p[1]-q[1])==1 for p,q in zip(path,path[1:]))
    print('nested Hilbert slots:',len(path))
    print('phase separation quadratic bound and two sampled bounds:',*phase())
    merged()
