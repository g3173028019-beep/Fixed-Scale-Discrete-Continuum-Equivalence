# The marked critical limit and finite-resolution comparison

I find no gap in [the critical reading proof](critical-reading.md),
including its passage to the joint limiting sceneries and its
extension to \(o(N)\) readings. This is an internal mathematical
audit relative to the cosine estimates and the prior lemmas cited
there. I checked the fit of the record tests, the two-grid transfer,
and the order of all the rare-event parameters. Below are details of
that check and an additional diagonal consequence. No Brownian
exact Hausdorff measure formula is needed for this route.

## 1. Order of limits and matching costs

Write \(Q=K\sqrt N\), \(m=\lfloor0.6N\rfloor\) and use the
two histories lifted from the same scalar. The coupling is fixed
before \(N,K\) are chosen, and the unconditioned marginal domination
is by a **fixed** multiple of the original sign law. In particular:

* Early-test factorization in (C2) may use the first marginal even
  if its likelihood depends on the whole history. Approximate that
  fixed bounded likelihood in \(L^1\) by a cylinder function, then
  keep the approximation fixed in the mixing step. A bound of this
  type for an arbitrary *sequence* of tilted marginals would require
  justification. In §6 of the reading proof both marginals are
  exactly the original law, and the lower probability in the
  contradiction argument there is assumed on a subsequence.
* At each fixed sufficiently large \(K\), (C2) gives a positive
  liminf for \(\mathbb P(E_K)\). The additional height restriction
  (C3) costs a vanishing relative fraction as \(K\to\infty\) after
  \(N\to\infty\). Thus a bound \(o_N(1)\) at fixed \(K\) survives.
  For an estimate of size \(e_J Q\) with \(J\) fixed, merely
  dividing its expectation by the event probability would not
  suffice. The predictable occupancy bound and the split of
  variable lags in [Q45–Q55](review-one-reading.md) avoid this loss.

* The ladder spacing in (C11) is fixed first. At that spacing
  one bounds the endpoint losses and then chooses the grouping
  length \(r\) large relative to the fixed endpoint cost. The
  bounded waiting time is selected after \(r\). In particular
  the eventual drawdown tolerance \(H\) can be large but is
  independent of \(K\). [CT11](critical-tangents.md) applies to
  the deterministic window containing every selected interval,
  so the subsequent choice of residue class using future information
  is allowed. The cost normalized by \(Q\) is \(O((rA_0)^{-1/2})\).
* The partner mass constant and the terminal-width constant can
  be kept separate in (C12). The latter is at most \(1/c_-\)
  from the crossing rule itself. It fixes the trial enlargement
  constant \(C'\) in (Q41) through bounded distortion on a common
  suffix. For \(r=C'W_{n-l}\), if \(r\ge W'_{n'}\), use (C12)
  directly. If \(r<W'_{n'}\), use (C12) at \(W'_{n'}\) and
  \(W'_{n'}\le W_n/c_-\le W_{n-l}/c_-\). Both give (Q41) with
  a fixed multiplicative constant and no exponential loss.
  There is no circular dependence on how large the partner mass
  constant is.
