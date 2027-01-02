# Sharp reversible placement for coupled radial blocks

The upper construction and rank identification in
[partial-rank](partial-rank.md) pass the checks in Section 1
below. The new result is an extension of the reversible
minimum \(k+1\). In particular it holds for **every spherical
Laplacian algebra of rank three containing a nonradial
quadratic**, for arbitrary closed subgroups of coordinate
rotation tori at every rank, for adjoint-orbit spheres and
for Clifford coordinate systems. The parts of a coupled
angular function need not belong separately to the observed
algebra. Section 6 gives a reversible construction across a
change of measure. Section 8 exhibits the maximal failure of
the geometric rank equality in negative curvature, from one
bounded analytic mark to the whole dimension.

## 1. Checks of the underlying construction

### 1.1. Directed placement

For (P1), the highest commutator of the Euclidean Laplacian
with a homogeneous multiplier of degree \(a\) is
\(2^a a! f(\partial)\). All \(a\) differentiations of the
coefficient have to use exactly one derivative apiece. Thus
orthogonal projection in the Fischer inner product commutes
with multiplication by \(R\), including on the complement
by the adjoint calculation. The finite ideal generators can
be chosen homogeneous from the original positive-degree
elements by first maximizing the generated ideal and then
retaining homogeneous components. The projected coefficients
of a fixed homogeneous element have lower degree. This proves
the finite-generation assertion. Modulo the radius, a
divisibility \(F=\rho H\) in the ambient ring descends as
\(F=\rho P H\). This justifies using the domain of the complex
null cone for \(D\ge3\).

The elimination order of §2.1 compares only finitely many
pairs in the chosen reduction rules. The module-component
indicator can be the top comparison row and the total
ambient degree the next. A single positive integer
combination of the rows strictly decreases at each rule
application. Common multiplication of two terms preserves
the difference of comparison rows. The initial comparison
size is bounded linearly in the input degree, even in the
Laurent presentation of §9, since its initial frequencies
are bounded linearly. Thus the norm cost is exponential in
degree, subexponential in the quadratic energy. This argument
uses the tree depth and the sum of absolute weights of the
children, so it is unaffected by term order in summing the
normal form.

In (P3) the terms with fewer than \(u\) radial factors die
under the repeated Laplacian, and those with more than \(u\)
still carry a radial factor before the final projection.
Inserting the harmonic projector on the input therefore
uses only \(v\le u\). Moving the radial powers through the
outer derivatives leaves precisely the bounded-order
operators in §2.2. Formula (P4) then applies to the fixed
module generators. Its use is one-sided: no Gram
orthogonalization is being invoked in the directed model.
For the filtered version, on a degree \(n\) element with
spectral label \(j\), (P10) is the lowering scalar
\(E(n)-E(j)\) times removal of one grade variable. The
commutator coefficient in (P11) is
\(E(n)-E(n-i)=i(2n-i+\beta)\), positive at \(1\le i\le n\).
This verifies the projector recursion and the same bounded
displacement for the filtered presentation. The
[one-sided theorem PB1](review-Lie.md) is used with energy
preserving synthesis and right inverse; their composition
on the label space is not required to be the identity.

### 1.2. Geometric rank

In §§7–8 the common singular-time test uses both the endpoint
gradient Gram determinant and the derivative of the endpoint
coordinate map. At an ordinary endpoint the first guarantees
the unique coefficients of the arrived horizontal field.
The second makes any displacement kernel vertical. The
backward exponential using those fixed coefficients on the
whole initial fiber is a left inverse there, so a vertical
kernel is impossible. The time derivatives of the initial
short horizontal lifts agree by the displayed equations, and
global real analyticity propagates every fixed pairwise
identity. No global quotient identification at singular
endpoints is required.

For a locally symmetric metric with nonnegative curvature,
parallel transport makes the normal curvature operator \(R\)
constant. The derivative of \(N=\nabla f/|\nabla f|\) is the
orthogonal projection of the Hessian divided by the gradient
length. Its restriction and compression to \(N^\perp\) is
self-adjoint, though the entire derivative need not be.
This gives (P9) including the longitudinal diagonal one.
For \(\operatorname{Im}t>0\),
\[
  \operatorname{Im}(b\cot(bt))=
        -\frac{b\sinh(2b\,\operatorname{Im}t)}
               {\cosh(2b\,\operatorname{Im}t)-\cos(2b\,\operatorname{Re}t)}
         <0
\]
for \(b>0\), and \(1/t\) has the same sign. Hence all
determinant zeros are real. Their multiplicities are constant
along a connected local fiber by small circles about the
common exceptional real set. Hadamard factorization then
leaves only \(\exp(ct)\), with \(c\) real since both
determinants are real and equal one at zero. The finite sums
of polynomials times real-frequency exponentials have
polynomial growth on the line; no nonzero one decays
exponentially on a ray by taking the mean square of its
leading trigonometric part. Thus \(c=0\), giving equality
of traces at zero. The remaining Hessian entry is basic by
the gradient identity. Induction uses a *global* analytic
function locally basic on the same patch at each step, so
the analyticity continuation is available repeatedly.
This proves the stated equality of maximal differential
ranks. It need not imply global equality of fibers.

