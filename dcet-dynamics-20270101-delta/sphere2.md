# Exact torus characters of Zoll clusters from short times

Here is a second proof of [the high-cluster character identity
(SA12)](sphere.md) which needs no uniform estimate near exceptional
rotations. It also gives the identity for a wider class of metrics,
independently of any placement, spectral arithmetic, or continued
complex geometry.

Let \(d=2m\ge2\). On
\(S^{2m}\subset\mathbb R\oplus\mathbb C^m\) use the standard
\(T=\mathbb T^m\) acting by independent coordinate rotations.
Suppose \(g\) is any smooth \(T\)-invariant metric whose unit
geodesics all have common **prime** period \(2\pi\).
Let \(L=-\Delta_g\) be the scalar positive Laplacian and
\(s_0=(d-1)/2\).

**Theorem EC.** For every sufficiently large integer \(l\),
the whole cluster
\[
              \bigl|\sqrt L-(l+s_0)\bigr|<1/4
\]
has the same \(T\)-representation as the round spherical harmonics
of degree \(l\). All high frequencies are in these clusters, at
distance \(O(l^{-1})\) from their centers. In particular the
exact multiplicity of weight \(k\in\mathbb Z^m\) in the cluster is
\[
  \begin{cases}
  \displaystyle\binom{\lfloor(l-\|k\|_1)/2\rfloor+m-1}{m-1},
                                         &\|k\|_1\le l,\\
  0,                                     &\|k\|_1> l .
  \end{cases}                                                     \tag{EC1}
\]
The statement concerns joint multiplicities of the **cluster**,
allowing the individual Laplacian eigenvalues inside it to split.

