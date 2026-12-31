# Two low-multiplicity spectral obstructions

Use the assumptions of [the first-band theorem](other-entropy.md)
and write \(T=Et\), \(\rho=e^{-T}\). The following bounds concern the
entropy coefficient \(h/(T\rho)\), with the infimum taken at each
time. The lower bounds hold for arbitrary placements and changing
alphabets. The upper bounds use the signed witness in the prescribed
placement dimension.

| Constraint | Strict lower bound for the liminf | Upper bound for the limsup |
|---|---:|---:|
| Absolute complementary norm below \(\rho\), \(m=2\) | \(2/(5-\sqrt{13})=1.4342585\ldots\) | \(1.4450418\ldots\) |
| Positive semidefinite, \(m=3\) | \(3/(\sqrt6-1)=2.0696938\ldots\) | \(2.0757609\ldots\) |

In particular neither of the earlier lower endpoints \(\sqrt2\)
and \(3/(\sqrt6-1)\) is sharp. In the second row we give the exact
optimum under asymptotic concentration of the rare radii in \(L^3\).
This includes nonuniform angular laws and does not require a rotational
kernel. The unrestricted optima in both rows remain open.

## 1. Reduction to the rare marks

Assume \(h=O(T\rho)\), which suffices for lower bounds. In either
case \(\|P|_{1^\perp}\|\le\rho\). There is one dominant mark \(g\)
with remaining mass \(p=O(T\rho)\) by
[the concentration argument](other-entropy.md). Denote its complement
by \(A\), and put \(q=P\mathbf1_A\). Since
\(\mathbb E q^2\le p^2+\rho^2p\), conditional row entropy and
Jensen under reweighting by \(q/p\) give
\[
             h\ge p\log\frac1{p+\rho^2}.
\]
Thus \(p=O(\rho)\), \(h/(T\rho)\ge p/\rho-o(1)\), and
\(|g|=O(\sqrt p)\) by centering. The former first-band lower argument
applies directly to \(p\) and gives \(p\ge(\sqrt m-o(1))\rho\).
Write \(\lambda=\rho/p\).

## 2. The absolute cutoff on two modes

