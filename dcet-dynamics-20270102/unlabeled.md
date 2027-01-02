# Unlabelled prediction spectra and the information in four readings

All observation schedules use a fixed positive tick. The data
below are eigenvalue lists, with multiplicities, on probability
spaces of observed words or histories. They do not identify
symbol names, eigenvectors or a common basis between schedules.
We distinguish the spectrum of one cut from a family of such
unlabelled spectra indexed by numbers of omitted ticks. The
distinction is essential even for a scalar binary observation.

## 1. Two positions on each side of the cut

Let \(K\) be the ordinary heat step on a closed connected
manifold, in probability volume, or more generally a compact
self-adjoint injective Markov operator with strictly positive
spectrum, simple invariant eigenvalue one and all other
eigenvalues less than one. Read a nonconstant binary likelihood
\(p(x)\in[0,1]\), with the conditional draws independent.
Assume the four two-position outcomes have positive probability
at every tested positive gap. This is automatic for ordinary
heat. Write
\[
    p=\mathbb E p(x),\quad
    Z=\frac{1_{\{+\}}-p}{\sqrt{p(1-p)}},\quad
    F(x)=\mathbb E[Z\mid x],\quad
    \theta=\frac{1-2p}{\sqrt{p(1-p)}}.
\]
Thus \(\mathbb EZ=0,\ \mathbb EZ^2=1,\ Z^2=1+\theta Z\).
Neither \(p\) nor the normalization of the binary channel
is supplied. The simultaneous sign change \(Z,F,\theta\mapsto
-Z,-F,-\theta\) is immaterial.

Use the one-reading mirror cut with central separation
\(g+1\) ticks, \(g=1,2,\ldots\), and the two-reading mirror
cut with the same separation between the inner positions and
\(h=1,2,\ldots\) ticks between the inner and outer observations
on each side. On either cut use the density operator relative
to the product of the two equal marginals. The data required
are only the trace at one position per side, and the trace and
trace of the square at two positions per side, for these
different waits.

Let \(\mathcal H\) be the closed linear span of the conditional
half-word columns from this experiment. It contains one,
reduces \(K\), and is stable under \(M_F\), since prefixing
a blank or a standardized observation acts as \(K\) or
\(K M_F\), and injectivity on the orthogonal complement allows
the leading \(K\) to be canceled. Say \(F\) is **cyclic on the
reached space** if
\[
       \mathcal H=\overline{\operatorname{span}}
                        \{1,K^j F:j\ge0\}.                      \tag{U1}
\]
In that case every nonconstant reached eigenvalue is simple
on \(\mathcal H\) and has a nonzero component of \(F\).
List the distinct eigenvalues visible in \(F\) as
\(1>k_1>k_2>\cdots>0\) and set \(E_i=-\log k_i\).
For any competitor, even without cyclicity, write
\[
       f_i=\|P_i F\|>0,\qquad e_i=P_iF/f_i,\qquad
       \mathcal H_1=\overline{\operatorname{span}}\{1,e_i\}.
\]
Here \(P_i\) projects onto the entire \(k_i\)-eigenspace.
The right hand side of (U1) equals \(\mathcal H_1\) by spectral
approximation.

**Theorem U.** Suppose the reference has (U1), and either

1. the absolute bias \(|\theta|\) is common and known, or
2. the list has no energy \(2E_1\) and \(c_h<k_1^h\) for
   one (equivalently every) positive \(h\).

Then the unlabelled two- and four-reading data above determine
the complete stationary word law, up to one global interchange
of the two symbols. They determine \(K,M_F,1\) on the reached
space up to unitary identification and that interchange.
Every matching competitor in the stated Markov class must
itself have (U1), without assuming simplicity or full reach
there. In case 2 the absolute bias is recovered from the data.
No finite spectral support of the sensor and no product
structure of the manifold are required. The excluded equality
\(c_h=k_1^h\) forces a noiseless single eigenmode and cannot
occur for a nonconstant smooth binary likelihood on a connected
manifold.

## 2. A rank-one residual appears in the two-reading half

The one-reading trace is
\[
        1+c_{g+1},\qquad
        c_h=\langle F,K^hF\rangle=\sum_i f_i^2 k_i^h .
\]
It gives all \(k_i,f_i\), hence every \(c_h\), by positive
moment uniqueness on \([0,1]\). Indeed the observations
give all moments of the spectral measure multiplied by
\(k^2\), and there is no atom at zero. The case \(h=1\) is
therefore available even though the inner separation starts
at two ticks.

For the two positions let \(Z_1,Z_2\) be in outward order and
let \(c=c_h\). The linear pair has Gram matrix
\(\begin{pmatrix}1&c\\c&1\end{pmatrix}\), with \(0<c<1\).
Remove the constant and linear parts of its product,
\[
       W_h=Z_1 Z_2-c-\frac{\theta c}{1+c}(Z_1+Z_2),
       \qquad
       d_h=\mathbb E W_h^2
               =1-c^2+\theta^2\,\frac{c(1-c)}{1+c}.            \tag{U3}
\]
In fact the covariance of \(Z_1 Z_2\) with either linear
variable is \(\theta c\) and its second moment is
\(1+\theta^2c\), by the binary identity in §1. This proves
the orthogonalization and the positive variance. The constant,
linear pair and product exhaust the four-dimensional space of
functions on that half.

Consider conditional expectation of this half given the hidden
state at the inner observation, before emission. The columns
for \(Z_1,Z_2\) are \(F,K^h F\). For the normalized residual
the column is the mean-zero vector
\[
           v_h=\frac{F K^hF-c-
                    \frac{\theta c}{1+c}(F+K^h F)}
                             {\sqrt{d_h}} .                     \tag{U4}
\]
Write \(A_h\) for the known contribution from the linear pair
to the covariance of the conditional columns, after removing
the constant. On the basis \(e_i\) its matrix is
\[
 (A_h)_{ij}=
 \frac{f_i f_j}{1-c^2}\big(1+k_i^h k_j^h-c(k_i^h+k_j^h)\big)>0,
                                                                  \tag{U5}
\]
and it vanishes on the complement. This follows by multiplying
the two-column matrix by the inverse pair Gram matrix and its
transpose. Strict entrywise positivity follows from
\((1-k_i^h)(1-k_j^h)+(1-c)(k_i^h+k_j^h)>0\).

By reversibility and the inner wait \(l=g+1\), the nonconstant
eigenvalues of the mirror operator are those of
\[
              K^{l/2}(A_h+v_h\otimes v_h)K^{l/2}
\]
on the hidden mean-zero space. Here and below we separate
one constant eigenvalue one and retain all remaining values
with multiplicities. The formula follows from the equality
of nonzero spectra of a matrix product and its reverse product,
applied to the conditional expectation and the heat power.
Consequently after subtraction of the known terms, the trace
and trace of its square give
\[
             \sum_{k} k^l\|P_k v_h\|^2,\qquad
    \sum_{i,j}(k_i k_j)^l (A_h)_{ij}
                  \langle v_h,e_i\rangle\langle v_h,e_j\rangle .
                                                                  \tag{U6}
\]
In the first sum \(k\) may run over **all** nonconstant
eigenvalues. For the second subtract the trace of the square
of the known linear part and the square of the first sum,
then divide by two. Both moment problems are determinate
even with infinitely many modes. The coefficients in the
second sum are absolutely summable by (U5) and Cauchy–Schwarz,
so signed moment uniqueness applies as well.

