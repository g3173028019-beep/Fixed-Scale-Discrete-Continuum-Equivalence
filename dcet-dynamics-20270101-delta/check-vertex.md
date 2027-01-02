# The reflected three-sphere: sign reflections, cubic integrals and singular phases

Use the reflected sphere, independent coordinate mirrors \(W\),
action space \(E\), and **jet-field** permutation group \(G\)
of [vertex](vertex.md). Write \(s=\dim E\). The metric and
observations in dimension three are under the hypotheses of
[NM](nonperiodic.md). All action inner products use the
Euclidean normalization in PA. A central integral is polynomial
in the momenta unless explicitly qualified.

The results of [vertex §§5–7](vertex.md) check out. In addition
every real sign line of \(G\) admits its individual orthogonal
reflection in \(G\), a cyclic irreducible plane forces continuous
symmetries, and a mirror-invariant central cubic cannot exist on
the reflected three-sphere. Section 4 gives the resulting finite
group list, §5 removes definiteness from the squared-length
arithmetic, §6 gives a common period for the vertex rays of the
determinant-one octahedral group, and §7 compares the full and
mirror-invariant centers. We use the all-degree polynomiality of
[AX](action-extension.md) as verified in [AR](audit-radial.md).

## 1. Audit of the vertex and period arguments

**The field convention matters.** The field in VI is generated
by the time jets of the prescribed mirror-invariant tuple. The
global meromorphic field of [AR](audit-radial.md) can be larger.
On a common regular germ the full meromorphic splitting group
embeds in \(G\) by restriction: its automorphisms fix the smaller
base and permute the same roots. Both groups act faithfully on
the action space. Consequently every \(G\)-invariant polynomial
in \(I\) extends as a global central polynomial by AR, and its
jet-field expression makes it \(W\)-invariant. One need not
assume equality of the two groups. The direct proof of VI also
works: the pole orders of the discriminant at the compact zero
section have a common finite bound, a maximal quotient of orders
is attained if there is any pole, and the projection of the
logarithmic derivative onto the span of the vanishing factors
has the nonzero residue stated there. The real projection matrix
in that step is constant for the fixed active set of factors.


**Recurrence at all states.** Every homogeneous central
Hamiltonian has recurrent trajectories through every cotangent
state. At a regular generic starting state this is translation
on the lifted torus. At an arbitrary nonzero state take generic
starts converging to it, with one of finitely many phase conventions
and a common lift. The maps from the compact phase torus are
uniformly Lipschitz on compact speed annuli by RA, or by VI
and PA. Pass to a uniform limit. The velocities of the central
Hamiltonian have a convergent subsequence by the all-degree
polynomial expression on a bounded action set, or by PA applied
to that Hamiltonian. The central flow is complete, since it
preserves the proper kinetic integral. For each time the flow
identity passes to the limit. The given trajectory is therefore
a continuous image of a torus translation, hence recurrent.
At the zero section this assertion will only be used for degree
at least two, where the vector field vanishes. For degree one
the base flow is a Killing flow on a compact manifold, so the
same recurrence holds.

In particular both Euler exclusions of VA can be read directly
from recurrence. In (V3) the adjusted integral is central. Its
separatrix has strictly increasing \(M_2\), contradicting
recurrence of the actual state. For (V5) the \(M_i\) are global
round angular momenta, constant under the round part. Therefore
the displayed Euler separatrix has strictly increasing \(M_2\)
also under the sum with the round flow, with the corresponding
constant time factor. This avoids needing to separate states
using a signal on the limiting axis.

**Proper moments in VT.** Nonnegativity of the quadratic line
projections follows either from the argument in §5 there or
by real lifts of the action data. If their generic ranks are
at least two, the rank-one base strata have codimension at least
one. The rank-zero strata have codimension at least two: a
hypersurface patch where the form vanishes would give an open
set of transverse trajectories hitting it, contradicting
nonzero analyticity of the integral. Thus the joint positive
domain has complement of real codimension at least two and
is connected by transversality to the analytic strata.

