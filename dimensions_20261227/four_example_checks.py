"""A three-site witness with one complete scalar band. All arithmetic is exact."""
import sympy as s
P=s.Matrix([[352,496,112],[217,526,217],[112,496,352]])/960
w=s.Matrix([7,16,7])/30
x=s.Matrix([-1,0,1])*s.sqrt(s.Rational(15,7))
one=s.ones(3,1)
y=(x.multiply_elementwise(x)-one)/s.sqrt(s.Rational(8,7))
T=one.row_join(x).row_join(y)
assert T.T*s.diag(*w)*T==s.eye(3)
assert P*T==T*s.diag(1,s.Rational(1,4),s.Rational(1,32))
assert min(P)>0 and P*one==one and s.diag(*w)*P==P.T*s.diag(*w)
def scalar(m,j):
    return s.simplify(w.dot((s.diag(*x)*P**j)**m*one))
for j in range(1,14):
    assert scalar(4,j)==s.Rational(1,4)**(2*j)*(1+s.Rational(8,7)*s.Rational(1,32)**j)
assert scalar(4,1)==s.Rational(29,448)
assert scalar(4,2)==s.Rational(897,229376)
print("P =",P)
print("C4 at waits 1 and 2:",scalar(4,1),scalar(4,2))
# Compute Jacobi coefficients independently by polynomial Gram-Schmidt.
def integrate(poly):
    # x/sqrt(5) has density 3(1-u^2)/4 on [-1,1].
    return s.simplify(s.integrate(poly.subs(X,s.sqrt(5)*u)*3*(1-u*u)/4,(u,-1,1)))
X,u=s.symbols("X u",real=True)
e=[s.Integer(1)]
for k in (1,2,3):
    z=X**k
    for b in e:z-=integrate(z*b)*b
    e.append(z/s.sqrt(integrate(z*z)))
A=s.Matrix(4,4,lambda i,j:integrate(e[i]*X*e[j]))
assert [A[j,j+1]**2 for j in range(3)]==[1,s.Rational(8,7),s.Rational(25,21)]
K=s.diag(1,s.Rational(1,4),s.Rational(1,32),s.Rational(1,512))
for j in range(4):
    for m in range(1,6):
        assert s.simplify(((A*K**j)**m)[0,0]-scalar(m,j))==0
    diff=s.simplify(((A*K**j)**6)[0,0]-scalar(6,j))
    assert diff==s.Rational(200,147)*s.Rational(1,4)**(2*j)*s.Rational(1,32)**(2*j)*s.Rational(1,512)**j
    if j==1:print('Smooth minus atomic sixth-order value at unit waits:',diff)
print('Reversibility, cutoff, fourth formula and sixth defect all verified.')
