# Four-dimensional local homogeneity. A sharp test by curvature and its first derivative

Let \(M\) be a closed connected locally homogeneous Riemannian
four-manifold. Measure a complete finite heat band whose algebra
under products, linear combinations and gradient pairing has
differential rank four somewhere. This includes separating complete
bands. Use the two directed placement minima of
[realization §1](realization.md), with mixed gaps in a nondegenerate
compact positive time interval, bounded marks, a common finite
jump bound and the stated concentration condition for the
stationary-word model. The stronger model uses the full norm
cutoff. The elementary spacing stays fixed and can be prescribed.

**Theorem L4.** Both minima are four if the Riemannian universal
cover is on the following list, and both are infinite otherwise.
\[
 \mathbb R^4,\quad S^2\times\mathbb R^2,\quad
 S^3_{\mathrm B}\times\mathbb R,\quad
 S^2\times S^2,\quad S^4,\quad\mathbb C P^2 .                     \tag{L4.1}
\]
Each factor has an arbitrary positive scale. The two-spheres and
four-sphere are round, the projective metric is Fubini–Study, and
\(S^3_{\mathrm B}\) denotes a left-invariant metric on \(SU(2)\)
with two equal principal values, including the round case. All
products displayed are Riemannian products. There is no restriction
on the twisting of the compact quotient.

Equivalently, at **one point** the orthogonal equivalence class
of the pair
\[
                              (R,\nabla R)                         \tag{L4.2}
\]
must agree with that of some metric on the list. This is a finite
test in the metric's third jet under the given local homogeneity
hypothesis. Using only \(R\) is insufficient, even among compact
globally homogeneous examples on the same smooth manifold.
An alternative criterion is that \(\pi_1 M\) be virtually abelian
and the isotropy of the universal cover have positive dimension.

