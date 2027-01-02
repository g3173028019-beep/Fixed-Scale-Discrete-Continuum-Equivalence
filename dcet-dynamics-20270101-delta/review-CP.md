# Coupled sphere classification and a finite polynomial test

I find the classification in [Theorem CP](couplings.md) valid under
its stated mixed-gap placement, concentration and band-rank
hypotheses. The argument below checks the Fourier lift, passive
field restriction, strong-edge normalization, obstruction
calculations and graph assembly. Section 6 gives a strengthening.
For fixed \(p,q\) a single explicit homogeneous polynomial in the
cometric vanishes exactly on the finite-placement class within
the positive definite cone. One real scalar tested for finite
trigonometric content on a positive-measure set of geodesics also
suffices. No uniform bound need be specified in the latter test.

## 1. From reached signals to group variables

Use [SR](sumrank.md) under its own hypotheses. The rank condition
here concerns the gradient algebra. It need not imply that the
original marks separate the manifold or that the full Hilbert
space is reached. The constant is reached, so (SR2) at the
constant gives finite spectral content for each gradient
expression. The geometric conclusion of SR gives its finite
trigonometric content along each geodesic. The local isometric
cover intertwines Laplacians. Left translates of a lift upstairs
stay in finitely many eigenspaces and retain the geodesic
property, even when the quotient group does not commute with
these translations. A left translate need not descend.

Choose an orthonormal basis of the span of the translates of a
finite full-rank list. The evaluation vector \(F\) has
\(F(ag)=\rho(a)F(g)\), with \(\rho\) an orthogonal representation
after using the appropriate dual action on evaluations. Rank is
constant by transitivity. Thus the stabilizer \(\Sigma\) of
\(F(1)\) is finite. The fibers are \(g\Sigma\), the orbits of the
right action of \(\Sigma\). The covering argument in
[FL](review-triaxial.md) applies to this stabilizer, which can
differ from the finite deck group of the original quotient.

Here are details of the two potentially delicate steps of FL.

* Every right-\(\Sigma\)-invariant matrix coefficient is polynomial
  in \(F\). The polynomial spaces through each degree are finite
  dimensional and left invariant. Orthogonal projection onto a
  finite set of left types preserves each such space by unitary
  decomposition. The target in \(L^2(G/\Sigma)\) is finite
  dimensional by Peter–Weyl with finite multiplicities. The
  projected polynomial span is dense there by separation on the
  compact orbit, hence equals the target. Polynomial identity
  holds everywhere by continuity and full support.
* The finitely generated frequency group has a free integer basis. In these
  frequency coordinates the dense line extends the signal to a
  trigonometric polynomial on a torus with image in \(F(G)\).
  Multiplying all angle variables by \(|\Sigma|!\) kills its
  covering monodromy. Choose the lift \(b\) through the prescribed
  initial group element. For one varying angle, the spatial
  velocity of \(b\) is a trigonometric polynomial by the
  constant-determinant Gram formula (CG1). A matrix representation
  therefore satisfies a linear ordinary differential equation
  with entire coefficients, so each entry extends to an entire
  periodic function of that angle. It also solves the monic
  equation formed from all values at \(b\sigma\), since the
  coefficients are invariant representative functions and thus
  polynomial in \(F(b)\). The monic root bound gives
  \(C e^{N|\operatorname{Im}\theta|}\) uniformly in the other
  real angles. Contour shifts annihilate Fourier modes outside a
  finite box. Entire periodicity alone would not justify that
  truncation. Path lifting on the original line now gives the
  required finite frequencies, including when a sheet choice
  matters.

In this particular group the needed uniform bound over geodesics
can also be obtained directly by the polynomial argument of §6.
The quaternion inverse and derivative formula recovers the body
velocity using products of finitely many scalar coefficients.
Torus phases of modulus one have exactly one frequency: if two
extreme frequencies were different, their product coefficient at
the extreme difference in the squared modulus could not vanish.
Consequently their rates are constant. Inverting the fixed
cometric and rescaling the time parameter yields (CP2). The
sign follows by differentiating the conserved spatial momentum
\(\operatorname{Ad}_g x\), using \([u,v]=2u\times v\).

