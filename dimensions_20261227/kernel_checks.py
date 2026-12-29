"""Finite checks of the two-shift sparse heat-equation solver in kernel_sparse.md.
This is a finite algebra test, not a finite torus or a probability-chain test.
"""
from collections import defaultdict
import numpy as np
from scipy.sparse import coo_matrix

def adj(X):
    return np.asarray(X).conj().T

def sup(X):
    return float(np.max(np.abs(X), initial=0))

def exercise():
    # Four slots with a guard at both ends, plus one external anchor frequency.
    M, n, m = 4, 5, 2
    t = [3.e-4, 0.02]
    lam = np.diag(np.array([0.71,0.42,0.24,0.13,0.80])*1.e-7)
    E = np.eye(n, dtype=complex)[:, -1:]
    theta = 2*np.pi*np.arange(M)/M
    f = np.array([np.sqrt(2)*np.cos(theta),np.sqrt(2)*np.sin(theta)]).T
    H = np.array([[1,1],[1,-1]])/np.sqrt(2)
    F1 = np.kron(np.eye(2), H) @ np.eye(M)[[0,2,1,3]]
    F0 = np.exp(1j*np.outer(theta, np.arange(M)))/np.sqrt(M)
    Fs = [F0, F1, np.eye(M)]
    Bs = [Fs[k] @ adj(Fs[k+1]) for k in (0,1)]
    for B in Bs:
        assert np.max(np.sum(abs(B)>1.e-12, axis=0)) == 2
        assert np.max(np.sum(abs(B)>1.e-12, axis=1)) == 2
    cyclic = np.roll(np.eye(M),1,axis=0)
    shift = np.diag(np.ones(n-1),-1)
    factors = [1/np.sqrt(2), -1j/np.sqrt(2)]
    Aterms = [(c*shift,c.conjugate()*shift.T) for c in factors]
    Cterms = [(c*cyclic,c.conjugate()*cyclic.T) for c in factors]
    A = [x+y for x,y in Aterms]
    for i in range(m):
        assert sup(adj(F0) @ np.diag(f[:,i]) @ F0 - sum(Cterms[i])) < 1.e-14
    w = np.array([0.,0.72,0.65,0.,0.])
    b = np.sqrt(1-w**2)
    qrows, drows, jrows, links, internal = [], [], [], [], []
    def register(q, d, j=None):
        z = len(qrows)
        qrows.extend(q)
        drows.extend(d)
        jrows.extend(j if j is not None else np.zeros((len(q),1)))
        return np.arange(z, z+len(q))
    def edge(x,y,T):
        links.append((x,y,T))
        if not np.array_equal(x,y):
            links.append((y,x,adj(T)))
    def sparse():
        ir, ic, data = [],[],[]
        for ix,iy,block in links:
            a,b = np.nonzero(abs(block)>0.)
            ir.extend(ix[a])
            ic.extend(iy[b])
            data.extend(block[a,b])
        size = len(qrows)
        return coo_matrix((data,(ir,ic)), shape=(size,size)).tocsr()
    def tree(level, raw, d, parent=None):
        ix = register(Fs[level] @ raw,d)
        if parent is not None:
            edge(parent[0],ix,t[level-1] * Bs[level-1])
        if level==2:
            return
        internal.extend(ix)
        pieces = [(0,raw @ lam)]
        for i in range(m):
            pieces.extend((i+1,raw @ lam @ z) for z in Aterms[i])
        if parent is not None:
            # In this two-level test the sole reversal is at the root.
            pieces.append((0,-t[0]*parent[1]))
            for i in range(m):
                pieces.extend((i+1,-t[0]*z @ parent[1]) for z in Cterms[i])
        for i,z in pieces:
            for s in (1,-1):
                label = np.zeros((M,m))
                label[:,max(0,i-1)] = s
                child = z*(s if i else 1)/(2*t[level])
                tree(level+1, child, label, (ix,raw))
    tree(0,np.diag(w)[:M],f)
    ntree = len(qrows)
    for i in range(m):
        for p in range(n-1):
            r = A[i][p,p+1]*(1-w[p]*w[p+1])
            for s in (1,-1):
                q = np.zeros((1,n),complex)
                q[0,p:p+2] = np.sqrt(abs(r)/128)*np.array([1,s*r/abs(r)])
                d = np.zeros((1,m))
                d[0,i]=s*64
                register(q,d)
    register(adj(E)/4,np.zeros((1,m)),np.array([[4.]]))
    grouped = [np.arange(m+1)*n+p for p in range(n)]+[np.array([(m+1)*n])]
    # Reserve an ample identical list size on each type in this test.
    sizes = [400]*n + [1]
    res = defaultdict(list)
    res[n].append(register(np.zeros((1,n)),np.zeros((1,m)),np.array([[1.]])))
    Dsimplex = [[1,0],[0,1],[-1,-1]]
    for p in range(n):
        q = np.zeros((m+1,n),complex)
        q[:,p]=b[p]/(2*np.sqrt(3*sizes[p]))
        for _ in range(sizes[p]):
            res[p].append(register(q,Dsimplex))
    available = 1-np.sum(abs(np.asarray(qrows))**2,axis=0)
    assert np.all(available>0.)
    register(np.diag(np.sqrt(available)),np.zeros((n,m)))
    Q,DD,J = map(np.asarray, (qrows,drows,jrows))
    F = np.column_stack([Q,*(Q*DD[:,i:i+1] for i in range(m)),J])
    C = np.column_stack([np.eye(n),*A,E])
    G = Q @ lam @ C
    gram_error = sup(adj(Q) @ F-C)
    assert gram_error<2.e-13
    Hprime = G-sparse() @ F
    internal_error = sup(Hprime[internal])
    assert internal_error < 1.e-15
    used = np.zeros(n+1,int)
    skip = set(internal)
    for p,v in res.items():
        for row in v:
            skip.update(row)
    def R(p,ix):
        return F[np.ix_(ix, grouped[p])]
    for a in range(len(qrows)):
        if a in skip:
            continue
        for p,g in enumerate(grouped):
            val = Hprime[[a]][:,g]
            if sup(val)<1.e-18:
                continue
            ix = res[p][used[p] if p<n else 0]
            used[p]+=1
            edge(np.array([a]),ix,val @ np.linalg.inv(R(p,ix)))
    Hsecond = G-sparse() @ F
    compat = adj(F) @ Hsecond
    assert sup(compat-adj(compat))<1.e-15
    for p in range(n+1):
        for q in range(p,n+1):
            left = [adj(R(p,i)) @ Hsecond[np.ix_(i,grouped[q])] for i in res[p]]
            right = [adj(R(q,i)) @ Hsecond[np.ix_(i,grouped[p])] for i in res[q]]
            def finish(i,j,Y):
                u,v=res[p][i],res[q][j]
                T=adj(np.linalg.inv(R(p,u))) @ Y @ np.linalg.inv(R(q,v))
                edge(u,v,T)
            if p==q:
                for i in range(len(left)-1):
                    finish(i,i+1,left[i])
                    left[i+1]-=adj(left[i])
                finish(-1,-1,(left[-1]+adj(left[-1]))/2)
            elif q==n:
                for i,Y in enumerate(left):
                    finish(i,0,Y)
            else:
                for i in range(len(left)):
                    finish(i,i,left[i])
                    right[i]-=adj(left[i])
                    if i+1<len(left):
                        finish(i+1,i,adj(right[i]))
                        left[i+1]-=adj(right[i])
    S = sparse()
    herm = sup((S-S.getH()).data)
    resid = sup(S @ F-G)
    print('tree rows, total rows, largest reservoir usage:',ntree,S.shape[0],max(used))
    print('Gram, internal equations, Hermitian, full equations:',gram_error,internal_error,herm,resid)
    assert herm<1.e-13 and resid<1.e-14

if __name__ == '__main__':
    exercise()
