# Prediction defects, line spectra and the cost of a hidden kernel

This note concerns one positive heat time, bounded marks including
the unit, and exact agreement of all stationary positive-gap words.
Throughout there is **no stationary tail assumption**. The line
has fixed positive spacing and bounded jumps, with bandwidth at
most \(A\) in consecutive integer addresses after deletion of
zero-mass sites.

## 1. A finite number of additional directions does not help

Use the two real measured coordinates \(z_1,z_2\) and notation
of [the two-variable obstruction](placement.md). Assume their
joint law \(\nu\) has an absolutely continuous part of positive
density on a nonempty box. Assume that every polynomial in the
two coordinates is a finite linear combination of strict
future columns. This holds for the two independent cosine
coordinates on a torus when the generating quadratures are
available, and for a full first band on a round sphere of
dimension at least two. The hidden marks \(D_i\) are bounded
real diagonal operators. Write
\[
   V=\overline{\operatorname{span}}\{1,D_a P^*D_b\cdots1\},
     \qquad V_0=\overline{P^* V},\qquad E=V\ominus V_0
\]
for the hidden past, strict past and their orthogonal difference
in \(H=L^2(\pi)\). Choose fixed lifts \(W(f)\) of the strict
future polynomials by linear extension from monomials, and put
\(u(f)=\Pi_{V_0} W(f)\), \(e(f)=\Pi_E W(f)\).

**Theorem U.** In a line realization the two quantities
\[
        \dim\operatorname{span} e(\mathbb R[t_1,t_2]),
        \qquad \dim P E
        \tag{U1}
\]
cannot both be finite. In particular
\[
          \dim E/(E\cap\ker P\cap\ker P^*)=\infty .
          \tag{U2}
\]
This strengthens the zero-defect line test (P7) and permits an
infinite-dimensional ambient kernel. It applies separately in
each time orientation. Here and below dimensions of ranges can
be read algebraically when deciding finiteness.

To see the implication to (U2), every strict future lift is in
the range of \(P\), including the unit. Its pairing with
\(\ker P^*\) vanishes. Both dimensions in (U1) would therefore
be finite under a finite quotient in (U2).

## 2. A self-adjoint tuple up to finite-dimensional errors

Work first over the reals and put \(R=\mathbb R[t_1,t_2]\).
Let \(S=I-\Pi_{\ker P}\) and \(A_i=S D_i S\). The \(A_i\)
are bounded self-adjoint and need not commute. Since
\(V_0\subset S H\) and \(D_i V_0\subset V\), the pairing
calculation in [P §3](placement.md) gives
\[
        u(t_i f)=\Pi_{V_0}D_i\big(u(f)+e(f)\big).
\]
Consequently the maps
\[
           u(t_i f)-A_i u(f)
             =\Pi_{V_0} D_i e(f)-S\Pi_E D_i u(f)
             \tag{U3}
\]
have finite rank if both quantities in (U1) are finite. In fact
\(\dim S E=\dim PE\) by injectivity of \(P\) on \(S H\).
For every polynomial \(q\) there is a vector \(y_q\in V_0\)
from a strict past list such that
\[
                  \langle y_q,u(f)\rangle=\int qf\,d\nu .
                  \tag{U4}
\]
This uses the positive-gap word at the center, self-adjointness
of the continuum step and the assumed availability of all
polynomials on the continuum.

**Lemma U3.** Under (U3)–(U4), with finite-rank errors in (U3),
there is a finite positive measure \(\sigma\) on a compact
square whose absolutely continuous part has positive density
on a box almost everywhere, and a bounded map
\(J:L^2(\sigma)\to H\) with
\[
         I-J^*J,\qquad A_i J-JM_{t_i}\quad(i=1,2)
                  \quad\text{of finite rank}.
                  \tag{U5}
\]
No norm bound on the original polynomial map \(u\) is needed.

**First step.** Put \(B(f,h)=\langle u(f),u(h)\rangle\).
The bilinear forms \(B(t_i f,h)-B(f,t_i h)\) have finite
rank by self-adjointness and (U3). Regard \(B\) as a linear
map from \(R\) to the algebraic dual \(R^*\), where the variables
act by transposing multiplication on the test argument. These
two actions commute. Apply the [polynomial lemma P2–P3](placement.md).
For some nonzero \(g\in R\),
\[
        B(g f,g h)=\Lambda(fh)+F(f,h),
        \tag{U6}
\]
where \(\Lambda\) is a linear functional on \(R\) and \(F\) a
symmetric bilinear form of finite rank. This follows by testing
the conclusion of P3 against \(g h\) and absorbing the fixed
factor \(g\) into the functional.

