# From the radial integral to all central degrees

Use the connected analytic cover, coefficient tuple, and ambient
Euclidean phase convention of [PA](phase-growth.md) and
[RA](review-PA.md). Write \(k\) for the number of frequency labels,
\(E\subset\mathbb R^k\) for their rational phase plane,
\(s=\dim E\), \(I\in E\) for the local actions, \(Q\) for orthogonal
projection to \(E\), and \(H=I^t S I/2\) on a regular chart.
We take the full-rank hypotheses of those notes. All dot products
of complexified vectors below are bilinear.

The pole removal and the quadratic-center conclusions in RA check
out. The all-degree argument of [AX](action-extension.md) works.
Combining the two identifies **the very group in RA6** as the one
governing the entire ring:
\[
     {\cal Z}\simeq\mathbb R[E]^\Gamma,\qquad
     \Gamma=\operatorname{Gal}(\mathbb K(\lambda)/\mathbb K),
                   \qquad \lambda=SI .                         \tag{AR1}
\]
Here \(\mathbb K\) is the fraction field of global complex-valued
real analytic functions on \(T^*X\). Use the permutation action
of this group on the \(k\) roots, restricted to \(E\).
There is no extra field extension or group obtained by starting
instead with all central derivatives. Section 2 gives a shorter
form of the valuation argument once RA is available. The two
valuation families in that proof and in RA should not be identified.
Section 3 recovers the orthogonal group representation from the
algebra with its pairing. Section 4 gives exact covering exponents
for joint central flows and §5 recovers the ambient rational plane
and permutation action from one additional unlabelled recurrence.

## 1. Audit of RA

### Initial clearing and removal of poles

The rational relation space is preserved by every automorphism
of the splitting field at the chosen regular germ, because rational
linear identities of labelled germs are field identities. Its
orthogonal projector \(Q\) commutes with those permutations.
Vandermonde inversion and the base inverse Gram formula then give
\(I\in\mathbb K(\lambda)^k\) equivariantly. In particular
\(q=I^tI\) is in \(\mathbb K\). This assertion by itself does not
give polynomiality.

The discriminant \(R\) clears the two amplitude denominators
in any product entering \(q\): even the same gap counted twice
is available to power two. After multiplying by the squared
base Gram determinant the expression is integral over every
analytic local ring, hence analytic since it already belongs
to the local fraction field. Homogeneity at the zero covector
is what produces polynomials on regular base fibers. Removing
the remaining base denominator by geodesic transport needs
only one open box of momenta at the missing basepoint. For
any fixed real time the transported identity on common regular
domains follows by clearing analytic denominators on the full
bundle times the time line. Interpolating at a determining list
in the open box then gives analytic tensor coefficients, agreeing
on all nearby good base fibers by polynomial uniqueness. This
verifies (RA2).

For \(N=k(k-1)>0\), examine any complex analytic divisor order
\(v\) with \(v(q)<0\), extended to the local splitting field.
The integral vector \(y=S^\dagger\lambda\) in \(W=\operatorname{ran}S\)
is the orthogonal projection of \(I\) to \(W\). The gaps are
the linear forms \(l_{ij}(y)\) of RA3. For \(K=R^a q^b\)
analytic as in that section, the logarithmic derivative projected
to \(W\) has the two terms
\[
              2a\sum_{i<j}\frac{l_{ij}^\sharp}{l_{ij}(y)}
                     +2b\,y/q .
\]
PA applies to the individual labelled gradient because its monic
identities on the initial germ extend as field identities for
this particular expression. The second term has strictly positive
order. To check the first, let \(m\) be the maximum gap order;
it is at least \(v(R)/N>0\). Divide the vector of gaps of order
\(m\) by one such gap and reduce it in the residue field.
The resulting vector lies in the image of the corresponding
constant matrix of forms by linear elimination, whether or not
\(y\) divided by that gap is integral. Pairing a preimage with
the reduced reciprocal sum after scaling gives exactly the number
of maximal gaps. This is nonzero in characteristic zero.

