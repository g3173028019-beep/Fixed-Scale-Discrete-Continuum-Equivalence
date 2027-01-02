# Directional forecasts must retain exponentially many coordinates

This note treats one fixed positive heat time. All hidden marks
may oscillate indefinitely and the stationary masses may have
arbitrary tails. The location of the sites is used only for the
jump count.

The ordinary record carries no arrow of time. Now reveal the
current hidden site, and compare two **observable** forecasts from
it. One predicts the next block of letters and the other predicts
the preceding block in reverse order. Below the visible dimension
the difference of these probability vectors has exponentially
growing linear complexity. Moreover its time series retains
positive entropy even after projecting away any prescribed
exponentially large list of coordinates. With a common likelihood
floor the entropy persists conditional on the whole ordinary
record.

## 1. Statement

Use a finite likelihood alphabet on a closed connected heat
experiment at time \(t>0\), matched at every word by a stationary
countable hidden Markov model with independent site emissions.
Assume the exact single-step selector surplus of
[AC §4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md). In particular
this holds for the full generating character experiment of a
flat \(d\)-torus in separated placement dimension \(n<d\)
with bounded jumps. A finite list of bounded real marks can be
read through weak positive likelihoods spanning them, by the
same affine combinations on both sides. In that case the
posterior statement below concerns this chosen readout.

Write \(X_t\) for the hidden sites and \(Y_t\) for the letters,
using integer subscripts for ticks. From each positive-mass
site form the vector
\[
  d_l(x)(w)=
      \Pr\{Y_{1:l}=w\mid X_0=x\}
      -\Pr\{(Y_{-1},\ldots,Y_{-l})=w\mid X_0=x\}.
      \tag{N1}
\]
These are differences of actual probabilities. No knowledge of
the next hidden site is assumed when making either prediction.

**Theorem N.** There are constants \(a,C>0\) such that for every
sufficiently large \(l\) the following holds. Fix any distinct
deterministic times \(t_1,\ldots,t_N\). At each time choose a
deterministic linear subspace \(L_j\) of the vector space of
length-\(l\) word probabilities, with
\(\dim L_j\le e^{al}\). For arbitrary deterministic offsets \(b_j\),
\[
 \Pr\left\{
     \operatorname{dist}_1(d_l(X_{t_j}),b_j+L_j)
                  \le e^{-Cl}\quad(1\le j\le N)
     \right\}\le  C e^{Cl}\exp(-e^{-Cl}N).
     \tag{N2}
\]
The constants are uniform at fixed test data and packing bounds.
The estimate holds also for the forward and backward forecast
vectors individually, in place of their difference.

