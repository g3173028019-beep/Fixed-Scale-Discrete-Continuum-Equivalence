from itertools import product
from collections import Counter
from math import floor,log2
import numpy as np

H0=7
M=16*H0
q=6
def group(k,t):
    s=1 if t<H0 else (1<<int(log2(t//H0)))
    return (s,k//s)
def center(G,t):
    s,a=G
    return M*a*s-(a%2)*max(0,16*(t-H0*s))
def pos(j,k,c,r,v):
    Ej=1<<j
    t=max(r,v)
    x=M*j+(min(t,Ej) if c==0 else Ej+c)
    y=center(group(k,t),t)+t+v-r
    return (x,y,t) if j<k else (y,x,t)
def test_addresses():
    counts=[Counter(),Counter()]
    maxt=0
    for j in range(1,6):
        E=1<<j
        for t in range(2*E+1):
            present={}
            for k in range(1,20):
                if k==j: continue
                G=group(k,t)
                if t>0: maxt=max(maxt,abs(center(G,t)-center(group(k,t-1),t-1)))
                if t<q: assert G==(1,k)
                if t<min(E,q):
                    tile=tuple(a//M for a in pos(j,k,0,t,0))
                    assert tile==(min(j,k),max(j,k),0)
                present[G,j<k]=k
            for k in present.values():
                for r,v in [(r,t) for r in range(t+1)]+[(t,v) for v in range(t)]:
                    for c in range(E):
                        counts[int(j<k)][pos(j,k,c,r,v)]+=1
    print('counts and multiplicities',[(sum(c.values()),max(c.values())) for c in counts],maxt)
    assert all(max(c.values())<=4 for c in counts) and maxt<=16

def test_compression():
    rng=np.random.default_rng(194)
    n,k=67,29
    labels=np.arange(11,11+k)
    alpha=rng.uniform(size=k)
    alpha/=np.linalg.norm(alpha)
    f=rng.normal(size=(n,n))
    F=f.T@f
    S=F/np.linalg.norm(F)
    s,U=np.linalg.eigh(S)
    js=[]
    for t in range(n):
        groups=set(group(k,t) for k in labels)
        V=np.array([alpha*[group(k,t)==G for k in labels] for G in groups])
        V/=np.linalg.norm(V,axis=1)[:,None]
        js.append(V)
    V=np.vstack(js)
    levels=np.repeat(np.arange(n),[len(w) for w in js])
    Q=(V@alpha)[:,None]*U[levels]
    J=(V@V.T)*S[levels[:,None],levels[None,:]]
    r1=np.linalg.norm(Q.T@Q-np.eye(n))
    r2=np.linalg.norm(J@Q-Q*s)
    print('gram and transfer errors',r1,r2)
    assert r1<1e-12 and r2<1e-12
if __name__=='__main__':
    test_addresses()
    test_compression()