Here local homogeneity means that local isometries act transitively.
The universal cover \(X\) with its lifted metric is complete and
simply connected, thus homogeneous by
[Singer's theorem, in the form of Theorem 2.3 here](https://annals.math.princeton.edu/wp-content/uploads/annals-v164-n3-p05.pdf#page=7).
The identity component of its isometry group is transitive, since
its orbits are open by the Lie group orbit theorem. We give the
reduction to (L4.1), including the infinite fundamental group case,
without assuming that a compact quotient is finitely covered by a
globally homogeneous compact manifold.

## 1. Consequences of finite placement

By [SR](sumrank.md), the gradient expressions are finite spectral
sums and are finite trigonometric sums along every geodesic.
Here and below the spectral statement follows at the constant
input. The finite-rank conclusion used for geodesics is (SR6)
with the rank-four hypothesis on a patch. In particular the
conclusions of [SV §5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/lead_spanning.md) and
[AT §§2–4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/lead_lifts.md) apply: \(\pi_1 M\) has
a subgroup \(\mathbb Z^b\) of finite index, \(b\le4\). The
dependency matters because the earlier mixed-time measurement
model in AT was different. Its regular-sheet and phase argument
for the fundamental group uses the finite spectral and geodesic
conclusions and the complete band, all supplied here by SR.
We do not import its numerical placement cost.

The lower bound four, whenever placement is finite, follows by
taking four expressions with independent differentials on a
patch. Their monomials through degree \(n\) are independent
since their joint image contains an open set. They have mark
cost \(O(n)\), so belong to a linearly bounded propagated space
by [SR §§3–4](sumrank.md). The constant-root propagated-space
bound [AC](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md) and packing
give dimension at least four.

## 2. Affine harmonic coordinates on an abelian cover

Suppose now just that \(\pi_1 M\) is virtually abelian. Replace
the deck group by the cocompact subgroup
\(\Gamma=\mathbb Z^b\). This step is used to analyze \(X\)
and does not require a realization on the new finite cover.
For \(b>0\) there is a proper smooth map
\(h:X\to\mathbb R^b\) with harmonic components and
\(h(\gamma x)=h(x)+\gamma\). Indeed lift harmonic one-forms
representing the coordinate periods on \(X/\Gamma\) and integrate
on \(X\). The gradients are bounded by compactness. Properness
follows by taking a compact set whose deck translates cover \(X\).
The following two facts hold in every dimension.

**Bounded harmonic functions on \(X\) are constant.**
For a bounded harmonic \(u\) and a fixed \(\gamma\), take
points approaching the supremum of \(u(\gamma x)-u(x)\).
Translate them to the fixed compact set and translate the
function correspondingly. The difference uses the same
\(\gamma\) because the deck group is abelian. By local elliptic
compactness pass to a subsequence converging on compact sets
to a bounded harmonic function \(v\), with the translated
points convergent. The harmonic difference
\(v(\gamma x)-v(x)\) attains that supremum, hence is constant
by the strong maximum principle. Boundedness under iteration
makes the constant zero. Repeat for \(-u\). Thus \(u\) descends
to the compact quotient, where it is constant.

**The isometry group acts affinely on the harmonic coordinates.**
Every harmonic function with bounded gradient is a linear
combination of the \(h_i\)'s and a constant. A deck transformation
has bounded displacement since its displacement is
\(\Gamma\)-invariant. Thus the difference of such a function
under any deck transformation is bounded and harmonic, hence
constant. Subtract the linear combination with those periods
and descend to the compact quotient. In particular, for
\(g\in\operatorname{Isom}(X)\) we have
\[
                      h(gx)=A_g h(x)+c_g .
\]
This representation is unique and continuous by the full
period lattice. The linear parts preserve a Euclidean inner
product after a fixed change of coordinates. Indeed on linear
functionals the supremum norm of the gradient of their
composition with \(h\) is a genuine invariant norm. Its group
of linear isometries is compact, so average an inner product.
We continue to denote the resulting full translation lattice
by \(\Gamma\).

The affine homomorphism into the Euclidean group is proper.
If the images of a sequence of isometries stay in a compact
set, then the images of a chosen point of \(X\) stay in a
compact set by properness of \(h\). Properness of the isometry
action now gives a convergent subsequence. In particular the
image \(L\) is closed, the kernel \(K\) is compact, and the
identity component \(L^0\) acts transitively on \(h(X)\).

In fact \(h(X)=\mathbb R^b\). Let \(W\) be the span of all
\((A-I)v\) where \(A\) is a linear part in \(L^0\) and
\(v\in\Gamma\). Commuting the corresponding Euclidean motion
with translation by \(v\) gives the translation \((A-I)v\).
These translations are connected to zero within the closed
translation subgroup of \(L\), whose identity component is a
vector subspace. Thus all \(W\)-translations belong to \(L^0\).
The linear parts fix \(W^\perp\) pointwise. On that complement
the \(L^0\)-orbit is a translate of a linear subspace since
the connected group acts there by translations. Invariance of
\(h(X)\) under the full period lattice forces that subspace to
be \(W^\perp\). This proves surjectivity.

The rank of \(h\) is constant by homogeneity, so \(h\) is a
submersion. It is a smooth fiber bundle by properness. Explicitly
one can lift radial segments of the base by the orthogonal
complement of the fibers, since their compact preimages prevent
escape in finite time. This gives a global trivialization and
shows that the fiber \(F=h^{-1}(0)\) is compact, connected
and simply connected. Its dimension is \(4-b\). For \(b=0\)
use \(F=X\). The stabilizer of zero under the affine action,
taken upstairs in \(\operatorname{Isom}(X)\), is compact by
properness and acts transitively on \(F\). The kernel \(K\)
acts faithfully on \(F\): if it fixes the fiber pointwise its
differential fixes also the orthogonal complement by the
submersion identity, so the isometry is the identity. The same
argument shows that \(b=3\) is impossible, since a compact
connected one-dimensional manifold without boundary cannot be
simply connected.

## 3. Small compact homogeneous fibers

We recall the short Lie algebra argument here to fix the metric
scope, including the possible axial three-spheres.

On a simply connected compact homogeneous \(F\) the commutator
subgroup of any compact connected transitive group is still
transitive. Its orbits are the fibers of the homogeneous projection
to the quotient of the abelianization by the projected isotropy.
This base is a torus, and its fundamental group is a quotient
of \(\pi_1 F\) since the fibers are connected. Hence the torus
is a point. Discard the ineffective kernel to obtain a compact
connected semisimple transitive group. The isotropy Lie algebra
embeds into \(\mathfrak{so}(\dim F)\), and its group is connected
by simple connectivity of \(F\).

A compact semisimple Lie algebra cannot have dimension four or
five. With an invariant inner product its bracket is encoded
by the alternating three-form \(\langle[x,y],z\rangle\).
In dimension four such a form has a kernel. In dimension five
put its Hodge dual in two-plane normal form, giving the
three-form \(\alpha e^{345}+\beta e^{125}\). The Jacobi
identity on \(e_1,e_2,e_3\) forces \(\alpha\beta=0\), again
giving a central direction. In dimension three a nonzero
bracket of this form is \(\mathfrak{su}(2)\).

For \(\dim F=2\), homogeneity and the classification of complete
simply connected constant-curvature metrics give the round
sphere. For \(\dim F=3\) the effective semisimple transitive
group has dimension three or six by the preceding exclusions.
In the former case the group is \(SU(2)\) acting freely by
translations. In the latter, full rotational isotropy forces
a round three-sphere, where either quaternion translation
factor acts freely and transitively. In both cases we obtain
a transitive \(SU(2)\) normal in the original compact connected
acting group modulo its ineffective kernel. Indeed a connected
group preserves each simple ideal of its commutator algebra.

Here are details in dimension four. Write the compact semisimple
transitive Lie algebra as \(\mathfrak l=\mathfrak h\oplus V\)
using the orthogonal complement of the isotropy for an invariant
inner product. The action on \(V\) identifies \(\mathfrak h\)
with a subalgebra of
\(\mathfrak{so}(4)=\mathfrak{su}(2)_+\oplus\mathfrak{su}(2)_-\).
Projection to the two factors shows the following possibilities,
up to orthogonal frame change. Dimensions zero and one are
excluded by the semisimple dimension argument. Dimension two
gives a maximal torus. Dimension three gives one quaternionic
factor or the diagonal. Dimension four gives one factor and
a circle, the usual \(\mathfrak u(2)\). There is no
five-dimensional subalgebra, and dimension six is full
rotational isotropy. To see exhaustiveness, a proper subalgebra
in either simple factor has dimension at most one. If both
projections are onto, the kernels are ideals in the opposite
factors, giving either a graph of an automorphism or the
whole direct sum.

* For a maximal torus, the two orthogonal planes rotate
  independently. The isotropy contains \(-I\), so
  \([V,V]\subset\mathfrak h\). Mixed plane brackets vanish
  by equivariance. The two same-plane brackets generate
  independent isotropy directions, by invariance of the
  inner product and faithfulness. Each acts trivially on the
  other plane by Jacobi. The two commuting three-dimensional
  compact ideals give the product \(S^2\times S^2\), with
  independent round scales since the planes are inequivalent.
* A diagonal \(\mathfrak{su}(2)\) would fix a line in \(V\)
  and act by ordinary rotations on its complement. A vector
  \(v\) on that line commutes with \(\mathfrak h\). Its
  adjoint map preserves \(V\) by skew symmetry and is an
  equivariant skew map there. It must vanish, contradicting
  semisimplicity.
* For one quaternionic factor, identify \(V=\mathbb H\)
  with left imaginary multiplication by the isotropy.
  The element \(-I\) again forces \([V,V]\subset\mathfrak h\).
  Invariance gives
  \(\langle[x,y],a\rangle=\langle ax,y\rangle\) for
  \(a\in\mathfrak h\). Thus the three brackets
  \([1,\mathrm i],[\mathrm i,\mathrm j],[\mathrm j,1]\)
  are the same positive multiple of
  \(\mathrm i,\mathrm k,-\mathrm j\), respectively. Their
  Jacobi sum acting on the remaining vectors is a nonzero
  multiple of \(3\mathrm k\), impossible.
* For \(\mathfrak u(2)\), add the right multiplication by
  \(\mathrm i\) to the preceding isotropy. The same inner
  product identity determines the bracket by two positive
  coefficients, one for each simple or central summand,
  because the invariant metrics on \(V\) are scalar.
  Jacobi on \(1,\mathrm i,\mathrm j\) fixes their ratio:
  the left contribution just computed is \(3c\mathrm k\)
  and the right contribution is \(-c'\mathrm k\). Thus
  \(c'=3c\). There is a single compact pair up to scaling
  \(V\). The model \(SU(3)/S(U(2)\times U(1))\) has exactly
  that isotropy representation, as seen on the complex
  off-diagonal column, and realizes the pair. Its invariant
  metric is Fubini–Study up to scale by irreducibility.
* Full rotational isotropy forces constant positive sectional
  curvature by compactness and simple connectivity, giving
  the round \(S^4\).

The Lie algebra identifications here determine the simply
connected homogeneous spaces: pass to the simply connected
transitive group and take the connected subgroup of the
specified isotropy algebra. It is connected because the
homogeneous space is simply connected.

## 4. Two periodic directions or one

For \(b=1,2\), the group \(L^0\) contains all translations.
This follows from §2: if the connected linear part is trivial,
the transitive action is by translations alone. Otherwise
\(b=2\) and \(W=\mathbb R^2\). Moreover the stabilizer of zero
projects into \(O(b)\), whose identity component is abelian.
Its compact connected commutator therefore lies in \(K^0\).
By §3, \(K^0\) acts transitively on the fiber.

Take infinitesimal lifts of a basis of translations of the
target and average them over \(K\). The lifts still project to
the same translations and commute with \(K\). In the plane case
\(K^0=SO(3)\) by its faithful transitive action on the round
fiber. The bracket of the two lifts lies in its Lie algebra
and commutes with it, so vanishes. Thus in either case the
lifts integrate to an action of \(\mathbb R^b\) commuting with
\(K\). Its composition with the fiber yields an equivariant
diffeomorphism \(F\times\mathbb R^b\to X\). In the plane case
there is no cross term by the isotropy of the round two-sphere,
and translation invariance makes the product metric constant
in the base variable. This gives \(S^2\times\mathbb R^2\)
up to the indicated scales.

In the line case the normal simply transitive \(SU(2)\) in
\(K^0\) gives coordinates \((g,t)\in SU(2)\times\mathbb R\)
with a left-invariant metric. Each deck transformation in
\(\Gamma=\mathbb Z\) is a translation in \(t\) composed with
an element of \(K\), since it acts on the base by translation.
In particular all real translations in \(t\) commute with this
deck group. Write the cometric as
\[
         p^\mathsf T A p+2k\,C^\mathsf T p+B k^2,\qquad
          p\in\mathbb R^3,\ k\in\mathbb R,\quad B>0 .             \tag{L4.3}
\]
Use the round quaternionic basis of the simply transitive group.

**Claim.** Finite placement implies the existence of a unit
axis \(z\) and scalars \(a,\alpha,c\) with
\[
                         A=aI+\alpha zz^\mathsf T,\qquad C=cz .
                                                                    \tag{L4.4}
\]
The point of the proof is to handle a screw deck transformation,
including one with infinite-order compact part. The original
measurements need not see a pure circle phase.

Lift the finite spectral expressions in §1 to \(X/\Gamma\).
Translations in \(t\) act isometrically on this compact space,
so the span of their translates lies in finitely many finite
dimensional eigenspaces. All these translates have finite
trigonometric restrictions on geodesics upstairs. Diagonalize
the translation action in the complexification. Its eigenfunctions
lift to
\[
                           e^{\mathrm i\lambda t}\phi(g).
\]
Each \(\phi\) belongs to a finite-dimensional left-translation
invariant space on \(SU(2)\). Indeed one can also diagonalize
the commuting Laplacian. Substituting the phase into its
eigen-equation yields an elliptic left-invariant operator on
the compact group, with principal cometric \(A\). Its eigenspace
is finite dimensional and invariant under the left action.
One may now take the full span of the translates upstairs by
\(SU(2)\times\mathbb R\), without requiring the extra translates
to descend. These too have the finite-frequency property
because left translations are isometries of \(X\). The action
on this finite span preserves an inner product by using the
compact group for the first factor and the separate unitary
phases for the second.

Take a real evaluation vector \(F\) of this span. It is
equivariant for an orthogonal action \(\rho\) and immersive
everywhere by transitivity and the original rank. In a fixed
adjoint-invariant basis of the Lie algebra define
\(U(g,t)=(d\rho(e_i)F(g,t))_{i=1}^4\). Its columns are the
velocities induced by left multiplication. The Gram determinant
is a positive constant since changing the base point acts
orthogonally on both sides. Thus
\[
      (\dot g g^{-1},\dot t)
                    =(U^*U)^{-1}U^*\dot F                         \tag{L4.5}
\]
has trigonometric components along every geodesic, by the
adjugate formula. This step does not require the full image
of the noncompact group in the orthogonal group to be closed.

In the momentum equations take \(k=0\). Then
\(g^{-1}\dot g=Ap,\ \dot p=2p\times Ap,\ \dot t=C^\mathsf T p\).
The squared round speed \(|Ap|^2=|\dot g g^{-1}|^2\) is
trigonometric. If \(A\) has distinct eigenvalues
\(a_1<a_2<a_3\), set \(u=a_2-a_1,\ v=a_3-a_2\). The unit
initial momentum \((\sqrt{v/(u+v)},0,\sqrt{u/(u+v)})\)
gives
\[
          |Ap(s)|^2=a_2^2+uv\,\operatorname{sech}^2(2\sqrt{uv}\,s).
\]
This follows by substituting \(p_3=\sqrt{u/v}\,p_1\) in the
Euler equations. The expression is nonconstant with a limit,
contradicting the trigonometric condition.

If \(A\) is scalar choose any axis containing \(C\). Otherwise
\(A=aI+\alpha zz^\mathsf T\) with \(\alpha\ne0\). For \(k=0\)
the momentum rotates uniformly about \(z\), and \(g(s)\) is a
product of constant-generator quaternion exponentials. For
example it equals
\[
      g(0)\exp(sa\,\mathbf p(0))
                   \exp(s\alpha (z\cdot p(0))\,\mathbf z),
\]
where boldface denotes imaginary quaternions. Its finite
dimensional representation matrices therefore have finite
trigonometric entries. At least one translation frequency
\(\lambda\ne0\) occurs in the evaluation vector, by immersion
in the \(t\) direction. In that eigenspace the evaluation
vector is \(e^{\mathrm i\lambda t(s)}\rho_\lambda(g(s))v_0\)
for a nonzero fixed vector \(v_0\). Multiplying by the inverse
of the compact representation matrix recovers the pure phase
as a trigonometric sum. Its modulus is one, so it has just one
frequency by the extreme-difference coefficient of the squared
modulus. Hence \(\dot t\) is constant. Taking nonzero axial
and arbitrary transverse components of \(p(0)\) proves
\(C\parallel z\). This establishes (L4.4).

**Untwisting the universal cover.** In (L4.4) make the coordinate
change
\[
                   (g,t)\longmapsto
                   (g\exp(-t\,\mathbf C/B),\,t).
\]
On body velocities the first entry is rotated about \(C\) and
then has \(C\dot t/B\) subtracted. Pushing forward the cometric
eliminates the mixed block and gives the sphere block
\(A-CC^\mathsf T/B\), still axial and positive. The line has
constant cometric \(B\). Thus \(X\) is isometric to
\(S^3_{\mathrm B}\times\mathbb R\). The coordinate change need
not preserve a chosen deck generator. Section 5 treats the
resulting quotient without that assumption.

For \(b=4\), finite placement forces flatness directly by
[AT §5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/lead_lifts.md) with the same dependencies
as in §1. The compact case \(b=0\) is §3. This proves necessity
of the complete list.

## 5. Realizing all compact quotients, including irrational twists

It suffices to give a real orthonormal eigenbasis on a finite
Riemannian cover, with labels in a four-dimensional integer grid,
bounded fibers and bounded displacement under multiplication by
any mark of a fixed band. The [spectral locality construction](realization.md)
and [descent](descent.md) then give the full directed model and
the stationary-word model in four coordinates downstairs.
The descent uses only the intertwining of heat, pushforward
of normalized measures, and locality on the larger space.

For compact universal cover there are just three cases.

* Round \(S^4=\mathbb H P^1\) is covered by the explicit
  four-label construction of [HJ](finite-jets.md).
* On \(S^2\times S^2\) use each spherical harmonic degree and
  its azimuthal weight. Multiplication by a bounded degree
  shifts degrees by a bounded amount, testing in both directions,
  and adds azimuthal weights.
* On \(\mathbb C P^2\) lift to the round \(S^5\) in \(\mathbb C^3\).
  This quotient by the common circle gives Fubini–Study up to
  scale, and the Laplacian on invariant functions is the quotient
  Laplacian by the energy identity. Use three complex coordinate
  circles as leaves, with signed weights \(n_i\in\mathbb Z\)
  and degrees \(|n_i|\), one complex line each. Join the first
  two planes, then the third, with one total harmonic degree
  per join, by the radial recurrence in [HJ §6](finite-jets.md)
  applied to real planes. This recurrence is valid for any
  child dimensions at least two. For a prescribed pair of
  child harmonic functions the harmonic line at total degree
  equal to the sum of child degrees plus \(2j,\ j\ge0\),
  is unique. Thus there are five labels before imposing
  \(n_1+n_2+n_3=0\), leaving four. Under a fixed mark,
  multiplication by its polynomial lift changes each cluster
  degree by a bounded amount by restriction to the cluster
  sphere and the reverse-entry argument of HJ §7. The signed
  circle weights add.

Now consider \(F\times\mathbb R^b\) in (L4.1) with \(b>0\).
The distribution of parallel fields is exactly the Euclidean
factor. Indeed any parallel field on compact simply connected
\(F\) has exact dual form and vanishes at an extremum of its
potential. Thus every isometry preserves both factors. The deck
group projects to a crystallographic group on \(\mathbb R^b\):
the kernel is finite, discreteness follows from compactness
of \(\operatorname{Isom}(F)\), and cocompactness projects.
By the [first Bieberbach theorem](https://arxiv.org/pdf/1901.05393#page=3)
pass to the preimage of a finite-index translation lattice.

One may further pass to a subgroup mapping isomorphically to
a full-rank lattice. Indeed centralize the finite kernel by
passing to finite index in the extension. The new kernel is
central and finite. Lifts of a basis of the projected lattice
then have central commutators of finite order, so taking common
powers gives commuting lifts. They generate a free abelian
subgroup of finite index since their projected translations
are a lattice basis up to that common multiple. The closure
of their actions on \(F\) is a compact abelian Lie group.
Take further common powers to put them in its identity torus.
This step does **not** require that the compact parts be torsion.

In the plane case \(F=S^2\) and by choice of axis the torus
acts by azimuthal rotations. In the line case \(F=S^3_{\mathrm B}\)
its identity isometries are left quaternion translations and
right rotations about the distinguished axis, allowing all
right translations when round. For the nonround case this
follows already from the Ricci tensor computed in §6: its
distinguished line bounds the isotropy dimension by one, and
the displayed four-dimensional group acts isometrically.
For the round sphere the two quaternion actions give the full
six-dimensional connected group. Thus by conjugation the
compact torus is contained in the two circle actions for left
and right weights. If \(b=4\), \(F\) is a point.

Choose eigenvectors \(\phi_\nu\) on \(F\) with labels
\(\nu=(l,m)\) for \(S^2\), \(\nu=(l,m,n)\) for \(S^3_{\mathrm B}\),
or an empty label for a point. In the Berger case these are the
ordinary \(SU(2)\) matrix coefficients of degree \(l\) with
left and right weights \(m,n\). The axial Laplacian is a
combination of the round Casimir and squared right weight.
Thus all indicated bases diagonalize both the Laplacian and
the compact rotations. Write \(w(\nu)\) for the signed weights.
For lattice generators \(v_j\) of translations fix any real
angle vectors \(\theta_j\) so the accompanying action on
\(\phi_\nu\) multiplies its value by
\(\exp(\mathrm i\theta_j\cdot w(\nu))\). An orthonormal basis on
the compact twisted quotient is
\[
   \phi_\nu(x)\exp(\mathrm i\langle\omega,t\rangle),\qquad
   \langle\omega,v_j\rangle=2\pi k_j-\theta_j\cdot w(\nu),
                  \quad k\in\mathbb Z^b .                        \tag{L4.6}
\]
Completeness follows by expanding first on \(F\) and then using
the ordinary phase-shifted Fourier series on a lattice fundamental
cell. The energies are the compact energies plus \(|\omega|^2\).
A finite band has finitely many labels, since bounded compact
energy leaves finitely many \(\nu\), after which bounded
\(\omega\) bounds \(k\).

On multiplication the signed weights add, so the displayed
phase equations force the lattice labels to add exactly.
Degree displacement is bounded by the sphere polynomial rule
or \(SU(2)\) tensor addition. The labels \((\nu,k)\) number
exactly four integer entries. In all cases above conjugation
reverses the signed labels and preserves the degree labels.
Take real and imaginary combinations of conjugate lines,
and fold signed entries by absolute value. This gives bounded
fibers, also for deleted entries since the signed retained
entries determined them, and preserves bounded displacement
for every nonzero matrix entry. This proves the required
upper bounds for all of (L4.1).

## 6. The curvature test and why one derivative is needed

For any simply connected homogeneous metric, write
\(T_j=\nabla^j R\) at the chosen point with derivative slots
ordered from the outside. For each tangent vector \(x\) choose
a Killing field with value \(x\) there, and let \(S_x\) be
its skew covariant derivative at that point. The vanishing
of the Lie derivative gives
\[
                     T_{j+1}(x,\cdot)=S_x\cdot T_j,              \tag{L4.7}
\]
where \(S\cdot T\) is minus the sum of insertions of \(S\)
for covariant tensors.

Each model in (L4.1) has the following property. Every skew
endomorphism stabilizing \(R\) infinitesimally also stabilizes
all \(T_j\). For the symmetric models this follows from
\(\nabla R=0\). For a nonround Berger three-sphere times the
line it follows from actual isotropy. To see this, take an
orthonormal left-invariant frame on a general three-sphere
with cyclic bracket constants
\[
           [E_2,E_3]=aE_1,\quad [E_3,E_1]=bE_2,\quad
           [E_1,E_2]=cE_3,\qquad a,b,c>0 .
\]
If \(e_i\) are standard imaginary quaternion generators one
may take \(E_1=\sqrt{bc}\,e_1/2\) and the two cyclic formulas.
The Ricci tensor is diagonal with entries
\[
        \tfrac12(a^2-(b-c)^2),\quad
        \tfrac12(b^2-(c-a)^2),\quad
        \tfrac12(c^2-(a-b)^2).                                   \tag{L4.8}
\]
Indeed the Koszul formula gives
\(\nabla_{E_i}E_j=\mu_i E_i\times E_j\) for
\(\mu_1=(b+c-a)/2\) and cyclic permutations. Substitution
in the curvature formula gives
\(K_{12}=c\mu_3-\mu_1\mu_2\) and its cyclic counterparts,
with the curvature operator diagonal on coordinate two-planes.
Their sums give (L4.8).

For \(a=b\) the two planes containing \(E_3\) have sectional
curvature \(c^2/4>0\). Hence the curvature nullity of the
product tensor is exactly the line factor, even if the
horizontal sectional curvature vanishes. On its orthogonal
three-plane (L4.8) gives eigenvalues
\(ac-c^2/2,ac-c^2/2,c^2/2\). When \(a\ne c\), the connected
curvature stabilizer is thus at most the circle rotating
\(E_1,E_2\), and that entire circle is actual isotropy by
quaternion conjugation. This proves the asserted property.

Now identify tangent spaces of \(X\) and a candidate model
using equality of (L4.2). Taking \(j=0\) in (L4.7), the
difference of the two choices of \(S_x\) annihilates \(R\)
for every \(x\). By the property just proved it annihilates
all higher tensors of the model. Equation (L4.7) inductively
identifies every covariant derivative of curvature.

For clarity, the last identification gives an isometry globally
on the universal covers. Homogeneous metrics are real analytic
in homogeneous coordinates by evaluating the invariant metric
using local analytic sections of the Lie group quotient. Along
each radial geodesic, parallel-frame curvature tensors have
equal Taylor series by the identified derivatives. Analyticity
gives equality on the common normal balls. The Jacobi equation
with matched initial data identifies the differentials of the
exponential maps, proving the local isometry. It continues along
paths by the same exponential formula from each new center:
local isometries match all derivatives there, and homogeneity
provides a common positive normal radius. Uniqueness on
overlaps and simple connectivity give single-valued continuation.
Continuing its inverse similarly yields a global isometry.

Consequently the test requires only comparing the two finite
tensors in (L4.2). In an orthonormal frame the model search
can be expressed by finitely many real polynomial equations
and inequalities. Use an unknown orthogonal matrix and positive
scale parameters, the ordinary constant-curvature tensors and
their orthogonal products, and zero derivative for symmetric
metrics. For the projective model take the compact symmetric
pair in §3 and \(R(x,y)z=-[[x,y],z]\) in its off-diagonal
coordinates at the trace scale, with arbitrary positive scaling.
For the Berger model use \(a=b>0,c>0\) above, the listed plane
curvatures and the negative connection insertions in the
left-invariant frame for \(\nabla R\). No fundamental group
or quotient generator is needed in this test.

**Necessity of derivative information.** Take two left-invariant
sphere metrics with bracket constants
\[
                  (1,2,3),\qquad(\sqrt2,\sqrt2,2\sqrt2)
\]
respectively, and cross each with the same metric circle.
Both Ricci triples are \((0,0,4)\) by (L4.8), so their
three-dimensional full curvature tensors agree in the displayed
frames, and the product curvature tensors agree as well.
The first sphere has three distinct principal values, the
second is Berger. Thus the two placement costs are infinite
and four respectively under the rank hypothesis. More explicitly,
the magnitudes of
\((\nabla_{E_1}\operatorname{Ric})(E_2,E_3)\) and
\((\nabla_{E_2}\operatorname{Ric})(E_1,E_3)\) are
\(4\mu_1,4\mu_2\), respectively, in these examples. The
squared norms of the product Ricci derivatives are
\(32(\mu_1^2+\mu_2^2)\), giving \(160\) and \(128\).
The first derivative therefore separates the pair. Since
normal-coordinate metric two-jets are determined by \(R\),
the third metric jet is optimal in this sense.

## 7. Alternative criterion by continuous isotropy

The list implies virtual abelianity by §5 and every listed
cover has a positive-dimensional isotropy group. Conversely
assume those two conditions without assuming a placement. The
reduction of §§2–4 applies independently through the appearance
of (L4.3). Only \(b=1,4\) need further work.

For \(b=1\), the connected isotropy lies in \(K^0\), since it
fixes a point of the harmonic line and its connected action
there must be trivial. The simply transitive normal \(SU(2)\)
of §4 identifies the connected fiber isotropy with automorphisms
of that group. Indeed conjugation normalizes its translations,
and the fixed origin determines the automorphism's action on
all points of the fiber. It acts identically on the line
coordinate since the chosen translation lift commutes with
\(K\). Its action on the Lie algebra is a positive-dimensional
rotation subgroup preserving \(A\) and fixing \(C\). A circle
of such rotations already implies (L4.4). The shear in §4
now gives the required product.

For \(b=4\), the fibers of \(h\) are singletons, so in these
coordinates \(X=\mathbb R^4\) with a periodic metric matrix
\(g(y)\), and the transitive identity component acts by
Euclidean motions for a fixed auxiliary inner product. The
metric matrix may initially be nonconstant. Let \(E\) be the
real span of its nonzero Fourier frequencies in the dual
lattice, identified with vectors by the auxiliary inner
product, and \(D=E^\perp\). Every connected linear part fixes
every such frequency. In fact the identity
\(g(Ay+c)=A g(y) A^\mathsf T\) preserves the frequency set up
to the indicated rotation. This follows by expanding each
smooth periodic entry in its absolutely convergent Fourier
series and using uniqueness of the frequencies, for instance
by averaging characters on expanding cubes. The set is
discrete, so connectedness forces pointwise fixation. Moreover
all translations by \(D\) preserve the metric.

Let \(P\subset SO(D)\) be the connected linear image and \(J\)
the rotations of the identity component stabilizing the
origin. Then \(J\) is normal in \(P\): the translation component
in \(E\) is a homomorphism, and any motion in its kernel can
be adjusted by a \(D\)-translation so as to fix the origin,
without changing its linear part. By hypothesis
\(\dim J>0\). If \(g\) is nonconstant, \(\dim D\le3\).
A connected subgroup of \(SO(D)\) in these dimensions has no
proper positive-dimensional connected normal subgroup, since
its nonzero Lie algebra is one-dimensional or
\(\mathfrak{so}(3)\). Thus \(P\) itself preserves \(g(0)\).
Transitivity then forces \(g\) constant, a contradiction.
This proves flatness and completes the alternative criterion.

The covering isotropy in this statement matters. For example,
a lattice in \(\mathbb R^2\) may act on
\(S^2\times\mathbb R^2\) by the corresponding translations
together with rotations about a fixed axis, one of irrational
angle. It gives a compact locally homogeneous quotient on the
finite side of Theorem L4 by (L4.6). No finite-index subgroup
removes the irrational rotation. Even a finite cover need not
be globally homogeneous: connected isometries lift to motions
centralizing the deck group since it is discrete, and the
sphere components centralizing the irrational rotation preserve
latitude. The upper construction therefore needs the twisted
frequencies.
