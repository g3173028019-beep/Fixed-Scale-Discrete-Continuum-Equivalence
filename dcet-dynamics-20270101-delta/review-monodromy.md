# Effective angular velocities, entropy on singular sets and the laws on exceptional fibers

Use the connected analytic cover \(X\), action space \(E\) of
dimension \(s\), group \(W\), central polynomial map
\(p:E\to\mathbb R^N\), and its realization \(F:T^*X\to\mathbb R^N\)
from [MO](monodromy.md). Write \(\mu=p^{-1}F\) with values in
\(E/W\), \(C\) for the lifted action cone,
\(2J=|b|^2,\ 2H=b^\mathsf T S b\) when \(\mu(x)=[b]\),
and \(d=\dim X\). No invertibility of \(S\) is assumed.
The lattice convention is that of MO2. Coordinates on \(E\)
use the fixed Euclidean pairing unless noted.

The two different projections used here have different purposes.
The velocity of a **state** is reduced by its infinitesimal
isotropy, which may be nonzero on an exceptional fiber. The
velocity \(S b\) of an **action label** is the uncompressed
angular velocity. It is the one seen almost everywhere by
Liouville measure. Section 2 gives exact polynomial entropies
even for sets supported entirely on singular fibers. Sections
3–5 describe the coarse distribution and a canonical small-ball
conditioning of the action labels at exceptional velocities.

## 1. Checks of the cone construction and a finite isotropy test

I find the global real-lift, compact-action and chamber arguments
of MO1–MO4 valid. In MO1, extending just the complex equations
of the invariant ring would not guarantee a real point. The
product over the larger permutation group resolves this because
its coefficients are invariant under that entire group,
which is exactly the class already known to agree after a
change of regular chart in AX7. Substituting the global
central generators into that product gives a sum-of-squares
factor at an actual real permutation on every regular chart.
Analyticity gives one permutation on a connected chart.
Properness of the invariant map then closes the real image
argument. The action chart and its label lattice must be
changed together.

In MO2 taking a common denominator under the contour integral
is legitimate even if several orbit points give the same
value of the chosen linear functional at the central point.
The contour separates the cluster of the orbit of that point
under its own stabilizer. On the small branch ball an element
of its fixed subspace pairs equally with every member of
this cluster. Averaging by the stabilizer order, rather than
by the whole group order, gives the desired component.
The identity of the period maps at dense regular states
extends by continuity. The generating fields are complete
on the indicated saturated neighborhoods since every
individual trajectory stays on its compact central fiber.
The quadratic remainder argument in (MO2) is also valid at
a singular branch because \(2J-2\langle b,I_b\rangle+|b|^2\)
is nonnegative smooth with zero derivative there.

For use below let \(K=W_b\), \(E_K=\operatorname{Fix}(K)\).
On the joint relation \(p(b)=F(x)\) put
\[
 \begin{split}
  L_{x,b}
    &=\{(dp_b)^*c:\ (dF_x)^*c=0,\quad c\in\mathbb R^N\}
                                              \ \subset E_K,\\
  D_{x,b}&=E_K\cap L_{x,b}^{\perp}.
 \end{split}                                                       \tag{MV1}
\]
By (MO2) and finite-orbit jet interpolation,
\(\operatorname{im}(dp_b)^*=E_K\) and
\[
           (dF_x)^*c=d_x\langle(dp_b)^*c,I_b\rangle .
\]
Thus \(L_{x,b}\) is precisely the Lie algebra of the stabilizer
of the local \(T_b\)-action, and \(D_{x,b}\) has dimension
\(\operatorname{rank}dF_x\). No local choice of roots or even
of a smooth branch of \(b\) is needed to compute it. The
differential here is on the full cotangent bundle, before
restriction to an energy shell. By homogeneity
\(\langle b,L_{x,b}\rangle=0\), so \(b\in D_{x,b}\).

Only finitely many pairs \((K,L_{x,b})\) occur. Indeed \(K\)
belongs to a finite list. On a compact annulus the graphs
of the orthogonal projectors in (MV1) are globally subanalytic
using finite analytic charts, matrix operations and quantifiers
over finite-dimensional linear equations. Each \(L_{x,b}\)
is the Lie algebra of a closed subgroup of a torus with the
fixed rational lattice, hence rational. A countable definable
set of projectors is finite by cell decomposition. Homogeneity
handles all positive dilations, and at the zero section the
same compact-chart argument applies separately. This gives
another direct route to the finite hyperplane list in MO3:
for every nonzero \(L\) use \(L^\perp\), and also include the
fixed subspaces of the nonidentity elements of \(W\).
For a smaller rational subspace on a face, its infinitesimal
stabilizer is just its intersection with \(L\).

