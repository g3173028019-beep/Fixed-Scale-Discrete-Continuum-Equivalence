# Uniform linear growth, invisible bounded Jacobi fields and the shear coefficient

Use the hypotheses of [SE](singular-entropy.md) on the compact
analytic cover \(X\). Write \(Y=SX\), \(G^t\) for unit-speed
geodesic flow, \(Z\) for its generator and \(\pi:Y\to X\).
Use the standard contact form \(\alpha\). The contact planes
\(\mathcal C=\ker\alpha\) carry the symplectic form
\(\Omega=-d\alpha|_{\mathcal C}\). Fix a smooth compatible
Euclidean structure there, with \(Z\) orthogonal and of unit
length. All uniform estimates persist for any fixed smooth norm.
The same conclusions descend by the finite covering.

Two forms of the problem should be distinguished. On each orbit
[RU](review-pole.md) gives an analytic local compact action
\(S_w^t\) with constant velocity fixed at \(w\), and a nilpotent
linearization \(N_w\) of the residual flow \(S_w^{-t}G^t\).
On the unit shell,
\[
                dG^t_w=d(S_w^t)_w e^{tN_w}.                       \tag{SH1}
\]
For fixed \(w\) the compact factor and its inverse are bounded,
with constants potentially depending on \(w\). The coefficient
of \(t\) in this expansion is \(d(S_w^t)_wN_w\).
A common linear bound on the *whole differential* implies
\(N_w^2=0\) for every state as well as uniform bounds on this
coefficient and on \(N_w\). Indeed for each fixed state take
arbitrarily large returns of the compact factor to any desired
phase and divide by \(t\). The converse needs care about
uniformity of the degree-zero terms.

The first result below concerns the whole differential, including
a failure of uniformity along different regular geodesics.
The second controls the time-linear term on generic phase tori.
Neither argument estimates periods at complex divisors.

## 1. The local obstruction to a common linear bound

Call a vector \(u\in\mathcal C_w\) **invisible** if
\[
        d_w(f\circ\pi G^s)u=0
               \qquad(f\in\mathcal A,\ s\in\mathbb R).             \tag{SH2}
\]
One may equivalently use any nonempty open interval of times
by analyticity in \(s\). Write \(\mathcal I_w\) for this
linear subspace. Write \(\mathcal B_w\) for the vectors of
\(\mathcal C_w\) giving bounded Jacobi fields with bounded
covariant derivative in both time directions. By (SH1)
\[
                           \mathcal B_w=\ker N_w\cap\mathcal C_w .
\]
In particular a fixed-state test for boundedness involves just
the infinitesimal residual flow at that state. For any family
\(\mathscr F\) of smooth first integrals on \(Y\), put
\[
        \mathcal K_w=\mathcal I_w\cap\mathcal B_w
                              \cap\bigcap_{F\in\mathscr F}\ker d_w F.
                                                                    \tag{SH3}
\]
We may include all smooth invariant functions here, and in
particular the smooth symmetric coefficients of the frequency
lists. The tests (SH2) involve only finitely many independent
covectors at each point by finite dimensionality.

**Theorem SH.** If the whole differential does not satisfy
\(\sup_w\|dG^t_w\|\le C(1+|t|)\), there are states \(x,y\)
and a nonzero rank-\(k\) linear map
\(W:\mathcal C_x\to\mathcal C_y\), of norm one, such that
\[
\begin{split}
  &\|dG^s_y\,W\,(dG^t_x)^{-1}\|\le1
                                   &&(s,t\in\mathbb R),\\
  &\operatorname{im} W\subseteq\mathcal K_y,\qquad
       \operatorname{im}W^\dagger\subseteq\mathcal K_x,\\
  &\Omega_y|_{\operatorname{im}W}=0,\qquad
       \Omega_x|_{\operatorname{im}W^\dagger}=0 .
\end{split}                                                       \tag{SH4}
\]
Here \(\dagger\) denotes the symplectic adjoint.
The endpoints have equal values of every continuous first
integral, including all extended frequency data. Consequently
\(\mathcal K_w=0\) at every state is sufficient for a global
linear bound, with no continuity assumption on the spaces
\(\mathcal K_w\), no pointwise immersion, and no prior bound
on the sizes of the nilpotent blocks.

