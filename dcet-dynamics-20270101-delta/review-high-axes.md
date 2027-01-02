# Several normal planes and a single measured eigenspace on an even sphere

The simultaneous variation in [HS §4](higher-sphere.md) works also
when no measured letter restricts nontrivially to the chosen fixed
two-sphere. The two-pole arithmetic in §7 uses generic meridian
orders only. The new conclusion in Section 5 below is that the
complete-band requirement can be lowered to **one full positive
eigenspace, of any degree**, with the earlier structural inputs
retained. Sections 6–7 give the stronger ending. For example,
one eigenfunction with nonzero components at all the pure
extremal weights suffices. This requires no torus stability of
the original measured space. The proof distinguishes the
original spectral algebra from the additional translated
functions used to test directions.

## 1. Which inputs the reduction uses

Use \(d=2m\ge4\) and the standard coordinate torus, with a
real-analytic invariant metric and periodic reflected flow.
The original metric is \(g\), the corrected one \(g_*\).
The following are the inputs relevant to the verification.

* The finite measured space, or the algebra used in its place,
  is torus-stable and closed under complex conjugation. Products
  and the metric gradient pairing preserve the expression algebra.
  Its differentials have full rank on a nonempty open set. A
  finite-dimensional torus-stable starting list has a finite
  weight decomposition, and each individual expression then has
  one by the product rule and equivariance of the pairing. These
  weights span \(\mathbb R^m\), since otherwise a nonzero
  infinitesimal rotation would annihilate the entire algebra on
  the principal set.
* The original expression signals on all geodesics have a uniform
  finite term bound for each expression. The analytic recurrence
  and linear first power sum used in
  [SP §§2–5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/sphere_periodic.md) apply before any
  change of Hamiltonian. The constant correction and the exact
  periodicity in HS1 require no spectral equalities for \(g_*\).
* [SI](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/sphere_inertia.md) uses analytic expressions
  of finite **original** Laplace support, full rank and the
  original-volume operator. [GI](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/geo_inertia.md)
  uses these data and holomorphic continuations of the original
  geodesic signals and their derivatives. The charged signals of
  \(g\) are recovered from those of \(g_*\) by the constant
  momentum shift along each individual trajectory.
* For the spectral conclusion one needs the reached energy spaces
  to be spanned by differential words of finite spectral support,
  and their closed sum to be the full finite-group invariant
  space on the original sphere. These are the inputs from
  [SR §§3–5](sumrank.md) and
  [AQ](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/lead_analytic.md). Keep them explicit when
  changing the readout. The regular quotient group fixes every
  expression. It is normalized by the torus since the expression
  algebra is torus-stable, and centralized by connectedness.

The projected zero-momentum return and the proof in SP are
unchanged by the number of independent angular momenta. In the
determinant calculation the vanishing order in \(\eta\) is the
generic order over an open patch. Thus the coefficients of all
lower orders vanish **identically** in the reduced initial data,
which justifies differentiating the remainder as the reduced
point changes. A torus-centralizing isometry flow has infinitesimal
generator in the given torus: at either isolated fixed point the
orthogonal centralizer of the standard representation is the
product of the rotations themselves. Value and differential at
that point determine the isometry. This replaces the auxiliary
finite-isometry assumption in SP. Positivity of the corrected
cometric uses the nonzero frequency-square sum of a nonconstant
torus invariant, for example the squared modulus of a nonzero
charged expression. The kernel exclusion in SP §5 applies because
the remaining positive rank is at least \(m\ge2\), and the
corrected cometric is nonsingular at each fixed point.