For the complex pole obstruction in CP2 even a single nonzero
component is enough. Its order-\(m\) initial derivative Hankel
determinant at a pole solution is, after nonzero row and column
rescalings, a determinant of \(((i+j)!)_{0\le i,j\le m}\).
This is a positive Gram determinant for monomials under
\(e^{-s}\,ds\) on \([0,\infty)\). The initial derivative minors
are polynomials in the real momenta and so their identities
extend to arbitrary complex momenta. Positive definiteness of the
cometric does not impose any restriction on these polynomial
variables. For the equilibrium obstruction the derivative limits
of real difference quotients are smooth on compact time intervals.
Taking subsequences of the finitely many roots in the extended
real frequency line and normalizing divergent factors gives a
nonzero limiting differential polynomial with only imaginary
roots. Each real first variation is annihilated by such a
polynomial. A finite collection can use the product polynomial,
so complex eigenvectors of a real linearization cause no problem.

## 2. Passive rotations and complete normalization of a pair

The passive sphere imposes a genuine restriction even though
its momentum stays zero. For a column \(w\) of the inverse
quaternion matrix the field equation is
\(2\dot w=-\mathbf u w\). Write \(\nu\) for its largest
frequency with nonzero vector coefficient \(w_\nu\). With
\(\omega>0\), the coefficients at \(\nu+\omega\) and \(\nu\)
give
\[
 \mathbf h w_\nu=0,\qquad
 \mathbf v w_\nu=-2\mathrm i\nu w_\nu-\mathbf h w_{\nu-\omega},
 \qquad h=(r-\mathrm i s)/2 .
\]
A missing term is zero. For \(h\ne0\) the first equation forces
\(h\cdot h=0\) by the quaternion identity. The complexified
imaginary quaternion representation is faithful. Its nonzero
nilpotent \(2\times2\) matrix has image equal to its kernel, the
line through \(w_\nu\). Thus the second equation makes that line
invariant under \(\mathbf v\). The anticommutator gives
\(h\cdot v=0\). Real and imaginary parts yield the equal lengths,
orthogonality and perpendicular constant part claimed in CP3.
In particular a nonzero sinusoid supported on a real line can
never occur. No commensurability of the frequencies is required.

For \(R(t)=\operatorname{Ad}_{\exp(t\omega_0\mathbf z/2)}\) the
new group variable \(g\exp(-t\omega_0\mathbf z/2)\) has field
\(Ru-\omega_0 z\), in agreement with
\(\frac{d}{dt}(Rx)=(Rx)\times(Ru-\omega_0 z)\).
The transformed group variable still has finite frequencies.
Changing frames this way does not require a global symmetry of
the original cometric.

For scalar diagonal blocks on a pair, independent proper rotations
allow any signed singular diagonal consistent with the determinant,
and at rank two the null direction absorbs orientation changes.
On the equal-momentum subspace the common equation is the Euler
top. Three distinct signed entries are forbidden by the quartic
test, regardless of definiteness of this auxiliary diagonal.
If just two nonzero singular values agree and the third differs,
give the equal pair opposite signs. The third signed entry can
be neither of them. At rank at least two this leaves only three
equal nonzero singular values. Consequently the coupling is
\(tR\) with \(R\in SO(3)\), allowing \(t<0\).

At an axial endpoint with nonzero correction, the single active
momentum has nonzero angular rate for every nonzero longitudinal
component. The passive argument implies a nonzero similarity
on the transverse plane for a strong link, and orthogonality of
the longitudinal image to that plane. For a weak link the
transverse image vanishes. Thus a strong link can be aligned as
\(\operatorname{diag}(t,t,b)\), with \(t\ne0\). Unless
\(|t|=|b|\), the unique two-dimensional eigenspace of the relevant
Gram matrix is the transverse plane and fixes the other axis
whenever that endpoint is axial.

For aligned axial corrections \(\alpha,\delta\), writing
\(K=u+v\) as in CP4, elimination of the transverse dot product
gives fourth and third coefficients
\[
        t^2-d^2,\qquad 2K\bigl(d(\delta-b)-t^2\bigr),
                  \qquad d=(\alpha+\delta-2b)/2 .
\]
The nonparallel transverse initial vectors can be chosen with
\(K\ne0\), giving a nonconstant real trigonometric \(u\).
Its largest positive frequency rules out any genuine degree
above two. Hence \(d^2=t^2\ne0\) and \(d=\delta-b\), which give
\(\alpha=\delta=b\pm t\). Flipping the transverse frame by a
half-turn chooses \(t=b-\alpha\). This also proves that an
axial and a scalar block cannot be joined by a strong link.