Consequently \(v(K)\ge v(R)/N\) for every such divisor.
Since \(\sigma=\inf v(R)/(-v(q))\ge1\), one obtains
\((a-1/N)\sigma\ge b\) for all positive integers \(b\le a\sigma\).
The choice \(\{a\sigma\}<1/N,\ b=\lfloor a\sigma\rfloor\)
contradicts this whether the infimum is attained or not. If
\(N=0\), (RA2) already suffices. This step is robust against
complex isotropic residues and a real kernel of \(S\).

On overlapping or disjoint components, the pairing of two
proposed quadratic radii equals twice the second on one open set
and twice the first on the other by Euler homogeneity. The
pairing is a single global analytic integral by PA. Thus the
radii coincide throughout. In particular the symmetric functions
of \(I=\theta_J\) are central polynomials.

### Global graph, deformation and quadratic ring

The real sum-of-squares graph test in RA4 is valid even though
the adjoining-root arguments elsewhere take place over complex
fields: this test is evaluated at actual real phase states.
The graph on a second component fills a relatively open patch
in its own linear graph, so a finite union of proper intersections
is impossible. Interchanging the two components gives simultaneous
conjugacy, including the same permutation for every linear
combination. For the frequency quadric the open image in
\(\operatorname{ran} S\) suffices for the Zariski closure even if
the visited cone is proper.

For the covering bound (RA6), the unit quadric in the matrix
range is smooth, and the whole set of visited velocities is
bounded by the radial estimate on the compact shell. A fixed
finite angular-map net then multiplies a velocity net at scale
\(1/(1+T)\). In the lower bound the uniform separation needed
is in state space, not necessarily in a chosen trigonometric
observable with possibly lost frequencies. Uniform convergence
of the torus maps near a generic reference follows by compactness
and convergence along its dense original line. The reference map
is a finite covering onto its image, so trajectories whose lifted
angles first reach a fixed sufficiently small separation do give
a uniform state separation. This reasoning does not require that
the new line itself be dense.

For the dimension count in (RA8) a linear slice through the
origin of the cotangent fiber is important. The Jacobi data
argument gives a regular covector where \(I\) has fiber rank
\(s\). The radial vector maps to the nonzero \(I\) by Euler's
formula, so it can be completed to an \(s\)-plane preserving
that rank. Restrictions to this one plane are injective on the
whole polynomial center by the open action image and analytic
continuation. In degree one a constant gradient follows from a
constant multiset and continuity; in degree two the independent
input is PB. The sufficiency of \(\Gamma\)-invariance follows
by integrality and normality as in §2 below. This verifies RA6,
including its use of the labelled splitting group rather than
the potentially larger group of quadric symmetries.

## 2. The all-degree identification in the original frequency field

This proof uses the essential-valuation argument of
[AX4–AX6](action-extension.md). We give the steps, in particular
the link to the original splitting group, a shorter local
ramification test, and a codimension-one consequence. With RA
available one may omit the effective-span reduction and the Nash
input from AX2.

### 2.1. The two fields and the common group

Put \(A=\mathcal Z_{\mathbb C}\) and \(F=\operatorname{Frac}A\).
Let \(L=F(I)\subseteq\mathbb K(\lambda)\). The \(s\) independent
coordinates of \(I\) in an orthonormal basis of \(E\) and the
ambient \(k\) entries are related by constant linear maps. Since
\(\lambda=SI\) we have
\[
                \mathbb K(I)=\mathbb K(\lambda).
\]
The action of \(\Gamma\) on \(L\) preserves \(F\) pointwise and
is faithful: fixing the \(I_i\) would fix the original roots.
The character entries on \(E\) are distinct as linear forms by
distinctness of the original \(\lambda_i\). Each \(I_i\) is
integral over \(A\) by PA applied to \(J\).

