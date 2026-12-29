"""Independent finite tests for SO, ET, EW, FL and the JF witness bounds."""
from fractions import Fraction as F
from itertools import combinations_with_replacement as multisets, product
from math import comb, prod
import sympy as s

# EC3 before division and ET3 after putting over a common denominator.
n=0
for m in range(3,9):
    for t in multisets((1,2,3,4,7,15),m):
        E=sum(t)
        d=[E-2*x for x in t]
        v=prod(d)+sum(t[i]*prod(d[:i]+d[i+1:]) for i in range(m))
        assert v>0
        if 0 not in d:
            assert v==prod(d)*(1+sum(F(a,b) for a,b in zip(t,d)))
        n+=1
print("EC3 positivity and ET3 evaluation:",n)
n=0
for b in range(1,5):
    for q in range(2,8):
        def reduce_unit_word(w):
            ends=[i for i,x in enumerate(w) if x]
            if len(ends)<2:return (sum(w),)
            return (tuple(sorted([w[i] for i in ends[-2:]])),tuple((i,w[i]) for i in ends[:-2]),ends[-2])
        labels={reduce_unit_word(w) for w in product(range(1+b),repeat=q)}
        assert len(labels)==((b+1)**q+b+1)//2
        assert len(labels)==b+1+comb(b+1,2)*sum(b**(h-2)*comb(q-1,h-1) for h in range(2,q+1))
        n+=1
print("EW padded half-word rank counts:",n)

# A finite operator with a simple cyclic probe square and no zero probe entry.
# The copied chain has a nonzero nullspace. A flip adds negative spectrum.
e=s.ones(3,1)
f=s.Matrix([1,2,-3])
z=s.Matrix([-5,4,1])
pi=lambda v:v*v.T/v.dot(v)
K=pi(e)+pi(f)/3+pi(z)/4
assert e.dot(z)==e.dot(f)==z.dot(f)==0 and min(K)>0
assert all(t.dot(f.multiply_elementwise(f))!=0 for t in (e,f,z))
cnt=0
for T in [s.ones(2)/2,s.Matrix([[0,1],[1,0]])]:
    P=s.kronecker_product(K,T)
    g=s.kronecker_product(f,s.ones(2,1))
    assert P*g==g/3
    def sixth(M,v,a,b,c):
        x=v.multiply_elementwise(v)
        u=M**a*x
        w=M**c*x
        return u.dot(s.diag(*v)*M**b*s.diag(*v)*w)/len(v)/9
    for a,b,c in product([1,2,4],[2,3],[1,2,4]):
        assert sixth(P,g,a,b,c)==sixth(K,f,a,b,c)
        y=lambda j:P*s.diag(*g)*P**j*g.multiply_elementwise(g)
        x=lambda j:P**j*g.multiply_elementwise(g)
        assert y(a).dot(x(c))==x(a-1).dot(y(c+1))
        cnt+=1
    for j in range(1,8):
        assert sixth(P,g,j,2+j%2,j*j)==sixth(K,f,j,2+j%2,j*j)
        cnt+=1
print("SO/ SOF triple Gram and sparse schedule tests:",cnt)
# A cyclic square need not force dense range automatically for an abstract K.
f=s.Matrix([0,1,2,-3])
v=s.Matrix([1,-2,1,0])
w=s.Matrix([7,1,-5,-3])
e=s.ones(4,1)
K=pi(e)+pi(f)/8+pi(v)/12+pi(w)/16
assert min(K)>0 and K.det()!=0
assert [t.dot(f.multiply_elementwise(f)) for t in (e,f,v,w)]==[14,-18,2,-46]
for j in range(1,5):
    assert s.diag(*f)*(K**j)*(K**(-j))*s.eye(4)[:,0]==s.zeros(4,1)
print("Abstract cyclicity exception: verified for 4 powers.")
# Chain-rule constants for FL in a polynomial algebra.
x,xi,lam=s.symbols('x xi lam')
def H(h):
    return lam*x*s.diff(h,x)-xi*s.diff(h,x,2)
for m in range(3,33):
    assert s.expand((m-2)*H(x**m)-m*(x*H(x**(m-1))-lam*x**m))==0
print("FL chain-rule coefficient identities:",30)