## 3. Recovering one signed residual across repeated energies

For the cyclic reference \(v_h\) lies in
\(\mathcal H_1\ominus\mathbb R1\), so the first list in (U6)
gives the squares of its scalar coordinates \(z_i(h)\).
For another realization the same list excludes components
at other energies by positivity, but at this stage only
bounds
\[
       |\widetilde z_i(h)|=|\langle\widetilde v_h,\widetilde e_i\rangle|
                                      \le |z_i(h)|.
\]
The second list forces equality, with just one sign ambiguity.
Fix \(h\). If the vector vanishes, the assertion is immediate.
Otherwise let \(i_0\) be its first nonzero coordinate. At the
largest active product \(k_{i_0}^2\) the coefficient is
\((A_h)_{i_0 i_0}z_{i_0}^2\). This proves equality of the
magnitudes at \(i_0\), saturating the norm bound and excluding
any perpendicular component at that energy. Fix its sign.
At the product \(k_{i_0}k_j\) the only terms not already
known by induction are
\[
                   2(A_h)_{i_0 j}z_{i_0}z_j .
\]
Indeed any index after \(j\) would require a partner before
\(i_0\), and all other active pairs have both indices before
\(j\). The positive entry in (U5) now forces the signed
coordinate at \(j\). This proves the assertion by induction,
including every possible additive collision in the energies.

It follows that \(\widetilde F K^h\widetilde F\) lies in
\(\widetilde{\mathcal H}_1\) for every \(h\) by (U4).
Multiplication is bounded and the \(K^h\widetilde F\),
\(h\ge1\), span a dense subspace of its nonconstant part,
by the same no-zero-atom argument. Therefore
\(\widetilde{\mathcal H}_1\) is stable under multiplication
by \(\widetilde F\) and the competitor is cyclic on its reached
space. This gives a test for cyclicity in the original data:
the first moment measure must be supported on the visible
energies and its norms must be exhausted by the signed
coordinates recovered by the induction, at every \(h\).
Conversely these conditions imply cyclicity on any realization.

### One sign suffices simultaneously for all late waits

Write \(M_{ij}=\langle e_i,F e_j\rangle\) on nonconstant
modes. Then
\[
 z_i(h)=
 \frac{\sum_j M_{ij} f_j k_j^h
           -\theta f_i\,c_h(1+k_i^h)/(1+c_h)}
                              {\sqrt{d_h}} .                    \tag{U7}
\]
The series is absolutely convergent by boundedness of \(F\).
Every coordinate has an absolutely convergent real exponential
expansion at large \(h\), with exponents among positive finite
sums of the \(E_j\). Indeed expand both scalar analytic factors
in powers of the small \(c_h\). The exponent set is locally
finite because the positive energies are discrete with
\(E_1>0\). Consequently any coordinate nonzero at arbitrarily
large \(h\) has an eventual fixed sign, given by its first
nonzero grouped coefficient. Pair-product recovery therefore
gives the whole vector sequence at all sufficiently large
integer \(h\) up to **one** global sign. To see this directly
for two competing realizations, use one such coordinate in both
and compare their eventual signs. If none exists, every
coordinate expansion is identically zero on the same terminal
interval where the analytic series converge, so the sequence
there is zero and either sign can be used.

## 4. Bias from a missing second energy

For \(2E_1\) absent from the visible list, call \(a_i,b_i\)
the coefficients of \(e^{-hE_1}\) and \(e^{-2hE_1}\)
in the expansion of \(z_i(h)\). Intervening energies, of which
there are finitely many, are stripped in increasing order.
Only two copies of \(E_1\) can contribute additively at the
second test energy. Expansion of (U7) gives
\[
  a_i=M_{i1} f_1-\theta f_i f_1^2,\qquad
  b_i=\theta f_i f_1^2(f_1^2-1_{\{i=1\}})
                                  -\tfrac12\theta^2 f_1^2 a_i .  \tag{U8}
\]
In particular the condition
\[
                      F e_1\notin\operatorname{span}\{1,F,e_1\}
                                                                  \tag{U2}
\]
is equivalent under cyclicity to
the existence of \(i,j>1\) with \(a_i/f_i\ne a_j/f_j\).
The column \(F e_1\) has constant component \(f_1\), and its
remaining coordinates beyond the first are \(M_{i1}\).
For those two indices the actual squared bias equals
\[
                 \boxed{\displaystyle
       \theta^2=-\frac{2}{f_1^2}
             \frac{b_i/f_i-b_j/f_j}{a_i/f_i-a_j/f_j}.}           \tag{U9}
\]
The common sign ambiguity cancels. Formula (U8) then fixes
the signed bias relative to the chosen residual sign using
any \(i>1\). This proves the generic calibration in case 2.

For a nonzero known absolute bias in case 1, we clarify the
possible sign issue without assuming a missing energy. Choose
the orientation with \(\theta>0\). If two candidate residual
sequences are negatives of each other, (U7) would imply that
for all large integer \(h\) the vectors
\[
                \frac{c_h}{1+c_h}(F+K^h F)
\]
are obtained by applying a **self-adjoint** operator on
\(\mathcal H_1\ominus\mathbb R1\) to \(K^h F\).
Indeed add the two multiplication matrices after identifying
their oriented eigenbases and divide by \(2\theta\).
Symmetry tested against \(K^l F\) would give
\[
     \frac{c_h(c_l+c_{h+l})}{1+c_h}
                =\frac{c_l(c_h+c_{h+l})}{1+c_l},
       \qquad\text{hence}\qquad
                 (c_h-c_l)(c_{h+l}-c_hc_l)=0.                  \tag{U10}
\]
For \(h\ne l\) the first factor is nonzero. Moreover
\(c_{h+l}>c_h c_l\) unless the probability on \([0,1]\)
with masses \(f_i^2\) at \(k_i\) and remaining mass
\(1-\|F\|^2\) at zero is a point mass. This is strict positive
covariance of two strictly increasing powers, proved by
independent copies. The last mass is nonnegative by conditional
expectation. The exceptional case has a single visible mode
of norm one and \(Z=F\) almost surely. Its multiplication
matrix is already fixed by \(F^2=1+\theta F\).
This settles the sign issue, including the possibility that
all residuals vanish for large \(h\).

### Even the exceptional first column determines its own calibration

Suppose there are two signed biases \(\theta,\eta\) in case
2. Make the global sign choice of §3 so that the residual
vectors on the common basis agree for all large \(h\).
Changing the orientation of a candidate flips both the
standardized signal and its oriented nonconstant basis vectors,
so the coordinates of the residual change sign as required.
If \(\theta\ne\eta\), comparing (U8) gives
\[
           f_i(f_1^2-1_{\{i=1\}})=
                             \tfrac12(\theta+\eta)a_i.
\]
The left vector is nonzero by \(c_h<k_1^h\). Thus
\(d=2/(\theta+\eta)\) is finite and nonzero, and the two
first columns must satisfy
\[
  M_{i1}=(\theta+d) f_1 f_i-d1_{\{i=1\}},\qquad
  \widetilde M_{i1}=(\eta+d) f_1 f_i-d1_{\{i=1\}} .
\]
Use symmetry of the matrices in (U7) at \(i=1\). The first
residual coordinate in the first model is
\[
      \frac{f_1(c_h-k_1^h)}{\sqrt{1-c_h^2}}
      \frac{d+\theta t}{\sqrt{1+\theta^2 t(1-t)}},
                    \qquad t=\frac{c_h}{1+c_h}.
\]
The second replaces \(\theta\) by \(\eta\). The prefactor is
nonzero. Square the equality and clear the denominators.
This is a polynomial identity since it holds at infinitely
many \(t\) decreasing to zero. At \(t=1\) it yields
\((d+\theta)^2=(d+\eta)^2\). For distinct biases this would
require \(2d+\theta+\eta=0\), impossible for real
\(d=2/(\theta+\eta)\). This proves uniqueness throughout
case 2.