For the common prime length the scope of
[Radeschi–Wilking, Theorem A, p. 913](https://www.uni-muenster.de/imperia/md/content/theoretische_mathematik/diffgeo/rmwb2017.pdf#page=3)
is a Besse metric on a topological sphere of dimension at least
four. Here it applies to the corrected positive metric. At length
\(2\pi\) the half-turn on the tangent space at a pole reverses
all its meridians. A first arrival at either pole at time
\(0<t<\pi\) would give a period \(2t\) by reflection, so a
minimizing meridian to the other pole has length exactly \(\pi\).
Connectedness of the unit direction sphere makes that same
endpoint common to every meridian. This argument gives the
regular open polar cylinder without linearizing the transfer
between the two direction spheres.

## 2. Meridian functions and the rational fields

Write \(Y=e^{is}\), \(z=\cos s\), and take the unit meridian
direction \(v\) at the first pole. The Vandermonde inversion in
HS §2 uses a fixed finite list of integers for each expression.
Its input jets at the pole are polynomial in \(v\). Under
\(s\mapsto-s\) a weight \(w\) acquires
\((-1)^{\sum w_i}\). The angular cometric in direction variables
is even in \(s\) since the simultaneous half-turn is a torus
action preserving it. Inverting a full-rank expression chart
therefore gives rationality in \(z,v\). At zero angular momentum
the corrected unit flow has zero linear radial variation under
an angular momentum variation, and the angular variation
satisfies \(\dot\theta=G_*e\). Differentiating the finite
frequency signals and inverting their angular differentials
gives a rational primitive in \(Y\). Thus \(G_*\) has zero
Laurent constant at \(Y=0\).

For HS2 an embedding fixing \(Y\) preserves the radial differential
and the gradient Gram matrix of an independent expression tuple.
The mixed radial–direction entries of the polar cometric are
zero. Consequently the new direction is independent of \(s\)
and its germ is an isometry of the complex unit quadric by the
leading pole limit. Its value and differential at a single
generic direction extend to a complex orthogonal matrix. The
finite set of embeddings is therefore a group of matrices.
Conjugation preserves the group: use real meridian times, with
complex conjugation of the coefficient field also sending
\(Y\) to \(Y^{-1}\), and use conjugate expressions. Inversion
in the orthogonal group gives transpose, so \(B^*B\) belongs
to the group for every \(B\). Positive Hermitian finite order
forces \(B^*B=I\), proving reality. On the regular quotient
locus the resulting real isometry germ is one member of the
finite quotient group, hence the same one by continuation. It
fixes the first pole, and its differential centralizes the
coordinate rotations. In particular all \(|v_i|^2\) are fixed.

I find no gap in HS3 under its stated two **extra** hypotheses.
In the fast system the scaling gives
\(v'=\mathcal G_\epsilon\lambda\) and
\(\lambda'=-\partial_v(\lambda^\top\mathcal G_\epsilon\lambda)/2\).
The radial terms carry \(\epsilon^{q/2}\), and the scaled
annihilator has leading differential operator an ordinary
derivative power. The leading coefficient of the one-variable
height function after normalization is constant in the scaled
time; lifting its root coefficient by coefficient is therefore
legitimate. The no-extra-involution condition then gives real
unit lifts away from the exceptional parameters, bounding the
leading polynomials. A transcendence basis for the residue field
does have \(d-1\) members: independence of residues over the
restricted field implies independence of lifts over the entire
configuration field by dividing any relation by a coefficient
of minimal order. These arguments do not by themselves remove
the two extra hypotheses. For that part of the unconditional
statement I use the separate result in HS §§5–6.

## 3. The multiaxis passage

Fix a surviving plane \(i\) and write \(\Sigma_i\) for the
two-sphere fixed by all the other circles. It is totally
geodesic for both metrics. For \(g_*\) the rationality of its
profile squared and the common prime length give the round
unit metric by the Abel inversion and rational involution in
[SPA §6](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/sphere_periodic.md). The restriction of
any rational tensor coefficient to the axis can be obtained
by expanding along a generic transverse line on a regular real
collar. Smoothness puts the numerator order at least as high as
the denominator order. The resulting rational limit then
continues the coefficient in the meridian variable. Applying
this also to derivatives, or interpolating the homogeneous
parts in the direction of that line, gives the required finite
transverse jets.

For each normal plane \(j\ne i\), the independent fixing
rotations preserve the splitting under parallel transport.
They force the mixed curvature endomorphism on that plane to
be a scalar. Its quadratic dependence on the tangent velocity
is precisely
\[
           U_j(z)+l^2V_j(z)+l\dot z\,W_j(z)
\]
from [SN §2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/sphere_normal.md). For rationality
one traces over the **particular plane** using its inverse metric.
The Ricci contraction over all normal directions would only
give the sum. In the invariant tensor decomposition involving
\(l\) and \(dz\), no choice of square root of \(1-z^2\) is
needed. Endpoint regularity follows from the smooth rotational
quadratic tensor in the round axial tangent chart. The
fundamental matrix and holonomy around any unit circle in
\(\Sigma_i\) have tensor product the identity by differentiating
the return. Each is a scalar sign. The sign is positive on the
pole meridian by the two half-turns and hence positive on the
connected unit tangent bundle. The scalar solution from initial
data \((0,1)\) has exactly one interior zero on that meridian
and therefore on every such circle, proving the equatorial
normal curvature normalization.

### 3.1. Simultaneous variations

Let \(f\) be a weight expression charged in plane \(j\). In a
normal exponential chart with complex coordinates \(n_a\),
\(a\ne i\), take the least order \(k\) for which some transverse
Taylor coefficient is nonzero somewhere on \(\Sigma_i\).
It is finite by real analyticity and \(k\ge1\) by the charge.
Every lower homogeneous part vanishes identically along the
sphere. All degree-\(k\) monomials obey
\[
          p_a-q_a=w_a,\qquad k_a=p_a+q_a .
\]
For a chosen nonzero coefficient the tuple of integers \(k_a\)
therefore identifies the monomial uniquely. In particular
\(k_j\ge1\), even if the entire restriction to the fixed
four-sphere of the two planes \(i,j\) vanishes.

At a point of nonvanishing of that coefficient take a unit
geodesic tangent to \(\Sigma_i\). For each \(a\) independently,
choose a unit normal \(e_a\) and prescribe initial Jacobi data
\((A_a e_a,B_a e_a)\). These are arbitrary position and
covariant-velocity variations in the unit shell because of
orthogonality to the geodesic. At first order the directions
are independent, and the normal components are
\((A_a y_{1a}+B_a y_{2a})e_a(t)\) in parallel frames, with
the standard fundamental pair. Since every lower transverse
jet is zero, neither higher initial-data corrections nor changes
of normal frames away from the unperturbed circle contribute
at total degree \(k\). Taking multidegree \((k_a)\) in those
parameter pairs gives
\[
               h(t)\prod_{a\ne i}
                      (A_a y_{1a}(t)+B_a y_{2a}(t))^{k_a},
                \qquad h(0)\ne0 .
\]
The two coefficients of \(\prod A_a^{k_a}\) and of
\(B_j A_j^{k_j-1}\prod_{a\ne i,j}A_a^{k_a}\) are Laurent
polynomials in the great-circle time exponential by the
corrected integer-frequency bound. The second divided by the
first is \(k_j y_{2j}/y_{1j}\) as meromorphic germs. The
denominator is nonzero at zero. This gives the uniform degree
bound for an open interval of inclinations required in SN §3.
It is important to use a **single total-order coefficient**
before taking this ratio.

### 3.2. Recovering the normal two-jet

The collision and inclination limits of SN §§3–5 are scalar and
therefore apply separately in each normal plane. The parity
input deserves care. In the original imaginary meridian angular
cometric the normal two-plane block is \(-1/y_j(it)^2\) times
the identity, since the constant correction has no normal
entry on the axis. The crossing argument of
[GI §§3–6](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/geo_inertia.md) uses \(d-1\) normal
Jacobi rows, the same projective graph representation and the
noncharacteristic parity lemma [SI](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/sphere_inertia.md)
in dimension \(d\). At a first sign-changing crossing the normal
graph has conormal square \(1+G(d\tau,d\tau)\ge1\), independent
of its dimension. Approximation from regular starting data in
the full cotangent family, followed by the transverse rational
restriction above, gives a nonnegative original imaginary block.
If the normal projective quotient has local degree \(b\),
the order of the inverse squared Jacobi length is \(b-1\) or
\(-b-1\). Either would change the real sign for even \(b\).
The opposite pole treats real poles \(z<-1\) in its own frame.
This is the only parity input in the scalar residue calculation.
It is essential to use the original spectral identities here.

We obtain \(y_j(t)=\sin t\) in every plane for initial data
\((0,1)\). The normalized frame \(n_j=\sin s\,v_j\) on the
axis is orthonormal and meridian-parallel. At the other pole,
equivariance makes the derivative of the direction transfer
on this plane a complex scalar independent of \(\phi\).
Comparison of the just computed normal lengths at the two
ends makes it unitary. Thus the two polar frames differ by a
constant rotation on the overlap. This supplies a smooth
meridian-parallel frame on the two-sphere without any claim
about the whole direction map.

For the connection write \(B_j(z)d\phi\) in this frame.
The multidegree coefficient of the charged letter in these
coordinates has the form
\[
       e^{iw_i\phi}(\sin s)^{e-k}P(z),\qquad
         e\equiv\sum_a w_a\bmod2,\quad e=0\text{ or }1.
\]
It is rational on the round axial sphere since
\(e-k\equiv w_i\bmod2\). At the now known normal curvature
the all-position variation has scalar factors \((\cos t)^k\).
Dividing them and the displayed coefficient out leaves a rational
parallel phase in \(e^{it}\). Its logarithmic derivative is
\(-il\sum_{j\ne i}w_jB_j(z)/(1-z^2)\). As in SN §6, a finite
pole away from \(z=\pm1\) would give a varying nonzero
integer residue. The endpoints are regular by smoothness of
the frame, and the limiting integer at infinity forces the
remaining constant to vanish. The projections of the available
weights onto the other \(m-1\) coordinates span, so every
\(B_j=0\).

### 3.3. Higher jets and the original determinant

At quadratic order the independent normal rotations preclude
mixed terms between distinct planes. For each plane, the skew
term is zero by the connection argument, and the symmetric
coefficient \(b(s)l\,v\cdot\nu\) obeys
\((b/D)'=0\), \(D=\csc^2s\), by varying the radial-velocity
sign in the normal Jacobi equation. The limit \(s^2G_*\) at
the first pole makes this constant zero as in
[ST §7](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/sphere_normal.md).

For the higher jets of the trajectory in a transverse
perturbation parameter, the finite field extension in HS §2
suffices for algebraicity over \(\mathbb C(e^{it})\) at
each order. The coefficients of the annihilating polynomial
are series in the perturbation parameter with Laurent-polynomial
coefficients in the time exponential. A generic perturbation
makes at least one of them nonzero. Successive division by the
least power, specialization and subtraction of the known
algebraic coefficient identifies each next coefficient over
a finite extension. Differentiating the resulting algebraic
jets and using metric inversion gives the same for momenta.

Now suppose the first polar pole in the angular Hamiltonian
occurs in the homogeneous degree \(k\ge4\) part, with leading
coefficient \(P(l,w)\) of order \(r\) in \(z-a\), \(a\ne0,\pm1\).
Here \(w\) consists of all \(4(m-1)\) normal phase variables.
The full linearized normal fundamental matrix is block diagonal.
In the degree \(k-1\) normal variation only the derivative of this
Hamiltonian term can produce a singular forcing. The lower jets
solve regular linear equations at the crossing; any freely
chosen tangential higher-order initial data leave this order
unchanged. Absence of logarithms gives the vector residue (SN5).
At the grazing substitution \(z-a=p^2H\) and \(l^2=1-a^2-p^2\),
its product with \(p^{2r-1}\) tends to
\[
    [H^{r-1}](1-2aH)^{-1/2}\,J\nabla_w P(l_0,w),
                    \qquad l_0^2=1-a^2 .
\]
This uses only that the normalized full matrix is \(I+O(p)\)
on a small fixed \(H\)-disk and that the elapsed time is
\(O(p)\). The scalar is nonzero. Vanishing for every \(w\)
forces \(P=0\) by positive homogeneity and by the fact that a
term of degree \(j\) in normal momenta carries \(l^{2-j}\).
Thus all the transverse Taylor coefficients are regular.
Weierstrass division gives joint extension as in ST.

On the axis the original angular determinant relative to the
round one is \(1+A_{ii}\sin^2s\). For \(A_{ii}\ne0\) positivity
gives \(A_{ii}>-1\), and its finite complex zero is simple,
away from the meridian endpoints. The transverse derivatives
of this determinant vanish there by the fixing circles, and
the azimuthal derivative vanishes by invariance. Its conormal
is radial and nonisotropic. The full-rank expression tuple is
holomorphic there by the Laurent formula on the regular polar
chart. SI forbids this zero. After \(G_*\to0\) the imaginary
sign at a principal direction therefore gives \(-A\succeq0\)
with zero diagonal, hence \(A=0\). This is the last point
where the absence of corrected growth at meridian infinity
enters the axial argument.

## 4. Spectral arithmetic

After correction is removed, \(G\) tends to zero at both ends
of the rational \(z\)-line. The congruence of imaginary angular
blocks uses the derivative of the actual transfer of directions,
real and invertible at each real direction and independent of
\(s\). Its being orthogonal is unnecessary. Thus \(-G\) is
nonnegative as \(z\to+\infty\) and \(z\to-\infty\) in one
ordinary real frame. The coefficient of \(1/z\) vanishes
by testing its quadratic form on fixed vectors with the two
signs. The determinant has a definite sign for both sufficiently
large positive and negative \(z\), off its discrete exceptional
values. It is nonzero as a rational function by ordinary
positivity. Its generic decay order is therefore even and at
least \(2(d-1)\).

In an ordinary direction chart with \(Y=e^{is}\), this gives
\(G=O(Y^2)\) and
\(\det G=Y^{2Q}c(v)(1+O(Y))\), \(c(v)\ne0,\ Q\ge d-1\) integral.
Every reached eigenfunction is rational in \(Y,v\), since the
original Laplacian has rational coefficients in these variables
and finite spectral supports allow interpolation of projections
in the differential words. The angular derivatives do not lower
the order in \(Y\) at a generic direction, and the angular terms
of the Laplacian contribute at least two orders higher.
For the leading term \(Y^{-k}b(v)\) its radial terms give
\[
  \left[-\partial_s^2+
       \tfrac12(\partial_s\log\det G)\partial_s\right]
        (Y^{-k}b)
     =k(k+Q)Y^{-k}b+O(Y^{1-k}).
\]
Indeed \(\partial_s=iY\partial_Y\) and the logarithmic
derivative is \(2iQ+O(Y)\). This proves
\(\lambda=k(k+Q)\). The integer \(k\) for a general rational
function need not be assumed nonnegative. Both roots give
\(\exp(-2\pi i|k+Q/2|)=(-1)^Q\). This proves the wave identity
on the invariant space of the entire quotient group. Applying
[WE](wave-extension.md) is a separate spectral input. Its
conclusion \(Q=d-1\) and the full joint torus spectrum are
what is used below.

## 5. Replacing the complete measured band by one eigenspace

**Theorem HA.** Retain the hypotheses in Section 1, including
the finite-support and quotient inputs, and the reflected
periodicity. Instead of a complete finite band suppose the
expression algebra contains any one full nonconstant eigenspace
of \(L\). Then \(g\) is round up to the usual scale and
equivariant diffeomorphism.

More precisely, after using WE let
\(\lambda_\ell=\ell(\ell+d-1)\). For any \(\ell\ge2\) it
suffices that at this one eigenvalue the expression algebra
contains nonzero eigenfunctions of the weights
\[
       \ell e_i,\qquad
       (\ell-1)e_i,\qquad
       (\ell-1)e_i+e_j,\quad(\ell-1)e_i-e_j
                   \quad(i\ne j).
                   \tag{HA1}
\]
Here \(e_i\) are the standard coordinate characters. The
round spectrum contains all of them by the homogeneous harmonic
polynomials
\(u_i^\ell,\ z u_i^{\ell-1},\
u_i^{\ell-1}u_j,\ u_i^{\ell-1}\bar u_j\)
in the ordinary sphere coordinates. Thus WE guarantees their
presence in the eigenspace, and the one-full-eigenspace assumption
makes them available as expressions. For \(\ell=1\) the original
first-mode proof applies. The proof for \(\ell\ge2\) follows.

### 5.1. Determining the extremal profiles and the transfer

On the ordinary open cylinder put
\[
              z=\cos s,\qquad u_i=\sin s\,v_i,\qquad
              R=\sum_i |u_i|^2=1-z^2 .
\]
No initial interpretation of these as smooth global coordinates
at the second pole is used. By Section 4 and the finite
trigonometric signals, a real eigenexpression at
\(\lambda_\ell\) has meridian degree at most \(\ell\) at every
direction. For a complex eigenexpression apply this to both
real components. At either pole a weight \(w\) has vanishing
order at least \(|w|_1\), by the rotation weights of Taylor
monomials in tangent coordinates.

For \(|w|_1=\ell\), multiplication of the meridian signal by
\(Y^\ell\) therefore gives a polynomial of degree at most
\(2\ell\) divisible by \((Y-1)^\ell(Y+1)^\ell\).
The signal is a multiple of \(\sin^\ell s\) at each \(v\).
The initial Taylor coefficient at the first pole is a homogeneous
degree-\(\ell\) polynomial of weight \(w\), a scalar multiple of
the unique monomial
\(\prod_i v_i^{(w_i)_+}\bar v_i^{(-w_i)_+}\).
The scalar is nonzero for a nonzero eigenfunction, since these
meridians cover the sphere. Consequently all the extremal
functions in (HA1) are exactly the displayed ordinary monomials
up to nonzero constants.

Write \(v'=\Theta(v)\) for the outgoing direction at the second
pole toward the same meridian. Apply the Taylor argument at
that pole to the pure weights \(\ell e_i\). The two leading
coefficients give
\[
                    \Theta_i(v)^\ell = c_i v_i^\ell
                       \qquad(c_i\ne0).
\]
On the connected set \(v_i\ne0\) the ratio is constant, and
the identity extends by continuity. Each constant has modulus
one by testing at the coordinate axes. Thus \(\Theta\) is a
diagonal unitary transformation. In particular the ordinary
polar identification used here really does extend smoothly
across both poles.

For weight \((\ell-1)e_i\), the same Laurent divisibility
leaves a factor of degree at most one after removing
\(\sin^{\ell-1}s\). That factor is even in \(s\) by the
simultaneous half-turn. It is therefore affine in \(z\).
The endpoint values of this affine factor are constant
multiples of \(v_i^{\ell-1}\) by the two Taylor expansions and
the linear transfer just proved. The affine factor has a
nonzero \(z\)-coefficient by the arithmetic in Section 4:
otherwise its degree would be at most \(\ell-1\). Rescaling
the eigenfunction gives
\[
                      u_i^{\ell-1}(z+c_i')
                      \tag{HA2}
\]
for a possibly complex constant \(c_i'\).

### 5.2. Comparing the cometrics

Let \(\Gamma\) denote the complex bilinear gradient pairing,
with \(\Gamma_0\) its unit-round counterpart, and write
\(\mathcal B=\Gamma-\Gamma_0\), \(\mathcal D=L-L_0\).
All computations below are on the principal cylinder, with
identities extended by continuity where indicated. Use
\[
       b_i=\mathcal B(u_i,u_i)/u_i^2,\quad
       a_i=\mathcal D u_i/u_i,\quad h=\mathcal D z .
\]
The radial cometrics and mixed radial entries agree, so
\(\mathcal B(z,\cdot)=\mathcal B(R,\cdot)=0\).
Since \(L(fg)=fLg+gLf-2\Gamma(f,g)\), comparing the eigenvalue
equations of \(u_i^\ell\) and the two mixed monomials with the
round ones gives
\[
\begin{split}
       a_i&=(\ell-1)b_i,\\
       2\mathcal B(u_i,u_j)/(u_i u_j)&=b_i+b_j,\qquad i\ne j,\\
       2\mathcal B(u_i,\bar u_j)/(u_i\bar u_j)&=b_i+\bar b_j,
                      \qquad i\ne j .
\end{split}
\tag{HA3}
\]
For example the mixed equation for \(u_i^{\ell-1}u_j\) has
the coefficient
\((\ell-1)a_i+a_j-(\ell-1)(\ell-2)b_i\) before subtracting
the mixed pairing. This yields exactly the factor two in (HA3).

Apply the same identity to (HA2). The term in \(z u_i^{\ell-1}\)
is already a round eigenfunction, whereas \(u_i^{\ell-1}\)
has the lower round eigenvalue. Hence
\[
       h+(\ell-1)b_i(z+c_i')
               -(\lambda_\ell-\lambda_{\ell-1})c_i'=0.
               \tag{HA4}
\]
On the open \(i\)-th axis \(u_i\ne0\), and \(b_i=h=0\).
Indeed the full angular cometric there equals the round one by
Section 3 after removing the correction, and the radial
logarithmic volume derivative agrees there as well because
the whole axial curve has this equality. Thus (HA4) forces
\(c_i'=0\). Away from \(z=0\) the \(b_i\)'s have a common
real value \(b\) and \(h=-(\ell-1)zb\).

Set \(t_i=|u_i|^2\). Expanding \(\mathcal B(u_i,R)=0\)
using (HA3) gives
\(\mathcal B(u_i,\bar u_i)=b t_i-2bR\).
Consequently the two calculations of \(\mathcal D R\) are
\[
 \begin{aligned}
       \mathcal D(1-z^2)&=-2z h=2(\ell-1)z^2 b,\\
       \mathcal D\sum_i |u_i|^2
          &=2(\ell-1)bR-2\sum_i(b t_i-2bR)
            =2(\ell+d-2)bR .
 \end{aligned}
\]
Since \((\ell-1)z^2-(\ell+d-2)(1-z^2)\) is not the zero
polynomial, \(b=0\) everywhere on this open set by continuity.
All pairings of \(z,u_i,\bar u_i\) now agree with the round
ones. Their differentials span, so the metric is round and
the identification is equivariant. This proves HA.

## 6. Stronger ending using only extremal torus weights

In fact neither the lower weights in (HA1) nor a full eigenspace
are needed. There is a proof directly by gradient pairings at
the two meridian ends. It needs the absence of angular growth
in HS but uses neither the spectral theorem WE nor any first
eigenfunction once the following observable condition is given.

**Theorem HB.** Retain the reduction through \(A=0\) and the
meridian estimates in Section 4. Suppose that for every
coordinate \(i\) the expression algebra contains a nonzero
weight \(k_i e_i\) function with meridian trigonometric degree
at most \(k_i\), for some integer \(k_i\ge1\). Then \(g\)
is round. The \(k_i\)'s can differ.

One sufficient version stated in eigenvalues is the presence
of nonzero eigenexpressions of these weights with eigenvalues
at most \(k_i(k_i+d-1)\) in the prime length normalization.
Indeed if their meridian degree is \(N_i\), endpoint vanishing
orders give \(N_i\ge k_i\), and Section 4 gives
\[
     k_i(k_i+d-1)\ge N_i(N_i+Q)\ge k_i(k_i+d-1).
\]
Here a complex expression and its conjugate are tested together,
so its largest positive Fourier index is also controlled. This
forces \(N_i=k_i\) and \(Q=d-1\). WE supplies these conditions
for one full positive eigenspace whenever used in Theorem HA.

**Proof.** By Section 5.1 the functions are nonzero multiples
of \(u_i^{k_i}\) and the endpoint transfer is diagonal unitary.
Let \(u_\alpha\) denote either \(u_i\) or \(\bar u_i\), with
corresponding exponent \(k_\alpha=k_i\). At a fixed generic
real direction consider
\[
    C_{\alpha\beta}=
       \frac{\Gamma_g(u_\alpha^{k_\alpha},u_\beta^{k_\beta})}
            {k_\alpha k_\beta\,u_\alpha^{k_\alpha}u_\beta^{k_\beta}}
        -
       \frac{\Gamma_0(u_\alpha,u_\beta)}{u_\alpha u_\beta}.
       \tag{HB1}
\]
This is rational in \(Y\) with possible finite nonzero poles
only at \(Y=\pm1\). Indeed the numerator in the first fraction
belongs to the expression algebra, hence is a Laurent polynomial
on the meridian after correction is removed. Each denominator
is a constant times a power of \(\sin s\). The round term has
the same pole restriction.

On the ordinary cylinder the chain rule and equality of the
radial blocks give
\[
             C_{\alpha\beta}
           =(G-G_0)(d_v\log v_\alpha,d_v\log v_\beta),
       \qquad  G_0=\csc^2s\, g_{S^{d-1}}^{-1} .
       \tag{HB2}
\]
Only logarithmic differentials are used, with no global choice
of logarithm. At the first pole the difference \(G-G_0\)
is \(O(1)\) by ordinary normal coordinates, in which the metric
is Euclidean up to \(O(s^2)\). At the second pole the same
statement holds in its own direction chart; the diagonal unitary
transfer makes the leading round terms identical in the first
chart. Thus the possible poles at \(Y=\pm1\) of (HB1) are
removable. At \(Y=0\) it is \(O(Y^2)\) by (HB2) and the
meridian estimate in Section 4. At \(Y=\infty\) it is
\(O(Y^{-2})\) by inversion symmetry. A rational function
regular on the projective line and vanishing at zero is zero.
The listed angular differentials span at every generic direction,
so \(G=G_0\) there and then everywhere by continuity. This
proves HB.

**Several mixed weights suffice.** Instead of the pure weights
one may take any finite list \(w\ne0\) of integer weights for
which both the rows \(w\) and the rows
\((|w_1|,\ldots,|w_m|)\) span \(\mathbb R^m\). Require a
nonzero expression of degree at most \(\|w\|_1\) for each
weight, or the corresponding eigenvalue upper bound. By the
same endpoint argument it is the unique weight monomial in
\(u_i,\bar u_i\), up to a scalar. Comparing the two pole
jets gives constant monomial ratios in the two directions.
Taking logarithms of absolute values forces each
\(|\Theta_i(v)|/|v_i|\) constant on the principal direction
set. All constants are one by the unit-sphere relation.
The phase ratios then lie in a single coset of the finite
kernel of the weight characters, so connectedness makes them
constant too. The transfer is diagonal unitary as before.
Apply (HB1) to the monomials, dividing pairings by the two
monomials and subtracting the corresponding round logarithmic
pairing. The angular differentials are sums with coefficients
\(|w_i|\) on \(d\log|v_i|\) and \(i w_i\) on \(d\arg v_i\).
Together with conjugates they span by the two rank hypotheses.
The same argument proves roundness.

For example if \(m\ge3\), weights \(e_i+e_j\) for all \(i<j\)
already work in degree two. Their rows span, as is seen by
subtracting two rows sharing a coordinate and then using any
row sum. This family has no pure weights. No assumption that
the corresponding algebra separates the two poles is needed.

**One further reduction.** In the mixed-weight version the
absolute rows need only have rank \(m-1\), while the signed
rows must still span. The angle differentials still span at
generic directions because the sole relation on the logarithms
of moduli is \(\sum |v_i|^2\,d\log|v_i|=0\), and the vector of
squared radii generically lies outside a fixed proper linear
hyperplane. There is no need now to infer the endpoint transfer
from the monomials. At \(Y=1\) the pole is removable as before.
At \(Y=-1\) the original analytic transfer is independent of
\(s\) and invertible, so (HB2) has at worst a pole of order
two there. The zeros at \(0\) and \(\infty\) have combined
order at least four. This is impossible for a nonzero rational
function whose total pole order is at most two. Thus the
angular cometric again equals the round one. The open polar
isometry extends to the poles by metric completion, or by the
normal coordinate maps. For instance in dimension four the
two degree-two weights \(e_1+e_2,\ e_1-e_2\) suffice.

## 7. Dropping torus stability of the measured space

There is a distinction between the algebra needed for the
indicial argument and the functions used to test directions.
Keep the original full-rank gradient algebra \(\mathcal A\)
with the original finite-spectral and geodesic hypotheses
of Section 1, and the reached invariant-space conclusion for
its original quotient group \(\Gamma\). The starting list itself
need no longer be torus-stable. In HA and HB the extremal
eigenexpressions can be taken in the **span of torus translates**
of \(\mathcal A\). No finite spectral closure of arbitrary
products between differently translated functions is asserted.

Here are the changes in the proof.

1. Every \(f\in\mathcal A\) has a finite-dimensional orbit span
   by finite spectral support and isometric invariance of the
   Laplacian. Each of its weights is a finite linear combination
   of translates, by taking the projection inside that finite
   space. Along every original geodesic the translates have the
   same finite term bound as \(f\). This suffices for the analytic
   determinant assertion and the angular correction of HS1.
   The independent weights exist because the original tuple
   already has full rank. Products such as \(|f_w|^2\) needed at
   this step retain the finite signal property directly. After
   correction, all these weight signals use fixed integer lists.

2. Take the field \(K'\) generated by all the translated
   expressions. This still lies in the meridian field
   \(\mathcal R\) of HS2 and has full transcendence degree.
   The original independent tuple and its original pairings
   suffice for the isometry step of HS2 and for rationality of
   \(G\). The group now obtained over \(K'(Y)\) is the
   pole stabilizer in
   \[
                 \Gamma'=\bigcap_{\tau\in\mathbb T^m}
                                      \tau\Gamma\tau^{-1}.
   \]
   Indeed fixing every translate is exactly this condition
   when \(\Gamma\) is the group fixing the original expressions.
   One can use the latter group in AQ. The subgroup
   \(\Gamma'\) is finite and torus-normalized, hence centralizes
   the torus. The apparent fixed-field calculations and the
   rotation-plane description therefore use \(\Gamma'\).
   The reached space for the wave identity still uses
   **\(\Gamma\)**. WE does not require that group to commute
   with the rotations.

3. In the fast argument a finite number of field tests suffices
   throughout. A product of translated weight expressions is
   again a weight signal with a finite corrected list, since
   the frequencies add. The leading coefficient and completed
   field arguments of HS §§3,5 apply to \(K'\) with these
   functions. In the normal and transverse calculations in
   Section 3 of this note, one may take any charged translated
   weight with its nonzero normal coefficient.

4. For the imaginary and twisted real forms choose the parity
   projections of the original tuple by the simultaneous
   half-turn. The union of the two sets of projections spans
   the original tuple, hence admits an independent square
   selection, and is fixed by \(\Gamma'\). The phase-adjusted
   tuple is real on the indicated forms. Its entries have
   entire geodesic continuation with analytic parameter
   dependence on the regular initial patches, exactly as for
   the translated weight signals in HS §6. Its gradient
   pairings also have such continuation: on the initial
   cotangent chart write the pairing as the double Poisson
   bracket of the two functions with the Hamiltonian, choosing
   the sign according to convention. Pulling back by the
   Hamiltonian flow preserves the bracket and the Hamiltonian.
   The formula therefore involves only parameter derivatives
   and products of the continued signals. It gives an entire
   continuation by the local identity. On the polar chart the
   pairings are rational by the cometric formula and invariant
   under the pole group in \(\Gamma'\).

5. At each noncharacteristic crossing in the Gaussian charts
   apply SI with the **original** independent real tuple in
   \(\mathcal A\), not a newly formed parity combination.
   Its original spectral identities and those of its polynomial
   and gradient descendants continue as in GI. Its continued
   entries need only be holomorphic, and their determinant
   generically nonzero. This follows from the initial full
   rank and analytic continuation in the congruence parameters.
   In particular at a regular twisted patch the determinant
   is not the zero germ: the original rational differential
   determinant is nonzero and a full-dimensional real form
   is a uniqueness set. The constant projection in SI belongs
   to the original positive real geometry, where the original
   Gram determinant is nonnegative. The possibly complex
   values of the continued tuple on a different real form
   do not affect this constant. The step comparing inertias
   on that form uses the **real cometric** and its odd-jet
   vanishing. It has no reality requirement on the auxiliary
   continued tuple.

Finally the logarithmic pairing in (HB1) uses only a finite
trigonometric signal, even if the two monomials come from
different translates. To see this after \(A=0\), expand each
of the two signals near a fixed unit initial covector in its
finite Fourier series with analytic amplitude coefficients.
At nearby nonunit initial covectors its phases have frequencies
equal to those integers times the speed. Parameter derivatives
therefore have coefficients polynomial in time multiplying the
same exponentials. By the preceding Poisson bracket formula,
the pairing along the fixed unit geodesic is a finite sum of
such polynomial-exponential terms. Since the real geodesic
is periodic, all positive powers of time vanish. For example,
evaluate at \(t+2\pi k\) for integers \(k\) and compare powers
of \(k\) at each real \(t\). Thus the pairing really is Laurent
in the meridian variable as required.

**Consequence.** In the reflected periodic branch, retaining
the full-rank, spectral and quotient inputs, one positive
eigenfunction suffices for the last step if it has nonzero
weight components at all \(\ell e_i\) in its eigenspace of
degree \(\ell\). Equivalently one can use the smaller mixed
test from Section 6. This condition holds outside a finite
union of proper real linear subspaces of that eigenspace by
WE, since its round character contains each required weight.
It asserts genericity for this final weight test only. It
does not assert that a generic single eigenfunction by itself
satisfies the full-gradient-rank or earlier hypotheses.