The frame identification is unique, including rank two.
In intrinsic frames write \(B=(tI+\alpha zz^\mathsf T)R\)
where \(R\in SO(3)\) carries the other axial line to this one.
On the transverse plane the two possible signed normalizations
have the same two-dimensional orientation. Thus they dictate
the same image of an oriented longitudinal unit vector under
the proper rotation. The longitudinal entry then fixes
\(t+\alpha\), and therefore \(t\), even when the entry is zero.
For scalar endpoints \(t\) is the real cube root of \(\det B\).

## 3. Nonparallel axes

For opposite signs of \(\alpha,\delta\), the tangent Hessian at
\(x=y=n\) in CP5 has determinant with sign
\(\operatorname{sgn}(\alpha\delta)\). The map
\((u,v)\mapsto(z\cdot u,w\cdot v,u-v)\) on
\(n^\perp\times n^\perp\) has trivial kernel. In these coordinates
the Hessian diagonal is \(\alpha,\delta,-t,-t\). Multiplication
by the two oriented tangent rotations preserves that determinant.
A real matrix of negative determinant has a nonzero real
eigenvalue. The tangent subspace is invariant under the full
linearization, so the obstruction applies.

For equal signs of the nonzero corrections let
\(r=\sqrt{\alpha/\delta}\) and take the complex null vectors of
CP5. With the bilinear dot product their contraction is
\[
 x\cdot y/r=\cos\theta(1-\cos u\cos v)-\sin u\sin v
                 +\mathrm i\sin\theta(\cos u-\cos v)
            =2(C\sin P-\mathrm iS\sin Q)^2.
\]
For \(H=C\sin P-\mathrm iS\sin Q\) the two derivatives are
\(2H(C\cos P-\mathrm i S\cos Q)\) and
\(2H(-C\cos P-\mathrm i S\cos Q)\). The prescribed \(H\) is
nonzero and either real or imaginary. In particular \(H\)
cannot be any of \(\pm C\pm\mathrm iS\) since \(C,S>0\).
For \(r\ne1\) the squared equation in \(X=C\sin P\) has leading
coefficient \(-4r\) after moving its right side to the left.
A root exists over \(\mathbb C\) and gives both required sines.
They are realizable by complex angles using the quadratic for
their nonzero exponentials. Cosine signs restore the unsquared
equation. Neither cosine vanishes since that would force both
to vanish and give one of the excluded \(H\)'s. Then
\(f_v=-4rH C\cos P/(r-1)\ne0\). At \(r=1\) take \(\sin P=1\),
with nonzero \(\cos Q\) by the same exclusion.

The fields are perpendicular to their null vectors because
\(tr f=-\alpha=-\delta r^2\). For nonzero null \(x\), the cross
product with any perpendicular vector lies on \(\mathbb C x\).
If the vectors are independent they span \(x^\perp\), and otherwise
the product is zero. Projecting the two products to \(z,w\) and
using \(x\cdot z=1,\ y\cdot w=r\) gives the multipliers
\(tr f_u,t f_v\). Their equality and nonvanishing give exactly the
forbidden rational pole by quadratic homogeneity. This eliminates
the remaining equal-singular-value alternative.

## 4. Triangles, paths and phase consistency

For the aligned pair, put \(m=x+y\). At \(m\perp z\) there is
no common axial rotation, so \(x\) rotates around fixed \(m\) at
nonzero frequency. Taking its longitudinal part zero gives the
passive test (CP5) with constant part \(Qm\). All nonzero horizontal
\(m\) are allowed because \(x,y\) are unconstrained initial
momenta. For every horizontal unit vector \(u\) the map \(D=P-Q\)
sends \(z,u\) to orthogonal vectors of equal length, possibly zero.
Thus \(D^\mathsf T D=cI\) by polarization. If the two links are
weak then their difference has rank at most two and \(D=0\).