### Completing the reconstruction

When the bias and residual signs have been chosen, (U7) gives
the whole matrix \(M\) by coefficient extraction at the
distinct \(k_j\). In the balanced case \(\theta=0\), the
remaining common sign ambiguity on this matrix is exactly
the overall interchange already described. The constant
row and column are \(f_i\), the constant entry zero. This
determines the bounded multiplication operator on the reached
space, and the heat diagonal has already been recovered.
The signed bias gives \(p\) uniquely, and the two actual
multiplications follow from
\(p(x)=p+\sqrt{p(1-p)}F(x)\). Thus all stationary words are
determined by products at the specified tick. This proves U.
In a comparison between ordinary heat presentations with
smooth marks, all further consequences of word agreement apply,
including the smooth lower bounds from the recovered gradient
algebra. No common eigenvectors across unlabelled lists were used.

## 5. A second calibration that allows every additive resonance

The alternative below handles an infinite spectrum with arbitrary
additive resonances. Suppose the spectral weights visible at a
single reading satisfy
\[
      \sum_i f_i^2 e^{tE_i}\le C\exp(C(1+t)^a)
                                    \quad(t\ge0)                \tag{U11}
\]
for some finite \(a,C\). This is testable from the single-reading
trace sequence and holds, for example, for finite support or
coefficients with sufficiently rapid stretched exponential decay
in the energies.

**Theorem UE.** In Theorem U, condition 2 can be replaced by
(U11) and \(c_h<k_1^h\). The unknown bias is determined
without a nonresonance assumption.

**Proof.** Form the entire functions
\[
 \begin{split}
  c(z)&=\sum_i f_i^2 e^{-zE_i},\\
  N_i(z)&=(1+c(z))\sum_j M_{ij}f_j e^{-zE_j}
                   -\theta f_i c(z)(1+e^{-zE_i}),\\
  P_\theta(c)&=(1+c)^2+\theta^2 c .
 \end{split}
\]
The functions are entire of finite order by Cauchy–Schwarz
and (U11). For two competitors with biases \(\theta,\eta\),
the equality of the coordinate squares in (U7) gives
\[
        N_i(z)^2 P_\eta(c(z))
                   =\widetilde N_i(z)^2 P_\theta(c(z)).          \tag{U12}
\]
Indeed the common factor \(1-c^2\) cancels on positive integer
waits; expansion into absolutely convergent exponential sums
there proves the identity on a whole right half-line by
successive coefficient extraction. Analyticity gives the entire
identity. If every \(N_i\) vanishes identically, (U10) applied
to the expression for either candidate forces both biases zero.
Otherwise choose a nonzero numerator.

Suppose \(\theta^2\ne\eta^2\) and take \(\theta\ne0\) after
interchanging the models if necessary. The two polynomials
\(P_\theta,P_\eta\) have no common zero and \(P_\theta\)
has two distinct roots \(-b,-d\) with \(b,d>0\).
Every zero of \(c+b\) or \(c+d\) must have even multiplicity
by (U12). Thus both functions have entire square roots \(B,D\)
chosen positive on the positive real axis. For instance continue
a local square root analytically along paths avoiding the
zeros; the winding from every zero is even so the continuation
is single-valued and extends at each zero. They have finite
order. Since
\((B+D)(B-D)=b-d\ne0\), the entire function \(B+D\) and its
reciprocal are zero-free and of finite order. An entire logarithm
\(L\) of \(B+D\), chosen real on the positive real axis, has
\(|\Re L(z)|\le C(1+|z|)^a\) for some finite constants.
It is a polynomial. Indeed the positive Fourier coefficient of
order \(n\) of its real part on a circle of radius \(R\) is
half the \(n\)-th Taylor coefficient times \(R^n\); send
\(R\to\infty\) for \(n>a\).
But \(L(t)\to\log(\sqrt b+\sqrt d)\) as \(t\to+\infty\).
The polynomial must be constant, making \(B,D\) constant and
contradicting the nonconstant \(c\). This proves uniqueness
of the absolute bias and hence UE by case 1 of U.

## 6. Geometric identification with one binary sensor on a manifold

Suppose now the reference is a closed connected ordinary heat
manifold, the mark is smooth, and U or UE applies. Use the
metric in tick units, so \(K=e^{-L}\) with \(L\) its positive
Laplacian. Assume the algebra generated by the mark, the unit,
products and \(\Gamma(f,g)=\langle df,dg\rangle\) separates
the reference points. This does not require that the mark
itself be locally injective.

**Theorem UG.** An arbitrary smooth binary heat competitor has
the same unlabelled data of §1 if and only if, after a possible
global interchange of its symbol names, its mark is the pullback
by a Riemannian submersion onto the reference with minimal
fibers. This submersion is unique for the fixed orientation.
Thus the unlabelled data determine a least-dimensional smooth
base. In equal dimension the only ambiguity is a finite cover.
If both measurements have separating gradient algebras the
effective measurements are isometric.

**Proof.** The recovered isometry of reached spaces intertwines
the heat logarithms on their domains and the original
multiplications. By the double commutator it carries every
gradient expression to the same expression on the competitor,
and intertwines their multiplication as well. To justify
the domains, work on the dense space of smooth finite
differential preparations involving \(1,L,M_F\). It is
contained in the reached space by the reducing property, and
every new multiplication is given on it by a finite sum of the
same operations. The multiplication operators are bounded,
so the intertwinings extend. Apply this inductively to each
fixed expression.

Every finite tuple of these expressions has the same law on
the two manifolds by the moments of its products and compactness.
Take countably many expressions including all iterated products
and pairings needed to separate points. Their compact joint
images agree, by full support of the two volume measures.
The reference map is a homeomorphism onto this image.
Composing its inverse with the competitor map gives a continuous
surjection \(\pi\), unique by separation, pulling back each
expression. The algebra is uniformly dense in continuous
functions on the reference by Stone–Weierstrass. The reached
isometry is therefore pullback, and the normalized volume pushes
forward to normalized volume.

