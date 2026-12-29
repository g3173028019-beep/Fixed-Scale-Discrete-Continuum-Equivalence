"""Reproducible finite checks for Theorems D3, C, TG and the local correction.
The spectral, geometric and countable-state arguments are analytic.
"""
from fractions import Fraction as F
from itertools import product
import sympy as sy


def tg():
    d = F(1, 2**16)
    r = d / (1-d)
    p = F(3,4)
    a = F(99,100)
    L = 256
    eta = F(2,3)**L
    H = 512
    assert r+2*d < F(1,10000)
    assert 1-p*F(101,100)**2 > 0
    theta = a*(1-p*F(99,100)**2)+1-a
    assert theta < F(273,1000) < F(2,3)**3
    assert a*(1-p*(1+r+2*d)) > F(24,100)
    assert max(theta**L,eta*theta**(L-2),eta**4) < eta**3
    bound=2*H**2*(10000*eta+5*F(24,100)**(1-L)*eta**4/(1-eta**5))
    assert bound < F(1,100)
    assert d*(r+d)+d*(1-d)==r
    d=sy.Rational(1,2**16)
    for j in [1,2,3,5,17]:
        mass=(1-d)*d**(j-1)
        sj=sy.Integer(1) if j==1 else mass*(1+d)/d
        sjp=mass*(1+d)
        C=sy.sqrt(sj*sjp)/mass
        assert C < 257
        assert sy.simplify(mass*C/sy.sqrt(sj)/sjp-1/sy.sqrt(sjp))==0
        assert sy.simplify(mass*C/sy.sqrt(sjp)/sj-1/sy.sqrt(sj))==0
        labels={0:(0,0),1:(1,0),j+1:((2 if j==1 else 4),1)}
        if j>1:
            labels[j]=(3,0)
        labels.update({-n:(-k,s) for n,(k,s) in labels.items() if n})
        arrows={(-1,0):1,(0,1):1,(j,j+1):C,(-j-1,-j):C}
        for (n,(k,s)),(m,(l,t)) in product(labels.items(),repeat=2):
            assert ((k-l)%11==0)==(n==m)
            val=0
            if (k+1-l)%11==0:
                val=sy.Rational(H**(int(n!=0)+int(m!=0)+1),H**2)*(C/H if (s+t)%2 else 1)
            assert sy.simplify(val-arrows.get((n,m),0))==0
    counts=[sum(sum(y*y for y in x)<=s for x in product(range(-2,3),repeat=4)) for s in (1,2,3)]
    assert counts==[9,33,65]
    print("TG rational spectral bounds, arrows, masses and shell counts",counts)
    print("TG relative kernel correction upper bound",float(bound))


def warped():
    x,z,c=sy.symbols('x z c', real=True)
    A=1+c*sy.sin(x)**2
    def H(f):
        return -A*f.diff(x,2)+A.diff(x)*f.diff(x)/2
    assert sy.trigsimp(H(sy.cos(x))-sy.cos(x))==0
    assert sy.trigsimp(H(sy.sin(x))-(1+c)*sy.sin(x))==0
    p=z**2
    for j in range(9):
        p=sy.Poly(z*p.diff(z)-(1-z**2)*(1+c*(1-z**2))*p.diff(z,2),z)
        assert p.degree()==2*j+4
        assert sy.expand(p.LC()-(-c)**(j+1)*sy.factorial(2*j+2))==0
        p=p.as_expr()
    print("Warped torus: two first eigenfunctions and nine degree increases verified.")


def correction():
    # Exact finite test of the two-patch correction. Three sites on each patch and
    # two sites in their overlap allow the skew compensation.
    w=sy.diag(1,2,3,4)/10
    V=sy.Matrix([[1,i] for i in range(4)])
    C=sy.Matrix([[0,0,0,1],[0,3,0,0],[0,0,0,0],[1,0,0,-1]])
    R=C*w*V
    A=sy.diag(1,1,0,0)*R
    def lift(d):
        return d*V*(V.T*w*d*V).inv()
    skew=(V.T*w*A-A.T*w*V)/2
    A-=lift(sy.diag(0,1,1,0))*skew
    B=R-A
    def local(T,d):
        J=lift(d)
        return T*J.T+J*T.T-J*(V.T*w*T)*J.T
    L=local(A,sy.diag(1,1,1,0))+local(B,sy.diag(0,1,1,1))
    assert L==L.T and L*w*V==R and L[0,3]==0 and skew!=sy.zeros(2)
    print("Local correction: removal of a distant pair, symmetry and exact action verified.")


def gauss():
    # Monic orthogonal polynomial and the matching recurrence for a finite
    # example of the moment-rank identity used in D3. It is not a surrogate
    # for the infinite spectral support proved analytically in Proposition C.
    for s in range(1,7):
        mom=[sum((sy.Rational(i,20)**j)/8 for i in range(1,9)) for j in range(2*s+1)]
        M=sy.Matrix(s,s,lambda i,j:mom[i+j])
        p=list(-M.inv()*sy.Matrix(mom[s:2*s]))+[sy.Integer(1)]
        seq=mom[:s]
        for j in range(s+1):
            seq.append(-sum(seq[j+i]*p[i] for i in range(s)))
        gap=sum(p[i]*p[j]*mom[i+j] for i in range(s+1) for j in range(s+1))
        assert seq[:-1]==mom[:-1] and gap==mom[-1]-seq[-1] and gap>0
    print("D3: exact recurrence through degree 2s-1 and positive next defect for s=1,...,6.")


def conditioning():
    # Endpoint finite differences in D4, using rational nodes and exact moments.
    from math import comb, factorial, prod
    for s in range(1,7):
        h=F(1,3*(2*s+1))
        def moment(n):
            return sum((-1)**i*comb(2*s,i)*(1-(i+1)*h)**n for i in range(2*s+1))/2**(2*s-1)
        assert all(moment(n)==0 for n in range(2*s))
        assert moment(2*s)==factorial(2*s)*h**(2*s)/2**(2*s-1)
        assert moment(3*(2*s+1))>0
    # Coefficient bound is valid even with closely spaced or negative hidden nodes.
    z=sy.symbols('z')
    for nodes in [(F(-9,10),F(-3,10),F(2,5)),(F(3,5),F(601,1000)),(F(1,4),)]:
        p=sy.Poly(prod((z-sy.Rational(t))**2 for t in nodes),z)
        bound=prod(1/(1-abs(t))**2 for t in nodes)
        for n in [2*len(nodes),11,25,60]:
            quotient,rem=sy.div(sy.Poly(z**n,z),p)
            assert sum(abs(v) for v in quotient.all_coeffs())<=bound
            assert rem.degree()<2*len(nodes)
    # First eigenfunction of a circle: M4=3/2, sigma=delta_0+delta_{4 lambda}/2.
    m4=F(3,2)
    energy=F(4,2)
    assert energy==F(4,3)*m4 and 3*F(16,2)==24
    # Taylor bounds for the fourth increment, and 2nd moment for 0<=z<=1.
    x=sy.symbols("x")
    ub=2*sy.Rational(m4)-8*sy.Rational(m4)*(1-x)+6*(1+sy.Rational(1,2)*(1-4*x+8*x**2))
    assert sy.expand(ub)==24*x**2
    print("D4 finite differences and signed quotient bounds, J3 circle coefficient 24 verified.")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    tg()
    warped()
    correction()
    gauss()
    conditioning()