Every \(\Gamma\)-invariant polynomial in the entries of \(I\)
belongs to \(A\). It lies in \(\mathbb K\) and is integral over
the analytic local rings at every point, so is globally analytic.
Take homogeneous parts, which are polynomials in the covectors
by scaling at zero. They are central by their expressions on
the open chart and analytic continuation. It follows already that
\[
              L^\Gamma=F,\qquad
              L/F\text{ is Galois with group }\Gamma .         \tag{AR2}
\]
Indeed for an invariant fraction with coefficients in \(F\),
multiply numerator and denominator by the other orbit factors
of its denominator and average. Each resulting invariant polynomial
is an \(F\)-linear combination of orbit sums of monomials in \(I\),
which lie in \(A\). This proves the fixed-field identity before
knowing that any other element of the center is polynomial in
\(I\).

All first action derivatives of \(a\in A\) belong to \(L\):
PA on the simultaneous list of \(J,a\) gives
\(\sum_i I_i^l(\theta_a)_i\in A\) for \(0\le l<k\).
The Vandermonde matrix is invertible in \(L\); pairwise
differences of \(I_i\) are nonzero as germs by submersivity.
This also proves that \(\Gamma\) permutes the gradient entries
in exactly the same way as \(I\). The gradients are integral over
\(A\) by PA. The \(s\) ordinary action derivatives in the chosen
orthonormal coordinates preserve the field \(L\) by the quotient
rule and \(\partial_i I_j=\delta_{ij}\) in those coordinates.
The covariance rule extends to gradients of \(F\).

The linear slice in §1 injects \(A\) into a polynomial ring in
\(s\) variables. The invariant polynomials already give
transcendence degree \(s\), so \(F\) has this transcendence degree
and is finitely generated. In fact the rational function field
of that slice is finite over a rational subfield generated by any
transcendence basis of \(F\), since it is finitely generated and
algebraic over that subfield. Choose finitely many homogeneous
elements generating \(F\) as a field by taking constituent functions
in generating fractions.


### 2.2. The valuations that actually test the ring

Take the field \(M\) generated over \(\mathbb C\) by the finitely
many base coefficient germs of the field generators just chosen.
Write \(p\) for all \(d\) generic momentum coordinates. Then
\[
                     A=F\cap M[p].                             \tag{AR3}
\]
Restriction to the single real slice was used above to bound
transcendence degree; it would be unsafe to infer (AR3) from
polynomiality on just that slice. Here \(M\) retains the generic
base dependence. If a rational function over \(M\) is polynomial
in \(p\) over all meromorphic base germs it is polynomial over \(M\)
by division. Conversely, for a fraction \(P/Q\) in \(F\) polynomial
in \(p\) of degree at most \(j\) on the base box, solve for the
coefficients of a degree-\(\le j\) quotient by multiplication by
\(Q\). The augmented minors vanish throughout the base by analytic
continuation; multiplication by a nonzero polynomial is injective.
Thus the quotient extends analytically where \(Q\) is nonzero as a
fiber polynomial. At every remaining basepoint the same transport
and interpolation argument as in §1 removes the singularity,
now using all monomials through degree \(j\). The quotient is
central by the bracket rule, and so are its homogeneous parts
by grading. This proves (AR3).

Restrict the ordinary irreducible-polynomial orders of \(M[p]\)
to \(F\), retaining distinct nontrivial ones with value group
\(\mathbb Z\). Their valuation rings intersect in \(A\). Every
field element has finite pole support, and the residue fields
have transcendence degree \(s-1\). For the latter, the residue
in \(M(p)\) has degree of transcendence \(\operatorname{trdeg} M+d-1\).
The extension of residue fields adds at most
\(\operatorname{trdeg} M+d-s\), since independent residues lift
to independent elements over the smaller field by normalizing
a polynomial relation at a coefficient of least value. For the
opposite inequality lift independent residues and adjoin a
uniformizer.