### 1.3. Low-rank reversible labels

In (P5) the coefficient of \(\rho^j\) in the harmonic
equation is
\(\Delta_y h_j+2(j+1)(2n-2(j+1)+D-2)h_{j+1}\).
Thus the derivative order loss on the cone is bounded
independently of the grade. In (P12), differentiation at most
\(2u\) times needs just the jets through order \(2u\),
including their tangent derivatives. The small grades can
be absorbed in one fixed bound. At rank two, orders at a
point and its conjugate have joint real layer width at most
two. A displacement bound in the opposite direction follows
from **the same estimate on the adjoint compression**, and
the subspaces are nested. Imposing unrelated one-variable
orders and orthogonalizing them successively would not give
the same argument at higher rank.

## 2. A coupled block theorem on the sphere

Let \(R\) satisfy (P1), put \(k=\operatorname{trdeg}R-1\),
and assume the marks span differential rank \(k\) after
gradient closure, as in the main theorem of partial-rank.
Suppose there is an orthogonal decomposition
\[
               \mathbb R^D=\bigoplus_{a=1}^b U_a,
       \qquad \rho_a=|x_a|^2\in R .
       \tag{RP1}
\]
The \(U_a\)'s have positive dimensions \(D_a\), possibly
one or two. The projections need not generate \(R\).

Write \(C_\ell\) for the complex space in \(R_\mathbb C\) of
joint harmonic polynomials of multidegree
\(\ell=(\ell_1,\ldots,\ell_b)\), harmonic separately in every
block. For a two-dimensional block choose one of its two
complex isotropic lines; a simultaneous choice in all such
blocks is denoted \(\epsilon\). For \(D_a\ge3\) use a
nonempty open rational chart of its complex null cone,
and for \(D_a=1\) evaluate at the positive unit point \(1\).
Write \(\mathcal R_\epsilon\) for restriction to the product
of these sets. Define
\[
   r_\epsilon=
      \operatorname{rank}_{\mathbb Q}
       \operatorname{span}\{(\ell_a)_{D_a\ge2}:
                            \mathcal R_\epsilon C_\ell\ne0\}.
       \tag{RP2}
\]
With no two-dimensional block there is one such test.

**Theorem RP.** If for each choice of lines either
\(r_\epsilon=0\) or
\[
                          b+r_\epsilon\ge k ,
                          \tag{RP3}
\]
then the reversible minimum is \(k+1\), without stationary
concentration for the lower bound. The upper model works
on compact positive time intervals with the reversible
properties of [S](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md).
More generally it is enough that the ratio ranks in Section 3
be at most one.

In particular:

* If \(b\ge k-1\), (RP3) is automatic whenever the rank
  is positive. If \(k=3\) it is therefore enough that \(R\)
  have any quadratic not proportional to \(\rho\).
  Indeed its symmetric matrix has at least two distinct
  eigenvalues. Polarization of the Laplacian shows that
  gradient products of quadratic forms belong to the
  algebra. Starting with the matrix and the identity, this
  gives all powers, hence the orthogonal projection forms
  onto its eigenspaces by polynomial interpolation.
* If every block has dimension one or two, all the restricted
  multidegree spaces are at most one dimensional. The
  ratio-rank version therefore applies at every \(k\).
  In particular it applies to the full invariant ring for
  any closed subgroup of a standard rotation torus, with
  arbitrary relations between the angles. Independent real
  fixed coordinates can be split off as one-dimensional
  blocks. These include coupled quotients which are not
  supplied by the independent tensor product assumption
  in partial-rank §5.1.

## 3. Joint angular dimension and ratio count

The Euler operator of each block preserves \(R\), by
\([\,\Delta,M_{\rho_a}\,]=4E_a+2D_a\).
Projecting onto its ordinary finite set of eigenvalues in
each total degree gives the full multigrading. The relation
\([\,\Delta,E_a\,]=2\Delta_a\) gives separate Laplacian
invariance. The harmonic decomposition in each block now
gives the direct vector-space sum
\[
            R_{\mathbb C}=
                \bigoplus_{\ell,j\in\mathbb N_0^b}
                    \rho_1^{j_1}\cdots\rho_b^{j_b} C_\ell .
                    \tag{RP4}
\]
In particular
\[
                \sum_{\sum\ell_a\le N}\dim C_\ell
                           =O((1+N)^{k+1-b}).
                    \tag{RP5}
\]
Indeed all the terms on the left have at least \(cN^b\)
independent radial copies in total degrees through \(3N\)
by (RP4), and the total dimension there is \(O(N^{k+1})\)
by the normalization in partial-rank §1. For a one-dimensional
block, harmonic degree is only zero or one.

For each \(\epsilon\) let \(A_\epsilon\) be the complex algebra
spanned by all the \(\mathcal R_\epsilon C_\ell\). It is closed
under multiplication: project the product to the upper harmonic
degree in each block of dimension at least two. On the cone
all the omitted terms vanish. In a dimension-one block reduce
the degree modulo two by removing \(\rho_a\) if necessary,
which gives the same value at \(1\). All the requisite
components are in \(R_{\mathbb C}\) by (RP4). This is an
algebra of rational functions on an irreducible chart.
Restriction to all choices of \(\epsilon\) together is injective
on each \(C_\ell\), because the harmonic restriction is injective
on each large cone, the two lines distinguish the two angular
powers in dimension two, and the degree is fixed in dimension
one. Injectivity across different multidegrees is unnecessary.