If \(D\ne0\), \(Qm\) is proportional to \(Dm\) throughout the
horizontal plane. The proportionality is constant by linearity,
testing a basis and its sum. With the aligned strong
\(P=pI+\alpha zz^\mathsf T\), \(p\ne0\), this forces \(D\) and
\(Q\) to act as scalars on that plane, since a multiplier of
\(-1\) would annihilate \(P\) there. Conformality of \(D\)
then gives invariance of the axis as well. The common change of
frame in CP6 is legitimate. Its constant field after removing the
pair rotation is \((Q-\alpha zz^\mathsf T)m\). Testing arbitrary
nonzero \(m\) makes \(Q-\alpha zz^\mathsf T\) proportional to
\(D\) on the full space. Thus (CP6) follows, including when that
link is weak. The case \(D=0\) gives (CP6) directly. If
\(\alpha=0\), all \(m\) can be used from the outset.

On an isotropic triangle write \(U=x_1\cdot x_2,\ V=x_1\cdot x_3\),
\(W=x_2\cdot x_3,\ \tau=x_1\cdot(x_2\times x_3)\). Their derivatives
are \(\tau\) times
\((t_{23}-t_{13},\,t_{12}-t_{23},\,t_{13}-t_{12})\).
When all coefficients differ, take initial \(\tau\ne0\).
Both \(V,W\) are affine in \(U\) with nonzero slopes. The
\(2UVW\) term of the Gram determinant gives a nonzero cubic
coefficient in \((\dot U)^2\), forbidden by finite frequencies.

For a four-vertex path the diagonal links are weak, so the two
adjacent triangles force all path coefficients to agree. Applying
the weak-link equality to the last strong edge viewed from the
first vertex fixes the remaining weak map as the common axial
tensor. In (CP7), with \(s=(1,-1,-1,1)\), the path matrix before
multiplication by \(\mathrm i t\) acts in the reversal-even and
reversal-odd planes \((u,v,\pm v,\pm u)\) respectively as
\[
            \begin{pmatrix}1&1\\-1&-1\end{pmatrix},
       \qquad\begin{pmatrix}1&1\\-1&1\end{pmatrix}.
\]
The latter has eigenvalues \(1\pm\mathrm i\). Its plane has
zero sum, so adding a common complete-graph interaction does not
affect the obstruction. The common axial contribution vanishes
on these transverse variations since \(\sum s_i=0\).
All outside momenta may be zero, an invariant subspace of the
Euler system. Thus these are eigenvalues of a restriction of the
full linearization.

For the chordless four-cycle, after three identifications the last
rotation \(R\) must satisfy \(Rz=z\) when \(\alpha\ne0\): comparing
the two transported weak diagonals gives
\(\alpha zz^\mathsf T R=\alpha zz^\mathsf T\) up to using the
inverse rotation. This sign argument still works if the strong
map has rank two. When \(\alpha=0\) choose a rotation axis.
With \(s=(1,1,-1,-1)\) the signed sum of the two neighbors of
each vertex is zero and all axial terms drop out as above.
In the alternating vertex order the squared off-diagonal block
in CP7 is
\[
        SPSP^*=
         \begin{pmatrix}
             0&1-e^{\mathrm i\theta}\\
             e^{-\mathrm i\theta}-1&0
         \end{pmatrix}.
\]
It has eigenvalues \(\pm\mathrm i|1-e^{\mathrm i\theta}|\).
For a nontrivial rotation the original transverse matrix cannot
have purely imaginary spectrum. This excludes all nonidentity
holonomy on such cycles. Every chordless cycle of length at least
five contains an induced four-vertex path. Splitting at a chord
preserves the identity of the ordered transport products, even
for noncommuting rotations, by cancellation of the chord and
its inverse. Thus the global spanning-tree alignment is valid.

## 5. Laminar graph, external maps and realization

On an induced four-vertex path of a single color, the two triangles
containing the long diagonal and one path edge each force the other
three edges to have one common color. The complete-graph variant
of the preceding path computation excludes this. Three distinct
colors on a triangle are impossible, including when only one
strong edge occurs since the other two colors are then both zero.