A valuation \(v\) of this list is essential if some \(g\in F^*\)
has its only pole there. As in AX4 these suffice for testing
membership: in a nonempty inclusion-minimal pole set realized
by \(g\), all ratios \(v(a)/(-v(g))\) for \(0\ne a\in A\) must
agree throughout the set. Otherwise multiplying powers of \(g\)
and \(a\) in a suitable ratio strictly reduces that pole set
without emptying it. Agreement implies proportionality on \(F\),
hence equality by normalization. At an essential \(v\) the
valuation ring is the localization of \(A\) at its center. Indeed
for an integral \(a/b\) there, with \(a,b\in A\), let \(g\)
have single pole of order \(l\) there. Multiply both numerator and
denominator by \(b^{l-1} g^{v(b)}\). The denominator now has
value zero and both terms are in \(A\).

Write \(B\) for the integral closure of \(A\) in \(L\).
Then \(B\) is the intersection of the valuation rings of the
extensions \(w\) of all essential \(v\). Indeed if an element of
\(L\) is integral at all these valuations so are its conjugates.
Their orbit-polynomial coefficients belong to \(F\) and have
nonnegative order at every essential \(v\), hence belong to \(A\).
The other inclusion is immediate. In particular for each such pair,
\[
                I_i\in{\cal O}_w,\qquad
               \nabla_I {\cal O}_v\subset{\cal O}_w^s .         \tag{AR4}
\]
The latter follows by differentiating localized fractions using
the first-derivative integrality from PA.

### 2.3. Why the translations cannot acquire a pole

Write \(w|_F=e v\) with \(w\) normalized to group \(\mathbb Z\).
Let \(r\in F\) have \(v(r)=1\), and \(y_2,\ldots,y_s\) be lifts
of a residue transcendence basis in \({\cal O}_v\). Thus \(F,L\)
are finite algebraic over \(\mathbb C(r,y)\).

Use the local formal coordinates of AX5. Explicitly, in the
completion at \(w\) the residue field is finite separable over
\(\mathbb C(\bar y)\), by the residue lifting bound for vector-space
dimension. Lift it over \(\mathbb C(y)\) by taking a primitive
element and a simple-root lift; uniqueness is compatible with
the smaller residue field. Expansion in a uniformizer gives
a Laurent series field. After a finite coefficient extension
take an \(e\)-th root of the unit part of \(r\) and change the
parameter to \(u\) with \(r=u^e\). Orders of elements of \(L\)
are the exponents in \(u\). Elements of \(F\) have expansions
in \(u^e\). The operation \(u\mapsto\zeta_e u\) for a primitive
root fixes \(F\) and preserves \(L\) by normality. Its restriction
\(\sigma\) has order \(e\), because \(L\) has an element of value
one, and it fixes residues. This is the inertia generator used
below.

The derivations \(\delta_l=\partial/\partial y_l\) act coefficientwise
and \(\delta_r=e^{-1}u^{1-e}\partial_u\); their restrictions to
\(L\) agree with the algebraic derivatives by separability.
For \(g\in{\cal O}_w\), the \(\delta_l g\) are integral and
\(w(\delta_r g)\ge1-e\), since the constant term is killed.
We claim
\[
                       w(\nabla_I r)\ge e-1.                   \tag{AR5}
\]
By (AR4) it suffices to treat \(e>1\). For this purpose use
\[
       \delta_l y_j=\sum_i (\partial_i y_j)(\delta_l I_i)
                                      \quad (j,l\ge2)
\]
and take residues. The vectors \(\delta_l\bar I\) are independent
by this identity, and are fixed by the orthogonal matrix of
\(\sigma\), because \(\bar I\) is fixed and the matrix is constant.
Faithfulness in (AR2) forces this nonidentity matrix to be a real
reflection, so \(e=2\).

Now \(\overline{\nabla_I r}\) is fixed by that reflection, since
\(r\in F\) and the gradient is equivariant. But
\(\delta_l r=0\) also makes it orthogonal to all
\(\delta_l\bar I\), which span the fixed hyperplane. A real
orthogonal reflection has nondegenerate fixed hyperplane after
scalar extension. Thus \(\overline{\nabla_I r}=0\), proving
(AR5), including the zero-dimensional fixed plane when \(s=1\).
The chain rule
\[
     \nabla_I g=(\delta_r g)\nabla_I r+
                    \sum_{l=2}^s(\delta_l g)\nabla_I y_l
\]
therefore gives \(\partial_i {\cal O}_w\subseteq{\cal O}_w\).
All chain rules here use that \(L\) is finite separable also over
\(\mathbb C(I)\): it has transcendence degree \(s\), is finitely
generated, and the action coordinates are independent.

