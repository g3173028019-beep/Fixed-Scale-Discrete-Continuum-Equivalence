"""Finite exact diagnostics for JF, EA, and W. No inference from a finite case to a residual class."""
import sympy as sy
from math import comb
from itertools import product
z=sy.Symbol('z')
mats=0
for d,m in [(1,2),(1,4),(2,3),(2,4),(3,4),(4,4),(4,5)]:
    V=sy.Matrix(m,d,lambda i,j:(i+2)**j)
    B=V*V.T
    C=B*B+z*sy.eye(m)
    numerator=(C.adjugate()*B).applyfunc(lambda x:x.expand().coeff(z,m-d))
    den=C.det(method="berkowitz").expand().coeff(z,m-d)
    G=numerator/den
    assert den>0 and G*B*G==G and B*G*B==B and G.T==G and G*B==B*G
    mats+=1
print('Pseudoinverse coefficient and Penrose tests:',mats)
# Tangential drift on a unit r-sphere at the north pole in r+1 coordinates.
for r in range(1,6):
    n=r+1
    x=sy.Matrix(sy.symbols('x0:'+str(n)))
    pole=dict(zip(list(x),[0]*r+[1]))
    B=sy.eye(n)-x*x.T
    G=B.subs(pole)
    def X(i,j,k):
        return sum(G[i,t]*sy.diff(B[j,k],x[t]).subs(pole) for t in range(n))
    vals=sy.Matrix([-sum(G[j,k]*(X(j,i,k)+X(k,i,j)-X(i,j,k)) for j in range(n) for k in range(n))/2 for i in range(n)])
    assert vals==r*x.subs(pole)
print('Zero-drift signs on spheres:',5)
for p in range(2,15):
    D=p
    for k in range(1,11):
        assert D==(p**k+p)//2
        D=p*D-comb(p,2)
print('Rank recurrences:',130)
# Weighted compression on a stationary three-point chain. Compute a delayed pair
# from raw word data and recover all residuals exactly in rational arithmetic.
P=sy.Matrix([[7,2,1],[2,6,2],[1,2,7]])/10
one=sy.ones(3,1)
g=sy.Matrix([-1,0,1])
f=[one,g]
D=[sy.diag(*v) for v in f]
inner=lambda u,v:(u.T*v)[0]/3
def word(L,gaps):
    v=f[L[-1]]
    for j in reversed(range(len(gaps))):
        v=D[L[j]]*(P**gaps[j])*v
    return inner(one,v)
outer=[(0,0),(1,0),(1,1)]
S=sy.Matrix.hstack(*(P*D[i]*P*f[j] for i,j in outer))
Gram=S.T*S/3
assert Gram.det()!=0
checks=0
for a,(i,j) in enumerate(outer):
    for b,(u,v) in enumerate(outer):
        assert Gram[a,b]==word([j,i,u,v],[1,2,1])
        for h in range(2):
            A=Gram.inv()*S.T*P*D[h]*S/3
            E=P*D[h]*S-S*A
            assert (Gram*A)[a,b]==word([j,i,h,u,v],[1,2,1,1])
            assert (E.T*E/3+A.T*Gram*A)[a,b]==word([j,i,h,h,u,v],[1,1,2,1,1])
            checks+=2
print('Five and six insertion compression identities:',checks)
# Check tails in W6, with an intentionally misspecified eigenvalue.
for eta,R in product((sy.Rational(3,5),sy.Rational(2,3)), (1,2,3,4,5)):
    v=4*g
    norm=lambda a:sy.sqrt(inner(a,a))
    a,e,H=norm(v),norm(P*v-eta*v),norm(P*sy.diag(*v)*P*v)
    tail=norm(v.applyfunc(lambda t:t if abs(t)>R else 0))
    assert tail<=(e+sy.sqrt((H*a/R+a*e)/eta))/eta
print('W6 inequalities including inexact action:',10)