In particular the pullback intertwines ordinary heat at all
times by spectral calculus. The pullback of any heat eigenfunction
is a smooth eigenfunction, pointwise by continuity. Finitely
many eigenfunctions embed the reference smoothly: expand a
smooth embedding in Laplace eigenfunctions and approximate
in \(C^1\) by finite sums, using elliptic Sobolev estimates
for the smooth functions. Thus \(\pi\) is smooth. The Laplacian
identity on smooth functions, applied also to products, gives
pointwise equality of the pulled-back co-metrics. This is
exactly a Riemannian submersion. In a horizontal and vertical
orthonormal frame the vertical contribution to the Laplacian
of a pullback is its horizontal derivative along the trace
of the fiber's second fundamental form, up to the Laplacian
sign. The horizontal part is the base Laplacian by the
submersion. The trace therefore vanishes. Conversely a
minimal-fiber submersion intertwines the Laplacians by the same
calculation. The normalized volume pushes forward to the
unique stationary probability of the base heat kernel, and
all marked words agree. The statements on dimension and
isometry follow. This proof uses the same geometric implication
as [HS](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/volume.md), here after
recovering a separating family of differential multiplications
from unlabelled numerical observations.

### Availability beyond independent factors and calibrated products

On any fixed closed connected positive-dimensional manifold
with simple Laplace spectrum there is a dense class of smooth
binary likelihoods for which UE and UG apply. The construction
also gives an explicit genericity convention. Expand the
likelihood in an orthonormal real Laplace basis, including the
constant, and use the Banach norm
\[
               \|p\|_*=\sup_j e^{E_j^2}
                              |\langle p,e_j\rangle| .
\]
This space embeds continuously in every \(C^k\) by elliptic
regularity and heat summability. Work in its open set of
strictly interior probabilities. The following conditions are
residual there. All nonconstant coefficients are nonzero,
and the \(2d+1\) functions
\[
                A_0=p,\qquad A_{j+1}=\Gamma(p,A_j),
                                  \quad 0\le j<2d,              \tag{U13}
\]
separate the points of the \(d\)-manifold. Then (U1) holds
on all of \(L^2\), and (U11) holds since
\(tE_j-2E_j^2\le t^2/4-E_j^2\). In particular this construction
does not require a nonresonance hypothesis on any of the
higher eigenvalues.

Here are details of separation. At a point with \(v=\nabla p\ne0\),
\(A_1=|v|^2\) and the highest derivative in \(A_j\), \(j\ge2\),
occurs as \(2\nabla^j p(v,\ldots,v)\), with all remaining
terms using derivatives of lower order. The formula follows
by induction in local coordinates. The map from the \(2d\)-jet
to the \(2d+1\) values at such a point is a submersion: vary
the value, then the first derivative along \(v\), then the
successive highest symmetric derivatives along \(v\).
If both points are critical, use instead the \(2d+1\) tests
\(dp(x), dp(y), p(x)-p(y)\) in a local frame.

Fix a compact set of pairs of points at distance at least
\(1/n\). A single finite space of eigenfunction perturbations
surjects onto both \(2d\)-jets simultaneously throughout this
set. Indeed smooth bump functions supply arbitrary jets at
each distinct pair, finite eigenfunction sums approximate them
in \(C^{2d}\), and surjectivity persists in a neighborhood.
Take a finite subcover. On this parameter space and the
off-diagonal pair space, the coincidence equations for (U13)
are submersive at every zero where at least one gradient does
not vanish, by the preceding jet test. Equations for a
double-critical equal-value pair are submersive by the second
test. Their zero sets therefore have dimension at most the
parameter dimension minus one, since the pairs use \(2d\)
coordinates. Projection to parameter space has measure zero,
by countably many local smooth charts of smaller dimension.
This discussion may take place on a neighborhood of the
compact pair set. Hence arbitrary small perturbations separate
that set of pairs. Separation on the compact set is open
in the Banach norm. Intersect over \(n\) and remove the
countably many zero coefficient hyperplanes.

Finite spectral sums are dense in \(C^\infty\) in its usual
topology, so this construction also approximates any smooth
strictly interior likelihood in any prescribed finite list
of smooth seminorms. The countable residual assertion refers
to the displayed Banach topology. If the manifold additionally
has \(2E_1\) absent, the same proof in the usual smooth topology
gives ordinary residuality by U alone. Its test \(c_h<k_1^h\)
holds because the likelihood is strictly interior.

A simple noncyclic ambient example is a single height on a
round sphere with a small smooth strictly monotone perturbation
by all the higher normalized height polynomials, with nonzero
coefficients decreasing faster than \(e^{-E_j^2}\). The
reached space consists of precisely the height sector and is
cyclic there by its simple spectrum. The sector spectra and
the multiplication by the scalar are recovered by UE. The
adjusted coefficients may be chosen small enough to preserve
monotonicity and strict positivity by the same derivative
bounds. The full geometric submersion conclusion of UG uses
separation on the reference, and is not asserted for that
ambient sphere from this example alone.

## 7. What all the infinite-half gap spectra record

For the next results each half is an **entire** record, with
no extra deletion inside a half. Write \(L_0\) for conditional
expectation from a half starting at the current tick to the
hidden point at that same tick, and put \(C=L_0L_0^*\).
An omission of \(g\) ticks leaves the inner observations
\(h=g+1\) ticks apart. By conditional independence and
reversal the nonzero spectrum equals that of
\[
                         K^{h/2} C K^{h/2}.                    \tag{U14}
\]
The same formula applies on the reached space. In particular for
compact heat the operator is trace class. An interior
observation likelihood bounded above and below also supplies
the required joint densities directly. We call the protocol
consisting of the eigenvalue lists of (U14) at all positive
integer separations the **central gaps**. One can omit any
fixed finite number of the earliest separations throughout.

There is an exact criterion for equality of these lists that
requires no energy nonresonance. On the reached space choose
an orthonormal energy basis, listing energies \(E_i\) with
multiplicities and including zero. Then for every \(l\ge1\)
form the positive measure
\[
          \mathfrak M_l=
             \sum_{I:\,|I|=l}\det C_{I,I}\,
                               \delta_{\sum_{i\in I}E_i}.       \tag{U15}
\]
Repeated sums are combined. Two experiments have equal
central-gap lists if and only if these measures agree for
all \(l\). They also have the same reached heat spectrum.

Indeed the \(l\)-th elementary symmetric function of the
eigenvalues in (U14) is the integral of \(e^{-h s}\)
against (U15), by the trace on the \(l\)-th exterior power.
The formula follows as well by finite-coordinate approximation
and monotone convergence of the positive principal-minor sum.
The heat assumption ensures summability for each \(h>0\).
Thus equality of all lists gives equality of the measures
by the compact moment argument after multiplying by
\(e^{-h_0 s}\) for a fixed allowed separation \(h_0\) and
pushing by \(s\mapsto e^{-s}\). Conversely the resulting
elementary symmetric functions determine the positive
eigenvalues by the entire product \(\prod_j(1+z\lambda_j)\).
The measures are independent of the chosen bases in repeated
energy spaces by the same argument. The reached energies
themselves follow with multiplicities from
[HS39](hankel-scalar.md), whose fixed-dimensional min-max
comparison needs only injectivity on the reached space.

For illustration, if the spectrum is simple and sums of
distinct indices of each given cardinality are all distinct,
these data determine the real matrix \(C\) up to conjugation
by a diagonal sign matrix. In fact the one- and two-index
minors give the diagonal and the absolute entries. The product
of the signs around every chordless cycle in the graph of
nonzero off-diagonal entries is given by its principal
determinant. In the expansion only the two orientations of
that cycle contribute unknown signs. Chords subdivide general
cycles and their signs occur twice. Thus two signings with
the same data differ by vertex signs, constructed from a
starting vertex and finite paths in each connected component.
This describes a covariance. It need not specify the
multiplication operators of the individual likelihoods.