In every induced complete colored subgraph on at least two
vertices, a largest connected monochromatic component must span.
Indeed an exterior vertex sees the component in colors different
from the component color, hence in a single color as it follows
the connected edges. This would enlarge the maximum. The spanning
monochromatic graph is connected and induced-path-free on four
vertices, so its complement is disconnected. The induction in
CP8 proves this: a leaf of a spanning tree may be deleted while
preserving connectivity. If reattaching it connected the complement
then there would be a mixed component and a second component
containing a nonneighbor in the original graph. Consecutive
oppositely classified vertices on a complement path in the mixed
component and that nonneighbor give exactly the forbidden induced
path through the deleted vertex. The case of two vertices starts
the induction. Repeating the complement splits yields nested sets
with cross edges constant at each split. Summing differences of
successive node colors through the least common ancestor gives
the edge color itself. The factor two is exactly the cross term
in \(|X_S|^2\). Singleton terms absorb all diagonal changes.

Between strong components all links are weak, hence constant on
either component by propagation of (CP5) and transposition. At
\(k=0\), constancy of the torus velocity for a single active
axial momentum forces every column of its torus map to be
longitudinal. Testing the velocity on a strong pair eliminates
the axial contribution for that reason and gives
\(t(C_i-C_j)^\mathsf T(x\times y)=0\) for arbitrary \(x,y\),
so the torus map too is constant on the component. At scalar
representatives with some \(C_i k\ne0\), varying the initial
\(x_i\) forces every column to annihilate the plane transverse
to \(C_i k\). All weak incident links must annihilate it by the
passive test. When there is no torus column, hold one external
neighbor's momentum parallel to the nonzero incident axis there.
It stays fixed since its own diagonal is scalar or aligned. The
first representative can then rotate on any circle about its
corresponding axis. At a different passive neighbor all other
contributions to the field are constant. The rotating rank-one
part must vanish by §2. This aligns all remaining links, including
the cases of singleton strong components.

On the constructive side, the nested squares refine to a binary
forest with coefficients zero on added nodes. It is precisely
[CT1](review-triaxial.md), since the symmetric form on the total
axial weights and torus momenta is unrestricted subject to total
positivity. The node, opposite-weight and torus labels have
dimension \(3p+q\). The marked band has bounded multiplication
displacement there. [Descent](descent.md) applies to a finite free
isometric quotient because pullback preserves normalized measure
and intertwines heat. The lower bound on the quotient needs only
a full-rank patch of gradient expressions: their monomials through
degree \(m\) have dimension \(\binom{m+3p+q}{3p+q}\) because
their joint image contains an open set. Their mark cost grows
at most linearly in \(m\), so the constant-root propagated-space
bound and packing give the stated lower dimension. This uses
the propagated-space estimate itself rather than a sum of
individual ranks at the constant, which would only count energies.

The explicit geodesic product in CP9 also checks out. The nested
rotations preserve the total of every containing node, so ordering
the factors from smaller nodes to larger ones leaves the generator
at each successive node equal to its initial value. The final
axial and torus arguments are also preserved. Each matrix factor
is unitary with generator linear in the initial momenta. Its
differential costs \(O(|t|)\) by the integral derivative formula,
including at vanishing generator. The finite product and the
corresponding momentum rotations thus have the stated
\(O(1+|t|)\) bound.

## 6. A scalar and a finite determinantal criterion

Write \(\mathcal A\) for the full cometric matrix of (CP1),
\(P=(x_1,\ldots,x_p,k)\) for the momenta and \(g\) for the
initial group point. Use Cartesian quaternion coordinates and
torus phases \(\zeta_j\in S^1\). Define the real function
\[
              f(g)=\sum_{i=1}^p\operatorname{Re}g_i+
                         \sum_{j=1}^q\operatorname{Re}\zeta_j .
\]
Let \(V_{\mathcal A}\) be the polynomial vector field of (CP2)
including the torus velocity, acting by differentiation. In these
coordinates it is linear in \(\mathcal A\). Put
\[
 W_N(h;g,P,\mathcal A)=
    \det\big((V_{\mathcal A}^{\,r+s}h)(g,P)\big)_{0\le r,s\le N}.
                                                                   \tag{CF1}
\]
The group coordinates are kept as arguments in this expression.

**Theorem CF.** For \(3p+q>0\), set \(N=p\,2^{p+1}+2q\).
The following conditions are equivalent.

1. The cometric has the laminar description in CP1.
2. The function \(f\) restricts to a finite trigonometric sum on
   a set of initial conditions of positive Haar times Lebesgue
   measure. One may use positive surface measure on a fixed
   positive energy shell in place of Lebesgue measure.
