"""Small exact tests of the identities and the polynomial pencil used in SC."""
import sympy as S

def energy(p):
    a,b,c,d=p
    return 3*a*a+2*b*b+4*c*c+3*d*d+2*a*b-2*b*c+2*c*d
def shift(p,k,v):
    return tuple(a+k*b for a,b in zip(p,v))
points=[(0,0,0,0),(1,2,-4,6),(7,-3,1,0)]
directions=[(1,0,0,0),(0,1,0,0),(1,-2,2,1)]
cases=0
for k in range(1,19):
    a=0
    runs=[]
    for sign in [1]*k+[-1]*(2*k)+[1]*k:
        a+=sign
        runs.append(a)
    assert a==sum(runs)==0
    M=(4*k**3+2*k)//3
    assert M==sum(i*i for i in runs)
    for p in points:
        for v in directions:
            assert energy(shift(p,k,v))+energy(shift(p,-k,v))==2*energy(p)+2*k*k*energy(v)
            assert sum(energy(shift(p,i,v)) for i in runs)==4*k*energy(p)+M*energy(v)
            cases+=1
print('Two-step and positive-gap Gaussian identities, non-diagonal Q:',cases)

# A singular Hermitian compression and an exact low-rank residual.
# Verify each nonzero maximal minor after diagonal similarity.
from itertools import combinations
z=S.symbols('z')
Q=S.Matrix([[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]])/2
B=Q*S.diag(1,S.Rational(1,3),S.Rational(-1,4),0)*Q.T
assert B.rank()==3 and sum(B[0,:])==1
C=Q*S.diag(1,0,0,0)*Q.T
count=0
for k in [1,2]:
    alpha=S.Rational(1,2)**((4*k**3+2*k)//3)
    A=alpha*B**(4*k)+C
    for D in [S.eye(4),S.diag(1,2,5,7)]:
        pencil=D.inv()*(A-z*B**(4*k))*B*D
        assert pencil.subs(z,alpha).rank()==1
        for I in combinations(range(4),3):
            for J in combinations(range(4),3):
                p=S.Poly(pencil.extract(I,J).det(),z)
                if p.is_zero: continue
                assert p.degree()==3 and p.eval(alpha)==p.diff().eval(alpha)==0
                assert p.diff().diff().eval(alpha)!=0
                count+=1
assert count==64
print('Nonzero maximal minors with forced double root:',count)