## 8. Prescribing the prediction covariance by small positive measurements

We give an inverse construction in which every hidden direction
is reached, the sensor is strictly positive and its future
law at a hidden point is distinct from those at other points.
The covariance in (U14) can nevertheless mask the hidden
geometry.

Begin on a finite set of \(N\) points with stationary uniform
probability and a symmetric strictly positive stochastic matrix
\(K\) with positive eigenvalues \(1,k_1,\ldots,k_m\), \(m=N-1\).
Let \(e_i\) be the nonconstant real orthonormal eigenfunctions.
Use \(N\) possible symbols with a fixed orthonormal basis
\(\varphi_j\) of their centered functions under the uniform
probability. For a real matrix \(A\) close to a positive
diagonal matrix set
\[
       p_l(x)=\frac1N
              \left(1+\epsilon\sum_{i,j=1}^m
                                        e_i(x)A_{ij}\varphi_j(l)\right).
                                                                  \tag{U16}
\]
These are positive likelihoods at small positive \(\epsilon\).
The likelihood matrix is invertible for invertible \(A\),
and already the first reading reaches the whole state space.

**Lemma UP.** For any fixed positive diagonal target \(D\)
on the nonconstant basis, all sufficiently small positive
\(\epsilon\) admit such a sensor with
\[
                             C|_{1^\perp}=\epsilon^2 D.          \tag{U17}
\]
To verify this, temporarily denote the parenthesized likelihood
factor by \(1+\epsilon q_l(x)\), and write the normalized
half-history density at its initial observation as \(1+\epsilon u\).
For an observed first symbol \(l\) and remaining record with
normalized perturbation \(u'\), the recursion is
\[
   u=\frac{q_l+Ku'+\epsilon
                    (q_l Ku'-\langle q_l,Ku'\rangle)}
                     {1+\epsilon^2\langle q_l,Ku'\rangle}.       \tag{U18}
\]
All perturbations have spatial mean zero. At \(\epsilon=0\)
the derivative in \(u'\) is \(K\) restricted to \(1^\perp\),
of norm strictly below one. Thus a fixed large ball is
preserved and contracted for small \(\epsilon\), including
in a small complex neighborhood of the parameters using
the bilinear integral for the displayed pairing. Starting
with terminal zero gives the finite conditional densities.
The infinite limit and its normalized second moments depend
analytically on the parameters. Here are details to account
for the changing record law. Use the length-\(n\) normalized
perturbation to compute its second moment against the actual
length-\(n\) record distribution. The latter has total
variation at most \((1+C|\epsilon|)^n\) in the complex
neighborhood by the product of the likelihoods. Consecutive
moments differ by at most \(C\alpha^n(1+C|\epsilon|)^{n+1}\)
using the contraction \(\alpha<1\) and consistency of the
finite distributions. Shrink the neighborhood for uniform
summability. These analytic moments give
\(\epsilon^{-2}C|_{1^\perp}\) for real \(\epsilon\ne0\).

At zero the symbols are independent and uniform. The solution
of (U18) is the sum of \(K^j q_{l_j}\) over \(j\ge0\),
so the limiting matrix has entries
\[
                 \frac{(A A^{\mathsf T})_{ij}}{1-k_i k_j}.
\]
At \(A_0=\operatorname{diag}\sqrt{(1-k_i^2)D_{ii}}\)
this is \(D\). Restrict \(A\) to symmetric matrices.
The derivative in a symmetric increment \(B\) multiplies
each entry by
\(((A_0)_{ii}+(A_0)_{jj})/(1-k_i k_j)\), so is invertible.
The implicit function theorem proves (U17). The same proof
with a square-root seed gives an open set of nondiagonal
targets, whenever \(D-KDK\) is positive definite on the
centered space.

### Complete finite-state counterexamples

For \(N\ge3\) fix any distinct \(0<k_i<1/(2N)\).
In the centered space vary the orthogonal eigenbasis of \(K\)
continuously, keeping the constant projection fixed. These
give a continuum of pairwise non-permutation-equivalent
matrices, since the nonconstant eigenvalues are simple and
there are only finitely many permutations. They are positive
entrywise by the operator norm bound on the difference from
the uniform averaging matrix. Take \(D=I\) in each basis.
The same sufficiently small positive \(\epsilon\) works
on a compact local family by the parameter-dependent implicit
function theorem. The **entire central-gap spectra** are
\[
                          \{1,\epsilon^2 k_i^h:1\le i<N\}
\]
for every member, by (U14). The nonconstant transition
energies have identical multiplicities, yet the steps are
different even as unlabelled Markov kernels. Even the
nonconstant covariance may be fixed to some other common
small positive definite matrix in the respective eigenbases.

If only a **single** separation \(h_0\) is compared, take
\(D_{ii}=k_i^{-h_0}\) on a compact family also allowing the
\(k_i\)'s to vary away from zero. All positive nonconstant
predictive eigenvalues are then \(\epsilon^2\), while the
hidden transition spectra can vary. In both constructions
full word equality after a fixed symbol permutation is impossible
between non-permutation-equivalent matrices. Indeed the
half-word isometry and multiplication identity as in §6
intertwine the diagonal multiplication algebras, which are
the full point algebras by the invertible likelihood matrices.
The primitive projections permute the points and hence
intertwine \(K\) only under a state permutation.

There is a small-alphabet obstruction even with binary output.
For \(N=2\) let \(K=\Pi+k(I-\Pi)\), with \(\Pi\) the averaging
projection for any positive two-point law and \(0<k<1\).
Use those two masses in place of the uniform state weights
in (U16). The proof works unchanged in the corresponding
\(L^2\) norm. Vary the masses in a compact nonsymmetric
interval, keep \(D=1\), and use a common small \(\epsilon>0\).
This gives positive binary experiments with the same
central-gap spectra and different stationary state weights.
In this last family the binary marginal is fair in every
experiment. The positive identifiability of U therefore
really uses the short, separately scheduled finite halves.

## 9. Positive analytic counterexamples on connected heat manifolds

Here the observation is continuous, with a strictly positive
analytic density. The construction preserves every Fourier
direction at the very first reading. In §10 it gives ordinary
heat on two nonisometric four-tori with the same central-gap
prediction spectra, and no measurable relabeling identifies
their observed processes.

Write \(X=\mathbb R^d/(2\pi\mathbb Z)^d\) in angular coordinates
with Haar probability. Let the heat step have multipliers
\(k_p=e^{-Q(p)}\) in the characters \(e_p\), with \(Q\) positive
definite quadratic and the tick included. The observation
\(y\) conditional on \(x\) has density
\[
      1+\epsilon q(y-x),\qquad
      q(z)=\sum_{p\ne0} b_p w_p e^{i p\cdot z},\qquad
        w_p=\frac{e^{-a\sqrt{Q(p)}}}{(1+\sqrt{Q(p)})^\beta},
            \quad a>0,\quad\beta>d ,
                                                                  \tag{U19}
\]
where \(b_p=b_{-p}\) is a positive bounded array bounded
away from zero. The alphabet is the torus with Haar probability
as reference. At small \(\epsilon\) all probabilities have
uniformly positive analytic densities. The coordinate
observation is genuinely noisy, and the single-reading operator
is injective by the nonzero Fourier coefficients.

**Theorem UA.** Given any even array \(d_p=d_{-p}\) with
\(0<\inf d_p\le\sup d_p<\infty\), for all sufficiently small
\(\epsilon>0\) one can choose \(b\) so that \(C=L_0L_0^*\)
is diagonal and exactly
\[
                   C e_p=\epsilon^2
                   \frac{d_p w_p^2}{1-k_p^2}e_p\quad(p\ne0),
                     \qquad C1=1.                              \tag{U20}
\]
Consequently the positive nonconstant prediction eigenvalues
at separation \(h\) are
\(\epsilon^2 d_p w_p^2 k_p^h/(1-k_p^2)\), with one entry per
nonzero lattice character. Multiplicities in real coordinates
are the same.

**Proof.** Translation covariance of the experiment already
makes \(C\) diagonal. To prescribe its entries use the
coefficient norm
\[
                      \|u\|_w=\sup_p |\widehat u(p)|/w_p
\]
including \(w_0=1\). This is a Banach algebra up to a fixed
factor. In fact \(\sum_j w_j w_{p-j}\le C w_p\): the exponential
factors use the triangle inequality, and one of the two
summation lengths is at least half the target length, leaving
the other inverse power summable. All series in this space
are uniformly convergent and real analytic in a common
smaller strip. On mean-zero elements \(K\) has norm at most
\(\sup_{p\ne0}k_p<1\).

Use (U18) with \(q_y(x)=q(y-x)\) and initial perturbation
zero in the same space. Its contraction and invariant-ball
estimates are uniform in \(y\), and hold throughout a small
complex neighborhood of \(\epsilon=0\) and the bounded seed
array \(b_p=\sqrt{d_p}\). The construction is coefficientwise
measurable in all the observations. No separability of the
coefficient supremum space is needed. For the complex
parameters use the bilinear second moments of opposite
coefficients. The arrays
\[
             \left(\frac{1-k_p^2}{w_p^2}\,
                    \mathbb E[\widehat u(p)\widehat u(-p)]
                                           \right)_{p\ne0}       \tag{U21}
\]
are analytic maps into the bounded even arrays. Indeed for
a finite word length the recursion consists of bounded
multiplications, bounded linear operations and reciprocals
on a fixed disk away from zero. The integral defining each
coordinate is against the finite-record likelihood on Haar
product space. All coordinate maps are analytic and locally
uniformly bounded, so the one-variable Cauchy estimates along
parameter lines, or their polarization, give analytic dependence
in the array norm. The uniform summable difference bound of
§8 applies to (U21) because the \(w_p^2\) denominator is already
paid by the two coefficient bounds. This also verifies analytic
dependence after passage to infinite histories.

At \(\epsilon=0\) independence and uniformity give
\[
            \mathbb E|\widehat u(p)|^2
                  =b_p^2 w_p^2\sum_{j\ge0} k_p^{2j}.
\]
Thus (U21) at zero is entrywise squaring, whose derivative
at the specified positive seed is boundedly invertible on
the even arrays. The Banach implicit function theorem gives
(U20), preserving strict positivity of the coefficients.
The equality between the moment array and the prediction
covariance follows from the conditional density formula
at the initial tick of the half. This proves UA.

### Different heat geometries cannot be removed by output relabeling

The two-observation operator on the output torus at lag \(j\)
has multipliers one at zero and
\(\epsilon^2 b_p^2 w_p^2 k_p^j\) otherwise. Thus the first
and second lag operators \(R_1,R_2\) satisfy
\[
                            R_2=R_1 K
\]
in these coordinates, with \(R_1\) injective. If a measurable
relabeling of the output torus identified two stationary laws,
it would preserve Haar probability and intertwine both
operators. Injectivity would force it to intertwine the two
heat steps themselves. Such a relabeling is almost everywhere
an isometry in tick units. One direct proof uses the images
of the finitely many coordinate characters, each a heat
eigenfunction. They give a smooth representative of the map,
since their transported versions have finite Fourier series
in the corresponding eigenspaces. The inverse has the same
property and their compositions are the identities everywhere
by continuity and full support. Heat intertwining implies
Laplacian intertwining by spectral calculus, hence equality of
the co-metrics by the product identity. Thus it suffices to
construct geometrically different tori for the counterexamples.

## 10. Four dimensions, all central omissions, every mode visible

Let
\[
    A=\begin{pmatrix}
     0&1&1&1\\ -1&0&-1&1\\ -1&1&0&-1\\ -1&-1&1&0
    \end{pmatrix},\qquad
    M_\pm=\pm3I+A,\qquad \Lambda_\pm=M_\pm\mathbb Z^4.
\]
Use the positive diagonal weights \(a=(1,\sqrt2,\sqrt3,\sqrt5)\)
and dual energies
\[
                   Q_\pm(p)=\sum_{j=1}^4 a_j (M_\pm p)_j^2 .
\]
We give the signed-lattice calculation explicitly to fix both
the multiplicities and the nonisometry in this use of the
four-dimensional construction.

The two lists of energies are equal. Indeed \(A^{\mathsf T}=-A\)
and \(A^2=-3I\), so that \(x\in\Lambda_\pm\) is equivalent to
\((\pm3I-A)x=0\bmod 12\) for an integer vector \(x\). Modulo
three this is the common test \(Ax=0\). Its solutions are
\[
                    (c-b,\ -b-c,\ b,\ c)
                              \quad \bmod 3 .
\]
Every such vector has at least one zero coordinate modulo
three: if \(b,c\) are both nonzero then \(b=\pm c\).
Modulo four the plus test requires all coordinates to have
the same parity and \(\sum x_i=0\bmod4\). The minus test
also requires common parity and has
\(\sum x_i=2x_1\bmod4\). For example the first-row congruence
gives the respective sum conditions, and subtracting the
other rows gives the parity constraints, which conversely
suffice. Thus the even vectors agree in the two lattices.
On odd vectors flip the sign of the first coordinate divisible
by three. This preserves the ternary test and switches the
two possible sums modulo four. It is an involution preserving
each coordinate magnitude, proving equal multiplicities at
every energy.

There is no linear lattice isometry between these two weighted
lattices. The four weights are rationally independent, for
example by the independent sign automorphisms of the
multiquadratic field. Thus preservation of lengths forces
preservation of every squared coordinate on the integer
lattice. By polarization and full rank this makes the
linear map diagonal with signs \(+1\) or \(-1\). Both
lattices project modulo three onto the indicated whole kernel,
by choosing representatives zero modulo four. In that kernel
the vectors vanishing at any fixed coordinate form one line,
whose nonzero vectors have all other coordinates nonzero.
A diagonal sign map preserving the kernel must therefore have
all three other signs equal, for each missing coordinate.
All four signs coincide. Such a map preserves the odd
sum condition modulo four instead of switching it. Odd
vectors do occur, for instance \((3,3,3,3)\in\Lambda_+\).
This contradiction proves nonisometry, since an isometry of
the flat tori would induce a linear isometry of the dual
lattices.

Take \(d_p=1\) in UA, with common \(a,\beta\) and a sufficiently
small common positive \(\epsilon\). By (U20), every nonconstant
eigenvalue of the central-gap prediction operator is
\[
 \epsilon^2\,\frac{e^{-2a\sqrt{Q_\pm(p)}}}
                {(1+\sqrt{Q_\pm(p)})^{2\beta}}
                \frac{e^{-h Q_\pm(p)}}{1-e^{-2Q_\pm(p)}} .
\]
Thus the **entire sequences of predictive spectra at every
central omission coincide**. Both observation laws have
strictly positive analytic densities and reach the entire
hidden \(L^2\) spaces. By §9 there is no measurable output
isomorphism of the observed processes. This four-dimensional
example therefore persists after removing all invisible
directions and any arbitrary coordinate naming.

### A separate intermittent reading protocol

There is also a version preserving all mirrored finite schedules,
at the price of allowing exact continuous observations. At each
tested position independently reveal the true point with
probability \(p_0>0\), returning an erasure symbol otherwise.
Conditional on the first successful reading, the remaining
observations are independent of the initial state. Therefore
on an eigenmode of energy \(E>0\) the finite-half covariance
starting at the first tested time is diagonal with entry
\[
                    \sum_j p_0(1-p_0)^{j-1}e^{-2t_j E},
\]
where \(t_j\) are the times from that first position to the
successive tests. The case of no success contributes zero
on nonconstant modes. This follows also by averaging the
conditional expectation given that first point, namely the
heat operator at \(t_j\) applied to the eigenfunction.
A central separation multiplies the expression by \(e^{-hE}\).
The isospectral pair above thus agrees at every mirrored
schedule in this experiment. The reveal event is recognizable
by the nonatomic part of the marginal, and conditioning on
two reveals gives the ordinary heat kernel, again excluding
a relabeling of the stationary law.

## 11. A single cut can also lose the heat energies themselves

At one fixed separation \(h_0\), UA can match two different
heat spectra whenever their ordered energies admit a
multiplicity-preserving pairing within bounded distance.
More precisely, suppose the two flat tori have a bijection
of their nonzero **pairs** \(\{p,-p\}\) with
\[
                      |Q(p)-Q'(p')|\le C .
\]
In the first take \(d_p=1\). For the second prescribe \(d'_{p'}\)
by equating
\[
        \frac{w_p^2 e^{-h_0 Q(p)}}{1-e^{-2Q(p)}}
           = d'_{p'}\,\frac{(w'_{p'})^2 e^{-h_0 Q'(p')}}
                                       {1-e^{-2Q'(p')}} .