In MO4 the connection forms dual to the infinitesimal periods
exist because those directions have full rank. Averaging a
metric gives an invariant complement even at points of
nontrivial finite isotropy. In the product trivialization
the remaining horizontal terms involving \(du_i\) disappear
in the fiber volume since all \(s\) moment differentials
already occur from the \(s\) vertical pairings. Integrating
an exact horizontal term contributes zero by Stokes on the
closed level: when differentiating the product of the
connection forms, each derivative of a connection form
is horizontal and leaves too few vertical factors. Thus the
density is the homogeneous chamber polynomial of degree
\(d-s\) asserted there. One must divide by \(|W|\) if
integrating over **all** labeled chambers rather than over
one representative of each free orbit. The walls carry no
Liouville mass by the nonzero analytic central equations
in MO4.

## 2. Exact complexity of the central flows, including all singular strata

Take a compact positive speed annulus or one compact positive
energy shell \(Y\). Choose any finite list of invariant polynomials
\(Q_1,\ldots,Q_m\) on \(E\). Their central Hamiltonian flows
commute, and all trajectories stay in the prescribed shell
or annulus. Use the joint time cube \([0,T]^m\), with the
usual orbit diameter. Write \(p_U,p_c,p_B\) for the fixed-horizon,
countably stabilized, and variable-horizon polynomial exponents
of [SE §1](singular-entropy.md), now with this cube. For a
nonempty subset \(Z\subseteq Y\), take every lift \((x,b)\)
of \(x\in Z\). On each nonempty type \((K,L)\) of (MV1) form
the bounded set of effective velocity tables
\[
 \mathcal V_{K,L}(Z)=
  \{(\operatorname{pr}_{D}\nabla Q_1(b),\ldots,
      \operatorname{pr}_{D}\nabla Q_m(b)):
          x\in Z,\ p(b)=F(x),\ W_b=K,\ L_{x,b}=L\},
                \qquad D=E_K\cap L^\perp .                       \tag{MV2}
\]
The table lies in \(D^m\). Including all lifts or using a
single lift per finite orbit makes no difference to the maxima
of the dimensions below, by finite orthogonal equivalence.

**Theorem MV.** For every such subset,
\[
 \begin{split}
     p_B(Z)&=\max_{K,L}\dim_H \mathcal V_{K,L}(Z),\\
     p_c(Z)&=\max_{K,L}\dim_P \mathcal V_{K,L}(Z),\\
     p_U(Z)&\le\max_{K,L}\overline{\dim}_B \mathcal V_{K,L}(Z).
 \end{split}                                                       \tag{MV3}
\]
If \(Z\) is globally subanalytic in the compact analytic charts,
all three exponents equal the maximal ordinary dimension \(r\)
of these images, and the sharp fixed-scale count is
\[
                  N(Z,T,\epsilon)\asymp_\epsilon (1+T)^r          \tag{MV4}
\]
for every sufficiently small fixed \(\epsilon>0\).
For a single whole central fiber the count is bounded, even
if the fiber consists of several different types of tori.
These conclusions do not require any regularity or
submersivity of the chosen level set.