For any nonzero element of either indicated image the associated
Jacobi field stays perpendicular to its geodesic, is seen as
zero by every gradient test, and is bounded above and bounded
away from zero in **position-velocity norm**. Indeed (SH1)
and the compact inverse action give the lower bound on
\(\ker N_w\). The whole base geodesic lies in the singular
position locus. Otherwise on a short regular interval the
projected Jacobi field would vanish identically and uniqueness
would force both its initial data to vanish.

**Proof.** Two available estimates are essential. First,
[GU](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/lead_uniform.md) or
[AG2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/audit_gd.md) gives a common polynomial
bound on the full differential over \(Y\). Second, for every
fixed gradient expression,
\[
             \sup_w\|d_w(f\circ\pi G^t)\|\le C_f(1+|t|).          \tag{SH5}
\]
This is the scalar part of [AG1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/audit_gd.md)
before imposing immersion. The scalar monic recurrence has
analytic coefficients on a fixed complex chart and bounded
real orbit signals. Its exponential solution gives a bound
\(C e^{C|t|}\) on the chart. Approximate on a smaller coordinate
disk by the Taylor polynomial of degree \(O(1+|t|)\) with
bounded error also on that disk. The polynomial is bounded
on the real interval, so Bernstein's inequality in its middle
gives the stated derivative bound, with the holomorphic error
controlled by Cauchy. A finite atlas suffices.

The contact splitting is invariant and the flow direction
has norm one. Thus failure of the global linear bound occurs
on the contact part \(L_t(w)=dG^t_w|_{\mathcal C_w}\).
For \(\delta>0\) take
\[
                 m_\delta=\max_{w,t}e^{-\delta|t|}\|L_t(w)\|.
\]
The maximum exists by the polynomial bound. Failure of linear
growth implies \(\limsup_{\delta\downarrow0}\delta m_\delta
=\infty\), by testing \(\delta=1/|t|\) on a violating sequence.
Choose \(\delta_j\downarrow0\) so the product tends to infinity,
and take maximizers \(w_j,t_j\). Put
\(v_j=G^{t_j}w_j,\ a_j=\|L_{t_j}(w_j)\|\). Then
\[
          a_j/(1+|t_j|)\longrightarrow\infty
\]
since \(e^{\delta_j|t_j|}/(1+|t_j|)\ge c\delta_j\) for
\(\delta_j\le1\). In local symplectic orthonormal frames
pass to limits \(w_j\to x,\ v_j\to y,\ L_{t_j}(w_j)/a_j\to W\).

For fixed \(s,t\), multiplication on the left by \(L_s(v_j)\)
and on the right by \(L_t(w_j)^{-1}\) gives the differential
on a single segment of length parameter \(t_j+s-t\) starting
at \(G^t w_j\), divided by \(a_j\). Its norm is at most
\(e^{\delta_j|s-t|}\) by the weighted maximum. Passing to
the limit proves the first line of (SH4). Reversing the
original segments uses \(L_{t_j}(w_j)^\dagger=L_{t_j}(w_j)^{-1}\)
and the same norm \(a_j\), since the metrics are compatible.
Thus the reversed limit is exactly \(W^\dagger\) and satisfies
the reversed estimates. This proves boundedness of both
images under their full linearized orbits. The scaled
symplectic forms are multiplied by \(a_j^{-2}\to0\) in
both directions, proving isotropy.

Finally
\[
   d_{v_j}(f\circ\pi G^s)L_{t_j}(w_j)/a_j
                    = d_{w_j}(f\circ\pi G^{t_j+s})/a_j\to0
\]
by (SH5). The same calculation applies to a smooth invariant
\(F\) with a constant bound in place of (SH5), and to the
reversed segment. Continuous invariants agree at the two
endpoints of every segment and hence also in the limit.
This proves all claims. \(\square\)

## 2. A direct test on the time-linear coefficient, also at singular orbits