There is a geometric reading of this check. The residues \(\bar I_i\)
have transcendence degree \(s-1\) by the tangential rank calculation
(valid also for \(e=1\)). Thus the center on the action polynomial
ring is an irreducible hypersurface, say with equation \(D(I)\).
One has \(w(D)=1\). Otherwise every \(\partial_i D\) would vanish
at the same divisor, since the derivatives preserve \({\cal O}_w\)
and differentiating any element of order \(m>0\) lowers order by
at most one. This contradicts irreducibility in characteristic zero.
In particular the valuations that test the whole algebra do not
contract to a higher-codimension subset of the action chart. There
was no need to assume a finite projective map from a chosen
momentum slice to the action plane.


### 2.4. Polynomiality and the intrinsic group

Taking intersections gives \(\partial_i B\subseteq B\).
Every iterated action derivative of an element of \(A_j\)
is therefore integral over \(A\). A nonzero such derivative
of order greater than \(j\) is impossible. At any point where
it does not vanish, restrict its monic equation to a short
radial interval in the action chart. All coefficients become
polynomials in the scale with nonnegative powers, and the proposed
root is a nonzero constant times a negative power. The Laurent
identity on that interval would hold down to scale zero, contrary
to the bounded-root estimate. Taylor expansion gives ordinary
polynomiality of the stated homogeneous degree. Thus
\(L=\mathbb C(I)\), and (AR2) and §2.1 give (AR1), including
the real form by independence of the real action coordinates.

In particular the permutation group in RA6 and the matrix group
of AX3 have identical images on the full actions after matching
the orthonormal conventions. The splitting field of all central
gradients over the central fraction field equals \(L\):
Vandermonde gives one inclusion and \(I=\theta_J\) gives the other.
This identifies the group without choosing a branch of an arbitrary
higher-degree central Hamiltonian.

## 3. An inverse without any action labels

The center and its gradient pairing determine the **orthogonal
representation of the ambiguity group**, even without a preferred
frequency labelling. Merely counting the dimensions in each degree
would discard part of this information.

**Rigidity theorem.** For finite real orthogonal groups
\(\Gamma_i\le O(E_i)\), every unital real algebra isomorphism
\[
        \Phi:\mathbb R[E_1]^{\Gamma_1}\longrightarrow
                         \mathbb R[E_2]^{\Gamma_2}
\]
preserving \((f,g)\mapsto\nabla f\cdot\nabla g\) is pullback by
an affine isometry \(x\mapsto Cx+b\) with
\[
       C\Gamma_2 C^{-1}=\Gamma_1,\qquad b\in E_1^{\Gamma_1}.
                                                               \tag{AR6}
\]
The lift is unique up to postcomposition by \(\Gamma_1\).
If the isomorphism preserves grading, \(b=0\).

**Proof.** Complexify and pass to the fraction fields \(F_i\).
Each is the fixed field in the rational coordinate field \(L_i\),
since clearing the denominator by an orbit product represents
any invariant fraction by invariant polynomials. The two dimensions
are equal by transcendence degree. Extend the isomorphism to an
embedding \(L_1\to\overline L_2\) over it. Write \(z_j\) for the
images of the ordinary linear coordinates in an orthonormal basis
of \(E_1\), and \(x_i\) for such coordinates on \(E_2\).