Choose \(M\ge1\) bounding the two operator norms and both
continuum coordinates. The three real functionals
\[
       \Lambda,\qquad f\longmapsto\Lambda((M^2-t_i^2)f)
                    \quad(i=1,2)
                    \tag{U7}
\]
have finite negative index on squares. Namely on a finite-
codimensional subspace we can kill the \(F\)-rows at \(f\)
and \(t_i f\) and the errors in (U3) at \(g f\). The assertions
there are exactly positivity of the squared norm and
\(M^2\|u(g f)\|^2-\|A_i u(g f)\|^2\ge0\).

### 2.1. Killing a finite negative index

For any functional \(\lambda\) for which \(\lambda(f^2)\)
has finite negative index \(k\), there is a nonzero real
univariate polynomial \(p\) of degree at most \(2k\) with
\[
                    \lambda(p(t_1)^2 f^2)\ge0
                           \qquad(f\in R).
                    \tag{U8}
\]
Here is an elementary finite-dimensional proof. Take the
bilinear form \([f,h]=\lambda(fh)\) modulo its radical, an
ideal. Each finite list of vectors lies in a finite-dimensional
nondegenerate subspace: enlarge first by a maximal negative
definite \(k\)-space and split it off. Its orthogonal complement
is positive definite by maximality and nondegeneracy.

For a finite list of test polynomials include all \(t_1^j f\)
through \(j=2k\) for each test in such a finite subspace.
Compress multiplication by \(t_1\) to it by the indefinite
orthogonal projection. The resulting endomorphism \(T\) is
self-adjoint for the form, and \(T^j f=t_1^j f\) through the
indicated degree on the selected inputs.

In finite dimension approximate \(T\) by real self-adjoint
endomorphisms for this form with simple complex spectrum.
The discriminant is a nonzero polynomial on that real vector
space since a diagonal matrix with distinct real entries is
available in an orthogonal sign basis. For a simple-spectrum
approximant, different real eigenlines and the real planes
of conjugate nonreal pairs form a mutually orthogonal
nondegenerate splitting. Each nonreal pair takes one negative
direction: on a definite real plane a self-adjoint operator
has real spectrum. The negative real eigenlines and both
members of each nonreal pair can therefore all be killed by
one real polynomial of degree at most \(2k\). Its image is
positive semidefinite. Normalize its coefficient vector to
unit length, pass to a limit of the approximants, and then
exhaust the monomials in the initial list, using compactness
again. In the exhaustion take the whole span of the selected
tests, since the finite-dimensional construction makes the
form nonnegative on that span simultaneously. This proves
(U8), also for \(k=0\).

### 2.2. Recovering a genuine compact moment measure

Take \(p\) the product of the three polynomials obtained by
applying (U8) to (U7). Multiplication by the other factors
preserves the inequalities. Thus the form
\(\Lambda(p^2 fh)\) is positive semidefinite and the two
coordinate multipliers on its quotient have norm at most
\(M\). They extend to commuting bounded self-adjoint operators.
Their joint spectral measure at \(1\) realizes this form as
integration against a positive measure \(\sigma\) on
\([-M,M]^2\).

Put \(U(f)=u(gp f)\). On a finite-codimensional subspace
\(L\subset R\) the map \(U\) is an isometry in the
\(L^2(\sigma)\) seminorm by (U6), since one may kill
\(F(p f,\cdot)\). Extend by continuity from \(L\) to its
closure and by zero on the orthogonal complement. This
complement is finite dimensional by polynomial density. The
result is \(J\). Further restrict \(L\) by the conditions
\(t_i f\in L\) and zero errors in (U3) on \(gp f\), losing
only finite codimension again. On the resulting subspace
\(A_i J f=J M_{t_i} f\). Boundedness proves (U5).