Let \(c_\epsilon\) be the largest differential rank of ratios
of two members of \(\mathcal R_\epsilon C_\ell\) with the
**same** \(\ell\), considering all possible such pairs and
all finite lists. Then
\[
                        b+r_\epsilon+c_\epsilon\le k+1 .
                        \tag{RP6}
\]
To see this, take a list of \(c_\epsilon\) algebraically
independent ratios. The equality of differential and
algebraic ranks here is the ordinary characteristic-zero
criterion on a rational chart. After clearing denominators,
write them as \(f_i/g\) of one common multidegree on the
scaling tori of the cones. Also take homogeneous elements
of \(A_\epsilon\) whose multidegrees form a rational basis
of the span in (RP2). For \(|\alpha|\le N\), the elements
\(g^{N-|\alpha|}f^\alpha\) are linearly independent in
one scaling weight. Multiply all of them by the independently
chosen powers \(0,\ldots,N\) of the basis elements. The
different powers give distinct weights and preserve linear
independence since the algebra is a domain. All these products
lie in the span of restricted spaces with \(\sum\ell_a=O(N)\)
by the multiplication argument. Compare their number with
(RP5) to obtain (RP6).

In particular (RP3) implies \(c_\epsilon\le1\).
If \(r_\epsilon=0\), all restrictions there are constants
and \(c_\epsilon=0\). We will use the condition
\(c_\epsilon\le1\) directly.

## 4. An orthogonal grid without factoring the angular multiplicities

### 4.1. The angular label

Use the same generic point \(z\) of the product of the
\(D_a\ge3\) cone charts across **all** the signs, and nonzero
fixed values of the small cone coordinates. If the product
is empty the angular coefficients below are scalars. For
every active multidegree and sign, choose a fixed nonzero
restricted reference element. Avoid its zeros. In addition,
for each \(c_\epsilon=1\), choose a ratio with nonzero
differential and avoid its critical and pole loci. The ratios
are independent of all the parameters of the one-dimensional
cone lines by matching degrees, so these choices are possible
at a common large-cone point. There are countably many proper
analytic exceptional sets. Include the conjugate conditions,
using overlapping rational charts or the conjugate charts.

For a fixed sign and multidegree, division by the reference
gives functions locally of one complex variable when
\(c_\epsilon=1\), by the rank-one differential condition.
When \(c_\epsilon=0\) they are constant. On the subspace
of restrictions vanishing to order at least \(v\), the
order-\(v\) coefficient thus costs at most one complex
dimension. Impose vanishing to order \(v\) simultaneously
for all signs and at the conjugate point, getting a nested
real filtration of \(C_\ell\). The lost dimension at a step
is at most twice the number of sign patterns. Intersection
over the signs is essential: the functions in \(C_\ell\)
need not split into members of the algebra of individual
signs. By joint injectivity, the intersection over all
orders is zero. Choose orthonormal real bases of successive
orthogonal differences, using the product angular probability
inner product. Label them by \((\ell,v)\) with uniformly
bounded fibers. A vector at \(v>0\) must have a nonzero
restriction in a sign with \(c_\epsilon=1\); for
\(c_\epsilon=0\) vanishing at the reference point has already
killed the entire restriction.

