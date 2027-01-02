# Roundness of the periodic torus-invariant four-sphere

We work in the remaining periodic bigon case of the
[December checkpoint, item 5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/README.md).
Assume the analytic, finite-spectral and finite geodesic signal
hypotheses used in [SP](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/sphere_periodic.md),
[AST](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/audit_spherical.md),
[SN and ST](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/sphere_normal.md) and
[GI](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/geo_inertia.md). In particular we retain
the original Laplace–Beltrami spectral identities, full gradient
rank somewhere and a complete finite band for a smooth effective
isometric two-torus action on \(S^4\). These geometric inputs are
available also for the concentrated directed mixed-gap problem
by [SR](sumrank.md) and [PH](horizontal.md) together with the
analyticity conclusion of [AQ](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/lead_analytic.md).
For the spectral step we also use closure of the reached finite
spectral span under measured multiplication and the identification
of the reached space with the invariants of a finite isometry group,
as specified in §§4–5. Numerical placement costs belong to the
specific observation protocol.

**Theorem SRound.** Under these hypotheses the original metric is
round up to scale and equivariant diffeomorphism. Thus in the
concentrated mixed-gap directed setting an effectively two-torus
invariant metric on \(S^4\) with the prescribed rank condition has
both minima four for the round metric and infinite otherwise,
using the nonperiodic exclusion in
[NSB](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/geo_singular_bigons.md). Sections 1–3
give the correction step. Sections 4–7 prove global rigidity
by passing from a Laurent calculation to the full equivariant
wave and heat traces. The argument does not assume an isospectral
deformation or a common eigenbasis with the round sphere.

**Theorem SA.** Normalize the corrected metric \(g_*\) of SP
to common prime geodesic length \(2\pi\). In the polar coordinates
of AST, at a generic initial direction the full corrected angular
cometric tends to zero at both ends of the complex meridian
cylinder \(Y=e^{is}\). The constant correction in SP is zero:
\[
       g^{-1}=g_*^{-1}+ \sum_{a,b=1}^2 A_{ab} Z_a\otimes Z_b,
                        \qquad A=0.                               \tag{SA1}
\]
Thus the original metric itself is periodic. The principal new
point is excluding a pole at \(Y=0\) when the angular direction
also approaches a mirror at an arbitrary power rate. No absence
of moving finite complex poles is assumed.

## 1. Polar coordinates and scaled jets

Use
\[
      (\cos s,\ \sin s\sqrt{1-x}\,e^{i\phi_1},\
                    \sin s\sqrt{x}\,e^{i\phi_2}),\qquad 0<x<1,
                    \qquad z=\cos s .
\]
The polar meridians are the same for \(g,g_*\). In cotangent
variables \(P,p,\eta_1,\eta_2\) dual to \(s,x,\phi_1,\phi_2\),
write the corrected twice-energy as
\[
  2H_*=P^2+D(z,x)p^2+2p\,B(z,x)^\mathsf T\eta+
                                              \eta^\mathsf T C(z,x)\eta,
 \qquad G_*=\begin{pmatrix}D&B^\mathsf T\\B&C\end{pmatrix}.       \tag{SA2}
\]
The original angular matrix \(G\) differs only by adding \(A\)
to \(C\). Each entry is rational in \(z,x\). Indeed the observed
expressions are polynomial in the ordinary sphere coordinates by
AST. Inverting a generic independent differential tuple and using
its polynomial gradient pairings gives a rational cometric in
rational charts. The angular contravariant entries use the
differentials of \(x\) and the two phase angles, which are rational
forms in the ordinary sphere coordinates. Torus invariance leaves
only \(z\) and the two squared complex radii, whose sum is
\(1-z^2\). The same argument applies after the constant correction.

At the second collapsed circle \(x=0\) the normal block of the
corrected angular cometric in the two Cartesian direction
variables \(v\), \(x=|v|^2\), is \(\csc^2 s\,I\) at \(v=0\)
by SN. Therefore
\[
             D(z,x)=\frac{4x}{1-z^2}+O(x^2)
                       \quad\text{over }\mathbb C(z).             \tag{SA3}
\]
The other mirror has the analogous formula in \(1-x\).
No uniform estimate on the remainder near \(z=\infty\) is
implied here.

For any weight expression \(f\), SP gives a finite list \(J_f\)
of integers such that its corrected geodesic signal is killed by
\[
                \prod_{j\in J_f}\left(\partial_t^2+
                                              j^2\,2H_*\right).
                                                                    \tag{SA4}
\]
Enlarge the list if necessary, and use a nonempty list also
for a constant. This follows on the open regular states by the
shifted frequencies in SP and everywhere by analytic continuation.
The vanishing at time zero is a rational or algebraic identity
in the displayed variables, since it uses finitely many
Hamiltonian derivatives of \(f\), and hence continues to the
complex values below. At a regular complex initial point the
identity holds on the local trajectory by the same argument.
In every scaled system \(t=\epsilon^\sigma\tau\), \(\sigma>0\),
with bounded initial twice-energy, a locally analytic limit of
rescaled signals, with convergence of all initial jets, is
therefore a **polynomial in \(\tau\)**. After multiplication by
the leading power of \(\epsilon\), the limiting differential
operator in (SA4) is an ordinary derivative of fixed order.
Any constant normalization of the signal depending on
\(\epsilon\) is allowed.