The period assertion first holds on one nonempty patch by
rationality of each sign line and the common finite phase lift.
It extends to the connected positive domain by analyticity of
the complete flows. Properness into the open orthant follows
from the expression for \(H\), not from any positivity requirement
on the eigenvalues of the action matrix individually.
[Bjorndahl and Karshon, Theorem 30](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B930E94943C7C26370B602AFE3C2A2C5/S0008414X00005824a.pdf/revisiting-tietzeanakajima-local-and-global-convexity-for-maps.pdf#page=16)
indeed permits properness into a convex subset of the dual space.
A regular fiber is a single orbit because each orbit is compact
and open in it by rank and dimension, and fibers are connected.
Even momenta and anti-symplectic reversal make that involution
an affine inversion on this orbit. Surjectivity of doubling gives
the forbidden fixed point, even with a finite torus kernel.

**The restriction in VS.** When one line gives a Killing field
and the Killing algebra is one dimensional, neither remaining
line projection can have generic rank one. Otherwise its square
root gives a second global field, independent on the initial
action chart. The connectedness argument therefore works for
the positive domain of just those two quadratics, across the
zero set of the first. Both flows preserve the fixed cotangent
manifold of the reversing mirror. At the vertex VA gives the
needed injectivity modulo the possible axial square. In the
translation case remove the coordinate supporting the first square.
The two residual diagonal forms remain independent on the
remaining plane by independence of all three before restriction.
In the rotation case invariance under the axial field equates
the two entries on its plane, so restriction to one of its axes
and the other direction is injective on the two-dimensional
commuting diagonal space. Hence the restricted pair is generically
regular and the argument of VT on the two-sphere applies.
This verifies the use of [Theorem R](review-nonperiodic.md)
in VS, conditional on VA and the hypotheses of that theorem.


**Limiting periods in VL.** For a fixed straight angular segment
the derivatives of the equi-Lipschitz maps restricted to that
segment converge weakly against \(L^1\) tests in local charts,
by integration by parts and approximation. This suffices for
the one-form identity, also on any lower-dimensional rational
subtorus. On \(T_F\) the equality relation for the limiting map
is translation invariant by density of the original time line.
Thus the orbit closure is the quotient by a closed subgroup.
For a periodic orbit the prime time coordinate is an isomorphism
of the image with a circle, so integrating the one-form over
each primitive period proves (V6), using that \(F\cap\mathbb Z^k\)
is a primitive sublattice. The rational-compression argument
of (V7) works under the stated definiteness hypothesis. At a
multiple root it is a labelled subsequential limit, rather than
an independently ordered vector obeying every linear relation,
that has to be used.

## 2. Dividing polynomial relations on the cotangent fibers

The next observation uses the full invariant-ring conclusion
of AX, not just its quadratic part. Let \(\mathbb K\) be the
field of global meromorphic fractions as in AR. Define
\[
   G_0=\operatorname{Gal}\big(\mathbb K^W(\lambda)/\mathbb K^W\big),
         \qquad \Gamma=\operatorname{Gal}
                        \big(\mathbb K(\lambda)/\mathbb K\big).
\]
With compatible choices of germs,
\[
                \Gamma\ \triangleleft\ G_0\ \le\ G ,
           \qquad G_0/\Gamma\text{ is elementary abelian of exponent }
                              \le2 .
\]
Indeed the original jet field lies in \(\mathbb K^W\), and in the
compositum \(\mathbb K(\lambda)/\mathbb K^W\) the restriction
to \(\mathbb K\) has elementary abelian image and kernel \(\Gamma\).
Restrict also to the splitting field over \(\mathbb K^W\), using
the extension of field automorphisms. In particular the
\(W\)-invariant central polynomial ring is exactly
\(\mathbb R[E]^{G_0}\).

For sufficiency use VI with the larger base field, or AR and
membership of the expression in \(\mathbb K^W\). For necessity
use AR on the full center and apply the \(G_0\) action to an
element fixed by the mirrors, using the open action image.
All the proofs of VC, VT and VS apply also to \(G_0\).
This distinction allows one to state conclusions for the true
mirror-invariant polynomial algebra without claiming it is
generated by the selected jets.

We use two elementary passage rules repeatedly.

* A quotient of two global central polynomial integrals which
  is polynomial in the momenta on a nonempty open base patch
  extends to a global central polynomial. Take a fixed degree
  bound there and solve the coefficient equations by multiplication
  by the denominator. All augmented minors vanish globally by
  analyticity. At a basepoint with zero polynomial denominator
  use geodesic transport to an open box over the regular set and
  interpolate, as in [AR3](audit-radial.md). Its expression as
  a function of actions must therefore be an ordinary polynomial.
* A real or complex global first integral which locally on a
  nonempty base patch is the \(b\)-th power of a homogeneous
  linear momentum with analytic coefficients gives a global
  Killing momentum on the simply connected complete analytic
  sphere. Indeed the product rule makes the linear root Killing
  on that patch; continue its real and imaginary parts as in VC.
  The power identity then holds everywhere. If the given power
  is central the root is central too, by applying the product
  rule to brackets with every polynomial integral.

### Every sign line has a pure reflection

**Theorem CR.** For \(G\), and also for \(G_0\), if an invariant
real line is a sign line then the group contains the orthogonal
reflection negating that line and fixing its orthogonal complement
pointwise. In particular after using VC, every such representation
splits as the direct product of independent sign changes on its
real character lines and a group on the remaining summand.

Use \(G'\) for either group. Write \(x\) for the linear coordinate
on the line, \(z\) for the complement and \(\chi\) for the sign
character. Suppose the reflection is absent. The action on the
complement is then faithful.

Interpolate the values \(\chi(g)\) on the orbit of a point
with trivial stabilizer in the complement, average with character
\(\chi\), and take a nonzero homogeneous component. The resulting
polynomial \(P(z)\) obeys \(P(g z)=\chi(g)P(z)\). By VI the
three expressions
\[
                  A=x^2,\qquad B=P(z)^2,\qquad C=xP(z)
\]
are global \(W\)-invariant central polynomials, \(AB=C^2\).

If \(A\) has generic covector rank at least two, as a quadratic
polynomial it is square-free on an open base patch. Then
\(A\mid C\) there. The quotient rule above would make \(P(z)/x\)
polynomial in the actions, impossible since \(P\) is nonzero
and independent of \(x\).

Otherwise \(A=L^2\) for a global nonzero Killing momentum \(L\),
by the rank-one argument of VC. Dividing \(C\) by \(L\) gives
a global central polynomial \(D\), since \(C^2=L^2 B\).
Every mirror preserves \(L\) up to a sign. Some coordinate mirror
\(R\) reverses it by the vertex first-jet obstruction to a fixed
Killing field. This mirror also reverses \(D\) since \(C\)
is fixed. Thus \(D=0\) on \(T^*B_R\) for the fixed hypersphere
\(B_R\).

Let \(Y\) be the Killing field of \(L\). It is normal to \(B_R\)
there, and nonzero on a relatively open part. If it vanished
identically on that hypersurface, every flow map would fix
it pointwise and have identity differential there by continuity
in the time parameter on the one-dimensional normal; hence it
would be the identity globally. The flow sweeps such a transverse
patch through an open set of basepoints. Over the original patch
\(T^*B_R\) is exactly the hyperplane \(L=0\) in each ambient
cotangent fiber, by the metric identification. The lifted
Killing flow preserves \(L,D\) by centrality, so \(D\) vanishes
on the entire hyperplane over the swept open set.

It follows that \(L\mid D\) there, giving the same impossible
quotient \(D/L=C/A=P(z)/x\). This proves CR. Since the lines
are distinct orthogonal character spaces by VC, their independent
reflections give the direct product assertion. In particular
any nonzero character line which is already a Killing momentum
does not allow a hidden coupling between its sign and the plane
action.

### Cyclic irreducible planes force two Killing fields

**Theorem CY.** Suppose the full meromorphic group \(\Gamma\)
acts on an invariant plane by rotations only, allowing trivial
or order-two image. Then there are two independent central
Killing momenta. In particular this holds for any plane with
rotation-only image for \(G\) or \(G_0\). It is incompatible
with a nonperiodic reflected three-sphere by NM.

Let \(z=u+iv\) in real orthonormal coordinates on the plane,
and let \(h\) be the rotation image order. The case \(h=1\)
is immediate. Otherwise the global complex central polynomials
\(Z=z^h,\ \bar Z=\bar z^h\) and real quadratic \(B=z\bar z\)
satisfy \(Z\bar Z=B^h\) by AR. For generic momentum rank at
least three, \(B\) is irreducible over the complex numbers
on an open base patch. Since it is real, it divides both \(Z\)
and \(\bar Z\). But \(Z/B=z^{h-1}/\bar z\) is not polynomial
in the independent action variables. The same contradiction holds
in rank one since \(B\) is a real linear square locally up to
a real sign and \(h\ge2\).

In the remaining rank two, \(B\) is positive semidefinite:
on the dense regular states choose local real root branches
on the corresponding chart, or use the simultaneous real lifts
of the action invariants in [MO1](monodromy.md). More explicitly
the simultaneous graph argument of [AR §4](audit-radial.md)
carries each fixed real quadratic to an orthogonally conjugate
expression on every regular chart. Thus one can factor
\(B=L\bar L\) with nonproportional complex linear forms whose
coefficients depend analytically on a base patch.

At each such basepoint unique factorization gives \(Z\) a scalar
times \(L^a\bar L^{h-a}\). By taking a smaller patch one may
fix the exponent: the distinct powers are linearly independent,
and the nonzero coefficients vary continuously in this moving
basis. If \(0<a<h\) one again obtains \(B\mid Z\), impossible.
Hence \(Z\) is locally a pure linear \(h\)-th power after taking
an analytic scalar root on a small patch. The real and imaginary
parts of the continued global linear momentum are independent
since the two linear factors were nonproportional. This proves CY.

## 3. Odd cubics on the reflected three-sphere

**Theorem CU.** There is no nonzero \(W\)-invariant homogeneous
cubic in the polynomial center. Neither \(G\) nor \(G_0\) admits
a nonzero invariant cubic on the action space.

Let \(K\) be such a cubic and use geodesic normal coordinates
\(x\) at a vertex with canonical momenta \(p\). The independent
sign reversals act simultaneously in the corresponding pairs
\(x_i,p_i\). Thus \(K(0,p)=0\); more generally only odd spatial
orders occur. Its Hamiltonian field preserves the vertex fiber:
the base velocity \(\partial_p K\) vanishes on it. Write
\(A_i(p)=\partial_{x_i}K(0,p)\). Then
\[
        A_i=p_i\sum_j c_{ij}p_j^2,\qquad
                  \sum_i p_i A_i=0 .
\]
The first assertion uses independent signs and cubic degree.
The second follows from geodesic invariance in normal coordinates.
Consequently \(c_{ii}=0,\ c_{ij}=-c_{ji}\). On the vertex
fiber the \(K\)-equations are
\[
                \frac d{dt}p_i^2=-2p_i^2\sum_j c_{ij}p_j^2 .
\]
If \(c_{ij}\ne0\), set all other coordinates to zero and use
nonzero initial \(p_i,p_j\). Both stay nonzero at finite times
and \(p_i^2\) is strictly monotone. This contradicts recurrence
from §1. Thus \(K\) vanishes to spatial order at least three.

In normal polar coordinates write
\[
     2H=P^2+G_s(v,\eta),\qquad
     K=\sum_{j=0}^3 P^{3-j}K_j(s,v,\eta),
                     \qquad K_j=O(s^{3-j}) .
\]
Each angular covector costs one inverse power of \(s\).
In the geodesic derivative the successive coefficients of
\(P^{4-j}\) are \(\partial_s K_j\) plus terms involving only
earlier indices, by the polar kinetic formula. Induction and
the displayed bounds give \(K_0=K_1=K_2=0\), and \(K_3\) is
independent of \(s\). It commutes with \(G_s\), hence with the
round angular kinetic energy by the limit of \(s^2G_s\).

On the round direction sphere write \(M=v\times\eta\).
The nonzero angular momentum determines a round orbit, so
\(K_3\) is a function of \(M\). Its restriction to each plane
through zero is an ordinary homogeneous cubic by fixing \(v\)
normal to that plane. It is a cubic polynomial globally:
in particular its restriction to every affine coordinate line
is a polynomial of degree at most three, since the line is
contained in some such plane. Interpolation on four distinct
values in each coordinate gives a single polynomial, homogeneous
of degree three by scaling. The mirrors act by even sign changes
on \(M\). Hence \(K_3=c M_1 M_2 M_3\).

If \(c\ne0\), on the invariant locus \(M_3=0\) the equation
\(\dot M=\nabla_M K_3\times M\) gives
\[
              \dot M_1=-cM_1M_2^2,\qquad
              \dot M_2=cM_1^2M_2 .
\]
Start with both coordinates nonzero, at any small fixed polar
radius. The trajectory remains there with radial momentum fixed,
and \(|M|\) is conserved. This again contradicts recurrence.
Thus \(K=0\) on an open patch and everywhere. The action claim
follows by VI or by the \(G_0\)-ring description and the open
action image.


## 4. The remaining finite groups in dimension three

Write \(D_h\) for the dihedral group of order \(2h\) in its
standard real plane. For a **nonperiodic** reflected three-sphere,
the following is an upper list for either of \(G,G_0\), up to
real orthogonal equivalence.

| Angular dimension | Allowed representations after the tests |
|---|---|
| \(s=1\) | impossible |
| \(s=2\) | two independent signs, \(D_4\), or \(D_6\) |
| \(s=3\), reducible | \(C_2\times D_4\) or \(C_2\times D_6\), with \(C_2\) the independent sign on the line |
| \(s=3\), irreducible | all signed permutations with even underlying permutation, all determinant-one signed permutations, or all signed permutations |

This is an exclusion list, not an existence assertion.
For \(s=1\) the frequencies are on one rational line with
fixed magnitude at unit speed, so the common-lift time periods
on generic states have a uniform common multiple and extend by
density. In dimension two, a cyclic plane is excluded by CY.
A plane action is rational in the cases here, since in the
reducible three-dimensional case the sign line is rational by
VC and its orthogonal complement is rational. A plane rotation
has rational algebraic-integer trace, so its order in an irreducible
plane can be only \(3,4,6\). Order three gives an invariant
cubic for the dihedral action and is excluded by CU. The
entirely split three-dimensional case is excluded by VS, and
CR gives the asserted direct products.

Here is a direct proof of the last row. Project a proposed
irreducible group \(G'\) to \(H'=\{\det(g)g:g\in G'\}\le SO(3)\).
It is again irreducible, rational in the given lattice basis, and
has rotation orders among \(1,2,3,4,6\) by the trace argument.
Counting the two fixed poles of every nonidentity rotation gives
\[
             \sum_j(1-1/n_j)=2-2/|H'|,
\]
where the \(n_j>1\) are stabilizer orders of the pole orbits.

Two orbits force a common fixed axis. With three, the possibilities
are \((2,2,h),(2,3,3),(2,3,4)\); the remaining numerical possibility
\((2,3,5)\) violates rationality. The first gives an invariant
line from the orbit of size two when \(h>2\), or an abelian
half-turn group when \(h=2\). There can be no more than three
orbits.

For \((2,3,3)\) the order is twelve, with three conjugate
half-turn axes. The centralizer of each half-turn has order four.
Besides rotations about that axis, of which there are just two
including the identity, centralizing rotations are half-turns
about perpendicular axes. Thus the three axes are mutually
orthogonal. For \((2,3,4)\) the order is twenty-four with three
order-four axes. A quarter-turn about one of them must interchange
the other two, so its square preserves each and they are again
mutually orthogonal. In both cases \(H'\) is therefore a group
of determinant-one signed permutations, containing the four
diagonal even signs. The underlying permutation image is respectively
\(A_3,S_3\) by cardinality.

If \(-I\in G'\) one obtains the full double of \(H'\).
Otherwise \(G'\) is the graph of a sign character on \(H'\).
That character kills the diagonal four-group since its three
nonidentity elements are conjugate and their product is one.
The only choices are trivial, or the permutation sign for
the order-twenty-four case. The trivial graph for order twelve and
the permutation-sign graph for order twenty-four both preserve
the cubic product of the three coordinates, contradicting CU.
This gives the last row.

If \(G_0\) is one of the three irreducible cases, the full meromorphic
subgroup \(\Gamma\) remains irreducible. Indeed \(G_0\) contains
the determinant-one tetrahedral four-group and its coordinate
three-cycle, and these lie in every normal subgroup giving an
elementary abelian quotient of exponent two. The cycle has odd
order and the three nonidentity diagonal elements are conjugate
with product one. This statement uses irreducibility of the
group over \(\mathbb K^W\); the jet group alone could be larger.
When \(s=m=3\), the regular angular tori are Lagrangian.
Consequently every polynomial first integral is central: on
the dense generic orbits it is constant around each torus, so
its Hamiltonian field is tangent to that torus by Lagrangian
dimension. Brackets with all other integrals vanish by continuation.
Thus in the irreducible \(G_0\) case the Killing algebra is zero,
and the full space of quadratic first integrals consists just
of multiples of the kinetic energy by (AR1).


## 5. Singular frequencies with two incommensurate twist eigenvalues

The only possible nonscalar twist in the three-dimensional list,
including phase dimension two, has a decomposition
\[
                S=aP+b(1-P),\qquad a b\ne0 ,
\]
where \(P\) is projection in \(E\) onto a rational sign line.
The complementary block is either a second rational sign line
or an irreducible plane. Thus \(P\) is a rational rank-one
projector in the ambient convention. Neither \(a/b\in\mathbb Q\)
nor definiteness is required below. In the irreducible case
one can take \(a=b>0\).

For a labelled limit \(\lambda_0\) on a unit state, use \(F\)
as in VL and put
\[
               h=\dim F,\qquad r=\dim\overline{\{G^t w:t\in\mathbb R\}} .
\]
Then
\[
          h-1\le r\le h .                                       \tag{CV1}
\]
In particular every periodic trajectory, including each axis,
has limiting frequency rank at most two even with irrational
eigenvalue ratio. A hidden circle forces the projection of the
sign line to \(F\) to be nonzero. If the actual orbit closure
has dimension \(h-1\), the angular direction killed on \(T_F\)
cannot be perpendicular to that line.

**Proof.** In the real rational subspace \(F\), the connected
kernel of the limiting torus map is a rational subspace \(K\)
of dimension \(h-r\). By (V8),
\[
                         u^t S^{-1}\lambda_0=0\qquad (u\in K).
\]
If \(\dim K\ge2\), choose nonzero rational \(u\in K\cap\ker P\).
Then \(u\cdot\lambda_0=0\), contradicting the definition of \(F\).
The same proves both additional assertions. More generally
if \(S^{-1}=cI+T\) with \(c\ne0\) and \(\ker T\) containing a
rational subspace of codimension \(l\) in \(E\), then
\(h-r\le l\).

### 5.1. Arithmetic without a definiteness assumption

There is a useful strengthening of the **length** part of VL
even when the rational compression is singular. Let
\(S=b S_0\) with \(b\ne0\) and the entries of the invertible
matrix \(S_0\) on \(E\) in a real field \(\mathbb F\) containing
\(\mathbb Q\). Set
\[
                    Q_F=P_F S_0^{-1}|_F .
\]
For a closed trajectory of prime time \(T\), (V6) gives
\[
         Q_F\lambda_0=b(T/(2\pi M))\,u,\qquad
                               u\in P_F\mathbb Z^k .
\]
In particular \(u\) lies in the range of \(Q_F\).
Solve \(Q_F v=u\) with \(v\) over \(\mathbb F\), by elimination
in rational coordinates on \(F\). The actual \(\lambda_0\)
may have an additional kernel component. Nonetheless symmetry
and the unit normalization give
\[
                 1=\lambda_0^tQ_F\lambda_0/b
                   =b(T/(2\pi M))^2\,u\cdot v .                 \tag{CV2}
\]
Thus \(|b|T^2/(4\pi^2)\in\mathbb F_{>0}\) even without
nonsingularity of the compression. For the preceding two-eigenvalue
case take \(\mathbb F=\mathbb Q(a/b)\). All squared-length ratios
of closed reflected geodesics belong to that same field. In
particular one cannot have two algebraically independent
squared-length ratios. An irrational ratio forces \(a/b\)
irrational, and a transcendental one forces \(a/b\)
transcendental.

When \(S_0\) is rational, the invisible subspace \(K\) in the
proof of (CV1) is contained in \(\ker Q_F\): for each rational
\(u\in K\), \(Q_F u\) is rational in \(F\) and orthogonal to
\(\lambda_0\). Thus \(r\ge\operatorname{rank}Q_F\), even for
indefinite twists. In particular rational definiteness is needed
neither for (CV2) nor for this lower bound.


## 6. The determinant-one octahedral case has periodic vertex rays

There is an additional restriction on one of the three irreducible
groups in §4.

**Theorem VO.** If \(s=3\) and \(G\) or \(G_0\) acts as the
determinant-one signed permutations, then all rays from either
vertex have a common period on the reflected sphere. This
conclusion concerns vertex rays; it need not give a common
period on the whole unit bundle.

Use the invariant homogeneous polynomials
\[
          B(X)=\sum_{i=1}^3 X_i^4,\qquad
          D(X)=X_1X_2X_3
                 (X_1^2-X_2^2)(X_2^2-X_3^2)(X_3^2-X_1^2)
\]
in orthonormal action coordinates. Both descend to mirror-invariant
central integrals. At every vertex the odd integral \(D(I)\)
vanishes on the whole cotangent fiber by simultaneous reversal.
Since \(S=c I_E\), \(c>0\), its unit lifts lie on a sphere
in action space and on the listed union of nine planes.

### 6.1. A first-jet test on the vertex fiber

Suppose the descending \(B\) is nonconstant on the unit covector
sphere at a vertex \(p\). There it is a polynomial of degree at
most two in the three squared components, on their affine
simplex. It cannot be constant on all three edges: their union
is connected, and after subtracting the common value the polynomial
would be divisible in the simplex plane by the three distinct
edge equations. Thus on some coordinate great circle its derivative
along that circle is nonzero on an open interval.

As in §3 the odd integral \(D\) generates a flow on the vertex
covector sphere, preserving each coordinate great circle and
preserving \(B\). This field is zero on that open interval
by the nonzero tangential derivative. It must vanish on an
open neighborhood in the covector sphere. Indeed take local
coordinates \((B,p_i)\) with \(p_i=0\) the specified circle.
A nonstationary orbit on a nearby fixed level of \(B\) would
follow a one-dimensional level arc. Such an orbit can be
recurrent only on a whole periodic circle of regular points
of that level.

For detail, the orbit near a nonstationary point fills an open
arc in the local regular level. A return arbitrarily close to
that point must revisit the same arc and hence forces periodicity,
by uniqueness. A periodic orbit meets the connected local level
arc in an open and closed set: it is compact and it fills the
level locally at each of its points there. This cannot happen
since that same arc meets a stationary point at \(p_i=0\).
Recurrence in §1 gives the assertion. Analytic continuation
and homogeneity make the field vanish on the entire vertex
cotangent fiber. Hence \(D(I)\), viewed as a function in normal
coordinates and momenta, has zero spatial first jet at the
vertex. By its odd spatial parity it vanishes to at least
third spatial order, so its Hamiltonian vector field and the
whole derivative of that field vanish there.

### 6.2. Vanishing through first order over a free action value

Here is the local compact-action fact used to interpret that
conclusion. It is the free-value case of [the local moment
construction](monodromy.md); we include an argument using only
the invariant polynomials. Let \(G'\) be either of the groups
in VO, and let \(X_0\in E\) be a lift with trivial stabilizer.
On a neighborhood of the corresponding orbit value the invariants
give a single analytic choice of the action vector \(I\) near
\(X_0\). Indeed invariant polynomials have spanning differentials
at a free point by prescribing first jets independently on the
finite orbit and then averaging. The orbit is determined by
invariant polynomials, for instance by interpolating on two
orbits. A finite generating list including the squared norm
therefore identifies the orbit space homeomorphically with its
closed image. All actual values have real lifts: on the dense
generic set use an embedding of the jet splitting field into
local labelled germs and the formula of VI. For \(G_0\) use
the same embedding over the mirror-invariant meromorphic field.
Then take limits using the squared norm. This justifies pulling
back the local analytic branch to an entire neighborhood of
the fiber.

On the inverse image of this neighborhood the lifted coordinates
Poisson commute, and their Hamiltonian fields generate an action
of a compact torus. Indeed they are fixed linear action combinations
on each local generic branch, up to permutations of a finite root
list. They preserve the lifted value and \(H\), hence are complete
on this neighborhood. For the integral lattice in the ambient
rational phase space a fixed common multiple of its periods works
at all generic points by the phase lifting bound, then everywhere
by continuity. The commuting action has full infinitesimal rank
at a dense set, by regular submersivity of the actions.

Suppose a polynomial \(F(I)\) has Hamiltonian field zero and
field derivative zero at a point of this free-value neighborhood.
Let \(U_a\) be the angular field for \(a=\nabla F(I)\) **frozen
at that point**, and write \(U\) for the matrix of angular fields.
Then \(U_a\) vanishes at the point and its derivative there is
\[
                    d U_a=-U\,\nabla^2 F(I)\,d I .
\]
Its square is zero since \(dI\,U=0\). The derivative at a fixed
point of a compact torus generator is skew-adjoint for an averaged
metric, hence is zero if nilpotent. The flow fixes the point
with identity derivative, so fixes a neighborhood by the exponential
map for that metric. Generic full angular rank forces \(a=0\).
Thus vanishing of the field through first order at a free value
implies vanishing of the ordinary action gradient.

### 6.3. Finite directions

A point belonging to exactly one of the nine planes of \(D=0\)
has nonzero ordinary gradient of \(D\) and trivial stabilizer
in the determinant-one signed permutations. In the full signed
permutation group its sole nonidentity stabilizer is the reflection
in that plane. By §§6.1–2, if \(B\) were nonconstant at the
vertex, every lifted action there would therefore lie on the
intersection of at least two planes, leaving just finitely many
possibilities on the unit shell. This contradicts nonconstancy
of \(B\).

Now \(B\) is constant there. Even on a single plane, its
restriction to the action sphere has finite fibers, by substituting
either \(X_i=0\) or \(X_i=\pm X_j\) in the two power sums of
degrees two and four.

The continuous orbit-valued map on that connected unit fiber
must therefore give a single finite-group orbit. At an axis
the limiting list has rational rank one by VL, so this holds
on the whole orbit by the integral permutations of the original
labels. The two vertices share an axis, hence their values agree
by conservation of the invariants along that geodesic. A common
period follows from the translation formula and common lift as
in [vertex (V10)](vertex.md). This proves VO.


### 6.4. A quartic criterion also for the other irreducible groups

For any of the three irreducible groups in §4, **constancy of
the single quartic \(B\) on the unit covectors at one vertex
suffices for a common period of the rays from that vertex**.
Consequently it suffices that the vertex rays in each coordinate
mirror be closed.

Indeed write \(B=b_0\) on the unit fiber. The homogeneous
polynomial \(F(I)=B(I)-b_0(2H)^2\) vanishes identically on that
whole cotangent fiber. By its even spatial parity its differential
vanishes there too, as do the momentum-momentum and mixed Hessian
blocks. Thus the linearization of its Hamiltonian field has
square zero. At a free lift the proof of §6.2 still gives
\(\nabla F=0\): the extra term \(U\nabla^2F\,dI\) has square
zero, and it commutes with the field linearization since the
two Hamiltonian fields commute and both vanish at the point.
The difference of commuting nilpotents is nilpotent, so the same
compact torus argument applies.

On the action sphere the equation \(\nabla F=0\) requires all
nonzero coordinates to have equal absolute value, giving finitely
many points. Nonfree lifts belong to the nine planes used in §6.3:
away from them all coordinates are nonzero with mutually distinct
absolute values, so even the full signed permutation group acts
freely. Constancy of \(B\) thus leaves only finitely many possible
lifts in either case. Finish by §6.3.

If every vertex ray in each coordinate mirror is closed, VL
restricts the lifts on their union to countably many rational
directions of fixed norm. Thus \(B\) takes only countably many
values on the connected union of the three unit great circles,
and is constant there. The degree-two polynomial test of §6.1
implies constancy on the whole unit fiber, proving the criterion.
In the determinant-one case of VO, the first-jet argument removed
this additional mirror hypothesis.


## 7. What can change after adjoining all meromorphic coefficients?

Suppose \(s=3\) and \(G_0=C_2\times D_h\) with \(h=4\) or 6
in the nonperiodic case. Write \((x,z)\) for the line and
plane variables, with \(z\) now a two-vector. Then
\[
 \Gamma=\Gamma_{\rm line}\times\Gamma_{\rm plane},
       \qquad \Gamma_{\rm line}\le C_2,\qquad
 \begin{cases}
        \Gamma_{\rm plane}=D_4,&h=4,\\
        \Gamma_{\rm plane}=D_3\text{ or }D_6,&h=6 .
 \end{cases}                                                    \tag{CV3}
\]
In particular no new quadratic directions appear on passing
from the mirror-invariant ring to the full center. When the
line remains a sign character there is no Killing field;
when it becomes trivial there is exactly one, in the line
direction. This uses that for \(s=m=3\) all first integrals
are central.

**Proof.** For \(\Gamma\) itself every nontrivial sign line
also has its own reflection. Indeed if it did not, the first
part of CR, now using the full center, would force that line's
square to have generic rank one. The resulting global Killing
momentum would be its linear root on the chart, up to a constant
sign. Thus \(\Gamma\) would fix the line pointwise by (AR1),
a contradiction. This proves the product assertion. The plane
projection contains all squares of elements of \(D_h\) because
\(G_0/\Gamma\) has exponent at most two. Its rotations therefore
contain the subgroup of order \(h/2\). It must contain reflections
by CY. This leaves only the stated possibilities and the additional
\(D_2\) when \(h=4\).

Suppose this last possibility occurs. In orthogonal coordinates
\(u,v\) on the plane the two squares \(A=u^2,\ B=v^2\) are
global nonnegative commuting central integrals. Their sign
lines are rational since the two reflection factors on the
plane have rational eigenspaces. If the first line is still
a sign line, the proper-moment proof of VT applies to all three
squares in the full ring.

It forces a global linear integral, impossible since \(\Gamma\)
then has no fixed vector.

Otherwise \(L=x\) is the unique Killing momentum up to scale.
Choose a coordinate mirror \(R\) reversing it and let its fixed
hypersphere be \(B_R\). The mirror fixes both \(A,B\). Indeed
for either one, the difference between it and its transform
by \(R\) is zero on \(T^*B_R\). The transform is still a
central quadratic, and as an action polynomial it depends
only on \(u,v\): the action of \(R\) on the full center is
the restriction of an element of \(G_0\) since its action
on \(\mathbb K\) fixes \(\mathbb K^W\) and extends to the
splitting field. The sweeping argument of CR shows that the
difference is divisible by \(L\) on an open patch, hence its
quotient is a global central polynomial. In action coordinates
a polynomial independent of \(x\) cannot be divisible by \(x\)
unless zero.

On the fixed cotangent manifold the two squares have independent
differentials somewhere. Otherwise, since their nonzero common
scalar combination is \(H\) there, their ratio to \(H\) would
be constant on the connected unit cotangent bundle of \(B_R\).
A nontrivial fixed linear combination of \(A,B\) would vanish
on \(T^*B_R\), contrary to the same sweeping and divisibility
argument. Neither square has generic rank one in the ambient
system since it would supply a second Killing field. Their
square-root flows therefore have periods on the connected joint
positive region as in VS, including its intersection with \(L=0\).
Restrict to \(T^*B_R\) and apply the proper-moment argument
there. One of the two restricted squares must give an intrinsic
Killing field, excluded by [Theorem R](review-nonperiodic.md).
This proves (CV3).