For consecutive marks \(G,G'\) write \(r=|G|\), \(r'=|G'|\), and
\(s=\cos(\theta'-\theta)\) for the cosine of their angular separation.
Define a finite positive measure \(M\) on \([-1,1]\) by
\[
           M f=\frac{\mathbb E[\mathbf1_A\mathbf1_{A'}rr'f(s)]}{2p}.
\]
Zero radii contribute zero. With \(C_j(\cos\theta)=\cos(j\theta)\)
we have
\[
   M1\le1+o(1),\qquad Ms^2\le1/2+o(1),\qquad
   Ms\ge\lambda-o(1),\qquad M C_j\ge-\lambda .
\]
Indeed replace \(rr'\) by \((r^2+r'^2)/2\) in the two nonnegative
integrands. By reversibility, dropping the other indicator then uses
\(P|G|^2=2+O_{L^2}(\rho)\) and
\(P(GG^{\mathsf T})=I+O_{L^2}(\rho)\) along the current unit direction.
Restriction to \(A\) makes the integrated errors \(O(\rho\sqrt p)\).
For the first moment, subtracting the dominant mark from \(G\)
only on its own atom gives
\[
 \langle \mathbf1_A G,P(\mathbf1_A G)\rangle
    =2\rho-2\rho(1-p)|g|^2+
        |g|^2\Pr(G=G'=g)\ge2\rho-o(\rho).
\]
The last bound follows from the lower spectral floor \(-\rho\) on
the function \(\mathbf1_A r e^{ij\theta}\).

Put
\[
 z=\frac{\sqrt{13}-1}{4},\quad L=\frac{5-\sqrt{13}}2,\quad
 c=\frac1{16z(1+z)^2-1},\quad
 B=8c(3z^2+2z),\quad D=L-B/2>0 .
\]
The quartic certificate is
\[
 D+B s^2-c C_4(s)-(1+c)s
             =8c(1-s)(s-z)^2(s+1+2z)\ge0.
\]
Consequently \(\lambda\le L+o(1)\). In fact equality in the limit
is impossible. Any weak subsequential limit of the measures at
equality would be a probability supported on \(z,1\) with second
moment \(1/2\). Its mass at one would be
\(a=(1/2-z^2)/(1-z^2)\). But
\[
                 a+(1-a) C_{11}(z)<-0.735<-L
\]
by the recursion \(C_{j+1}=2z C_j-C_{j-1}\). This contradicts the
eleventh spectral bound. Compactness therefore gives the strict lower
bound in the table. The upper bound is the
[regular heptagon rule](other-entropy.md).

## 3. Why the three-mode positive endpoint fails

Put \(\lambda_*=(\sqrt6-1)/3\). Suppose for contradiction that a
sequence has \(h/(T\rho)\to1/\lambda_*\). The weighted argument in
[the first-band theorem](other-entropy.md) gives
\[
     \lambda\to\lambda_*,\qquad
      \rho(\mathbb E|G|^3)^2/27\le\lambda_*+o(1).
\]
Let \(\nu\) denote the hidden site law conditioned on \(A\),
\(R=\sqrt{p/3}\,|G|\) on that set and \(u\) the unit direction.
Then \(\mathbb E_\nu R^2\to1\), \(\mathbb E_\nu R^3\le1+o(1)\).
The identity
\[
   R^3-\tfrac32R^2+\tfrac12=(R-1)^2(R+\tfrac12)
\]
shows that \(R\to1\) in \(L^2(\nu)\).

### Passing to an angular transition

Use the compression \(B=\mathbf1_A P\mathbf1_A/p\) on \(L^2(\nu)\).
It is positive semidefinite, has nonnegative entries, and
\(B\preceq\lambda I+\Pi_1\), by the global upper cutoff. Moreover
\[
     B R^2=1+o_{L^2(\nu)}(1),\qquad
     B(R^2 uu^{\mathsf T})=I/3+o_{L^2(\nu)}(1)
\]
by the quadratic rule, since deleting the dominant contribution
costs \(O(|g|^2)\) and the original \(L^2\) error becomes
\(O(\rho/\sqrt p)\).

For bounded angular test functions one can drop both factors \(R^2\)
in the pair law \(R^2B R^2\), with \(R^2\) acting by multiplication.
Here is a justification that avoids assuming bounded fourth moments
uniformly in time. The unweighted pair measure assigns \(o(1)\)
to any set of \(\nu\)-mass \(o(1)\) in either coordinate, by the
operator bound. The weighted pair has total mass tending to one by
the exact two-time identity
\(\mathbb E[|G|^2|G'|^2]=9+O(\rho)\), since terms involving \(g\)
cost at most \(6|g|^2\). Choose a set of \(\nu\)-mass \(1-o(1)\)
on which \(R^2=1+o(1)\) uniformly. Its weighted first marginal is
\(1-o(1)\) by \(B R^2\to1\), and likewise its second marginal.
On the product of these two good sets the weights tend uniformly
to one. This proves convergence in total variation of the difference.
The same argument with only the second weight uses \(B R^2\to1\)
and the good-product estimate just obtained.

Pass to weak subsequential limits on the compact angular spaces.
The limiting pair has equal marginals \(\mu=\lim u_*\nu\) and a
reversible Markov operator \(K\). The marginal assertion follows
from \(B R^2\to1\) and removal of the single weight. On centered
functions \(0\preceq K\preceq\lambda_* I\), first by testing
continuous functions and then by density. Also
\[
   K(uu^{\mathsf T})=I/3,\quad
   \mathbb E s=\lambda_*,\quad
   \mathbb E s^2=1/3,\qquad s=u\cdot u'.
\]
The first identity uses removal of the single weight. The two scalar
moments are those of the weighted law from the first-band theorem,
where the first moment is squeezed between
\(\rho(\mathbb E|G|^3)^2/(27+o(1))\) and \(\lambda_*+o(1)\).
Furthermore \(\int u\,d\mu=0\). Indeed \(\mathbb E G^{\otimes3}\)
is the fixed continuum tensor, so
\(\mathbb E_\nu R^3 u^{\otimes3}\to0\).
As \(\mathbb E_\nu R^3\to1\) and \(R\to1\) in probability,
\(R^3\to1\) in \(L^1(\nu)\). Take the trace on two tensor indices.
The first-moment equality therefore forces \(Ku_i=\lambda_*u_i\).

### An incompatible fifth harmonic

Write \(P_j\) for the Legendre polynomials and \(\Phi_j\) for a real
spherical harmonic vector on \(S^2\) normalized by
\(\Phi_j(u)\cdot\Phi_j(v)=P_j(u\cdot v)\). Equivalently use an
orthonormal degree-\(j\) harmonic basis for probability surface
measure divided by \(\sqrt{2j+1}\). The formula follows by rotation
invariance of the projection kernel and its diagonal normalization.

Equality in the cubic inequality from the first-band theorem forces
\[
    s\sim a\delta_1+(1-a)\delta_r,\qquad
    r=1/(1+\sqrt6),\qquad a=2/(3\sqrt6),\qquad
    \mathbb E P_3(s)=0 .
\]
In particular \(K\Phi_3=0\) by positive semidefiniteness.
We already have \(K\Phi_2=0\), so the marginal has vanishing harmonic
means through degree three. Also \(\int u_i\Phi_3\,d\mu=0\) since the
first and third harmonic vectors have distinct eigenvalues.
Every degree-four harmonic is a sum of \(u_i\) times degree-three
harmonics by Euler's formula and differentiation of its homogeneous
harmonic polynomial. Thus \(\mu\) integrates every degree-four
polynomial exactly, in particular
\(\int\Phi_2\Phi_2^{\mathsf T}\,d\mu=I/5\).

Set \(M=|\int\Phi_5\,d\mu|^2\) and
\(J=\int\Phi_5\Phi_2^{\mathsf T}\,d\mu\). The identity
\[
            P_5 P_2=(10/33)P_3+(10/39)P_5+(63/143)P_7
\]
integrated over independent draws from \(\mu\) gives
\(\|J\|_F^2\ge(10/39)M\). The constant and quadratic projections of
\(\Phi_5\) have squared norms \(M\) and \(5\|J\|_F^2\). The latter
lies in the kernel of \(K\), so
\[
    \mathbb E P_5(s)\le M+\lambda_*(1-M-5\|J\|_F^2)
                 \le\lambda_*
\]
since \(1-(1+50/39)\lambda_*<0\).
But the forced two-point law has
\(a+(1-a)P_5(r)>0.524>\lambda_*\).
This contradiction proves the strict lower bound for arbitrary
mark laws.

## 4. The exact rotational optimum in three modes

For a rotational transition on the uniform two-sphere, let \(s\) be
its dot product and \(A_j=\mathbb E P_j(s)\). Seek the largest
\(A_1\) subject to \(A_2=0\) and \(0\le A_j\le A_1\) for \(j\ge3\).
The limiting optimum is
\[
                 L=0.481751046626546628\ldots .
\]
It is attained in this closed problem by the law on \(x,y,1\) of
masses \(a,b,1-a-b\) determined below. The dual certificate is
\[
      D(s)=L+gP_2(s)-hP_3(s)-jP_{12}(s)
                          +k(P_5(s)-s)-s\ge0 .
\]
Since \(h,j,k>0\), integration bounds \(A_1\le L\). The nine
parameters \(x,y,a,b,L,g,h,j,k\) are defined as the root near the
following decimal vector, in the displayed order,

~~~text
0.281286301209521670568852
0.959662654568081195778463
0.715660869970280103481206
0.096527979117355148532272
0.481751046626546628369689
0.860785556243487123258924
0.341799999859416674474763
0.000736603010617077153849
0.037011846469088850509847
~~~

of the nine equations
\[
  A_2=A_3=A_{12}=A_5-A_1=0,\qquad
  D(x)=D(y)=D(1)=D'(x)=D'(y)=0 .
\]
The last five equalities give
\(D(s)=(1-s)(s-x)^2(s-y)^2 Q(s)\). The following rational bounds
certify the root and the inequalities. A short reproducible check
is included below.

* For the system \(F\) in the stated order at the decimal center
  \(c\), the sup norm of \(F(c)\) is less than \(10^{-21}\), the
  induced sup norm of the inverse Jacobian is below five, and the
  Jacobian has Lipschitz constant below \(5\cdot10^6\) on the unit
  cube. Thus \(v\mapsto v-F'(c)^{-1}F(v)\) is a contraction into
  the closed box of radius \(10^{-17}\) about \(c\).
* At the root the coefficients of \(Q\), in increasing powers,
  differ by less than \(0.00001\) from
  \((0.702536,0.918802,0.752356,0.806671,1.558340,2.281878,
    1.693251,0.486301)\). The rounded polynomial is above \(0.21\)
  on the mesh \(-1,-0.999,\ldots,1\), with derivative bounded by
  50 throughout the interval. Hence \(Q>0\).
* For \(4\le n<64\), excluding \(5,12\), the moments lie strictly
  between \(0.02\) and \(0.35\). For \(n\ge64\) use the perpendicular
  integral formula from [the first-band theorem](other-entropy.md).
  For \(z=x,y\) it gives
  \[
     |P_n(z)|\le\frac{2}{\pi}\int_0^{\pi/2}
            e^{-n(1-z^2)\sin^2\theta/2}\,d\theta
           \le \sqrt{\frac{\pi}{2n(1-z^2)}} .
  \]
  The second bound uses \(\sin\theta\ge2\theta/\pi\).
  Hence \(|aP_n(x)+bP_n(y)|<0.174\), which is smaller than the
  mass at one. Every such multiplier is positive and below \(L\).

Integration of the dual identity on the three points now gives
\(A_1=L\). To obtain the strict spectrum and finite rules needed
in the lift, smooth by the normalized density \(C_N(1+s)^N\).
Its degree-\(n\) multiplier is
\(\prod_{i=0}^{n-1}(N-i)/(N+2+i)\) for \(n\le N\), zero above,
by integrating Rodrigues' formula by parts. Thus the fifth multiplier
becomes strictly smaller than the first, all multipliers remain
nonnegative, and the first tends to \(L\). The smoothed kernel has
strictly positive density, since the initial transition has a
nontrivial circle component. Finite cubature and the
[conditional lift](other-entropy.md) give the claimed upper
coefficient \(1/L\), including nonzero cubic tensors.

## 5. Nonuniform angular laws and concentrated radii

The same optimum holds for the positive semidefinite three-mode
problem under just the radial condition
\[
        \mathbb E_\nu\big|\,\sqrt{p/3}\,|G|-1\,\big|^3\longrightarrow0 .
\]
This condition permits the small independent radius variations of
the cubic lift. For attainment one can send their sizes to zero along
the successive angular approximations, taking the comparison times
sufficiently late for each fixed choice.

For the converse, take a subsequence on which \(\rho/p\to\lambda\),
and suppose \(\lambda\ge L\). Repeat the angular limit argument in
Section 3. The assumed condition supplies all its radial estimates.
In particular \(\int u\,d\mu=0\) by the same third-moment argument,
and \(|g|/\sqrt p\to0\) by centering. The exact eigenrelation gives
\[
       B(Ru)=(\rho/p)Ru-\frac{g}{\sqrt{3p}}P\mathbf1_{A^c},
\]
so \(Ku_i=\lambda u_i\), using \(R\to1\) in \(L^2(\nu)\).
Thus \(K\) is a reversible Markov operator with centered spectrum
in \([0,\lambda]\), \(K\Phi_2=0\) and \(K\Phi_1=\lambda\Phi_1\).

Write \(A_j=\mathbb E P_j(s)\) for its one-step angular moments and
\(M_j=|\int\Phi_j\,d\mu|^2\) for independent-pair moments. In
particular \(M_1=M_2=0\) and \(A_1=\lambda\), \(A_2=0\). Put
\(t=\sqrt{A_3}\). Orthogonal projection onto the linear eigenfunctions
and \(P_3 P_1=(4P_4+3P_2)/7\) give
\[
         t^2\ge 3\lambda
          \left\|\int\Phi_3 u^{\mathsf T}\,d\mu\right\|_F^2
                  =\frac{12\lambda}{7}M_4 .
\]
The matrix \(Q_2=\int\Phi_2\Phi_2^{\mathsf T}\,d\mu\) has trace
one and
\[
     \|Q_2-I/5\|_F^2=(18/35)M_4
\]
by \(P_2^2=1/5+(2/7)P_2+(18/35)P_4\). In particular
\(\|Q_2\|\le1/5+0.71t\), since \(\lambda>0.4817\).
The squared norm of the projection of \(\Phi_5\) to the quadratic
kernel is at least \(\|J\|_F^2/\|Q_2\|\), with \(J\) as in Section 3,
even if the frame is singular. By the same product formula as there,
\[
      A_5-\lambda\le M_5\left(1-\lambda-
                    \frac{(10/39)\lambda}{1/5+0.71t}\right).
\]

For every \(t\ge0\) this implies
\[
                      A_5-\lambda\le 9t^2 .
\]
Indeed replace \(M_5\) by one if the parenthesis is positive.
It suffices to check
\[
         (9t^2-0.5183)(0.2+0.71t)+0.1235\ge0 .
\]
Using \(t^3\ge3(0.08)^2t-2(0.08)^3\) gives a positive quadratic
with negative discriminant. Since \(A_{12}\ge0\) by positive
semidefiniteness and \(h>9k\) for the dual coefficients in Section 4,
integrating the same nonnegative polynomial \(D\) now yields
\[
                \lambda\le L-h A_3-j A_{12}+k(A_5-\lambda)\le L .
\]
This proves the sharper conditional result. Any improvement over the
upper coefficient in the table would require failure of concentration
of the normalized rare radii in \(L^3\).

### Rational verification of the finite bounds in Section 4

The following uses exact rational arithmetic. In the two coefficient
checks, summing the absolute monomial coefficients times their total
degree bounds the derivative on the unit cube.

~~~python
import sympy as S
v = S.symbols('x y a b L g h j k')
x,y,a,b,L,g,h,j,k = v
s = S.Symbol('s')
numbers = '''281286301209521670568852 959662654568081195778463
715660869970280103481206 096527979117355148532272
481751046626546628369689 860785556243487123258924
341799999859416674474763 000736603010617077153849
037011846469088850509847'''.split()
c = dict(zip(v, (S.Rational(int(t),10**24) for t in numbers)))
P = S.legendre
A = lambda n: a*P(n,x)+b*P(n,y)+1-a-b
D = L+g*P(2,s)-h*P(3,s)-j*P(12,s)+k*(P(5,s)-s)-s
F = S.Matrix([A(2), A(3), A(12), A(5)-A(1),
              D.subs(s,x), D.subs(s,y), D.subs(s,1),
              D.diff(s).subs(s,x), D.diff(s).subs(s,y)])
norm = lambda M: max(sum(abs(z) for z in row) for row in M.tolist())
def bound(f,n):
    return sum(abs(t)*sum(i)**n for i,t in S.Poly(f,*v).terms())
assert norm(F.subs(c)) < S.Rational(1,10**21)
assert norm(F.jacobian(v).subs(c).inv()) < 5
assert max(bound(f,2) for f in F) < 5*10**6
Q = S.div(D, (1-s)*(s-x)**2*(s-y)**2, s)[0]
rounded = [702536,918802,752356,806671,1558340,2281878,1693251,486301]
for n,r in enumerate(rounded):
    f = S.expand(Q).coeff(s,n)
    assert abs(f.subs(c)-S.Rational(r,10**6))+bound(f,1)/10**17 < S.Rational(1,10**5)
assert sum(n*r for n,r in enumerate(rounded)) < 50*10**6
for u in range(-1000,1001):
    assert sum(r*u**n*1000**(7-n) for n,r in enumerate(rounded)) > 210000*1000**7
for n in set(range(4,64))-{5,12}:
    # |P_n| <= 1 and |P'_n| <= n^2 on [-1,1] by Markov's inequality.
    assert S.Rational(21,1000) < A(n).subs(c) < S.Rational(349,1000)
~~~