Choose a nonzero weight expression charged under the second
circle. Such expressions exist for two linearly independent
weights by the rank assumption and torus stability. Its product
with its conjugate is an invariant polynomial signal
\[
                     F(z,x)\in\mathbb C[z,x],\qquad
                  F\ne0,\qquad F(z,0)=0.                         \tag{SA5}
\]
The last vanishing holds because the second circle acts trivially
on that axis. In particular **every** monomial in the collected
polynomial has positive \(x\)-exponent. We shall use the same
\(F\) for all approaches to the mirror.

## 2. The Newton slopes of the reflected inverse coefficient

Write \(D\) as a ratio of two nonzero polynomials in \(z,x\).
For \(\kappa\ge0\) let \(\delta(\kappa)\) be the maximum of
\(a-\kappa b\) over numerator monomials \(z^a x^b\) minus the
corresponding maximum for the denominator. Set
\[
                       \rho(\kappa)=\delta(\kappa)+2\kappa .
\]
These functions are continuous and piecewise affine with finitely
many breakpoints. In particular \(\rho(0)\) is the degree of \(D\)
at meridian infinity with \(x\) generic. By (SA3) we have
\[
                    \rho(\kappa)=\kappa-2
                                \quad(\kappa\text{ sufficiently large}).
                                                                    \tag{SA6}
\]
Indeed at large \(\kappa\) the lowest \(x\)-exponents win, and
the ratio of their coefficient polynomials is \(4/(1-z^2)\)
with exponent difference one in \(x\).

Fix an open interval with unique leading monomials in both
polynomials and in \(F\), splitting at the additional finitely
many ties when needed. Write
\(\delta(\kappa)=a-\kappa r\) there, with \(r\in\mathbb Z\)
the difference in \(x\)-exponents of the two leading monomials.
We claim
\[
                    \rho(\kappa)>0\quad\Longrightarrow\quad
                    r\le1,\qquad \rho'(\kappa)\ge1 .              \tag{SA7}
\]