3. \(W_N(f;g,P,\mathcal A)\) vanishes identically on
   \(G\times\mathbb R^{3p+q}\).
4. The nonnegative homogeneous polynomial
   \[
     \mathcal P_N(\mathcal A)=
       \int_{G\times S^{3p+q-1}} W_N(f;g,P,\mathcal A)^2
                                          \,dg\,dS(P)             \tag{CF2}
   \]
   vanishes. Here the momentum sphere is Euclidean and fixed
   independently of the cometric.

The scalar is tested upstairs and need not descend to a given
quotient. Under the hypotheses of CP these conditions are also
equivalent to finite placement downstairs.

**Proof.** In the product formula of CP9 each quaternion factor
in a fixed sphere coordinate contributes at most two frequencies.
A chain of strictly nested subsets containing a given leaf has
length at most \(p\). Append the total axial exponential to get
at most \(2^{p+1}\) terms in that real coordinate, since the
frequency set of the product is closed under negation. A torus
real coordinate has at most two. Thus condition 1 gives 2 and
3 by the rank bound for derivatives of a sum of exponentials.

For any of these linear coordinate functions \(h\), including
the sum \(f\), the entry \(V_{\mathcal A}^{d}h\) is polynomial
and homogeneous of degree \(d\) separately in \(P\) and in
\(\mathcal A\). The velocity part multiplies by a term linear
in \(P\), and the Euler part differentiates once in momentum
and multiplies by a quadratic. Every term of (CF1) has degree
\(N(N+1)\) separately in both variables. Consequently (CF2)
is a polynomial homogeneous of degree \(2N(N+1)\) in the
cometric entries, possibly identically zero. Its zero condition
is equivalent to 3 by continuity, full support and momentum
homogeneity.

Assume 2. For some integer \(l\) the polynomial
\(W_l(f;g,P,\mathcal A)\) vanishes on a positive-measure set.
Indeed the union of these countably many zero sets contains
every initial datum in 2, by the elementary exponential rank
bound. The same conclusion in the ambient product follows
from shell data by radial homogeneity. A polynomial restricted
to a product of round spheres and Euclidean spaces that vanishes
on a positive-measure set vanishes identically. In stereographic
charts clear the denominators and apply the polynomial zero-set
property by Fubini, then use density of the chart. Thus \(W_l\)
vanishes identically. Condition 3 gives the same conclusion
with \(l=N\).