Finally the functionals
\[
 f\longmapsto \int q gp f\,d\nu-\langle y_q,Jf\rangle
\]
vanish on \(L\) by (U4), taking \(y_q\) linearly in \(q\).
They lie in a finite-dimensional space. For some nonzero
polynomial \(q\) the displayed difference vanishes identically.
By polynomial density on the compact square,
\[
                     qgp\,\nu=(J^* y_q)\,\sigma .
\]
The left measure has a nonzero density almost everywhere on
the original box, since the product polynomial is nonzero.
This proves the asserted density property and finishes Lemma U3.

## 3. Finishing the line obstruction

Let \(F_R\) project onto addresses in \([-R,R]\). Then
\(\operatorname{rank}[P,F_R]=O(1)\) by finite bandwidth.
The identity \(PSF_R(I-S)=[P,F_R](I-S)\), followed by
injectivity on \(S H\) and adjunction, gives a uniform rank
bound for \([S,F_R]\), hence for \([A_i,F_R]\). By (U5)
the finite-rank operators \(J^* F_R J\) converge strongly
to \(J^*J\), and have uniformly bounded commutator trace
norms against both coordinate multiplications. Add the fixed
finite-rank \(I-J^*J\) to obtain strong limit \(I\).
Compress to the absolutely continuous part on a box \(\Omega\)
and conjugate by the positive square root of its density to
Lebesgue measure. This gives the same two commutator bounds
for finite-rank approximants \(G_R\to I\).

On the box the operators with kernels
\((x_i-y_i)/|x-y|^2\) are compact by deleting a diagonal
strip of width \(\epsilon\) at operator cost \(O(\epsilon)\)
from the row and column estimates. Call them \(C_i\).
Yet \(\sum_i [M_{t_i},C_i]=1\otimes1\). The trace against
\(G_R\) tends on the right to \(|\Omega|>0\), while on the
left it tends to zero by cyclicity, strong convergence of the
commutators and approximation of \(C_i\) in norm by finite
rank. This proves Theorem U.

## 4. Normal line transitions: an algebraic obstruction

We next apply U to normal transitions, including those with
spectral curves enclosing the origin. Let \(Z=P^*\) in the
complexified stationary Hilbert space. Use the orthonormal
point masses \(e_x\) in this space and the same consecutive
addresses. A local eigenvalue means an eigenvalue admitting
a nonzero **finitely supported** eigenvector. For a normal
operator its eigenspaces also reduce the adjoint.

**Theorem N.** Under the hypotheses of Theorem U, no normal
line realization exists in either of the following cases.

1. The closure of the local eigenvalues is contained in a
   finite union of real algebraic curves and a compact countable
   set. This includes the absence of any local eigenvalues.
2. The two oriented transition tables have only finitely many
   different rows up to translation. It also suffices that the
   normalized matrix in the orthonormal site basis have only
   finitely many local entries.

In particular fix a bandwidth \(A\). If \(P(x,x+A)>0\) on
the positive end for every sufficiently large \(x\), and
\(P(x,x-A)>0\) on the negative end for every sufficiently
negative \(x\), no such normal realization exists. Omit a
missing end. There is no uniform lower bound on these
probabilities and no restriction on the inner diagonals.
Indeed at a maximal support coordinate \(x\) of an eigenvector,
\((P^*f)(x+A)=\pi_x P(x,x+A) f(x)/\pi_{x+A}\) rules out such
an extremum. The other end is identical. Thus all local
eigenvectors lie in one finite interval.

The proof of N uses two line facts: polynomial growth of local
joint orbits and propagation of matrix rank across planar
spectral arcs. We give details since scalar moment equality
alone need not continue through a closed spectral curve.
Section 5 strengthens case 2 to a finite **forward** transition
alphabet alone, even with transcendental entries.

### 4.1. Curves, local eigenvalues and multiplicity

Let \(Z\) be any bounded normal bandwidth-\(A\) operator on a
space with the above orthonormal site basis. Its spectral
measure at \(e_x\) has support \(S_x\). The
\((m+1)(m+2)/2\) vectors \(Z^a (Z^*)^b e_x\), \(a+b\le m\),
lie in a space of dimension at most \(2Am+1\). Thus \(S_x\)
lies in the zeros of some nonzero polynomial in \(z,\bar z\)
of degree at most \(4A+1\), by the spectral theorem. Factor
these polynomials over \(\mathbb C[z,w]\), using \(w=\bar z\).
Only finitely many distinct irreducible factors, counted up
to scalars, can meet some \(S_x\) in infinitely many points.
Their total degree is at most \(2A\).

