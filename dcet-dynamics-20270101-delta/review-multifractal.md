# The frozen law, every extremal code, and negative posterior orders

**Main result (§§5–7).** An invariant law \(\rho\) occurs as the
empirical law of a code in a typical fixed fiber exactly when
\(B(\rho)=h_\rho+\int\phi\,d\rho\ge0\). This holds simultaneously
for all invariant laws, including nonergodic ones. The proof also
constructs every feasible compact connected empirical limit set.
For the actual posterior in the strict entropy-excess regime, every
strictly positive continuous cost \(\Lambda\) has the power exponent
\[
       \min_{B(\rho)\ge0}
       \frac{-r\int(\psi-\phi)\,d\rho-B(\rho)}
            {\int\Lambda\,d\rho}
\]
for all nonnegative orders and a common open interval to the left of
zero. For every positive Hölder cost, freezing is exactly the point
at which that constraint starts binding. Section 6 gives the dimensions
of sets with prescribed lower and upper posterior dimensions.

Work in the sufficiently weak strict regime \(h_\nu>\chi_\nu\)
of [multifractal](multifractal.md). Fix a prescribed chart \(q\).
Use \(U=\psi-\phi\), the pressure equation (M1), posterior \(\pi_y\),
and one of the principal costs \(\Lambda=1,-\phi,-\psi,-\xi\).
All assertions below hold for length-almost every \(y\in K_q\),
hence also for almost every sampled forecast. This exceptional set
may depend on the initial chart.

The transition at \(r_f\) determines a specific invariant law
\(\mu_f=\mu_{r_f}\). **A history on a typical fiber has the minimum
posterior local dimension if and only if it is generic for \(\mu_f\).**
Even an extremizing subsequence forces precisely this empirical law.
At every power \(r\ge r_f\), normalizing the \(r\)-th powers of the
posterior cylinder probabilities selects that same empirical law.
Its own projected measure is singular.

## 1. Check of the tilted negative moments and the transition

I find (M1)–(M18) supported by their proofs relative to the earlier
Fourier, pressure and geometric estimates. The following are the
points needing particular care.

* In (M5) it is the spatial \(L^1\) error for \(f_p\) that is used.
  The law testing that error is different. Its \(L^p\) bound with
  \(p>1\) converts the exceptional length estimate to an exponentially
  small probability. Replacing finite prefixes of both arguments
  costs at most \(C0.52^m b^{-2}\) after smoothing.
* The nested finite tests (M6) have length \(2(m+1)\) and a bound
  uniform given the signs before their center, by Gibbs domination.
  For a disjoint family, earlier complete tests are measurable before
  the next center. Thus multiplying conditional bounds is legitimate.
  No independence of the infinite density tests is needed.

  The \(4M\) spacing supplies \(c n/M\) passing centers, each charging
  at least \(2M\) nearby sites. Their covered fraction and the
  exponential rate per disjoint charged site have positive lower
  bounds independent of sufficiently large \(M\). This is essential
  to absorb the \(O(n\log M/M)\) endpoint-counting cost.
* At (M7) all exceptional output sets can be discarded for countably
  many words. At a tested tilted input this uses absolute continuity
  of the tilted projection. For the larger family, the \(L^1\)
  compactness and common-support equivalence in §5 do give a uniform
  positive lower bound on the integral of the smaller density.
  Uniformity over a compact interval **strictly** short of \(r_f\)
  suffices. The proof does not give uniform tilted constants as
  \(r\uparrow r_f\).
* Real nonnegativity and the complex envelope have different uses
  in (M13). Summing over a real mesh of size \(O(1/h)\) costs
  \(O(h^{-j-1}e^{-cn})\) for the finite differences. The error
  supremum is \(O_j(h B_w)\) by Cauchy bounds on a larger disk.
  Balancing gives \(h=\exp(-cn/(j+2))\). Counts over all possible
  orders of real zeros remain countable. Removability follows from
  bounded real ratios at a zero of finite order.
