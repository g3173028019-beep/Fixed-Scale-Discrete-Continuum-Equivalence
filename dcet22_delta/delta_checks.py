"""Finite diagnostics for the family in compact.md. Run from this directory."""
from mpmath import mp
from pathlib import Path

# The odd marked equation cancels terms with a factor r**(L-1).
mp.dps = 190
r = mp.mpf(10)**8
q = r**(-mp.mpf(5)/4)
lines = ['DCO finite-chain diagnostics, 190 decimal digits.',
         'L   t   max relative identity error   smallest positive transition   sixth moment']
for L in [2, 3, 4, 6, 9, 12]:
    Z = sum(q**j for j in range(L))
    u1 = 2*Z/sum((q*r)**j for j in range(L))
    u = [mp.zero] + [u1*r**j for j in range(L)]
    m = [mp.zero] + [q**j/Z for j in range(L)]
    rho = [mp.zero] + [m[i]/u[i] for i in range(1,L+1)]
    rho[0] = 1-sum(rho)
    states = [(0,0)] + [(i,s) for i in range(1,L+1) for s in (-1,1)]
    g = mp.matrix([s*mp.sqrt(u[i]) for i,s in states])
    h = mp.matrix([u[i]-1 for i,s in states])
    wt = [rho[i]/(2 if i else 1) for i,s in states]
    W = mp.diag([mp.sqrt(x) for x in wt])
    U = mp.matrix([[1,g[j],h[j]] for j in range(len(states))])
    for t in [mp.one, 1+mp.sqrt(2)/10000]:
        b,c = (4/r)**t,(2/r)**t
        Q,R = mp.matrix(L+1),mp.matrix(L+1)
        for A,p,lo,a,factor in [(Q,rho,0,1,1-c),(R,m,1,2,1)]:
            for i in range(lo+1,L+1):
                A[i,i-1] = factor*mp.fsum(p[k]*(u[k]-a) for k in range(i,L+1))/(p[i]*(u[i]-u[i-1]))
                A[i-1,i] = p[i]*A[i,i-1]/p[i-1]
            for i in range(lo,L+1):
                A[i,i] = 1-mp.fsum(A[i,j] for j in range(lo,L+1))
        P = mp.matrix(len(states))
        for x,(i,s) in enumerate(states):
            for y,(j,z) in enumerate(states):
                odd = s*z*b*mp.sqrt(u[i]/u[j])*R[i,j] if i*j else 0
                P[x,y] = (Q[i,j]+odd)/(2 if j else 1)
                assert (P[x,y]>0 and abs(x-y)<=3) if abs(i-j)<=1 else P[x,y]==0
        S = mp.matrix([[mp.sqrt(wt[i]/wt[j])*P[i,j] for j in range(P.cols)] for i in range(P.rows)])
        T = mp.diag([1,b,c])
        M = mp.matrix([[0,1,0],[1,0,1],[0,1,0]])
        def residual(A,B):
            return max(abs(x-y)/max(1,abs(x),abs(y)) for x,y in zip(A,B))
        err = max(residual(S,S.T),residual((W*U).T*(W*U),mp.eye(3)),
                  residual(P*U,U*T),residual(P*mp.diag(g)*U,U*T*M))
        spectrum = mp.eigsy((S+S.T)/2,eigvals_only=True)
        assert abs(spectrum[P.rows-1]-1)<mp.mpf('1e-60')
        assert abs(spectrum[P.rows-2]-b)<mp.mpf('1e-60') and spectrum[P.rows-3]<b
        assert err<mp.mpf('1e-60')
        sixth = mp.fsum(p*x**6 for p,x in zip(wt,g))
        lines.append(f'{L:2}  '+ '   '.join(mp.nstr(x,10) for x in (t,err,min(x for x in P if x>0),sixth)))
lines.append('All tests passed. Verified stochasticity, placement, reversibility, Gram, ordinary and marked action, upper cutoff.')
Path('checks.txt').write_text('\n'.join(lines)+'\n',encoding='utf8')
print('\n'.join(lines))
