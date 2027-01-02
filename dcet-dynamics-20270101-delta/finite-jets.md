# Quaternionic spheres, Hopf quotients and a finite test on the fiber

Let
\[
 Y=\prod_{i=1}^r S^{4m_i-1}\times\mathbb T^q,\qquad
 G=\prod_i Sp(m_i)\times\mathbb T^q,\qquad
 H=Sp(1)^r\times\mathbb T^q,\qquad X=Y/K ,
\]
where \(m_i\ge1\) and \(K\) is any closed connected subgroup of
\(H\). The spheres are unit vectors in quaternionic column spaces.
The group \(G\) acts on the left and \(H\) acts freely on the right
by scalar multiplication on each sphere and translations of the
torus. The actions commute. Consider **all** \(G\)-invariant
Riemannian metrics on \(X\), and allow a further finite free
isometric quotient for the actual measurements. Write
\[
                   d=\sum_i(4m_i-1)+q-\dim K.
\]
Omit point factors. All placement statements use the two directed
minima of [realization §1](realization.md), with the mixed positive
gaps, common spacing and jump bound, bounded marks and indicated
concentration in the stationary-word model. Require a complete
finite band whose gradient algebra has full differential rank
somewhere, as in [SR](sumrank.md).

**Theorem HJ.** Both minima are \(d\) if the vertical cometric
on the homogeneous fiber \(H/K\) has the laminar form of §1.
Otherwise both are infinite. The horizontal factors have arbitrary
positive scales. Equivalently, every representative function on
\(H/K\) is a finite trigonometric sum along every fiber geodesic.
A finite polynomial test of this last condition, including an
explicit derivative bound, is given in §8.

In particular the standard quaternionic projective space
\(S^{4m-1}/Sp(1)=\mathbb H P^{m-1}\) has sharp minimum \(4m-4\)
at every scale of its metric. On
\(S^{4m-1}/U(1)=\mathbb C P^{2m-1}\) every \(Sp(m)\)-invariant metric
has minimum \(4m-2\). On \(S^{4m-1}\) the minimum is \(4m-1\)
exactly when the three vertical eigenvalues have a repetition.
The theorem also applies to diagonal quotients across different
spheres and to subtori with repeated or dependent weights.

## 1. The decision rule

Write the momenta of the unit-quaternion factors as
\(x_i\in\mathbb R^3\), with
bracket twice the cross product. They have unrestricted length.
Use a fixed Euclidean identification of the torus algebra and
its dual. The vertical form is a positive
\(\operatorname{Ad}_K\)-invariant quadratic form on
\(\mathfrak k^\perp\subset\mathfrak h\) for the product invariant
inner product.

After independent oriented rotations in the sphere factors,
\(K\) is a product of diagonal \(Sp(1)\)'s on disjoint sets
\(D\) of indices, and a torus \(A\) on the remaining factors
and the original torus. Indeed the Lie algebra of a compact
connected group splits as its center and compact simple ideals.
Any simple ideal with a nontrivial projection to a sphere factor
maps isomorphically onto \(\mathfrak{sp}(1)\), since a proper
subalgebra there has dimension at most one. Nothing commuting
with that image has a nonzero projection there. Each identification
is a proper rotation. Integrating the subalgebras gives the
asserted direct product by connectedness and disjoint supports.

On a diagonal block \(D\) the dual constraint is
\(\sum_{i\in D}x_i=0\). There are no cross terms with any other
block, by the independent adjoint action. Choose one reference
index \(o_D\in D\) and eliminate its momentum. The rule on the
remaining variables in \(D\) is an arbitrary real linear combination
of squares
\[
                |X_S|^2,\qquad X_S=\sum_{i\in S}x_i,
\]
where the nonempty sets \(S\subset D\setminus\{o_D\}\) are
pairwise nested or disjoint, including singletons. For a
one-element block the contribution is zero.

For the torus quotient, write \(Z\) for the remaining sphere
indices on which \(A\) acts trivially, and \(I\) for those with
nonzero weights \(\lambda_i\in\mathfrak a^*\). Choose oriented
frames with the action about the third direction \(z\), reversing
the direction where needed so that weights equal up to sign
are equal. Write \(x_i=(\xi_i,u_i)\in\mathbb C\oplus\mathbb R\)
on \(I\), with \(u_i=z\cdot x_i\). Let \(k\in\mathbb R^q\) be
the torus momenta and \(L\) the projection of \(\mathfrak a\)
to the original torus algebra. The remaining dual constraint is
\[
              \sum_{i\in I}\lambda_i u_i+L^*k=0 .                \tag{HJ1}
\]
The rule is the sum of the following forms, restricted to (HJ1).

* Partition \(I\) into blocks of equal weight within each block.
  Use any laminar sum of \(|X_S|^2\) within each block, allowing
  independent rotations about \(z\) once in choosing the frames.
* Partition \(Z\) into blocks with arbitrary independent oriented
  frames, and again use laminar sums of \(|X_S|^2\) within them.
* Add an arbitrary quadratic form in \(k\) and one total axial
  coordinate per block: \(z\cdot X_B\) for a block of \(I\)
  and \(z_B\cdot X_B\) with any unit \(z_B\) for a block of \(Z\).