Take any fixed positive \(\kappa\) in this interval with
\(\rho(\kappa)>0\). Use zero torus momenta, so that the radial
and angular equations close on \(s,P,x,p\). Make the substitution
\[
 \begin{split}
 s&=i\log(1/\epsilon)+u,\qquad x=\epsilon^\kappa X,\qquad
           p=\epsilon^{\delta/2} Q,\\
 t&=\epsilon^{\rho/2}\tau,\qquad
     D_\epsilon(u,X)=\epsilon^\delta D(\cos s,\epsilon^\kappa X).
 \end{split}
\]
Here \(\delta,\rho\) abbreviate their values at this \(\kappa\).
Since \(\cos s=(\epsilon^{-1}e^{-iu}+\epsilon e^{iu})/2\),
the leading monomials give
\(D_\epsilon\to d_0 e^{-iau}X^r\), \(d_0\ne0\), with all
derivatives near \(u=0,X=1\). The equations in \(\tau\) are
\[
 \begin{split}
 u'&=\epsilon^{\rho/2}P,\qquad
 P'=-\tfrac12\epsilon^{\rho/2}(\partial_u D_\epsilon)Q^2,\\
 X'&=D_\epsilon Q,\qquad
 Q'=-\tfrac12(\partial_XD_\epsilon)Q^2 .
 \end{split}
\]
Use initial data \(u=P=0,\ X=Q=1\). The twice-energy
\(P^2+D_\epsilon Q^2\) is bounded. All solution jets converge
by differentiation of the displayed regular equations. In the
limit \(u=P=0\), and by energy conservation the solution satisfies
\(X'=d_0 X^{r/2}\) near one. The invariant signal (SA5), rescaled
by the reciprocal of its leading power, tends to a nonzero
constant times \(X(\tau)^l\) with \(l\ge1\). This is a polynomial
by (SA4). For \(r=2\) it would be a nonconstant exponential,
and for \(r>2\) it would be a negative power of
\(1-(r/2-1)d_0\tau\), neither of which is a polynomial germ.
This proves (SA7) without a sign condition on the leading term
and without following the scaled trajectory through any pole.

If \(\rho\) is positive at any point it stays positive to the
right and grows with slope at least one by continuity and
(SA7). Comparing with (SA6) gives
\[
       \rho(\kappa)\le0\ (0\le\kappa\le2),\qquad
       \rho(\kappa)\le\kappa-2\ (\kappa\ge2).                    \tag{SA8}
\]
In particular \(D\) has no pole at meridian infinity. The
same argument gives (SA8) for the approach to \(x=1\).
The proof does not presume that the leading coefficient at
generic \(x\) remains the leading one at a mirror.

## 3. The full matrix and the mixed correction

Suppose some entry of the angular matrix has positive degree
at meridian infinity, and take \(m>0\) to be the maximum such
degree. At generic real \(0<x<1\) the leading matrix
\[
             L(x)=\lim_{\epsilon\downarrow0}
                    \epsilon^m G_*(i\log(1/\epsilon),x)
\]
uses \(s\) as first argument here and in the rest of this
section. The same limit results for \(G\). The imaginary-slice
inequality of [GI §6](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/geo_inertia.md) states that
\(-G(it,x)\) is positive semidefinite generically on the real
slice, in any real direction chart. It uses the **original**
Laplace identities and [SI](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/sphere_inertia.md).
Consequently \(-L(x)\) is positive semidefinite. Its \(xx\)
entry is zero by §2. Its entire \(x\)-row must then vanish,
so \(L\) has only a torus block \(L_T(x)\), generically nonzero.

Keep \(x\) at a generic ordinary initial value \(x_0\). This
time put
\[
 s=i\log(1/\epsilon)+u,\quad
 (p,\eta)=\epsilon^{m/2}(Q,\lambda),\quad
 t=\epsilon^{m/2}\tau .
\]
The angular kinetic matrix in these rescaled momenta tends to
\(e^{-imu}L(x)\). As in §2 the twice-energy is bounded for
fixed initial momenta and \(u=P=0\) initially. In the limiting
equations \(u,P\) stay zero, \(x=x_0\), and
\[
               \lambda'=0,\qquad \phi'=L_T(x_0)\lambda .
\]
The evolution of \(Q\) does not enter these equations. All
jets converge on this regular patch. Every nonzero weight
polynomial has the form
\[
  e^{i w\cdot\phi}\,(\sin s)^{|w_1|+|w_2|}
   (1-x)^{|w_1|/2}x^{|w_2|/2}P_w(z,x)
\]
for a nonzero polynomial \(P_w\), by collecting monomials in
the ordinary sphere coordinates. Choose independent weights,
then generic \(x_0\) where both leading coefficients in \(z\)
are nonzero. After rescaling each by its own leading power the
limiting signals are nonzero constants times
\(e^{i w^\mathsf T L_T(x_0)\lambda\,\tau}\).
Polynomiality for every \(\lambda\) forces both rows
\(w^\mathsf T L_T(x_0)\) to vanish. This contradicts the choice
of \(m\), proving boundedness of every matrix entry at infinity.

Finally the angular primitive formula [ASJ](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/audit_spherical.md)
for the original metric gives the constant Laurent coefficient
of \(G\) as its meridian shear divided by \(2\pi\). Equivalently,
the linearized angular return for the corrected metric is obtained
by integrating \(G_*\) in meridian time by the meromorphic
Jacobi continuation used in ASJ. Subtracting the constant torus
block \(A\) simply subtracts that block from the constant Laurent
coefficient and \(2\pi A\) from the linear shear. The corrected
flow has identity return, so the constant coefficient of \(G_*\)
is zero. Since there are no positive growth terms, the entire
corrected matrix tends to zero at \(Y=0\), and also at \(Y=\infty\)
by \(z=(Y+Y^{-1})/2\). Thus the imaginary-slice inequality now
gives \(-A\ge0\). The axial result
[STA](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/sphere_normal.md) gives
\(A_{11}=A_{22}=0\). A semidefinite matrix with zero diagonal
is zero, proving (SA1).

## 4. The arithmetic of every reached energy

The preceding argument gives more than (SA1). At generic
\(0<x<1\),
\[
              G(z,x)=O(z^{-2}),\qquad
              \det G(z,x)=d(x)z^{-2Q}(1+O(1/z)),\qquad Q\ge3
                                                                    \tag{SA9}
\]
for a fixed integer \(Q\) and nonzero rational \(d\).
Indeed the imaginary-slice inequality applies at both poles.
At the opposite pole the same directions and angles are used
up to the constant phase rotations of AST, since its direction
transfer is linear orthogonal and torus equivariant.
Thus \(-G\) is positive semidefinite on generic real angles
both for \(z\to+\infty\) and for \(z\to-\infty\). A nonzero
\(1/z\) leading coefficient is impossible by comparing the two
signs. The determinant cannot vanish identically since the real
metric is positive, and its first nonzero order is even by the
same sign comparison, at least six. This proves (SA9), including
at directions where the leading matrix itself is singular by
taking the determinant separately over the generic field.

Let \(L=-\Delta_g\ge0\). Every reached eigenvector is rational
on the ordinary complex sphere of AST. Indeed the finite
spectral words are generated by marks and spectral filters
on finite reached spectral sums. Each such filter on a fixed
finite list of energies agrees with a polynomial in \(L\).
Multiplication by a polynomial mark and the rational differential
operator \(L\) preserve rationality, since in rational coordinates
the volume contributes only the logarithmic derivative of the
determinant. To justify the finite-list argument independently
of the measurement implementation, each gradient expression
is finite spectral and the differential words generated from
the constant by measured multiplication and \(L\) are finite
spectral by the reached closure property of
[SR §§3–4](sumrank.md) in the directed setting. In the earlier
[SV setting](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/lead_spanning.md) the stated
spanning hypothesis likewise gives that closure. The word
span then contains its spectral projections by interpolation.
It is dense in the reached space and projects onto all of each
finite-dimensional reached eigenspace. Equivalently one may use
the reached field statement of [SY §1](symbols.md).

In the polar variables each such nonzero eigenfunction has a
Laurent expansion in \(Y=e^{is}\) with a first term at generic
direction \(v\), say \(Y^{-n}b(v)\), \(n\in\mathbb Z\).
Negative \(n\) is allowed. With indices \(a,b\) over the
angular coordinates, the positive Laplacian is
\[
 L=-\partial_s^2+\tfrac12(\partial_s\log\det G)\partial_s
    -G^{ab}\partial_a\partial_b
    -\left(\partial_aG^{ab}-\tfrac12G^{ab}\partial_a\log\det G\right)
                                                        \partial_b .
\]
By (SA9) all angular terms are lower order in this Laurent
expansion, and \(\partial_s\log\det G=2iQ+O(Y)\).
Comparison gives the exact relation
\[
                 \lambda=n(n+Q),\qquad
                 \sqrt{\lambda+Q^2/4}=|n+Q/2| .                  \tag{SA10}
\]
It requires no claim that every reached eigenfunction has a
trigonometric restriction, and in particular it allows the
characteristic pole alternative of SY.

## 5. Passing from the reached spectrum to the full wave group

By the finite quotient theorem [AQ](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/lead_analytic.md)
the reached space on the simply connected four-sphere is the
invariant space of a finite group \(\Gamma\) of isometries.
Discard ineffective elements. Set
\[
               P=\sqrt{L+Q^2/4},\qquad U(t)=e^{-itP}.
\]
We use the ordinary scalar half-wave calculus on half-densities.
The principal symbol is \(p(x,\xi)=|\xi|_g\) and the
subprincipal symbol vanishes, as follows by squaring and using
the zero subprincipal symbol of the scalar Laplacian on
half-densities. The wave propagator is a Fourier integral
operator for the homogeneous geodesic flow. In particular at
the period \(2\pi\) it is a classical order-zero
pseudodifferential operator since the canonical graph is the
identity. See the [periodic wave construction used by Zelditch,
Lemma 2.1](https://www.numdam.org/item/10.5802/aif.1524.pdf#page=12).
All unit geodesics have this common **prime** period, as in
[SPA](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/sphere_periodic.md). The scalar square-root
shift does not affect the canonical graph or subprincipal
transport.

In fact
\[
                     U(2\pi)-(-1)^Q I\in\Psi^{-\infty}.           \tag{SA11}
\]
By (SA10) the difference kills the invariant projector
\(|\Gamma|^{-1}\sum_{\gamma\in\Gamma}\gamma^*\). Around any
point with trivial stabilizer, the kernel of every summand
with nonidentity \(\gamma\) in this composition is smooth
near the diagonal. The identity summand must therefore be
smooth there too. Such points form a dense open set since a
nonidentity isometry cannot fix an open set. All homogeneous
symbol coefficients of the difference vanish there, hence
everywhere by continuity. Classicality proves (SA11).

**Alternative continuation from (SA11).** [Theorem EC](sphere2.md)
uses an exact character recurrence and only a short-time parametrix
at fixed generic rotations. It gives the round cluster characters
for every even-dimensional Zoll sphere with the standard maximal
torus action. In the present application the AST coordinates
identify the action with that standard action. Comparing the
grids in EC and (SA11) forces \(Q\) odd and proves (SA12).
One can then go directly to §7. The proof below gives an
independent route via the full-period oscillatory integrals.

The scalar sign equals \(-1\). To see this compare the principal
symbol of the return along one oriented equator of a fixed
two-sphere with the round return. Use the polar identification
of AST. The two flows have identical trajectories and identical
linearized Hamiltonian flows all along that equator. Indeed
the axial metric is round by SPA and the quadratic transverse
Hamiltonian and normal connection agree with the round ones
by [SN and the quadratic-gauge computation in ST](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/sphere_normal.md).
The cotangent Hamiltonians, including their square roots, thus
agree through second jets at the tangent covectors. The
principal symbol of the half-wave return is the same for both
metrics. Here is a direct way of keeping track of its phase.
Subdivide the return into sufficiently short steps. In common
coordinates the small-time generating phases have identical
values and first two differentials on the selected orbit,
by Hamilton–Jacobi and the common linearized flow. Their leading
amplitudes are the same positive mixed-determinant half-density
factors, with no subprincipal phase. Compose on a local plane
wave of the selected incoming covector, using a cutoff constant
one near the starting point and an annular frequency cutoff.
At the final point the stationary equations have a nonsingular
Hessian in the intermediate position and momentum variables
and the initial position: the incoming momentum is prescribed
and the final position is prescribed, and the endpoint
canonical transformation is the identity. The critical value,
Hessian signature and leading amplitudes consequently coincide.
This computes the same principal symbol for both returns,
including the Maslov factor. The round operator
\(P_0=\sqrt{L_0+9/4}\) on the unit sphere has exact eigenvalues
\(l+3/2\), so its return is \(-I\). This proves the sign claim.

Consequently all large eigenvalues of \(P\), including those
outside the reached space, lie in disjoint clusters indexed by
\(\nu_l=l+3/2\), with errors \(O_N(l^{-N})\) for every \(N\).
Indeed the smoothing operator in (SA11) times any power of \(P\)
is bounded. Apply this to each normalized eigenvector to bound
\(|e^{-2\pi i P}+1|\) on that eigenline. There is no assertion
at this stage about multiplicities or exact coincidence inside
the clusters.

## 6. Integer characters eliminate the multiplicity ambiguity

Let \(R_\theta\) be the unitary action of the coordinate torus,
with the same convention on the ordinary sphere and the given
metric. Let \(\chi_l(\theta)\) be the character of the entire
\(P\)-cluster at \(\nu_l\), summing all eigenspaces therein,
and \(\chi_l^0(\theta)\) the corresponding round character.
We prove
\[
                         \chi_l=\chi_l^0
                         \quad\text{for all sufficiently large }l .
                                                                    \tag{SA12}
\]
Pointwise asymptotics at irrational rotations alone would not
justify this assertion. We include the uniform estimate needed
to pass to integer Fourier coefficients.

Choose \(\psi\in C_c^\infty(\mathbb R)\) with
\(\sum_{j\in\mathbb Z}\psi(t+2\pi j)=1\), and a smooth cutoff
\(\beta\) supported in a positive annulus about one, identically
one on a smaller neighborhood of one. Put \(\hbar=1/\nu_l\).
For any fixed positive integer \(r\),
\[
 I_l(\theta)=\frac1{2\pi}\int \psi(t)e^{it/\hbar}
   \operatorname{Tr}\bigl(R_\theta U(t)\beta(\hbar P)^r\bigr)\,dt
     =\chi_l(\theta)+O(\hbar^\infty)                               \tag{SA13}
\]
uniformly in \(\theta\). In fact the Fourier transform of
\(\psi/(2\pi)\) is one at zero and zero at the other integers.
In the cut-off annulus all spectral displacements from the exact
grid are \(O(\hbar^\infty)\). The derivative of this Fourier
transform is bounded and the total number of eigenvectors in
the annulus is \(O(\hbar^{-4})\) by the ordinary elliptic counting
bound. The same identity holds for the round metric.

### 6.1. Exceptional rotations and the displacement bound

The space \(\mathcal G\) of oriented unit geodesics is the
compact smooth quotient of the unit cosphere bundle by the
free periodic flow. The two-torus acts smoothly on it. Its
fixed points are precisely the four oriented equators of the
two fixed spheres. Indeed if a geodesic orbit is preserved,
the commuting torus acts on it by time translation. A connected
circle subgroup in the kernel fixes the whole parametrized
geodesic. A nonconstant such geodesic necessarily lies on
one of the axes by the standard linear action in AST. Invariance
under the other circle then makes it a parallel there, hence
the equator by roundness of that fixed sphere. All four
orientations actually occur. The same argument applies to the
ordinary sphere.

There exists a finite union \(E\) of proper character kernels
of the torus, and a constant \(c>0\), such that for both spaces
of geodesics
\[
 d(y,\theta y)\ \ge\ c\,\delta(\theta)\,d(y,\mathcal G^{\mathbb T^2}),
             \qquad \delta(\theta)=\min(1,d(\theta,E)).             \tag{SA14}
\]
Use invariant auxiliary metrics. Near any fixed point, linearize
by the equivariant exponential map. There are finitely many
nonzero isotropy weights and no zero weights since the fixed
points are isolated. Each rotation displacement factor
\(|1-e^{i w\cdot\theta}|\) bounds the distance to its kernel
from below up to a fixed constant. Include all those kernels
in \(E\). Away from smaller fixed neighborhoods take finitely
many invariant tubular neighborhoods of torus orbits, with
closures in larger ones having smooth equivariant projection
to the central orbit. The smaller closures are compact. These
projections are uniformly Lipschitz there, by bounded derivatives
for close points and compactness for distant points. For each
central orbit choose a nontrivial character trivial on its
proper closed stabilizer, and add its kernel to \(E\).
Projection onto that orbit and then to the character bounds
the original displacement from below as required.

Write \(\Phi^t\) for the unit geodesic flow. For
\(\theta\notin E\), the fixed equations for
\(R_\theta\Phi^t\) on the cosphere have, for each of the four
oriented equators \(C_\alpha\), the circle of solutions
\[
         (t,z_0)\in(\tau_\alpha(\theta)+2\pi\mathbb Z)\times C_\alpha ,
\]
where the times are the signed coordinate angles with the chosen
action convention. Denote the union by \(S_\theta\). On any
bounded time range,
\[
             d(R_\theta\Phi^t z_0,z_0)
               \ \ge\ c'\delta(\theta)\,
                       d((t,z_0),S_\theta).                       \tag{SA15}
\]
Indeed the quotient projection and (SA14) first give the
estimate for distance to the four circles, using the local
bundle charts. Near the closest circle compare with the
displacement of a closest point on it. The action and flow
have uniformly bounded derivatives on bounded time ranges.
The displacement along that circle bounds the distance of \(t\)
to the corresponding solution times, since the parametrized
unit-state orbit is embedded with prime period \(2\pi\).
Away from the circles use boundedness of the distance to
\(S_\theta\) and compactness. This proves (SA15), which avoids
having to choose a Diophantine sequence of rotations.

### 6.2. The comparison of leading oscillatory terms

For some fixed \(C,M<\infty\) we claim
\[
            |I_l(\theta)-I_l^0(\theta)|
                         \le C\hbar\,\delta(\theta)^{-M}
                           \qquad(\theta\notin E).                \tag{SA16}
\]
We give the stationary phase details because no uniform control
as the rotations approach the exceptional set is part of the
ordinary isolated-orbit trace formula.

Work on half-densities and split \(U(t)\beta(\hbar P)^r\)
into \(r\) equal time steps \(U(t/r)\beta(\hbar P)\).
Choose \(r\) so large that these admit ordinary small-time
mixed generating functions on a finite atlas of the compact
frequency annulus throughout the support of \(\psi\).
We use the standard semiclassical
[Hamilton–Jacobi parametrix, Chapter 10](https://math.jhu.edu/~lindblad/633/Zworski_final.pdf),
with principal transport as in
[the propagator construction](https://arxiv.org/pdf/math/0610308#page=8).
In coordinates each small step has phase
\[
                   S(t/r,x_j,\xi_j)-x_{j-1}\cdot\xi_j ,
\]
normalization \((2\pi\hbar)^{-4}\), and classical amplitude
with uniformly bounded derivatives on fixed compact supports.
Here \(\partial_\tau S=-p(x,\partial_x S)\),
\(S(0,x,\xi)=x\cdot\xi\). At leading order the mixed
determinant factor is
\(|\det S_{x\xi}|^{1/2}\), times the initial frequency and chart
cutoffs transported by the step. There is no subprincipal
factor. One may obtain these statements by solving the
Hamilton–Jacobi equation for small time, then the transport
equations in successive powers of \(\hbar\), starting with the
symbol of \(\beta(\hbar P)\). The first transport equation
is transport of a half-density by the characteristic flow,
giving the indicated Jacobian. Solving to arbitrarily high
order gives kernel errors \(O(\hbar^\infty)\) on the fixed
annulus by the evolution equation and Sobolev estimates.
All assertions concern bounded times. Chart transitions are
ordinary smooth changes of position coordinates, acting on
covectors and half-densities by their usual transformations.

After the trace, use \(r\) momentum variables, \(r\) position
variables, each four-dimensional, and \(t\). Identify the
terminal position with the rotated initial one, including its
half-density factor. The total phase is the sum of the short
phases plus \(t\). The dimension of integration is \(8r+1\).
The momentum derivatives set the incoming positions of each
step, the position derivatives match successive covectors and
impose the final rotated match. The time equation sets the
mean of the step energies \(p\) to one, hence the common energy
to one on matched trajectories. Thus the critical manifolds
are circles parametrized by the sets in (SA15), with all
intermediate data supplied by the actual trajectories. They
are the same in the two metric computations.

The following quantitative check justifies clean stationary
phase even as the parameter approaches \(E\).
In each of these local trace integrals, denote all integration
variables by \(w\) and the phase by \(\varphi_\theta\). On the
fixed compact supports,
\[
          |\nabla_w\varphi_\theta|\ge c\delta(\theta)
                  \operatorname{dist}(w,\mathrm{Crit}_\theta),     \tag{SA17}
\]
where the distance can be truncated at one and the critical
sets may be taken in slightly larger charts. Indeed a phase
gradient of norm \(e\) means that consecutive segments match
up to \(O(e)\), both in incoming position and outgoing
covector, by the displayed mixed generating phases. Starting
from the first incoming point and momentum, the actual
trajectory passes within \(O(e)\) of all the recorded positions
and momenta, by smooth dependence on a compact annulus and a
fixed number of steps. The time equation puts its energy
within \(O(e)\) of one, since the mean of the step energies
is within \(e\) of one and the true energy stays constant.
Normalize the initial covector and obtain a unit trajectory
whose rotated return displacement is \(O(e)\). By (SA15)
the time and initial unit state are within \(O(e/\delta)\)
of the listed solutions. Smooth propagation puts all
intermediate data within the same bound of the corresponding
critical data. For this argument one works in extended
coordinate domains whenever \(e/\delta\) is small, possible
uniformly by the fixed support margins. When it is bounded
below, the truncated-distance version holds directly.

In particular the normal Hessian on a critical circle has
smallest singular value at least \(c\delta\), by linearizing
(SA17) in normal directions. The circles have uniformly
bounded geometry in the step variables since they are smoothly
parametrized by the starting phase on a fixed equator and by
the time in a bounded interval. Distinct equators remain
separated in initial phase space, and different time copies
of the same equator are separated by \(2\pi\). One can use
finitely many fixed-size coordinate pieces of the circles
and their tubular charts on the extended domains, with
cutoffs on the original supports.

For explicit remainder control, take tubes of radius \(c_0\delta^2\)
about the critical circles with smooth cutoffs at that scale.
On the outside (SA17) permits integration by parts with
\(\nabla\varphi_\theta/|\nabla\varphi_\theta|^2\). After a fixed
number of integrations greater than \(4r+1\) the result,
including the prefactor, is bounded by \(C\hbar\delta^{-M}\)
with a fixed exponent \(M\). All cutoff derivatives and
inverses used here cost only powers of \(1/\delta\).

Inside, straighten each circle and write \((y,v)\) for its
tangential and \(8r\) normal variables. Taylor's formula gives
the phase as its critical value plus \(v^\mathsf T H(y,v)v/2\)
with \(H_0=H(y,0)\) real symmetric invertible. The matrix
\(H_0^{-1}H(y,v)\) differs from \(I\) by \(O(c_0\delta)\).
Its square root defined by the convergent power series is
self-adjoint for the \(H_0\)-pairing, including indefinite
signature. The change
\(v\mapsto(H_0^{-1}H(y,v))^{1/2}v\)
reduces the phase exactly to the \(H_0\) quadratic and has
differential uniformly close to \(I\) for small \(c_0\).
All finitely many required derivatives of the change and its
inverse cost at most fixed powers of \(1/\delta\).
For the resulting quadratic integral Fourier inversion gives
the leading stationary phase term with error at most
\(C\hbar\delta^{-M}\) after the normalization:
use \(|\exp(-i\hbar \xi^\mathsf T H_0^{-1}\xi/2)-1|
\le \hbar\|H_0^{-1}\||\xi|^2/2\) and bound the integrable
Fourier moments of the amplitude by finitely many derivatives.
The determinant factors also cost only powers of \(1/\delta\).
There is no positive power of \(\hbar^{-1}\) in the leading
term because \(8r\) normal variables exactly cancel the
prefactor \((2\pi\hbar)^{-4r}\).

The leading terms for the two metrics agree. Use identical
local charts and partitions along the critical trajectories.
The lifted torus actions are identical in the AST
identification. At every step the generating functions have
the same critical value and first and second differentials
along the trajectory, by the equality of the Hamiltonian
two-jets and of the resulting linearized flows used in §5.
This includes time derivatives by the Hamilton–Jacobi equation.
Their leading half-density factors, the trace identification,
and the stationary Hessian and its signature are identical.
This proves (SA16). In particular the equality uses the full
linearized normal motion along the two equators and does not
follow just from the equal periods.

### 6.3. Using integrality

For the finite defining list of nonzero integer characters \(w\)
of the kernels in \(E\), take
\[
                   B(\theta)=\prod_w(1-e^{i w\cdot\theta})^{M'}
\]
with an integer \(M'>M\). This nonzero Laurent polynomial has
integer coefficients and \(|B|\le C\delta^{M'}\).
By (SA13) and (SA16), and by continuity also on \(E\),
\[
                   \|B(\chi_l-\chi_l^0)\|_\infty=O(l^{-1}).
\]
Every Fourier coefficient on the left before taking absolute
values is an integer, since characters are sums of integral
weights with integer multiplicities. Eventually all those
coefficients are zero. There are no zero divisors in the
Laurent polynomial ring, so (SA12) follows. Neither the
cluster widths nor the pointwise trace approximation alone
would have sufficed here.

## 7. Heat coefficients force global roundness

Write
\[
        c=(9-Q^2)/4,\qquad
        Z(t,\theta)=\operatorname{Tr}(R_\theta e^{-tL})
\]
and use subscript zero for the round case. By (SA11) and
(SA12) there are continuous functions \(D_0,D_1\) on the torus
such that uniformly in \(\theta\) as \(t\downarrow0\),
\[
           Z(t,\theta)-e^{-ct}Z_0(t,\theta)
                       =D_0(\theta)+tD_1(\theta)+o(t).             \tag{SA18}
\]
Indeed the round \(L_0\)-eigenvalue is \(l(l+3)\). Each large
\(L\)-cluster agrees in full torus character with the respective
round eigenspace, and its eigenvalues differ from \(l(l+3)+c\)
by \(O(l^{-\infty})\). Subtract the common model exponential
inside each cluster and bound the difference divided by \(t\)
by the individual eigenvalue differences, using positivity
at large \(l\). Their sum is absolutely convergent by polynomial
spectral counting, uniformly in \(\theta\) since weight
characters have norm one. This gives a continuous derivative
at zero for the summed differences by dominated convergence.
The finitely many remaining terms are analytic in \(t\).

If both rotation angles are nonzero modulo \(2\pi\), the only
fixed points on the sphere are the two poles. Their full
curvature tensors are round by [SN §6](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/sphere_normal.md).
The equivariant heat coefficients at these isolated fixed
points therefore agree through order \(t\) for the two metrics.
This is the isolated-point case of
[Donnelly's fixed-set expansion, including Theorem 5.1](https://gdz.sub.uni-goettingen.de/download/pdf/PPN235181684_0224/PPN235181684_0224.pdf#page=170).
It follows also directly in normal coordinates with \(x=\sqrt t\,v\).
The action is linear there. The squared distance between
\(x\) and its rotated point through degree four uses only the
curvature tensor and the linear action. Indeed the metric in
normal coordinates is Euclidean through first order with
quadratic term determined by curvature, and perturbing the
straight segment to the geodesic affects its energy only
beyond degree four. The volume and leading heat amplitude
through degree two use the same data, and the diagonal first
heat coefficient uses only scalar curvature. Since \(I-R_\theta\)
is invertible on the tangent space, the Gaussian dominates
after rescaling, giving the stated agreement for each fixed
such \(\theta\). In particular
\[
          Z-Z_0=o(t),\qquad
       \lim_{t\downarrow0} Z_0(t,\theta)=
        \frac{2}{(2-2\cos\theta_1)(2-2\cos\theta_2)} .            \tag{SA19}
\]
In (SA18) this forces \(D_0=0\) on a dense set and then
everywhere, and \(D_1\) equals \(c\) times the displayed
limit on that set. The latter function is unbounded as one
angle tends to zero. Continuity on the compact torus forces
\(c=0\), so \(Q=3\).

Now set \(\theta=0\) in (SA18). The ordinary heat traces differ
by \(O(t)\), which in dimension four means equality through
the integrated second heat coefficient, including volume and
total scalar curvature. The usual scalar
[heat coefficients](https://www.mathematik.hu-berlin.de/~schueth/a3.pdf#page=1)
give equality of the integrals of
\[
    5\,\mathrm{Scal}^2-2|\mathrm{Ric}|^2+2|\mathrm{Rm}|^2
       =\tfrac{29}{6}\mathrm{Scal}^2+
                   2|\mathrm{Ric}_0|^2+2|W|^2 .
\]
Here \(\mathrm{Ric}_0\) and \(W\) denote trace-free Ricci and
Weyl curvature, using full tensor norms. By Cauchy–Schwarz the
scalar square integral is at least that for the unit round
sphere, with equality only for constant scalar curvature.
Thus \(\mathrm{Scal}=12\), \(\mathrm{Ric}_0=0\) and \(W=0\).
The entire metric has sectional curvature one. The sphere is
complete and simply connected, hence round. One can take the
isometry equivariantly in the polar identification, since radial
Jacobi fields now give the usual polar metric at the chosen pole.

**Conclusion.** Under the periodic four-sphere hypotheses at the
start of the note the only possible original metric is the round
one up to scale and equivariant identification. The proof uses
the rigidity of the corrected fixed spheres from the frozen work,
followed by (i) the angular scaling and imaginary inertia tests,
(ii) exact spectral arithmetic on the reached finite quotient,
(iii) propagation to the whole wave group modulo smoothing,
(iv) the torus character estimate and integrality, and (v) the
two heat comparisons. In particular the spectral arithmetic
step alone is not asserted to imply roundness on arbitrary Zoll
manifolds.

Together with the [nonperiodic exclusions in the frozen
checkpoint, item 5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/README.md), this supplies
the remaining geometric necessity whenever their analytic and
signal hypotheses hold. For the present mixed-gap concentrated
directed models, the round metric realizes dimension four by
[HJ](finite-jets.md) with \(\mathbb H P^1\), and the propagated
chart argument gives the matching lower bound. In the older
high-rank comparison regime the round answer is five by
[BR](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/rf_round.md). For a prescribed finite list
of rank \(r\), a negative conclusion in that older regime
excludes only dimensions \(n<r\), as in the original hypotheses.