For \(w\in Y\) and \(t\in\mathbb R\) write
\[
              C_j(w,t)=\frac1{j!}d(S_w^t)_w N_w^j
                                  \big|_{\mathcal C_w} .
\]
These are the actual coefficient maps in (SH1), from
\(\mathcal C_w\) to \(\mathcal C_{G^t w}\).
The compact lift is chosen using the closure of the central
frequency line as in RU. It is the same along any one orbit
since that parameter is invariant. The residual field commutes
with both flows, and on the central fiber its linearization
is carried to the linearization at the translated point.
In particular along any one orbit the suprema of all these
coefficient norms over all initial shifts and durations are
finite. One can work on a compact central fiber with a
single analytic action in a neighborhood, without choosing
any continuous family of actions across different frequencies.

For every fixed \(s\) and \(f\in\mathcal A\),
\[
 \begin{split}
    d(f\circ\pi G^s)_{G^t w} C_j(w,t)&=0 &&(j\ge2),\\
    \|d(f\circ\pi G^s)_{G^t w} C_1(w,t)\|&\le C_f .
 \end{split}                                                       \tag{SH6}
\]
Indeed the corresponding sum with powers of \(t\) is bounded
by \(C_f(1+|s+t|)\) by (SH5). At fixed \(w\) its coefficients
are continuous functions of one compact torus phase. Return
to any prescribed phase at arbitrarily large times and divide
successively by the largest remaining power. This kills each
coefficient above one and proves the uniform estimate at one.
The argument also applies to smooth first integrals, giving
zero already for \(j=1\). The constant \(C_f\) does not depend
on the fixed offset \(s\).

**Theorem SC.** If the time-linear coefficient is unbounded
on \(Y\times\mathbb R\), the obstruction in (SH4) occurs.
More generally the same is true if any \(C_j\) with \(j>0\)
is unbounded. In particular if the invisible bounded spaces
(SH3) cannot support such a pair of maps, every positive-order
coefficient is uniformly bounded, and the whole differential
is uniformly linear by Theorem SH.

**Proof.** Take the largest \(j\ge1\) with unbounded coefficient.
There are only finitely many possible powers by nilpotence and
the dimension of the contact planes. The contact actions are
symplectic there, and \(N_w\) belongs to the symplectic Lie
algebra. Direct multiplication gives
\[
 \begin{split}
 C_j(w,t)^\dagger&=(-1)^j C_j(G^t w,-t),\\
 C_j(w,t)^\dagger C_j(w,t)&=(-1)^j N_w^{2j}/(j!)^2,\\
 L_b(G^t w) C_j(w,t)L_a(w)^{-1}
    &=\sum_{l\ge j}\binom{l}{j}(b-a)^{l-j}
                       C_l(G^a w,t+b-a).
 \end{split}                                                       \tag{SH7}
\]
For the last line commute the compact and residual actions
and use the exponential of \((b-a)N\) in addition to the
power \(N^j/j!\). Unlike the full differential, a higher
coefficient alone need not compose as a cocycle.

Take a sequence of orbits on which the suprema of
\(\|C_j\|\) diverge. Choose segments approaching those
orbitwise suprema to relative error tending to zero, allowing
arbitrary initial shifts. Normalize by the chosen diverging
norms and pass to limits of source, target and coefficient
as in §1. For each fixed \(a,b\) the higher terms in (SH7)
vanish after normalization, by maximality of \(j\). The
leading term has limiting norm at most one by the choice of
segments. This gives the two-sided bound in (SH4), including
for the adjoint. Isotropy follows from the second identity,
since \(C_{2j}(w,0)\) is bounded or identically zero.
The remaining assertions follow from (SH6). \(\square\)

In particular the obstruction uses *bounded* invisible fields,
even if unbounded higher coefficients occur near states with
several distinct nilpotent block sizes. It does not follow
merely by taking one highest variation at a fixed regular
state. The choice of orbitwise maxima is important.

## 3. Two geometric formulas on the generic torus locus

Use the invariant regular pieces of [SF §§1–4](sharp-flow.md)
and [PR7–PR9](pole-removal.md). We make the choice of frequency
parameters explicit. Use the pair-sum list \(\nu\) from PR4,
with a separating tuple containing regular gradient coordinates.
Choose a finite connected analytic decomposition with simple
distinct **grouped** labels and constant generic pattern,
discarding a measure-zero set. One may instead start with the
distinct active roots of the original cleared tuple, since the
list of all pair sums includes twice every root and changes
the phase torus by at most a finite covering. All statements
below are on dense full-measure generic starts, discarding
additional integer resonances which do not hold identically.
In particular the closure torus of a generic time line contains
all the velocities from its local piece. The smooth compact
action of PR9 is thus an ordinary action-angle description on
an open neighborhood of this generic state after shrinking,
with the same fixed action giving the actual flow at the
varying nearby angular velocities. The generic tori and their
finite lifts have finitely many fixed integral coordinate
conventions. This follows by taking the integer relations
holding identically on each connected analytic piece and
using the common finite covering multiplier \(|D|!\).