In fact take any finite list of these factors and the finitely
many sites witnessing them. A linear combination \(v\) of the
chosen \(e_x\)'s has spectral support containing each of the
chosen \(S_x\)'s if its coefficients are generic: avoid the
proper linear kernel for each of a countable base of open
sets having nonzero spectral projection on that finite span.
Every polynomial annihilating \(v\) vanishes at infinitely
many points of each selected irreducible plane curve, hence
is divisible by their product, by the finite-intersection
theorem for relatively prime plane polynomials. If the product
has degree \(b\), this gives a lower bound
\(\binom{m+2}{2}-\binom{m-b+2}{2}=bm+O_b(1)\) on the dimension
of the joint orbit through degree \(m\). The containing
spatial interval has length at most \(2Am+O_v(1)\). This
proves the assertion for every finite selection.

The common curve union \(C\) can be taken real algebraic by
taking absolute squares after substitution \(z=X+iY,\ w=X-iY\).
Each \(S_x\setminus C\) is finite. Every point therein is a local
eigenvalue: apply to \(e_x\) the common annihilator of the curves
times a scalar polynomial zero at the other exceptional points,
nonzero at the chosen one. This is a finite-propagation polynomial
of \(Z,Z^*\). It isolates a nonzero eigenvector because the point
is isolated in \(S_x\). Since the basis sees every nonzero
spectral projection, the full spectrum lies in \(C\) together
with the closure of the local eigenvalues. In case 2 of N
there are only finitely many possibilities for the initial
joint-orbit relations up to translation. Indeed at fixed degree
only a fixed-size table neighborhood is used. For the two
oriented tables, nonzero normalized entries are
\(\sqrt{P(x,y)P^*(y,x)}\) in the Markov case. Thus in case 2
one can use a finite union of curves directly.

We also need a multiplicity bound **on every smooth arc**. For
any finite list of vectors, the matrix of their spectral measures
has density of rank at most \(2A\) almost everywhere with
respect to arc length there. First take finitely supported
vectors. Otherwise some \(2A+1\) vectors have positive definite
principal density on a set of positive length. Their individual
\(Z^j\)-images, \(0\le j\le m\), are linearly independent:
a polynomial relation gives a zero quadratic norm, forcing
each coefficient polynomial to vanish on that set. This
contradicts the \(2Am+O(1)\) spatial bound. For general vectors
approximate in norm by finite ones. The matrix entries of the
spectral measures converge in variation by the spectral theorem
and Cauchy–Schwarz, hence the arc densities converge in
\(L^1\). Pass to a pointwise almost-everywhere subsequence.

### 4.2. A rank bound across spectral arcs

