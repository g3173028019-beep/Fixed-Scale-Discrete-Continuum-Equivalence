"""Finite diagnostics for GR. Identities at pole resonances and two radial examples."""
from sympy import symbols, diff, cancel, Rational, Poly, expand, factor

x, b, lam = symbols('x b lam')


def radial_operator(f, drift):
    return cancel(-(1-x*x)*diff(f, x, 2) - ((1-x*x)*drift-x)*diff(f, x))


w_log_derivative = Rational(3, 2)/(x+1) - 2/(x-3)
y = x-3
for k in range(2,21):
    lhs = radial_operator(y**k, w_log_derivative)
    rhs = k*(k-Rational(1,2))*y**k + 6*k*(k-2)*y**(k-1) + 8*k*(k-3)*y**(k-2)
    assert expand(lhs-rhs)==0
F = y**2-Rational(16,3)
assert cancel(radial_operator(F,w_log_derivative)-3*F)==0
print('GR9 through k=20 and the four-dimensional eigenfunction passed')

drift = -2*b*x*(3*b+4)/((1+b)*(1+3*b*x*x))
f = x+b*x**3
assert cancel(radial_operator(f,drift)-(1+3*b)*f/(1+b))==0
third = diff((1-x*x)*diff(f,x,2)-x*diff(f,x),x)
assert cancel(third-6*b*(1-4*x*x)+(1+3*b*x*x))==0
print('GR Klein bottle eigenfunction and nonzero cubic at complex critical points passed')

count = 0
for ell in range(10):
    N = 2*ell+1
    for h in range(ell+1):
        allowed = 2*h+1
        a = [1]
        for j in range(1,N+1):
            t = (lam*a[j-2] if j>=2 else 0)
            for step in range(allowed,j+1,2):
                t -= a[j-step]
            if j<N:
                a.append(expand(t*Rational(1,j*(N-j))))
            else:
                p = Poly(t,lam)
                assert p.degree()==ell-h and p.LC()<0
                count += 1
print('GR7 first odd obstruction tests',count)