Always include the singletons and permit zero coefficients. The
block roots may also be included with zero coefficients. Only
the full restricted form has to be positive definite. The rule
is existential over finitely many tree shapes and frame rotations.
Below we recover the blocks in \(I\) as the connected components
of the transverse coupling graph, and those in \(Z\) by
[Theorem CP](couplings.md).

## 2. Why the fiber is decisive

At the point of \(Y\) with each quaternionic column the first
coordinate vector, the isotropy on \(X\) includes each
\(Sp(m_i-1)\) and the group \(K\) acting on the first coordinates
and torus. The tangent splits into the horizontal
\(\mathbb H^{m_i-1}\)'s and the vertical \(\mathfrak h/\mathfrak k\).
Each nonzero horizontal summand has a separate \(Sp(m_i-1)\)
transitive on its unit sphere and trivial on all other summands.
Thus it has one positive cometric scale \(a_i\) and no mixed
terms. For absent horizontal summands choose arbitrary positive
\(a_i\) for notation. The vertical cometric is precisely the
invariant form above.

The embedded fiber \(H/K\) over the first quaternionic lines
is totally geodesic. It is fixed pointwise by the product of
the \(Sp(m_i-1)\)'s. Along the fiber the fixed tangent subspace
is exactly the vertical one. By the equivariance of the local
exponential map the fiber is locally the fixed set, which
proves total geodesy by uniqueness of geodesics.
Its metric is left \(H\)-invariant by the first-coordinate
subgroups of \(G\).

A finite placement gives a full-rank list of finite spectral
gradient expressions with trigonometric restrictions along
all geodesics by [SR](sumrank.md). Lift to \(X\). The span of
all left \(G\)-translates is finite dimensional since the
isometries preserve each eigenspace. Its evaluation map is
immersive everywhere by transitivity. Restrict to the indicated
totally geodesic fiber and take a basis of the restrictions.
This gives an \(H\)-equivariant immersion
\(F:H/K\to\mathbb R^b\) with an orthogonal target action, still
trigonometric along every fiber geodesic.

**Lemma HQ (Fourier lift on homogeneous spaces).** For a compact
connected Lie group \(H\), closed subgroup \(K\), and such an
equivariant immersion, any continuous path on which \(F\) is
a finite trigonometric sum has the same property for every
representative function on \(H/K\). Here representative means
a finite sum of matrix coefficients on \(H\) invariant under
the right \(K\)-action.