The pairing extends to fractions by the quotient rule and uniquely
to separable algebraic extensions by differentiating minimal
polynomials in each entry. Thus
\[
                 \sum_l\partial_l z_i\,\partial_l z_j
                                      =\delta_{ij},
               \qquad \partial_l=\partial/\partial x_l .
\]
The square Jacobian has orthonormal columns as well as rows.
The derivatives commute on the algebraic closure by uniqueness of
extension of their commutator. Define
\(T_{ijk}=(\partial_i\partial_j z)\cdot\partial_k z\).
This tensor is symmetric in \(i,j\) and antisymmetric in \(j,k\),
by differentiating the column pairing. Cycling the indices gives
\(T=-T\), so all second derivatives vanish. The field of joint
constants is still \(\mathbb C\): the minimal polynomial of any
joint constant over \(\mathbb C(x)\) has constant coefficients
by differentiation and minimality. Hence \(z=Cx+b\) with complex
orthogonal \(C\). In particular the embedding is onto \(L_2\).
Conjugating the two fixed-field groups proves (AR6) over the
complex numbers, since an affine conjugate of the second linear
group must fix the origin and its common translated fixed point
\(b\). All lifts differ by postcomposition by \(\Gamma_1\).

Complex conjugation gives another lift of the same real
isomorphism. Thus \(\bar C C^{-1}=\gamma\in\Gamma_1\) and
\(\bar b=\gamma b\). But \(\bar C C^{-1}=\bar C C^t\) is positive
definite Hermitian. A finite-order such matrix is the identity.

Therefore \(C,b\) are real. If grading is preserved, the
pullback of the squared norm is homogeneous of degree two and
forces \(b=0\). Conversely the affine maps in (AR6) plainly
preserve the pairing. This proves the theorem.

In particular the graded pairing-preserving automorphism group
is \(N_{O(E)}(\Gamma)/\Gamma\), with translations by \(E^\Gamma\)
added in the ungraded case. If the original \(H\) is distinguished
in a graded isomorphism, its matrix \(S\) must also be carried by
this same orthogonal conjugacy. This identifies the group from an
algebra with its specified operation, not from the Hilbert series
alone. It does not require a choice of a smooth inverse at an
orbit singularity.

## 4. Covering growth for all central polynomials and joint times

Fix finitely many homogeneous positive-degree central Hamiltonians
\(K_1,\ldots,K_b\). They are polynomials \(F_1(I),\ldots,F_b(I)\)
in (AR1). The flows commute, preserve both \(H\) and \(J\), and
are complete on their compact invariant speed shells. On the
original unit shell \(2H=1\) set
\[
 r_H=\max_{x\in E}
        \operatorname{rank}
          \begin{pmatrix}
             (Sx)^t\\ \nabla^2 F_1(x)\\ \vdots\\ \nabla^2 F_b(x)
          \end{pmatrix}-1 .                                    \tag{AR7}
\]
The number \(r_H\) is intrinsic to the graded center with its
pairing, distinguished \(H\), and specified \(K_i\). Measure orbit
distance as the supremum of ambient state distance over the whole
time box \([0,T]^b\), allowing independent times for the flows.
Let \(N_H(T,\epsilon)\) be the least covering number at this
accuracy. Then for each sufficiently small fixed \(\epsilon>0\)
\[
          N_H(T,\epsilon)\asymp_\epsilon(1+T)^{r_H}.              \tag{AR8}
\]
The statement also holds for sampling at any one fixed positive
mesh in each time variable, using sufficiently small accuracy.

On \(2J=1\) the analogous formula uses the maximum on \(|x|=1\)
with the first row \(x^t\) instead, and here the \(F_i\) may also
be **inhomogeneous**. For a single homogeneous central Hamiltonian
\(K=F(I)\) of degree \(m\ge2\) strictly positive on every nonzero
real covector, its own shell \(K=1\) has exponent
\[
                   r_K=\max_{x\in E}\operatorname{rank}
                                     \nabla^2 F(x)-1 .          \tag{AR9}
\]
These are different assertions: even for a quadratic deformation,
the original unit shell and the deformed Hamiltonian's own unit
shell can restrict its frequency rank differently.

### The simultaneous graph and upper count