For a fixed multiharmonic multiplier the projection to a
specified output multidegree changes \(\ell\) by a bounded
amount componentwise. It lowers these joint orders by at
most a fixed constant. Indeed first split the two-dimensional
variables into their two angular powers and the one-dimensional
ones into parity. On each small component multiplication
and harmonic projection give fixed combinations of those
powers or parities, without differentiation in any large
variable. The condition on all signs is equivalent to
vanishing of every such coefficient, since on the selected
cone lines the corresponding monomials take fixed nonzero
values and the unwanted powers vanish. On the remaining
variables use the tensor product of (P3) and (P5): in each
large block the order cost is at most four times the
multiplier's degree in that block. One may expand only
the fixed multiplier as a sum of simple tensors, as the
resulting differential operators act linearly on the full
input. The total derivative loss is bounded at both points.
The adjoint of the angular projection between the two spaces
is obtained by conjugating the multiplier and projecting in
the reverse direction. Apply the same estimate there. Thus
any nonzero matrix entry satisfies \(|v'-v|\le C\).

### 4.2. Restoring the radial variables

At each \((\ell,v)\) adjoin the \(b-1\) nonnegative radial
indices in a fixed binary tree on the \(b\) blocks. At an
internal vertex with child degrees \(p,q\) and dimensions
\(d_1,d_2\) combine the child harmonics using the scalar
radial factor and recurrence of partial-rank §5.1, obtaining
degree \(p+q+2j\). For a coupled angular vector, expand in
the ambient tensor product of angular bases and apply the
same radial factor to every summand. The factor depends
only on the degrees. The resulting global harmonic belongs
to \(R\) by (RP4), without membership of the individual
tensor factors.

These are a full orthogonal basis after normalization.
For fixed leaf degrees, the radial multiplicity in grade
\(\sum\ell_a+2s\) is the number of vectors of \(b-1\)
nonnegative indices summing to \(s\), by (RP4) after
quotienting by the total radius \(\sum_a\rho_a\).
Equivalently this follows from the ordinary spherical
harmonic decomposition with the same leaf degrees.
Two distinct radial lists have different total degrees
at some tree vertex, where angular harmonic orthogonality
applies. Equal radial lists leave just the product angular
inner product. These arguments include two child lines:
the radial recurrence still has nonzero denominators for
positive block dimensions.

Any fixed multiplier in \(R|_S\) is a finite sum of products
of functions of radii with multiharmonic elements of \(R\)
by (RP4). The leaf angular matrix elements satisfy Section
4.1, while any nonzero full matrix element requires bounded
degree changes at **each tree vertex** by ordinary harmonic
orthogonality in the corresponding block. For this last
assertion expand the fixed multiplier as an ambient polynomial
in that block and the other blocks; the degree bound is fixed.
It follows that the change in each internal radial index is
bounded as well. This proves locality for the orthogonal basis.

### 4.3. Counting the balls

For \(v=0\) a nonempty label has its large and planar block
degree vector in one of finitely many rational subspaces of
dimension at most \(k+1-b\), by (RP6). For \(v>0\) one of
these subspaces has dimension at most \(k-b\), by the final
observation of §4.1. The line-block degrees are only bits.
On each rational subspace of dimension \(r\), projection
onto \(r\) suitably chosen coordinates is injective, so an
arbitrary box of side \(O(1+L)\) meets \(O((1+L)^r)\)
integer points there, uniformly in the center. Add the
\(b-1\) radial indices and, in the positive-order case,
one more vanishing index. In either case every graph ball
of \(L\) jumps contains \(O((1+L)^k)\) labels, counting
the bounded fibers. No degree-dependent multiplicity
constant has entered the estimate.

Use a complete band containing the finite polynomial
generators on the quotient as in partial-rank §4. Its
cyclicity follows from polynomial density and finite
interpolation. The quotient kernel is strictly positive
and all heat tail bounds follow from ambient harmonic
addition as in §1 there. The bound just proved satisfies
the growth hypothesis (S1) of
[Theorem S](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md) in dimension
\(k+1\). Restrict the resulting reversible realization to
the actual measured words. The lower bound is the one-time
selector bound of partial-rank §3. This proves Theorem RP.

## 5. A torus refinement also for the exceptional projective plane

Work in the compact rank-one symmetric setting of partial-rank §9.
Assume a torus of isometries on the cover preserves the algebra
\(\mathcal C\) there. The original list of marks need not be
stable as a list. Denote by \(r\) the rational rank of all
joint grade and torus weight pairs
\[
           (n,\lambda)\qquad
         \text{with }(C_n)_\lambda\ne0 .
\]
**Theorem RT.** If \(r\ge k-1\) the reversible minimum is
\(k+1\). In particular any nontrivial connected torus acting
on the measured algebra suffices in rank three.

Indeed the associated graded algebra \(A\) is a complex domain
with this multigrading, since the action commutes with spectral
projection. The same ratio count as in (RP6), now without radial
variables, gives \(r+c\le k\) for the rank of ratios inside
single joint degrees. Here the cumulative dimension through
grade \(N\) is \(O(N^k)\). The torus weights have size \(O(n)\)
by the finite generation of \(A\) with homogeneous generators
split into weights. Moreover \(r=1\) plus the rank of the weight
lattice by complex conjugation, since both \((n,\lambda)\)
and \((n,-\lambda)\) occur.

On the smooth locus of the irreducible divisor of the Rees
algebra use the germ calculation (P12), at a generic point
and its conjugate. Vanishing of the restriction of a joint
input drops by at most \(12a\) under a projected multiplier of
grade \(a\). To see that the estimate still works on *joint*
blocks, first split the fixed multiplier into its finitely many
weights. A single output degree then automatically has the
specified sum weight. No further averaging over a torus orbit
of the jet point is needed. The flag of vanishing orders at
the common points has bounded layer dimensions because the
joint within-grade ratio rank is at most one. Choose the
points generically for all joint spaces, using a local
coordinate ratio when \(c=1\), exactly as in Section 4.1.
Conjugation sends weight to its negative and preserves the
two-point order. Pair conjugate layers and take a real basis
within each pair. The label can be folded under coordinatewise
absolute value, retaining bounded fibers and bounded
displacement. Its number of independent integer coordinates
is \(r\), with one additional order coordinate only if
\(c=1\). This is at most \(k\); as before the polynomial ball
growth, not the size of the largest order at a single degree,
is what the reversible criterion uses. This proves RT.

## 6. A change of measure in an auxiliary spectrum

An extension of the reversible construction gives another
class without a radial splitting (RP1). This step handles a
unitary embedding that changes the measure and whose extra
basis functions could be unbounded after dividing by the
density factor.

**Lemma RC.** Let \(H=L^2(X,\mu)\) be the compact measured
system with strictly positive heat kernels and the ordinary
polynomial spectral counting and uniform eigenfunction bounds
used in [S](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md). Assume a real
isometric embedding into \(\widetilde H=L^2(Y,\nu)\) with
the following properties.

* The image reduces the auxiliary diagonal energy operator and
  all the auxiliary mark multipliers. Their restrictions give
  the original energy and multipliers. The auxiliary joint
  mark values lie almost everywhere in the compact image of
  the original mark tuple, including the chosen complete finite
  observed band.
* There is an auxiliary orthonormal basis with polynomial
  counting in energy, uniformly bounded multiplier displacement
  and uniformly bounded fibers in a grid of dimension \(k\).
  Finitely many auxiliary energies can be modified to be
  nonnegative without altering their action on the image.

Then the reversible upper construction of S works in dimension
\(k+1\). The embedding need not take \(1\) to the auxiliary
constant, and the auxiliary low heat kernel need not be
positive.

**Proof.** Use the hybrid basis from
[the orthogonal criterion](reversible.md). Below a large
threshold \(D\) retain only the true low space, with a basis
containing \(1\) and the observed orthonormal marks \(f_p\).
Above \(D\) retain the whole auxiliary basis. This hybrid
space still contains and reduces to the true model when
observing from \(1\). A high basis vector touching any low
one by a multiplier is within one grid step of the original
core by expansion of the low basis in auxiliary coordinates.
All edges incident to retained low indices have profile
overlap one in S, so their changed connectivity is harmless.
The tail graph is unaltered. Use the cluster geometry, profile
vectors, matrices \(W_i\), scalar averaging matrix \(B\), and
overlap scalars \(\omega_{ij}\) of S §§3–5. The needed facts
are the uniform upper bound \(C|\mathrm{core}|\) on the
number of active labels per cluster, the entrywise comparison
in (S9), and arbitrarily small fixed \(0\le\omega_{ij}-1\le\chi\)
on high edges. The core size grows at most polynomially in \(D\).

For each retained vector write its orthogonal decomposition
as \((\phi_i,\xi_i)\) in \(H\oplus H^\perp\). All low \(\xi_i\)
are zero. The functions \(\phi_i\) have polynomial supremum
bound in the individual energy by the assumed true-space
spectral bound and counting, since their norms are at most one.
For a full active list at a cluster the required ordinary and
marked inner products are
\[
\begin{split}
  \delta_{ij}&=\int\phi_i\phi_j\,d\mu
                             +\langle\xi_i,\xi_j\rangle_\nu,\\
  T_{pij}&=\int f_p\phi_i\phi_j\,d\mu
                    +\langle\xi_i,\widetilde M_p\xi_j\rangle_\nu .
\end{split}
\tag{RP7}
\]
The compressed high–high matrix need not have sparse entries
in either individual term; the **sum** is the one to which
the auxiliary graph bound applies.

Partition the compact joint mark image into finitely many cells
of diameter at most \(\eta\) and positive \(\mu\)-mass under
the mark map. This can be done using Voronoi cells of a finite
separated net in the image, since \(\mu\) has full support.
Use the same cells for the auxiliary marks. For each cell
\(C\) form the positive matrix on the active list
\[
       U_C(i,j)=
       \frac{\int_{\{\widetilde f\in C\}}\xi_i\xi_j\,d\nu}
            {\mu\{f\in C\}} .
\]
Its norm is at most \(1/\mu\{f\in C\}\), since the \(\xi_i\)'s
are projections of orthonormal vectors. At \(x\sim\mu\) take
independent fair signs \(\sigma_i\) and put
\[
                    Y_i=\phi_i(x)+(U_{C(x)}^{1/2}\sigma)_i .
\]
The low coordinates are unchanged. The \(Y_i\) for nonconstant
labels are centered orthonormal, by (RP7) and orthogonality
to the true unit. Their marked triples
\(\mathbb E Y_pY_iY_j=T_{pij}+E_{pij}\) have errors of
operator norm at most \(\eta\) for each \(p\), zero if
either \(i,j\) is low. Indeed the second term in the marked
formula is changed only by replacing its scalar multiplier
inside each cell by the mean of the true mark on that cell.
The operator error is the compression of a multiplication
error of size \(\eta\).

Now use the **same** scalar \(c\), small \(\epsilon\), triple
correction coefficient \(\kappa\), shared sign \(Z\), and
observed signs \(\xi_p'\) as in S §6. In that formula take
\(Y_i\) in place of cubature evaluations. On unobserved indices
take independent additional signs \(\tau\) and set
\[
       V=(I+F)^{1/2}\tau,\qquad
       F_{ij}=\kappa^{-1}\sum_p
               \big((\omega_{ij}-1)T_{pij}-E_{pij}\big)\xi_p' ,
       \qquad
       A_i=\frac{(1+\epsilon\sqrt c\, Z)Y_i+
                    \epsilon\sqrt{1-c}\,V_i}{\sqrt{1+\epsilon^2}} .
       \tag{RP8}
\]
Use \(V_p=\xi_p'\) on observed labels and interpret the overlap
term as zero where \(T_{pij}=0\). The first correction has
operator norm at most a constant times \(\chi/\kappa\) by
bounded high degree and the zero low correction, and the second
at most \(\#\{p\}\eta/\kappa\). Choose \(\epsilon\) first for the
low positivity estimate, then \(\chi,\eta\) so small that
\(\|F\|\le1/2\). Independence and the sign calculation of
S §6 give exactly
\[
       \mathbb E A_iA_j=\delta_{ij},\qquad
       \mathbb E A_pA_iA_j=\omega_{ij}T_{pij}.
\]
In fact the coefficient on the \(Y\) triple is
\((1+3\epsilon^2 c)/(1+\epsilon^2)^{3/2}=1\), and the
coefficient on the correction sign triple is \(\kappa\).
No triple involving a second observed coordinate needs
correction. All low \(F\)-rows vanish. Their \(V\)'s are
therefore still plain independent signs.

For high indices the extra terms in (RP8) and \(Y_i\) cost
at most a constant times the square root of the active count.
They obey a polynomial bound in their energy, since the entire
active count is polynomial in the smaller cutoff \(D\) and
the cell partition is fixed. Every low coordinate retains
the same uniform small perturbation of its true evaluation
as in S. Choose \(D\) large last, so all the high tails in
(S10) remain negligible with these polynomial factors.
At each cluster replace this distribution by finite cubature
matching the displayed moments and first moments, on the
compact closure of its support, by finite convexity. The
support sizes are bounded uniformly for this fixed construction
by the active count. The simultaneous low-evaluation estimates
hold also on that closure by compactness and continuity.
The formula for \(P_t\) and proof of positivity in S §6
now apply using the *true* low kernel. The high energy tail
uses only the polynomial estimates just established. The
result has the asserted isometry, commuting positive
semidefinite reversible steps, and full cutoff. This proves RC.

## 7. Sharp reversible placement for adjoint-orbit spheres

Let \(G\) be compact connected semisimple of rank \(r\ge2\)
and give its Lie algebra an invariant Euclidean metric.
Take the unit sphere in the Lie algebra and the algebra of
polynomials invariant under the adjoint action. The quotient
rank is \(k=r-1\). For any finite invariant polynomial marks
of this gradient rank the directed and reversible minima are
respectively \(r-1\) under (AC2) and \(r\) without it.
In particular this includes simple Lie algebras of arbitrarily
high rank where the invariant quadratic forms are only multiples
of the ambient norm.

Here are the details of the upper bound. Use the compact
maximal-torus and root-space structure, including the reflection
description of the Weyl group, from
[Meinrenken, Lie Groups, §§9–12](https://www.math.toronto.edu/mein/teaching/LectureNotes/lie.pdf#page=61).
Write \(\mathfrak t\) for the Cartan subalgebra, \(W\) for
the Weyl group, and \(\delta=\prod_{\alpha>0}\alpha\) for the
product of the real positive root forms, of degree \(h\).
Thus \(D=\dim\mathfrak g=r+2h\). The orbit map from
\(G/T\times\mathfrak t_{\rm reg}\) to the regular Lie algebra
has the ordinary finite multiplicity \(|W|\), and Jacobian
a constant times \(\delta^2\). Indeed the differential at
a Cartan point \(x\) is identity in the Cartan directions
and \([\,\cdot\,,x]\) on the orthogonal complement, acting on
each root plane by a rotation and scale \(|\alpha(x)|\).
The singular complement has zero measure as the image of
the lower-dimensional root walls under the same parametrization.
Passing to spheres gives the quotient probability on the
Cartan sphere as a constant times \(\delta^2\) times ordinary
round probability, on \(W\)-invariant functions.

The rank statement can also be checked without a presentation
of the invariant polynomial ring. Restriction of invariant
functions gives at most \(r\) ambient independent differentials,
by the orbit dimension. A regular point on the Cartan sphere
has a neighborhood disjoint from all its nonidentity Weyl
translates. Extend \(r-1\) compactly supported chart functions
there equivariantly to all the translates and then invariantly
through the regular sphere, with support away from the singular
set. Independent differentials remain independent after
\(C^1\) polynomial approximation on the sphere and averaging
over \(G\). For the approximation, smoothly extend the chart
functions in an annulus with a cutoff, approximate on a containing
cube by the ordinary multivariate Bernstein polynomials, and
differentiate their first differences. Uniform convergence of
the derivatives follows from uniform continuity of the original
derivatives and the binomial mean-square estimate.

For an invariant smooth function the Euclidean radial Laplacian
on the regular Cartan set is
\[
               \delta^{-2}\operatorname{div}_{\mathfrak t}
                             (\delta^2\nabla_{\mathfrak t}).
\]
This follows by the Jacobian and tangential orthogonality,
or integration by parts against arbitrary invariant tests on
a regular patch. The alternating polynomial \(\delta\) is
harmonic, since its Laplacian is alternating of smaller degree
and every alternating polynomial is divisible by all the
distinct wall forms. Hence multiplying an invariant harmonic
of degree \(j\) by \(\delta\) on the Cartan subalgebra gives
an ordinary harmonic there of degree \(j+h\).

After normalization, multiplication by \(\delta\) is an
isometry onto the alternating space of the Cartan sphere.
Surjectivity follows by division almost everywhere, using
the weighted probability just computed. Invariant harmonics
are complete by ordinary spherical decomposition and invariant
averaging. Give the auxiliary Cartan harmonics of degree \(l\)
the energy
\[
              l(l+r-2)-h(h+r-2)\qquad(l\ge h),
\]
using zero on the finitely many lower degrees. On the alternating
space these are exactly \(j(j+D-2)\). Multiplication by an
invariant mark on the original sphere becomes multiplication
by its Cartan restriction, still a polynomial. These restrictions
have values in the original joint image. The full auxiliary
Cartan sphere has the ordinary orthogonal harmonic label in
\(r-1\) coordinates with bounded shifts, including the circle
case by characters. Its extra low energies are discarded in
the hybrid core.

Lemma RC now gives the reversible upper in \(r\) coordinates.
It is important that one does not use the full auxiliary
eigenbasis divided by \(\delta\) in the site quadrature:
those values could be arbitrarily large near a root wall.
The conditional covariance correction in (RP7)–(RP8) avoids
that division entirely. The directed upper and both lower
bounds follow from partial-rank on the original invariant
algebra, since (P1) holds by orthogonal invariance.

## 8. Nonnegative curvature in the geometric rank identity

The nonnegative curvature condition in partial-rank §8 cannot
be dropped, even in constant curvature and for a bounded
analytic mark. In dimension two use the complete metric on
\(\mathbb R^2\)
\[
        ds^2+J(s,y)^2dy^2,\qquad
        J(s,y)=\cosh s+\tfrac12\sin y\,\sinh s .
\]
It dominates a fixed positive multiple of the Euclidean
metric because \(J\ge\tfrac12\cosh s\). Its curvature is
\(-J_{ss}/J=-1\), as follows directly from the Christoffel
symbols \(\Gamma^s_{yy}=-J J_s,\ \Gamma^y_{sy}=J_s/J,\
\Gamma^y_{yy}=J_y/J\). It is thus analytic and locally
symmetric. For \(f=\tanh s\),
\[
       \Gamma(f,f)=(1-f^2)^2,\qquad
       \Delta f=f''(s)+\frac{J_s}{J}f'(s),\qquad
       \partial_y(J_s/J)=\frac{\cos y}{2J^2}.
\]
The gradient algebra has rank one, and adjoining the
Laplacian already gives rank two. Products of \(k\)
independent copies with the \(k\) indicated marks give
rank \(k\) and Laplacian rank \(2k\). This concerns the
complete locally symmetric extension itself, not a compact
positive-curvature comparison.

In the two-dimensional example the normal determinant from
the central section \(s=0\) is precisely \(J(t,y)\). It never
vanishes for real \(t\), but its derivative at zero is
\(\tfrac12\sin y\). The missing nonreal zeros are exactly
why the common-real-singular-times argument cannot determine
the trace in negative curvature.

### 8.1. From one mark to the entire dimension

The largest possible rank jump occurs for **one bounded
analytic mark on hyperbolic space of any dimension \(d\ge2\)**.
Set \(n=d-1\). Start with a totally geodesic hyperplane
in \(\mathbb H^d\), in coordinates
\(du^2+\cosh^2 u\,g_{\mathbb H^n}\). Use spatial coordinates
\(x\in\mathbb R^n\) of the unit hyperboloid
\((\sqrt{1+|x|^2},x)\) for the hyperplane. Replace it by the
graph \(\Sigma\) of
\[
     u=g(x)=\epsilon e^{-|x|^2}
        \sum_{i=1}^n\left(a_i x_i^2/2+b_i x_i^3/6\right)
\]
with distinct \(a_i\), all \(b_i\ne0\), and small
\(\epsilon>0\). The function and its first two covariant
derivatives are \(O(\epsilon)\) uniformly: the metric
components are \(\delta_{ij}-x_i x_j/(1+|x|^2)\), the inverse
is \(\delta_{ij}+x_i x_j\), and the Gaussian dominates all
polynomial factors. Thus the graph is complete and its shape
operator \(A=\nabla N\), with upward unit normal, has norm
less than \(1/2\). Explicitly the normal is the normalization
of \(\partial_u-\cosh^{-2}g\,\nabla g\); differentiating it
along the graph gives a bound by a fixed multiple of
\(|g|+|\nabla g|+|\operatorname{Hess}g|\) when these are small.

At zero \(g=dg=0\) and the base metric has zero first
derivatives. In an orthonormal tangent frame there the
shape matrix is \(-\epsilon\operatorname{diag}(a_i)\) and
the derivatives of its diagonal entries are
\(-\epsilon b_i\,dx_i\). Indeed in the first derivative of
the shape formula, the warping term from \(\tanh g\) has
zero differential there, the normalized normal and inverse
induced metric contribute no first-order changes of the
coefficients, and only the third derivatives of \(g\)
remain. Consequently the distinct principal curvatures
\(\kappa_i\) have independent differentials, by first-order
perturbation of simple eigenvalues.

Pull back the hyperbolic metric by the global normal
displacement map \((s,x)\mapsto\exp_x(sN(x))\) of \(\Sigma\).
The transverse Jacobi matrix in a parallel frame is
\[
                  \cosh s\, I+\sinh s\, A_x.
\]
It is invertible everywhere and its least singular value
is at least \(\tfrac12\cosh s\). Hence the pullback is a
complete simply connected analytic metric of sectional
curvature \(-1\), dominating the product metric up to a
fixed factor. This already gives the required global
example without an injectivity assumption on the normal
displacement. Equivalently the resulting manifold is
hyperbolic space.

Again \(f=\tanh s\) has gradient-algebra rank one.
For the Laplacian algebra take also gradient pairings,
available by the product rule. After localizing by
\(f'=1-f^2\), one can apply \(\partial_s=\Gamma(f,\cdot)/f'\)
and form
\[
 M=\frac{\Delta f-f''}{f'}
      =\sum_{i=1}^n
         \frac{\sinh s+\kappa_i(x)\cosh s}
              {\cosh s+\kappa_i(x)\sinh s}.
\]
Each summand solves \(u'=1-u^2\) with \(u(0)=\kappa_i\).
Its derivative of order \(j\) at zero is a polynomial in
\(\kappa_i\) of degree \(j+1\) with leading coefficient
\((-1)^j j!\), by iteration of
\((1-u^2)d/du\). Therefore \(M,\partial_s M,\ldots,
\partial_s^{n-1}M\) on the central section determine the
first \(n\) power sums of the principal curvatures by an
invertible triangular change. Their tangent differentials
are independent at the origin by the Vandermonde determinant.
Together with \(df\) this yields rank \(d\). Localization
at a nonzero denominator does not increase differential
span at the point by the quotient rule. This proves the
maximal jump from rank one to rank \(d\).

## 9. Clifford systems and lifted projective measurements

Let \(P_1,\ldots,P_s\) be a symmetric Clifford system on
\(\mathbb R^{2l}\), \(s\ge2\). Thus
\(P_i P_j+P_jP_i=2\delta_{ij} I\), with real symmetric
matrices. Take the coordinates \(u_i=\langle P_i x,x\rangle\)
on the unit sphere, or any polynomial measurements of these
coordinates attaining their full gradient rank. The reversible
minimum is \(k+1\), where \(k=\min(s,l)\).

Indeed each \(P_i\) is trace free by conjugation by a different
matrix in the system. Direct differentiation gives
\[
       \Delta_S u_i=-4l u_i,\qquad
       \Gamma_S(u_i,u_j)=4(\delta_{ij}-u_i u_j).
\]
The \(P_i x\) are orthonormal at every unit point, so
\(|u|\le1\). At a unit point in the \(+1\) eigenspace of
\(P_1\), the vectors \(P_2x,\ldots,P_sx\) are orthonormal
in its \(-1\) eigenspace of dimension \(l\), giving
\(s\le l+1\). The displayed differential identities are
identical to those of the first \(s\) coordinates on the
ordinary \(S^l\) with generator \(4\Delta_{S^l}\). The
equality holds on every polynomial by the chain rule.

The stationary polynomial moments agree recursively. On a
homogeneous polynomial of degree \(j\) the top term of this
operator is \(-4j(j+l-1)\) times the polynomial, and the
remaining term has degree \(j-2\). Integrate using zero
mean of a Laplacian and start with the constant. Compactness
then gives equality of the joint laws. Exponentiation on
finite degree filtrations gives equality of all heat words.
This proves the assertion by the ordinary sphere coordinate
model, whose quotient rank is \(s\) for \(s\le l\) and \(l\)
for \(s=l+1\). The first case uses the \(s\) individual
coordinate lines and the remaining orthogonal block of
the sphere; the second uses its full harmonic basis. The
same identification also handles polynomial marks of
smaller gradient rank whenever the corresponding smaller
ordinary sphere experiment satisfies one of the sharp tests.

For the standard complex and quaternionic projective spaces
the block criterion RP can be applied directly to their
Hopf lifts on the round sphere. Equip the base with its
submersion metric, allowing an overall time rescaling.
The unit scalar orbits there are great circles or great
three-spheres respectively, so the fibers are totally
geodesic. For a lifted function the horizontal gradient is
the lifted gradient, and tracing the Hessian in vertical
directions contributes zero. Tracing in an orthonormal
horizontal frame gives exactly the base Laplacian by the
submersion identity, which also follows by differentiating
the metric on basic fields in the Koszul formula. The
pushforward of round probability is the invariant base
probability by transitivity. Thus eigenfunctions lift to
spherical harmonics, gradient rank is unchanged, and the
stationary experiments agree. This transfers the rank-three
quadratic test and the higher block tests also to such
projective data and their finite isometric quotients.

## 10. Scope

The principal unresolved case for the order argument is a
genuinely multivariable angular ratio field of dimension at
least two which admits no useful splitting or auxiliary
orthogonal realization. No necessity of a radial or torus
symmetry is asserted. The new upper bounds give equality
at \(k+1\) in the stated classes. They do not prove or
disprove the reversible minimum \(k+1\) for every rank-three
or higher Laplacian algebra.