\]
The ratios so defined are positive and uniformly bounded
above and below by (U19). UA gives strictly positive analytic
channels with exactly the same predictive eigenvalue list
at \(h_0\). Unlike §10, this construction does not require
the heat operators to be isospectral.

Here are explicit examples in each \(d\ge5\). Take integral
diagonal forms
\[
         Q=\operatorname{diag}(2,2,\ldots,2),\qquad
         Q'=\operatorname{diag}(1,4,2,\ldots,2).
\]
Their determinants agree and their first positive energies
differ. We verify the bounded pairing directly. For any fixed
positive integral diagonal form \(Q\) in dimension \(d>4\),
\[
 \#\{p:Q(p)\le N\}
         =\frac{\pi^{d/2}N^{d/2}}{\Gamma(1+d/2)\sqrt{\det Q}}
                                          +O_Q(N^{d/2-1}).       \tag{U22}
\]
This error immediately gives a bounded difference between
the two ordered energy lists by comparing at \(N-C,N+C\)
for a sufficiently large fixed \(C\), in both directions.
All positive multiplicities come in opposite pairs and the
same comparison applies after keeping one member per pair.

**Proof of (U22).** Put \(\delta=N^{-1}\),
\(\Theta_m(z)=\sum_{l\in\mathbb Z} e^{-m z l^2}\), and
\(B_N(t)=\sum_{j=0}^N e^{j(\delta+2\pi i t)}\).
For integral \(N\), Fourier orthogonality gives the count as
\[
          \int_{-1/2}^{1/2}B_N(t)
                   \prod_{m\in\operatorname{diag}Q}
                               \Theta_m(\delta+2\pi i t)\,dt .
\]
We use \(|B_N(t)|\le C\min(N,\|t\|_{\mathbb R/\mathbb Z}^{-1})\).
Write \(R=\lfloor\sqrt N\rfloor\). For \(|t|\le1/R\),
the periodized Gaussian Fourier expansion gives the product
as \(\pi^{d/2}(\delta+2\pi i t)^{-d/2}/\sqrt{\det Q}\)
up to error
\[
        C |z|^{-d/2}\exp(-c\delta/|z|^2),\qquad z=\delta+2\pi i t.
\]
Indeed the nonzero dual terms have decay from
\(\Re(1/z)=\delta/|z|^2\), bounded below on this arc.
Multiplying the error by the bound for \(B_N\) and integrating
costs \(O(N^{d/4})\), for instance by scaling \(t\) by
\(N^{-1/2}\). The integral of the main term can be extended
to the real line at cost \(O(N^{d/4}+N)\), by using
\(O(1/|t|)\) on the remaining part through \(1/2\) and the
trivial bound \(O(N)\) beyond. The Fourier transform identity
for \(x^{d/2-1}e^{-\delta x}1_{x>0}/\Gamma(d/2)\) evaluates
the extended integral as
\[
   \frac{\pi^{d/2}}{\sqrt{\det Q}\,\Gamma(d/2)}
                  \sum_{j=1}^N j^{d/2-1}.
\]
This has the stated main term with admissible error.