If the hidden letter probabilities have a common positive floor,
the offsets in (N2) may be **arbitrary functions of the entire
ordinary record**; the subspaces are still deterministic. The
same unconditional bound then holds with adjusted \(C\). In
particular, for any fixed sequence of times and subspaces, almost
surely in the ordinary record the posterior probability is
\(\le\exp(-e^{-C'l}N)\) for all large \(N\), simultaneously for
all offsets. Constants in this version may depend on the floor.

Taking a single fixed subspace, (N2) implies that the affine span
of \(d_l(x)\) over the sites has dimension greater than \(e^{al}\).
The same conclusion holds over any set of sites in which the walk
can stay for \(N\) ticks with probability \(e^{-o(N)}\) along an
unbounded sequence. There is no bound on the size of such a set.

## 2. A low-rank identity test at each hidden site

Use \(D>V_*\) labels in a fixed torus selector with
\(V_*=V(2L+1)\) for half lengths at most \(L\), or the analogous
single-step surplus. For \(k\) repetitions take the alternating
matrix of selector pairs, with a blank step between pairs and
one initial blank to start in the strict future. On the
continuum its value on \(1\) is pointwise \(I_s\),
\(s=D^k\). Let \(l\) be at least the maximum list length,
padding shorter lists with blanks at the right. The resulting
matrix of real linear statistics of a forward word of length \(l\)
will be denoted \(A(w)\). If complex statistics are needed use
complex matrices as a real Hilbert space with the real
Hilbert–Schmidt inner product. The linear map
\[
          \mathcal A v=\sum_{|w|=l}v(w)A(w)
\]
has norm from \(\ell^1\) to Frobenius norm at most \(C_0^k\)
for fixed \(C_0\). Indeed the individual list costs and the
number of labels are at most exponential. Choose \(k\) proportional
to \(l\), rounded down with a sufficiently small constant, at
each large \(l\).

Define \(S^\pm_t=A(Y_{t\pm1},\ldots,Y_{t\pm l})-I_s\), with
indices in the indicated orientation, and
\(Z^\pm(x)=\mathbb E[S^\pm_t\mid X_t=x]\). On the hidden model,
\[
            \operatorname{rank}(I_s+Z^\pm(x))
               \le r:=V(1+L)V_*^{k-1}.
               \tag{N3}
\]
Indeed condition on the starting site and cut between the halves
of each pair. Each cut tuple gives an outer product, and the
reversed hidden step uses the same undirected neighborhoods.
On the continuum the corresponding conditional means are zero
for every continuum state in **both** directions by reversibility.
Consequently under the common stationary observed law,
\[
       \mathbb E S_t^\pm=0,\qquad
       \mathbb E\, [ S_t^-\otimes S_t^+ ]=0 .
       \tag{N4}
\]
The tensor is over the real coordinates; the two halves are
conditionally independent at the central continuum state.

## 3. A quantitative separation in every small subspace

For an orthogonal projection \(P_0\) in this real matrix space
of rank \(p\) with \((p+2)r<s\), let \(Q_0=I-P_0\).
There is a vector \(v\) of norm at most one in the range of
\(P_0\) such that every \(Z\) with \(\|Z\|_{\rm F}\le C_1^k\)
and \(\operatorname{rank}(I_s+Z)\le r\) satisfies
\[
             \|Q_0 Z\|_{\rm F}+\langle v,Z\rangle\ge1.
             \tag{N5}
\]
Take \(C_1\) sufficiently large to include the two families in
(N3). For any probability on this compact set, the expectations
of \(P_0 Z\) and \(\|Q_0 Z\|_{\rm F}\) can be matched by a convex
combination of at most \(p+2\) points by finite-dimensional
convexity. The corresponding combination of \(I_s+Z\) has
rank at most \((p+2)r<s\) and hence distance at least one
from \(I_s\) in Frobenius norm. Thus
\[
       \|P_0\mathbb E Z\|_{\rm F}+\mathbb E\|Q_0 Z\|_{\rm F}
                         \ge1 .
\]
Maximizing the first pairing over the unit ball and applying
finite-dimensional convex minimax to the compact convex hull
of the displayed statistics proves (N5). Since \(D>V_*\),
we may take \(p\le e^{al}\) for some fixed \(a>0\).

## 4. Empirical products along the path

Choose \(P_j\) projecting onto \(\mathcal A L_j\) and
\(Q_j=I-P_j\). Take \(v_j\) as in (N5). We prove an estimate
for any deterministic subcollection of \(m\) of the times with
pairwise disjoint windows of length \(2l+1\) surrounded by
\(Bl\) additional blank ticks on each side. Here \(B\) is a
sufficiently large fixed integer. Use the abbreviation
\(\overline{D}=m^{-1}\sum_j D_j\) over this subcollection.
For any of
\[
       F(x)=Z^+(x)-Z^-(x),\qquad Z^+(x),\qquad Z^-(x)
\]
let \(S_j\) be the same combination of the corresponding
\(S^\pm_{t_j}\). Put \(F_j=F(X_{t_j})\). We claim that except
with probability \(C_2\exp(-e^{-C_2 l}m)\),
\[
          \overline{\langle Q_j F_j,S_j\rangle}\ge 1/2.
          \tag{N6}
\]

Here are the details. In all averages below a fixed tolerance
\(\epsilon=1/64\) suffices. Averages tested against deterministic
vectors \(v_j\) satisfy
\[
          |\overline{\langle v_j,Z^\pm(X_{t_j})\rangle}|
                         \le 2\epsilon
\]
outside an exceptional event of the indicated size. Replace
\(Z^\pm(X_{t_j})\) first by \(S^\pm_{t_j}\). The difference is a
bounded martingale difference in the forward or backward ordering,
using the hidden filtration through the central site, because
the windows are disjoint. For the observed statistics, condition
successively on the previously revealed windows on the continuum.
The intervening blank heat steps make their conditional means
arbitrarily close to their stationary means by a uniform
geometric mixing estimate. The blank count \(Bl\) absorbs the
growth \(C^l\) of the statistics, so the conditional means are
within \(\epsilon/2\) of zero by (N4), and the same martingale
estimate applies.

We also have
\[
       |\overline{\langle Q_j Z^-(X_{t_j}),Z^+(X_{t_j})\rangle}|
                              \le 3\epsilon
\]
with the same type of exception. Replace \(Z^+\) first by
\(S^+\) in forward order with the first factor known at the
center. Then replace \(Z^-\) by \(S^-\) in backward order with
the future statistic \(S^+\) already known. The observed product
has stationary mean zero by (N4), so apply the preceding
mixing estimate. These uses of conditional independence are
on opposite sides of the same central tick; no assumption
equating a hidden forward and backward step is made.

By (N5) and the scalar square-mean inequality, each of
\(\overline{\|Q_j Z^\pm(X_{t_j})\|_{\rm F}^2}\) is therefore at
least \((1-2\epsilon)^2\) except with the stated probability.
For the difference of the two forecasts subtract at most
\(6\epsilon\) from twice this bound. Finally replace the second
factor in \(\overline{\langle Q_j F_j,F_j\rangle}\) by the
observed \(S_j\), using the same one-sided martingales with
\(Q_j F_j\) known at the center. This costs at most
\(2\epsilon\). All scalar increments here are bounded by
\(C_3^l\), including the product increments. The elementary
bounded martingale inequality and a fixed finite union prove
(N6).

## 5. Offsets chosen after seeing the ordinary output

For deterministic offsets select a disjoint subcollection of
size at least \(N/(C_4 l)\). If (N2)'s event occurs, then
\[
               \|Q_j F_j-z_j\|_{\rm F}\le C_0^k e^{-Cl},
               \qquad z_j=Q_j\mathcal A b_j .
\]
For an individual forecast replace \(\mathcal A b_j\) by
\(\mathcal A b_j-I_s\). Clip each \(z_j\) to the centered ball
of radius \(\sup_x\|F(x)\|_{\rm F}\), or the larger uniform
bound \(C_5^l\). This does not increase the approximation error.
For large enough \(C\), on that event (N6) implies
\(\overline{\langle z_j,S_j\rangle}\ge 1/4\). The observed
statistics have stationary mean zero and are exponentially
concentrated about zero by the same blank-window argument.
This proves (N2).

For the assertion about observed-data-dependent offsets the
previous replacement cannot be made directly with a future
dependent coefficient in a hidden martingale. Instead use the
[independent erasures of M §4](heavy.md). At each tick, independently
with probability \(\eta>0\), the ordinary letter is emitted
uniformly and a fresh test letter is emitted with the original
likelihoods. At the other ticks the ordinary emission probabilities
are \((p_i-\eta/a_0)/(1-\eta)\) for alphabet size \(a_0\).
This preserves the exact joint hidden and ordinary law. Choose
\(\eta\) small using the floor and the positive half-heat kernels
as in M §4. The latter ensure that even if the continuum letters
can vanish, the adjusted likelihoods sandwiched by half-heat
steps give nonnegative kernels.

From the deterministic disjoint subcollection retain only those
windows, including their buffers, entirely erased. Outside an
event of probability at most \(C_6\exp(-e^{-C_6 l}N)\) their
number is at least \(e^{-C_6 l}N\), by the independent binomial
bound. **Condition just on the mask**. The hidden path and
fresh test letters at the selected windows have their original
law. Thus (N6) applies to the selected times with the fresh tests.
It uses only \(F(X_{t_j})\) and the deterministic projections,
not \(b_j(Y)\).

Next condition on both the mask and the entire ordinary record.
The clipped vectors \(z_j\) are now prescribed. On the continuum
the conditional law of the fresh tests inside the erased windows
is ordinary heat with nonnegative exterior data. Each window
has unread buffers on both sides. Propagating the normalized
exterior data through those buffers makes the law on the center
within \(O(e^{-c_0 Bl})\) of stationary in total variation, even
after previously selected fresh windows have been revealed.
Indeed both propagated densities are uniformly close to one by
the heat minorant and one smoothing step. If needed, one buffer
step at each end is reserved for the half-heat argument. This
reasoning follows first for finite conditioning records and then
for the whole record by conditional expectation convergence.
It transfers to the hidden observed law by equality of all
extended observation words. Consequently the event
\(\overline{\langle z_j,S_j\rangle}\ge 1/4\) with these fresh
statistics has the same exponentially small bound, uniformly
in the offsets. Choosing \(B\) large initially absorbs the
uniform bound on the clipped vectors. Combining the two
exceptional-event estimates proves the adaptive version of (N2).

Finally take the supremum of posterior tube masses over rational
offset tuples at twice the tolerance. A measurable choice can
approximate this countable supremum, so its expectation has
the bound in (N2) with adjusted constants. Markov's inequality
and summability give the asserted eventual posterior estimate
for every offset by density, decreasing the original tolerance
if necessary.

## 6. Exponential dimension with entropy in every direction

With a common floor, a scalar word statistic that predicts any
nonzero directional bias must retain entropy even after the whole
record is given. This statement alone requires no placement deficit.
It has a quantitative form useful in combination with (N3).

Let \(u\) be a real scalar function on length-\(l\) words,
\(|u|\le1\), and set \(g(x)=u\cdot d_l(x)\),
\(\sigma^2=\mathbb E_\pi g(X_0)^2>0\). Write \([g]_\rho\)
for any finite quantization with numerical representatives within
\(\rho\) of the true value. There exist constants depending only
on the observation data and floor such that for
\(\rho\le c_0\sigma^2\) and all distinct deterministic times,
\[
     H\big(([g]_\rho(X_{t_j}))_{j=1}^N\mid Y_{\mathbb Z}\big)
                  \ \ge\ c_1 N e^{-C_1 l}\,(\sigma/2)^{C_1}.
                  \tag{N7}
\]
Without a floor the unconditional entropy satisfies the same
bound. No ergodicity of the hidden model is assumed.

To prove this, select \(m\ge N/[C(l+1+\log(2/\sigma))]\) disjoint
windows with enough blank buffer to make the conditional mean
of the fresh future-minus-past test \(T_j\) at most
\(\sigma^2/100\) in absolute value, uniformly in the exterior.
This takes \(O(1+\log(2/\sigma))\) buffer ticks because
\(|T_j|\le2\). As in Section 5 let \(I_j\) indicate that the
whole window including its buffers was erased, with common
probability \(p\ge e^{-C(l+1)}(\sigma/2)^C\). For the unconditional
result use the ordinary tests directly and take \(I_j=1\).

Write \(U_j=[g]_\rho(X_{t_j})\). The true joint law satisfies
\[
     \mathbb E\sum_j I_j U_j T_j
            = p\sum_j\mathbb E[U_j g(X_{t_j})]
            \ge \tfrac34 mp\sigma^2,
\]
since erasures are chosen independently of the hidden path,
and the fresh readings before conditioning on the ordinary record
have the prescribed means given the current hidden site. Take
\(c_0\) sufficiently small. Compare this law to the law making
the vector of \(U_j\)'s conditionally independent of the fresh
tests given the mask and ordinary record, preserving both
conditional marginals. In the unconditional calculation use
the independent product of the two marginals. The relative
entropy is at most the left side of (N7), by conditional mutual
information and the entropy chain rule.

Under the comparison law, even with all \(U_j\)'s fixed, the
conditional exponential moment of
\[
       s\sum_j I_j U_j T_j
         -\frac{s\sigma^2}{100}\sum_j I_j |U_j|
         -C_2 s^2\sum_j I_j U_j^2
\]
is at most one for \(s>0\). Reveal the tests successively and
use the uniform conditional mean bound and the elementary
bounded-increment inequality. The variational inequality for
relative entropy lower bounds it by the true expectation of
this display. Since \(|U_j|\le3\) and
\(\mathbb E\sum I_j U_j^2\le 3mp\sigma^2\), a small fixed
\(s>0\) gives \(c mp\sigma^2\). Absorb the window-selection
factor into the constants to obtain (N7).

**Consequences below the cut dimension.** On the real Euclidean
space of length-\(l\) word coordinates the covariance of \(d_l(X_0)\)
has at least \(e^{a'l}\) eigenvalues at least \(e^{-C'l}\), for
some \(a',C'>0\) and all large \(l\). Indeed set
\(F=\mathcal A d_l=Z^+-Z^-\). For any subspace of dimension
\(p\le e^{al}\) of the matrix space, (N4), (N5) and conditional
independence give
\[
        \mathbb E_\pi\|Q_0 F\|^2
             =\sum_\pm\mathbb E_\pi\|Q_0 Z^\pm\|^2\ge2 .
\]
Apply this to the \(\mathcal A\)-image of the first \(p\)
eigendirections of the word covariance. The norm of
\(\mathcal A:\ell^2\to{\rm HS}\) is at most exponential in \(l\)
by Section 2 and the finite alphabet. Thus the sum of the
remaining eigenvalues is at least \(e^{-Cl}\). There are only
exponentially many of them, proving the assertion. The vector
is centered by observed time symmetry.

Take the corresponding spectral subspace of dimension
\(\ge e^{a'l}\). For **every unit vector in that subspace**
the scalar bias has variance at least \(e^{-C'l}\), so (N7)
gives entropy at least \(N e^{-C''l}\) at a common resolution
\(e^{-C''l}\), with constants adjusted. This does not claim
statistical independence of these directions. A complementary
statement for the original word basis follows by discarding any
\(\lfloor e^{al}\rfloor\) coordinate directions in (N2).
Equivalently, the covariance tail estimate with those coordinate
projections shows that exponentially many **individual words**
have such a variance and entropy bound.

## 7. A dimension obstruction with no regularity of the marks

In particular, for a generating \(d\)-torus at one fixed positive
time, the rank condition
\[
 \liminf_{l\to\infty}
   l^{-1}\log\left(1+\dim\operatorname{span}
                           \{d_l(x):\pi_x>0\}\right)=0
       \quad\Longrightarrow\quad n\ge d .
       \tag{N8}
\]
The same conclusion holds if the differences admit uniform
approximation on a subsequence by subexponential-dimensional
affine spaces with errors decreasing faster than every
exponential. The restriction can also be imposed only on any
set with the survival property in Section 1. All mark oscillations
and hidden currents, including arbitrarily complicated ones
at infinity, are allowed.

For example if all differences lie in a fixed finite sum of
spaces spanned by tensor products of independent site readings
whose parameters are polynomial in a fixed finite vector of
features of \(x\), with fixed degree per tick, their span grows
at most polynomially. Indeed each coordinate is a polynomial of
degree \(O(l)\) in those features. The feature functions may
vary arbitrarily from site to site. More generally this applies
to differences of finite-state matrix-product forecasts with
polynomial entries of uniformly bounded degree in those features,
even if the common part of the two forecasts is unrestricted.
The condition concerns the two observable conditional laws; a
large crossing current or a positive entropy rate of the hidden
trajectory by itself does not enforce (N8) or its failure.

## 8. Removing the hidden likelihood floor by a two-sided argument

For this section take the continuum hypotheses of
[the January hidden entropy theorem H](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/hidden.md):
smooth strictly positive likelihoods on a closed connected heat
source with either an immersive likelihood tuple, or a flat
torus and some nonconstant likelihood. Work in an irreducible
stationary hidden class. **Hidden likelihoods may vanish.**
Write \(p_x^+,p_x^-\) for the two probability measures on
infinite one-sided letter sequences conditional on the current
site, with the past read in reverse order and the present letter
omitted. Put \(d(x)=p_x^+-p_x^-\).

**Theorem F.** If \(d\ne0\) at any positive-mass site, the
process \(d(X_j)\) has strictly positive entropy rate conditional
on the entire ordinary output. More generally, for any finite-
dimensional space \(E\) of signed measures on the one-sided
sequence space,
\[
         h\big((d(X_j)\bmod E)_j\mid Y_{\mathbb Z}\big)=0
             \quad\Longrightarrow\quad d(x)\in E
                    \quad\text{at every positive-mass site}.
                    \tag{N9}
\]
The process of full forward forecasts \(p^+_{X_j}\) has positive
conditional entropy in every realization, also after quotienting
by any finite-dimensional space. The same holds for backward
forecasts. The directional assertion requires no dimension deficit.
Under the deficit of Theorem N the alternative on the right of
(N9) is impossible for every such \(E\).

For countable-valued processes here, relative entropy rate is the
supremum for finite measurable partitions of the values, allowing
infinite entropy of the one-time marginal. The quotient notation
requires only a countable partition of the hidden sites according
to equality modulo \(E\).

### 8.1. Zero-rate site factors have discrete posterior probabilities

The following fact is valid for any stationary ergodic countable
hidden Markov chain. If \(G_j=G(X_j)\) is a countable-valued site
factor with zero entropy rate relative to all the observations,
then for some finite integer \(b\ge1\), its **entire two-sided**
path given the observations is uniform on exactly \(b\) possibilities
almost surely. In particular the posterior probability of any
event in this path is in \(\{0,1/b,\ldots,1\}\).

For a finite partition \(U_j\) of the factor and fixed \(r\), the
entropy of \(U_1,\ldots,U_{kr}\) conditional on all observations
is at least
\[
          k\, H(U_1,\ldots,U_r\mid X_0,Y_{\mathbb Z}).
\]
Use the chain rule in consecutive \(r\)-blocks and condition
additionally on the hidden site immediately preceding each
block. The hidden past and future remain independent given
that site and all the emissions, by the two-sided Markov
factorization. Zero rate makes the block entropy on the right
zero. Apply this to all finite distinguishing partitions and
all \(r\), also in reverse time. It follows that the whole
factor path is determined by \(X_0,Y_{\mathbb Z}\). Its
conditional law given only \(Y_{\mathbb Z}\) is therefore
countably atomic. The mass of the realized atom is a positive
shift-invariant random variable by equivariance of conditional
laws, so is constant by ergodicity. A probability all of whose
positive atoms have this common weight has the claimed form.

### 8.2. A finite-rank test with the central letter retained

Let \(m\) be the stationary one-sided output law, the same on
the two orientations. For the present letter \(i\), let
\(L_i(s,z)\) be the joint density, relative to \(m\otimes m\),
of the preceding and following half histories in the event
\(Y_0=i\). Thus its integral is \(\Pr(Y_0=i)\). It is symmetric,
strictly positive and satisfies
\[
       \det[ L_i(s_j,z_k)]_{j,k=1}^r\ne0
\]
almost surely under \(2r\) independent \(m\)-draws, for every
finite \(r\). Indeed the formula of H gives
\(L_i(s,z)=\langle u_s,X_i u_z\rangle\) with
\(X_i=K^{1/2}M_{a_i}K^{1/2}\). The latter operator is injective
on the infinite-dimensional observable Hilbert space since the
continuum likelihood is strictly positive. Almost every list
of \(r\) history vectors is independent: each preceding proper
span has probability zero by the positive-measure spanning
property of H. Conditional on the first list, the vectors of
its pairings through \(X_i\) with another random history avoid
every proper linear subspace of \(\mathbb R^r\) by the same
property. This proves the determinant assertion.

Consequently if a kernel \(B(s,z)\) of finite separated rank
satisfies \(B/L_i\) in a fixed finite set of scalars almost
everywhere, then \(B=0\) almost everywhere. Otherwise a nonzero
value occurs on a set of positive product measure. With positive
probability every entry of a grid of size one larger than the
rank belongs to that set, by conditioning on one list, then
the other, and applying Jensen twice. This contradicts the
determinant assertion.

### 8.3. Antisymmetrizing a posterior class

Every \(p_x^\pm\) is absolutely continuous with respect to \(m\)
by stationarity. Write the same letters for their densities.
For a class \(C\) of sites with \(d(x)\) equal modulo \(E\), let
\[
      B_{C,i}(s,z)=\sum_{x\in C}\pi_x g_i(x)
                                p_x^-(s)p_x^+(z),
      \tag{N10}
\]
where \(g_i(x)\) is the current hidden probability of letter \(i\).
This is a nonnegative integrable kernel, and \(B_{C,i}/L_i\)
is the conditional probability of \(X_0\in C\) in that central
letter. If the quotient factor in (N9) has zero rate, this
ratio is finite-valued by Section 8.1. Since \(L_i\) is symmetric,
the ratio of \(B_{C,i}-B_{C,i}^{\top}\) to \(L_i\) is also
finite-valued.

But the antisymmetric part has finite separated rank. Indeed
write \(p_x^+=p_x^-+d(x)\) in (N10). All the \(d(x)\) for
\(x\in C\) lie in one finite-dimensional linear space spanned
by \(E\) and one representative. Their density coordinates in
a basis of the actual span are uniformly bounded by equivalence
of norms, since the signed measures have variation at most two.
Hence the terms \(p_x^-\otimes p_x^-\) cancel on subtraction
and the remaining sum has rank at most twice the dimension of
that span. The coefficient sums converge in \(L^1\) by the
uniform coordinate bound. Section 8.2 gives
\(B_{C,i}=B_{C,i}^{\top}\).

Equality of the two marginals now gives
\(\sum_{x\in C}\pi_x g_i(x)d(x)=0\). Summing over \(i\) and
dividing by \(\pi(C)>0\) shows that the common coset is zero,
since its affine space is closed. This proves (N9).

For a coset of **forward** laws, the whole kernel (N10) has
finite rank by the same coordinate argument. A zero entropy
rate would force \(B_{C,i}=0\) for every letter, an impossibility
for a positive-mass class. Reverse the roles for backward laws.

### 8.4. Infinitely many entropy-bearing scalar directions

Let \(\mathcal D\) be the real span of the scalar coordinates
\(d_l(x)(w)\) over all lengths, and let \(\mathcal Z\subset
\mathcal D\) consist of those whose time series has zero entropy
rate relative to the output. Finite joins of zero-rate factors
have zero rate by subadditivity, so \(\mathcal Z\) is a linear
subspace. Under the strict selector surplus,
\[
                        \dim(\mathcal D/\mathcal Z)=\infty .
                        \tag{N11}
\]
Indeed take a countable algebraic basis of \(\mathcal Z\).
The joint site factor given by its values still has zero rate.
Any finite partition of those values is approximated in probability
by finite-coordinate partitions, and the conditional entropy
rate error is bounded by the ordinary one-tick conditional
entropy of the partition given its approximation. If the
codimension were finite, within each joint class all directional
measures would differ by elements of a fixed finite-dimensional
space. To see this, restrict a signed difference to the cylinder
coordinates. Its scalar values on the spanning family are
determined by its values on a fixed complementary basis of
\(\mathcal D\), since it vanishes on \(\mathcal Z\).
Cylinder values distinguish measures. Thus the span of all
within-class differences is finite dimensional. Apply (N9)
to this span, contradicting the unbounded directional ranks
proved in Section 1.

This floor-free assertion is qualitative. The uniform
exponential-in-length entropy bounds in Section 6 use either
unconditional entropy or the common floor.

## 9. Chaos forced in any compact model of the directional difference

These implications concern only a proposed representation of the
**difference** in (N1). The two forecasts can share any common
part, even one that has no finite-dimensional presentation.

### 9.1. A derivative lower bound

Suppose \(d_l(x)=F_l(\theta_x)\) with \(\theta_x\) in a fixed
\(p\)-dimensional cube, \(p\ge1\), and \(F_l\) smooth on that
cube. Parameter assignments can be arbitrary. Use the
\(\ell^1\) norm of the output vector and put
\[
        M_{r,l}=\max_{|\alpha|=r}\sup_\theta
                      \|\partial^\alpha F_l(\theta)\|_1 .
\]
In a model below the cut dimension, for every positive integer
\(r\),
\[
     \liminf_{l\to\infty}\frac{\log M_{r,l}}l
                         \ge \frac{a}{2p}\,r-C .
                         \tag{N12}
\]
Indeed divide the cube into subcubes of side at most
\(e^{-al/(2p)}\), using \(O(e^{al/2})\) centers. All their Taylor
polynomials through degree \(r-1\) have values in one linear
space of dimension \(O_r(e^{al/2})\). The uniform error is
at most \(C_{p,r}M_{r,l} e^{-arl/(2p)}\). By (N2) it cannot
be at most \(e^{-Cl}\) for any sufficiently large \(l\), as
that would cover all sites at every time. This proves (N12).
In particular a common complex neighborhood with holomorphic
extensions growing at most exponentially in \(l\) is excluded
by the Cauchy bounds. Smoothness without control on the growth
of derivatives is insufficient for this argument.

### 9.2. Entropy of a driving system

Let \(T\) be continuous on a compact metric space \(K\), and
suppose the scalar word coordinates of \(d_l(x)\) have the form
\[
       u(\theta_x)^\top
       A_{w_1}(\theta_x) A_{w_2}(T\theta_x)\cdots
       A_{w_l}(T^{l-1}\theta_x)\,v(T^l\theta_x),
       \tag{N13}
\]
where the matrices have fixed finite size and the entries are
continuous and bounded. Fixed finite sums can be combined by
direct sums. We can replace \(K\) by the closure of the forward
orbits of the supplied parameters.

**Consequence.** Below the cut dimension every such driving
system has positive topological entropy. In particular a
zero-entropy driver, even with arbitrary spatial assignment of
its states, cannot explain the time-asymmetric part of the
hidden forecasts. This assertion concerns the parameter
dynamics in (N13). The observed process remains reversible.

To prove it, fix a small \(\delta>0\). On a Bowen ball for
times \(0,\ldots,l\) with sufficiently small fixed radius,
all local table entries differ from those of its center by
at most \(\delta\). Expand each coordinate of (N13) in the
differences, keeping total degree at most \(\alpha l\).
The discarded \(\ell^1\) error is at most \(C_6^l\delta^{\alpha l}\)
with a fixed \(C_6\), by expanding over the internal matrix
indices, the choice of differing factors and all output words.
There are \(O(l)\) different scalar variables, so the retained
vectors in one ball belong to a linear span of dimension at
most \(\exp[O(\alpha\log(1/\alpha))l+o(l)]\). Choose
\(\alpha\) so this rate is below \(a/4\), then \(\delta\)
so the error is below \(e^{-Cl}\). Fewer than \(e^{al/2}\)
balls would contradict (N2) for all large \(l\). This proves
positive entropy at one fixed observational resolution.

If \(T\) is Lipschitz with constant \(\Lambda>1\) in a compatible
metric, this already gives positive Hausdorff dimension for
the parameter space. For completeness, if its \(s\)-dimensional
Hausdorff measure were zero with \(s\log\Lambda<a/2\), choose
\(s\log\Lambda<b<a/2\). A finite open cover by sets of
small diameters \(r_i>0\) with arbitrarily small
\(\sum r_i^s\) exists by compactness after open enlargement.
Each such set specifies an orbit segment to the required
resolution \(\epsilon\) of length
\(l_i=\lfloor\log(\epsilon/(2r_i))/\log\Lambda\rfloor\).
Take all \(l_i\ge1\) and \(\sum_i e^{-b l_i}<1\).
Concatenate these segments by covering successive shifted
points until the total length first reaches \(l+1\).
Each resulting list specifies a Bowen ball, and their number
is at most
\[
       e^{b(l+1+\max_i l_i)}
             \sum_{k\ge0}\left(\sum_i e^{-b l_i}\right)^k ,
\]
contradicting the lower bound. Thus
\(\dim_H K\ge a/(2\log\Lambda)\). A nonexpanding compatible
metric cannot occur by the fixed-resolution entropy bound.
No intrinsic numerical dimension independent of the metric is
claimed.
