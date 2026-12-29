"""Exact finite checks of coefficients in the product proofs. No asymptotic test."""
from fractions import Fraction as Q
from math import comb
from itertools import product
import sympy as sp

# Dual heat eigenvector variation on the weighted even sphere.
# Matrix of X acting on f^2 phi, f u, phi v, as columns.
lam,mu=sp.symbols("lambda mu")
X=sp.Matrix([[2*lam+mu,1,1],[0,2*lam,0],[0,0,2*mu]])
v=sp.Matrix([1,2*lam,mu])
assert sp.simplify((X-2*lam*sp.eye(3))**2*(X-2*mu*sp.eye(3))*v)==sp.Matrix([4*lam**2*mu,0,0])
print("Cubic elimination agrees including lambda=mu and 2 lambda=mu.")

# Exact one-norm budget for a common terminal profile, including the last edge.
# Choose a text-book example with a rational normalization and solve the quadratic algebraically.
b0=sp.Rational(1,4)
theta=sp.Rational(1,10**12)
p=[sp.Integer(1)]+[b0**j for j in range(1,5)]
S=1/(1-b0**2)
y=[sp.Integer(1)]
for j in range(1,len(p)-1):
    y.append(y[-1]-theta*sum(p[t]**2*y[t] for t in range(j))/p[j]**2)
tail=S-sum((p[j]*y[j])**2 for j in range(len(y)))
charge=theta*sum(p[j]**2*y[j] for j in range(len(y)))
edge=(sp.sqrt(tail)+sp.sqrt(tail+4*y[-1]*charge))/(2*y[-1])
ylast=sp.sqrt(tail)/edge
dlast=theta+y[-1]/ylast-1
a=[p[j]*y[j] for j in range(len(y))]+[sp.sqrt(tail)]
ratios=[b0]*(len(p)-2)+[edge/p[-2]]
assert sp.simplify(sum(z**2 for z in a)-S)==0
for j in range(len(a)):
    left=(a[j]-ratios[j-1]*a[j-1]) if j else 0
    right=ratios[j]*(ratios[j]*a[j]-a[j+1]) if j<len(a)-1 else dlast*a[j]
    assert sp.simplify(left+right-theta*a[j])==0
assert 0<dlast.evalf()<1
print("Adjusted last-edge equations and squared norm are exact. Length",len(a)-1,"S",S)

# Finite word-span count from the four-letter recurrence in one factor.
a=4
for D in range(1,15):
    assert a==2*4**(D-1)+2
    assert a**2>=4**D
    a=10+4*(a-4)
for r in range(1,5):
    for D in range(1,8):
        assert sum(1 for t in product(range(D+1), repeat=r) if sum(t)<=D)==comb(D+r,r)
    for k in range(1,r+1):
        assert Q(2,1)/ (2+Q(2,k))==Q(k,k+1)
print("Single-factor dimensions, translate counts and input powers checked on the indicated finite ranges.")