For the remaining product integral use rational arcs
\(t=b/q+\beta\), \(2\le q\le R\), \((b,q)=1\),
\(|\beta|\le1/(qR)\). They cover by the elementary rational
approximation pigeonhole principle. On each arc,
\[
                 |\Theta_m(\delta+2\pi i t)|
                              \le C_m(q|\delta+2\pi i\beta|)^{-1/2}.
\]
In fact split the Gaussian sum into the residue classes modulo
\(q\) and use the periodized Gaussian formula on each class.
The result, with \(z=\delta+2\pi i\beta\), has prefactor
\(q^{-1}\sqrt{\pi/(m z)}\) times a sum indexed by dual integers
\(l\), with Gaussian factors \(e^{-\pi^2 l^2/(m q^2 z)}\).
Their absolute sum is bounded since
\(\delta/(q^2|z|^2)\gtrsim1\). Each remaining finite coefficient
is a sum over \(r\bmod q\) of
\(e^{2\pi i(-mbr^2+lr)/q}\), of magnitude at most \(\sqrt{2m q}\).
Indeed in its squared magnitude, grouping pairs by their
difference \(s\) leaves only the \(\gcd(2m,q)\) differences
with \(2mbs=0\bmod q\), each costing at most \(q\).

Sum \(|B_N|\) at each denominator over the nonzero arc
centers, getting \(O(q\log(2q))\) by their spacings. The
integral of \((\delta+|\beta|)^{-d/2}\) costs
\(O(N^{d/2-1})\). Thus the entire remaining contribution is
bounded by
\[
                  C N^{d/2-1}
                     \sum_{q\ge2}q^{1-d/2}\log(2q),
\]
finite for \(d>4\). This proves (U22), and proves the
single-separation counterexample in these dimensions. It
does not use this counting error in dimension four.

## 12. Losing even the first energy in dimension four

We now give a dimension-four pair for the **single** separation
construction of §11. Unlike the isospectral pair of §10, these
manifolds have different first heat energies. The observation
kernels are again positive analytic convolution densities,
with full reach already at the first reading.