Assume the spectrum lies in a finite real algebraic curve union
\(C\) and a compact countable set \(D\). Let \(e_1',\ldots,e_s'\)
be orthonormal vectors in a subspace \(E'\) with
\[
                        E'\perp Z^k E'
                        \qquad(k\ge1).
                        \tag{U9}
\]
For their matrix spectral measure \(M\) define
\[
       F(z)=\int\frac{dM(w)}{z-w}-\frac{I_s}{z}.
       \tag{U10}
\]
The orthogonality makes \(F\) identically zero near infinity.
Every entry is holomorphic on each component of
\(\mathbb C\setminus(C\cup D\cup\{0\})\).

Choose a ray from the origin to infinity which avoids \(D\)
off zero and crosses the curves in a finite number \(k_0\)
of transverse smooth points, avoiding intersections and
singularities off zero. One may do this independently of the
vectors. Indeed for the reduced real plane curves the singular
and mutual intersection sets are finite after removal of
common components. The polar-angle map on their smooth arcs
away from zero has a null set of critical values, and directions
of lines through zero and of points of \(D\) can also be
excluded. The chosen ray is not tangent to any germ at zero,
by avoiding the finitely many directions in the tangent cones.
Isolated real zeros can be treated as points in \(D\).

At each crossing the rank bound for \(F\) on the approaching
side increases by at most \(2A\) on passing to the other side.
Here are the analytic details. In a small neighborhood disjoint
from \(D\) the curve is a real-analytic arc. Parametrize it by
an analytic coordinate \(\phi(t)\) with nonzero derivative and
extend that coordinate holomorphically. In the new variable
\(\zeta\) the kernel is
\[
   \frac1{\phi(\zeta)-\phi(t)}
       =\frac1{\phi'(\zeta)(\zeta-t)}
                         +\text{a locally holomorphic remainder}.
\]
One may restrict the integral to a compact subarc containing
the crossing in its interior, since the rest is holomorphic
nearby. The entries on both sides have nontangential limits
almost everywhere on a smaller real interval. The difference
of these limits is \(-2\pi i/\phi'(t)\) times the density of
the pulled-back matrix measure, up to the order of the sides.
Indeed the difference along the two vertical approaches is
the Poisson kernel times \(-2\pi i\), and Poisson integration
of a finite measure tends to its density at almost every
point by the differentiation theorem. The jump therefore
has rank at most \(2A\).

For clarity, the boundary limit and uniqueness statements here
follow from bounded analytic functions. By polarization each
entry of the Cauchy transform is a finite linear combination
of transforms of positive measures. On each half-disk their
imaginary parts have one sign, so a Cayley transform expresses
each as a quotient of bounded analytic functions. The same
holds for the matrix minors and the added holomorphic terms
on smaller half-disks. A bounded analytic function has
nontangential boundary values almost everywhere, by taking
the \(L^2\) boundary series on the disk and using the Poisson
formula at Lebesgue points. A nonzero one cannot have zero
boundary value on a set of positive length: normalize its
supremum to one and use Jensen's inequality for the mean of
its logarithm at a nonzero interior point and Fatou on the
negative logarithm. These arguments transfer to a half-disk
on interior subintervals of the straight side by a conformal
coordinate smooth there. Thus the same existence and zero
uniqueness hold for the quotients.

If all minors above size \(r\) vanish on one side, the limiting
matrix on the other side has rank at most \(r+2A\) almost
everywhere on that interval. The larger minors vanish
identically by the preceding uniqueness, then throughout the
next component by continuation. Iterating along the ray yields
\(\operatorname{rank} F(z)\le2A k_0\) in a sector approaching zero
away from \(D\). More explicitly, the tangent-cone exclusion
gives a small open sector free of \(C\) off zero. Deleting a
countable set leaves this sector path connected, as follows
by joining with two segments through a generic intermediate
point in a smaller convex sector. Thus all minors on the final
ray segment continue throughout that deleted sector.

There is a sequence \(z_j\to0\) there with
\[
                 z_j F(z_j)\longrightarrow M(\{0\})-I_s .
\]
To check this, average over the part of the sector with
\(\epsilon<|z|<2\epsilon\). For \(w\ne0\) the average of
\(|z|/|z-w|\) tends to zero. It is uniformly bounded by
rescaling and local integrability of \(1/|z|\) in the plane.
Dominated convergence on the finitely many variation measures
after removing their zero atoms gives the sequence. Hence
\[
                      \operatorname{rank}(I_s-M(\{0\}))
                                      \le 2A k_0.
                                      \tag{U11}
\]
This is the rank of the Gram matrix of the projections of
the \(e_j'\)'s off \(\ker Z\).

### 4.3. Application

Apply the lemma to \(Z=P^*\), \(E'=E\). Indeed
\((P^*)^k E\subset V_0\) for all \(k\ge1\). Since every finite
orthonormal list in \(E\) satisfies (U11), the dimension of
\(E/(E\cap\ker P^*)\) is finite. For a normal transition the
two kernels coincide. This contradicts (U2), proving N. The
argument does not require polynomial inversion of the step,
any bound on its normal spectrum near zero, or a finite kernel.

## 5. Forward finite tables suffice, with arbitrary real entries

**Theorem A.** A normal bounded-jump line chain with only finitely
many distinct forward transition probabilities cannot give the
one-time experiment of Theorem U. The probabilities can be
arbitrary real numbers. The stationary masses, reverse tables
and site marks need not take finitely many values.

The new point is to put the local eigenvalues in a finite union
of plane curves even when the stationary ratios are uncontrolled.
We give the arithmetic argument, including the case of transcendental
probabilities, to make the source of the finiteness explicit.

### 5.1. A field for the stationary masses

Work in an irreducible infinite stationary class. This loses
no generality for the heat output: use weak positive likelihoods
spanning the marks. Each positive-mass state is recurrent by
stationarity and the output law is ergodic by heat mixing, so
every such class gives the same law. The class reduces the
transition and inherits normality. A finite class is impossible
by the infinite rank of the pairing of strict past and future
polynomials. Reindex its sites consecutively.

Let \(F\) be the subfield of the reals generated over \(\mathbb Q\)
by the finite set of forward entries. Then
\[
                    \dim_F\operatorname{span}_F\{\pi_x\}\le2A.
                    \tag{U12}
\]
Indeed for any finite interval \(I\), \(I-P_{II}\) in matrix
notation is invertible because every site can reach the outside
and the interval is finite. The stationary equations on \(I\)
express the masses there as \(F\)-linear combinations of at most
\(2A\) exterior masses within \(A\) of its ends. Every finite
collection of sites lies in such an interval, proving (U12).
Consequently the entries of \(P^*\) and \(P\) in ordinary function
coordinates all lie in one finitely generated field
\(F'\supset F\), obtained by adjoining a basis of these masses.

Choose a transcendence basis \(t=(t_1,\ldots,t_d)\) of \(F'\)
over \(\mathbb Q\), put \(K=\mathbb Q(t)\), and write
\(e=[F':K]<\infty\). Here \(d\) is just the size of the basis.
By the local joint-orbit argument of Section 4.1 every site
admits a relation \(q_x(P^*,P)1_x=0\) of total degree at most
\(4A+1\) with coefficients in \(F'\), by solving the finite
linear dependence over that field. Multiplying the polynomial
over the \(e\) embeddings of \(F'\) over \(K\) produces a
nonzero polynomial over \(K\) of degree at most
\(D=e(4A+1)\) vanishing on the corresponding spectral support.
Every local eigenvalue of \(P^*\) is seen by at least one such
support. In particular the pair \((\lambda,\bar\lambda)\)
for a local eigenvalue admits a relation over \(K\) of this
bounded degree. The coefficients of the relation may so far
depend on the site.

### 5.2. Uniform bounds from the forward matrix alone

For a local eigenvalue \(\lambda\) of \(P^*\), both
\(\lambda,\bar\lambda\) are eigenvalues of a finite principal
submatrix of the real **forward** \(P\), by normality and
conjugation. The support diameter of its eigenvector can be
arbitrarily large. Let \(R=\mathbb Z[t_1,\ldots,t_d]\). There
exists a fixed nonzero polynomial \(b\in R\) making every
forward entry multiplied by \(b\) integral over \(R\). Indeed
clear the finitely many denominators of the monic polynomials
over \(K\), and rescale the roots. Then \(b\lambda\) and
\(b\bar\lambda\) are integral over \(R\) by the finite
characteristic polynomials and transitivity of integrality.

Over an algebraic closure of \(K\), at generic complex values
of the \(t_i\) of modulus at most \(U\), \(U\ge1\), **all**
branches of \(b\lambda,b\bar\lambda\) satisfy
\[
                         |z|\le C(1+U)^C .
                         \tag{U13}
\]
The fixed monic polynomials give such a root bound for all
branches of the finitely many rescaled entries. For any chosen
embedding of the field of an eigenvalue, extend to the field
of the entries and use the eigenvalue equation of the
corresponding rescaled finite matrix. Its maximum absolute
row sum is bounded by \(2A+1\) times the preceding root bound.
This proves (U13) independently of the matrix size. Equivalently
one can specialize a primitive element of a finite normal
extension containing all quantities in a given calculation,
away from the zero sets of its denominators and discriminant.
All the polynomial bounds deduced below then extend by
continuity. If the transcendence basis is empty the same
assertion holds for the ordinary number-field conjugates.

### 5.3. A bounded projective representative

For a local eigenvalue take the row of all monomials of total
degree through \(D\) in \((b\lambda,b\bar\lambda)\).
Take the span of its simultaneous conjugate rows over an
algebraic closure of \(K\). This is a proper subspace by
Section 5.1, since rescaling both variables preserves the
degree bound and the \(K\)-relation. Choose a basis among the
rows and let \(\mathbf v\) be the vector of their maximal
minors, of size bounded solely in terms of \(D\). Its entries
are integral over \(R\), and all their branches obey a bound
of the form (U13). The whole row space is Galois invariant;
different choices of a basis multiply all the minors by a
common nonzero scalar. Thus their ratios to any nonzero one
lie in \(K\).

Write \(\mathbf v=c\mathbf a\) with the entries of
\(\mathbf a\) relatively prime as a family in the unique
factorization domain \(R\), using a common denominator and
then removing their gcd. In a finite normal extension of
\(K\) containing \(c\) and the minors, of degree \(k\), take
the field norm of each coordinate. This gives
\[
                       N(v_j)=b_0 a_j^k,\qquad b_0=N(c).
\]
Every left side belongs to \(R\) by integrality and integral
closedness of \(R\). Thus \(b_0\in R\) as well, since any
irreducible denominator would divide all the \(a_j\). On
the polydisk of radius \(U\) the left sides are bounded by
\((C(1+U)^C)^k\), so their degrees are at most \(Ck\) by
growth as \(U\to\infty\). It follows that each \(a_j\) has
bounded degree independent of \(k\).

The integer coefficients are bounded as well. For a nonzero
polynomial \(p\) let \(\mathcal M(p)\) be the exponential
of the mean of \(\log|p|\) on the unit polytorus. It is
multiplicative, is at least one for nonzero integer polynomials,
and every coefficient has absolute value at most
\(2^{\sum_i\deg_{t_i}p}\mathcal M(p)\). For one variable these
facts follow by factoring into linear factors and using the
logarithmic mean of \(z-a\), namely \(\log\max(1,|a|)\).
For several variables integrate successively: the one-variable
bound on each coefficient polynomial bounds its logarithmic
mean by that of the original polynomial plus the corresponding
degree times \(\log2\), and the leading coefficient needs no
factor. This also proves logarithmic integrability by induction,
since the positive part is bounded and the leading coefficient
controls the integral below. Apply this to
\(N(v_j)=b_0 a_j^k\) at \(U=1\). It gives
\(\mathcal M(a_j)^k\le C_1^k\) for every nonzero coordinate.
For an empty transcendence basis the absolute-value bound
follows immediately from the integer norms.

There are therefore only finitely many possibilities for
\(\mathbf a\), independently of the support size and of the
extension degree \(k\). The entries of this projective list
determine the row space: normalize one nonzero minor to the
identity on its column set, then recover the other entries by
minor ratios. There are only finitely many possible proper
row spaces. Choose a nonzero annihilating polynomial for each,
undo the common rescaling by \(b\), and evaluate at the original
transcendence basis. This puts the local eigenvalues in a
finite union of real algebraic curves. Section 4 now proves A.

## 6. Sampling on a finite random clock

For the full generating trigonometric experiment or a full
coordinate band on a round sphere, the same obstruction holds
if **any finite probability mixture of strictly positive powers**
of the transition is normal and has the spectral hypothesis of
Theorem N. In particular with a finite forward transition
alphabet no such mixture can be normal.

Indeed write \(Q=\sum_{j=1}^l a_j P^j\), \(a_j\ge0\),
\(\sum_j a_j=1\), and sample independently with these gaps.
The continuum step becomes \(\sum_j a_j K^j\), still self-adjoint
and strictly positive as an operator. On the torus each character
still propagates by a strictly positive scalar. On the round
sphere the new step is invertible on each polynomial degree
filtration and preserves it. Both strict polynomial preparation
arguments therefore remain valid. The support fits within
\(lA\) addresses in one jump. A finite forward table alphabet
remains finite by this fixed local multiplication. Apply U and
then N or A directly to \(Q\), with its own kernel, so no
injectivity or equality of the kernels of \(P\) and \(Q\) is
required.

For example if a fixed positive power is normal and the original
walk has nonzero extremal outward edges on each end, the same
is true of that power at its corresponding outer bandwidth.
This rules out the model even if the individual nonzero
probabilities vary without any regularity or lower bound.

Theorems U, N and A do not prove the full directed dimension
bound. A remaining line model would need infinitely many
directions in (U2) in each orientation, and would have to avoid
the indicated normal samplings or use exceptional local spectral
accumulation. There is no argument here turning a general
nonnormal transition into a normal one by positive sampling.