To see this let \(K'\) stabilize \(F(1K)\). The inclusion
\(K\subset K'\) has finite index by immersion, and the map to
the embedded orbit is a finite covering. Every representative
function on \(H/K'\) is polynomial in \(F\): project the dense
polynomial algebra to the finite-dimensional sum of its required
left types, which preserves the polynomial spaces of each bounded
degree by orthogonal decomposition. Use a free integer basis of
the group of path frequencies to extend the signal to a
trigonometric polynomial on a torus. Its image lies on the
orbit by density. Precompose by multiplication by \([K':K]!\)
to kill monodromy, yielding a smooth lift \(b\) to \(H/K\)
matching the initial path after time frequencies are divided
by that integer.

For a real point \(y\) of the embedded orbit put
\(U_y:v\mapsto d\rho(v)y\) for the Lie algebra action. Its
nonzero singular values are constant over that orbit, by
equivariance and an invariant inner product on \(\mathfrak h\).
Thus \(U_y^\dagger=U_y^*P(U_yU_y^*)\) for one polynomial \(P\)
interpolating the reciprocals on the nonzero squared singular
values and zero at zero. Along each angle, the infinitesimal
action of \(U_y^\dagger\partial y\) gives the velocity of \(b\),
since it gives the correct velocity on the embedded orbit and
the covering is locally a diffeomorphism. The acting element
is trigonometric polynomial in the angles. A vector of left
translates of a representative function evaluated at \(b\)
therefore satisfies a linear system with entire coefficients
in each angle separately. Its entries extend to entire periodic
functions of that angle.

For a given representative function \(f\) the monic polynomial
\[
             \prod_{aK\in K'/K}\bigl(w-f(gaK)\bigr)
\]
has representative coefficients on \(H/K'\), since right
\(K'\) permutes the factors. They are polynomial in \(F\).
After substitution they bound the entire continuation of
\(f(b)\) by \(C e^{N|\operatorname{Im}\theta|}\) for a fixed
\(N\) in each varying angle. Contour translation of Fourier
coefficients gives finite support in each angle just as in
[FL](review-triaxial.md). This proves HQ and hence the
necessity of the geodesic condition in HJ.

## 3. Reduction of the vertical form

On a diagonal block \(D\), fixing the reference coordinate to
one identifies the quotient with \(Sp(1)^{|D|-1}\) by the ratios
\(g_i g_{o_D}^{-1}\). The metric is left invariant and invariant
under simultaneous right rotations. The reduced cometric uses
exactly the elimination in §1. Its pair maps and diagonals are
scalar by the common adjoint action. The coordinate functions
in these ratios are representative. The geodesic criterion of
[CP9](couplings.md) applies and gives the stated laminar
isotropic form: every nonzero link is strong with identity
frame identification and the scalar diagonals have no axial
corrections. We can now omit these independent factors.

On the remaining \(H/A\) the most general invariant vertical
form is
\[
 \sum_{i\in I} a_i' |x_i|^2+
   2\sum_{\substack{i<j\in I\\\lambda_i=\lambda_j}}
                  \operatorname{Re}(\bar\xi_i b_{ij}\xi_j)
                 +C((u_i)_{i\in I},k,(x_h)_{h\in Z}),             \tag{HJ2}
\]
where \(b_{ji}=\bar b_{ij}\) and \(C\) is quadratic on (HJ1)
with the unrestricted \(Z\) variables. This follows by the
real character decomposition for \(A\). A nonzero weight plane
has scalar diagonal and the intertwiners for equal weights are
complex scalars. The axial diagonal corrections are absorbed
in \(C\). We use \(C(v,w)\) for its symmetric polarization
and \(C(v)=C(v,v)\).

For computations choose any invariant quadratic extension of
(HJ2) to all momenta. Put \(U_i\) equal to the \(i\)-th sphere
component of its symmetric linear operator applied to the
momenta. With the normalization of (CP2) we may use
\[
     \dot x_i=x_i\times U_i,\qquad
     \dot g_i=\tfrac12 g_i\mathbf U_i,\qquad
     \dot k=0 .                                                    \tag{HJ3}
\]
Here \(\mathbf U_i\) is the imaginary quaternion matrix.
Torus velocities are the corresponding half-rates. To justify
the extension freedom, a positive invariant extension preserving
the vertical and horizontal splitting for \(H\to H/A\) gives
the ordinary horizontal geodesic lift. The annihilator (HJ1)
is preserved by Euler evolution by invariance under right \(A\).
Any difference of two extensions sends the annihilator into
\(\mathfrak a\) since the restricted quadratic forms agree.
Its contribution to the group and body equations is exactly
the infinitesimal right \(A\)-action and the matching inverse
adjoint action on momentum. It changes only the lift, even
for an extension indefinite off the annihilator. Equivalently
one may change by a time-dependent right \(A\)-rotation and
subtract its angular rate from the field in the rotating
frame as in CP3. Spatial momenta
\(P_i=\operatorname{Ad}_{g_i}x_i\) stay constant. In particular
\[
                      u_i=P_i\cdot\operatorname{Ad}_{g_i}z         \tag{HJ4}
\]
is trigonometric by the quotient condition. So are \(x_h\)
for \(h\in Z\) and \(x_i\cdot x_j\) for equal weights:
substitute the fixed \(P_i\)'s, giving invariant matrix
coefficients.

The frequency counts for any fixed representative function
may be bounded uniformly over these geodesics. The polynomial
Euler equations on a fixed extension show that every initial
derivative of a representative matrix polynomial is polynomial
in the group coordinates and initial momenta. For the functions
used here it is enough to use the entries of the indicated
quaternions, adjoint matrices and their products whenever
invariant. For such a function the initial derivative Wronskians
(CF1) of varying orders have zero sets covering all initial data,
so one vanishes on a positive-measure set. It vanishes identically
by sphere charts and polynomiality on the linear constraint.
Thus the Wronskian of a fixed list of consecutive derivatives
vanishes identically in time on every orbit. Analyticity gives
a constant-coefficient equation and boundedness a trigonometric
sum with uniformly bounded term count, as in
[CF](review-CP.md). Multiplication by coefficients depending on
the initial data, as in (HJ4), still gives a uniform term count
for a fixed finite list.

## 4. Recovering the missing phase on a neutral pair

Within a fixed nonzero weight class let \(e_i\) denote the axial
basis of its \(u\)-coordinates, and set, even for missing links,
\[
                t_{ij}=-\tfrac12 C(e_i-e_j).
                                                                    \tag{HJ5}
\]
The difference lies in the annihilator. Call an edge present
when \(b_{ij}\ne0\). On an active pair \(i,j\) set all remaining
momenta zero and \(u_i=u,\ u_j=-u\). This is an invariant choice
because other sphere momenta stay zero and (HJ1) persists.
Rotate the transverse frame to make \(b_{ij}\) real, temporarily
denoted by \(b\). After dropping scalar length constants,
the conserved half-energy and the axial derivative give
\[
 E=b\,\xi_i\cdot\xi_j-t_{ij}u^2,\qquad
 \dot u^2=b^2(r_i^2-u^2)(r_j^2-u^2)-(E+t_{ij}u^2)^2,               \tag{HJ6}
\]
where \(r_i,r_j\) are the conserved lengths and the dot in
the transverse plane is real. On an edge choose nonparallel
transverse initial vectors. Since \(u\) is trigonometric and
nonconstant, the highest positive frequency forbids a genuine
quartic on the right. Hence \(|b_{ij}|=|t_{ij}|\ne0\).
Align this pair so \(b_{ij}=t_{ij}=t\).

Use an extension of \(C\) and let \(c\) be its associated
symmetric operator applied to \(e_i-e_j\). Then
\(c_i-c_j=-2t\). Put \(\gamma=(c_i+c_j)/2\).
Pass to a frame rotating at rate \(\gamma u\) about the third
axis simultaneously on this weight class. Such a change is
available in \(A\) since the nonzero common weight takes the
value one on some Lie algebra element. It can also rotate
other weight classes or translate torus coordinates, which
does not affect the calculation. The two active fields after
dropping their individual scalar terms are now \(t x_j,t x_i\),
since their axial coefficients are \(-t u,t u\).
Thus in this lift \(m=x_i+x_j\) is a constant horizontal vector,
and \(x_i\) rotates about it by \(\dot x_i=t x_i\times m\).

Let \(k'\) be a different vertex of the same weight, with zero
momentum. The time-dependent frame change might itself fail to
have finite frequencies. Nevertheless the **passive reconstructed
coordinate in this very frame** is trigonometric when \(m\ne0\).
Indeed both vectors
\[
       \operatorname{Ad}_{g_{k'}}z,\qquad
       \operatorname{Ad}_{g_{k'}} m
          =\sum_{l=i,j}\operatorname{Ad}_{g_{k'}g_l^{-1}}P_l
                                                                    \tag{HJ7}
\]
are trigonometric by right \(A\)-invariance, since the weight
is common. The known horizontal \(m\), the vertical \(z\) and
their cross product are a basis. All entries of the adjoint
matrix in this lift are therefore trigonometric. Applying
[FL](review-triaxial.md) to the double covering \(Sp(1)\to SO(3)\)
gives the claim. This phase recovery is needed before applying
the passive test.

Write \(p=b_{k'i}\), \(q'=b_{k'j}\) in the aligned frames and
choose \(x_i\perp m\) of nonzero radius. The passive field
has constant transverse term \(q'm\). Its oscillating terms
are the images of a circle in \(m^\perp\) under the map which
is \(p-q'\) on the complex transverse plane and \(c_{k'}-\gamma\)
on the axial line. The equal-length or zero alternatives of
[CP3](couplings.md) give
\[
    |p-q'|=|c_{k'}-\gamma|
             =|t_{ik'}-t_{jk'}| .                                \tag{HJ8}
\]
The last equality follows by expanding (HJ5). In a triangle
of present edges, the magnitudes of \(p,q'\) are the absolute
values of the respective signed \(t\)'s. Squaring (HJ8) forces
\(p/t_{ik'}=q'/t_{jk'}\). Thus the normalized complex phases
are consistent around every such triangle.

Consider now a length-two path from \(j\) through \(i\) to \(k'\)
with the remaining edge absent. Applying (HJ8) to each of the
two present edges gives either \(t_{jk'}=0\) or
\[
              t_{jk'}=2t_{ik'}=2t_{ij}=2t\ne0 .
\]
The second possibility is impossible. To see this, align the
two transverse edges with their common signed coefficient \(t\).
On a single weight class and \(\sum u_i=0\) the axial form is
exactly \(2\sum_{i<j}t_{ij}u_i u_j\) by (HJ5), since squared
values on all pair differences determine the form by polarization.
Use just these three active spheres and equal momenta at the two
outer vertices \(j,k'\). Their equality persists by the symmetry
of the reduced equations after dropping individual scalar terms.
For clarity, on the three axial variables one may use the
displayed axial form as extension: it agrees with \(C\) on
the intersection with the annihilator, so the two forms extend
jointly by choosing a basis adapted to that intersection.
The same extension observation applies to any selected single
weight class below.

Writing \(u=u_i\), the sum \(x_j+x_{k'}\) has fixed length since
the outer momenta agree, and its axial part is \(-u\).
The three axial coordinates are \(u,-u/2,-u/2\) and their
half-energy is \(-t u^2/2\). Thus (HJ6) applies with the two
spins \(x_i,x_j+x_{k'}\), the transverse coefficient \(t\),
and \(t_{ij}\) in the squared energy term replaced by \(t/2\).
The quartic coefficient is \(3t^2/4\). A nonconstant \(u\)
is available, a contradiction. This proves that all missing
edges at graph distance two have \(t_{jk'}=0\).

## 5. Consistency and external directions

A triangle with at least two present edges can now be treated as
isotropic on the neutral subspace. Its transverse phases align,
and its axial form there is exactly the isotropic one by (HJ5),
including the missing edge when present only as a zero coefficient.
Use zero momenta elsewhere. The three pairwise dot products are
trigonometric by (HJ4) and its accompanying observation. If all
three colors differ, their derivatives are nonzero constant
multiples of the common triple product. Its square is the Gram
determinant, a genuine cubic in any one dot product after eliminating
the other two linearly. Independent initial vectors with neutral
total exist, for example \((1,0,1),(0,1,0),(0,0,-1)\).
The cubic contradicts finite frequencies as in CP6. In particular
a length-two induced path has equal edge coefficients.

The four-vertex tests of [CP7](couplings.md) require one extra
argument on a torus quotient. A transverse linearization eigenvalue
off the imaginary axis is still impossible at the axial equilibria
used there. In fact let \(s_i z\) be the equilibrium momenta with
\(\sum s_i=0\) in a single weight class, and vary their transverse
components by \(\epsilon w_i\). These are allowed initial data
for either real sign of \(\epsilon\). The functions
\[
        \sum_i|\xi_i(t,\epsilon)|^2
                =\sum_i (|x_i(0,\epsilon)|^2-u_i(t,\epsilon)^2)
\]
are trigonometric with uniformly bounded term count by §3.
The transverse linearization for the axial configurations below
is complex linear. For a complex eigenvector \(w\) of eigenvalue
\(\Lambda\), its complex coordinates themselves are real planar
initial variations, so the limit after division by \(\epsilon^2\)
is \(e^{2\operatorname{Re}\Lambda t}\sum_i|w_i|^2\).
The convergence is smooth on compact time intervals by smooth
dependence on initial data. A smooth limit of sums with bounded
term count is killed by a nonzero constant-coefficient differential
polynomial with only imaginary roots: take a subsequence of the
frequencies converging in the extended real line, divide each
divergent factor \(\partial_t-\mathrm i\omega\) by
\(-\mathrm i\omega\), and pass to the limit in the annihilating
equations. Thus \(\operatorname{Re}\Lambda=0\).

In an induced four-vertex path \(1,2,3,4\), the two short chords
have \(t=0\). Applying (HJ8) to edge \(12\) with observer \(4\)
gives \(t_{14}=t_{24}=0\). All three edge coefficients are equal
and phase alignment along the path is possible. The axial
extension on these four variables may be taken to be the
isotropic path form. At \(s=(1,-1,-1,1)\), the transverse
matrix on reversal-odd variations, after removing the factor
\(\mathrm i t\), is
\(\left(\begin{smallmatrix}1&1\\-1&1\end{smallmatrix}\right)\).
Its eigenvalues \(1\pm\mathrm i\) contradict the preceding test.
Adding a common complete-graph isotropic interaction preserves
this calculation on zero-sum variations.

On a chordless four-cycle, the two absent diagonals again have
zero coefficient, and the four present edges agree in signed
coefficient. Align three edges and let \(e^{\mathrm i\theta}\)
be the remaining phase. The axial extension is again given by
the pair coefficients, without phases. For
\(s=(1,1,-1,-1)\), opposite pairs ordered as \(1,3\) and \(2,4\),
the transverse matrix divided by \(\mathrm i t\) has zero diagonal
blocks and off-diagonal blocks \(SP,SP^*\), where
\[
       S=\operatorname{diag}(1,-1),\qquad
       P=\begin{pmatrix}1&e^{\mathrm i\theta}\\1&1\end{pmatrix}
\]
up to conjugating the phase. The square block \(SPSP^*\) has
trace zero and determinant \(|1-e^{\mathrm i\theta}|^2\).
A nonidentity phase would again violate the transverse test.
Every longer chordless cycle contains an induced four-vertex path.
Splitting at chords therefore proves global alignment of all
phases in each transverse component \(B\). Every two nonadjacent
vertices of \(B\) are at distance two by the same path exclusion.
All those missing coefficients \(t_{ij}\) are zero.

Inside \(B\) there is no triangle of three colors. Nor can a
single color induce a four-vertex path: the three complementary
edges would necessarily all have another common color by the two
triangles containing the long diagonal. Apply the complete-graph
variant of the path test above to their difference. Hence
[the elementary tree lemma of LT §3](Lie.md) gives precisely
the required nested isotropic squares, with diagonal scalar
adjustments on singletons.

**External couplings.** Subtract the internal axial contributions
\(2t_{ij}u_i u_j\) within every transverse component from \(C\),
leaving a quadratic form \(C'\). It vanishes on the neutral axial
space of each component by (HJ5). We need its entire polarization
against this neutral space to vanish. Fix a present edge \(ij\)
and \(v=e_i-e_j\). In the two-spin experiment (HJ6), every
\(h\in Z\) is passive. Its field is a constant vector times the
nonconstant zero-mean sinusoid \(u(t)\) of §4, since the common
rotation of the weight class does not act on \(h\). The group
coordinate of \(h\) is already representative on \(H/A\).
The passive field restriction CP3 forces that vector to be
zero. This proves \(C'(v,x_h)=0\) for every direction at \(h\).

Now fix any permissible axial and torus data, keeping all
unrestricted \(Z\)-momenta zero. Within \(B\) transfer the
entire axial sum to \(i,j\) and set all other momenta in
\(B\) to zero. This preserves (HJ1) and \(C'(v,\cdot)\) by
polarization on the neutral subspace. Outside \(B\) take only
axial and torus momenta. They stay fixed: there are no transverse
links to \(B\) and the \(Z\)-momenta are zero. In the pair let
\(u_i=u,\ u_j=K_0-u\). The half-energy, apart from constants,
has the form
\[
          E=t\bigl(\xi_i\cdot\xi_j+u(K_0-u)\bigr)+b u ,
\]
where \(b=C'(v,\cdot)\) evaluated on the fixed axial and torus
data. This is linear in the residual part since \(C'(v)=0\).
Eliminating the dot product yields
\[
 \dot u^2=t^2(r_i^2-u^2)(r_j^2-(K_0-u)^2)
                   -(E-tu(K_0-u)-bu)^2 .
\]
Its cubic coefficient is \(2tb\). Arbitrary nonparallel
transverse components are allowed, so \(b=0\). The differences
along edges span each component's neutral subspace. Consequently
\(C'\) factors through the component totals, \(k\) and the
unrestricted \(Z\)-momenta.

Finally consider just axial directions of \(I\), all torus
directions and the factors indexed by \(Z\). They form a totally
geodesic homogeneous subspace
\[
              Sp(1)^{|Z|}\times(\mathbb T^{|I|+q}/A)
\]
of \(H/A\). One can see this directly in (HJ3): the omitted
transverse variables stay zero, the axial momenta are fixed
and the velocities stay in the indicated subgroup. The tangent
cometric is the restriction to these variables by the invariant
orthogonal splitting. All its quaternion coordinates and all
characters on the torus quotient are restrictions of representative
functions. For the latter assertion use monomials in complex
components of the unit quaternions and their conjugates with the
specified invariant torus weight, nonzero on the axial torus.
The classification [CP](couplings.md) therefore applies to this
product. It gives the asserted laminar and axial form on \(Z\)
with arbitrary quadratic coupling to the torus variables.
Subtracting the pure axial and torus restriction does not alter
the spin terms or their mixed coefficients. The mixed coefficients
already factor through the component totals by the preceding
argument, so their extension to those totals can still use the
same one axis per \(Z\)-block. Linear forms on the permitted
totals extend to the ambient total space. This proves the decision
rule of §1.

## 6. Explicit sparse labels on the product of spheres

We now construct the directed realization in dimension \(d\)
for every form of §1. This also proves sufficiency without any
branching assumption about the groups \(Sp(m_i)\).

Equip \(Y\) with its product round probability. For each sphere
let \(L_i^{\rm rd}\) denote the nonnegative round Laplacian
and \(J_i\) the three self-adjoint infinitesimal operators of
right unit-quaternion multiplication, normalized on the round
unit \(S^3\). Write \(J_i^2\) for their sum of squares and \(D_k\)
for the commuting torus generators. If \(\mathcal V\) is the
laminar formula of §1 extended off the constraints by that same
formula, consider on right-\(K\)-invariant functions
\[
        \sum_i a_i (L_i^{\rm rd}-J_i^2)
                        +\mathcal V(J,D_k).                       \tag{HJ9}
\]
For diagonal blocks use the formula on the nonreference factors.
Those terms commute with simultaneous right \(Sp(1)\). In the
torus case the sums of spins within a block transform by the
same axial rotation, so all terms commute with \(K\). The operator
(HJ9) is the Laplacian on \(X\) by the quadratic form identity.
In fact the three infinitesimal directions of the Hopf action
are round orthonormal at every point of a sphere and are
divergence free. Subtracting \(J_i^2\) removes exactly the
vertical energy. Applying \(\mathcal V\) to the remaining
derivatives gives the desired vertical cometric since the
differentials annihilate \(\mathfrak k\) along that right action.
Integration uses the correct normalized measure because the
pushforward is the unique \(G\)-invariant probability. This
argument makes no positivity assumption on the extension away
from the constraint space.

Here is a joint orthonormal basis for (HJ9), first over the
complex numbers.

**Radial labels.** View the \(m_i\) entries of a quaternionic
column as individual \(\mathbb R^4\)'s, and take a binary tree
joining them. At a leaf use ordinary \(S^3\) harmonics of degree
\(l\). At a node joining spaces of dimensions \(a,b\) with
already chosen homogeneous harmonic polynomials \(P,Q\) of
degrees \(u,v\), one gets exactly one radial choice for each
output degree \(u+v+2j\), \(j\ge0\). Indeed the polynomial
\[
   P(x)Q(y)\sum_{c=0}^j d_c |x|^{2c}|y|^{2(j-c)}
\]
is harmonic precisely when
\[
 (c+1)(2u+a+2c)d_{c+1}
       +(j-c)(2v+b+2j-2c-2)d_c=0
                  \qquad(0\le c<j).
\]
All coefficients linking consecutive terms are nonzero. Completeness
follows by decomposing each homogeneous polynomial on the two
children into radial powers times harmonics before taking the
kernel of the combined Laplacian. For the radial decomposition
recall that on homogeneous polynomials the Euclidean Laplacian
is adjoint to multiplication by the squared radius in the
monomial inner product \(\langle x^\nu,x^\nu\rangle=\nu!\)
with distinct monomials orthogonal. Thus every homogeneous
degree splits into its harmonic part and the squared radius
times the preceding degree two lower, and induction applies.
For fixed child angular labels the recurrence gives a line.
Orthogonality follows by integrating first over the two angular
spheres and by orthogonality of distinct total harmonic degrees.
Normalize every line. Record the harmonic degree at each
internal node, costing \(m_i-1\) radial labels in addition to
the \(m_i\) leaf degrees.

**Angular labels.** At each leaf of harmonic degree \(l\), use
the ordinary \(Sp(1)=SU(2)\) matrix coefficients. There is
one copy of the right spin of degree \(l\) for each left weight
\(-l,-l+2,\ldots,l\) in a fixed axis. Equivalently these are
the degree-\(l\) Peter–Weyl block on the round three-sphere,
with eigenvalue \(l(l+2)\). This costs one left weight per
leaf. Within sphere \(i\), join the right spins by successive
diagonal \(Sp(1)\) addition, using one degree at each binary
junction. The rule
\[
                 |u-v|,\ |u-v|+2,\ldots,u+v
\]
with multiplicity one follows by multiplying the two weight
characters as in [CT](review-triaxial.md). This costs another
\(m_i-1\) labels. The final spin here is that of \(J_i\).
Right rotations do not change the radial factors. The radial
and spin tree structures within each sphere may be taken equal.

So far the cost on sphere \(i\) is \(4m_i-2\), with one entire
terminal spin still unexpanded. Join those terminal spins in the
following outer trees, always adding zero-coefficient nodes to
obtain binary trees.

* For a block \(B\) in \(I\) or \(Z\) use its specified laminar
  tree. Record all \(|B|-1\) internal spin degrees, then one
  axial weight at the root. This is \(|B|\) labels, including a
  single root weight for a singleton block.
* For a diagonal block \(D\) with \(|D|\ge2\), join all its
  nonreference leaves using the indicated laminar tree. Then
  couple the result to the reference spin to obtain the trivial
  representation. This requires equality of their degrees and
  fixes the final spin to degree zero. Thus of the \(|D|-1\)
  potential new degrees one is fixed, and one earlier degree
  can also be deleted by the equality. No root weight is needed.
  The net count is \(|D|-3\), including a saving of one existing
  label when \(|D|=2\). For \(|D|=1,\ m_i\ge2\) the terminal
  spin already recorded inside the sphere must be trivial.
  Delete that label and use equality of its two child degrees
  to delete another. This is again the net count \(|D|-3\).
  A single \(m_i=1\) sphere divided by its entire \(Sp(1)\)
  is a point and can be omitted.
* Start with \(q\) integer torus frequencies. The right \(A\)
  action now imposes one linear vector equation (HJ1) with
  \(u_i\) summed to the corresponding root weights on the
  blocks in \(I\). This has rank \(\dim A\) because \(A\)
  embeds in the product of the selected axial circles and the
  original torus. Delete that many pivot entries among these
  weights and frequencies. The omitted signed entries are
  uniquely determined by the remaining signed labels.

Every complete allowed label specifies one line. It jointly
diagonalizes the round degree terms, the single-sphere right
Casimirs and all the displayed terms of \(\mathcal V\). The
count of retained integers is
\[
      \sum_i(4m_i-2)+r+q-3\#\{D\}-\dim A
               = \sum_i(4m_i-1)+q-\dim K=d.                      \tag{HJ10}
\]
Here \(\#\{D\}\) counts the diagonal simple blocks only.

## 7. Locality, descent and sharpness

Every finite band of (HJ9) lifts to a finite sum of ordinary
product spherical harmonics times torus characters. Indeed the
total restricted cometric dominates a positive multiple of the
product round cometric on the annihilator by compactness and
positivity. Apply the corresponding form inequality to each
joint eigenline. Its energy controls the sum of the sphere
round eigenvalues and squared torus frequencies. These leave
only finitely many product spaces for a fixed band.

For every nonzero matrix entry of multiplication by such a
lifted mark, each of the labels of §6 can change by only a
bounded amount. The following checks are made upstairs on
\(Y\) so the individual testing rotations need not preserve
the quotient subspace.

1. For any radial node the restrictions of a basis function
   to the angular sphere of that coordinate cluster have
   exactly its labelled harmonic degree, with arbitrary
   dependence on radii and remaining variables. This follows
   from the recurrence and holds after any angular spin
   coupling by linearity. The lifted mark has bounded polynomial
   degree in that cluster. Multiplying by a polynomial of
   degree \(\le b\) on the angular sphere increases the maximal
   harmonic degree by at most \(b\). Testing the reverse
   entry against the conjugate mark gives the corresponding
   lower bound. Integrating over the remaining variables
   preserves the vanishing unless the two labels differ by
   at most \(b\). This also treats the leaf degrees.
2. Every internal angular label places the vector in the
   specified isotypic component for the associated simultaneous
   right rotations. Later couplings keep that Casimir label.
   The mark lies in finitely many types for each such rotation
   group, so the same spin addition rule bounds the displacement.
   The independent left weights at each leaf, the root axial
   weights and the torus frequencies have bounded changes by
   weight addition.

Conjugation fixes all degrees and reverses signed weights and
torus frequencies. Pair the conjugate lines into real modes,
using a real generator on self-conjugate lines. Folding the
remaining signed labels by absolute value gives bounded fibers:
at most a fixed number of signs and two real modes need be
considered, and deleted coordinates were determined before
folding. Every nonzero real entry has some nonzero complex
entry among these choices, so folded displacement remains
bounded. This gives spectral locality in \(d\) coordinates.
[The directed realization construction](realization.md) and
[descent](descent.md) give both upper bounds, including any
further finite free isometric quotient. Surjective quotient
pullback intertwines heat and preserves probability. For the
matching lower bound \(d\) gradient expressions with independent
differentials on a patch have \(\binom{n+d}{d}\) independent
monomials through degree \(n\) since their image has interior.
They lie in the linearly bounded mark depths by
[SR §§3–4](sumrank.md). The constant-root propagated-space
estimate and packing imply placement dimension at least \(d\).

## 8. A finite polynomial test using only vertical geodesics

For completeness the laminar rule gives an explicit frequency
bound on a suitable lift of each vertical geodesic. Use the
extended vertical Hamiltonian from §6 on \(H\). The node
squares generate simultaneous rotations about the corresponding
total momenta, and preserve all nested or disjoint squares.
The terminal quadratic form in the root weights and torus
variables generates constant-rate simultaneous axial rotations
and constant torus rates. These flows commute exactly as in
[CP9](couplings.md). The terms in the diagonal simple blocks
use only their nonreference coordinates and commute with
simultaneous conjugation of the whole block. All terms preserve
the annihilator of \(\mathfrak k\) by right \(K\)-invariance.
Their product therefore projects to the given vertical
geodesic, by the extension argument for (HJ3), which also
applies to a nonabelian \(K\) by using the time-dependent
right \(K\)-action. More explicitly, the difference of lift
fields at each constrained state is the infinitesimal action
of an element of \(\mathfrak k\), with both group and
coadjoint components, so both induce the same field on the
quotient of the constrained cotangent bundle.

Order the rotations from smaller to larger sets. Each generator
at its turn is determined by the initial momenta. Every sphere
coordinate is a product of at most \(r+1\) quaternion exponentials
times its initial value, hence its four real components use
a common symmetric frequency set of size at most \(2^{r+1}\).
Each original torus phase is a single exponential. This also
proves the geodesic sufficiency in Theorem HJ.

Here is a finite probe list \(\mathcal F\) on \(H/K\).
On diagonal simple blocks take the real coordinates of
\(g_i g_{o_D}^{-1}\) for \(i\ne o_D\). On the remaining
\(s=|I|+|Z|\) quaternion factors take the coordinates of
\(\operatorname{Ad}_{g_i}z\), using the selected third axis
for \(I\) and any fixed axis for \(Z\). Write each \(g_i\)
as a pair of complex numbers \((z_{i,1},z_{i,2})\) in a right
complex basis, so right multiplication by the axial phase
multiplies both by that phase. Choose an integer basis
\(\mathcal L\) of the lattice of characters of \(\mathbb T^{s+q}\)
annihilating \(A\), including the trivial action on \(Z\).
For each \(l\in\mathcal L\) take real and imaginary parts of
all the monomials
\[
           \prod_{i=1}^s z_{i,b_i}^{[l_i]}
                    \prod_{j=1}^q \zeta_j^{[l_{s+j}]},
       \qquad b_i\in\{1,2\},                                      \tag{HJ11}
\]
where \(\zeta_j\) are original torus phases and
\(z^{[n]}=z^n\) for \(n\ge0\), \(z^{[n]}=\bar z^{-n}\)
for \(n<0\). These are right-invariant under the specified
quotient action.

The list separates and is immersive. The simple ratios detect
their entire quotient and the Hopf base coordinates leave
only axial phases. For each lattice vector at every point
some monomial in (HJ11) is nonzero. Along phase variations
it changes by exactly that character. The full character
lattice of the quotient torus separates points and its
differentials span the cotangent space. This proves the claim,
also for phases on the factors with trivial \(A\)-action.

Put \(b=\max(\{2\}\cup\{\|l\|_1:l\in\mathcal L\})\) and
\(N=8\cdot2^{(r+1)b}\). This deliberately loose bound is finite
for the specified subgroup. In the laminar class every function
on the list has at most \(N\) frequencies by the lifted
product formula and the degree bound. Fix the linear extension
of the vertical cometric \(\mathcal A\) by zero on
\(\mathfrak k\), let \(V_{\mathcal A}\) denote its homogeneous
Euler and reconstruction vector field on \(H\times\mathfrak k^\perp\),
and define
\[
 \mathcal J(\mathcal A)=
  \sum_{f\in\mathcal F}
  \int_{H\times S(\mathfrak k^\perp)}
   \left(\det\!\left[(V_{\mathcal A}^{\,i+j} f)(g,P)\right]_{i,j=0}^N\right)^2
                                                     \,dg\,dS(P). \tag{HJ12}
\]
Use fixed normalized Haar and Euclidean sphere measures.
For a zero-dimensional fiber take the test identically zero.
The derivatives are polynomial in group coordinates and
homogeneous of degree \(i+j\) in each of \(P,\mathcal A\).
Hence (HJ12) is a nonnegative polynomial homogeneous of degree
\(2N(N+1)\) in the vertical cometric, allowing the zero polynomial.

**The finite test is \(\mathcal J(\mathcal A)=0\)**. Necessity
follows from the frequency count, since the probes are independent
of the lift. Conversely vanishing implies the Wronskians vanish
at every initial point by continuity and homogeneity. Along any
vertical geodesic apply the analytic Wronskian argument of
[CF](review-CP.md), giving a trigonometric sum for every probe.
Left translations preserve geodesics. Taking their finite
dimensional span gives an equivariant immersion, so HQ implies
the full representative-function criterion and the decision
rule follows. The formula uses derivatives only through order
\(2N\). The bound is chosen for simplicity and can be large.

The polynomial and the graph tests concern the homogeneous
metric data upstairs. They do not assume a chosen probe is a
measured eigenfunction on a further finite quotient. The band
rank hypothesis enters exactly through SR in necessity and the
dimension lower bound in §7.

## 9. The first repeated-weight example

Take \(X=(S^{4m_1-1}\times S^{4m_2-1})/\Delta U(1)\) with
equal circle weights. Besides the two available horizontal
scales the vertical form is
\[
     a'_1|x_1|^2+a'_2|x_2|^2
        +2\operatorname{Re}(\bar\xi_1 b\xi_2)+c u^2,\qquad
               u_1=u=-u_2 .
\]
Assume positivity. Both minima equal \(4(m_1+m_2)-3\) exactly
on the real algebraic locus
\[
                         |b|^2(c^2-4|b|^2)=0 .
\]
For \(b=0\) use two singleton axial blocks. Otherwise (HJ6)
forces \(|b|=|c|/2\), and this is sufficient: rotate the second
plane so the transverse coefficient is \(t=-c/2\), making the
whole mixed term \(2t x_1\cdot x_2\) on the constraint space.
One nested pair square with adjusted singleton coefficients
then gives the construction. In particular the five-dimensional
case \(m_1=m_2=1\) exhibits both finite and forbidden metrics
within the same homogeneous quotient. For instance with
\(a'_1=a'_2=2\) and \(b=1/2\), both \(c=0\) and \(c=1\)
are positive definite choices, and only \(c=1\) admits finite
placement under the rank hypothesis.