The ingredient that makes a short-time proof possible is a finite
recurrence for the characters. It follows by averaging an elliptic
operator with an exterior algebra symbol. This uses ordinary
pseudodifferential calculus and the elementary Fredholm index
as a virtual representation. No fixed-point index formula on
the space of geodesics is needed. The broader background includes
the ordinary polynomial cluster counts reviewed by
[Zelditch](https://www.numdam.org/item/10.5802/aif.1524.pdf#page=3)
and the equivariant Toeplitz-index approach of
[Boutet de Monvel](https://ems.press/journals/prims/articles/4470).
The argument below is direct, with no claim of priority for these
general methods.

## 1. A finite recurrence and a short-time sampling lemma

Let \(A\) be self-adjoint elliptic of order one on a closed
manifold, acting on complex half-densities, bounded below with
integer spectrum and positive scalar principal symbol \(p\).
Suppose a torus \(T\) acts by diffeomorphisms preserving \(A\).
Write \(R_\theta\) for its unitary action by inverse pullback.
Suppose also that the \(2\pi\)-periodic Hamilton flow is free on
\(Y=\{p=1\}\). Denote by \(\chi_n\) the \(T\)-character of the
\(n\)-eigenspace of \(A\), allowing zero spaces.

**Lemma ER.** For finitely many integral weights \(w_j\) of \(T\),
\[
  \left(\prod_{j=1}^{b}(1-z e^{i w_j\cdot\theta})\right)
               \sum_{n\in\mathbb Z}\chi_n(\theta) z^n
                 \quad\text{is Laurent polynomial in }z,e^{i\theta}.
                                                                    \tag{EC2}
\]
The series has only finitely many negative powers. In particular,
after an initial index independent of \(\theta\), its coefficients
at each fixed \(\theta\) are an exponential polynomial in \(n\)
with unit-modulus bases among the indicated weights evaluated
at \(\theta\).

**Proof.** Let \(B=S^1\times T\) act on \(Y\) by the Hamilton
flow and the cotangent action, and use \(z=e^{-it}\) for the first
circle character. The stabilizer of a point of \(Y\) projects
injectively onto a closed subgroup \(J\subset T\), by freeness
of the time action. It is a graph over \(J\). Thus there is a
character of the form \(z e^{iw\cdot\theta}\) trivial on this
stabilizer. Indeed any character of \(J\) extends to \(T\):
the restricted torus characters span a dense algebra on \(J\),
and a missing character would be orthogonal to that whole
algebra in Haar measure.

With such a character \(\lambda\), there is a smooth function
\(f\) on \(Y\) transforming by \(\lambda\) and nonzero at the
specified point \(y\). Average a nonnegative smooth bump \(b_y\)
positive there by
\(\int_B\overline{\lambda(g)}\,b_y(g y')\,dg\).
Take its support small enough that the contributing group elements
at \(y'=y\) have character with positive real part, possible
by compactness and triviality on the stabilizer. Finitely many
such functions give a nowhere-zero equivariant map \(f:Y\to E\)
into a sum of one-dimensional representations with characters
\(\lambda_j=z e^{iw_j\cdot\theta}\).

On the exterior algebra of \(E\), exterior multiplication by
\(f\) plus its Hermitian adjoint squares to \(|f|^2 I\).
Its even-to-odd part is therefore an invertible symbol, equivariant
for the exterior actions. Extend by degree zero in momentum and
quantize it to an elliptic operator \(D\) of order zero from
half-densities tensored with \(\Lambda^{\rm ev} E\) to those
tensored with \(\Lambda^{\rm odd} E\).

Average \(D\) under the source and target representations
\[
             \big(e^{-it A} R_\theta\big)\otimes\Lambda E(t,\theta)
\]
with the indicated parities. By
[Egorov's theorem](https://www.imath.kyiv.ua/~sigma/2011/106/sigma11-106.pdf#page=4)
the conjugated principal symbol at \(y\) is the symbol at
\(g^{-1}y\) conjugated by the exterior actions, hence the original
symbol. The difference from \(D\) is compact for each \(g\).
Conjugation is norm continuous: the generator commutators of a
zeroth-order operator are bounded since the first-order principal
symbols are scalar, so Duhamel's formula gives local norm bounds.
The average thus differs from \(D\) by a compact operator.
It is Fredholm and intertwines the two compact group actions.

In each fixed time weight the source and target are finite
dimensional. Their character difference equals the corresponding
difference of the kernel and cokernel, which are finite dimensional
in total. The virtual exterior character is
\(\prod_j(1-\lambda_j)\), proving (EC2).
Partial fractions at a fixed \(\theta\) give the last assertion.
The leading coefficient of the denominator never vanishes on the
torus and its degree is fixed, so the polynomial part has a uniform
degree bound. Coincident weights merely give higher powers of
\(n\). \(\square\)

**Lemma ES.** Choose any smooth \(\psi\) supported in
\((-\epsilon,\epsilon)\), \(\epsilon<\pi\), identically one
near zero, and set
\[
             F(\lambda)=(2\pi)^{-1}\int\psi(t)e^{it\lambda}\,dt .
\]
For each fixed \(\theta\) sufficiently close to the identity,
\[
               \sum_{n}\chi_n(\theta) F(l-n)
                           =\chi_l(\theta)+O_\theta(l^{-\infty}).
                                                                    \tag{EC3}
\]
If a real constant \(c\) is added to the argument of \(F\), the
contribution from a simple exponential \(u^n\), \(u=e^{i\tau}\)
with \(\tau\) in the region where \(\psi=1\), changes from \(u^l\)
to \(u^l e^{ic\tau}\) modulo a rapidly decaying error.

Indeed all finitely many \(w_j\cdot\theta\) may be taken near
zero inside that region. For a fixed \(\theta\) use Lemma ER,
extend the exponential polynomials to the full integer line and
discard the resulting difference at the lower end at cost
\(O_\theta(l^{-\infty})\), since \(F\) is Schwartz. Fourier
series on the time circle give
\[
 \sum_{k\in\mathbb Z} e^{ik\tau}F(c-k)
                =\sum_{b\in\mathbb Z}
                   \psi(\tau+2\pi b)e^{ic(\tau+2\pi b)}
                =e^{ic\tau}
\]
near zero. For \(c=0\) all positive-order derivatives in
\(\tau\) vanish there, which treats every polynomial factor
in \(n=l+k\). This proves (EC3).

We will also use a converse of a different kind. A sequence
eventually equal to \(\sum_j p_j(n)u_j^n\) with distinct
\(|u_j|=1\) cannot tend to zero unless all polynomials vanish.
Divide by the largest power of \(n\), then take Cesàro averages
against each \(\bar u_j^n\) to isolate leading coefficients.
This implication requires merely \(o(1)\) at each fixed parameter.

## 2. The equatorial geodesics of the given Zoll metric

Let \(P,N\) be the poles fixed by the whole torus. The element
which rotates all complex coordinates by \(\pi\) fixes exactly
\(P,N\) and acts by minus the identity on their tangent spaces.
It reverses each geodesic from \(P\). A minimizing segment from
\(P\) to \(N\) has length \(\le\pi\), since it lies on a
\(2\pi\)-periodic orbit. Reversal at both poles makes twice its
length a period, so its length is exactly \(\pi\). At time
\(\pi\) every geodesic from \(P\) lies in the fixed set of the
reversing element. By connectedness of the unit direction
sphere all have reached \(N\), and all minimize up to then.
The half-turn symmetry gives the other half of the orbit.

Each coordinate two-sphere \(\Sigma_i\) is totally geodesic,
as a component of a fixed set (the whole sphere when \(m=1\)).
On it the polar form of the metric is
\(ds^2+a(s)^2d\phi_i^2\), \(0<s<\pi\), by the pole description,
Gauss' lemma and the effective primitive rotation.
Any critical point of \(a\) gives a geodesic parallel and hence
\(a=1\) there by the prime period. Since \(a\) vanishes at the
ends and is positive inside, its maximum is one and its critical
set is a single point or a closed interval. A nontrivial interval
would give a flat annulus, with a tangential normal Jacobi field
growing linearly along one of its geodesic parallels, contradicting
identity of the time-\(2\pi\) differential on the unit tangent
bundle. Thus there is just one such parallel, the equator of
\(\Sigma_i\). Its two orientations and their counterparts on
the other axes are the only torus-fixed oriented geodesics:
on a fixed orbit the commuting torus acts by translations in
time. Hence its positions have torus orbit dimension at most one.
Off the two poles this means precisely one nonzero complex
coordinate, so the orbit is a coordinate parallel. A geodesic
through a pole cannot itself be torus fixed since the translation
action would fix a time and be trivial, contradicting the
discreteness of the total fixed locus.

**Linearization at the equators.** Along \(\Sigma_i\), the
normal bundle splits into the oriented two-planes indexed by
\(j\ne i\) on which the \(j\)-th circle rotates. The standard
coordinate vectors in these planes, normalized for \(g\),
form global smooth orthonormal frames by the independent
rotation symmetries. These frames are invariant under the
\(i\)-th rotation. Parallel transport preserves the plane
splitting because it intertwines the fixing rotations. Along
any geodesic in \(\Sigma_i\) the normal Jacobi equation on
each plane is the same scalar equation on its two parallel
components, since the curvature operator is symmetric and
commutes with the corresponding rotations.

The scalar fundamental matrix at \(2\pi\) and the plane holonomy
have tensor product the identity by the time-\(2\pi\) return,
so both are equal scalar signs. In fact both signs are positive.
For a polar meridian the second half is the reversed first
half under the common \(\pi\)-rotation, whose tangent actions
at both endpoints are \(-I\). Thus the second transport
inverts the first. Connectedness of the unit tangent bundle
of \(\Sigma_i\) now fixes the sign. More precisely the integral
of the normal connection form in each global frame just
specified is in \(2\pi\mathbb Z\) on every such geodesic.
As a continuous function of initial state it is constant, and
velocity reversal changes its sign, so it is zero. On the
equator its integrand is constant by rotational invariance.
Those frames are therefore parallel on the equator.

For the scalar normal equation the solution of data \((0,1)\)
has exactly one zero in \(0<t<2\pi\) on a polar meridian.
There is no conjugate point before the opposite pole, every
initial velocity variation vanishes there, and reversal gives
the other half. Zeros are simple, and the endpoints are always
simple zeros. Hence the count is constant on the connected
family of geodesics in \(\Sigma_i\). The same argument applies
to the one transverse direction inside \(\Sigma_i\) using the
oriented parallel normal in that surface. On the equator all
these curvature coefficients are constant by symmetry. Identity
return and the zero count force each one to equal one. Thus on
each oriented equator the entire normal Jacobi system is
\[
                              J''+J=0
\]
in a parallel frame on which the torus acts exactly as on the
ordinary round equator, including the trivial transverse line
inside the two-sphere. This uses the elementary equatorial part
of the argument in [SN](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/sphere_normal.md) and
requires neither the rational Jacobi quotient nor the full
normal-curvature conclusion there.

In the tubular coordinates obtained by exponentiating the
parallel normal frames, identify corresponding equators with
the round ones by their arclength angles. These identifications
intertwine the full torus actions locally. The degree-one kinetic
Hamiltonians \(p=|\xi|_g\) agree through their two-jets along
the tangential unit covectors. In fact the metrics have identical
values and zero first derivatives on the equator in Fermi
coordinates. Only the second position derivatives of the
tangential metric component enter the Hamiltonian two-jet
there. That component at normal displacement \(y\) is
\(1-|y|^2+O(|y|^3)\), by the Jacobi field of the parallel normal
variation of the base orbit and the just computed curvature.

## 3. Proof of Theorem EC

Use the standard scalar periodic-wave reduction, as in
[Zelditch, Lemma 2.1](https://www.numdam.org/item/10.5802/aif.1524.pdf#page=12).
In the normalization of period \(2\pi\) there are a real constant
\(\alpha\) and a self-adjoint elliptic operator \(A\) with
integer spectrum, bounded below and commuting with the torus,
such that
\[
                       B=A+\alpha=\sqrt L+\Psi^{-1}.
                                                                    \tag{EC4}
\]
In brief, the half-wave return has scalar principal symbol
\(e^{-2\pi i\alpha}\) since the homogeneous canonical graph
is the identity, the Maslov factor is constant on the connected
cosphere and scalar subprincipal transport is trivial. After
dividing out the scalar, take the logarithm of the identity
plus an order \(-1\) spectral remainder, choosing the small branch at
high energy and arbitrary consistent branches on the finitely
many remaining eigenspaces. Subtracting the resulting order
\(-1\) spectral correction gives (EC4). In particular \(A\)
may be taken as a function of \(L\). The high \(A=n\) eigenspaces
are the clusters at \(n+\alpha\) up to errors \(O(n^{-1})\),
since the correction times \((1+L)^{1/2}\) is bounded. No value
of the scalar phase is needed in advance.

Use the round operator \(B_0=\sqrt{L_0+s_0^2}\), with exact
grid \(n+s_0\). Write \(\chi_n,\chi_n^0\) for the respective
torus characters indexed by \(n\) for \(A\) and \(B_0-s_0\).
Choose the support of \(\psi\) in Lemma ES sufficiently small
for both scalar propagators to admit a single short-time
parametrix on each of finitely many phase charts. Put
\(\nu=l+\alpha\), \(\hbar=\nu^{-1}\). For each fixed small
\(\theta\) generating a dense cyclic subgroup of \(T\), we have
\[
             \operatorname{Tr} R_\theta F(\nu-B)
              -\operatorname{Tr} R_\theta F(\nu-B_0)
                                      = O_\theta(\nu^{-1}).         \tag{EC5}
\]

Here are the details. Insert \(\beta(\hbar B)\), with \(\beta\)
smoothly supported in a positive annulus and one near one.
By Schwartz decay and the ordinary elliptic counting bound,
the change is \(O(\hbar^\infty)\), also for \(B_0\). Use
[the short-time Hamilton–Jacobi parametrix, Chapter 10](https://math.jhu.edu/~lindblad/633/Zworski_final.pdf).
In a chart the kernel of \(e^{-itB}\beta(\hbar B)\) has phase
\(S(t,x,\xi)-y\cdot\xi\), normalization \((2\pi\hbar)^{-d}\),
and an amplitude whose leading term is the mixed-determinant
half-density factor \(|\det S_{x\xi}|^{1/2}\) times the incoming
symbol cutoffs. In fact \(\hbar B\) has principal symbol
\(|\xi|_g\) and zero subprincipal symbol on half-densities.
The order \(-1\) modification of \(\sqrt L\) starts only at
order \(\hbar^2\) on the fixed annulus. The leading transport
equation is consequently the ordinary half-density transport
by the characteristic flow. Use the same construction for the
round operator.

After the rotated trace and multiplication by \(e^{it/\hbar}\)
the stationary equations in \(2d+1\) variables are return
under the composed time and torus maps and the unit-energy
condition. Indeed the total phase is
\(t+S(t,x,\xi)-(\theta x)\cdot\xi\) in the corresponding
coordinate chart for the action, with the rotation inverted
if the opposite pullback convention is used. Its three
derivatives give the incoming position, outgoing momentum and
energy equations. The only critical manifolds are the oriented
equatorial circles of §2, each at its compensating time:
on the space of oriented geodesics a fixed point of the dense
rotation is torus fixed. Take \(\theta\) small enough that
all these times belong to the portion where \(\psi=1\).

For fixed such \(\theta\) the critical circles are nondegenerate
in the normal directions. On the space of oriented geodesics,
a fixed vector of the differential of \(\theta\) would be fixed
by the torus, and via the exponential map of an invariant metric
would give a tangent to the fixed locus. The fixed points are
isolated. In the linearized return equations the energy condition
restricts to the unit cosphere. Projecting to the geodesic
space kills the time variation, so the only possible state
variation is along the flow. That variation already solves the
return equation, forcing the time variation to vanish. Thus the
kernel is precisely the tangent to the critical circle. This
also gives the phase Hessian kernel, since the mixed generating
chart identifies the stationary equations and their linearizations
with these return equations.

Use matching charts and cutoffs in the equatorial Fermi tubes
of §2. The actions agree there, and the two Hamiltonians have
the same two-jets all along the relevant trajectories. Their
short-time canonical transformations and linearizations agree
therefore on the orbits. This identifies the first and second
derivatives of the generating functions, including time
derivatives by Hamilton–Jacobi. The critical values agree
by the action formula, or because the phases are homogeneous
of degree one in frequency before the addition of \(t\).
The leading amplitudes also agree. Ordinary clean stationary
phase in \(2d\) normal variables thus cancels the leading terms
of the two traces, with remainders \(O_\theta(\hbar)\) after
the prefactor. This proves (EC5) with no motion through a
caustic and no bound required as \(\theta\to0\).

It remains to convert (EC5) to exact equality. Put
\(u_j=e^{i\tau_j}\) for the \(2m\) numbers obtained using
\(\tau_j=\pm\theta_i\), one pair per coordinate. For generic
small \(\theta\) they are distinct. The exact round generating
function is
\[
              \sum_{n\ge0}\chi_n^0(\theta)z^n
                    =\frac{1+z}{\prod_{j=1}^{2m}(1-u_j z)}.        \tag{EC6}
\]
Indeed homogeneous polynomials on \(\mathbb R^{2m+1}\) use the
\(2m\) weights and one zero weight. Passing to harmonics
multiplies their series by \(1-z^2\). At those rotations
\[
   \chi_n^0=\sum_j c_j u_j^n,\qquad
   c_j=(1+u_j^{-1})\prod_{k\ne j}(1-u_k/u_j)^{-1}.
\]
All \(c_j\) are nonzero there. By (EC3) the first trace in
(EC5) equals \(\chi_l+O_\theta(l^{-\infty})\) once \(\theta\)
is sufficiently small. The second trace, by the shifted
version of the same computation with \(c=\alpha-s_0\), equals
\(\sum_j c_j e^{ic\tau_j}u_j^l+O_\theta(l^{-\infty})\).
Thus
\[
                     \chi_l=\sum_j c_j e^{ic\tau_j}u_j^l          \tag{EC7}
\]
exactly for all sufficiently large \(l\), by Lemma ER and
the terminal observation of §1. The starting index is uniform:
it need only exceed the degree bound for the initial polynomial
part in (EC2). The size of the \(O_\theta(\nu^{-1})\) remainder
does not enter. Equality on the dense set of generating
rotations extends by continuity wherever the displayed bases
are distinct in the chosen open neighborhood.

For \(2m\) consecutive sufficiently large values of \(l\), the
matrix \((u_j^l)\) is invertible. Thus the coefficients
\(c_j e^{ic\tau_j}\) are rational functions of the torus
characters \(e^{i\theta_i}\), since every \(\chi_l\) is a
Laurent polynomial. Divide by \(c_j\) for the positive
\(\tau_j=\theta_1\) and fix the other variables at generic
values. A rational function \(r(X)\) equals \(X^c\) on a
short arc, with the local branch. Therefore the rational
identity \(Xr'/r=c\) holds everywhere. Its value at zero
is the integral order of \(r\), proving \(c\in\mathbb Z\).
Equation (EC7) now gives \(\chi_l=\chi_{l+c}^0\) on the
whole torus by Laurent polynomial uniqueness. Relabelling
the centers \(l+\alpha=(l+c)+s_0\) proves the asserted
cluster identification. Extracting the coefficient of weight
\(k\) from (EC6) amounts to taking the coefficient of \(z^l\)
in \((1+z)z^{\|k\|_1}(1-z^2)^{-m}\), giving (EC1).
\(\square\)

**Use for the four-sphere proof.** In [§5 of sphere.md](sphere.md)
the wave identity modulo smoothing (SA11) puts all high
frequencies of \(\sqrt{L+Q^2/4}\) at distance \(O(l^{-\infty})\)
from the lattice \(\mathbb Z+Q/2\). Theorem EC independently
places all high frequencies within \(O(l^{-1})\) of
\(\mathbb Z+3/2\), with exactly the round equivariant
multiplicities. The half-integer grids must be identical,
so \(Q\) is odd. The clusters for the two square roots coincide
at large indices. Hence (SA12) follows and the heat proof in
§7 of that note applies directly. In particular this route
can omit the principal-sign calculation in (SA11) and the
uniform stationary phase argument in (SA16).

## 4. The classical joint law and an area identity

The cluster computation has consequences even when the Laplace
eigenvalues within the clusters are unknown. Let
\[
              \mu_i(x,\xi)=\langle\xi,Z_i(x)\rangle
\]
on the unit cosphere, with the generators of the coordinate
rotations of period \(2\pi\). For normalized Liouville measure,
the joint law of \(\mu\) is exactly
\[
             \frac{(2m-1)!}{2^m(m-1)!}
                    (1-\|\eta\|_1)^{m-1}\,d\eta
                  \qquad(\|\eta\|_1\le1).                        \tag{EC8}
\]
Indeed the commuting rotation generators divided by
\((1+L)^{1/2}\) are order zero and have these principal
symbols up to the harmless common sign from the representation
convention. Apply the [local Weyl law for order-zero
operators](https://cims.nyu.edu/~tosatti/SNAP2017/SNAP%20Lecture%203.pdf#page=4)
to each polynomial in the normalized generators. Its limiting
mean is the normalized Liouville mean of its principal symbol.
By (EC1), within a high cluster the multiplicities divided by
\(l^{m-1}\) converge in the lattice Riemann sum to
\((1-\|\eta\|_1)^{m-1}/(2^{m-1}(m-1)!)\) on the unit
cross-polytope. Here \(\eta=k/l\), and replacing the actual
frequency normalization by \(l\) changes the sampled vectors
uniformly by \(O(1/l)\). The dimension of a round degree
\(l\) space is asymptotic to \(2l^{2m-1}/(2m-1)!\) by (EC6).
This gives (EC8) after normalization, also for \(m=1\) with
constant density. Averaging complete clusters has the same
limit, and polynomials determine the measure on compact
supports. The ordinary Weyl law and (EC6) also give equality
of total volume with the round sphere.

Now take \(m=2\). Let \(\mathcal D\) be the principal orbit
disk with its Riemannian quotient metric and area measure
\(dA\), omitting the walls of area zero. Write
\[
        H_{ij}(x)=g(Z_i,Z_j),\qquad C(x)=H(x)^{-1}
\]
on \(\mathcal D\). The orthogonal connection need not be flat.

**Theorem EA.** For every nonzero \(w\in\mathbb R^2\) the
function
\[
                 r_w(x)=\frac1{\sqrt{w^\mathsf T C(x)w}}
\]
has the uniform distribution on \([0,1/\|w\|_1]\) for normalized
area on \(\mathcal D\), and \(\operatorname{Area}(\mathcal D)=\pi\).
Consequently \(C_{12}\) either vanishes everywhere or takes both
signs on the open disk.

To prove the distribution, at a fixed point project a uniform
vector on the unit three-sphere onto a fixed two-plane. Its two
coordinates are uniform on the unit disk by polar integration.
Passing to momenta by the two orbit fields gives conditional
density
\[
          \frac{\sqrt{\det C}}{\pi}\,
                      1_{\{\eta^\mathsf T C\eta<1\}} .
\]
The integrated base volume element is
\((2\pi)^2\sqrt{\det H}\,dA\), cancelling that determinant.
Since the total volume is \(8\pi^2/3\), (EC8) therefore gives
\[
       \operatorname{Area}\{x:\eta^\mathsf T C(x)\eta<1\}
                         =\pi(1-\|\eta\|_1)_+                    \tag{EC9}
\]
almost everywhere in \(\eta\). For almost every unit direction
the equality holds on almost every positive radial parameter.
Monotonicity and the continuous right side then give all
positive parameters in that direction, and taking the parameter
to zero gives the claimed disk area. Approximate any remaining
direction by these directions. The corresponding \(r_w\)
converge pointwise on the principal disk, so their laws converge
weakly by bounded continuous tests, giving the result for all
directions. For the sign test compare \(w=(1,1)\) and
\(w=(1,-1)\). Their laws agree, so a pointwise ordering with
strict inequality on an open set is impossible. \(\square\)

Since the base metric is positive on the open disk, (EC9)
also gives the pointwise inequalities
\[
 C_{11},C_{22}\ge1,\qquad
 (C_{11}-1)(C_{22}-1)\ \ge\ (1+|C_{12}|)^2 .
\]
Indeed \(w^\mathsf TCw\ge\|w\|_1^2\) for each direction by the
area law and continuity. Taking both signs gives exactly these
quadratic inequalities.

## 5. The diagonal case has global coordinates from the two orbit lengths

Suppose now \(C_{12}=0\). Put \(r_i=\sqrt{H_{ii}}\) on the
principal disk. They are the metric lengths of the two primitive
rotations. The last inequalities give \(r_1^2+r_2^2\le1\).
With
\[
       Q=\{(r_1,r_2):r_1,r_2>0,\ r_1^2+r_2^2<1\}
\]
the joint law of these lengths for **unnormalized** base area
is
\[
                \frac{2\,dr_1\,dr_2}{\sqrt{1-r_1^2-r_2^2}}
                            \quad\text{on }Q .                    \tag{EC10}
\]
In fact (EC9) supplies the whole law of
\(a C_{11}+b C_{22}\) for every \(a,b\ge0\), since the two
coefficients can be chosen as the squares of \(w_i\).
It thus supplies the joint Laplace transform of the two
nonnegative entries. Uniqueness follows already by taking
integer \(a,b\) and using polynomial density on \([0,1]^2\)
for the exponentials of their negatives. Hence the joint law
agrees with that for the round metric, whose base is the
ordinary quarter of the unit two-sphere. Orthogonal projection
of its two hemispherical pieces gives (EC10).

**Theorem EF.** The map \(r=(r_1,r_2)\) has exactly two sheets
above \(Q\), both diffeomorphic to \(Q\), meeting along a single
ordinary fold over the outer circular arc. On the signed
reflected orbit sphere the two signed lengths together with
a signed square root of \(1-r_1^2-r_2^2\) are global smooth
coordinates identifying it equivariantly with the ordinary
unit two-sphere. If the base area element in these coordinates
is \(\rho\) times round area, then
\[
                    \rho(r_1,r_2,h)+\rho(r_1,r_2,-h)=2.           \tag{EC11}
\]
The third coordinate is denoted by \(h\). This determines an
area relation, without determining the full quotient metric
or the angular connection.

**Proof.** Each \(r_i\) extends smoothly with the appropriate
sign across its own mirror. In the signed linear action slice,
\(H_{ii}\) is its squared transverse coordinate times a smooth
positive even factor by smooth rotation invariance and
positivity of the normal metric. It is positive along the
other open wall. The quotient metric on the signed double
is smooth, as also verified in
[the reflected construction](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/rf_orbit.md).
At either pole the signed \(r_i\)'s are independent local
coordinates by the same formula. The poles are the only
points where both lengths vanish.

On any relatively compact subset of \(Q\) the density in
(EC10) is bounded above. A critical point mapping into \(Q\)
would send a ball of radius \(\delta\) and area comparable to
\(\delta^2\) into a rectangle of side lengths \(O(\delta)\)
and \(O(\delta^2)\), by Taylor expansion in directions adapted
to the derivative. This contradicts (EC10). The map over \(Q\)
is a proper local diffeomorphism: the preimage of a compact
subset cannot approach a wall, a pole, or the circular arc.
It is onto by (EC10) and properness. Small positive \(r_1,r_2\)
have exactly two preimages, one near each pole by compactness
and the local coordinate property. Since \(Q\) is simply
connected the covering is the union of two diffeomorphic sheets.

Consider an interior point mapping to the outer arc. Put
\(D=1-r_1^2-r_2^2\) and use the polar angle \(q\) of
\((r_1,r_2)\) measured from its value at that point.
The measure in \((q,D)\) is \(D^{-1/2}dq\,dD\) by (EC10).
Since \(D\ge0\) its differential vanishes at the point.
If \(dq=0\) there as well, a \(\delta\)-ball would map inside
\(|q|=O(\delta^2)\), \(0\le D\le O(\delta^2)\), of measure
\(O(\delta^3)\), impossible. Thus the source has local
coordinates \((q,y)\) centered there. We claim \(D_{yy}>0\).
If it vanished, the positive semidefinite Hessian of \(D\)
would give \(D_{qy}=0\) also. On the rectangle
\(|q|\le a\delta, |y|\le\delta\), for fixed small \(a>0\)
and sufficiently small \(\delta\), Taylor's theorem would
then give \(0\le D\le C a^2\delta^2\), with \(C\) independent
of \(a\). Its image would have measure \(O(a^2\delta^2)\)
against source area at least \(c a\delta^2\). This is
impossible for small \(a\).

Completing the square smoothly with \(q\) as parameter now
writes \(D=d(q)+Y^2\) in local coordinates. If \(d(q)>0\)
at a nearby \(q\), the point \(Y=0\) would be critical over
the interior \(Q\). Therefore \(d=0\) and this is an
ordinary fold. Every point on the open outer arc is in the
image by compactness. There is only one preimage since two
such folds would give at least four preimages on the inside.
Each fold joins the two different sheets, since each sheet
is injective over \(Q\).

At a boundary point on a mirror mapping to an endpoint of
the outer arc, the other primitive length is \(a(s)\) of
§2. It equals one at exactly one point and there
\(a''=-1\) by the intrinsic equatorial Jacobi calculation.
Hence the second derivative of \(D\) along the mirror is
two. The angular coordinate in the target is regular across
the mirror after using signed lengths. The same completion
of the square works there and the conclusion \(d=0\) follows
by continuity and reflection. Elsewhere on each open mirror
the noncollapsed length has nonzero derivative by §2. These
calculations cover the endpoints and all the walls.

Assign opposite signs of \(\sqrt D\) to the two sheets and
extend across the fold, where it is locally \(\pm Y\).
Reflect the first two coordinates with the mirror signs.
The preceding local descriptions give a smooth local
diffeomorphism everywhere into the ordinary sphere. It is
a covering by compactness and a diffeomorphism by simple
connectivity. The two-sheet pushforward in (EC10) gives (EC11)
first off the equator and mirrors and then by continuity.
\(\square\)

## 6. Vertical geodesics and the extremal curves without diagonality

Even with a nonzero mixed entry there is a sharp restriction
on geodesics which are orbits of torus one-parameter subgroups.
In any of the dimensions of Theorem EC, such a unit geodesic
with integral angular generator \(k\) has momentum in a single
face of the cross-polytope \(\|\eta\|_1\le1\), with
\[
             \eta_i\ne0\quad\Longrightarrow\quad
                         k_i=\operatorname{sign}\eta_i .           \tag{EC12}
\]
The statement uses the velocity convention
\(\dot\gamma=\sum_i k_i Z_i\). On a principal orbit integrality
is automatic from the common period and trivial stabilizer.

Indeed the geodesic space is the smooth quotient of the unit
cosphere by the free circle flow. Its symplectic form is the
descent of the exterior derivative of the canonical contact
form, whose kernel on the cosphere is precisely the flow line.
The torus momentum \(\mu\) of §4 descends, and its components
are Hamiltonians up to a common choice of sign by invariance
of the contact form and Cartan's formula. Consider the
connected component \(C_k\) of the fixed set of the circle
generated by \(k\) in the geodesic space containing the
given geodesic. It is a compact symplectic submanifold:
linearize with an invariant metric and use a compatible
invariant almost complex structure to see that the fixed
tangent spaces are symplectic. Such a structure follows by
polar decomposition of the symplectic form against an averaged
metric. The torus preserves this component. The function
\(k\cdot\mu\) is constant there and equals one by unit speed.

For any linear generator dense in the torus, the maximum of
its momentum on \(C_k\) occurs at a torus fixed point. At the
maximum its Hamiltonian vector field is zero by nondegeneracy
on \(C_k\), hence the dense subgroup and its closure fix that
point. Approximation of arbitrary generators by dense ones
and separation show that \(\mu(C_k)\) is contained in the
convex hull of the torus-fixed momenta in \(C_k\). By §2 these
are among \(\pm e_i\), and each satisfies \(k\cdot\mu=1\).
All belong to the same closed face, which proves (EC12).

For \(m=2\), fix \(w_1w_2\ne0\). Then \(r_w\) of Theorem EA
has a unique critical point in \(\mathcal D\), a nondegenerate
maximum of value \(1/\|w\|_1\). In fact it extends continuously
by zero to the walls: the norm of a unit covector with momentum
\(r_w w\) gives \(r_w |w_i|\le |Z_i|\) for each \(i\).
At a critical point the pure orbit velocity with momenta
\(\eta=r_w w\) is a geodesic with angular generator \(k=C\eta\).
To see this, \(\eta^\mathsf T(dC)\eta=-k^\mathsf T(dH)k=0\)
there. Hence the Killing field generated by \(k\) has stationary
squared norm at that orbit, and its orbit is geodesic by the
Killing equation. The generator is integral, so (EC12) gives
\(k_i=\operatorname{sign}w_i\) and \(r_w=1/\|w\|_1\).
No lower critical values are possible.

At such a maximum the area in a height interval of width
\(\epsilon\) is exactly \(\pi\|w\|_1\epsilon\) by (EC9).
A degenerate Hessian contradicts this estimate. In coordinates
with one null direction, the height deficit is bounded by
\(C y_1^2+o(|y|^2)\). On a rectangle of half-widths
\(a\delta,\delta\) it is at most \(C' a^2\delta^2\) for fixed
small \(a>0\) and sufficiently small \(\delta\), while the area
is at least \(c a\delta^2\). This proves nondegeneracy. The
maxima are therefore finite by compactness away from the walls.
All positive submaximal superlevel sets have the same number
of components by gradient flow on compact regular bands.
Two different maxima would be joined in one such set by any
path in the open disk joining them, taking the level below its
positive minimum. At levels sufficiently close to the maximum
the components are separate disks, a contradiction.

Thus the maximizing points depend smoothly on the direction
of \(w\) by the implicit function theorem. For each choice of
relative sign these points form a regular embedded open arc
parametrized by \(|w_1|/(|w_1|+|w_2|)\). Distinct parameters
give distinct points and the derivative is nonzero, since
\(\eta=H(x)k\) on the arc recovers the normalized parameter
smoothly from its position. The two arcs are not asserted
to coincide when the mixed entry is nonzero.