The polynomials for all the \(K_i\) and \(H\) transform by one
simultaneous permutation between regular charts. Indeed use the
graph of \(x\mapsto(Sx,\nabla F_1(x),\ldots,\nabla F_b(x))\) over
\(E\), including the first column \(x\). A sum of squared
defining errors is a polynomial on the whole ambient space,
by precomposing with orthogonal projection onto \(E\). Multiply
over row permutations. Its value on the actual action and
velocity columns is globally analytic by RA and PA, zero on
one open set. On a second regular chart the product thus vanishes
on a relatively open part of a polynomial graph. A polynomial
product vanishing on an open set has one identically vanishing
factor. Reversing charts gives equal dimensions, and the first
column identifies the action planes. The remaining columns then
identify the polynomials up to constants, fixed by homogeneity
or the identical constant part. For a nonhomogeneous family apply
this argument to the entire finite list of homogeneous components.

On \(2H=1\) velocities belong to the image of
\[
          x\longmapsto(\nabla F_i(x))_{i=1}^b,\qquad
          x^t S x=1,\quad |x|\le C .
\]
The norm bound follows from the global \(J\). At each point of
the quadric the restricted rank is exactly the rank of the matrix
in (AR7) at that point minus one. On each regular cone its maximum equals the displayed
global value since a maximal minor is polynomial and the rows
scale separately by nonzero powers under positive dilations.

For \(2J=1\) use the sphere instead. When \(s\ge2\) it is
connected and analytic, so any relatively open visited set attains
the maximal rank there. For \(s=1\) both shell directions have
rank zero. For the shell \(F=1\), compactness follows by positivity
and homogeneity on the whole real cotangent bundle. Its defining
row is in the Hessian row space by
\(\nabla^2F(x)x=(m-1)\nabla F(x)\), and it is nonzero there.
This gives (AR9), again using radial scaling for attainment.