* The conditional empirical bound (C6) yields the all-radius
  estimate in (C12) by increasing the radius to the next larger
  symbolic width, losing at most \(1/c_-\). At radii larger than
  \(W'_m\) use \(\sigma'_{m}(\mathbb R)=P'_m\) and
  \(R'_m\le R'_{n'}+H\). First choose the cutoff for (C6) so that
  the selected finite measure has total mass bounded below by a
  fixed \(c_0>0\). This choice fixes the partner mass constant.

Fix the desired positive fraction \(h_0\) of distinct matched
times small enough in terms of \(c_0\) and the maximal weight
of one time. Choose the adjustable short-list constant \(A_0\)
in (Q48) so that \(cA_0^2>1/(2v^2(b-a))\), with \(c\)
the Gaussian-tail constant there. Now take a **fixed** sufficiently
large suffix length \(L\) in (Q48) depending on these constants
and \(h_0\), independently of \(K\). Since \(T_N\le2C_1 Q\)
on (C3), that estimate bounds the desired conditional probability
by
\[
    \frac{C e^{-c A_0^2K^2}+o_N(1)}
         {c'\Pr\{v\sqrt{b-a}\,G>K+C''\}+o_N(1)} .
\]
Taking \(N\) large first then \(K\) large gives zero. The
independence of \(L\) from \(K\) is critical to the final clopen
test. The later approximation of sceneries by retaining \(J\)
ancestors may take \(J\) arbitrarily large and does not change
this fixed \(L\).

## 2. Marginal domination and selection

For one side, write \(n(j,t)\) for the first width crossing of
the physical scale \(r_j=2^{-j}e^{-t}\). At fixed \(n\), the
possible \(j\log2+t\) occupy an interval of length at most
\(\log(1/c_-)\). Thus a single index has total unnormalized
weight bounded by a constant \(C_*\), because \(b_j\le\log2\)
and \(dt/\log2\) has mass one. This gives (Q50) by dominating
the selected empirical average by the eligible one. More precisely,
for nonnegative tests one may drop the selection except the
eligibility of that index and retain the fixed conditioning
\(E_K\cap\text{(C3)}\). The pullback to \(d\log R\), where
\(R=W_n/r_j\), has Jacobian one at each fixed \(j,n\).
The ranges for different \(j\)'s at fixed \(n\) have disjoint
interiors. This yields domination also with the scale variable.

At finite \(n\), \(R\le1\) and \(R\) exceeds the last child
width ratio. That ratio converges uniformly to the stationary
one under the attached past because the most recent \(n-1\)
symbols agree. Under the limiting domination by
\(\Lambda(dp)\nu(dz)d\log R\) the endpoint equalities are null.
Hence the strict crossing condition of [TS1](review-tangents.md)
holds with the preceding ancestor width, not the next forward width.

For a fixed \(\rho<1/6\), (Q51) used on the separate marginals
gives the growth hypothesis (Q35). The summability calculation
uses \(j^{-3/2}(1+j^\rho)^3\). Both marginals can be enclosed
in a single finite dominating product measure by adding the
two past measures of (Q50). Under any finite integer shift this
product is still bounded by a product of this type, with constants
depending on the shift. For negative shifts the moved signs of
the old past become an initial future word. There are finitely many
possibilities, each dominated relative to the Gibbs future by the
reciprocal minimum word mass and a Gibbs factor. Positive shifts
only append finitely many such signs to the past. Taking a sum
with sufficiently fast decreasing positive coefficients preserves
one common polynomial exponent for the cylinder bounds. This
justifies using the **same** almost-sure uniqueness set at every
ancestor of both triples. Independence between the two lifted
histories is never needed.

## 3. Convergence of the complete measured tangent

Let \(S_N\) denote the selected finite measure, suppressing \(K\).
At one selected triple let \(\beta_N\) be the image of the
subprobability on the sampled \(m\)-cylinder under
\(y\mapsto(y-Y)/r_j\), divided by \(P_n\). Write
\(\beta_{N,J}\) for the contribution from the sampled prefix of
length \(n-J\). This entire prefix is retained once \(J\) is fixed
and \(N\) large because \(n\ge0.72N\). Its total mass factor
is \(P_{n-J}/P_n\) and the affine width factor is
\[
             \frac{W_{n-J}}{r_j}
                     = R\,\frac{W_{n-J}}{W_n}.
\]

By uniform forgetting of the initial chart and conditional law,
these converge, as functions of the moving triple up to uniformly
vanishing error, to the corresponding factors \(1/P_J\) and
\(R/W_J\) in the **backward** convention (TS2). Scaling the
probability of the restricted input by its own mass before taking
the tangent would change this comparison. Here the unnormalized
subprobability is used throughout. The remaining factors are the
normalized continuation law and the centered chart values.
Uniform convergence on every fixed ancestor holds by the same
forgetting estimates. Thus integration against any fixed continuous
compactly supported test differs by \(o_N(1)\) from evaluating the
continuous functional of the triple furnished by \(\tau_J\).

For any \(D>0\), all omitted points scaling into \([-D,D]\) are
counted by the splitting terms in (Q54) at \(l=0\) with multiplier
\(M\ge D/c_-\), because \(r_j=W_n/R\). The divisor \(P_n\)
cancels \(W_ne^{R_n}\) there. Hence for each \(\varepsilon>0\)
\[
 \lim_{J\to\infty}\limsup_{K\to\infty}\limsup_{N\to\infty}
 S_N\big\{(\beta_N-\beta_{N,J})([-D,D])>\varepsilon\big\}=0 .
\]
Indeed the deterministic bound outside the removed indices is
\(\sum_{l>J} e^{-l^\rho/2}\); the removed empirical weight is
at most \(C_* e_J+o_N(1)\) by (C5). A change of one unit in the
cutoff does not matter. In the variable-lag proof, lags with
\(i-b_j<m\) have \(j\ge cN\), and even at the largest central
depth \(0.93N\), \(b_j=\lceil1.5j\rceil\le i\) for large \(N\).
The other lag sums have the two-stage bound needed to keep \(e_J\)
independent of \(K\). No uniform integrability of the large omitted
masses on removed indices is needed for convergence in distribution.

To make the diagonal passage explicit, take compact triple pairs,
then append the countable array of bounded two-grid variation
tests. Extract finite weak limits along \(N\) and then \(K\),
or choose a diagonal sequence preserving the fixed-lag estimates
for successively longer finite lists of tests. The resulting
measures have positive limiting total mass. One may normalize
by that mass along the sequence. In the metric for vague convergence
formed by a countable determining family including compact upper
cutoffs, apply the preceding tail inequality to the first finitely
many tests and bound the rest by their summable metric weights.
Every fixed-\(J\) approximant converges jointly with the triples.
In the limiting law the \(\tau_J\)'s increase to the locally finite
\(\tau\) by (Q35) and Theorem E′. The usual triangle inequality
for bounded Lipschitz tests gives the joint convergence of both
complete sceneries. This argument separates the unbounded ancestor
cutoff from the fixed response scale \(L\) of §1.

## 4. Agreement of the two limiting measures

For a fixed ancestor grid offset \(B\) and finite refinement \(l\),
let \(T_{j,B,l}\) denote the larger of the two conditional
total variations in [CT7](critical-tangents.md). The finite
sum version there and (C8) give
\[
 \frac1Q\sum_{j\in I}T_{j,B,l}^2\ \longrightarrow\ 0
\]
in probability under the iterated conditional limits. Indeed
the endpoint errors at the \(O(B+l)\) grid levels can be dropped
using \(T_{j,B,l}\le1\). A translation by \(1/3\) changes the
two terminal log likelihoods by \(o_{\Pr}(\sqrt N)\) by the
neighboring-mass ratio test on the two grids. The relevant KL
martingales are first bounded under the original probability and
then transferred under domination at fixed \(K\). This use of
[CT2–CT7](critical-tangents.md) does not condition the martingales
on the selected event in their construction.

The selected integral of \(T_{j,B,l}^2\) is bounded above by
the conditional expectation of the minimum of two and a constant
times the displayed normalized sum. This tends to zero. Thus
each of the countably many fixed TV tests vanishes almost surely
in the joint limit.

Here is a deterministic way to use that joint limit. At any point
of its support where the two limiting measures are the prescribed
sceneries and the TV tests vanish, choose realizing sequences of
triples, measures and test values converging to the point. This is
possible from weak convergence on open balls; the realizing objects
can be taken in every full-measure set for their own experiment.
For a test \(f\) supported in \([-D,D]\), \(D\ge2\), choose
\(B\) such that \(2^B/6>D+2\). The two boundary lattices are
separated modulo the parent mesh by a third of that mesh.
Pick the one whose parent places the sampled scalar at distance
at least \(2^{B-j}/6\) from the boundary. Its rescaled interval
contains \([-D-1,D+1]\) on both sides, also when the centers
differ by \(o(r_j)\). The rescaled parent masses divided by the
respective \(P_n,P'_{n'}\) are bounded below by one since the
whole sampled cylinders fit there. Upper bounds follow by
continuous majorization on the fixed enlarged compact window
and vague convergence.

Approximate \(f\) by one number on each common subcell at level
\(j+l\). The errors are controlled by its modulus of continuity
at \(2^{1-l}+o(1)\) on the two paths. Now subtract the conditional
means, using at most \(2\|f\|_\infty T_{j,B,l}\) for the step
functions. Pass first along the realizing sequence and then let
\(l\to\infty\). For a fixed continuous reference \(f_0\ge0\)
equal to one on \([-1,1]\) and supported in \([-2,2]\), the same
comparison applies with the **same parent cells**. Its conditional
means are bounded below by a positive constant by the two parent
mass bounds. Thus the ratios tend to the same value, yielding
\[
                      \frac{\tau(f)}{\tau(f_0)}
                       =\frac{\tau'(f)}{\tau'(f_0)} .
\]

This gives proportionality of the entire Radon measures. In
particular no convergence of masses of cells with moving boundaries
is being used.

## 5. From marks to the contradiction

The mark test (Q25) and its extension E′ apply since the selected
limiting laws have the growth and domination in §2. The endpoint
mass constants are computed with the original stationary **conditional
continuations** in (TS2), even though the distribution of the triples
is tilted. The eventual-endpoint action and strict one-switch
ranking in [O8–O14](one-reading.md) are therefore unchanged.
For local finiteness of the required ancestor list one only uses
that the additional sibling masses on a fixed enlarged compact
window tend to zero, which follows from (Q35). Within that finite
ancestor range the bounded-switch compactness argument applies as
on the strict side.

Proportional measures have identical marks and charge ratios.
Three consecutive minus marks in the single-switch family approaching
a plus mark, together with the mark, determine the same two normalized
restriction charts and affine placements by the four-reading
cross-ratio. Cancellation of the shorter terminal word identifies
the two selected finite ancestors up to a finite restriction.
Their centered readings agree, so the simultaneous uniqueness
set in §2 identifies their full sample orbits at that offset.
Since both present triples are strict crossings on this common
orbit, strict width decrease forces the offsets to agree. Thus
the limiting triples, including their whole reversed pasts,
coincide.

For the **fixed** \(L\) chosen in §1, disagreement on that many
prior signs is a clopen test. Its mass in the selected finite
measure goes to zero. To see why a contradiction follows even
though this is a measure on pairs of times, denote by \(Z\in[0,2]\)
the total selected matching weight for a coupled sample, including
its averaging in auxiliary phase. Its conditional expectation is at
least \(c_0/2\) eventually on the limit sequence. Consequently
\(\Pr(Z\ge c_0/4\mid E_K)\ge c_0/8\).
Since one first-path index can provide at most \(C_*/Q\) weight,
this requires at least \(c_0 Q/(4C_*)\) distinct indices.

The initial discrepancy of the two lifted paths is bounded.
Hence at the selected central depths their terminal words are
distinct, and the agreement in the clopen test is genuinely a
matched suffix. Choosing \(h_0\le c_0/(4C_*)\) in §1 gives the
contradiction to (Q48).

## 6. Finite precision

I also checked [critical-reading §6](critical-reading.md).
There are two different limit procedures.

1. In (C14) the lower bound on the probability of the selected
   event comes from the hypothetical failure of (C14) itself,
   rather than a conditional central limit theorem for changing
   marginals. Along the resulting sequence one takes \(M\) large
   at fixed \(K\), then sends \(K\) to infinity. The independent
   translation of the two testing grids makes their cells coincide
   across the two paths with failure bounded by
   \(O(M 2^{j_b+O(1)}e^{-D M})\) for each finite list of tests.
   This is valid conditionally since the event being tested was
   defined before choosing that translation. The finite-resolution
   identity of the parent cells and the \(o(r_j)\) displacement
   of centers are exactly what §4 used. Hull and list tests in
   [Q41–Q48](review-one-reading.md) allow the same small error
   by a fixed enlargement since relevant widths are at least
   \(0.49^M\). In (DL5) the excluded discrepancy is bounded below
   by a constant times \(\epsilon^2(0.49\,\theta_0)^M\) for a
   fixed \(\theta_0>0\). A single sufficiently large \(D\)
   works for all the needed tests. The width lower bound concerns
   the true relevant candidates, whose terminal depths are central.
   Any auxiliary candidate in a comparable-width list inherits
   the same lower bound up to a fixed factor.

2. For (C13), at each tolerance \(\eta>0\) take \(C\) large,
   then \(K\) large so the comparison error in (C14) is at most
   \(\eta p_K\) in limsup. These constants are fixed before
   choosing the number \(H\) of test horizons. In particular
   \(p_K>0\) is fixed. For each fixed \(H\) the first marginal
   is the original law, so its functional central limit theorem
   gives independent Gaussian increments on the \(H\) disjoint
   limiting time intervals. No independence from the disagreement
   event \(A\) is asserted. If \(U=\sum_{i=1}^H1_{B_{M_i}}\),
   then
   \[
      \Pr(A)\,\mathbb E U
        \le \mathbb E[1_AU]+\sqrt{\operatorname{Var}(U)}
        \le 2H\eta p_K+\sqrt{Hp_K(1-p_K)}+o(1).
   \]
   The large-\(N\) limit precedes \(H\to\infty\). Since each
   \(M_i>2k_N\) eventually at fixed \(H\), this proves the
   posterior concentration for every sublinear \(k_N\).

The last entropy assertion of §6.2 needs a comparison for nonnested
grids. If \(C,F\) are the coarse and fine cells, each fine cell
meeting at most two coarse cells, let \(p_C(w),p_F(w)\) denote their
respective posteriors of a fixed finite label. At sampled \(w\),
\[
 \begin{split}
  \mathbb E\frac{p_C(w)}{p_F(w)}
    &=\sum_{c,f,w}\Pr(c,f,w)\,\frac{p_c(w)}{p_f(w)}\\
    &\le\sum_f\Pr(f)\sum_{c:\,c\cap f\ne\varnothing}
                                      \sum_w p_c(w)\le 2 .
 \end{split}
\]
Omit zero denominators and null cells. Thus any positive increase
of sampled log loss has an exponential tail bound. No nesting or
independence between the two cells is required.

## 7. A simultaneous sublinear consequence

Here is a small strengthening of the final assertion of §6.2.
For any deterministic grid translation and \(r_N=e^{-\chi N}\),
let
\[
       H_{N,k}=-\log\Pr\{Z_k\text{ equals its sampled value}
                                     \mid \text{cell at }r_N\}.
\]
For every \(m_N=o(N)\), \(m_N\ge1\), each finite \(p\ge1\) and
\(0\le\gamma<1/2\),
\[
   \left\|\max_{1\le k\le m_N}
          \frac{H_{N,k}}{k^\gamma m_N^{1/2-\gamma}}
                         \right\|_{L^p}\longrightarrow0.          \tag{RC1}
\]
In particular the posterior log-loss fluctuations disappear in
every positive finite moment relative to the square-root scale
at a single growing sublinear depth.

**Proof.** The coarse-grid short-list proof of
[review-one-reading §11.1](review-one-reading.md) gives for every
fixed \(p<\infty\) the uniform bound
\(\|H_{N,k}\|_{L^p}\le C_p\sqrt k\) whenever
\(k\le cN\) with fixed sufficiently small \(c>0\).
Indeed at the coarser mesh of that proof, on each depth range
\([j,l)\) with \(j\le l\le2j\), its log-loss upper bound holds
outside probability \(O_A(l^{-A})\) for arbitrary fixed \(A\),
at cost \(C_A\log l\) in the bound. The width failures are
exponential, and the other failures come from Markov or cell
counting with adjustable polynomial thresholds. The running
maximum difference there has \(L^p\) norm \(O_p(\sqrt l)\)
by the bounded martingale approximation and the exponential
maximal inequality. The actual sampled log loss \(X\) for that
segment always satisfies
\(\Pr(X>t)\le 2^{l-j}e^{-t}\) by counting.

Thus its exceptional part has norm at most
\(C_p l\,O_A(l^{-A/(2p)})\), by taking the \(2p\)-moment before
restriction. Choose \(A>p\), sum over doubled ranges by Minkowski
and charge the initial \(O(k^{1/3})\) signs directly by counting.
The preceding nonnested-grid comparison transfers the bound to
the actual cell whenever its mesh is finer.

By (C13) the sampled \(H_{N,k}\) tends to zero in probability
for every positive \(k=o(N)\). Applying the preceding bound at
order \(2p\) shows \(\|H_{N,k}/\sqrt k\|_{L^p}\to0\)
along every such sequence, including bounded \(k\).
For the simultaneous statement put \(m=m_N\) and split
\(1\le k\le m\) into \(m2^{-j-1}<k\le m2^{-j}\).
The sampled log losses are nondecreasing with prefix length at
the same observation. Hence the \(L^p\) norm of the contribution
of one band is bounded by
\[
    2^\gamma\, 2^{-j(1/2-\gamma)}
             \left\| H_{N,\lfloor m2^{-j}\rfloor}/
                        \sqrt{\lfloor m2^{-j}\rfloor}
             \right\|_{L^p},
\]
interpreted as zero for an empty band. Each fixed term tends to
zero, and the geometric majorant is summable by the strict
inequality \(\gamma<1/2\). This proves (RC1).
The result controls growing sublinear depths. It does not
establish a limiting success curve at positive fixed fractions.