Use a speed neighborhood of one and write the resulting
angular velocity as \(\omega=(\omega_j)_{1\le j\le s}\)
in these lifted coordinates. Denote the action generators
by \(U_j\), their moments by \(I_j=\vartheta(U_j)\),
the canonical one-form by \(\vartheta\), the full symplectic
form by \(-d\vartheta\), and kinetic energy by \(H=|p|^2/2\).
The generators are independent on a generic orbit, since the
phase map there is a finite covering of the actual orbit
torus up to any redundant directions. To justify this last
point with the pair-sum convention, the original cleared tuple
with its distinct active frequencies distinguishes *all*
phases of its own generic torus by its full time signals.
The pair-sum torus is its image under a homomorphism with
finite kernel. The quotient action along its dense line
recovers the genuine time trajectory, so it has full torus
dimension. The extra lift through \(D\) only changes the
finite covering.

There are uniform bounds over all these pieces
\[
                   |d\omega|\le C,\qquad |I|\le C .               \tag{SH8}
\]
The roots are Lipschitz by [Bronshtein's theorem](https://arxiv.org/abs/1309.2150)
for the analytic hyperbolic recurrence on compact charts.
The angular velocities use fixed linear extractions on a
finite list of pieces. For the moments, the canonical form
evaluated on a generator is constant along the whole orbit
torus by invariance. Its integral over a basic angular loop
is bounded by the uniform length bound in SF §2, giving (SH8).
No uniform bound on the **pointwise** angular derivatives is
inferred from that length estimate.

Contact preservation of the local actions on the full cone,
together with \(\vartheta(X_H)=2H\), gives
\[
       dH=\sum_j \omega_j\,dI_j,\qquad
       2H=\sum_j\omega_j I_j,\qquad
       dH=\sum_j I_j\,d\omega_j.                                  \tag{SH9}
\]
The first equality uses \(X_H=\sum_j\omega_j U_j\)
and \(dI_j=\iota_{U_j}(-d\vartheta)\).
The last follows by subtracting the first from the derivative
of the middle equality. Differentiating the torus action at
its time-dependent angle yields on this generic locus
\[
 \begin{split}
      N_w&=\sum_j U_j(w)\otimes d\omega_j(w),\qquad N_w^2=0,\\
      C_1(w,t)&=\sum_j U_j(G^t w)\otimes d\omega_j(w)
                                      \quad\text{on }\mathcal C_w.
 \end{split}                                                       \tag{SH10}
\]
Here the first identity is on the full cone. Indeed differentiate
\(G^t y=S^{t\omega(y)}y\) at \(w\) with \(S^\theta\) the local
torus action. Left multiplication by \(S^{-t\omega(w)}\)
gives the residual differential \(1+tN_w\). The roots are
invariant under the entire local action, so \(d\omega(U_j)=0\).
Restricting to a fixed speed shell and the contact planes is
legitimate. On that restriction one can replace \(U_j\) by
\(U_j-I_j Z\) in the sum since \(I\cdot d\omega=dH\).

**A Hessian criterion.** In any fixed torsion-free connection,
on the full cone one has the exact identity
\[
 (-d\vartheta)(N_w u,v)
   =\sum_j d\omega_j(u)dI_j(v)
   =\nabla^2 H(u,v)-\sum_j I_j\,\nabla^2\omega_j(u,v).             \tag{SH11}
\]
This is the derivative of the last equation in (SH9) and
symmetry of the resulting tensor. It identifies the precise
second-derivative combination governing the instantaneous
shear. The individual \(\nabla^2\omega_j\) can be large even
though their linear combination stays bounded. Uniform
\(C^{1,1}\) control of the smooth velocity branches on the
regular pieces suffices for a uniform bound on \(N_w\) there.
More generally, any bounded representation of the moments
in terms of differentials of smooth frequency invariants
gives the same conclusion. Precisely, suppose
\[
              I=\sum_{\ell=1}^b c_\ell\,\nabla f_\ell(\omega)
\]
with \(|c_\ell|\le C\), functions \(f_\ell\) of the velocity
variables with uniformly bounded second derivatives near
their values, and \(f_\ell\circ\omega\) of uniformly bounded
second state derivatives. The chain rule and (SH8) then
bound the sum in (SH11). No derivatives of the coefficients
\(c_\ell\) are required. Symmetric polynomials of the original
roots give examples of smooth frequency invariants.

**A twist criterion controlling both endpoints.** The \(dI_j\)
are independent on the full cone. Differentiating the first
identity in (SH9) gives \(\sum_jd\omega_j\wedge dI_j=0\).
Taking one argument in the common kernel of the \(dI_j\)
and using independence on the other gives
\[
                  d\omega=S\,dI,\qquad S=S^\mathsf T .
\]
This symmetric matrix is constant on the torus, by the
invariance of \(\omega,I\) and the independence of \(dI\).
Write \(V_j=X_{\omega_j}\) for the bounded Hamiltonian
fields of the frequencies, \(V=(V_j)\) for the matrix of
their columns and \(S^\dagger_{\rm MP}\) for the Moore–Penrose
inverse, here distinct from the symplectic adjoint. Then
\[
                C_1(w,t)= V(G^t w) S^\dagger_{\rm MP} d\omega(w)
                                        \quad\text{on }\mathcal C_w .
                                                                    \tag{SH12}
\]
Indeed \(V=US\) and \(d\omega\) takes values in the image of
\(S\). Thus a uniform lower bound on the absolute values of
the nonzero twist eigenvalues controls the full time-linear
coefficient over all generic states. No sign condition on
\(S\) is needed. This gives a necessary degeneration of the
twist on any sequence of generic tori with unbounded
coefficients.

When \(S\) has one sign, a uniform bound on the instantaneous
full-cone shear \(N_w\) alone already gives the same bound on
the coefficient with two different endpoints, up to a uniform
choice of norm. Indeed its pairing with a second vector is the
bilinear form with matrix \(S\) on their two moment derivatives.
Cauchy–Schwarz for \(\pm S\) bounds it by the geometric mean
of the absolute diagonal values in (SH11) at the two states.
We do not apply this last argument to an indefinite twist.

For the contact restriction one may use the same Schwarz
argument whenever \(S\) has one sign just on
\(\ker\omega^\mathsf T\). In particular this holds if the
frequency rank on the unit shell is at most one.
To check this, \(dI\) on the unit shell maps onto that
hyperplane by (SH9) and full-cone independence. Moreover
\(SI=\omega\), since \(I^\mathsf T d\omega=\omega^\mathsf T dI\).
The \(S\)-pairing splits off \(\mathbb R I\) from that
hyperplane with \(I^\mathsf T S I=1\). Hence the restricted
form has rank exactly the frequency rank on the shell, and
a symmetric form of rank at most one is semidefinite.

## 4. Uniform integrability over each generic orbit torus

Let \(\mathcal T\) be one generic orbit torus with normalized
translation measure \(m_\mathcal T\). In the same fixed
coordinates as above, for every \(1\le k\le s\),
\[
        \int_{\mathcal T}\|\textstyle\bigwedge^k U(w)\|
                           \,dm_\mathcal T(w)\ \le C_k.            \tag{SH13}
\]
The constants are independent of the torus, including near
collisions. For the covering phase map \(h:T^s\to\mathcal T\)
through any initial point, restrict to \(k\) coordinate angles
and hold the others fixed. This is an immersion and its
multiplicity is at most the uniformly bounded degree of the
finite cover. Its image lies in a uniformly definable family
of sets of dimension at most \(k\): use exactly the finite
short-trajectory relation (SF5) with \(k\) angular variables
in place of one, on the compact angular cube. There are
at most \(|D|\) possible states over any phase, also in the
extended definable parameter family. The image sets have
uniformly bounded \(k\)-volume. Indeed embed the compact unit
bundle in a fixed bounded Euclidean chart system as in
[SF §2](sharp-flow.md). For each coordinate projection to
a \(k\)-plane, the generic fibers of a set of dimension at
most \(k\) are finite or empty. Their cardinalities at such
values are bounded by the uniform component bound for
definable families. On the smooth strata the sum of absolute
coordinate projection Jacobians dominates unit \(k\)-volume
by the minor identity for an orthonormal \(k\)-frame. The
area formula thus gives the claim, with lower-dimensional
strata contributing zero. Integrate the corresponding
parameter Jacobian using the covering multiplicity bound,
then integrate the remaining angles and sum the finitely
many coordinate \(k\)-minors. This proves (SH13).

**Theorem SIg.** Even with no lower bound on the twist or
upper bound on the second derivatives of the frequencies,
\[
 \boxed{\quad
  \int_{\mathcal T}\sup_{t\in\mathbb R}
       \|\textstyle\bigwedge^k C_1(w,t)\|\,dm_\mathcal T(w)
                   \le C_k'\quad}                                 \tag{SH14}
\]
on every generic orbit torus. In particular for \(k=1\) the
fraction of initial phases having coefficient greater than
\(R>0\) at *some* time is at most \(C'_1/R\), uniformly
over those tori. The same bound holds with the roles of
source and target reversed.

**Proof.** For compatible symplectic Euclidean norms a map
and its symplectic adjoint have identical singular values.
By the first identity in (SH7), (SH10) applied in the
reverse direction yields
\[
        \|\textstyle\bigwedge^k C_1(w,t)\|
               \le C^k\|\textstyle\bigwedge^k U(w)\|
\]
for all \(t\), using only the uniform first-derivative bound
in (SH8) at the other endpoint. Now use (SH13). For \(k>s\)
the expression is zero. \(\square\)

It follows that the same integrated supremum is bounded on
the whole unit bundle for Liouville measure. Indeed the
generic set has full measure. Along a generic torus the
integrand is a continuous function of the starting phase,
since the supremum is the maximum over the compact target
torus of the expression in (SH10) and all data are continuous
on that torus. More explicitly, the PR9 compact action
preserves the parameter and the moment and frequency
differentials are transported by its derivatives. The same
description is available if the original initial position
chart becomes singular along the orbit. Time averages on
the torus give its Haar integral. Apply bounded convergence
to time averages of each truncation of the integrand using
Liouville invariance, then monotone convergence. This argument
does not transfer a pointwise bound to measure-zero tori.

## 5. Sharp finite-time integral exponents on the actual bundle

Put \(n=2d-1=\dim Y\) and \(r=r_*\) from SE. Let \(dw\)
be normalized Liouville volume. Then for \(1\le k\le n\)
one has
\[
 \boxed{\quad
    \int_Y \|\textstyle\bigwedge^k dG^t_w\|\,dw
               \asymp(1+|t|)^{\min(k,n-k,r)} .\quad}              \tag{SH15}
\]
For any fixed number \(b\) of prescribed times \(t_i\)
with \(|t_i|\le T\), the joint graph map
\(w\mapsto(w,G^{t_1}w,\ldots,G^{t_b}w)\) has integrated
\(k\)-Jacobian bounded by \(C_{b,k}(1+T)^{\min(k,r)}\).
This estimate is sharp when one \(|t_i|\) equals \(T\).
The upper estimate holds also for the \(k\)-dimensional
area of the graph over any affine coordinate \(k\)-plaque
in a fixed finite compact analytic chart cover, with constants
uniform in the complementary coordinates. The proof includes
singular states without excising small denominators.

**Upper estimate.** Use the complete ordered frequency list
\(\nu\) of pair sums in [SE §2](singular-entropy.md).
It is globally Lipschitz in compact charts by hyperbolicity
of the analytic root polynomial. Its compact image has
\(O(\delta^{-r})\) covering counts by SE and PH-U. The image
of any of the indicated \(k\)-plaques has the additional
\(O(\delta^{-k})\) bound by Lipschitz continuity. Cover it
by \(O((1+T)^{\min(k,r)})\) boxes of side \(1/(1+T)\).

On any one box, put \(\nu^0\) equal to its center. For
a fixed requested time \(t_i\), every phase needed to specify
the shifted quotient signals is given exactly by
\[
              e^{it_i\nu_l(w)}=
                     e^{it_i\nu_l^0}
                     \exp\big(i t_i(\nu_l(w)-\nu_l^0)\big).
\]
The first factors are just bounded parameters and the second
use bounded arguments. The graph of the actual endpoint is
therefore contained in a fixed definable family of relations
with at most \(|D|\) choices over the starting point. In
detail, use the normalized or unnormalized presentations of
SE on their finite definable pieces, multiply the coefficients
by these phases, and impose
\(B(t_i+s)\,h(\pi G^s y_i)=P(t_i+s)\) for \(0\le s\le1\).
Here \(y_i\) denotes a proposed endpoint. Only bounded
trigonometric arguments and a fixed short analytic flow
are required. The shifted denominator on actual parameters
is not identically zero. For a definable enlarged parameter
family require this explicitly, or restrict the constant
unit phases to be equal for equal labels. Time analyticity,
separation by \(h\) and the finite group give the stated
fiber bound even when \(B(t_i)=0\). These relations do not
require the choice of one definable lift.

For the \(b\) endpoints simultaneously the relation has
at most \(|D|^b\) choices over each initial point. Its
graph over the plaque has dimension at most \(k\) and uniformly
bounded \(k\)-volume by the same projection argument as for
(SH13). This bound controls the actual graph area, since the
starting point is retained as a coordinate. Summation over
boxes proves the assertion on each plaque. Integrate the
remaining initial coordinates and sum coordinate minors to
obtain the integrated \(k\)-Jacobian on the bundle. A single
time gives the upper bound of (SH15) with exponent
\(\min(k,r)\). The singular values of the contact restriction
come in reciprocal pairs with one extra value one on the
flow line. Hence the \(k\) and \(n-k\) exterior norms agree
in the chosen norm, proving the additional upper bound.

**Lower estimate.** Take a generic point of maximal unit
frequency rank in an open piece and a smaller compact
positive-volume neighborhood in its PR9 action chart.
The actual variable speeds there use the same torus action.
The differential has the exact form
\[
        dG^t_w=d(S^{t\omega(w)})_w\,(I+tN_w)
\]
where the derivative in the first factor is taken at fixed
angle. It and its inverse have a uniform bound on this
neighborhood, by joint smoothness of the compact action.
The null-square matrix \(N_w\) has rank \(r\) on the
contact planes, by independence of the angular generators
and the frequency rank (the flow direction is annihilated).
On a smaller patch its nonzero singular values are bounded
below. For \(|t|\) large the first \(r\) singular values
of \(I+tN_w\) are bounded below by \(c|t|\). The remaining
ones through index \(\lfloor n/2\rfloor\) are at least one
by the contact reciprocal pairing. Thus the claimed single-time
lower exponent follows by restricting the integral to the
patch and using complementary degrees as before. For the
joint graph the initial identity coordinate ensures all
singular values are at least one, and the endpoint at time
of magnitude \(T\) gives the first \(r\) lower bounds.
This proves (SH15) and the graph assertions.

## 6. A geometric source of a uniform twist bound

One can obtain the lower bound needed in (SH12) by a Jacobi
calculation, without requiring the whole normal bundle to
be free of conjugate points. Here we use the full cone fields
of §3 at a generic unit state \(w\). Write \(\gamma(t)\) for
its base geodesic and
\[
          Y_j(t)=d\pi\,U_j(G^t w),\qquad Y(t)=(Y_1(t),\ldots,Y_s(t)).
\]
These are bounded Jacobi fields, with bounded derivatives,
by commutation of the action with the flow and compactness of
the orbit torus. The bounds on individual columns can for
now depend on the torus. The symbol \(Y(t)\) here denotes a
matrix along \(\gamma\), distinct from the unit bundle \(Y\).

**Theorem SRi.** Suppose along this trajectory there is a
parallel subbundle \(E\subset\gamma^*TX\), invariant under the
curvature operator \(R_\gamma=R(\cdot,\dot\gamma)\dot\gamma\),
containing all \(Y_j\). Suppose on \(E\) there exists a bounded
symmetric solution \(K\) on \(\mathbb R\) of
\[
                            K'+K^2+R_\gamma|_E=0 .                \tag{SH16}
\]
Then \(\dim E=s\), the twist \(S\) of §3 is positive definite
with **both** extremal eigenvalues controlled by uniform
constants,
\[
                       cI\le S\le CI ,
\]
and the angular generators and the time-linear coefficient
are uniformly bounded on this torus. The constants are
independent of the torus, the chosen subbundle and the bound
on \(K\). The assumptions need only hold on one dense
trajectory per torus. They allow arbitrary curvature and
conjugate points in the orthogonal complement. For example
a bundle spanned by parallel factor velocities of a product
of round spheres satisfies (SH16) with \(K=0\). In that
example the transverse sphere directions need not be included.

**Proof.** Use parallel coordinates in \(E\). For any Jacobi
field \(X\) there put \(V_X=X'-KX\). Symmetry and (SH16)
give
\[
            V_X'=-K V_X,\qquad
            \frac{d}{dt}\langle X,V_X\rangle=|V_X|^2.              \tag{SH17}
\]
For a field with both \(X,X'\) bounded this shows that \(V_X\)
is square-integrable on the full line. Take sequences tending
to both ends on which \(V_X\to0\). The boundedness of \(X\)
then forces the nondecreasing quantity in (SH17) to vanish at
both ends, so \(V_X=0\) identically. In particular \(Y'=KY\).

Take any full-cone initial variation \(v\) and set \(b=dI(v)\).
Project its Jacobi field orthogonally to \(E\), obtaining a
Jacobi field \(X\) there by parallelism and curvature invariance.
In position and covariant velocity coordinates the symplectic
pairings \(dI_j(v)\) are the Wronskians against \(Y_j\).
Since \(Y'=KY\), this means
\[
                       b=Y(t)^\mathsf T V_X(t).
\]
Every \(b\in\mathbb R^s\) occurs by independence. Thus \(Y\)
has full column rank. Conversely if \(b=0\), (SH10) gives a
bounded full variation along this torus, hence \(V_X=0\).
Giving a Jacobi field in \(E\) arbitrary initial derivative
and zero initial value shows that \(Y(0)^\mathsf T\) is
injective as well. Thus \(\dim E=s\).

Again by the differentiated compact action,
\[
                          X(t)=X_0(t)+t\,Y(t) S b,
\]
where \(X_0,X_0'\) are bounded for the fixed torus and variation.
For the derivative this follows either by the action-coordinate
formula on the velocity variation or by smooth differentiation
of the compact-action factor along its constant-speed angles.
It follows that \(V_X\) is bounded since \(Y'=KY\).
Integrating (SH17) and using \(Y^\mathsf T V_X=b\) gives
\[
       b^\mathsf T S b
           =\lim_{T\to\infty}\frac1T\int_0^T |V_X(t)|^2\,dt
           \ \ge\ |b|^2
                 \left(\lim_{T\to\infty}
                      \frac1T\int_0^T\|Y(t)\|\,dt\right)^{-2}.     \tag{SH18}
\]
The inequality uses \( |b|\le\|Y\|\,|V_X|\) and Jensen.
The mean on the right is bounded above uniformly by (SH13)
at degree one and density of the translation. This proves the
positive lower bound without an orbit-dependent loss.

For a unit eigenvector \(b\) of \(S\), with eigenvalue
\(\sigma>0\), the identity \(US=(X_{\omega_j})_j\) and (SH8)
give \(|Y(t)b|\le C'/\sigma\) at every time. Then
\(1=\langle Y(t)b,V_X(t)\rangle\) gives
\(|V_X(t)|\ge\sigma/C'\). The equality in (SH18) implies
\(\sigma\le(C')^2\). Finally \(U=(X_{\omega_j})_j S^{-1}\)
and (SH12) prove the asserted uniform bounds. \(\square\)

When the hypothesis holds for all generic tori, the uniform
angular derivative bound gives the sharp global entropy estimate
\(N(Y,T,\epsilon)\asymp_\epsilon(1+T)^{r_*}\) by the compact
phase-net argument of SF, taking closures at each fixed horizon.
The theorem only controls the full differential's coefficient
on those tori. Passing from (SH14) or (SH15) to a uniform
pointwise estimate at arbitrary singular states, or controlling
the bounded-per-torus compact factor uniformly under (SH16)
alone, would require a further argument. Theorems SH and SC
give the local obstruction that any such failure must meet.