**Proof of the upper bounds.** For a fixed vector \(v\in E_K\)
the scalar \(\langle v,I_b\rangle\) is a continuous choice
of root of (MO1) throughout the indicated neighborhood,
with \(\ell(y)=\langle v,y\rangle\). All coefficients are
analytic functions on the compact annulus, and the polynomial
is hyperbolic by MO1. The [real root Lipschitz bound](https://arxiv.org/abs/1309.2150)
therefore bounds the derivative of that scalar, uniformly
even when roots collide. Indeed at a point of the neighborhood
choose directional difference quotients using a subsequence
with fixed ordered root at the varying point. Its limit at
the base point is the chosen branch value, so the ordered
Lipschitz bound applies. For a finite list of orthonormal
bases of the possible \(E_K\)'s this gives one common bound
on the Hamiltonian generators and hence on their whole matrix.

For fixed \((K,L)\), the orbit map from
\(D/(D\cap\Lambda)\) to \(Y\) through a given state is
therefore uniformly Lipschitz in the angles: differentiate
the map at each phase using the generators there. This is
a fixed compact torus since \(D\) is rational. The group
acts locally in the sense of MO2 on a saturated neighborhood,
and the orbit itself stays on the compact central fiber.
The subgroup with Lie algebra \(L\) fixes the state and,
by commutation, its whole orbit. Thus the joint flow is
given exactly by translating this orbit map at the speeds
in (MV2). Arzelà–Ascoli gives a fixed finite uniform net of
orbit maps for any tolerance. No lower bound for a nontrivial
period outside the specified lattice is needed here.

For fixed time \(T\), intersect the cells of this net with
velocity boxes of width \(c_\epsilon/(1+T)\). The Lipschitz
angle bound gives diameter \(<\epsilon\) on the whole cube.
This proves the fixed upper bound in (MV3). For the
variable-horizon assertion cover each velocity image by
balls of small positive diameters \(\delta_j\) with arbitrarily
small total \(q\)-cost for \(q\) above the maximal Hausdorff
dimension. Use horizons \(T_j=c_\epsilon/\delta_j\) and the
same finite net, after shrinking \(c_\epsilon\). The total
time cost is at most a fixed multiple of \(\sum_j\delta_j^q\).
Arbitrarily large minimum horizons are allowed. If open covers
are required, take the closure of each initial-state piece
and then a small open enlargement, since the time cube of
that piece is finite and the diameter estimates have slack.
The packing upper bound follows by taking countable covers
of each velocity image and using the fixed upper bound on
the corresponding preimages. Here \(\dim_P\) denotes the
countably stabilized upper box dimension, equivalently packing
dimension as explained in [PB1](review-box.md).

**Proof of the lower bounds.** Cover each type of the joint
lifted relation by countably many small neighborhoods in the
state and the label. At a reference pair \((x_0,b_0)\) use
the single compact action of MO2 over \(b_0\). For nearby
lifts of the same type \(K\) is unchanged, so the local
projection to \(E_K\) is the actual lifted label there. Formula
(MO2) now expresses all the flows on that patch by this
same compact action. More explicitly the local \(I_{b_0}\)
and the \(I_b\) for a nearby lift with the same \(K\) agree
on smaller common branch neighborhoods, so their generators
agree.

At \(x_0\) the action in the directions \(D\) has injective
infinitesimal map. Choose a small angular radius \(\delta>0\)
so every angle in \(D\) of length exactly \(\delta\) moves
the reference point by a positive amount, uniformly by
compactness of this angular sphere. The assertion is vacuous
for \(D=0\). After arbitrary common angle translations the
two images still have a positive minimum separation by the
compact group of diffeomorphisms. Shrink the state patch
so this remains true when the two initial points are
different points in the patch. If a pair of velocity tables
differs in any column by at least \(\delta/T\), use just that
time variable until the angular difference first has length
\(\delta\). Thus a sufficiently small orbit-diameter piece
in this patch has velocity image diameter at most \(C/T\).
This conclusion uses only one local patch and does not impose
uniform freeness on other strata.

For every such patch, variable covers in the original space
give Hausdorff covers of its velocity image, giving the first
lower bound by countable stability. For every countable cover
of \(Z\) intersect its lifts also with all these patches.
The local estimate bounds the upper box dimension of each
resulting velocity image by the fixed polynomial exponent
of its corresponding original cover member. The countable
cover formula for packing dimension proves the second lower
bound. For a definable image of dimension \(r\), the standard
bounded subanalytic covering estimate gives \(O(\delta^{-r})\)
boxes at resolution \(\delta\). Some \(r\)-coordinate projection
contains a ball, and at least one of the countably many patches
carries positive outer projected volume. Its velocity spread
bound gives the matching \(cT^r\) lower estimate. For \(r=0\)
use finiteness of the image and nonemptiness of \(Z\).
This proves (MV3)–(MV4). \(\square\)

**A dimension drop on singular geodesics.** For the kinetic
flow alone the table on one type is \(S_D b\), where
\(S_D=\operatorname{pr}_D S|_D\), since \(b\in D\).
On the unit shell
\[
                 (S_D b)\cdot S_D^\dagger(S_D b)=1
\]
with the Moore–Penrose inverse. The dimension of this image
is at most \(\operatorname{rank}S_D-1\). In particular when
\(S\) is nonsingular, on the entire invariant locus
\(\{\operatorname{rank}dF<s\}\) the fixed-horizon exponent is
at most \(s-2\), unless the locus is empty. For \(s=1\)
the locus is necessarily empty since \(b\in D\) is nonzero.
When \(S\) is singular one must use the compression: a drop
in the rank of \(dF\) alone may remove only directions
already invisible to the geodesic speed.

For an individual lift the dimension of the closure of the
kinetic trajectory is the rational rank of the entries of
\(\operatorname{pr}_D S b\) in a period basis of \(D\).
Indeed its line is dense in the corresponding rational
subtorus, and the isotropy on this torus is finite. This
dimension of one orbit closure need not equal its entropy
exponent, which is always zero.

## 3. Projecting the full Liouville distribution to velocities

Let \(R=\operatorname{ran} S\) and \(r=\dim R\). In (MO5)
distribute each action orbit uniformly over all its lifts
and use ordinary Euclidean volume \(db\) on \(E\). Write the
resulting density as
\[
              g(b)=g_B(b)\quad(b\in B),
\]
and zero off the occupied chambers. Each \(g_B\) includes the
constant lattice Jacobian and the factor \(1/|W|\), so is
homogeneous of degree \(d-s\) and positive on \(B\). Boundaries
may be ignored for volume. The pushforward by \(b\mapsto Sb\)
has density on \(R\)
\[
           q(y)=\frac1{|\det(S|_R)|}
              \sum_B\int_{\bar B\cap S^{-1}y}g_B(b)\,d b_{\ker S}
                              \quad\text{almost everywhere}.     \tag{MV5}
\]
The integral uses Euclidean measure in the affine plane
\(S^\dagger y+\ker S\). Boundary overlaps are disregarded
almost everywhere. From ellipticity and (MO1)–(MO3),
\[
              b^\mathsf T S b\ge c |b|^2\quad(b\in C),
                \qquad |S b|\ge c|b|\quad(b\in C),               \tag{MV6}
\]
so these fibers are compact even if \(S\) is singular or
indefinite.

**Theorem MD.** There is a finite polyhedral fan on \(R\) such
that \(q\) is polynomial homogeneous of degree \(d-r\)
on every open chamber, strictly positive in an occupied one.
The same fan works for the pushforward after multiplying the
action density by **any polynomial** \(f(b)\). For \(f\)
homogeneous of degree \(l\), the new degree is \(d-r+l\).
The fan need not be rational if \(S\) is irrational.

To prove this, write the slice in \(\bar B\) in the affine
coordinates \(b=S^\dagger y+v,\ v\in\ker S\). Its inequalities
have constant left sides in \(v\) and linear right sides in
\(y\). The candidate vertices are linear functions of \(y\)
obtained by solving independent active constraints. Feasibility
and the incidences of facets and vertices are constant after
a finite linear subdivision of \(R\), using also the walls
of the image cones. On a full-dimensional occupied chamber
the slice has dimension \(s-r\) by the open mapping property
for the projection of the open cone. If \(r=s\) this means
one point. Barycentric subdivision on the fixed face lattice
gives simplices with vertices linear in \(y\), whose Euclidean
Jacobian is homogeneous of degree \(s-r\) with a fixed sign
choice for the determinant on the chamber. Integration of a
polynomial over the resulting fixed parameter simplices gives
the degree claimed. Formula (MV5) is the ordinary linear
change of variables on \(R\oplus\ker S\). This proves MD.

For \(y\) on the projected unit shell
\(\mathcal Q=\{y\in SC:y^\mathsf T S^\dagger y=1\}\), the
unnormalized shell law corresponding to \(\delta(H-1/2)\)
is given almost everywhere by
\[
                \frac{q(y)}{|S^\dagger y|}\,
                   d\mathcal H^{r-1}_{\mathcal Q}(y).              \tag{MV7}
\]
Indeed the energy factors through \(y\) and its gradient on
\(R\) is \(S^\dagger y\). For \(r=1\) use counting measure
on the two possible points. Formula (MV7) alone would not
provide the conditional distribution at an arbitrary
wall value. We give it next without choosing an arbitrary
version of a conditional law on a null set.

## 4. A canonical conditional distribution at every velocity

Here use the lifted cone law \(g(b)\,db\) with the Euclidean
ball convention on velocities. It is locally finite on bounded
velocity sets by (MV6). Fix **any** \(y_0\in SC\), including
a point of the lower-dimensional faces, and for every incident
chamber put
\[
      A_B=\bar B\cap S^{-1}y_0,\quad
      H_B=\operatorname{aff} A_B,\quad
      L_B=H_B-H_B,\quad f_B=\dim L_B .
\]
The notation \(f_B\) denotes a dimension here. Use a fixed
inequality presentation \(\bar B=\{b:\ell_i(b)\ge0\}\).
Let \(J_B\) consist of the indices whose linear forms vanish
identically on \(A_B\). Define a transverse set
\[
       T_B=\{v\in L_B^\perp:\ \ell_i(v)\ge0\ (i\in J_B),\
                                       |S v|\le1\}.               \tag{MV8}
\]
Write the finite Taylor expansion
\[
              g_B(u+\epsilon v)=
                   \sum_{j=0}^{d-s}\epsilon^j g_{B,j}(u,v),
           \qquad u\in H_B,\quad v\in L_B^\perp .
\]
Let \(j_B\) be the first index for which this polynomial is
not identically zero on \(H_B\times L_B^\perp\). Finally set
\[
 \begin{split}
           e_B&=s-f_B+j_B,\qquad e=\min_B e_B,\\
           w_B(u)&=\int_{T_B}g_{B,j_B}(u,v)\,dv,\qquad
           a_B=\int_{A_B}w_B(u)\,d\mathcal H^{f_B}(u).
 \end{split}                                                       \tag{MV9}
\]
The minimum runs only over chambers with \(A_B\ne\varnothing\).

**Theorem MT.** Every \(a_B\) is strictly positive,
\(r\le e\le d\), and the exact small-ball exponent is \(e\):
\[
 \int_{|Sb-y_0|\le\epsilon}g(b)\,db
       =\epsilon^e\left(\sum_{e_B=e}a_B+o(1)\right).
                                                                    \tag{MV10}
\]
The conditional action law in these balls tends weakly to
\[
 \boxed{\qquad
       \frac{\displaystyle\sum_{e_B=e} 1_{A_B}w_B\,
                                      d\mathcal H^{f_B}}
            {\displaystyle\sum_{e_B=e}a_B} .\qquad}              \tag{MV11}
\]
It is supported on the union of the full closed slices
\(A_B\) of the minimizing chambers. Each density \(w_B\) is
a polynomial on its affine slice, of degree at most
\(d-s-j_B\). At a regular interior velocity this agrees
with the usual slice formula. A chamber with a lower-dimensional
slice can disappear in the limit. Formula (MV11) also permits
several surviving pieces of different dimensions.

**Proof.** The set \(T_B\) is compact. Otherwise a limit of
normalized unbounded vectors would give a nonzero
\(v\in L_B^\perp\cap\ker S\) satisfying all the active
inequalities. From a relative interior point of \(A_B\)
one could move a sufficiently small positive distance along
\(v\), also respecting the strict inactive inequalities.
This contradicts the affine hull of \(A_B\).
The set \(T_B\) has interior in \(L_B^\perp\), by projecting
an interior vector of \(B\) to that subspace and scaling
down: every active inequality vanishes on \(L_B\).

Use orthogonal coordinates \(b=u+\epsilon v\) as above.
The Jacobian is \(\epsilon^{s-f_B}\). In the ball event the
active inequalities and velocity condition put \(v\in T_B\)
exactly, and the inactive inequalities tend to their tests
on \(u\) for almost every \(u\in H_B\). No inactive equality
can hold on an open part of \(H_B\), by its definition.
The allowed \(u\)'s stay bounded by (MV6). Thus the indicator
converges almost everywhere to that of \(A_B\times T_B\).
The argument includes \(f_B=0\), when the point of \(A_B\)
satisfies all the inactive inequalities strictly. Divide the
density by \(\epsilon^{j_B}\). It converges uniformly on
the bounded set of parameters to \(g_{B,j_B}\).
This polynomial is nonnegative on \(A_B\times T_B\) by
interior approximation and is not identically zero on
that full-dimensional relative product. Hence \(a_B>0\).
Apply dominated convergence likewise after multiplying by
any continuous function of the action on the bounded set.
This gives (MV10) and (MV11). Positivity on a dense relative
open subset gives the exact support. Finally
\(0\le f_B\le s-r\) and \(0\le j_B\le d-s\), as required.
\(\square\)

For a quotient velocity in \(SC/W\), take all its lifts or
use one lifted representative and then push (MV11) to
\(C/W\). Indeed for small balls the different center lifts
have disjoint balls and identical masses by \(W\)-invariance.
The convention of Euclidean conditioning matters at a wall.
An alternative transverse norm changes (MV8) and the weights,
while keeping the exponents and support.

## 5. Conditioning on the unit shell, and fiber dimensions

For \(y_0\in\mathcal Q\) of (MV7), condition the shell law itself
on \(|Sb-y_0|\le\epsilon\). Then (MV10)–(MV11) hold with
\(e_B\) replaced by \(e_B-1\), and \(w_B\) replaced by
\[
     w_B^{\rm sh}(u)=
          \frac1{|y_0|}\int_{T_B\cap y_0^\perp}
                              g_{B,j_B}(u,v)\,d v,                \tag{MV12}
\]
where the integral is in \(L_B^\perp\cap y_0^\perp\).
The prefactor is for the unnormalized shell measure from
\(\delta(H-1/2)\). It cancels from conditional probabilities.
The same chambers survive and their measures have the same
supports. The angular weights need not be identified by simply
restricting the full-space ball measure to the energy shell.

To check this, write \(w=\operatorname{pr}_{L_B^\perp} u\) for
\(u\in H_B\). This is fixed over the affine hull, with
\(S w=y_0\), \(y_0\cdot w=1\), and \(\ell_i(w)=0\) for all
active inequalities. Decompose the normal variable as
\(v+\tau w\), with \(v\in L_B^\perp\cap y_0^\perp\).
The volume Jacobian of this decomposition is \(1/|y_0|\).
At \(b=u+\epsilon(v+\tau w)\),
\[
             H(b)-1/2=\epsilon\tau+
                   \tfrac12\epsilon^2(v^\mathsf T S v+\tau^2).
\]
On the bounded normal set the root \(\tau=O(\epsilon)\) is
unique with derivative in \(\tau\) of magnitude
\(\epsilon(1+O(\epsilon^2))\). This accounts for the degree
drop of one. The active inequalities are independent of \(\tau\).
The new transverse set has interior in its own space since
one may subtract the \(w\)-component of a strict feasible
vector and then scale. Its leading density is nontrivial:
the lowest term \(g_{B,j_B}(u,v+\tau w)\) is independent of
\(\tau\). Indeed \(w-u\in L_B\), so a shift by
\(\epsilon\tau(w-u)\) only changes the base variable in \(H_B\)
by \(O(\epsilon)\), and the remaining radial shift by
\(\epsilon\tau u\) is absorbed by homogeneity, with factor
tending to one. Thus (MV12) follows from the same dominated
convergence argument. When the normal space after the
constraint has dimension zero use point mass one.

**A geometric bound on the full state fiber.** Write
\(Z_{y_0}=\{x:S\mu(x)=[y_0]\}\), using brackets in the velocity
orbit space. Its upper box dimension in a smooth ambient metric
is at most \(2d-e\), for the \(e\) of (MV9). At a unit velocity
value the same bound is obtained inside the unit shell.
In fact the squared distance to \([y_0]\) in the velocity
orbit space pulls back to a smooth nonnegative function
in a neighborhood of each point of this fiber. In a branch
near \(b\) with \(Sb=y_0\), that function is
\[
                |S y|^2-2\langle S y_0,I_b\rangle+|y_0|^2 .
\]
Here \(y\) is a nearby action label on the chosen branch.
The first part is invariant and \(S y_0\in E_b\) since \(S\)
commutes with the finite group. Nearby \(S y\) lies closer
to \(y_0\) than to any *distinct* orbit translate. Thus
the formula uses no differentiable selection of the full
action. Its gradient vanishes on the fiber. A uniform second
derivative bound near that compact set shows that the ambient
\(\epsilon\)-tube maps inside a velocity tube of radius
\(O(\epsilon)\). By (MV10) its volume is \(O(\epsilon^e)\).
Packing disjoint small ambient balls with centers on the
fiber proves the upper bound. On the unit shell both ambient
dimension and tube exponent drop by one. For the action
map itself replace \(S\) in this argument by the identity,
using \(J\) as energy when a shell is wanted. Then \(f_B=0\)
and the fiber bound becomes
\[
       \overline{\dim}_B \mu^{-1}([b])
             \le 2d-s-\min_{\bar B\ni b}\operatorname{ord}_b g_B.
                                                                    \tag{MV13}
\]
In particular no exceptional moment fiber can have larger
dimension than a regular fiber. At \(b=0\) the order is
\(d-s\), giving exactly \(d\), the dimension of the zero section.

## 6. Ranks of central quadratic tensors from the chamber density

A different singular projection, no longer proper on the action
cone, gives an exact rank test. Let \(A\) be a positive
semidefinite \(W\)-invariant matrix on \(E\), and write
\[
 K_A=\tfrac12 b^\mathsf T A b,\qquad
 J=\tfrac12 |b|^2 .
\]
The same symbols denote the global quadratic integrals on
the cotangent bundle. Write \(B_A(x)\) for the corresponding
cometric relative to the positive one of \(J\), namely the
nonnegative symmetric matrix in a \(J\)-orthonormal momentum
frame. Write \(r_{\max}=\max_x\operatorname{rank} B_A(x)\),
which is the generic rank by analyticity.

On each chamber \(B\), put \(M_B=\operatorname{span}
(\bar B\cap\ker A)\). Let \(j_B^0\) be the order to which the
chamber polynomial \(g_B\) vanishes transversally to \(M_B\),
meaning the smallest degree in the \(M_B^\perp\) variables
in its polynomial expansion over \(M_B\). Define
\[
      \gamma_A=\min_B\{s-\dim M_B+j_B^0\}.                        \tag{MV14}
\]

**Theorem MR.** The partition integral has a convergent power
series near \(\epsilon=0^+\) after the explicit lowest power:
\[
 \begin{split}
   \mathcal Z_A(\epsilon)
      &=\int_{T^*X}e^{-J-K_A/\epsilon^2}\frac{\Omega^d}{d!}
          =\epsilon^{\gamma_A}
                        \sum_{j\ge0} c_j\epsilon^j,\qquad c_0>0,\\
       \operatorname{rank} A&\le \gamma_A\le r_{\max}\le d .
 \end{split}                                                       \tag{MV15}
\]
In particular there are no logarithmic terms. Moreover
\[
 \gamma_A=r_{\max}
 \quad\Longleftrightarrow\quad
 \int_{\{\operatorname{rank}B_A=r_{\max}\}}
                (\det{}_+ B_A)^{-1/2}\,d\operatorname{vol}_{J}
                                   <\infty ,                       \tag{MV16}
\]
where the determinant is the product of the positive eigenvalues
and the empty product is one. In particular every **constant-rank**
central cometric of this kind has rank exactly (MV14).

**Proof.** Formula (MO5) gives an integral on each chamber with
exponent \(-(|b|^2+|A^{1/2}b|^2/\epsilon^2)/2\). Split
\(b=u+\epsilon v\), \(u\in M_B,\ v\in M_B^\perp\). Use the
inequalities of \(\bar B\) vanishing on the entire kernel
slice as the active inequalities on \(v\). On their cone
\(|A^{1/2} v|\ge c_B |v|\). Indeed a nonzero null vector
would enlarge the span of the kernel slice by moving a small
positive distance from a relative interior point, exactly
as in (MV8). Hence after dividing by
\(\epsilon^{s-\dim M_B+j_B^0}\) the integrands are dominated
by a fixed polynomial times a decaying Gaussian in \(u,v\).
The same limiting domain argument as in §4 gives a finite
strictly positive coefficient of that power. Taking the
smallest exponent proves the first asymptotic and
\(\gamma_A\ge\operatorname{rank}A\).

For convergence of the full series subdivide each chamber
further by the signs of the coordinates of \(A^{1/2} b\) in
a fixed orthonormal frame, and triangulate the resulting
pointed polyhedral cones. On each full-dimensional simplicial
piece the kernel intersection is a face, since nonzero ray
images in a common closed orthant cannot cancel. Write a
vector as \(u+\epsilon v\), where \(u\) ranges over the
cone of the kernel rays and \(v\) over the cone of the
remaining rays. These spans are now complementary rather
than necessarily orthogonal. The Jacobian is a positive
constant times \(\epsilon^{\#\{\text{remaining rays}\}}\)
for \(\epsilon>0\), and the integrand on a fixed product
domain is
\[
       g_B(u+\epsilon v)
       \exp\!\left[-\frac{(u+\epsilon v)\cdot(u+\epsilon v)
                                    +|A^{1/2}v|^2}{2}\right].
\]
Use the bilinear dot product when continuing \(\epsilon\).
Again \(|A^{1/2}v|\ge c|v|\) on this cone. For complex
\(\epsilon\) in a small disk the real part of the total
quadratic in the exponent before multiplication by \(-1/2\)
dominates \(c'(|u|^2+|v|^2)\). Thus termwise analytic integration
is legitimate. The finite sum gives the convergent series in
(MV15), with its already determined lowest power.

On the other hand, Gaussian integration over the original
cotangent fibers gives
\[
   \mathcal Z_A(\epsilon)=(2\pi)^{d/2}
      \int_X\det(I+\epsilon^{-2} B_A(x))^{-1/2}
                                    \,d\operatorname{vol}_J(x).
\]
The lower-rank set has measure zero. On its complement,
multiplying the integrand by \(\epsilon^{-r_{\max}}\)
gives \(\prod_{\lambda_i>0}(\epsilon^2+\lambda_i)^{-1/2}\),
increasing as \(\epsilon\downarrow0\) to a strictly positive
possibly nonintegrable function. Monotone convergence and the
power expansion give \(\gamma_A\le r_{\max}\) and (MV16).
\(\square\)

**Constant rank and rank drops.** At constant rank the expansion
after extracting \(\epsilon^{r_{\max}}\) has only even powers,
by the last integral and compactness. In fact on a connected
base the following converse holds:
\[
 \begin{gathered}
 \operatorname{rank}B_A\text{ is constant}\\
 \Longleftrightarrow\quad
 \gamma_A=r_{\max}\quad\text{and}\quad
           c_{2j+1}=0\ \text{for all }j\ge0 .                   \tag{MV17}
 \end{gathered}
\]
To prove this, suppose the right side holds and \(r_{\max}>0\).
The normalized integral is analytic as a function of
\(t=\epsilon^2\) through \(t=0\). For each nonnegative
integer \(n\), differentiate at \(t>0\). After multiplying by
\((-1)^n/n!\) the derivative integrand of
\(\prod_{\lambda_i>0}(t+\lambda_i)^{-1/2}\)
is a sum of positive terms. In particular it dominates
\[
       4^{-n}\binom{2n}{n}
        \left(\prod_{\lambda_i>0}(t+\lambda_i)^{-1/2}\right)
                              (t+\lambda_{\min,+})^{-n}.
\]
Pass to zero by monotone convergence on the maximal rank set.
If rank dropped anywhere, for every small \(\delta>0\)
the set of maximal rank points with
\(0<\lambda_{\min,+}<\delta\) would have positive volume by
continuity, density of the maximal rank locus and openness
of the strict inequality there. The integral of the product
factor over that set is strictly positive and finite by
(MV16). Thus the absolute Taylor coefficient would have
\(n\)-th root with lower limit at least \(1/\delta\), since
the central binomial factor has \(n\)-th root tending to one.
This contradicts a positive analytic radius. The zero rank
case is immediate.

**Lie-group consequence.** In the compact left-invariant
setting of [MO7](monodromy.md), take \(A=P_L\) for a
\(W\)-stable linear subspace \(L\) of the angular space.
The base cometric has constant rank by left invariance.
Hence the dimension of the subalgebra \(\mathfrak h_L\) is
exactly
\[
  \dim\mathfrak h_L=
       \min_B\left\{s-\dim\operatorname{span}(\bar B\cap L^\perp)
                 +\operatorname{ord}_{\operatorname{span}
                         (\bar B\cap L^\perp)}g_B\right\}.
\]
No rationality of \(L\) is needed for this dimension formula.
For a rational line the alternatives one and three of MG
therefore have distinct small-velocity volume exponents,
also when the cone itself has boundary. This uses actual
action-distribution data and does not infer the dimension
from the abstract invariant ring alone.

## 7. A singular twist with one genuinely hidden action

Take \(X=SU(2)\times SU(2)\) with the standard quaternionic
body momentum coordinates \(p_i\in\mathbb R^3\). Let
\[
     r_i=|p_i|,\qquad z_i=p_i\cdot e_3,\qquad
     c=z_1+\sqrt2\,z_2,\qquad
     H=\tfrac12(r_1^2+r_2^2+c^2).
\]
This is a positive definite cometric of the allowed type in
[CP](couplings.md). We use the natural rotation coordinates
here in place of orthonormalizing the ambient character rows.
They are fixed action-angle units, up to a finite period kernel,
and preserve all dimension and tube exponents.

On the dense set \(r_i>|z_i|\) the four commuting Hamiltonians
\(r_1,r_2,z_1,z_2\) generate periodic rotations of period
\(2\pi\). The first two act by right multiplication about the
respective fixed body momenta at unit rate, the last two by
axial right rotations with matching coadjoint change of the
momenta. Their acting tori have finite stabilizers: the two
axis directions on each factor are independent at this initial
state. The actual velocity vector is
\[
                       (r_1,r_2,c,\sqrt2\,c).
\]
It generates a dense four-dimensional phase torus generically,
because no nonzero integer relation holds identically among
these entries. The real velocity rank is three before energy
restriction. The kernel in the last two action slots is
irrational.

For clarity about the center, on generic trajectories every
polynomial first integral is invariant under all four rotations
by density. Thus \(r_i^2,z_i\) are central. Conversely all
central polynomial integrals are independent of the group
positions in body coordinates, by commutation with the momenta
of left translations. Invariance under independent axial
rotations then gives precisely the polynomial algebra generated
by \(r_i^2,z_i\): expand into the two complex transverse
coordinates and their conjugates and retain the zero weight.
Thus the sign ambiguity of the two radial labels is the actual
invariant-ring description here. Use the positive representatives
\(r_i\ge0\).

By spherical coordinates in each \(\mathbb R^3\), after integrating
out the transverse arguments, Liouville measure is a common
constant times
\[
             r_1r_2\,dr_1\,dr_2\,dz_1\,dz_2,\qquad |z_i|\le r_i .
\]
The velocity coordinates \(y=(r_1,r_2,c)\) therefore have density,
up to the same constant,
\[
       \frac{r_1 r_2}{\sqrt2}
        \left(\min(r_1,c+\sqrt2\, r_2)
                     -\max(-r_1,c-\sqrt2\, r_2)\right)_+ .         \tag{MV18}
\]
They are supported on the cone
\(r_1,r_2\ge0,\ |c|\le r_1+\sqrt2\,r_2\).
For \(r_i>0\) strictly inside that last inequality, conditioning
on the velocity makes \(z_1\) uniform on exactly the interval
in (MV18), with \(z_2=(c-z_1)/\sqrt2\). This remains true at
the internal walls where a choice of endpoint changes.

At \(r_1=0,\ r_2>0,\ |c|<\sqrt2\,r_2\), the interval shrinks
to \(z_1=0\). The density vanishes quadratically in \(r_1\),
giving the local exponent \(e=5\) in dimension three of
velocity space. The physical fiber has dimension seven:
six position coordinates and one transverse angle of the
second momentum. This attains the bound \(2d-e\).
For \(r_i>0,\ c=r_1+\sqrt2\,r_2\) the interval also collapses,
now to \(z_1=r_1,\ z_2=r_2\), but the density vanishes only
linearly, giving \(e=4\). Both momenta are fixed on their
axes and the physical fiber has dimension six, strictly less
than \(2d-e=8\). On that boundary the two rotations on each
factor coincide in their action at the state, so the effective
geodesic velocities are the two numbers
\(r_1+c,\ r_2+\sqrt2\,c\). This is exactly the distinction
between the full label projection and the stabilizer reduction
in (MV2).

The example has a strict gap between the number of independent
actions and the dimension of the velocity image without
changing the number of real parameters of the generic orbit
torus. Neither a conditional velocity law nor a count of
derivative ranks alone determines the dimension of every
singular state fiber.

## 8. A period normalization in the relative-equilibrium test

The linear system of [ME, (MO10)](monodromy.md) uses a
lattice homomorphism and a Euclidean transpose. To read its
arithmetic conclusion, use **radian coordinates on both
tori**, or **period-one coordinates on both**, transforming
the quadratic matrix in the latter case. Explicitly, if
\(v_i\) are primitive period vectors of the Cartan torus
(\(\exp v_i=1\)) and the angular coordinates of \(E\) are
the original character angles of period \(2\pi\), take
\[
                 q_i=\langle p,v_i\rangle/(2\pi),
        \qquad u=\sum_i u_i\,v_i/(2\pi).
\]
Then a lattice homomorphism has a rational matrix in the
chosen rational coordinates of \(E\), since its lattice is
\(2\pi M(E\cap\mathbb Z^k)\), and the Cartan pairing is
\(q\cdot u\). All field statements follow with this convention.
If instead \(q_i^{\rm per}=\langle p,v_i\rangle\) are literal
dual coordinates to primitive periods while \(S\) is kept
in the original radian angular units, the quadratic energy
matrix in those \(q^{\rm per}\) coordinates has an extra
factor \((2\pi)^{-2}\). For instance on a unit circle the
energy \(p^2/2\) becomes \((q^{\rm per})^2/(8\pi^2)\).
This convention does not change the finiteness statement.
The elimination itself is consistent: for two solutions
their difference \(d\) satisfies \(d\perp V,\ Sd\in V\),
so the energy is constant on the affine solution set.
For \(S>0\), \(P_V S^{-1}|_V\) is positive on \(V\) and
the stated velocity formula follows.