In each case the bounded polynomial image of the truncated
algebraic shell is semialgebraic of dimension at most the
corresponding rank \(r\), by the differential rank bound on
smooth strata. Consequently it has a net of size \(O(\eta^{-r})\)
at scale \(\eta\). For instance use the first-order case of the
[Yomdin–Gromov algebraic lemma](https://arxiv.org/abs/2009.02082)
to cover by finitely many bounded-derivative parametrizations
of cubes after rescaling into a bounded box. The finitely many
row permutations do not affect the rate.

On the original generic tori the Hamiltonians generate
translations with the displayed velocities, divided by the
fixed lifting integer in the lifted coordinates. The local
identities extend around each torus by continuity along the
dense original trajectory. The same maps of tori on a different
shell are obtained by radial rescaling: the new shell function
is invariant under the old motion and constant on its generic
torus. This does not require the new flows to have dense orbits.
The common Lipschitz bounds from RA give a finite uniform net
of maps for fixed accuracy. In a time box the velocity net
needs only mesh \(c_\epsilon/(1+T)\), with a factor depending
on \(b\), by the triangle inequality. This gives the claimed
upper count first on generic tori and then on their closure
at each fixed horizon.

### The lower count

Use a regular action box where the restricted velocity rank is
maximal, and a generic reference point there. Its lifted torus map
has only a finite deck group of translations, and separates angles
at any one sufficiently small positive angular distance uniformly
over all initial angles. The separation persists across any two
sufficiently nearby generic torus maps.

Indeed a sequence of generic starts tending to the reference
has uniformly converging subsequences by RA, and every limit
agrees with the reference on the original dense line by
continuous dependence on that flow and the initial frequencies.
Hence all such maps tend to the reference uniformly. For radial
changes of shell the scaling factor varies continuously too.

The local rank theorem supplies a patch with \(r\)-dimensional
velocity coordinates. Choose \(\gtrsim T^r\) generic starts
in it separated in the velocity array by more than \(C/T\)
with a large enough constant, using density after choosing a
slightly more separated grid on the rank patch. For any pair
there is at least one column whose difference has size at least
\(C/(\sqrt b T)\). Run only that flow: its lifted angles,
starting at zero, reach the chosen small difference by time \(T\).
The corresponding states are separated by the preceding uniform
bound. This gives the matching lower count for all sufficiently
small fixed tolerances. The case of rank zero needs only one start.

Finally the continuous supremum on the time box is bounded by a
fixed multiple of its sampled supremum: round each time coordinate
down to its mesh and apply the residual bounded-time flows with
their common Lipschitz bound on the compact invariant shell.
The converse bound is immediate. Decreasing the sampled accuracy
if needed proves the assertion for a fixed mesh.

For example on the round action shell \(2J=1\), any homogeneous
\(F\) of positive degree \(m\ge2\) which is strictly positive on
the whole action sphere has generically full Hessian rank.
For each \(v\in E\) the coercive function \(F(x)-v\cdot x\)
attains its minimum, giving \(\nabla F(x)=v\). Surjectivity
precludes everywhere deficient rank. Thus this single flow
has the full exponent \(s-1\) on that shell and its own shell.
Positivity only on the visited action directions is a weaker
hypothesis; (AR9) remains valid without the surjectivity argument.


## 5. Recovering the ambient frequency convention with no row labels

Augment the graded center with its pairing, \(H\), and the
coefficients in the center of the original **unlabelled recurrence**
\[
                 P_H(z)=\prod_{\ell=1}^k(z-\lambda_\ell).
\]
These coefficients belong to the center by PA. Then even when
\(S\) has a kernel, the data determine, up to row permutation,
the ambient rational plane \(E_{\rm amb}\subset\mathbb R^k\),
its angular lattice \(E_{\rm amb}\cap2\pi\mathbb Z^k\), the
ambient geodesic twist (extended by zero off that plane), and
the actual permutation subgroup of the original recurrence.
This lattice refers to the stated ambient angle convention,
not a choice of sheet or a period lattice on a further lift.

Indeed by §3 use any orthonormal realization of the graded center
as invariants of a finite group \(W\) on an abstract Euclidean
space \(V\). Write \(H(x)=x^t S_V x/2\). In \(\mathbb R[V][z]\)
the recurrence splits uniquely into distinct monic linear factors
\(z-(B x)_\ell\), giving a linear map \(B:V\to\mathbb R^k\)
up to row permutation. Such a splitting exists since one
realization comes from the original angular chart and every
other one is orthogonally conjugate to it. For the unknown
isometric embedding \(M:V\to\mathbb R^k\) into that chart,
\(B=M S_V\). Hence
\[
 \begin{split}
 E_{\rm amb}&=\text{smallest rational linear subspace containing }
                                                   \operatorname{ran}B,\\
 S_{\rm amb}&= B S_V^\dagger B^t .
 \end{split}                                                     \tag{AR10}
\]
The first identity uses the definition of the regular phase
plane and the open action image. The second is the identity
\(S_V S_V^\dagger S_V=S_V\). In particular no arbitrary
rotation of the missing directions needs to be chosen to recover
the ambient kinetic matrix.

Each \(g\in W\) gives the unique permutation \(P_g\) with
\(Bg=P_gB\), by invariance of the recurrence and distinctness
of the rows. In the original model these permutations are
exactly \(\Gamma\) by (AR2) and the action on the original
roots. The representation \(g\mapsto P_g\) is faithful even
at deficient twist rank: if the whole frequency column is
fixed then the original splitting field is fixed. This
identifies the permutation group, not just the larger family
preserving the quadratic graph.

If one also supplies the recurrence for the unique radial
quadratic \(J\), namely \(\prod_\ell(z-I_\ell)\), its linear
factors give the full embedding \(M\) up to permutation.
The two recurrences need not come with simultaneous labels:
the row of \(M\) multiplied by \(S_V\) must equal its corresponding
row of \(B\), and those rows are distinct. Thus one can then
recover the ambient convention for the velocities of every
specified element of the center as well. The radial element
itself is recognized by \(\mathcal B(J,F)=jF\) on each
degree \(j\). Uniqueness follows since invariant polynomials have
spanning differentials on a dense open set, or by applying the
identity to the two proposed quadratics and using symmetry.