Put
\[
    L=\{x\in\mathbb Z^4: x_1=0\bmod3\},\qquad
    L'=\{x\in\mathbb Z^4:\sum_i x_i=0\bmod3\}.
\]
Use these as dual lattices with ordinary Euclidean squared norm,
expressed in lattice bases as two positive definite quadratic
forms. The first nonzero energies are 1 and 2. The essential
point is a **bounded pairing** of their complete ordered
squared-length lists, rather than just agreement of leading
Weyl asymptotics. We give an elementary proof of the required
estimate, including cancellation of the potential logarithmic
loss in four dimensions.

### The difference of the two theta series

For \(\Im z>0\) let
\[
       F(z)=\sum_{x\in L}e^{2\pi i z|x|^2}
                    -\sum_{x\in L'}e^{2\pi i z|x|^2},
       \qquad G(z)=F(z/6).
\]
Every nonzero coefficient of \(F\) has index \(1\bmod6\).
For even squared lengths, the order-four symmetric Hadamard
matrix with first row and column all ones, divided by two,
is a norm-preserving bijection on that shell of the integer
lattice. Indeed the coordinate sum is even, so the image is
integral, and this orthogonal matrix is an involution. Its
first output coordinate is half that sum, interchanging the
two divisibility counts on the shell.
For the test modulo three, group vectors by permutations and
independent sign changes. If \(r\) coordinates are nonzero
modulo three, the proportion satisfying the first test is
\(1-r/4\), and the proportion satisfying the second is
\((1+2(-1/2)^r)/3\), by the three-character sum or by direct
counting. They agree at \(r=0,2,3\). At \(r=1,4\) the
squared norm is one modulo three. This proves
\[
                         G(z+1)=e^{\pi i/3}G(z).
\]

Let \(A=\sum_j e^{2\pi i z j^2}\), \(B=\sum_j e^{2\pi i z9 j^2}\).
The two nonzero residue classes of \(j\bmod3\) have equal theta
sum \((A-B)/2\). The lattice test by the sum of the coordinates
gives
\[
 F(z)=A^3B-\tfrac13\big(A^4+2((3B-A)/2)^4\big)
             =\tfrac38(A-B)(3B-A)(A^2+3B^2).
\]
On the rescaled dual lattices \(3L^*,3(L')^*\) the difference
of theta series is \(A B^3-B^4-2((A-B)/2)^4=F(z)/3\):
the first requires all coordinates except the first divisible
by three and the second requires all coordinates congruent
to each other. Both original lattices have covolume three.
Periodizing the Gaussian on these lattices therefore gives
\[
                            G(-1/z)=-z^2 G(z).                  \tag{U23}
\]
In detail the transformation from the theta sum at
\(-1/(6z)\) has factor \((-3iz)^2/3\) and the transformed
lattice sums are those of the rescaled duals at \(z/6\).

Define periodic functions \(\chi_{12}\) equal to \(1\) at
\(\pm1\bmod12\), \(-1\) at \(\pm5\bmod12\), zero elsewhere,
and \(\chi_4\) equal to \(1,-1\) at \(1,-1\bmod4\) respectively,
zero elsewhere. Put
\[
     P(z)=\sum_j\chi_{12}(j)e^{\pi i z j^2/12},\qquad
     Q(z)=\sum_j j\chi_4(j)e^{\pi i z j^2/4}.
\]
Their product transforms under \(z\mapsto z+1,-1/z\)
exactly as \(G\). For translation use the squares of the
allowed residues. For inversion the two finite Fourier sums
with positive phase are \(\sqrt{12}\chi_{12}(l)\) and
\(2i\chi_4(l)\), checked by the listed residues. Inserting
these into the periodized one-dimensional Gaussian formula
gives \(P(-1/z)=\sqrt{-iz}\,P(z)\) and
\(Q(-1/z)=(-iz)^{3/2}Q(z)\). For the second identity the
Fourier transform of the extra factor \(j\) multiplies the
term at frequency \(l/4\) by \(-lz\) before using the finite
sum. Use the square root positive at \(z=i\).

The leading term of \(G\) is \(6e^{2\pi iz/6}\), whereas that
of \(PQ\) is \(4e^{2\pi iz/6}\). The equality
\(G(z)=\tfrac32 P(z)Q(z)\) follows from a vanishing argument.
If the difference \(H\) were nonzero its leading exponent at
infinity would be \(a\ge7/6\) in units of \(2\pi iz\),
by the common translation character. On
\[
   |\Re z|\le1/2,\quad |z|\ge1,\quad y=\Im z\le Y
\]
use the invariant smooth function
\(\frac12\log(y^2|H(z)|^2+\epsilon)\), \(\epsilon>0\).
Its planar Laplacian is bounded below by \(-1/y^2\).
Indeed off the zeros this is a convex increasing function
with derivative at most one of \(\log y+\log |H|\), and the
bound extends by continuity. The flux through the vertical
sides cancels by translation and the flux through the two
circular halves cancels by inversion, which exchanges the
sides of the circle and preserves normal derivative times
arclength under conformal change. The integral of \(1/y^2\)
is bounded by \(\pi/3\) by integrating from
\(y=\sqrt{1-x^2}\) to infinity. Thus the flux through the top
is at least \(-\pi/3\). At fixed sufficiently large \(Y\) send
\(\epsilon\downarrow0\), with no top zeros by the leading
Fourier term. As \(Y\to\infty\) the flux tends to \(-2\pi a\),
a contradiction.

Substitute \(6z\) for \(z\). For the counts through squared
norm \(N\), this gives
\[
       N_L(N)-N_{L'}(N)
       =\frac32\sum_{j^2+3l^2\le4N}\chi_{12}(j)\,l\chi_4(l)
       =O(N).                                                   \tag{U24}
\]
For each fixed \(j\) the inner weighted sum is \(O(\sqrt N)\)
by bounded partial sums of \(\chi_4\). There are \(O(\sqrt N)\)
choices of \(j\).

### From the counting error to bounded pairing

At each \(n=3\bmod6\) the integer sphere in four dimensions
contains at least \(8n\) points, by Jacobi's four-square
identity \(r_4(n)=8\sum_{d\mid n,\,4\nmid d}d\) for positive
integers. On this shell the number of nonzero residues modulo
three is either zero or three, so the proportions in both
lattices are at least \(1/4\) by the sign and permutation
count above. Thus each lattice gains at least \(2n\) points
at every such index. A fixed sufficiently large number of
consecutive six-step intervals near \(N\) supplies more
than the entire \(O(N)\) discrepancy in (U24), in either
direction. Comparing the counts at \(N\) and \(N+C\) now
bounds the difference between corresponding ordered energies
by a fixed constant, enlarging it for the finitely many small
indices. Pairing opposite vectors divides the nonconstant
counts by two and preserves the conclusion.

The prescription before (U22) therefore applies in dimension
four as well. For **any one specified central gap**, two
connected flat four-tori with different first energies admit
strictly positive analytic observation densities, each
injective already at the first reading, with exactly equal
prediction spectra at that gap. The same two experiments
cannot have equal spectra at all central gaps by (U15).
The examples in §§9–12 use continuous observations. The
finite-alphabet counterexamples of §8 are finite Markov
chains, not connected ordinary heat manifolds.
