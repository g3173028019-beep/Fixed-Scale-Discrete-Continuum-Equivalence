"""An exact finite check of the leading Jacobian in DS."""
import sympy as sp

z, b = sp.symbols('z b')
P = -(z-b)*(z-2*b)
q = sp.diff(P, z)/P**2
D = lambda g: sp.diff(g, z)
T = lambda g: -(1-z*z)*(D(D(g)) + 4*q*D(g) + (2*D(q)+4*q**2)*g) + z*(D(g)+2*q*g)
A = (1-z*z)*q*q
B = T(A)
C = T(B)
point = {z: sp.Rational(5, 16), b: sp.Rational(1, 4)}
mat = sp.Matrix([[D(g).subs(point), sp.diff(g, b).subs(point), 2*g.subs(point)]
                 for g in (A, B, C)])
det = mat.det()
assert det == sp.Rational(247471075298817704468515660635995842665670246400, 1162261467)
print("DS Jacobian coefficient", det)