* At the transition, \(\tau'(1)>0\) and strict concavity until
  the first root force \(\alpha_*=\tau'(r_f)>0\). Then
  \(P_{\rm top}(\phi+r_f U)<0\) because \(\tau(r_f)>0\).
  Hence one may use a **strictly larger** \(L^{p_*}\) exponent
  for the original density in (M14). The power sum upper bound
  beyond the root is the finite-dimensional norm comparison for
  the unnormalized posterior vector, with no cardinality cost.

* In (M18), the residual law conditioned on a fixed word has
  a density with respect to the unconditioned base law bounded in
  both directions. On disintegration the ratio is divided by its
  conditional mean, preserving both bounds up to constants. In the
  endpoint construction the lengths \(n_i\) can be taken as individual
  segment lengths, each at least twice its predecessor. Thus the
  \(O(1)\) costs per join and the \(O(\sqrt{n_i})\) uncontrolled
  initial part of the next segment disappear after division by
  accumulated length. The positive conditional fraction in the
  readiness test suffices because continuation has conditional
  probability one at the selected reading.

## 2. Inverse moments in length and a converse for empirical limits

Write \(f_p=d(T_p)_*\nu/dy\) for the original projected density,
and take nonnegative Borel versions. There are constants
\(d>0,\ P>r_f\) with
\[
       \sup_p\int_{K_p}\big(f_p^{-d}+f_p^P\big)\,dy<\infty .
                                                               \tag{F1}
\]
Here \(p\) ranges over all finite and infinite charts. The positive
moment is (FC9) and the strict margin above. For the negative moment
let \(\sigma_p=(T_p)_*\mu_S\) with \(P_{\rm top}(S\phi)=0\).
Then \(S>1\) and \(\sigma_p\) has uniformly bounded fractional Sobolev
and \(L^2\) norms by [FC1](fixed-chart.md), with equivalence to length
on the support. The same compactness argument as in [multifractal §5](multifractal.md)
gives a uniform positive integral of the minimum of \(f_p\) and
the density of \(\sigma_p\). Apply (M4) with testing input
\(\mu_S\). Thus \(\sigma_p\{f_p\le t\}\le Ct^{c}\) for some \(c>0\).
The power comparison [I8](interior.md) gives
\[
        |\{x\in K_p:f_p(x)\le t\}|
                   \le C t^{c\kappa/(\kappa+S-1)} .
\]

Integration proves (F1) for every strictly smaller \(d>0\).
In particular testing by an unrelated density in a bounded
\(L^p\) family gives a negative moment of \(f_p\) by Hölder, provided
the testing law is supported on the corresponding \(K_p\).

For a stationary law \(\rho\) (not necessarily ergodic) put
\[
 B(\rho)=h_\rho+\int\phi\,d\rho,\quad
 \lambda(\rho)=\int\Lambda\,d\rho,\quad u(\rho)=\int U\,d\rho .
\]
Write \({\cal E}_n(z)=n^{-1}\sum_{j<n}\delta_{\sigma^j z}\)
for the empirical law. Here is a simultaneous bound which does not
require the sequence of words to be nested.

**Theorem.** At almost every fixed \(y\), take any \(n_i\to\infty\)
and words \(w_i\) of length \(n_i\) whose images contain \(y\).
Suppose for arbitrary continuations \(z_i\in[w_i]\),
\({\cal E}_{n_i}(z_i)\to\rho\). Then \(\rho\) is invariant,
\(B(\rho)\ge0\), the posterior masses are positive, and every
limit \(L\) of \(-n_i^{-1}\log\pi_y[w_i]\) satisfies
\[
        -u(\rho)-\frac{B(\rho)}P
               \le L\le -u(\rho)+\frac{B(\rho)}d .               \tag{F2}
\]
The boundedness also holds before passing to the limit.

**Proof.** For a continuous potential \(V\), let \(I_V(\rho)=
\int V\,d\rho-P_{\rm top}(V)\). By the variational formula,
\[
             \sup_V I_V(\rho)=-h_\rho .
\]
For a direct verification use strictly positive transition
probabilities of finite memory. Give a next digit \(i\) after
a block \(v\) of length \(k\) probability
\((\rho[vi]+\eta)/(\rho[v]+2\eta)\). The log transition potential
has pressure zero by the stochastic matrix or by summing path
probabilities from each of the finitely many starting blocks.

Letting \(\eta\downarrow0\) gives minus the conditional block
entropy, then \(k\to\infty\) gives \(-h_\rho\). A countable dense
family of locally constant potentials suffices by continuity of
pressure in the uniform norm.

Use \(q_w=\bar w q,\ y_w=(y-c_w)/W_w\) as in (M11), and
\(L_w(y)=\log f_{q_w}(y_w)\) on \(y\in T_q[w]\). These values
are finite for almost every \(y\) simultaneously in \(w\), by
(F1) and countability. Formula (M11) therefore also gives positivity
of every cylinder whose image contains this \(y\). For each test
\(V\) in the countable family and \(s\in\{-d,0,P\}\) one has
\[
 \int \sum_{\substack{|w|=n\\ y\in T_q[w]}}
   \exp\{S_n(V-\phi)(wo)-nP_{\rm top}(V)+s L_w(y)\}\,dy\le C_V .
                                                               \tag{F3}
\]
Indeed the integral in each residual coordinate contributes \(O(W_w)\)
by (F1). This cancels the factor \(\exp(-S_n\phi)\) up to bounded
distortion. The remaining partition sum is bounded by Gibbs comparison.
Markov and Borel–Cantelli thus give, simultaneously over all words
through \(y\), log summands at most \(o(n)\) in the one-sided sense.
Changing continuations costs \(O_V(1)\). The empirical limit is
invariant by telescoping continuous tests. For \(s=0\), optimize
over \(V\) to obtain \(B(\rho)\ge0\). For the two other \(s\),
\[
    -B(\rho)/d\le\liminf L_{w_i}(y)/n_i
          \le\limsup L_{w_i}(y)/n_i\le B(\rho)/P .
\]
The bound with \(V=0\) already excludes infinite limits.
Use (M11) to conclude (F2).


## 3. The exact minimizers and the law after freezing

Define the nonnegative pressure gap
\[
 {\cal R}_f(\rho)=
       -B(\rho)-r_f u(\rho)-\tau(r_f)\lambda(\rho).
\]
It vanishes exactly at \(\mu_f\) by uniqueness of the equilibrium
state of the Hölder potential in (M1). Combining (F2) with
\(\tau(r_f)=r_f\alpha_*\) gives the stronger lower estimate
\[
 \boxed{\,L-\alpha_*\lambda(\rho)
    \ \ge\ (1/r_f-1/P) B(\rho)+{\cal R}_f(\rho)/r_f\,}.          \tag{F4}
\]
Both terms on the right are nonnegative, and the first coefficient
is strictly positive. Conversely at \(\rho=\mu_f\) one has
\(B(\rho)=0\), so the two bounds of (F2) coincide. Thus among
**all** realized sequences of cylinders at a typical reading,
\[
  \frac{-\log\pi_y[w_i]}{-\log d_{w_i}}\longrightarrow\alpha_*
   \quad\Longleftrightarrow\quad
                   {\cal E}_{|w_i|}(z_i)\longrightarrow\mu_f .    \tag{F5}
\]
Here lengths tend to infinity. To see this without assuming existence
of either limit, extract converging subsequences of empirical laws
and per-symbol losses using compactness and (F3), and use bounded
distortion of the cost. In particular:

* The exact local dimension at \(z\in T_q^{-1}(y)\) equals \(\alpha_*\)
  precisely when \(z\) is generic for \(\mu_f\).
* The lower local dimension equals \(\alpha_*\) precisely when
  \(\mu_f\) belongs to the set of empirical limit laws of \(z\).

This also proves that the endpoint construction of (M17a)–(M18)
automatically gives all empirical frequencies, even though only a
few averages were imposed. For the stationary rank the generic
endpoint points have the same local dimension in ordinary distance
by the sublinear-run argument in [multifractal §7](multifractal.md).

In fact (F5) gives the pointwise endpoint converse in that metric
too. If a rank ball of radius \(t\) has mass \(t^{\alpha_*+o(1)}\)
along a sequence, one of the boundedly many intersecting stopped
rank cylinders has that mass exponent by (M16). Its code words
have empirical limits \(\mu_f\). They cannot end in any constant
run occupying a fixed positive fraction of their length: otherwise
a subsequential limit would contain a positive multiple of a constant
orbit law, contrary to ergodicity and full support of \(\mu_f\).
More generally they cannot contain such a run anywhere, by the same
argument. A code for the center agrees with the heavy word up to
a sublinear number of final signs. Indeed split at the first discrepancy
and look from the heavy child toward the separating rank edge.
If the first sign departing from the edge occurred more than a fixed
number of levels before stopping, an intervening sibling of rank
length much larger than \(t\) would separate that heavy cylinder from
the center. This uses the child ratios bounded above away from one
and below away from zero. Hence a discrepancy a positive fraction
before the end requires a macroscopic constant run. The center and
heavy word therefore have the same empirical limit along these scales.
Conversely a subsequence of center words approaching \(\mu_f\) gives
the lower local exponent by (F5) and the ball containing each rank
cylinder. For a full limit, take the rank cylinder scales of the
center as the testing radii. The same comparison recovers convergence
of the entire empirical sequence. Rank endpoints have only eventually
constant addresses and cannot be such extremizers.

**Power-weighted laws.** At a stopping scale \(t\), choose a word
with probabilities proportional to \(\pi_y[w]^r\) over positive
cylinders. The empirical law of that word concentrates exponentially
in \(|\log t|\) at
\[
               \mu_r\quad(0\le r<r_f),\qquad
               \mu_f\quad(r\ge r_f).                            \tag{F6}
\]
This is an assertion about empirical laws, not equality of the
limiting distributions of initial digits.

To prove it, take a finite cylinder-frequency test with positive
tolerance at any rational \(r\in[0,r_f)\) or at \(r_f\) itself.
Restrict (M14) to words failing the test for \(\mu_r\). The Gibbs
deviation estimate for the potential in (M1) gives an extra factor
\(O(t^c)\), since all stopping lengths are between positive multiples
of \(|\log t|\). At zero use hull lengths as in §5 there.
This bound holds uniformly on a compact neighborhood of each order
within \([0,r_f]\) at fixed tolerance by the pressure gap and the
strict \(L^P\) margin. For intermediate \(t\) between two dyadic
scales, use the union of all possible words in the slightly enlarged
cost range in the same integral, summing at most \(O(|\log t|)\)
lengths. Markov and Borel–Cantelli give an exponential saving for
the restricted sums at almost every \(y\). Formula (M15) normalizes
them. The basic bound (F3) at \(V=0\) gives
\(-\log\pi_y[w]\le C_y|\log t|\) on all relevant positive words.
Thus nearby powers change the log sums by at most
\(C_y|r-r'|\,|\log t|\), so rational orders and a halved tolerance
suffice for every real order below \(r_f\). For \(r>r_f\) raise the
restricted sum at \(r_f\) to power \(r/r_f\), using the norm comparison
and the linear branch for normalization. This proves (F6).

The projected law of \(\mu_f\) is singular for every initial chart.
Indeed \(B(\mu_f)=0\). Its log mass-to-width potential is cohomologous
to \(r_f(U+\alpha_*\Lambda)\), centered under \(\mu_f\), with positive
asymptotic variance by strict negativity of \(\tau''(r_f)\).
The central limit theorem and shift ergodicity give unbounded
positive excursions exactly as in [January §4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md).
A ball at the sampled cylinder width has at least its mass, so upper
length density is infinite almost surely. Thus the typical readings
here support generic codes for a law whose projection misses a
full-length set of readings.


## 4. An interval of genuinely negative posterior orders

There is a \(d_0>0\), depending on the fixed experiment and cost,
such that (M15) extends to **all \(-d_0<r<0\)** using the analytic
branch \(\tau(r)\), with sums over positive cells only. The
Hausdorff and packing formula (M3) holds at these slopes, with the
Legendre infimum over the enlarged order interval. Here the powers
are of stopping cylinders in the ultrametric. For negative orders
we do not identify those sums with sums on an arbitrary translated
rank grid.

Indeed \(\mu_0\) in (M1) has positive entropy excess because
\(D_0=-\tau(0)>0\). The projection and analytic-family estimates
at this center in [multifractal §5](multifractal.md) extend to
a small two-sided real neighborhood; the implicit function is
analytic at zero and the real perturbed measures still have a
strict entropy margin. In particular (M8) holds simultaneously
just to the left of zero. Take \(d_0<d\) inside this neighborhood.
For \(r\in(-d_0,0)\), (F1) and **both** directions of (M11)
give
\[
  \int_{K_q} f_q(y)^r
       \sum_{\substack{w\in{\cal W}(t)\\\pi_y[w]>0}}\pi_y[w]^r\,dy
        \ \le C_r\sum_{w\in{\cal W}(t)}
                      \nu[w]^r W_w^{1-r}
        \ \asymp_r t^{\tau(r)} .                               \tag{F7}
\]
The residual integral is over \(K_{q_w}\), not its whole hull.
Markov and summation give the upper bound on sums as in (M14).
Refinement increases the negative-order sums of positive cells
because at least one positive child survives and cannot have
larger mass. Concavity on the real order range uses that a fixed
stopping line has the same positive entries for all powers.

For the reverse bound use the tilted typical histories from (M8).
At least half of their mass eventually lies in stopping cylinders
with base posterior **at most** \(t^{\alpha_r-\epsilon}\) and tilted
mass at most \(t^{D_r-\epsilon}\). These give a lower bound
\(\tfrac12 t^{-D_r+\epsilon+r(\alpha_r-\epsilon)}\) on the sum.
The packing upper bound for a level \(\alpha\) likewise counts
positive words with mass at most \(t^{\alpha-\epsilon}\) when using
a negative test power. Mass distribution on the tilted samples
is unchanged. This proves the extension. The proof of (F6) applies
on this interval as well, using (F7).

There is also a precise **conditional** criterion for the other linear
branch. Suppose the analytic pressure curve has a negative root
\(r_-<0\) of \(D_r=0\), with \(D_r>0\) for \(r_-<r\le0\), and:

1. the tilted projection, compact-family and typicality arguments
   of [multifractal §§3–5](multifractal.md) hold on compact
   subintervals of \((r_-,0]\);
2. one can take \(d>|r_-|\) in (F1).

Then with \(\alpha^*=\tau'(r_-)\), the smallest **positive**
stopped mass is \(t^{\alpha^*+o(1)}\), and all powers \(r\le r_-\)
have exponent \(r\alpha^*\). For the minimum use
\(\min_+\pi_y[w]\ge(\sum_+\pi_y[w]^s)^{1/s}\) for \(r_-<s<0\),
and compare with a tilted typical cylinder at \(s\). For the powers
compare with the minimum term and the \(s\)-sum to power \(r/s>1\).
Also (F2) gives
\[
 L\le\alpha^*\lambda(\rho)-
       (1/|r_-|-1/d) B(\rho)
         -{\cal R}_-(\rho)/|r_-|
\]
with the analogous pressure gap. This gives the upper endpoint
converse exactly as in (F5).

For the four costs in the stated sufficiently weak window the root
and item 1 already follow by taking the same bounded interval in
(M17) on the negative side: \(D_0>0\), \(D_{-R_0}<0\) and \(D_r\)
is strictly increasing up to zero. The reversible minor potentials,
near-fair Gibbs, signed Fourier and analytic estimates there use
only a bound on \(|r|\) and strict entropy excess on compact
subintervals. The extra inverse-moment margin in item 2 is not
established here. The sufficient criterion does not assert that its
failure forces a different spectrum.


## 5. Converse to the entropy obstruction for arbitrary invariant laws

The restriction \(B(\rho)\ge0\) in (F2) is sharp. Let
\[
        {\cal A}=\{\rho:\rho\text{ invariant},\
                       h_\rho+\textstyle\int\phi\,d\rho\ge0\}.
\]
For an invariant \(\rho\) let \({\cal G}_\rho\) be its set of generic
codes. At almost every \(y\), **simultaneously for every invariant
law \(\rho\)**,
\[
       T_q^{-1}(y)\cap {\cal G}_\rho\ne\varnothing
                \quad\Longleftrightarrow\quad \rho\in{\cal A}.
                                                               \tag{F8}
\]
For \(\rho\in{\cal A}\) this intersection has Hausdorff and packing
dimensions \(B(\rho)/\lambda(\rho)\). The same is true after additionally
requiring that the base posterior local dimension exists and equals
\(-u(\rho)/\lambda(\rho)\). At \(B(\rho)=0\) the latter requirement
is automatic by (F2). No ergodicity, Gibbs or mixing requirement on
\(\rho\) is imposed.

More generally, the possible empirical limit sets are exactly the
nonempty compact connected subsets \(\mathcal C\subset{\cal A}\).
For the codes with precisely this limit set in the given fiber,
\[
    \dim_H=\inf_{\rho\in\mathcal C} \frac{B(\rho)}{\lambda(\rho)},
       \qquad
    \dim_P=\sup_{\rho\in\mathcal C} \frac{B(\rho)}{\lambda(\rho)}.
                                                               \tag{F9}
\]
These results use a countable family of independent-block inputs.
The proof that they qualify for the projection argument follows.

### 5.1. Independent-block inputs

Fix a small absolute \(\eta>0\) as needed by (B2)–(B11) and
(FC10)–(FC13), and then shrink the weak window. Take a law
\(\omega\) of independent binary blocks of a fixed length \(l\)
with common strictly positive distribution \(a\) such that
\[
             \max_v a[v]\le e^{-l(\log 2-\eta)} .
\]

Let \(\bar\omega=l^{-1}\sum_{t=0}^{l-1}\sigma^t_*\omega\).
This is invariant and ergodic by block independence and averaging
the shift phases. Its entropy is \(H(a)/l\), by the word entropy
bounds with at most two boundary blocks and a phase label of entropy
at most \(\log l\). Assume \(B(\bar\omega)>0\).

**Block projection lemma.** The projections of \(\omega\) in every
chart have densities equivalent to length on the support and bounded
in \(W^{s,1}\) and \(L^p\) for some \(s>0,p>1\), uniformly in charts.
Each such family has a uniform negative moment in length of some
positive order as in (F1). Constants and the positive orders can
depend on the full block law.

Here are the details extending the earlier proofs. It is important
that the blocks need not be reversible or near-fair at each individual
digit.

1. For forward or reversed block products and every starting phase,
   length-\(n\) word probabilities are at most
   \(C_l e^{-n(\log2-\eta)}\), omitting up to two boundary blocks.
   Thus [bridges (B2)](bridges.md) holds with any prescribed small
   loss by first choosing \(\eta\) sufficiently small and then the
   strength window. This applies also to finite words at the
   corresponding truncation scales. The geometric congestion estimate
   has no dependence on the input. All conditional laws of a tail at
   a given phase, after any fixed prefix, are comparable to the
   unconditional law at that phase with a constant depending on
   \(a,l\): only the first partial block can be affected. The same
   holds for segments conditioned at both ends.
2. The bilinear cut (B3) applies directly to independent random
   segments of whole blocks, using the preceding concentration
   bounds on the first vectors and their reversals. The logarithm
   of \(D\) still has the same geometric identity. In (B4) take
   each free half and each buffer to have the prescribed length
   rounded **up** to a multiple of \(l\), aligning the starts on
   block boundaries. For any fixed \(l\) these rounding and alignment
   costs are \(O(l)\) per half, absorbed at large frequency by an
   absolute increase of the constant in (B4).

   The independent comparison required there is now exact for the
   selected complete blocks. In (B7) round the linearization cut
   to a block end, and the two fixed end lengths by \(O(l)\) if
   needed. The middle still contains the requisite complete blocks,
   taking the absolute small parameter in (B7) with strict slack.
   The law of the remaining tail at a block end is independent of
   the free middle. The mass bound \(C_l 0.51^n\) suffices in the
   quotient estimate. These arguments apply equally to reversed
   independent blocks begun at any phase. For a conditional tail
   beginning with a partial block, condition on its at most \(l\)
   initial digits first, or leave them in the fixed end of (B7).
   They affect the estimates only through constants. The uniform
   nonzero derivative in (B8) is geometric. Thus (B9) and the
   near-box proof of (B10) hold for the reversed history law at any
   phase and two independent forward futures at any phases. The
   latter use just (B2) and the geometric near graph. The absolute
   exponents can be chosen first, independent of \(l,a\).
3. For the signed wavelet proof of [FC10](fixed-chart.md), average
   over reversed independent-block histories with law
   \(\omega^-\), initially at a block boundary. For a common word
   \(w\) of length \(n=kl+t,\ 0\le t<l\), the past after reversal
   and prefixing this word is sampled under a law \(\lambda_t\)
   obtained by prepending a reversed \(t\)-digit block prefix of
   law \(a\) to \(\omega^-\), independently. In particular
   \(\lambda_t[\bar w]=\omega[w]\), and given that cylinder the
   remaining past has law \(\omega^-\). The true future after \(w\)
   has law \(g_w\,d\omega_t\), where \(\omega_t=\sigma^t_*\omega\);
   for \(t>0\) the ratio \(g_w\) depends only on the remaining
   \(l-t\) digits of the split block and its already fixed prefix.

   Thus (B16) holds with history law \(\lambda_t\), future laws
   \(\omega_t\), prefactor \(\omega[w]\) and **no** \(1/g_{\bar w}\)
   factor. Both \(g_w\)'s are bounded fixed future weights once
   \(\bar w\) is known. The short-prefix freezing and signed
   estimates apply as in FC10, including the smaller frequency
   \(\asymp R a_w\). The conditional block history after fixing
   \(v\) only has a possible partial first block. The long-prefix
   absolute estimate uses (B10) at these phases, dropping the
   width-bin restriction after using the good-word upper bound.
   There are just \(l\) phases, with constants allowed to depend
   on \(l\).
4. Specifically the good-word test is
   \(\omega[z|_n]/a_{z|_n}\le e^{-n B(\bar\omega)/2}\)
   for \(n\) beyond the cutoff in FC10, with \(a_w\) here the
   geometric minor scale. Its failure probability decays
   exponentially in that cutoff. The log cylinder mass is a sum
   of independent bounded block log probabilities plus a bounded
   terminal correction. The expected sum of \(\phi\) differs from
   \(n\int\phi\,d\bar\omega\) by \(O_l(1)\), and changing one
   complete input block affects the sum by \(O_l(1)\) by geometric
   variations. Fix the tail after the last relevant block at a
   cost \(O(1)\) and use the bounded-difference exponential bound
   for independent blocks. This proves the required deviation
   estimate and hence the signed annular gain for the good input.
5. For (FC12)–(FC13) stop at widths \(t^{2/3}\) using only
   **complete** blocks, so the residual future law is exactly
   \(\omega\) and no supremum over continuation weights is needed.
   The widths are comparable to \(t^{2/3}\) with constants depending
   on \(l\). The reversed stopped cylinders have bounded overlap
   by the unchanged geometric minor comparison and satisfy
   \(\omega^-[\bar w]=\omega[w]\) exactly.

   Fixed enlargements of the frequency cutoffs cover this range
   of widths. The transferred \(L^1\) band norm decays by a
   positive power. Summation gives \(W^{s,1}\) for smaller \(s>0\)
   and interpolation with the trivial \(O(1/t)\) supremum bound
   gives \(L^p\) for some \(p>1\). The density-point proof of
   FC §3 uses these whole-block stops as well. Full support of
   each block is essential here.
6. Apply (M4) with the block law as base and \(\mu_S\) as testing
   law. Use centers at multiples of \(l\) so the residual base
   law in (M7) is exactly the same. The smallest block probability
   is positive, giving the exponential lower bound needed there.
   The finite test and its successive refinements can use arbitrary
   lengths since their approximation uses chart continuity and
   uniform smoothing of the base density. The testing law is
   Gibbs. The integral of the minimum of the two densities is
   bounded below uniformly in the chart by equivalence and
   \(L^1\) compactness as in §2. Choosing \(M\) a multiple of \(l\)
   preserves the spacing and the disjoint-interval proof.
   Apply (I8) as before to transfer to length.

This proves the lemma. Projections at any other fixed phase and
after any prefix also have uniform \(L^p\) bounds, being mixtures
of at most \(2^l\) finite prefixes with the same fresh block law.
The zero phase suffices for inverse moments below.

### 5.2. A countable approximating family

Take the countable family of all the preceding full-support rational
block laws satisfying the strict mass bound and strict entropy excess.
For each \(\rho\in{\cal A}\), their stationary averages approximate
\(\rho\) in weak topology **and** entropy. Indeed first mix in a
small positive fraction of \(\nu\). Affinity of entropy leaves the
mixture arbitrarily close in both senses and gives a strict surplus.
Every member of \({\cal A}\) has entropy at least
\(\log2-o(1)\) uniformly in the weak window by the uniform estimate
\(\phi=-\log2+o(1)\) up to a coboundary.

For the strict mixture \(\rho'\), use its \(k\)-word distribution
with \(k\) large. The entropy per sign tends to \(h_{\rho'}\),
and a stationary average of independent such words approximates
all prescribed finite cylinder statistics, since only a fraction
\(O(j/k)\) of starting positions cross a join for a \(j\)-digit test.
Take \(m\) independent draws of these \(k\)-words as one longer
block. Restrict to sequences of blocks whose information divided by
\(km\) lies within an arbitrarily small tolerance of
\(H_{\rho'}(Z_k)/k\). Their probability tends to one by independence,
and after renormalization the maximal individual block probability
is strictly below \(e^{-km(\log2-\eta)}\) with exponential slack.
The entropy rate stays within the same tolerance up to \(o(1)\).
The total variation cost of conditioning tends to zero. Finally
add an arbitrarily small uniform component and approximate by rational
probabilities on this fixed finite alphabet. The entropy and
finite-frequency comparisons persist by continuity. Choose the
errors small compared with the strict surplus, using continuity
of \(\int\phi\). No entropy theorem for a nonergodic sample at its
mean entropy is being assumed in this approximation.

### 5.3. Uniform typical pieces for coding a chosen list of laws

For one such block law \(\omega_i\) let \(\rho_i=\bar\omega_i\)
and \(l_i\) denote its block length. In chart \(p\) at output \(x\)
write \(\Pi^p_{x,i}\) for the conditional law of this block process
and \(\pi^p_x\) for that of the actual sign process.
Fix a countable list of cylinder indicators generating the weak
topology. At stage \(i\) impose for all local depths \(j\ge m\)
the following tests, with a chosen tolerance \(\epsilon_i\to0\):
\[
 \begin{aligned}
 {\cal E}_j(z)&\text{ agrees with }\rho_i
                 \text{ within }\epsilon_i
                 \text{ on the first }i\text{ tests and }\Lambda,U,\\
 -j^{-1}\log\Pi^p_{x,i}[Z_j]&=B(\rho_i)+O(\epsilon_i),\\
 -j^{-1}\log\pi^p_x[Z_j]&=-u(\rho_i)+O(\epsilon_i).
 \end{aligned}                                                \tag{F10}
\]

The probability of failure for the sampled output and input under
\(\omega_i\) is \(O_i(e^{-c_i m})\), uniformly over \(p\).
For the first line and the log symbolic probability use the independent
block and bounded-difference estimates in §5.1. For the second line
apply the exact cylinder density formula at whole-block depths
where the residual law is \(\omega_i\). The log densities at the
initial and terminal readings have exponential tails under their
own law by \(L^p\) and bounded support. For the last line apply
(M11) and (F1) tested by the projected block law, using Hölder.
The terminal reading at a block boundary has the same block input
after the prefix. Between consecutive boundaries sandwich the
two log losses by monotonicity, absorbing the \(O_i(1/j)\) change
in rates and increasing the constants for small \(m\). Sum in \(j\).

Call the reading ready when the conditional probability of these
tests at that chart and cutoff is at least \(3/4\) under the stage's
block law. Nonreadiness thus has projected probability
\(O_i(e^{-c_i m})\). It has exponentially small **length** by the
negative moment of the projected block density \(g\): for a measurable
subset \(E\) of its support and a valid exponent \(d_i>0\),
\[
 |E|\le \left(\int_E g\right)^{d_i/(1+d_i)}
                            \left(\int_{K_p}g^{-d_i}\right)^{1/(1+d_i)} .
\]
Consequently nonreadiness has exponentially small probability under
any other one of the block laws by Hölder, with constants allowed
to depend on both laws. In applying this assertion restrict readings
to the common support \(K_p\).

At each depth \(n\) divisible by \(l_i\), conditional on the current
word, the residual law before conditioning on a scalar is again
\(\omega_i\). Hence for almost every stage-\(i\) sample, at all
sufficiently large such \(n\), the residual chart and reading are
ready for the next block law with cutoff \(\lceil\sqrt n\rceil\).
This follows by summability and disintegration, and holds conditionally
for length-almost every initial reading.

Work with rational tolerances and arbitrary integer choices of how
many observables to test. The preceding full-measure statements and
(M18) can be enforced simultaneously for every pair of block laws
in the countable family and all charts reached by finite prefixes
of \(q\), by pulling back the null sets by the corresponding affine
maps. Thus the list of laws to concatenate can be chosen **after**
the exceptional set is removed.

### 5.4. Constructing a probability on the desired histories

Fix a nonempty compact connected \({\cal C}\subset{\cal A}\).
Use a metric on laws given by a summable weighted sum of absolute
differences of cylinder probabilities, so mixtures are controlled
by convexity. There exists a list of target laws \(\theta_i\in{\cal C}\)
with limit set \({\cal C}\), successive distances tending to zero,
and with the ratios \(B/\lambda\) along the list having liminf
and limsup the infimum and supremum in (F9). Indeed pass through
finite \(1/j\)-nets at successive stages, inserting near-minimizers
and near-maximizers of the ratio. Connect the required finite lists
by \(1/j\)-chains inside the connected set. Existence of these
chains follows by separating the relatively open chain components.
Use §5.2 to choose a block law \(\omega_i\) for each \(\theta_i\),
with weak and entropy errors tending to zero. In particular the
same limiting ratios hold for \(\rho_i=\bar\omega_i\). We do not
assume continuity of entropy on \(\mathcal C\).

At the initial \(y\), take a sufficiently large first cutoff for
readiness. At any reached node, the stage-\(i\) reading is ready at
its assigned cutoff. Select a deterministic segment length \(n_i\)
at that node divisible by \(l_i\) and sufficiently large that the
next readiness test at cutoff \(\lceil\sqrt{n_i}\rceil\) holds with
conditional probability at least \(3/4\) under the current tilted
block posterior. This is possible by §5.3. Impose also that \(n_i\)
exceeds \(i\) times the total preceding length, is larger than the
current cutoff, and tends to infinity uniformly with the stage.

Condition the current block posterior on the intersection of the
two good events, of mass at least \(1/2\). Use its distribution on
length-\(n_i\) words as the transition probabilities at the node.
For each retained word the residual chart and reading are determined,
and the next readiness condition holds. Every partial prefix of
that segment has transition probability at most twice its probability
under the unconditioned stage posterior. Iteration defines a probability
\(\zeta\) on infinite codes. The choices can depend on earlier words
since the tree is finitely branching. Nested images with diameters
tending to zero put all its paths on the original fiber.

For any path, test averages at the segment ends approach the
corresponding \(\theta_i\) in weak distance. Indeed each retained
segment word has a witness satisfying (F10), and changing its tail
changes each fixed Hölder sum by \(O(1)\). Within a segment the same
estimate holds at every partial length \(j\) above the cutoff.
The shorter pieces have negligible relative size because the cutoff
is only the square root of the preceding segment length. Thus every
intermediate empirical law is \(o(1)\) from a mixture of two
successive targets, and the distance between those targets tends
to zero. This proves exactly the desired empirical limit set.

For complete segments the log loss under \(\zeta\) is bounded below
by \(n_i(B(\rho_i)-O(\epsilon_i))-\log 2\). The same bound holds
at partial lengths above the cutoff with \(n_i\) replaced by the
partial length. For shorter pieces use nonnegativity. The metric
log cost is the sum of corresponding lengths times
\(\lambda(\rho_i)+O(\epsilon_i)\), up to bounded errors per piece
and negligible short pieces. Consequently the lower local dimension
of \(\zeta\) is at least \(\inf_{\mathcal C} B/\lambda\), and its
upper local dimension is at least \(\sup_{\mathcal C}B/\lambda\)
by taking the chosen near-maximizing endpoints. Along a path the
transition probabilities used for partial prefixes are genuine
cylinder probabilities relative to the completed segments, since
the segment length is fixed at each preceding node.

These local bounds give the Hausdorff and packing lower bounds.
For the latter, any piece covered by \(O(2^{js})\) balls of radius
\(2^{-j}\) for all large \(j\) has upper local dimension of \(\zeta\)
at most \(s\) at \(\zeta\)-almost every point of the piece:
the covered balls of mass below \(2^{-j(s+\epsilon)}\) together
contribute a summable probability. Use the ultrametric property
and countable covers in the upper-box characterization of packing
dimension. When \({\cal C}=\{\rho\}\), the last test of (F10) and
(M18) in addition give \(-n^{-1}\log\pi_y[Z_n]\to-u(\rho)\).
During a short uncontrolled part use monotonicity and the test
at the cutoff, as in (M17a). This proves the strengthened lower
bound in (F8).

### 5.5. Matching upper bounds

Empirical limit sets are nonempty compact and connected because the
underlying law space is compact and consecutive empirical distances
tend to zero. Their inclusion in \(\mathcal A\) follows from (F2).

For any locally constant test \(V\) of §2, sum the nonnegative
terms of (F3) at \(s=0\) for all words through \(y\).
The sum is at most \(e^{o(n)}\) in the one-sided sense simultaneously
for each of these countably many \(V\). Thus if an invariant law
\(\rho\) has \(B(\rho)/\lambda(\rho)<b\), choose such a test with
\[
           I_V(\rho)-\int\phi\,d\rho+b\lambda(\rho)>0 .
\]
The inequality persists with strict slack \(\delta>0\) throughout
an open neighborhood of \(\rho\) in the space of all laws. Words
with an empirical law in that neighborhood therefore obey
\[
                   \sum_{w} d_w^b\le e^{-\delta n+o(n)}
\]
at depth \(n\), by the preceding sum bound and bounded distortion.
A path accumulating on this particular law lies in that neighborhood
infinitely often. Summability proves the Hausdorff upper bound by
taking \(b\) down to the infimum of the ratios.

For \(b>\sup_{\mathcal C}B/\lambda\), cover \(\mathcal C\) by finitely
many such neighborhoods and take a common positive slack. Eventually
the empirical laws of every path in this level set stay in their
union. Exhaust by pieces with a common starting depth. On each
piece count the stopped words at radius \(t\) by summing the last
bound over the relevant \(O(|\log t|)\) possible lengths. Since
\(d_w\asymp t\) there are at most \(O(t^{-b})\) such words for
small \(t\), giving the packing upper bound by countable stability.
This finishes (F8)–(F9).


## 6. Oscillation of the actual posterior local dimension

Write \(\mathcal I=\{\alpha_r:-d_0<r\le r_f\}\), and set
\(\mathcal D(\alpha_r)=D_r\), including \(\mathcal D(\alpha_*)=0\).
For \(\alpha\le\beta\) in \(\mathcal I\), let \(E_y(\alpha,\beta)\)
denote the codes on the fiber with lower posterior local dimension
\(\alpha\) and upper posterior local dimension \(\beta\) in the
chosen cylinder metric. At almost every \(y\), simultaneously for
all such pairs,
\[
 \begin{aligned}
       \dim_H E_y(\alpha,\beta)
                  &=\min(\mathcal D(\alpha),\mathcal D(\beta)),\\
       \dim_P E_y(\alpha,\beta)
                  &=\max_{\alpha\le c\le\beta}\mathcal D(c).
 \end{aligned}                                                 \tag{F11}
\]
All levels are nonempty. In particular the set of histories with
**no posterior local dimension** has the full Hausdorff and packing
dimensions of the fiber, despite having zero posterior measure.

For the lower bounds apply the construction of §5 with
\(\mathcal C=\{\mu_s:r_\beta\le s\le r_\alpha\}\), where
\(\alpha_{r_\alpha}=\alpha,\ \alpha_{r_\beta}=\beta\). This is a
compact connected family of invariant laws of nonnegative entropy
excess. Strict concavity makes the inverse parameters unique.
The last line of (F10) and (M18) show that the posterior loss
divided by metric cost at each segment end approaches the corresponding
target value \(\alpha_s\) up to a vanishing error. Interior ratios
are weighted means of successive target values up to vanishing error,
using the metric costs as weights. Thus the lower and upper limits
are the prescribed endpoints. The dimensions given by the constructed
probability are the infimum and supremum of \(\mathcal D\) on the
interval, with the infimum at an endpoint by concavity of the Legendre
spectrum.

For the upper bounds use the power sums of (F7) and (M15) on
dyadic stopping lines. If the sampled local exponent at scale \(t\)
is within \(\epsilon\) of \(c\), each such cylinder contributes at
least \(t^{s c+|s|\epsilon}\) to the order-\(s\) sum. For any
fixed rational \(s>-d_0\) their count is therefore at most
\(t^{-s c-|s|\epsilon+\tau_{\rm post}(s)-o(1)}\).
Dyadic sampling preserves lower and upper exponents by monotonicity
and the ratio of neighboring log scales tending to one. For each
endpoint of the interval use the infinitely many visits to its
neighborhood, the Hausdorff covering sum and then rational orders
approaching an optimizer. For packing, given a target strictly above
the maximum of \(\mathcal D\), use finitely many neighborhoods with
rational test orders giving that strict upper bound. The exponents
eventually lie in their union. Exhaust by the starting scale and
apply the upper-box bound and countable stability. This proves (F11).

Finally the entire fiber has both dimensions \(D_0\), by the upper
count at order zero and the matching measure on the zero-tilt
level. All nonempty cylinders of the fiber have positive posterior
for the selected \(y\). Let two different exponents approach
\(\alpha_0\) to obtain the claimed dimensions for the irregular set.
Its posterior mass is zero by (FC14) and the law of large numbers
for the cost. This result uses the ultrametric, and hence also applies
to actual predictive-state distances for \(\Lambda=-\xi\) by
[multifractal §7](multifractal.md).


## 7. A constrained formula for every positive continuous cost

The countable construction gives more than the four initial costs.
Two extensions have different scopes.

* The assertions (F8)–(F9) about generic codes and empirical limit
  sets in the fiber, without a test on the **actual** posterior,
  hold throughout \(S>1\), where \(P_{\rm top}(S\phi)=0\).
  In §§2 and 5 one may use \(\mu_S\) instead of \(\nu\), with
  its own log probability potential \(S\phi\) up to a coboundary.
  The input has \(B(\mu_S)=(S-1)\chi_{\mu_S}>0\);
  [FC1](fixed-chart.md) and [I7](interior.md) give the needed
  moments. Alternatively omit the actual posterior test in (F10).
  Thus the entropy obstruction is sharp in this support problem
  even when the actual projected sign law is singular.
* In the original regime \(h_\nu>\chi_\nu\), at almost every reading,
  simultaneously for **every strictly positive continuous**
  \(\Lambda\) and every \(r\ge0\), the stopped power exponent is
  \[
    \boxed{\displaystyle
       \tau_{\rm post}(r)=
          \min_{\rho\in{\cal A}}
               \frac{-r u(\rho)-B(\rho)}{\lambda(\rho)} .}       \tag{F12}
  \]
  The same formula holds on a fixed small negative interval
  independent of the cost. A variational statement at these orders
  avoids requiring differentiability of pressure for continuous
  costs. For strictly positive Hölder costs the entire analytic
  and linear description (M15) follows.

### 7.1. Uniformity of the costs and a pressure upper estimate

For continuous costs the cylinder oscillation of \(S_n\Lambda\)
is bounded by the sum of the first \(n\) variations, which is
\(o(n)\). Consequently stopping lengths at mesh \(t\) remain
between fixed positive multiples of \(|\log t|\), and
\(\log d_w=\log t+o(|\log t|)\) uniformly on the stopping line.
This suffices for (F8)–(F9) and for the use of empirical cost
limits in local dimensions.

The null set in §5 need not depend on \(\Lambda\): retain only
the countably many cylinder-frequency observables and \(U\) in
the segmented construction. Convergence on those observables
then gives the cost comparisons by uniform approximation for each
continuous cost. The countable upper tests of (F3) contain no
\(\Lambda\) at all.

Let \(\tau(s)\) be defined by (M1) using a general continuous
positive cost; only the pressure root is used. By the variational
principle
\[
         \tau(s)=\min_\rho
             \frac{-s u(\rho)-B(\rho)}{\lambda(\rho)},           \tag{F13}
\]
with the minimum over all invariant laws. Indeed the entropy map is
upper semicontinuous on the finite full shift by the finite-block
formula, and the denominator is positive. This expression also
shows continuity of the root in the cost in uniform norm, locally
among positive costs.

Let \(p_c>1\) be the second root of
\(P_{\rm top}(\phi+sU)=0\). Such a finite root exists here. The
pressure is strictly convex by the non-coboundary variance, vanishes
at 1, and has negative derivative there. It eventually becomes
positive because \(U\) has strictly positive integral on the
constant-plus orbit. To check the last point use the pair expansion
[review-fiber (F11) and the preceding formula](review-fiber.md)
at heat multiplier \(r_{\rm heat}=1/2+\epsilon^2/2+O(\epsilon^4)\).
The constant terms \(-\log(2r_{\rm heat})+\epsilon^2\) cancel
to order \(\epsilon^2\) and the remaining coefficient on that orbit
is \(\sum_{j\ge1}(3\cdot2^{-j}-2^{-3j}/2)>0\).
In contrast \(u(\nu)<0\). The strict convexity also follows by
the pressure variance formula and these opposite periodic or
invariant signs. In (F1) one can therefore take any \(1<P<p_c\)
by (FC9).

Take the full-measure event (F3) and its sum bound simultaneously
for rational \(s\in(-d,p_c)\), as well as zero. This is valid
by (F1) and (FC9). Approximate the continuous function
\(V=\phi+sU+\tau(s)\Lambda\) uniformly by the countable locally
constant tests. Uniform errors \(\epsilon\) in \(V\) and pressure
cost at most \(2n\epsilon\) in logarithms. Thus on the very same
event, by (M11),
\[
 \sum_{\substack{|w|=n\\y\in T_q[w]}}
         \pi_y[w]^s\,d_w^{-\tau(s)}
                         \le e^{o(n)}\quad(-d<s<p_c).           \tag{F14}
\]
The real orders follow by continuity of pressure and
\(|\log\pi_y[w]|=O_y(n)\) from (F3). The \(o(n)\) need not be
uniform in \(s,\Lambda\). Summing by stopping length gives a lower
bound \(\tau(s)\) on the lower limit of the exponent. Raising
the sum to a power \(r/s\ge1\) then gives, for \(r\ne0\),
\[
 \liminf_{t\downarrow0}
        \frac{\log\sum_+\pi_y[w]^r}{\log t}
   \ge \sup_{\substack{-d<s<p_c\\r/s\ge1}}\frac r s\tau(s).      \tag{F15}
\]
All stopping sums in this section run over positive entries.

### 7.2. Matching the constrained minimum

For \(r>0\), the last supremum is unchanged by allowing every
\(0<s\le r\). Indeed if \(r\ge p_c\), the omitted orders
\(s\ge p_c\) have \(\tau(s)\le0\), whereas \(1<s<p_c\) yield
strictly positive values. For \(-d<r<0\) the permissible orders
already include every \(r\le s<0\). In either case write
\(k=r/s\). The right side becomes
\[
            \sup_{k\ge1}\min_\rho
                    \frac{-r u(\rho)-k B(\rho)}{\lambda(\rho)}.
\]

This equals the minimum in (F12). Here is an elementary duality
argument. The displayed function of \(k\) is concave, Lipschitz and
tends to \(-\infty\) by testing \(\nu\). At a maximizing \(k\),
the right derivative is the minimum of the active slopes
\(-B(\rho)/\lambda(\rho)\), and the left derivative their maximum.
Indeed test an active law for one inequality, and use minimizers
at approaching parameters for the other. Along a convergent
subsequence of such laws, upper semicontinuity of \(B\) and
positivity of \(k\) force the limiting law to be active and its
\(B\)-value to be the limit of their \(B\)-values. If the maximum
is at \(k=1\), some active law has \(B\ge0\). If it is at an interior
point, two active laws have \(B\)-values bracketing zero. Mix to
obtain \(B=0\) by affinity of entropy. An active mixture stays
active because the minimizing equality after multiplication by
\(\lambda\) is affine. Both cases give a feasible attaining law
for (F12), and the reverse inequality follows by testing only
feasible laws. At \(r=0\) the unconstrained minimizing law in
(F13) already has \(B>0\), since \(B(\nu)>0\).

For the opposite power-sum bound in (F12), take any feasible law
\(\rho\). The singleton construction in §5 gives a probability on
its generic codes with lower local dimension at least
\(B(\rho)/\lambda(\rho)\) and base posterior exponent
\(-u(\rho)/\lambda(\rho)\) almost surely. At every sufficiently
small scale at least half its mass meets both tests to within any
fixed tolerance. Count the required cylinders as in §4, using the
appropriate side of the posterior test for the sign of the power.
This gives an upper limit at most
\((-r u(\rho)-B(\rho))/\lambda(\rho)\). Taking the minimum proves
(F12) for all \(r>-d\).


### 7.3. Consequences for arbitrary Hölder costs

For any strictly positive Hölder \(\Lambda\) the pressure root is
analytic and strictly concave: \(U\) cannot be cohomologous to
a multiple of a positive cost by its opposite invariant signs.
The two zeros of \(\tau\) at \(1,p_c\) give
\(D_1>0\) and \(D_{p_c}<0\), so \(D_r'=r\tau''(r)\) gives a unique
positive zero \(r_f(\Lambda)\in(1,p_c)\).
The admissible optimizer in (F12) is the ordinary tilted law for
\(0\le r\le r_f(\Lambda)\). Beyond this value the unique minimizing
law is \(\mu_{r_f(\Lambda)}\) by the pressure gap at the endpoint
and \(B\ge0\). This proves (M15) without any reversibility or
near-fairness hypothesis on the **tilted** Gibbs laws. Only the
base process and countably many approximating block processes
need the projection estimates. In particular the mechanism of
the linear branch is exactly the entropy constraint on which
empirical laws can reach the given reading.

The level-set assertions (M3), (F5) and (F11) extend to these costs
on the same full-measure set. Use (F8) for lower bounds on tilted
generic codes, (F14) and (F12) for the upper counts, and in (F4)
take any \(P\) strictly between the new \(r_f\) and \(p_c\).
One can include all negative orders \(r>-d\) up to the first point
going left where \(D_r=0\), if such a point occurs in that interval.
Beyond that point within \((-d,0)\), (F12) gives the analogous
linear branch by the same constrained argument.


The power-weighted selection (F6) has a version even for positive
continuous costs. For any \(r>-d\), the empirical law of a word
chosen with weights proportional to \(\pi_y[w]^r\) concentrates
exponentially in \(|\log t|\) on the compact set of minimizing
laws in (F12). To see it, let an open neighborhood of the minimizing
set be given. On its closed complement within the feasible laws
the constrained minimum is strictly higher, by compactness and
lower semicontinuity. For a feasible law \(\rho\) there, choose
\(k\ge1\) so \(s=r/k\in(-d,p_c)\) and
\[
             \frac{-r u(\rho)-k B(\rho)}{\lambda(\rho)}
                                 >\tau_{\rm post}(r) .
\]
For \(r<p_c\) take \(k=1\). For \(r\ge p_c\), the general
dual formula first gives an optimizing \(k_0\) with
\(r/k_0<p_c\), since the optimum is positive. If equality holds at
this particular law, necessarily \(B(\rho)>0\), since otherwise it
would minimize (F12). Decrease \(k_0\) slightly. This makes the
inequality strict. A test with \(V\) approximating minus the entropy
at \(\rho\) in (F3) then gives a neighborhood on which the
restricted \(s\)-sum has exponent strictly above
\(\tau_{\rm post}(r)/k\). Explicitly choose \(V\) so that
\[
   I_V(\rho)-\int\phi\,d\rho-s u(\rho)
                     -\tau_{\rm post}(r)\lambda(\rho)/k>0.
\]
In (F3) this is the log integrand relative to
\(\pi_y[w]^s d_w^{-\tau_{\rm post}(r)/k}\) per sign, up to \(o(1)\).
The strict margin gives the claimed exponential improvement.
Raise that sum to power \(k\) to bound the restricted \(r\)-sum.
Infeasible invariant laws are excluded locally by (F3) with \(s=0\).

A finite cover and the fact that every empirical limit is invariant
now give exponential concentration after normalization using (F12).
In particular for a positive Hölder cost it selects the unique
tilted or frozen law. The minimizing set, not a preselected
equilibrium representative, is the natural object for a merely
continuous cost.