At every point of every geodesic this determinant is precisely
the Wronskian of \(u,u',\ldots,u^{(l)}\), where
\(u(t)=f(g(t))\). All functions are analytic since the vector
field is polynomial. The identically zero Wronskian implies a
constant linear dependence. Indeed independent analytic germs
admit a basis of distinct vanishing orders by elimination of
their Taylor coefficients. The first Wronskian coefficient in
that basis is the nonzero Vandermonde determinant of the orders
times the product of the leading coefficients. Analytic continuation
gives the dependence on the entire real line.

It follows that \(u\) solves a nonzero constant-coefficient linear
equation of order at most \(l\). Its boundedness in both time
directions forces a trigonometric sum of at most \(l\) terms.
For example, the translates span a finite-dimensional space of
bounded functions in the uniform norm, on which translation is
a continuous group of linear isometries. Averaging an inner
product over its compact closure gives simultaneous unitary
diagonalization. Continuity here also follows directly from the
finite-dimensional differential equation, using initial jets.

Left translations preserve geodesics upstairs. The linear span
of left translates of \(f\) contains every coordinate separately:
compare with translation by \(-1\) in just one factor and divide
the difference by two. Further independent unit quaternion or
circle translations yield all four or both real coordinates.
Hence every group coordinate has uniformly bounded finite
frequency count on every geodesic. The necessity proof of CP
now gives 1. This establishes the equivalence without needing a
separate uniformity theorem for these particular group observables.
\(\square\)

The Wronskian step also applies to the real and imaginary parts
of any fixed polynomial probe. Recovering the group coordinates
requires a sufficiently rich span of translates, supplied here
by the specified scalar. Neither its orbit values nor any
derivatives of it are assumed available from the measured band
on a quotient.

## 7. Four spheres suffice, with a jet bound independent of dimension

For sphere indices \(I\) and torus indices \(J\), let
\(\mathcal A_{I,J}\) denote the principal submatrix retaining
the full three coordinates of each selected sphere and each
selected torus coordinate. The resulting positive form is a
cometric on the smaller product. This is a compression of the
**cometric** in momenta, not a claim that a chosen subgroup is
totally geodesic for the original metric.

**Theorem CL.** Condition 1 of Theorem CF holds if and only if it
holds on every nonempty compression with one of the following
numbers of factors, allowing smaller numbers in each argument:
\[
                         (4,0),\quad (2,1),\quad (1,2).             \tag{CL1}
\]
Purely toral compressions may be omitted. In particular there is
a nonnegative polynomial of homogeneous degree \(2112\), formed
from geodesic derivatives through order **64** on products with
at most four factors, whose zero locus inside the positive cone
is the full finite-placement class of CP. The derivative bound is
sufficient and no optimality is asserted for it.

**Proof.** On compression each node square becomes the square of
the sum over its intersection with \(I\). Empty nodes disappear,
coincident nodes combine, and the other nodes remain laminar.
Each block's axial coordinate restricts to the corresponding
total over the remaining leaves of the block. Restricting the
terminal quadratic form accordingly proves necessity.

Conversely, examine the sphere-only calculations of CP. A single
diagonal, a normalized strong edge and the weak-endpoint test
use at most two spheres. Triangle consistency, equality of two
outgoing weak maps from an aligned strong edge, and the exclusion
of three colors use at most three. The induced path and cycle
tests, including the two-color test with all edges present, use
at most four. The tests legitimately apply using only these
compressions: set all other momenta to zero. They remain zero,
and both the Euler equations and the reconstruction equations
for the retained factors coincide with the compressed equations.
A passive sphere whose reconstruction is tested is included
among the retained factors. Each such compression has the
frequency property by CP9. Thus the same exclusions and
identifications hold, with no choice of unrelated frames
between compressions, because the proper rotations for strong
edges are unique as checked in §2. All subsequent alignment
along paths and the laminar tree decomposition are graph
arguments.

It remains to check the terminal axial directions. A single
torus column at a nonzero axial correction is constrained by the
one-sphere test. Along every strong edge the two occurrences
of any one torus column are equal in aligned frames by the
two-sphere one-torus calculation in §5. At any scalar endpoint,
two torus columns must be parallel by the one-sphere two-torus
test. One torus column and one incident weak map use two spheres
and one torus coordinate. When no column is present, aligning
two nonzero incident weak directions uses three spheres without
a torus, including the passive neighbor. These tests cover all
remaining requirements of CP8. No relation is required between
distinct entries of the pure torus quadratic form beyond total
positivity. This proves (CL1).

For every indicated compression and each individual scalar
coordinate \(\operatorname{Re}g_i\) or
\(\operatorname{Re}\zeta_j\) on that compression use (CF2)
with \(N=32=2^{4+1}\) and that coordinate in place of \(f\).
Sum all resulting nonnegative polynomials. In a permitted
compression every tested scalar has at most 32 frequencies by
the individual bounds in §6. Conversely if the sum vanishes,
each individual Wronskian vanishes, giving finite frequencies
along every geodesic. Their translates again span all the
coordinates, so the compression satisfies CP. The full sum
has degree \(2\cdot32\cdot33=2112\), and its largest derivative
index is \(2\cdot32=64\). Spherical integrations are of fixed
polynomials against fixed probability measures. Equivalently,
expand the squares and use the ordinary monomial moments of
unit spheres. For the purely toral case the zero polynomial
suffices. \(\square\)

**Sharpness of the support sizes.** Four sphere factors cannot
in general be replaced by three. Take the isotropic four-vertex
path with nonzero equal edge coefficient and a sufficiently
large scalar diagonal on every sphere. Every three-vertex
compression is laminar: its binary colors have at least two
equal edges, and the third is accounted for by a pair node.
The four-vertex compression fails the path test. Likewise two
torus coordinates cannot be replaced by one: one scalar sphere
with two linearly independent torus columns passes every
one-column test and fails the two-column condition. Finally a
strong isotropic pair of spheres with a nonzero torus column
on only one sphere passes the pure sphere and single-sphere
tests, but fails aligned equality on the pair. In each example
one may choose all diagonal scalar coefficients large enough
for strict positive definiteness.
