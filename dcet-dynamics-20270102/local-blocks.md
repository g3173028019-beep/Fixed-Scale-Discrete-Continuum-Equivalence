# Exact cylinder counts and critical fibers

At a singular typical critical reading the number of exact
depth-\(n\) prefixes is \(A_y(0)e^{nP(\phi)}\) up to exponentially
small relative error. At interior orders the coefficient extends
analytically, which resolves geometric counting down to fixed
log-weight windows. The endpoint sets of generic codes have
dimension zero and infinite Hausdorff measure for every gauge
of strictly subexponential decay.

* §§1–2 audit and strengthen the Cantor construction from PX.
* §§3–8 prove the analytic count and its local limits, including
  the constant term in the minimum list size at a fixed mass.
* §§9–10 give an exact lift and a positive limiting total
  variation distance between two ways of weighting feasible
  prefixes. This constant concerns the geometric laws. The
  unresolved actual-sign block crossover in (PS8) is a separate
  question.
* §§11–13 determine the nonnegative Rényi partition exponents of
  the actual posterior even beyond the nominal time horizon.
  For orders above one a strictly curved interval separates the
  linear branch from a zero exponent. At order zero both
  contributions at the break have explicit coefficients.
* §14 identifies the exact Hausdorff measure in terms of the
  essential supremum of the counting density and proves infinite
  packing measure. Finiteness of that supremum remains open.
* §§15–18 compare geometric order one and the actual finite-cell
  posterior at the nominal horizon. The scalar densities have
  ratio tending to one, and small tested marginals agree, but
  the full laws have mean overlap asymptotic to an explicit
  constant times \(n^{-1/4}\log n\). The geometric partition
  sum on a shrinking order interval has a Rayleigh endpoint law.
  If the two laws forget their last \(b\sqrt n\) symbols,
  (LB51) gives their limiting mean common mass as an arcsine
  probability averaged over the Gaussian width displacement.

Use the sufficiently weak positive critical regime of
[posteriors §§5–7](posteriors.md) at a fixed strength.
Write \(p\) for the prescribed initial chart, \(q\) for a real
thermodynamic order, \(w\) for an input word, and
\[
 T_p(wz)=a_w+W_w T_{\bar w p}(z),\qquad
 c_w=\nu[w]/W_w,\qquad
 L(q)=P(q\psi+(1-q)\phi),\qquad
 \mathcal Z_n(q,y)=\sum_{\substack{|w|=n\\ y\in T_p([w])}}c_w^q .
\]
Here \(\nu\) is the actual stationary sign law, \(\mu=(T_p)_*\nu\)
its scalar law, and \(\lambda_q\) the Gibbs law of the potential
in \(L(q)\). Use the symbolic metric \(e^{-|x\wedge z|}\).
Every chart has full interval support in this regime. In particular
membership in a cylinder image is precisely membership in its
closed hull. The statements about an exact scalar will be at
\(\mu\)-almost every \(y\), including when this law is singular.

## 1. Audit of the endpoint construction

The endpoint Cantor construction in [PX](posteriors.md) checks
out. The following points are needed for its quantifiers.

* At fixed interior \(q\), the positive surplus
  \(D(q)=L(q)-qL'(q)\) supplies a positive order in the dyadic
  density approximation (PS20). On compact subintervals of
  \((q_-,1)\) both the entropy surplus and this order are uniform.
  At a negative \(q\) one uses the tilted **input** probabilities,
  so the proof of (PS19) does not apply any negative power to a
  zero cell mass.
* For the trace (PS24) a fine net of mesh \(2^{-bj}\) costs
  \(O(2^{bj})\) times the individual \(L^1\) error, while its
  interpolation costs \(O(j(1+j)2^{-bj}+2^{-3j})\) by the coarse
  net and bounded cylinder log derivative there. First choosing
  \(b\) smaller than the individual exponent leaves exponential
  decay. Transfer of this estimate to an interval-bounded measure
  \(\rho(I)\le C_\rho |I|^d\) costs \(O(2^{(1-d)j})\), and taking
  a power \(p_1>1\) costs another \(O(2^{(p_1-1)j})\).
  Both losses fit by taking \(d,p_1\) sufficiently close to one.
* For a descendant word \(w\) the pushed restriction in the
  normalized coordinates has interval constant \(C_\rho W_w^d\).
  Hence for the bad event in (PS28), with \(m=\lceil\xi n\rceil\),
  Hölder gives
  \[
    \int_{\rm bad}F_w\,d\rho
      \le C C_\rho W_w^d e^{-c(1-1/p_1)\xi n}.
  \]
  Returning to the original word costs the factor
  \(\lambda_q[w]/W_w\) in (PS26). The remaining summation loss
  \((0.49)^{-(1-d)n}\) can be absorbed for each fixed \(\xi>0\).
  No uniform rate in the orders approaching an endpoint is needed.
  Choose the countable collection of tests, orders and successive
  tolerances first and take their full sets at every descendant.
  For each such requirement the carrier of \(\mu\) may be split
  again with a different \(d<1\), using the proof of (PS24).
* At a retained node the lift is nonatomic by (PS27). After
  removing the bad event, the good part has mass at least \(1/2\)
  for all sufficiently long proposed extensions. Its number of
  distinct prefixes then exceeds one, by vanishing maximum
  cylinder mass in any nonatomic probability on the compact
  shift. Later admissibility concerns the same normalized value,
  so the nested hulls still represent the original scalar.
  The first \(\lceil n_j/j\rceil\) symbols of the next block
  change prior means by at most \(O(1/j)\). Every longer initial
  part is already controlled by the next test. Finite-word
  boundary terms cost \(O(1)\) per block for each fixed test.
  This verifies the all-length genericity assertion, including
  the zero cost endpoint for \(\nu\).

## 2. Every subexponential gauge at the stationary endpoint

**Theorem LG.** Simultaneously for both endpoint laws
\(\lambda_{q_-}\) and \(\nu\), for almost every sampled scalar
\(y\), the set of all generic histories on its exact fiber has
infinite Hausdorff measure for every gauge \(\gamma\) tending
to zero with
\[
                 -\log\gamma(e^{-n})=o(n).                      \tag{LB1}
\]
For each gauge there is a compact Cantor subset of the generic
histories with this property. The full set of scalars does not
depend on the gauge. Thus the dimension-zero endpoint has no
upper size estimate at any prescribed strictly subexponential
cost. In particular an error \(O(\log n)\) in an exponential
word count cannot be inferred at the endpoint by the mere
dimension-zero assertion.

**A quantitative enlargement of (PS28).** For a fixed interior
order \(q\), tests, and tolerance, one can additionally require,
for every \(l\ge m\),
\[
                 \Pi_{q,y}[x|_l]\le e^{-(D(q)-\eta)l}           \tag{LB2}
\]
on the good event, for any fixed \(0<\eta<D(q)\).
Here \(\Pi_{q,y}\) may be any subsequential cell-conditioned
lift from (PS26). The exceptional estimate (PS28) persists
with constants now also depending on \(q,\eta\).

Indeed, off an exponentially unlikely set for \(\lambda_q\),
\(\lambda_q[w]/W_w\le e^{-(D(q)-\eta/4)l}\) at depth \(l\),
by the Hölder sum deviation estimate. Include these bad words
in the numerator estimate for (PS28). Also remove the words
with \(F_w>e^{\eta l/4}\). Their total integrated numerator
costs at most
\[
        C C_\rho (0.49)^{-(1-d)l}e^{-(p_1-1)\eta l/4}
\]
by (PS26). Sum and use the original lower-density test at
threshold \(e^{-\beta m}\) with \(\beta\) sufficiently small.
On the remaining good paths (PS26) gives (LB2), absorbing
constant factors for large \(m\). Markov's inequality for the
sum of the removed numerators gives the same \(3/4\) lift
probability as (PS28), after increasing the threshold for \(m\).
The argument works simultaneously for every possible lift
since all upper bounds on the bad mass precede passage to that
lift. The two-order estimate of §1 now applies to this enlarged
test as well.

**Construction.** Fix a countable sequence of interior orders
\(q_j\) approaching the endpoint so that \(d_j=D(q_j)/2>0\)
decreases. Use the same tests and \(1/j\) tolerances as in PX
together with (LB2) at rate \(d_j\). At each node of step \(j\)
retain all length-\(n_j\) words meeting the good set for the
current tests and whose next chart admits the enlarged test
at \(m_{j+1}=\lceil n_j/j\rceil\). Give each retained prefix
the normalized mass of the good paths producing it, with the
next-chart restriction imposed. The retained path mass before
normalization is at least \(1/2\) for all sufficiently large
\(n_j\). The conditional mass of any intervening prefix of
length \(l\ge m_j\) is therefore at most \(2e^{-d_j l}\),
since any such cylinder of positive retained mass contains a
good path. Choose one common length per step, possible because
only finitely many nodes are present. Require \(n_j d_j\ge j^2+4\)
and \(n_j\ge j(1+\sum_{i<j}n_i)\), so there are at least two
children and the construction gives a Cantor set with a probability
\(\pi\) on it.

Write \(N_j=\sum_{i\le j}n_i\). With the given gauge impose the
additional requirement
\[
     -\log\gamma(e^{-m})\le d_{j+1}m/10\qquad(m\ge N_j)
\]
by increasing the freely chosen \(n_j\). At \(N_j\) the negative
log mass is at least \(d_j n_j-\log2\), hence at least
\(d_{j+1}N_j/2\) for large \(j\). At \(N_j+l\) with
\(l<m_{j+1}\) this changes by a nonnegative amount and
\(l/N_j\to0\). For \(l\ge m_{j+1}\) the gain is at least
\(d_{j+1}l-\log2\). Thus uniformly on the retained tree
\[
        \frac{\pi[x|_m]}{\gamma(e^{-m})}\longrightarrow0 .
\]
Indeed \(d_{j+1}N_j\to\infty\) can also be required when choosing
\(n_j\). Cylinder covers suffice in the symbolic ultrametric,
so this is infinite Hausdorff measure by the mass distribution
argument. Genericity was checked in §1. The countable full-measure
conditions on the scalar were independent of every later length
choice, which proves the simultaneous gauge assertion.

## 3. A uniform high-resolution estimate for sparse masks

The next result identifies the geometric partition sum at every
interior order to **exponentially small relative error**, not
only to order \(o(n)\) in its logarithm. We begin with a
smoothing fact for the entropy-surplus laws. In §§3–7 constants
are uniform over \(q\) in a fixed compact subinterval
\(Q\subset(q_-,1)\) and over initial histories, unless a
pointwise scalar is specified.

**Lemma LM.** There are \(c,\delta>0\) such that if a function
\(G\) of modulus at most one depends on any deterministic set
of at most \(\delta j\) sign positions, the signed projection
\(\rho=(T_p)_*(G\lambda_q)\) satisfies
\[
     \sum_{I\in\mathcal D_j}|\rho(I^+)-\rho(I^-)|
                                               \le C e^{-cj}.   \tag{LB3}
\]
The grid can be translated arbitrarily. Hence for a mask on at
most \(\delta j_0\) positions the density differs from its dyadic
averages at \(j_0\) by \(O(e^{-cj_0})\) in \(L^1\).

**Proof.** Use [the tilted input check (PS19)–(PS20)](posteriors.md)
and the proof of [the heavy-cell estimate AC](contact.md).
Choose \(L=\lfloor c_0 j\rfloor\), \(K=\lceil AL\rceil\), with
\(c_0\) sufficiently small for \(3K+2\le j\).
At the width cut \(j-K-2\) keep the words with
\(\lambda_q[w]/W_w\le e^{-c_1 j}\), losing \(O(e^{-c_2 j})\)
mass. This uses the uniform positive minimum of \(D(q)\).
Take \(c_0\) still smaller to ensure
\(e^{-c_1j}2^{40K}\le e^{-c_1j/2}\). The light-cell and no-good
charges in (AC1) now cost exponentially little under the
**unweighted** law, and therefore also under a bounded mask.

For the assigned good cuts divide first by their exact symbolic
length, at most \(Cj\) possibilities. For each tuple of the
specified digits one may apply the assigned part of (AC2).
The mask on digits in the cut word just selects components.
For the remaining digits the positions relative to the cut
are deterministic. At the future boxes \(U\) of (AC4) the
tests inside \(U\) may be discarded in upper bounds for the
squared box transforms. Those later than \(U\) are a common
bounded multiplier on the remaining continuation. The conditional
log-width smoothing of (AC4) still uses the original free middle
digits without any conditioning on these tests. The unit-interval
Sobolev bound used there applies to the fixed terminal multiplier
by the positive small-ball bound on its variation. The estimate
for the offset average then uses (F1) for the unweighted input.
These are the same three positions of the tests as in (PS3).
They apply to the tilted inputs by the checks before (PS20).
Consequently the assigned estimate for a fixed tuple is bounded
by \(C j^C 2^{-\sigma L}\) with \(\sigma>0\). In the cube
decomposition of AC the unweighted benchmarks continue to
control the selected components. Summing over at most \(2^{\delta j}\)
tuples fits after fixing \(\delta\) sufficiently small. This
proves (LB3). Summation of the consecutive dyadic differences
gives the density assertion, since the signed measure is
dominated in variation by the unweighted projection.

Two consequences will be useful. If \(G\) is uniformly bounded
with geometric variations on cylinders, then its projection has
the same dyadic approximation property, possibly at a smaller
exponent. Freeze \(G\) on the first \(\lfloor\delta j_0\rfloor\)
digits and bound the remaining error in total variation. The
estimate applies in particular to the continuation likelihood
of \(\lambda_q\) given any word. The corresponding conditional
projection, in any chart, has in addition the \(L^{1+c}\) upper
bound and the small-density length estimate (PS19) by comparison
with the unconditioned projection. All these conclusions include
the fixed bounded changes of spatial scale obtained by taking
the initial dyadic cell length in \([1/2,1]\). For this last
extension one may use the positive \(L^1\) translation modulus
derived by approximation with ordinary step densities in PS.

## 4. Filling the terminal interval

For a word \(w\) of length \(n\), let \(\rho_w^q\) be the
conditional continuation law and let \(p_w=\bar w p\).
We want to fill the entire interval of this word with uniform
length, without losing the smoothing estimates for the
projection of the tilted law.

**Lemma LF.** For each integer \(r\le n\), some multiplier
\(H_r(w,z)\) on the original path \(wz\) with the following
properties exists. It depends only on the last \(r\) letters
of \(w\) and the first \(r\) letters of \(z\), is nonnegative
and bounded by \(C e^{Cr}\), and satisfies
\[
   \left\|(T_{p_w})_*(H_r(w,\cdot)\rho_w^q)-1_{[0,1]}dy
                    \right\|_{\rm TV}\le C e^{-c r}.            \tag{LB4}
\]
Here and below the variation norm for a signed measure is its
total mass in absolute variation.

**Proof.** Let \(f\) be the density of the conditional projection,
and let \(f_l\) be its dyadic average at \(l=\lfloor r/20\rfloor\).
Use the reciprocal \(\theta_l(u)=1/\max(u,2^{-\eta l})\),
where \(\eta>0\) is small relative to the approximation exponent
after (LB3). Then
\[
 \|f\,\theta_l(f_l)-1\|_{L^1[0,1]}
       \le 2^{\eta l}\|f-f_l\|_1+
                               |\{f_l<2^{-\eta l}\}\cap[0,1]|
       \le C e^{-c l}.
\]
The last length is bounded by (PS19) since each low-average cell
has at least half its length below twice the threshold. Thus
\(\theta_l(f_l(T_{p_w}(z)))\) would have the required effect.

Replace \(w\) by its suffix \(v\) of length \(r\) in both the
conditional input and the history chart, and replace \(z\) in
the evaluation by its first \(r\) letters with a fixed completion.
The two conditional densities relative to \(\lambda_q\) change
by \(O(0.52^r)\) and all scalar displacements are \(O(0.52^r)\)
by forgetting. On any fixed dyadic cell the change of density
average is at most \(C2^l(0.52^r)^{0.9}\) by the near-one ball
bound at its two endpoints. The evaluated cell can change only
on input mass \(O(2^l(0.52^r)^{0.9})\) by the same bound summed
over endpoints. Use the Lipschitz bound \(2^{2\eta l}\) for
the reciprocal on the unchanged cells and its supremum elsewhere.
The integrated error is exponentially small in \(r\). This gives
the desired \(H_r\), with constants enlarged for bounded \(r\).

## 5. The two endpoint factors in a tilted word

Let \(p_0\) be a fixed infinite reference history. For infinite
histories \(r\) define the one-letter potential
\[
       A_q(r,s)=q\log \nu_r[s]+(1-q)\log W_s(r),
        \qquad \nu_r=g_r^\nu\nu,
        \qquad g_r^\nu(x)=\langle V_1(r),V_1(x)\rangle .
\]
Here \(\nu_r\) is the actual conditional future. The potential
is Hölder for prepending symbols to the history.
Let \(e_q(r)>0\) be the positive eigenfunction of the transfer
operator with weights \(e^{A_q(r,s)}\), in any fixed normalization
varying continuously in \(q\). Its eigenvalue is \(e^{L(q)}\).
The normalized transition
\[
    p_s^q(r)=\exp(A_q(r,s)-L(q))\,e_q(sr)/e_q(r)
\]
has stationary law, on the signs read forward, equal to
\(\lambda_q\). Indeed the product of the weights along the word
is \(\nu_r[w]^q W_w(r)^{1-q}\), uniformly comparable to
\(\nu[w]^q W_w(p)^{1-q}\). The partition sums therefore give
the same pressure. The stationary transition has the same Gibbs
cylinder bounds as \(\lambda_q\), so uniqueness of the equilibrium
probability gives the assertion. Its continuation law from \(r\)
has a positive density \(g_r^q\) relative to \(\lambda_q\), with
bounded Hölder norm, bounded below away from zero. To verify
this directly, products of the \(p_s^q\)'s for two initial
histories have log ratio whose tail after \(n\) terms is
\(O(\vartheta^n)\) by geometric variations, uniformly for
some \(\vartheta<1\). Divide the product from \(r\) by its
average over the stationary history law. The resulting cylinder
likelihoods converge uniformly at this rate to the required
density. Its variation at common depth \(n\) has this same bound.

Likewise
\[
       B_{p,p_0}(x)=\lim_n W_{x|_n}(p)/W_{x|_n}(p_0)
\]
exists, is uniformly positive and bounded and has geometric
variations, by summing log-width changes along the two initial
histories. Define
\[
   A_{q,p}(x)=e_q(p_0)g^q_{p_0}(x)
                  g^\nu_{p_0}(x)^{-q} B_{p,p_0}(x)^{1-q},
   \qquad B_q(r)=1/e_q(r),\qquad
         m_q=\int B_q(r)\,d\lambda_q^{\rm rev}(r).
\]
Here the superscript denotes reversal, equivalently the stationary
past law. The bounded Hölder norms and reciprocal bounds are
uniform on \(Q\) by the transfer gap and the variation estimates
already used for (PS19). Multiplying the normalized transitions
now gives the precise factorization for \(x\in[w]\),
\[
 \frac{e^{-nL(q)}\nu[w]^q W_w(p)^{1-q}}{\lambda_q[w]}
   =A_{q,p}(x)\,B_q(\bar w p_0)+O(\vartheta^n).                  \tag{LB5}
\]
In fact the exact identity before approximation uses the three
finite-word likelihoods in place of their limits in \(A_{q,p}\).
This keeps both endpoint corrections. A bounded Gibbs comparison
alone gives no limiting coefficient.

## 6. The exact geometric partition sum to bounded and smaller error

Define the step function
\[
       U_n(q,y)=e^{-nL(q)}\mathcal Z_n(q,y).
\]
On the countable set of hull endpoints we may fix either
half-open convention for integration. Put
\[
         U(q,\cdot)\,dy=m_q (T_p)_*(A_{q,p}\lambda_q).
\]
This density exists by §3, is comparable to the density in
(PS19), and has positive dyadic approximation order uniformly.

**Theorem LA.** For some \(c,C>0\) one has
\[
                 \|U_n(q,\cdot)-U(q,\cdot)\|_1\le C e^{-cn}
                              \qquad(q\in Q).                    \tag{LB6}
\]
For almost every sampled scalar \(y\) there is a strictly positive
real analytic function \(A_y(q)\) on \(q_-<q<1\). For every
compact subinterval of that range there is a complex neighborhood
on which
\[
                    U_n(q,y)=A_y(q)+O_y(e^{-c n}) .             \tag{LB7}
\]
The exponent may depend on the subinterval. The conclusion holds
simultaneously over all those orders. It holds for length-typical
points as well. At the singular samples \(A_y(q)\) means the
limiting trace given by (LB7). No arbitrary Lebesgue version of
a density is used.

**Proof of (LB6).** By (LB5) the original step function is
the density obtained by placing mass
\[
         e^{-nL(q)}\nu[w]^q W_w(p)^{1-q}
\]
uniformly on each depth-\(n\) hull and summing. At a coarse
dyadic level \(j_0=\lfloor n/10\rfloor\), its cell masses differ
from those of \(U\,dy\) by exponentially little in total
variation. To see this first group the masses by length-\(\lfloor
n/3\rfloor\) prefixes. Freeze the first endpoint factor of
(LB5) there and the last one on the final \(\lfloor n/3\rfloor\)
letters, incurring exponentially small total error. Relative
mixing across the free middle gives the normalized marginal
on the first prefixes, up to exponentially small total variation,
with weights \(m_q\int_{[v]}A_{q,p}\,d\lambda_q\). The mixing
used here is uniform on \(Q\). The normalized transfer kernel
has a uniform gap on its Hölder space, and conditional future
densities after an arbitrary word have uniformly bounded Hölder
norms by the same geometric variation estimate as in §5.
All locations from one such prefix are within \(0.51^{\lfloor
n/3\rfloor}\). Ambiguous coarse cells therefore cost at most
\(C2^{j_0}(0.51^{\lfloor n/3\rfloor})^{0.9}\) by the near-one
interval bound and the bounded endpoint factors.

It remains to control the fine part of \(U_n\). Take
\(r=\lfloor\beta n\rfloor\) with \(\beta>0\) small.
Freeze both factors in (LB5) on the first and last \(r\)
symbols and denote their product by \(B_r(w)\). Replace the
uniform filling by the continuation multiplier \(H_r(w,z)\)
of (LB4). This gives the projection of
\[
                         B_r(w)H_r(w,z)\,\lambda_q(d(wz)).
\]
Its total variation distance from \(U_n\,dy\) is
\(O(e^{-c'r})\), by (LB4), (LB5) and the uniform geometric
variations. The multiplier is bounded by \(C e^{Cr}\) and
depends on at most \(3r\) prescribed signs. Choose \(\beta\)
so small that \(3r\le\delta j_0\) and \(e^{Cr}e^{-c j_0}\)
is exponentially small for the constants of (LB3).
Consequently its density is exponentially close in \(L^1\)
to its level-\(j_0\) averages. The approximation in total
variation yields the same assertion for \(U_n\). Together
with the coarse comparison and the positive approximation
order of \(U\) this proves (LB6).

### A singular trace and analytic extension

We record a convenient transfer estimate for this argument.
A step function \(F\ge0\) on at most \(m\) intervals satisfies
\[
           \int F\,d\rho
                \le C_\rho\|F\|_1^d(m\|F\|_\infty)^{1-d}         \tag{LB8}
\]
whenever \(\rho(I)\le C_\rho |I|^d\), \(0<d<1\).
Indeed sum the constant heights times \(|I|^d\) and apply
Hölder. Endpoints have zero mass. This applies to suprema over
\(q\) when the step partition is independent of the order.

Take a slightly larger compact interval \(Q'\subset(q_-,1)\)
containing \(Q\) in its interior. The real derivatives satisfy
\[
                 |\partial_q U_n(q,y)|\le C n U_n(q,y)
\]
termwise on \(Q'\). The integrals are uniformly bounded by
(LB5). A net of mesh \(1/n\) and the derivative inequality
therefore give \(\|\sup_{Q'}U_n\|_1\le C(1+n)\).
Use the exponential approximation (LB6) on a finer net of
mesh \(e^{-b n}\) with \(b>0\) smaller than its exponent.
Interpolation by the derivative bound shows that
\[
               \left\|\sup_{q\in Q'}
                       |U_{n+1}(q,\cdot)-U_n(q,\cdot)|\right\|_1
                                                        \le C e^{-c'n}.
\]
The supremum is bounded by \(e^{Cn}\) and constant on at most
\(C2^n\) intervals, since the hull endpoints are fixed in \(q\).
Use (LB8) with \(d\) close enough to one, then Markov's
inequality and summation. By the countable Frostman carriers
of the singular law in PS §6 this proves exponential convergence
uniformly on \(Q'\) at almost every sampled point.

The limit has a positive minimum there. Indeed (LB6) and the
small-density length bound (PS19) for \(U\) show that
\(|\{U_n(q,\cdot)<2e^{-\eta n}\}\cap[0,1]|\le C e^{-c_\eta n}\)
for all sufficiently small fixed \(\eta>0\).
A net of mesh \(c/n\), with sufficiently small \(c\), detects
any \(U_n\) below \(e^{-\eta n}\) at some order by the real
derivative estimate. The union of bad sets is still exponentially
small in length and a union of \(O(2^n)\) intervals. Use (LB8)
for its indicator with \(d\) closer to one as required.
Choose \(\eta\) below the already established pointwise
convergence exponent. At a sufficiently large fixed level the
minimum then exceeds twice the uniform remaining error.

For each \(y\) the difference \(U_{n+1}-U_n\) is analytic on
a common complex neighborhood of \(Q'\) by analyticity of the
pressure, using real logarithms of the positive \(c_w\).
Its modulus there is at most \(C e^{Cn}\). On the real
diameter of each sufficiently small disk centered in \(Q\)
it is at most \(C_y e^{-c'n}\) after decreasing \(c'\).
The subharmonic bound for its logarithm on each half disk gives
an exponentially decreasing bound also on a smaller disk.
Indeed near the center the harmonic measure of the semicircle
is uniformly small, by scaling and continuity with zero boundary
value on the interior of the diameter. Choose it less than
\(c'/(2(C+c'))\). Take a finite cover by smaller disks and
sum the differences there. This proves (LB7), with the same
convergence for every fixed derivative on a smaller neighborhood
by Cauchy. Exhaust the real order interval by countably many
compact subintervals. This completes LA.

## 7. Frequencies away from the real axis

The exponential amplitude extends to a nonlattice estimate.
For compact \(Q\subset(q_-,1)\) and fixed \(0<t_0<T\), almost
every sampled \(y\) satisfies
\[
    \sup_{q\in Q,\ t_0\le|t|\le T}
       \left|e^{-nL(q)}\mathcal Z_n(q+it,y)\right|
                                                \le C_y e^{-cn} .\tag{LB9}
\]
This concerns a bounded range of frequencies, and does not
presume convergence of a discrete distribution to a Gaussian
in total variation.

### Marking the cost in the sparse estimate

In (LB3) we may multiply the input by
\[
                       e^{itR_n}=e^{it\log c_{Z_n}},
                              \qquad |t|\le T,                  \tag{LB10}
\]
for any \(n\), with constants allowed to depend on \(T\).
Here \(R_n\) is always computed with the **original** input
likelihood. To verify the assigned part of the proof of LM,
group components by their exact cut length \(l\). For \(n\le l\)
this is just a component weight. Otherwise separate the first
\(l\) signs. The remaining factor is the phase with log
conditional mass under \(\nu\) minus log relative width, through
\(n-l\) further signs. On a parameter cluster in (AC2) the
conditional laws change in log likelihood by \(O_\epsilon(T_1^{-0.2})\)
where \(T_1=2^k\) is the frequency scale **there**, by the
common terminal digits. All descendant log widths change by
\(O_\epsilon(T_1^{-a})\) for that proof's exponent \(a\), by the
summable Lipschitz estimate after (F29). Freeze these parameters,
with the same \(O_{\epsilon,T}(T_1^{-0.2})\) error as in (AC2).

Inside its depth-\(d\) future box \(U\), an initial portion of
the remaining mark is a scalar of modulus one depending on \(U\).
If more signs enter the mark, the suffix multiplier is again
of the same form by the conditional product identity. Freeze
its starting states on the last third of \(U\) when conditioning
on the two ends. The likelihood and width errors are geometric
in that number of signs, uniformly even at unbounded residual
horizons. This leaves one common bounded tail multiplier for
the unit-interval transform estimate of (AC4). The phase
depending only on \(U\) has no effect on the squared norm.
Thus the free middle is still used without any conditioning on
its cost. Together with the three mask positions of §3 these
are all the changes to (AC2). The remaining steps of (LB3)
bound positive events by the unweighted input and apply unchanged.

### A contracting operator for the last part of a word

In the infinite history space write
\[
 d_s(r)=\log(\nu_r[s]/W_s(r)),\qquad
 (\mathcal L_{q,t}F)(r)=\sum_s p_s^q(r)e^{it d_s(r)}F(sr).
\]
Choose a common symbolic scale \(\theta^l\), \(0<\theta<1\),
at \(l\) common signs, with respect to which all the functions
\(\log p_s^q,d_s\) are uniformly Lipschitz. For \(q\in Q\),
\(t_0\le|t|\le T\),
\[
        \|\mathcal L_{q,t}^mF\|_\infty
           \le C e^{-cm}(\|F\|_\infty+\operatorname{Lip}F).       \tag{LB11}
\]
We include the argument ensuring a genuine exponential
contraction at a fixed nonzero strength.

First the elementary product estimate over identical continuation
words gives
\[
 \operatorname{Lip}(\mathcal L_{q,t}^m F)
       \le C_T\|F\|_\infty+\theta^m\operatorname{Lip}F ,
\]
using summed variations in the product weights and phase.
Use the norm \(\max(\|F\|_\infty,\eta\operatorname{Lip} F)\)
with \(\eta C_T<1/4\). On its unit ball we obtain a uniform
supremum contraction for a sufficiently large fixed \(m\).
In fact condition on all but a block of length
\(\lceil C_*\log_2 H\rceil\) in the middle third of the word,
for a fixed large \(H\). The cumulative phase divided by \(t\)
is
\[
      -m\log2+3\log N_1(w)-\log N_2(w)+e(w,r),
\]
where the error oscillates by \(O_\epsilon(0.51^{\lfloor m/3\rfloor})\)
under the variation of the block, by the endpoint calculation
before (F92). The estimate (F11) with mixed coefficient 3
applies to this block under the tilted kernel, by the same
input checks as for (PS20). Hence intervals of length \(1/H\)
have conditional probability \(O_{\epsilon,Q}(1/H)\) for large
\(m\). The range of the costs over the block has length
\(O_{\epsilon,Q}(1+\log H)\). As in (F92), choose \(H\) so
large that at most half the mass lies within \(1/H\) of any
translate of \((2\pi/|t|)\mathbb Z\), uniformly over the band.
This leaves an absolute-value gap from one in the conditional
mean phase, depending only on the fixed experiment and band.
The terminal \(F(\bar w r)\) varies by
\(O(\eta^{-1}\theta^{\lfloor m/3\rfloor})\) under the same change.
Choose \(m\) so large that this error is less than half the
gap and \(\theta^m<1/4\). This is strict contraction in the
chosen norm. Iteration proves (LB11).

### Proof of (LB9)

The dyadic fine part of the displayed function in (LB9) has
exponentially small \(L^1\) norm outside its level-\(j_0\)
averages, with \(j_0=\lfloor n/10\rfloor\). More precisely,
the difference from the averages has that bound. This is the
fine-part argument of (LB6) with the factor (LB10) retained.
The uniform filling approximation is in total variation per
word, hence valid for these complex phases.

For the coarse averages use the exact cylinder expression in
the proof of (LB5) written under the transition probabilities
from \(p_0\). The additional phase is the product of
\[
              \exp\left(it\sum_{i=1}^n
                            d_{w_i}(\overline{w_{<i}}p_0)\right)
\]
and an initial factor
\[
    \left(\frac{\nu[w]}{\nu_{p_0}[w]}
                            \frac{W_w(p_0)}{W_w(p)}\right)^{it}.
\]
All left endpoint factors, including this one, admit freezing on
the first \(\lfloor n/3\rfloor\) letters with exponentially small
error, uniformly in the band. The remaining right factor is
\(B_q(\bar w p_0)\) from (LB5). Apply (LB11) on the remaining
two thirds with this Lipschitz terminal function. The sum of
the absolute masses of the initial groups is exponentially small.
Replacing those groups by cell groups still costs exponentially
little by the boundary-strip calculation in §6, using positive
domination by \(U_n(q,\cdot)\). Thus the full \(L^1\) norm
is exponentially small uniformly on the indicated compact
parameter set.

The absolute first derivatives in both \(q,t\) are at most
\(Cn U_n(q,\cdot)\). A two-dimensional exponential net with
sufficiently small exponent and the interpolation estimate of
§6 give the same conclusion for the supremum, decreasing the
exponent. Apply (LB8) to this supremum, which again has at
most \(C2^n\) intervals and a bound \(e^{Cn}\), then use
summation as in (LB7). This proves (LB9), simultaneously over
a countable exhaustion of the real parameter and frequency
ranges.

## 8. Exact counts on logarithmic scales

For every interior order define the probability on genuinely
realized depth-\(n\) words by
\[
   \pi_{n,q,y}(w)=c_w^q/\mathcal Z_n(q,y),\qquad
                       w\in\mathcal W_n(y).
\]
This probability uses the exact hulls and the indicated geometric
weights. It is distinct from a finite-cell posterior. Put
\[
        X_n=\log c_w,\quad \sigma_q^2=L''(q)>0,\quad
        \alpha=-L'(q),\quad D(q)=L(q)-qL'(q).
\]
Strict positivity of the variance on this range follows from
the uniform expansion before (PS24). Use \(\varphi,\Phi\)
for the standard normal density and distribution function.

**Theorem LC.** On the same full set of scalars as (LB7) and
(LB9), uniformly for \(q\) on compact interior subintervals,
\[
 \begin{split}
   \#\mathcal W_n(y)&=A_y(0)e^{nL(0)}(1+O_y(e^{-cn})),\\
   H(\pi_{n,q,y})&=nD(q)+\log A_y(q)-q(\log A_y)'(q)
                                                  +O_y(e^{-cn}).
 \end{split}                                                     \tag{LB11a}
\]
For a bounded nondegenerate interval \(I\), with either endpoint
convention, and any \(a_n=O(\sqrt n)\), the number of histories
counted by their distinct \(n\)-prefixes at the indicated costs is
\[
 \begin{split}
 &\#\left\{w\in\mathcal W_n(y):
                 -\log c_w\in n\alpha+a_n+I\right\}\\
 &\qquad=
       \frac{A_y(q)e^{nD(q)+q a_n}}{\sigma_q\sqrt n}
           \varphi\left(\frac{a_n}{\sigma_q\sqrt n}\right)
                     \left(\int_I e^{q z}\,dz+o_y(1)\right).
 \end{split}                                                     \tag{LB12}
\]
For example at \(a_n=b\log n+c\) the polynomial factor is
\(n^{qb-1/2}\). The \(-1/2\) is the cost of confining the
geometric log weight to an interval of fixed length. All
fixed-order cumulants of \(X_n\) equal the corresponding
derivatives of \(nL(q)+\log A_y(q)\) up to exponentially small
errors. These statements concern fixed interior orders. The
estimates have no prescribed uniformity as \(q\) approaches
either endpoint.

**Proof.** The moment generating function of \(X_n\) is
\(\mathcal Z_n(q+z,y)/\mathcal Z_n(q,y)\). By (LB7) it is
nonzero on a fixed small disk for large \(n\), shrinking around
each compact real parameter range using positivity of \(A_y\).
The cumulant and entropy formulas follow by differentiating the
logarithm. Put \(B_n=-X_n-n\alpha\). For any bounded interval
\(I\) we claim the local statement
\[
 \sup_{u\in\mathbb R}
 \left|\sqrt n\,\pi_{n,q,y}\{B_n\in u+I\}
          -\frac{|I|}{\sigma_q}
                      \varphi\left(\frac{u}{\sigma_q\sqrt n}\right)
 \right|\longrightarrow0 .                                    \tag{LB13}
\]
For a fixed Schwartz test \(f\) with compactly supported Fourier
transform, the counterpart with \(f(B_n-u)\) and \(\int f\)
follows by Fourier inversion. On a small fixed neighborhood of
zero, (LB7) bounds the centered characteristic function by
\(C_y e^{-cnt^2}\), and at \(t=z/\sqrt n\) it converges to
\(e^{-\sigma_q^2 z^2/2}\) uniformly on compact \(z\)-ranges, by
Taylor expansion. Away from zero within the fixed band use
(LB9). Convergence in the frequency integral is in \(L^1\)
after the square-root rescaling, hence uniform in \(u\).

To pass to intervals, majorize an interval of length \(\delta\)
by a translated and dilated nonnegative band-limited Schwartz
majorant of integral \(C\delta\), constructed from the square
of a function nonzero near the origin. The limiting upper bound
for its probability times \(\sqrt n\) is \(C'\delta\), uniformly
in position for each fixed \(\delta>0\). Convolve \(1_I\) with
a nonnegative Schwartz probability kernel of scale \(\delta\)
and compact Fourier support. The difference is bounded at
distance \(r\) from the two endpoints by \(C(1+r/\delta)^{-3}\).
Use successive \(\delta\)-intervals and the preceding uniform
bound to get total limiting error \(O(\delta)\) after scaling.
The convolution is an admissible band-limited test, and
\(\delta\downarrow0\) gives (LB13), including
\[
                   \sup_x\sqrt n\,\pi_{n,q,y}(X_n=x)=o(1).
\]
Approximation by steps also gives (LB13) for bounded piecewise
continuous weights on a bounded interval, uniformly for an
equicontinuous family on its pieces. To count unweighted words
multiply the probability of each by
\(\mathcal Z_n(q,y)e^{q(n\alpha+a_n+z)}\) at \(B_n=a_n+z\).
Use (LB7) and (LB13) with weight \(e^{qz}\). This proves (LB12).

### The smallest list at a fixed geometric mass

Let \(0<\beta<1\), \(z_\beta=\Phi^{-1}(\beta)\), and denote by
\(M_n(q,y;\beta)\) the smallest cardinality carrying probability
at least \(\beta\) in this geometric distribution. For fixed
\(q\ne0\) in the interior,
\[
 \begin{split}
 \log M_n(q,y;\beta)
  ={}& nD(q)+|q|\sigma_q\sqrt n\,z_\beta-\tfrac12\log n\\
     &+\log A_y(q)-q(\log A_y)'(q)
       -\frac{q L'''(q)}{6\sigma_q^2}(z_\beta^2-1)
       +\log\frac{\varphi(z_\beta)}{|q|\sigma_q}+o_y(1).
 \end{split}                                                     \tag{LB14}
\]
At \(q=0\) the list size is simply
\(\lceil\beta\,\#\mathcal W_n(y)\rceil\).

Here are details of the accuracy needed for the constant term.
Put \(Y=(X_n-nL'(q))/(\sigma_q\sqrt n)\) and
\[
          b(x)=\frac{(\log A_y)'(q)}{\sigma_q}
                    +\frac{L'''(q)}{6\sigma_q^3}(x^2-1).
\]
Uniformly in \(x\), the distribution function of \(Y\) is
\[
                  \Phi(x)-n^{-1/2}b(x)\varphi(x)+o_y(n^{-1/2}).
                                                                  \tag{LB15}
\]
For any fixed \(T\), the integral through \(|t|\le T\sqrt n\)
of the absolute characteristic-function difference from the
signed approximation in (LB15), divided by \(|t|\), is
\(O_y(1/n)+O_{T,y}(e^{-cn})\). On \(|t|\le n^{1/12}\), expand
the analytic formula of (LB7) through the cubic term. The
retained transform is
\[
 e^{-t^2/2}\left[1+n^{-1/2}\left(
     \frac{(\log A_y)'(q)}{\sigma_q}it+
       \frac{L'''(q)}{6\sigma_q^3}(it)^3\right)\right].
\]
The integrated Taylor error follows from
\(C_y[n^{-1}(t^2+t^4+t^6)+e^{-cn}|t|]e^{-c' t^2}\), including
the exponentially small derivative error at zero. On the remaining part through
a small multiple of \(\sqrt n\) use the Gaussian bound above
(the error there is \(O_y(e^{-c n^{1/6}})\), absorbed in
\(O_y(1/n)\)). Then use (LB9).

For completeness the smoothing step needs only monotonicity
of the true distribution function \(F\) and a uniformly Lipschitz
approximant \(G\) of equal total mass. Convolve \(F-G\) with
a nonnegative probability kernel of bandwidth \(T\sqrt n\),
whose mass outside a fixed multiple of \(1/(T\sqrt n)\) is less
than \(1/4\). The uniform smoothed error is at most a constant
times the indicated Fourier integral. At a nearly extremal
positive error, shift the center to the right by that multiple,
on the central kernel interval monotonicity loses at most
\(O(1/(T\sqrt n))\) against the original error. Off that
interval use minus the uniform norm. The opposite shift does
the same for a negative error. This bounds the uniform error
by a fixed multiple of the smoothed one plus \(C/(T\sqrt n)\).
Send \(n\to\infty\), then \(T\to\infty\), proving (LB15).

The sampled information \(\mathcal I=-\log\pi_{n,q,y}(w)\)
is \(\log\mathcal Z_n-qX_n\). Its \(\beta\)-quantile \(l_\beta\)
therefore satisfies
\[
 l_\beta=nD(q)+\log A_y(q)+|q|\sigma_q\sqrt n\,z_\beta
                              -q\sigma_q b(z_\beta)+o_y(1).
\]
This follows by substituting levels on each side with an
arbitrarily small fixed additive perturbation, using (LB15)
and the uniform \(o(n^{-1/2})\) atom estimate. The direction
of the order reversal for \(q>0\) is accounted for by the sign
of \(q\). Now
\[
 \#\{w:\mathcal I(w)\le l_\beta\}
       =e^{l_\beta}\mathbb E_{\pi_{n,q,y}}
            [e^{\mathcal I-l_\beta}1_{\{\mathcal I\le l_\beta\}}].
\]
On any bounded interval of \(\mathcal I-l_\beta\) use (LB13)
under the affine change of scale \(|q|\). The negative tail
is summable using the uniform unit-interval bound there and
the exponential weight. The expectation is therefore
\((\varphi(z_\beta)/(|q|\sigma_q)+o_y(1))/\sqrt n\).
The possibly unused part of the tie at \(l_\beta\) is
\(o_y(e^{l_\beta}/\sqrt n)\) by the atom bound. This proves
(LB14).

## 9. The exact Gibbs weight induced by counting, and a marked transfer

A finite conditional history for the input will be denoted by
\(a\), independently of the measurement chart \(p\). Write
\[
    \nu_a[w]=\nu[aw]/\nu[a],\qquad
    c_{a,p}(w)=\nu_a[w]/W_w(p).
\]
For infinite \(a\) take the conditional input with that reversed
history. Equivalently the initial line state used for the
likelihood is indexed by \(\bar a\) for a finite chronological
word and by the given reversed history at infinity. For the
empty word the likelihood is the original one. Let
\(U^{a,p}_n(q,y)\) and \(A_{a,p}(q,y)\) denote (LB7) with
these costs. The same estimates hold uniformly in these new
parameters for the Lebesgue \(L^1\) assertions. In (LB5) one
multiplies the initial factor by \(g_{\bar a}^\nu(x)^q\), and
this has uniform variations and reciprocal bounds. In (LB10)
the likelihood after a cut now starts from the preceding
history \(a\) followed by the cut word. Its variations after
common terminal digits satisfy the same estimates. The boundary
correction in the proof of (LB9) includes the new factor with
complex order \(q+it\), again with the same bounds.

There is a single full set of root values on which every
descendant \((aw,\bar w p,y_w)\), \(y_w=(y-a_w)/W_w\in[0,1]\),
has (LB7)–(LB9) for every indicated order. Indeed a pushforward
of a restricted Frostman carrier into any one descendant
retains its exponent, as in §1. There are only countably many
words. On this set define
\[
   \mathsf P_{q,y}[w]=
      e^{-nL(q)}c_w^q\,
              \frac{A_{w,\bar w p}(q,y_w)}{A_{\varnothing,p}(q,y)}
                                 \quad(w\in\mathcal W_n(y)),     \tag{LB16}
\]
with zero on the other words. This defines a probability on the
exact fiber. For each \(w\) its value is the limit of the
probability of that prefix under the geometric distributions
at larger depths by (LB7) and the exact factorization
\[
       c_{a,p}(wu)=c_{a,p}(w)c_{aw,\bar w p}(u).
\]
All feasible cylinders have positive probability. In fact the
depth-\(n\) geometric laws with any choice of extensions converge
weakly to this unique probability. At \(q=0\) this is the limit
of counting realized words uniformly. It need not be the
original stationary posterior.

### Terminal marks

We give a transfer result for the random boundary factor in
(LB16). For a real interior order \(q\) and a complex \(z\) in
a small strip about \(\Re z=1\), define
\[
 \begin{split}
 M_{r}(q,z)&=\int_0^1 A_{r,r}(q,u)^z\,du
                        \quad(r\text{ an infinite history}),\\
 C(s;q,z)&=\frac1{m_s}\int B_s(r)M_r(q,z)
                                         \,d\lambda_s^{\rm rev}(r),\\
 V_n(s;q,z,y)&=e^{-nL(s)}
      \sum_{w\in\mathcal W_n(y)}
                  c_w^s A_{w,\bar w p}(q,y_w)^z .
 \end{split}                                                      \tag{LB17}
\]
Initially \(s\) is real and interior. Powers use the logarithm
of a positive number, with zero assigned at null densities.
At \(z=0\) the finite sum without its terminal factor is already
(LB7). For fixed \(q\), after decreasing the strip width,
\[
          V_n(s;q,z,y)= C(s;q,z)A_{\varnothing,p}(s,y)
                                          +O_y(e^{-cn})         \tag{LB18}
\]
uniformly on complex neighborhoods of compact real interior
\(s\)-intervals and on compact \(z\) rectangles within that strip.
The right hand side denotes the analytic continuation from
real \(s\). For every bounded band \(t_0\le|t|\le T\), replacing
\(c_w^s\) by \(c_w^{s+it}\) while keeping the normalization
\(e^{-nL(s)}\), \(s\) real, gives \(O_y(e^{-cn})\). These
conclusions hold on a full set of sampled scalar values for
each fixed interior \(q\).

Here \(C(q;q,1)=1\). Indeed with \(p_0=r\) in (LB5), the initial
factor for conditional input and measurement history both \(r\)
is \(e_q(r)g_r^q\), so \(M_r(q,1)=m_q e_q(r)\), proving the
assertion. The proof of (LB18) must account for possible large
terminal factors on the singular carrier. Uniform estimates
with respect to length alone do not justify substituting a
random descendant value there.

### Approximation of a terminal factor

Write \(H_l^{a,p}(q,z,u)=U_l^{a,p}(q,u)^z\) on the unit interval
and zero outside. By (LB6), the \(L^1\) norms of the successive
differences of \(U_l\) decay exponentially and their suprema
are \(O(e^{Cl})\). Interpolation gives exponential convergence
in some \(L^{1+\eta}\), uniformly over \(a,p\). For sufficiently
small fixed \(\eta_1>0\) and bounded \(|\Im z|\), it follows that
\[
 \int\left|H_l^{a,p}(q,z,u)-A_{a,p}(q,u)^z\right|\,du
                                      \le C e^{-c l},
                     \qquad |\Re z-1|\le\eta_1 .               \tag{LB19}
\]
For instance split at a large height \(e^{\delta l}\) using
the \(1+\eta\) moments above and \(\eta_1<\eta/2\). Below that
height the power map has a uniform \(1/2\)-Hölder bound with
constant \(C e^{2\delta l}\), by integrating the derivative of
\(x^z\). Take \(\delta\) sufficiently small. This proves (LB19)
also with the supremum over the indicated \(z\) range inside
the integral, since the same pointwise bounds dominate that
supremum. Consequently (LB8) applied to the successive step
differences gives
\[
    \int\sup_z |H_l^{a,p}(q,z,u)-A_{a,p}(q,u)^z|\,d\rho(u)
                                \le C C_\rho e^{-c' l}          \tag{LB20}
\]
for \(d\) close enough to one. This uses the trace of (LB7)
at almost every \(u\) for such carriers, obtained there directly
from (LB8). The required \(d\) can be chosen independently of
\(a,p\).

The total integral of the terminal mark, as a function of the
two histories, has uniform geometric variations. If both states
agree through \(r\) signs, the logarithms of all word costs
differ by \(O(\vartheta^r)\) by the likelihood and width
variation bounds. Endpoints of length-\(l\) hulls move by
\(O(\vartheta^r)\). Off intervals of this radius around the
at most \(2^{l+1}\) endpoints, the step weights differ in
absolute value by \(O(e^{Cl}\vartheta^r)\), and on the excluded
intervals they are bounded by \(O(e^{Cl})\). The same reasoning
for the \(z\)-powers uses the \(1/2\)-Hölder estimate in
(LB19). Taking \(l\) a sufficiently small multiple of \(r\)
and using (LB19) proves the geometric variation. In particular
\(M_r(q,z)\) as a function of the infinite history has a
Hölder bound for a common symbolic metric, so (LB11) applies
after enlarging \(\theta<1\) if needed.

### Proof of the marked transfer

Take \(l=\lfloor\delta_1 n\rfloor\) and replace the terminal
factor in (LB17) by \(H_l^{w,\bar w p}(q,z,y_w)\). First work
with length. At the coarse level \(j_0=\lfloor n/10\rfloor\)
the proof of (LB6) applies with an additional final factor
\(M_{\bar w p_0}(q,z)\). Indeed the mass integral of each
terminal function is this factor up to \(O(e^{-c l}+e^{-cn})\)
by (LB19) and the variation just proved, since the two actual
starting states have the last \(n\) letters in common with
\(\bar w p_0\). All absolute mass integrals are bounded.
Replacing the final factor \(B_s\) by \(B_s M_\cdot(q,z)\)
in that proof changes the limiting density precisely by
\(C(s;q,z)\). For the additional frequency \(t\) the same
replacement in (LB11) proves exponential decay of the coarse
averages. These estimates require only real \(s\).

For the fine part take \(r=\lfloor\delta_2 n\rfloor\), with
\(\delta_2\) small and then \(\delta_1\) much smaller. As in
§6 freeze the two endpoint factors at \(r\) and use (LB4),
then multiply by the appropriate terminal step function at the
continuation's normalized output. The total errors are at most
\(C e^{C l-c r}\), since this step function is bounded by
\(C e^{C l}\). It too can be frozen on the last \(r\) letters
of the earlier word and first \(r\) letters of the continuation.
Indeed use reference preceding states determined by that suffix
and a fixed completion of the new prefix. The argument moves
by \(O(0.52^r)\), as do the at most \(2^{l+1}\) endpoints in
the terminal step function. The union of boundary neighborhoods
costs \(O(2^l 0.52^r+e^{-c r})\) **under the replacement
measure** by (LB4) for the whole union. Off those neighborhoods
use the bound on the changes of the individual \(z\)-powers
just proved. Thus the combined multiplier after freezing has
supremum \(O(e^{C r})\), depends on at most \(3r\) symbols, and
has exponentially small integrated error. Apply (LB3), or its
version with (LB10), fixing \(\delta_2\) sufficiently small and
then \(\delta_1\) sufficiently small for all the preceding
errors. The limit density on the right of (LB18) has the same
positive dyadic approximation order as in §6. This proves the
exponential \(L^1\) convergence of the terminal **step**
expressions, with the nonzero band version converging to zero.

To pass to the sample \(y\), compare the step expressions with
\(C(s;q,z)U_n(s,y)\), also a step function, or with zero on
the frequency band. The coefficient \(C\) is locally Lipschitz
in real \(s\) and in \(z\), by the transfer gap for \(B_s\)
and \(\lambda_s^{\rm rev}\) and the uniform Hölder estimate
for \(M_\cdot(q,z)\) on a slightly enlarged rectangle. For
\(z\)-derivatives one may use Cauchy's formula on that rectangle.
The real parameter interpolation of these comparisons has only
polynomial integrated cost. In fact all absolute first derivatives
in \(s,t,\Re z,\Im z\) of the finite step expressions are
dominated by \(C(n+l)\) times their positive sums with
\(\sup_z|H_l|\) as final factor, since every positive \(U_l\)
has log of absolute value \(O(1+l)\) by bounded one-step costs.
The \(L^1\) norms of these positive sums are uniformly bounded
at each real \(s\) by (LB19) and (LB5), and taking the supremum
in \(s\) costs only \(O(1+n)\) by a \(1/n\) net. The same
argument applies to \(C U_n\). Hence an exponential net with
sufficiently small exponent gives exponentially small \(L^1\)
norm of the uniform difference. Apply (LB8) with at most
\(C2^{n+l}\) intervals and supremum \(e^{C(n+l)}\).

Finally (LB20) bounds the cost of returning to the actual
terminal trace on a Frostman carrier by
\[
 C C_\rho (1+n) e^{-c l}(0.49)^{-(1-d)n}.
\]
Indeed integrate after the affine change to the descendant
chart and use \(\sum_w e^{-nL(s)}c_w^s W_w\le C\), allowing
the \(O(1+n)\) supremum cost in \(s\). This exponent is negative
after taking \(d\) sufficiently close to one. Markov and summation
prove (LB18) and the band estimate on the real \(s\)-interval.

For complex \(s\) extend \(B_s,\lambda_s^{\rm rev},m_s\) by
the same analytic perturbation as in (PS24), using a Hölder
space with the common variation rate for \(M_\cdot\). On this
space \(M_\cdot(q,z)\) is holomorphic in \(z\) inside the
rectangle by its uniformly bounded extensions on larger rectangles
and Cauchy's formula. For real \(s\) the positive sums with
terminal powers \(1\pm\eta_1\) are bounded at the sampled \(y\)
by (LB18), choosing slightly smaller \(\eta_1\) if needed.
They dominate the complex-\(s\) sums in modulus up to a factor
\(C e^{Cn}\) from the pressure. Thus the half-disk argument
of §6 gives the claimed extension in \(s\), uniformly over \(z\).
This finishes the proof.

## 10. A nonzero terminal variation constant

The finite Gibbs weights and their exact lift have the same
large-scale entropy but retain a strictly positive discrepancy.
This constant is for the two geometric protocols at a common
depth. The separate total variation question about a block
of the actual sampled signs in (PS8) uses a different pair of
probabilities.

Let \(r\) have law \(B_q(r)\,d\lambda_q^{\rm rev}(r)/m_q\).
Independently let \(U\) be uniform on \([0,1]\), and set
\[
                         Z=A_{r,r}(q,U).
\]
These densities are evaluated at length points and can be
defined measurably by the limit of their finite sums. Then
\(Z>0\) almost surely, \(\mathbb E Z=1\), and
\[
   \boxed{\displaystyle
    \operatorname{TV}\left(\mathsf P_{q,y}|_n,\pi_{n,q,y}\right)
            \longrightarrow \tfrac12\mathbb E|Z-1|
                                      \ \in (0,1).}             \tag{LB21}
\]
Here the distance is half the sum of absolute differences.
The limit is independent of the measured sample and initial
chart, at a fixed interior \(q\). The vertical bar denotes
restriction to the first \(n\) symbols.

**Proof.** Under \(\pi_{n,q,y}\), put
\(Z_n=A_{w,\bar w p}(q,y_w)\). The likelihood ratio of the
first law to the second in (LB21) is precisely
\[
                   Z_n\, U_n(q,y)/A_{\varnothing,p}(q,y).
\]
For \(\Re z\) in a neighborhood of one and any bounded
imaginary range, (LB18) gives
\[
   \mathbb E_{\pi_{n,q,y}} Z_n^z
                    \longrightarrow C(q;q,z)=\mathbb E Z^z .
\]
The laws of \(\log Z_n\) weighted by \(Z_n\) and normalized
therefore converge weakly to the analogous law for \(Z\), by
characteristic functions. The ordinary nonnegative laws are
tight by their bounded first moments. Any subsequential weak
limit agrees with the law of \(Z\) on the open positive line
by testing compactly supported functions there and undoing
the weight. That law has total mass one on this line by the
strict positivity of the densities. Thus \(Z_n\) converges in
law to \(Z\), and its first moments are uniformly integrable
by the estimate above with \(z>1\). This proves the formula.

If \(Z=1\) almost surely, the densities \(A_{r,r}(q,\cdot)\)
would be almost everywhere one for stationary almost every
history. The same would hold for both \(sr\) at almost every
such history by positivity of the transitions. But the exact
one-step recursion of the sums then requires
\[
      1=e^{-L(q)}\sum_{s:\, y\in T_r([s])}
                    (\nu_r[s]/W_s(r))^q
\]
almost everywhere. Each child has a nontrivial exclusive
interval near its outer endpoint, forcing each coefficient
to be one. There are histories of positive stationary probability
with an open overlap, giving a contradiction. Indeed if the
child lengths summed to one almost surely, continuity and full
support in history space would give that equality everywhere
on infinite histories (the children cover the interval).
The sum of all their depth-\(n\) widths would be one for every
\(n\) in an infinite initial history, contradicting \(L(0)>0\).
The strict upper bound in (LB21) follows from \(Z>0\) and mean
one.

### Information and the fixed-mass list for the exact lift

Put \(\mathcal I_n=-\log\mathsf P_{q,y}[w]\) sampled under
\(\mathsf P_{q,y}\), and, on a complex neighborhood of zero, put
\[
 \begin{split}
    K_q(z)&=L(q(1-z))-(1-z)L(q),\\
    B_y(z)&=\log\big[C(q(1-z);q,1-z)
                         A_{\varnothing,p}(q(1-z),y)\big]
                         -(1-z)\log A_{\varnothing,p}(q,y).
 \end{split}
\]
The analytic logarithm is chosen so that \(B_y(0)=0\).
The marked transfer and (LB16) give
\[
          \log\mathbb E e^{z\mathcal I_n}
                       =nK_q(z)+B_y(z)+O_y(e^{-cn}).            \tag{LB22}
\]
Consequently every fixed cumulant has a constant-order correction
given by the corresponding derivative of \(B_y\). In particular
the entropy is \(nD(q)+B_y'(0)+O_y(e^{-cn})\).
For \(q\ne0\), write \(\tau=|q|\sigma_q\), so that
\(K_q''(0)=\tau^2>0\). The minimum number \(M_n^*(\beta)\) of
prefixes carrying exact-lift mass at least \(\beta\) satisfies
\[
 \begin{split}
 \log M_n^*(\beta)
   ={}& n D(q)+\tau\sqrt n\,z_\beta-\tfrac12\log n\\
      &+B_y'(0)+\frac{K_q'''(0)}{6\tau^2}(z_\beta^2-1)
                       +\log\frac{\varphi(z_\beta)}{\tau}+o_y(1).
 \end{split}                                                     \tag{LB23}
\]
Indeed the band estimate after (LB18) applies to the information
characteristic function at frequency \(u\) by choosing the
additional mark frequency \(-qu\) and the exponent \(1-iu\).
It is exponentially small uniformly on every fixed band away
from zero. Equations (LB13) and (LB15) and their proofs
therefore apply with centering \(nD(q)\), scale \(\tau\sqrt n\),
and first correction
\(B_y'(0)/\tau+K_q'''(0)(x^2-1)/(6\tau^3)\).
The quantile and weighted counting proof of (LB14) gives
(LB23).

At \(q=0\) the entire correction to the leading information
has a limiting distribution,
\[
   \mathcal I_n-n L(0)\ \Longrightarrow\
               \log A_{\varnothing,p}(0,y)-\log Z^{\rm sb},     \tag{LB24}
\]
where \(Z^{\rm sb}\) is the size-biased version of \(Z\),
\(\Pr(Z^{\rm sb}\in dz)=z\Pr(Z\in dz)\). This follows directly
from (LB16) and the weighted convergence in (LB21).
Thus the exact counting lift has nonconstant bounded-scale
information fluctuations even when all finite geometric masses
at the tested depth are equal.

## 11. Measuring more symbols than the nominal horizon

We next turn to the **actual** posterior of \(Z_n\) given a
scalar cell of log precision \(l_n\), with
\[
          l_n/n\longrightarrow x\in(0,\infty).
\]
Use arbitrary deterministic translated grids and one fixed
critical experiment. Let \(\mathcal P_n(q,y)\) be the sum of the
\(q\)-th powers of the positive posterior masses at \(y\), using
the positive count at \(q=0\). We determine all nonnegative
partition exponents across the entire range of \(x\).
Write
\[
         U=\psi-\phi,\quad
         P(u,v)=\mathcal P(\phi+uU+v\phi),\quad
         Q(q)=\mathcal P(q\psi).
\]
Here \(\mathcal P\) denotes the ordinary full-shift pressure,
so \(P(q,0)=L(q)\), \(P(q,q-1)=Q(q)\).
The compact parameter interval of the earlier sections will
always be specified explicitly when needed. It is no longer
denoted by \(Q\).

**Theorem LT.** For \(\mu\)-almost every \(y\), simultaneously at
all \(q\ge0\), the limit \(n^{-1}\log\mathcal P_n(q,y)\) equals
\[
 \begin{cases}
       \max\{L(q),\,Q(q)-(1-q)x\},       &0\le q<1,\\
       0,                              &q=1,\\
       q\,\displaystyle\min_{0\le r\le r_q}
                                   \{g(r)+rx\}, &q>1 .
 \end{cases}                                                     \tag{LB25}
\]
The function \(g\) and the endpoint \(r_q\) are defined below.
They use a single compact arc of **zero-surplus** Gibbs laws
independent of the size of the order \(q>1\).

For \(0\le q<1\) the break is at
\[
        x_q^-=\frac{Q(q)-L(q)}{1-q}<\chi .
\]
For \(q>1\), let \(x_q^+=-g'(r_q)\), strictly less than \(\chi\).
The three formulas as \(x\) increases are
\[
 \begin{cases}
       Q(q)+q r_q x,                     &0<x\le x_q^+,\\
       q(g(r)+rx),\quad -g'(r)=x,         &x_q^+<x<\chi,\\
       0,                                &x\ge\chi .
 \end{cases}                                                     \tag{LB26}
\]
In particular the extra interval of strict curvature in the
high orders comes from a change in the statistics of the prefix
that first reaches the observation mesh. This interval is present
even at a fixed weak positive critical strength. All formulas
reduce to (PS15) within its time range.

### The zero-surplus arc

For \(0\le r\le1\), let \(\theta(r)\) be the unique positive
number at which the Gibbs law of
\(\phi+\theta(U+r\phi)\) has entropy equal to its mean log
inverse width. Equivalently it solves
\[
  D(u,v):=P(u,v)-uP_u(u,v)-vP_v(u,v)=0,\qquad
                         (u,v)=(\theta,r\theta).
\]
The previous scalar \(D(q)\) is \(D(q,0)\).
Set
\[
 g(r)=P(\theta(r),r\theta(r))/\theta(r),\qquad
              g(r_q)=Q(q)/q\quad(q>1).
\]
We verify the definitions and all strict comparisons.

On each fixed compact parameter range, (PS17) and the pressure
Hessian give
\[
      \epsilon^{-4}\nabla^2P(u,v)\longrightarrow
         C=\begin{pmatrix}\|A\|^2&\langle A,B\rangle\\
                            \langle A,B\rangle&\|B\|^2\end{pmatrix},
\quad A_i=3\cdot2^{-i}-2^{-3i}/2,\quad
      B_i=-2\cdot2^{-i}+2^{-3i}/2,\quad i\ge1 .
\]
Indeed in the fair-sign limit only equal shifts and matching
lags contribute to these covariance sums. This matrix is positive
definite because the sequences are linearly independent.
For \(0\le r\le1\) the vector \(A+rB\) has positive entries
bounded below by \(2^{-i}\). The vector \(B\) is negative and
\(A+B\) is positive. In particular for \(H=\nabla^2P\) and
\(e=(1,r)\),
\[
     H_{21}+rH_{22}<0,\qquad (1,1)He^t>0,\qquad eHe^t>0
\]
uniformly on the fixed compact range at sufficiently weak strength.

On this ray \(dD(u,ru)/du=-u\,eHe^t\). At criticality
\(D(1,0)=0\), so \(D(0,0)=\epsilon^4(\|A\|^2/2+o(1))\).
The uniform lower bound on \(\|A+rB\|\) therefore gives a
unique crossing inside a fixed compact range, for instance
\(0<u<5\), and the sign thereafter cannot change back by
convexity. The derivative formula
\[
       \frac{\theta'}{\theta}=
               -\frac{H_{21}+rH_{22}}{eHe^t}
\]
on that arc proves \(\theta(0)=1,\ \theta'>0\) and
\(((1-r)\theta(r))'<0\). For the latter the relevant numerator
is \(-(1,1)He^t\). Thus \(\theta(r)<1/(1-r)\) for \(0<r<1\).
Along the arc \(g(r)=\min_{u>0}P(u,ru)/u\), and
\[
      g(0)=0,\quad g'(r)=P_v(\theta,r\theta)<0,\quad
      g'(0)=-\chi,\quad
      g''(r)=\theta\frac{\det H}{eHe^t}>0.
\]
For \(q>1\), \(Q(q)<0\) by the one-step probability upper
bound. At \(r=1-1/q\) the strict minimum occurs at
\(\theta(r)<q\), so \(g(r)<Q(q)/q\). This gives
\(0<r_q<1-1/q\) uniquely and \(1\le\theta(r)\le q\) for all
\(0\le r\le r_q\). The convex minimization in (LB25) indeed
gives (LB26).

### Two facts for the exponent estimates

For the actual projected law put \(m=e^{-l_n}\) and \(I=I(y)\)
the observed cell. A quantity constant on these cells with
length integral at most \(e^{nA+o(n)}\) exceeds
\(e^{n(A+\eta)}\) on a union of cells of exponentially small
length, for any fixed \(\eta>0\), when the quantity is
nonnegative. By (F14) and centered martingale deviation,
\[
                    \log(\mu(I)/m)=o(n)
\]
almost surely, with exponentially small exceptions at each
fixed positive linear tolerance. It follows by splitting at
half the exceptional length exponent that the union of cells
also has exponentially small \(\mu\)-probability. All these
statements require \(l_n/n\) bounded above. We will also use
that almost surely the distance from \(y\) to the nearest
observed grid boundary is at least \(m e^{-\eta n}\) eventually
for every fixed \(\eta>0\). For this, cover those neighborhoods
by \(O(e^{l_n})\) intervals of the small radius and use the
Frostman carriers of PS §6 at \(d<1\) sufficiently close to one.

For every fixed real pair \((u,v)\) in the above compact
parameter range with \(D(u,v)>0\), almost every sampled exact
\(y\) has a code generic for the Gibbs law of
\(\phi+uU+v\phi\). Indeed the input checks for (PS19) depend
only on uniformly small one-step perturbations, geometric
variations and strict surplus. These are unchanged for this
two-parameter family on a fixed compact range, taking the weak
window small enough initially. Then the single-order version
of (PS24)–(PS27) gives the claimed lift and positive root density.
No estimate uniform as \(D\downarrow0\) is needed. Only
countably many fixed positive-surplus pairs will be used in
the lower bounds.

## 12. The high orders and the extra curved interval

Fix \(q>1\). Write
\[
       b_w(I)=\nu\{Z_n=w,\ T_p\in I\}/m.
\]
The sum \(\sum_{|w|=n} b_w(I)^q\) has the same exponential
rate at the sample as \(\mathcal P_n(q,y)\). For each
\(0\le r\le r_q\), put \(\theta=\theta(r)\), \(s=r\theta\).
Then \(1\le\theta\le q\) and
\[
       P(\theta,s)=\theta g(r)\ge\theta Q(q)/q,\qquad
                             P(\theta,s)\le0.                  \tag{LB27}
\]
The key is to use \(\theta\), rather than the possibly very
large order \(q\), only on words that have not yet exhausted
the measurement scale.

### Upper bound

First take wide words \(W_w>m\). In their normalized chart
let \(f_w\) be the conditional continuation cell density at
relative mesh \(m/W_w\). By [the projected Gibbs spectrum,
equation (4)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/intervals.md),
uniformly in the chart and with bounded conditional likelihoods,
\[
          \int f_w^\theta \le
                          (W_w/m)^s e^{o(n)} .                  \tag{LB28}
\]
For \(\theta=1\) the assertion is immediate. For \(\theta>1\)
the symbolic root of that formula is equivalent to the root
of \(P(\theta,z)=0\) in the variable
\(z=(\theta-1)(1-d_\theta)\). Since \(P(\theta,s)\le0\)
and \(P_v<0\), the positive part of this root is at most \(s\).
The uniform small-mesh error gives \(e^{o(n)}\) for all tested
relative log meshes between \(0\) and \(O(n)\) by using a fixed
large cutoff and bounded estimates below it. The integral is
over the whole line with the induced relative grid.

By subadditivity at \(\theta/q\) and (LB28),
\[
 \begin{split}
   \int\Big(\sum_{\rm wide} b_w^q\Big)^{\theta/q}\,dy
    &\le \sum_{\rm wide}W_w c_w^\theta\int f_w^\theta\\
    &\le e^{s l_n+o(n)}\sum_{|w|=n}W_w^{1+s}c_w^\theta
      \le e^{s l_n+nP(\theta,s)+o(n)} .
 \end{split}                                                     \tag{LB29}
\]
The last sum is the pressure partition sum with bounded
distortion.

For the other words stop at the first prefix \(u\) with
\(W_u\le m\), at depth \(k\le n\). Its hull meets at most two
cells. Given such a prefix the sum of \(q\)-powers of the
remaining word probabilities is \(O_q(e^{(n-k)Q(q)})\)
by the Gibbs product estimates. Thus this group's contribution
to \(\sum b_w^q\) in a meeting cell is at most
\(C_q c_u^q e^{(n-k)Q(q)}\), since \(W_u\asymp m\).
Apply the power \(\theta/q\) **after** grouping the continuations.
Using \(m\asymp W_u\) for the integral and then retaining all
words of length \(k\) gives
\[
 \begin{split}
   \int\Big(\sum_{\rm other} b_w^q\Big)^{\theta/q}\,dy
     &\le C e^{s l_n}\sum_{k\le n}
         \exp\left(kP(\theta,s)+(n-k)\theta Q(q)/q\right)\\
     &\le e^{s l_n+nP(\theta,s)+o(n)}
 \end{split}                                                     \tag{LB30}
\]
by (LB27). The first fact of §11 now gives the upper rate
\(q(g(r)+rx)\). Minimize in \(r\).

### Lower bound

For \(x\ge\chi\) the sampled prefix has only \(o(n)\)
information almost surely by (F17), the ergodic theorem and
the sublinear width overshoot even at equality. This gives
the zero lower exponent.

For \(x<\chi\) fix a point \(r\) of the zero-surplus arc and
write
\[
          y_r=-g'(r),\qquad u_r=P_u(\theta(r),r\theta(r)).
\]
Here \(y_r\) denotes a positive mean width cost, unrelated to
the sampled coordinate \(y\). By the zero-surplus identity,
\(g(r)=u_r-r y_r\). Take positive-surplus Gibbs laws on the
same ray with parameters approaching \(\theta(r)\) from below.
For each such law (and whenever needed for nearby \(r\)'s) take
a realizing generic history at the sampled scalar as in §11.
Write \(z,b\) for its mean log inverse width and mean log
mass-to-width cost, respectively. Thus \(z\to y_r,\ b\to u_r\).

If \(z>x\), stop this code at width \(m e^{-\eta n}\) with
\(\eta>0\) small enough that \((x+\eta)/z<1\).
The stopping prefix has depth \(k\) with
\(k/n\to(x+\eta)/z\), and lies entirely inside the sampled
cell by the boundary estimate of §11 with a smaller tolerance.
It follows by keeping every continuation of this prefix that
\[
  \liminf_n\frac1n\log\sum_w b_w(I)^q
     \ge \frac{x+\eta}{z}q b-q\eta
                      +\left(1-\frac{x+\eta}{z}\right)Q(q).
\]
Decrease \(\eta\). If \(x<x_q^+\) use \(r=r_q\) and pass to
the arc to obtain \(Q(q)+q r_q x\).
For \(x_q^+\le x<\chi\) choose the unique \(r\) with
\(y_r=x\). First approach it by parameters \(r'<r\), so that
\(y_{r'}>x\), then take the positive-surplus approximants as
above. This gives \(q u_r=q(g(r)+rx)\). The same argument
covers \(x=x_q^+\). These passages can all use countable
sequences of orders. This proves the high-order branch
of (LB25).

## 13. The low orders and the fine count after the break

Let \(0\le q<1\), and use the Gibbs laws
\(\lambda_q\) and \(\gamma_q\) of
\(\phi+qU\) and \(q\psi\), respectively. Write
\(\chi_\lambda,\chi_\gamma\) for their mean inverse log widths.
Strict convexity in the second parameter and (PS16) give
\[
               \chi_\lambda<x_q^- <\chi_\gamma<\chi.           \tag{LB31}
\]
For the first two inequalities the secant slope between
\(P(q,q-1)=Q(q)\) and \(P(q,0)=L(q)\) lies strictly between
the endpoint derivatives. The last inequality is the sign
check of (PS16). Both laws have **strictly positive** entropy
surplus. For \(\lambda_q\) this is (PS18). For \(\gamma_q\)
differentiate \(h(\gamma_q)+\int\phi\,d\gamma_q\). Its derivative
is \(-q\,\operatorname{Var}_{\gamma_q}^{\infty}\psi\) plus the
strictly negative asymptotic covariance of \(\phi,\psi\)
computed after (PS17). At one the surplus is zero.

For the upper bound on the whole sum, (PS15)'s elementary
concavity estimate gives
\[
              \int\sum_{|w|=n} b_w(I)^q\,dy
               \le C\left(e^{nL(q)}+e^{nQ(q)-(1-q)l_n}\right).
                                                                  \tag{LB32}
\]
This includes the positive count at order zero. The first fact
of §11 transfers the upper exponent. For \(x\ge x_q^-\) the
wide-word lower bound of (PS15) applies without change. Its
width requirement is exactly \(x>\chi_\lambda\). To recall
the argument, restrict to \(W_w/m\ge e^{c n}\) for small fixed
\(c>0\). The discarded \(\lambda_q\)-mass is exponentially small.
In each such chart remove the cells where the actual conditional
relative density is less than \((m/W_w)^\eta\) or the tilted
one exceeds \(e^{\eta n}\). Their total tilted mass is
exponentially small by (PS19) and (PS21). By Markov and the
root lower density estimate for \(\lambda_q\), outside a union
of cells of exponentially small length the retained sum
of \(\lambda_q[w]/W_w\) is at least
\(\tfrac12 e^{-2\eta n}\), decreasing the tolerance in the
root test if necessary. The corresponding contribution to
\(\sum b_w^q\) is thus at least
\(c' e^{nL(q)-2\eta n-q\eta l_n}\).
Use §11 and decrease \(\eta\) to zero. The finitely many
large-deviation margins used here hold at the break as well
by (LB31).

### A sharp narrow-word term

There is a positive function \(C_{q,p}(y)\), defined at almost
every actual sample by the trace below, such that whenever
\(x<\chi_\gamma\)
\[
  \sum_{\substack{|w|=n\\ W_w\le m}} b_w(I)^q
       =e^{nQ(q)-(1-q)l_n}
                        \left(C_{q,p}(y)+O_y(e^{-c n})\right).   \tag{LB33}
\]
In the strict range \(x<x_q^-\) the same is true of the whole
sum by (LB32)'s wide-word bound. In particular there
\[
    \log\mathcal P_n(q,y)=nQ(q)-(1-q)l_n
        -q\log(\mu(I)/m)+\log C_{q,p}(y)+O_y(e^{-c n}).         \tag{LB34}
\]
This identifies the actual finite-precision fluctuation by
a scalar cell density and gives the bounded correction as well.

**Proof.** Use the factorization of §5 for
\(e^{-nQ(q)}\nu[w]^q/\gamma_q[w]\), taking one-letter potential
\(q\log \nu_r[s]\) with no width factor. Write \(\widetilde A\)
for its positive initial function and \(\widetilde m\)
for the mean of the final factor. Denote by \(\sigma\) the
projection of \(\widetilde m\,\widetilde A\,\gamma_q\) in chart
\(p\). It has the regularity and lower length tail of (PS19),
including exponential dyadic density approximation by the
argument of §3 applied to this positive-surplus law.

Take \(k=\lfloor(1-\delta)n\rfloor\) with
\((1-\delta)\chi_\gamma>x\). Except for exponentially small
\(\gamma_q\)-mass, depth-\(k\) hulls have width at most
\(me^{-c n}\), by decreasing \(c>0\). Those meeting a cell
boundary cost exponentially small mass as well, since the union
of boundary strips has length \(O(e^{-c n})\) and the projection
of \(\gamma_q\) is in \(L^{1+\eta}\) for some \(\eta>0\).
The normalized masses \(e^{-nQ(q)}\nu[w]^q\) on depth-\(k\)
groups differ from the corresponding input masses for \(\sigma\)
by exponentially little in total variation. Indeed freeze
the initial factor on those groups and the final factor on
the last \(\lfloor\delta n/3\rfloor\) symbols, and apply
relative mixing to the intervening free gap. On each retained
group all descendants at depth \(n\) are narrow and their
entire mass is counted in a single cell. Each discarded narrow
descendant can contribute to at most two cells and its weight
in each is bounded by \(e^{-nQ(q)}\nu[w]^q\) after removal
of the density normalization. Thus the normalized expression
on the left of (LB33), divided by its exponential factor, has
\(L^1\)-distance at most \(C e^{-c'n}\) from the cell density
of \(\sigma\). Both are constant on the tested cells. This
error transfers with an exponential margin by §11.

The densities of \(\sigma\) on the tested grids approach the
same positive trace \(C_{q,p}(y)\) as on the fixed dyadic grids,
with exponential error. Indeed the dyadic approximants converge
pointwise at this rate on the Frostman carriers by (PS24)–(PS25),
and positivity follows as there from the lower tail. For the
moving grids use the positive \(L^1\) translation modulus of
the density to compare their averages with dyadic averages
at the nearest level. The difference has exponentially small
length integral, is bounded by \(O(1/m)\) and constant on
\(O(1/m)\) common refinement intervals. Apply (LB8). This
proves (LB33) and the claimed full-sum version below the break,
where the wide-word contribution is exponentially smaller by
integrating (LB32) only over \(W_w>m\).

These arguments complete (LB25), first on countably many
orders. Continuity of its formulas and monotonicity of the
partition sums in \(q\) extend to every nonnegative order
simultaneously, including one by continuity there. At \(q=1\)
the sum is identically one. The more precise (LB33)–(LB34)
were asserted at each fixed low order.

### The order-zero transition at bounded width displacement

There is an exact two-term statement at order zero. Whenever
\(x=x_0^-\), the number \(N_n(I)\) of depth-\(n\) names of
positive posterior mass satisfies
\[
 N_n(I)=e^{nL(0)}\big(A_y(0)+O_y(e^{-c n})\big)
              +e^{n\log2-l_n}\big(C_{0,p}(y)+O_y(e^{-c n})\big).
                                                                  \tag{LB35}
\]
Indeed the second term is (LB33) for the narrow words.
For the wide words compare the finite positive count with
the exact geometric count at \(y\). Exact feasible words
omitted by restricting to the wide class have length-integrated
count at most
\(\sum_{W_w\le m} W_w\le C e^{nL(0)-c n}\)
by the tilt \(\lambda_0\), since \(x>\chi_\lambda\).
A wide word can change its membership only in cells through
one of its endpoints, up to null boundary conventions.
The length integral of the error is at most
\(C\sum_{W_w>m}m\). Split at \(W_w=me^{\delta n}\). The
larger widths pay \(O(e^{-\delta n})\sum W_w\), and smaller
widths are exponentially rare under \(\lambda_0\) for
sufficiently small fixed \(\delta\). All resulting count
differences after normalization are step functions on at
most \(C(2^n+1/m)\) intervals with at most exponential heights,
so (LB8) again transfers the estimates with exponential margin.
Use (LB11a) for the exact count. This proves (LB35). For
\(l_n=n x_0^-+b+o(1)\), the limiting coefficient of
\(e^{nL(0)}\) is therefore \(A_y(0)+e^{-b}C_{0,p}(y)\).

## 14. Hausdorff and packing measures of the full fiber

The terminal variation constant of §10 also controls the exact
Hausdorff measure, with one extremal density parameter. Put
\(D=L(0)>0\), \(F_{p,y}=T_p^{-1}(y)\), and
\[
       M=\operatorname*{ess\,sup}_{(r,u)}
                     A_{r,r}(0,u)
             \quad\text{under }\lambda_0^{\rm rev}(dr)\,du .
\]
Here \(M\in(1,\infty]\) by (LB21) and equivalence of the two
history weights. Use Hausdorff cost \((\operatorname{diam}E)^D\)
without a Euclidean normalization, and the ambient symbolic
metric. For almost every sampled \(y\),
\[
       \boxed{\displaystyle
       \mathcal H^D(F_{p,y})=\frac{A_y(0)}{M},\qquad
                       \mathcal P^D(F_{p,y})=+\infty .}        \tag{LB36}
\]
Here \(1/\infty=0\), and \(\mathcal P^D\) in this display denotes
packing measure. If \(M<\infty\), normalized Hausdorff measure
on the exact fiber equals the counting lift \(\mathsf P_{0,y}\).
The formula reduces positivity of the Hausdorff measure to the
uniform upper bound on the indicated densities. It does not
decide that boundedness.

At order zero the exact counts and all their traces are independent
of the initial sign-likelihood history. Write
\(A_p(u)=A_{\varnothing,p}(0,u)\) and
\[
          Z_n(x)=A_{\bar w p}(y_w),\qquad w=x|_n,
          \quad x\in F_{p,y}.
\]
By (LB16),
\[
       \mathsf P_{0,y}[w]=e^{-nD} A_{\bar w p}(y_w)/A_p(y).
                                                                  \tag{LB37}
\]
Under this probability \(Z_n\) converges in law to the
size-biased terminal variable of (LB24). The same convergence
holds conditional on every initial cylinder of positive mass.
Indeed (LB37) gives the counting lift of the normalized
descendant value upon restriction. All needed descendant
assertions hold simultaneously by (LB8) and countability.

The lower endpoint of that limiting variable is zero. For
an infinite history \(r\), take a word consisting of \(l\)
copies of the leftmost sign. A relative subinterval next to
zero, of length bounded below uniformly for fixed \(l\), has
that unique depth-\(l\) prefix by the one-step bounds. We can
take the full image of \([0,1/4]\) by the affine word
restriction, since each left child maps this interval back
into itself and the right child starts above \(1/4\).
On this interval the amplitude equals \(e^{-lD}\) times
the amplitude in the descendant chart almost everywhere,
by its exact recursion. The descendant amplitude has uniformly
bounded integral by (LB5)–(LB6). Hence on a subset of positive
length its value before multiplication is uniformly bounded,
by Markov applied on \([0,1/4]\). Let \(l\to\infty\).
The size bias does not change the essential endpoints because
the original variable is positive almost surely.

Every open interval with positive limiting probability is visited
infinitely often almost surely under \(\mathsf P_{0,y}\). To see
this, conditional on any fixed prefix, the probability of infinitely
many visits is at least that limiting probability by the open-set
bound and the reverse Fatou inequality for bounded indicators.
Conditional expectations on increasing prefixes converge to the
event's indicator, forcing probability one. Countably many
thresholds give
\[
        \liminf_n Z_n=0,\qquad \limsup_n Z_n\ge M
                              \quad\mathsf P_{0,y}\text{-a.s.}   \tag{LB38}
\]

### Controlling the upper endpoint at singular samples

Assume now \(M<\infty\). For every infinite \(p'\) the
Lebesgue density \(A_{p'}\) is bounded above by \(M\) almost
everywhere. Indeed the associated measures depend weakly
continuously on the history, either from (LB5) and the endpoint
formula or by uniform \(L^1\) convergence in (LB6) of the
finite-step densities, continuous in \(L^1\) at fixed depth
by motion of the hull endpoints. The measure inequality against
\(M\,dy\) extends from a dense full history set by full support.
The same bound holds on the singular trace for each fixed
infinite \(p'\). To see this compare \(U_n(0,\cdot)\) to the
level-\(\lfloor n/10\rfloor\) averages of this density. Their
\(L^1\) difference is exponentially small by §6, with at most
exponentially many intervals and at most exponential heights.
Use (LB8) and summation.

A finite history is isolated among the terminated histories, so
this extension alone need not control it. However, for any such
\(p\) and fixed infinite \(p_0\), the descendant profiles after
the same length-\(n\) word satisfy
\[
 \int_{y\in T_p([w])}
      |A_{\bar w p}(y_w)-A_{\bar w p_0}(y_w)|\,d\rho(y)
                       \le C C_\rho W_w^d e^{-cn}               \tag{LB39}
\]
for \(d\) sufficiently close to one. Indeed approximate both
by \(U_l\) at \(l=\lfloor\delta n\rfloor\), using (LB20)
at power one in the rescaled carrier. In the comparison of
the two step functions the endpoints move by \(O(0.52^n)\).
There are at most \(2^{l+1}\) of them and at order zero the
coefficients of the interval indicators are identical. The
rescaled Frostman bound therefore gives the stated exponential
error after choosing \(\delta\) small. All trace assertions use
only countably many comparison histories.

Multiply (LB39) by \(e^{-nD}\) and sum over \(w\). The additional
factor is at most \(C(0.49)^{-(1-d)n}\), since
\(\sum_{|w|=n}W_w\asymp e^{nD}\). This is summable after taking
\(d\) closer to one. Where \(A_{\bar w p}>M+\eta\) and the
comparison value is at most \(M\), the first density is at
most \(1+M/\eta\) times the absolute difference. Divide by
the positive root value in (LB37) after fixing \(y\). It follows
that the probabilities of \(Z_n>M+\eta\) are summable at almost
every sampled \(y\). This proves \(\limsup Z_n=M\) for both
finite and infinite prescribed charts.

### Hausdorff and packing covers

For every feasible cylinder \(w\), counting all its descendants
at increasing depths gives
\[
 \mathcal H^D(F_{p,y}\cap[w])\le
               e^{-|w|D} A_{\bar w p}(y_w)
                         =A_p(y)\mathsf P_{0,y}[w].
\]
In particular the Hausdorff measure on the fiber is finite,
and the domination extends to all Borel sets by the cylinder
algebra. To cover a full counting-lift set, start at any
prescribed depth and stop at the first later \(Z_n>b\) for
\(0<b<M\). The resulting disjoint cylinders have total
Hausdorff cost at most \(A_p(y)/b\) by (LB37). The omitted
set has zero Hausdorff measure by the domination and (LB38).
Increase \(b\) to \(M\) or to infinity. If \(M<\infty\),
exhaust the full lift set by pieces with \(Z_n\le M+\eta\)
at every depth after a fixed index. On any sufficiently small
cover of such a piece, (LB37) bounds its lift mass by the
covering cost times \((M+\eta)/A_p(y)\), replacing sets by
ambient cylinders of their diameters. Singletons have zero lift
mass by the same eventual bound. Exhaust the pieces and decrease
\(\eta\) to zero. This proves equality, and applying the lower
estimate on every Borel subset gives the asserted normalized
measure.

Finally any subset of positive lift outer mass has infinite
packing premeasure at this dimension. Indeed, for fixed \(b>0\)
and arbitrarily large starting depth, take the first occurrence
of \(Z_n<b\) after that depth on paths in the subset satisfying
(LB38). The selected disjoint cylinders, centered at these
paths, cover all but a lift null part of the subset. Their sum
of diameter costs is at least \(A_p(y)/b\) times its outer
mass. Let \(b\downarrow0\). Every countable cover of the fiber
has at least one member of positive lift outer mass. The
packing measure is therefore infinite. This completes (LB36).

## 15. The critical geometric order and the actual posterior

At \(q=1\) the infinite sequence of exact geometric posteriors
behaves quite differently from the positive-surplus orders
of §§6–10. For this section write
\[
 U_n(y)=\mathcal Z_n(1,y),\quad
 \pi_n^{\rm geom}(w;y)=\frac{c_w1_{\{y\in T_p([w])\}}}{U_n(y)},
 \quad F_J(y)=2^J\mu(I_J(y)).
\]
Take \(Y=T_p(x)\) at the actual sign input \(\nu\), and use
dyadic observation levels with arbitrary translated origins.
Signs and widths are from a fixed critical experiment. Below
\(\widehat\pi_{n,J}(\cdot;Y)\) is the actual posterior of the
first \(n\) signs given the observed cell. Let
\[
         c_\ell=\chi/\log2,\quad
         j_\pm=\lfloor c_\ell n\pm n^{0.90}\rfloor,\qquad
         \ell_w=-\log_2 W_w .
\]

**Theorem LR.** At every deterministic \(J_n=c_\ell n+o(n)\),
\[
 \begin{split}
    & U_n(Y)/F_{J_n}(Y)\ \longrightarrow\ 1
                                             \quad\text{in probability},\\
    & \log U_n(Y)=\max_{i\le n}R_i-\tfrac12\log n+O_{\Pr}(1),\\
    & \operatorname{TV}\big(\pi_n^{\rm geom}(\cdot;Y),
                            \widehat\pi_{n,J_n}(\cdot;Y)\big)
                                    \ \longrightarrow\ 1
                                             \quad\text{in }L^1 .
 \end{split}                                                     \tag{LB40}
\]
Nevertheless at \(J=j_+\) their marginals on **any**
\(o(\sqrt n)\) prescribed sign positions approach each other
in mean total variation, uniformly over such sets of a given
size. The conditional law of the normalized terminal cost
\(R_n/\sqrt n\) also agrees asymptotically on bounded continuous
tests. In particular equality of the scalar densities and
coarse conditional statistics can coexist with asymptotic
separation of the full prefix distributions.

The estimate for a single \(n\) is with a tight error, including
the logarithmic correction. An almost sure version along every
\(n\) with a bounded error is not needed here.

### A terminal band with small total discrepancy

Use a test \(H(w)\) on the first \(n\) symbols which is either a
specified tuple indicator on \(m_n=o(\sqrt n)\) signs, or
\(\exp(it R_n/\sqrt n)\) for fixed real \(t\). Include the
constant test. Write
\[
 U_n[H](y)=\sum_{|w|=n} c_w H(w)1_{\{y\in T_p([w])\}},\qquad
 F_J[H](y)=2^J\int 1_{\{T_p\in I_J(y)\}}H\,d\nu.
\]
Let \(P_J\) denote averaging over level-\(J\) cells of a nested
translated grid. We claim
\[
         \sum_H\|P_{j_+}U_n[H]-F_{j_+}[H]\|_1=o(1),             \tag{LB41}
\]
where one sums over the full partition of tuple values or
uses a single phase. The proof uses a common admitted event
for all \(H\), to avoid paying for the number of tuples in
any uncontrolled probability estimate.

Here is the finite-resolution version of the terminal filling
in §4, now for the singular law itself. For each depth-\(n\)
word \(w\), divide the normalized continuation output into cells
of length \(2^{-l}\), \(l=\lfloor C_0\log_2 n\rfloor\).
The positive probability of each such cell in the conditional
law is at least \(c2^{-C l}\). Indeed every midpoint has a code
by full support, and stopping at relative width \(2^{-l-2}\)
gives an entire cylinder inside the cell, with length \(O(1+l)\)
and conditional probability bounded below by the one-step
estimates. Reweight the tail by the exact reciprocal of its
cell density. This makes the cell masses uniform, and the
multiplier is bounded by \(2^{C'(1+l)}\). As in (LB4), replace
the history by the last \(r=\lceil C_1\log_2 n\rceil\) symbols
and the tested continuation by a completion of its first \(r\)
signs. With \(C_1\) sufficiently large after \(C_0\), the
integrated multiplier error is \(O(n^{-10})\), uniformly in
\(w\), by the same conditional likelihood, endpoint and
near-one ball estimates and the polynomial reciprocal bound.
Denote the resulting common digit mask by \(H_*(w,z)\).
It uses only the indicated \(2r\) symbols.

Fix
\(L=\lceil C_2(m_n+\log_2 n)\rceil,\ K=\lceil A L\rceil\)
with \(C_2\) sufficiently large after \(C_1\).
For a phase take \(m_n=0\). Set
\[
 h_0=j_--K-2,\qquad
             b_n=n^{0.48}+(K\sqrt n)^{1/2}.
\]
In the following cut \(\tau_h\) denotes the stop at width
\(2^{-h}\). Let \(E\) demand
\[
   \tau_{h_0}\le n,\qquad
   \max_{i\le\tau_{h_0}}R_i-R_{\tau_{h_0}}\ge4b_n .
\]
This is determined at \(\tau_{h_0}\) and also on the first
\(n\) signs. Its probability tends to one. Indeed the first
condition follows with stretched exponentially small error
from the width law, and at the nominal terminal time the
Brownian drawdown has no atom at zero, while
\(b_n=o(\sqrt n)\). Over the remaining \(O(n^{0.90})\)
signs through \(\tau_{j_+}\), the oscillation from
\(R_{\tau_{h_0}}\) is at most \(b_n\) outside a stretched
exponentially small event by the conditional maximal inequality.

For each \(j_-\le j<j_+\) use the assigned cut construction
of AC with this \(K\). Among the paths in \(E\), outside the
just described exception, the diagonal mass-to-width ratio
at the first cut \(j-K-2\) is at most
\(\exp(\max_{i\le\tau_{h_0}} R_i-3b_n)\). The actual sampled
cell has density at least
\(\exp(\max_{i\le\tau_{h_0}}R_i-b_n)\)
outside an error \(C n^2e^{-cb_n}\) by (F14). Consequently
the diagonal is negligible in (AC11), since \(K=o(b_n)\).
Use the **unrestricted** parameter masses of (AC5)–(AC10)
and the observed full cell mass there. The no-good terms on
\(E\) cost \(O(2^{-c L})\) together with the stretched exponential
errors. The threshold comparison is used only to bound the
unassigned contribution. As in (PS3), assign all paths of
\(E\) chronologically at their first good cut. Membership in
\(E\) is already decided then. The signed estimates for
retained components can use the unrestricted cube benchmarks.

For the actual projections with weights \(1_E H\), the
assigned Haar estimate is exponentially small in \(L\) up
to polynomial factors in \(n\) and the \(2^{m_n}\) tuple count,
as in (PS3) and (LB10). This follows also directly by the
proof of (LB3) on the assigned part. We verify the analogous
claim for the uniform fillings. At a given level \(j\) set
\(r_0=\lceil 12\log_2 n\rceil\) and insert a fixed monotone
Lipschitz cutoff \(G_j(\ell_w)\), equal to zero at and below
\(j-r_0-1\), and one at and above \(j-r_0\). The removed part
of the uniform hull measures contributes at most \(C2^{-r_0}\)
to the absolute child discrepancies summed over all the tests.
Only cells meeting one of the two hull endpoints contribute,
and the full relative length of such cells is \(O(2^{-r_0})\).
For the retained part replace uniform length in each hull by
the conditional law weighted by \(H_*\) above. In the original
reciprocal construction, uniform length and the reweighted
output can be coupled inside each of the relative \(2^{-l}\)
cells, so the error in total child mass comparisons is
\(O(2^{-l}(1+2^{r_0}))\) by counting the tested boundaries
in that hull. Take \(C_0>30\), then include the
\(O(n^{-10})\) multiplier error. These costs are summed by
original mass, since \(\sum_H |H|\le1\) on the input.

To use the assigned estimate for \(1_E H H_*G_j\), the
mask \(H_*\) costs a fixed polynomial and \(2r\) more specified
digits. We detail the additional continuous width cutoff.
At a cut word of length \(i\) group by \(i\), which has
\(O(n)\) possibilities. If \(n\le i\), the whole cutoff is a
component multiplier. Otherwise its argument is the cut's
log inverse width plus the relative one through \(n-i\) more
symbols. The former is determined by the scale coordinate up
to \(O(2^{-ak})\) in an (AC2) parameter cluster, and the
second is uniformly Lipschitz in starting chart by the summed
variation estimate after (F29). Freeze both starting parameters.
Inside a future box \(U\), if the cutoff has been fully evaluated
its value may be discarded in upper bounds for squared transforms.
Otherwise freeze the residual width function at the last third
of \(U\), to geometric accuracy. Only its additive shift by the
width through \(U\) still depends on the free middle.

The family of all such shifts is bounded in variation as
functions of one fixed residual log width. The maximal
unit-interval estimate of (F30) for ordered sublevels, using
no survival factor, gives (AC4) up to a polynomial in \(k\).
The multiplier from (LB10), if present, is already frozen on
this tail, and the tuple positions left on it are fixed as
in (PS3). Both are allowed under the maximal bound. The other
steps of (AC2) use positive domination or the unweighted
offset average and are unchanged. The signed cost is therefore
\(C n^C 2^{m_n+2r-\sigma L}\) per level with a fixed
\(\sigma>0\). The no-good and exceptional probabilities are
multiplied only by the polynomial supremum of \(H_*\), since
the tuple indicators partition. Taking \(C_2\) large enough
makes all the errors summable to \(o(1)\) on the levels in
this band.

Thus both families of measures restricted to \(E\) have
vanishing total successive dyadic \(L^1\) variation over
the tested band, summed over the masks. At level \(j_-\)
the two projected families already have \(L^1\) distance
\(o(1)\) on cell averages, even before restricting to \(E\).
Indeed displacing the actual scalar within the same depth-\(n\)
hull reaches a different cell only near a boundary. Outside
a stretched exponential width error the displacement is at
most \(2^{-j_- -n^{0.90}/2}\). The union of the indicated
boundary strips has vanishing \(\mu\)-probability by measuring
at level \(j_-+\lfloor n^{0.90}/2\rfloor\) and using the
\(O_{\Pr}(\sqrt n)\) sampled log density there. The cost of
restoring \(E^c\) at either endpoint is bounded by twice its
probability since both kernels have mass one before insertion
of test weights. This proves (LB41).

### Values at the actual exact scalar

At depth \(n\) call a word narrow if \(W_w<
2^{-j_++n^{0.90}/2}\). The sum of their actual masses is
\(O(e^{-cn^{0.8}})\) by the width estimate. Their entire
contribution to \(U_n(Y)\) is at most \(e^{-c'n^{0.8}}\)
outside probability tending to zero. Its length integral is
exponentially small at that rate, and the set exceeding the
stated threshold is a union of at most \(2^{n+1}+1\) intervals.
Cover by grid cells of level \(C n\) for a fixed large \(C\),
adding length \(O(2^{n-Cn})\), then use the sampled log density
bound \(O_{\Pr}(\sqrt n)\) at that level. The same argument
holds for their level-\(j_+\) averages. For each other word
the difference between the interval indicator and its terminal
grid average is supported on the two boundary cells. Hence
\[
 \mathbb E_\mu
 \frac{\sum_{\rm other} c_w
     |1_{T_p([w])}(Y)-P_{j_+}1_{T_p([w])}(Y)|}
      {F_{j_+}(Y)}
                  \le 2\sum_{\rm other} c_w2^{-j_+}
                  \le 2^{1-n^{0.90}/2}.
\]
Dividing the narrow errors by the same sampled density is
harmless by its log bound. Since (LB41) concerns step functions
on that grid, it bounds their absolute discrepancies in mean
after division by \(F_{j_+}(Y)\). We obtain
\[
       \frac{\sum_H |U_n[H](Y)-F_{j_+}[H](Y)|}{F_{j_+}(Y)}
                            \longrightarrow0
                                    \quad\text{in probability}. \tag{LB42}
\]
The unmarked case gives the density ratio for \(j_+\).
Normalizing both families by their own total masses proves
the marginal total variation assertion by boundedness. For
the phase tests it gives the corresponding comparison of
conditional characteristic functions. This last statement
extends to bounded continuous tests of \(R_n/\sqrt n\):
the ordinary posterior is tight in mean by the original
marginal, and the other averaged probability converges to the
same weak limit by characteristic functions. On compact
intervals approximate continuous tests by trigonometric
polynomials using bounded continuous periodic extension.

### The full posterior comparison

For any sequence \(J_n=c_\ell n+o(n)\) one has
\[
        \|F_{J_n}-F_{j_+}\|_1\longrightarrow0
\]
when the two grids have a common origin. Indeed use (CC4)
in [CM](check-contact.md) at terminal level
\(\max(J_n,j_+)\) with horizon one. All the tested levels
eventually lie beyond its starting level for each fixed
\(s<1\). Finite sums of its allowed weights approximate one
in mean arbitrarily well by taking \(s\) close to one.
To see this first partition the past maximum into narrow
bounded bins, use continuous cutoffs subordinate to these bins
and multiply by downward cutoffs on the remaining maximum
with a strict positive gap. At fixed \(s\) the covered probability
approaches \(\Pr(S<s)\) as the bin size and gaps decrease
and the truncation increases. The Brownian maximum time \(S\)
has no atom at one. Boundedness of the sum by one is achieved
by a partition of unity in the first maximum. This proves
the claim by telescoping (CC4) and bounding the omitted
weights by their masses at the two ends. The analogous proof
uses no estimate uniform as \(s\) approaches one.
Dividing by the sampled finer-grid density now gives convergence
of the ratio to one in probability. Use \(j_+\) with the
requested grid origin in (LB42).

The second statement of (LB40) follows from (F20) at \(j_+\),
since the maximum through the width stopping depth there
equals the maximum through \(n\) with probability tending to one.
Indeed the stop is at \(n+o_{\Pr}(n)\) and the limiting Brownian
path maximizes strictly before the terminal time. This also
justifies the logarithm of the density ratio.

For the total variation statement fix \(J=J_n\), \(m=2^{-J}\)
and a word \(w\). On a cell \(I\) let
\[
             d_w(I)=\frac{W_w}{m}\Pr\{Y\in I\mid Z_n=w\}.
\]
At a feasible \(w\) the two masses are respectively
\(c_w/U_n(Y)\) and \(c_w d_w(I)/F_J(Y)\). Let \(b_n\to\infty\)
with \(b_n=o(\sqrt n)\), now just a width tolerance.
On \(W_w/m<e^{-b_n}\) the overlap, meaning the sum of the
smaller probabilities, is bounded by
\(e^{-b_n}U_n(Y)/F_J(Y)\). The intermediate range
\(|\log(W_w/m)|\le b_n\) has vanishing mean posterior mass
by the positive-variance width central limit theorem, uniformly
in the location of the shrinking standardized interval.
On \(W_w/m>e^{b_n}\), the posterior mass where \(d_w(I)\le C\)
tends to zero in mean for every fixed \(C\). Indeed condition on
the true word first. This density is sampled in the continuation
chart at residual precision tending uniformly to infinity.
By the critical maximum law (F18) it tends to infinity in
probability, also with the bounded Gibbs likelihood change
and uniformly in the chart and grid. On the remaining words
the overlap is at most \(F_J(Y)/(C U_n(Y))\). Increase \(C\)
and use the density ratio. This proves that the overlap tends
to zero in probability, hence in mean, completing (LB40).

## 16. The central order on the exact fiber

Let \(S_n\) be the first maximizing index of \(R_i\), \(0\le i\le n\),
divided by \(n\) along the actual sampled path. It can be
regarded as a function of the exact scalar by the almost sure
inverse. In contrast to the finite-horizon meander minimum
of (PS29), the geometry at depth \(n\) sees the **endpoint**
of the meander. Let \(V\) have density \(v_0 e^{-v_0^2/2}\)
on \(v_0>0\), and write \(v\) for the actual asymptotic
standard deviation per square-root sign.

**Theorem LY.** Uniformly on every bounded disk of complex \(z\),
in probability at the actual scalar,
\[
    \frac{\mathcal Z_n(1-z/\sqrt n,Y)}
         {\mathcal Z_n(1,Y)^{1-z/\sqrt n}}
       -\mathbb E_V\exp\{zv\sqrt{1-S_n}\,V\}
                                  \longrightarrow0 .             \tag{LB43}
\]
Here \(\mathbb E_V\) integrates only \(V\). All fixed derivatives
converge in the same sense. Consequences include
\[
 \begin{split}
  \frac{H(\pi_n^{\rm geom})}{\sqrt n}
                  &=v\sqrt{\pi/2}\sqrt{1-S_n}+o_{\Pr}(1),\\
  \log\mathcal Z_n(q,Y)&=q\log U_n(Y)+o_{\Pr}(\sqrt n)
                                                   \quad(q>1).
 \end{split}                                                      \tag{LB44}
\]
A list of \(\lfloor e^{R\sqrt n}\rfloor\) most likely geometric
words at \(q=1\), \(R>0\), carries mass
\[
              1-\exp\left(-\frac{R^2}{2v^2(1-S_n)}\right)
                               +o_{\Pr}(1),                     \tag{LB45}
\]
with the continuous value at \(S_n=1\). The largest single
mass tends to zero in probability. At every fixed \(q>1\)
the leading random correction to the otherwise zero
exponential rate in (PS22) is thus given by the Brownian
running maximum.

**Proof.** The ratio of partition sums in (LB43) is the
conditional moment generating function of
\[
       \frac{\log U_n(Y)-R_n(w)}{\sqrt n},
                                      \quad w\sim\pi_n^{\rm geom}.
\]
By (LB42), bounded tests of \(R_n(w)/\sqrt n\) may be taken
in the actual posterior given the \(j_+\)-cell. By (LB40)
the first term differs in probability by \(o(1)\) from the
true running maximum divided by \(\sqrt n\), which in turn
can be replaced by the observed \(j_+\) log density divided
by \(\sqrt n\). Bounded continuous tests of the difference
transfer by tightness and a compact net in the observed
centering variable. Equations (CC2) and (CC10) in [CM](check-contact.md)
give the endpoint meander law at horizon one, since
\(j_+\log2=\chi n+o(n)\). Indeed on the sampled path the
endpoint deficit is the meander endpoint multiplied by
\(v\sqrt{1-S_n}\) in that theorem's normalization, and
the true maximizing time may be used in place of its estimator
by (CC10). The entrance density there at time one is the
stated Rayleigh law. This proves the conditional comparison
for bounded continuous tests.

For a fixed \(K>0\) the \(\pi_n^{\rm geom}\)-integrals of
\(e^{K|R_n|/\sqrt n}\) over \(|R_n|>B\sqrt n\) tend to zero
in probability in the successive limits \(n\to\infty\) and
\(B\to\infty\). For the narrow words removed in (LB42),
even a multiplier \(e^{C_K\sqrt n}\) is absorbed by the width
deviation exponent. For the remaining words integrate the
weighted \(U_n\) against \(\mu(dy)/F_{j_+}(y)\). Each hull
of length \(W_w\) meets at most \(2+2^{j_+}W_w\) cells,
so the integral is bounded by a fixed multiple of the
corresponding original \(\nu\)-expectation of the multiplier.
This tends to zero in the indicated limits by the sub-Gaussian
cost bound. Use \(U_n(Y)/F_{j_+}(Y)\to1\) and tightness of
\(\log U_n(Y)/\sqrt n\). The conditional comparison now extends
to exponential tests, uniformly on compact disks by a finite
net and the next larger exponential bound. This proves (LB43)
and its derivatives by Cauchy's formula.

Differentiating at zero proves the entropy formula. The limiting
conditional distribution at every positive threshold is
continuous uniformly in \(S_n\). For the positive-cost list,
all words below the cost threshold reduced by a fixed normalized
margin fit inside the list. Those above the threshold increased
by that margin can contribute at most an exponentially small
total. Decrease the margin to obtain (LB45). Letting \(R\downarrow0\)
uses the absence of an atom at the terminal time in the
limiting law of \(S_n\), and shows that the maximum mass
vanishes. Conversely for every fixed \(R>0\) the right hand
side without its error is bounded below by a strictly positive
constant, so the maximum mass is at least
\(c_R e^{-R\sqrt n}\) with probability tending to one.
Thus its negative logarithm divided by \(\sqrt n\) tends
to zero. Bounding the normalized \(q\)-sum between the
\(q\)-th power of that maximum and one gives the second
assertion of (LB44).

## 17. Exact size of the vanishing overlap in (LB40)

At the square-root width transition it is possible to determine
the leading coefficient as well. Suppose
\(J\log2=\chi n+u\sqrt n+o(\sqrt n)\) with fixed \(u\).
Let \(Z\) be a standard normal, \(\sigma_\phi^2>0\) the
asymptotic variance of the log width, and
\[
                 b_n=n^{-1/4}\log n .
\]
Then the mean common mass satisfies
\[
 \boxed{\begin{aligned}
 &\mathbb E_\mu\!\left[1-
       \operatorname{TV}\big(\pi_n^{\rm geom}(\cdot;Y),
                    \widehat\pi_{n,J}(\cdot;Y)\big)\right]\\
 &\quad\sim
   \frac{\sqrt{2\chi/\pi}}{4v}\,
       \mathbb E\left[\frac{1_{\{\sigma_\phi Z<u\}}}
                                {\sqrt{u-\sigma_\phi Z}}\right] b_n .
 \end{aligned}}                                                  \tag{LB46}
\]
The integrand is defined as zero on the other half-line. This
is a mean over the singular scalar samples. The estimate is
uniform over prescribed grid translations and can take bounded
\(u\) in a compact set using subsequences. The power \(1/4\)
arises from the random square-root amount of residual precision
at the tested prefix, and the logarithm from clipping the
critical length density.

### A finite clipping estimate

For any normalized chart and the actual input conditioned on
any earlier word, let \(d_r\) be its cell density on a grid
of mesh \(2^{-r}\), allowing fractional \(r\) and arbitrary
translations. We need the uniform estimate
\[
       \int_0^1\min(1,d_r)\,dy
       =\frac{\kappa}{2}\frac{\log(1+r)}{\sqrt{1+r}}
                         +O\left(\frac1{\sqrt{1+r}}\right),
            \qquad \kappa=\frac{\sqrt{2\chi/(\pi\log2)}}{v}.     \tag{LB47}
\]
We give details of the uniformity in the height in this use
of [F §§14–16](fourier.md).

Take \(a=\tfrac12\log(1+r)\), \(T=e^a\). For the soft flat
barrier \(g_r^a\) of F, the scaled retained mass under any of the
conditional inputs is \(\kappa a+O(1)\). Indeed the estimates
in the first part of (F58) are valid uniformly over
\(0\le a\le\log(1+r)\) with polynomial dependence on \(1+a\).
To check this, split at \(\lfloor r^{1/4}\rfloor\) and use
(F23) for the constant-height errors, costing
\(O((1+a)r^{-1/8})\). The integrated height in the time change
is bounded by \(C(1+a)\) by stopping, and the cubic error is
\(O((1+a+r^{1/4})^3/r)\). The exceptional width and clock
probabilities are unchanged. These estimates apply uniformly
to every union of cylinders through the split. For the earlier
word likelihood \(g\) relative to \(\nu\), freeze \(g\) at
that split, with geometric error. The limiting hard measure
integrates it to \(\kappa b+O(1)\) at barrier \(b\), by the
stopped cylinder estimate before (F79), geometric variations
and \(\int g\,d\nu=1\). Integrate over \(a\le b\le a+1\).
This proves the assertion without changing the barrier when
conditioning the input.

For the original scaled retained density at resolution \(r\)
its mass above \(T\) is \(O(1)\) uniformly. Through level
\(\lfloor r/2\rfloor\) this was proved with constants independent
of the barrier in (F53)–(F54), by the smooth excess argument
there. For a bounded factor change in the threshold, apply the
same large-margin argument at a barrier decreased by a sufficiently
large fixed constant and use monotonicity. The difference of total
masses is \(O(1)\) by the comparison just established. The
remaining \(L^1\) changes through the terminal level have sum
\(o(1)\) by (F50). To check this last assertion with the present
growing barrier, in its proof on levels \(j\ge r/2\) take
\(H=C_0\log(2+j)\) with \(C_0\) large. The initial gap at the
cut is still \(O(1+j)\), so the polynomial allowance in that
proof is unchanged. The light-cell bound gains at most
\(e^a=O(\sqrt j)\) before choosing \(C_0\). The remaining
rare-event bound (F51) gains only the indicated linear factor
\(1+a\) in the sum
\(O((1+a)r^{-1/3}\log^3(2+r))\).
Moving the initial bit offset in \([0,1)\) leaves the same
bounds by the same cell counts. This proves the uniform claim
at the terminal level, since passing from a nonnegative density
to its close approximation costs at most twice the \(L^1\)
error plus the tail of the latter above half the threshold.

For a conditional input the scaled retained density is dominated
by a fixed multiple of the preceding one. Thus it too loses
only \(O(1)\) mass when clipped at \(T\). The discarded input
can contribute on only \(O(e^{-a})\) length by the first-crossing
halo of §16 of F, so its clipped cost is \(O(1)\).
Clipping outside \([0,1]\) affects at most two terminal cells.
Divide by \(T\) to obtain (LB47).

### A narrower comparison band

For this proof only, replace the levels in (LB41) by
\[
        j_\pm=\lfloor c_\ell n\pm C_3\sqrt{n\log n}\rfloor
\]
with \(C_3\) sufficiently large. In the unmarked test of
(LB41) the \(L^1\) error can now be taken \(o(b_n)\), and
the same bound holds for \(\|F_{j_+}-F_J\|_1\) in the nested
grid with the prescribed origin at \(J\).

Indeed use \(L=C_2\log n\) with sufficiently large coefficient,
and replace the earlier drawdown tolerance by
\(h_n=n^{1/4}(\log n)^{4/5}\). The drawdown failure at the early
width cut costs \(O((1+h_n)/\sqrt n)=o(b_n)\) by (F24).
The subsequent deviation over \(O(\sqrt{n\log n})\) digits
costs at most \(C e^{-c(\log n)^{11/10}}\). The width errors,
and the scalar density errors for the coarse boundary comparison,
are \(O(n^{-5})\) by increasing \(C_3\) in the uniform centered
martingale estimate and using (F14). The remaining powers in
the assigned estimates can be taken arbitrarily large by fixing
the logarithmic constants as in (LB41). Summation before adding
back the early drawdown exception proves the claim. For the
comparison of the two actual grids, project the same retained
measure down from \(j_+\) to \(J\), using just the actual-input
part of that argument.

Write \(U_n=U_{\rm reg}+U_{\rm thin}\), separating the
exceptionally thin words with
\[
        \ell_w> c_\ell n+(C_3/2)\sqrt{n\log n}.
\]
Their original probability is \(O(n^{-5})\) for large \(C_3\).
In the notation
\[
        A=\frac{F_J(Y)}{F_{j_+}(Y)},\qquad
        R=\frac{U_{\rm reg}(Y)}{F_{j_+}(Y)},\qquad
        B=\frac{U_{\rm thin}(Y)}{F_{j_+}(Y)}
\]
we obtain
\[
                          \mathbb E_\mu(|A-1|+|R-1|)
                                             =o(b_n).           \tag{LB48}
\]
For the regular part replace the terminal average by point
values using the two-boundary-cell estimate preceding (LB42).
Their total cost is exponentially small in \(\sqrt{n\log n}\).
Removing the thin terms from the terminal average itself costs
only their original total mass. This argument does not bound
the mean of \(B\) at the exact scalar, which can involve much
finer cells.

### A weighted estimate for the exceptionally thin words

In the remainder put
\[
   s_w=\log(W_w 2^J),\qquad
   Z=1_{\{s_{Z_n}\ge C_4\log n\}}
                        \min(1,1/d_{Z_n}(I_J(Y))).
\]
The positive constant \(C_4\) will be taken sufficiently large.
Use \(Z=0\) on null sampled events. This is a random variable
on signs, and the \(Y\) in its definition is the output of
those signs. The key bound is
\[
                         \mathbb E_\nu[Z\min(1,B)]=o(b_n).       \tag{LB49}
\]
To see this, first split the thin terms by \(k=\lceil\ell_w\rceil\)
and denote their contributions by \(U_k'\). The elementary
word-counting integral used in (LB42) gives
\[
        \sum_k\mathbb E_\mu[U_k'(Y)/F_k(Y)]
                           \le C\,\Pr_\nu\{\text{thin word}\}.
\]
It is useful to choose \(C_3\) even larger so that the probability
here is \(O(n^{-C_5-5})\), where \(C_5\) is fixed below.
The use of a different grid at each \(k\) is harmless.

Outside probability \(O(n^{-4})\), (F17) compares all
\(\log F_k(Y)\) through the largest possible \(k=O(n)\)
to the corresponding running maxima within \(C'_5\log n\).
Consider the event
\[
              \mathcal A=\{\max_{i\le n} R_i-R_n>n^{0.47}\}.
\]
Off a further event of stretched exponentially small probability,
the maxima at every width level between \(j_+\) and
\(c_\ell n+n^{0.90}\) equal the maximum at \(n\) on \(\mathcal A\).
For the lower endpoint \(j_+\) a width failure of order
\(O(n^{-5})\) is also allowed. Indeed all these stops are
between \(n\) and \(n+C n^{0.90}\) with the stated probabilities,
and a rise of \(n^{0.47}\) over that interval has a stretched
exponential upper bound. At levels \(k<j_+\) the maxima
are automatically bounded above by the one at \(j_+\).
Thus \(F_k/F_{j_+}\le n^{C_5}\) up to level \(c_\ell n+n^{0.90}\)
on the retained event, choosing \(C_5>2C'_5\) independently of
the band width constant. The preceding sum estimate therefore
controls the contribution of these thin words to (LB49).
At still larger levels the length integral of the thin-word
sum is \(O(e^{-c n^{0.8}})\). The interval covering argument
in (LB42), now taking the density exception at height \(n^{0.7}\)
and using the martingale deviation estimate, makes the
contribution after division by \(F_{j_+}\) negligible even at
the rate \(b_n\).

Finally \(\Pr(\mathcal A^c)\to0\) by the central limit theorem
for the terminal drawdown. We need the stronger weighted
statement \(\mathbb E[Z1_{\mathcal A^c}]=o(b_n)\).
Given \(Z_n=w\) with \(s_w\ge C_4\log n\), its conditional
expectation of \(Z\) is
\[
                \int_0^1\min(1,d_{s_w/\log2})\,dy
                                       +O(e^{-s_w})             \tag{LB50}
\]
in the continuation chart with the induced grid. Indeed the
terminal conditionals have densities \(d_w(I)\) relative to
the rescaled **cell lengths**. Summing the capped probabilities
is the displayed integral up to the two possible partial cells.
This formula needs no actual absolutely continuous continuation.
By (LB47) and bounded widths,
\[
    \mathbb E[Z\mid Z_n=w]/b_n
       \le C\,1_{\{s_w\ge C_4\log n\}}
                          \left(\frac{s_w}{\sqrt n}\right)^{-1/2}.
\]
These upper bounds are uniformly integrable. For any interval
of length \(t\ge1\), the width-cost probability is at most
\(C(t+1)/\sqrt n\), by the unit-interval characteristic-function
argument in (F51) now for the nonzero width variance.
On the dyadic ranges
\(0<2^{-k-1}\le s_w/\sqrt n\le2^{-k}\) retained by the cutoff,
the integrated bounds are therefore \(O(2^{-k/2})\).
The bad drawdown is a prefix event at \(n\), so this proves
the required weighted statement and (LB49).

### Computing the overlap

The common mass is the sum over the feasible words of the
smaller of the two probabilities in (LB40). For the wide
words \(s_w\ge C_4\log n\), one may drop the feasibility
test in this sum after writing the smaller mass as
\[
          \widehat\pi_{n,J}(w;Y)
                  \min\left(1,\frac{A}{(R+B)d_w(I_J(Y))}\right).
\]
Indeed the mass charged by doing so is at most the ordinary
posterior mass of wide words whose hulls meet but do not cover
the sampled cell. Its expectation is bounded by the near-one
interval estimate in each continuation chart at the endpoints,
so is \(o(b_n)\). For \(A,R\in[1/2,2]\), replacing \(A,R\)
by one in the minimum costs at most
\(C(|A-1|+|R-1|)\) independently of the other positive inputs,
by the Lipschitz bound on a clipped exponential in log scale.
The exceptional cases are absorbed by (LB48).
Replacing the remaining \(B\) by zero then costs at most
\(Z\min(1,B)\) in expectation under the sampled sign law.
Thus the mean overlap on the wide words is \(\mathbb E Z+o(b_n)\).

The intermediate words \(|s_w|\le C_4\log n\) cost
\(O((1+\log n)/\sqrt n)=o(b_n)\) in mean by the width bound.
At still narrower words we must retain the feasibility test.
With probability \(1-O(n^{-4})\), the sampled subcell of
level \(J+\lceil C_4\log_2 n\rceil\) has at most
\(n^{-3}\) times the mass of its level-\(J\) parent, for
sufficiently large \(C_4\). To verify this, (F17) at the two
levels gives log mass difference at most minus the additional
bit precision in natural units, plus the increase in the running
maximum and an error \(C_6\log n\). Every one-step cost \(R\)
is uniformly small at weak strength, and the number of extra
signs is at most a fixed multiple of the additional bits plus
a constant. Thus the increase is at most half the additional
precision plus a bounded constant. Take \(C_4\) large after
\(C_6\). This good event is a union of entire subcells.
For a fixed parent, any narrow hull with \(s_w<-C_4\log n\)
meets at most four of these subcells. Integrate its feasibility
against the parent conditional distribution on the good event,
then sum with the ordinary posterior probabilities of the
words on the parent. This bounds the mean narrow overlap by
\(O(n^{-3})\).

To finish, evaluate \(\mathbb E Z\) by (LB47) and (LB50).
Under the original input, \(s_{Z_n}/\sqrt n\) converges in
law to \(u-\sigma_\phi Z_0\) with \(Z_0\) standard normal.
On compact subsets of the positive half-line,
\[
 \frac{\kappa}{2b_n}
        \frac{\log(1+s_{Z_n}/\log2)}{\sqrt{1+s_{Z_n}/\log2}}
   =\frac{\kappa\sqrt{\log2}}{4}
                  \big(s_{Z_n}/\sqrt n\big)^{-1/2}+o(1),
\]
and the error term of (LB47) divided by \(b_n\) vanishes
there. Use the previously verified uniform integrability at
zero, and the same bound to discard large positive arguments.
This proves (LB46).

## 18. An exact square-root crossover for the terminal prefix

There is a different, explicit variation crossover **within
the comparison of (LB40)**. Both laws in this section refer to
prefixes. One first forms the order-one geometric law at depth
\(n\) on the exact fiber and then forgets its last \(m_n\) symbols.
The other uses the actual sign source observed at level \(J\)
and asks for the same \(k=n-m_n\) initial symbols. Write
\[
             \mathcal O_{n,k}=
         1-\operatorname{TV}\big(\pi_n^{\rm geom}|_k,\,
                                   \widehat\pi_{n,J}|_k\big).
\]
For \(\widehat\pi\) this is just the ordinary posterior through
depth \(k\). For the first law it is essential to perform the
weighting before the restriction.

**Theorem LB.** Assume \(J\log2=\chi n+u\sqrt n+o(\sqrt n)\).
For \(b>0\) and a real \(h\) set
\[
       K(b,h)=
       \begin{cases}
        \dfrac2\pi\arcsin\sqrt{\min(b,h)/\max(b,h)},&h>0,\\
        0,&h\le0 .
       \end{cases}
\]
Then with \(Z_0\) standard normal,
\[
 \boxed{\displaystyle
 \lim\mathbb E_\mu\mathcal O_{n,n-m_n}
   =\begin{cases}
     0,&m_n/\sqrt n\to0,\\
     \displaystyle\mathbb E K\left(b,b+
                            (u-\sigma_\phi Z_0)/\chi\right),
                         &m_n/\sqrt n\to b\in(0,\infty),\\
     1,&m_n/\sqrt n\to\infty .
    \end{cases}}                                                 \tag{LB51}
\]
The endpoint cases give convergence in probability as well.
In particular even a prefix containing \(n-o(n)\) signs has
asymptotically the **same full conditional probability vector**
under the two rules if the omitted suffix is much longer than
\(\sqrt n\). Keeping the whole prefix gives the opposite conclusion.
The mean at every finite positive \(b\) is strictly between zero
and one. The comparison with a fresh stationary block in
(PS8) remains a different experiment.

### A two-resolution overlap lemma

For any starting chart and any earlier-word conditioning,
let \(F_s,F_t\) be the cell densities at levels \(s\le t\) in
bits, with the grids nested. Suppose \(t\to\infty\) and
\(s/t\to\lambda\in[0,1]\). Then
\[
             \int\min(F_s,F_t)\,dy
                     \longrightarrow\frac2\pi\arcsin\sqrt\lambda.
                                                                  \tag{LB52}
\]
The conclusion is uniform for the initial charts, earlier-word
conditionings, and common origins. Bounded shifts of the initial
bit scale are allowed, so the levels can have a common fractional
part. Here the densities include their full cells on the line.

For the upper bound sample at the finer density. The integral
equals the expected value of \(\min(1,F_s/F_t)\), also under
the original projected law since both functions are constant
on the finer cells. By (F17), after dividing the log ratio by
\(\sqrt{t\log2/\chi}\) its limit is the difference of the
Brownian running maxima through \(\lambda\) and one. This is
strictly negative on a new record after \(\lambda\). Thus the
limsup is at most the displayed probability by the arcsine law.
The case \(s/t\to0\) uses the centered maximal estimate at the
shorter time, including bounded shorter levels. For common
fractional levels the proof of (F17) uses only the mesh
and thus is unchanged. A conditional input changes all
likelihoods by bounded factors. Its Brownian limit remains the
same uniformly, since the likelihoods relative to the stationary
law have common geometric variations. Approximate by a fixed
initial word, omit an increasing but sublinear gap and use
relative mixing. This applies also to the width clock.

For the lower bound take \(0<r<\lambda\). Use nonnegative
weights of the form (CC3) with no phase, supported on paths
whose maximum through \(r\) strictly exceeds the later maximum
by a fixed positive margin. Finite sums can be taken in
\([0,1]\) with limiting integral arbitrarily close to the
probability of a maximum before \(r\), by the partition of
unity in the proof of (LB40). Their weighted cell densities at
the two levels have vanishing \(L^1\) difference by (CC4).
It suffices to apply (CC4) on levels beginning a positive
fraction after \(r\). Multiplication by an initial cylinder
indicator leaves the assigned estimates unchanged, since this
is a restriction on the components before any active cut.
Thus by uniform approximation of the earlier-word likelihood
the assertion also holds for conditional inputs. Grids with
a fixed or varying initial fractional scale use exactly the
same argument, replacing each width cut by its corresponding
log precision with the common offset. The ratios used in
(AC2), (AC5), (AC9) and (CC4) concern relative scales and
are unchanged. Alternatively translate the bit origin by this
offset in all the cut formulas.

Both weighted densities are dominated by the corresponding
full ones. Their own integral of the minimum is their common
total mass up to \(o(1)\). This proves the desired liminf
after approximating and then taking \(r\uparrow\lambda\).
The argument also covers \(\lambda=1\). Equality of the two
normalized running maxima alone would not prove this lower
bound.

### Reduction to two scalar densities inside each prefix

For every length-\(k\) word \(w\) define
\[
     A_w(y)=\sum_{|v'|=n-k}c_{wv'}1_{T_p([wv'])}(y),\qquad
     B_w(y)=2^J\nu\{Z_k=w,\,T_p\in I_J(y)\}.
\]
Their sums are \(U_n\) and \(F_J\). We claim
\[
         \mathbb E_\mu\mathcal O_{n,k}
                  =\int\sum_{|w|=k}\min(A_w,B_w)\,dy+o(1),      \tag{LB53}
\]
uniformly for \(k\le n\). Use the original wider band
\(j_\pm\) of (LB41), with \(j_+>J\).
By (LB40) both denominators in the left hand side may first
be replaced by \(F_{j_+}\), with error tending to zero in
probability in the resulting sum. Indeed, for two nonnegative
vectors of unit mass, multiplicative normalization changes
within a relative \(o_{\Pr}(1)\) change the sum of minima
by \(o_{\Pr}(1)\). Next replace the \(A_w\)'s by their level
\(j_+\) averages. The sum of absolute errors divided by the
common denominator tends to zero in probability by precisely
the boundary and thin-word estimates in (LB42), now applying
the individual interval bound **before** grouping by \(w\).
This step does not use the assigned estimates for a mask on
\(k\) signs. The new normalized minimum sum is bounded by
\(F_J/F_{j_+}\), which tends to one also in \(L^1(\mu)\)
since its mean absolute deviation is at most
\(\|F_J-F_{j_+}\|_1=o(1)\). These replacements therefore hold
in mean for the minimum sum.

The last expression is constant on the fine cells and division
by their sampled density converts its mean to the length
integral. Fine cells of zero mass have zero \(A_w\)-averages,
by full support on every hull. Removing those averages in the
length integral costs \(o(1)\) again, by summing the lengths
of boundary cells times the interval densities for the regular
words and using total mass for the thin words. This proves
(LB53). In particular one cannot simply exchange the sampled
latent word with a posterior draw while keeping the exact
scalar fixed. The comparison through the finer partition avoids
that exchange.

Put \(l=n-k\) and \(J_w=J+\log_2 W_w\). Change coordinates to
the normalized hull in each term of (LB53). The right hand
side becomes
\[
          \sum_{|w|=k}\nu[w]\int
                   \min\left(U_l^{w,\bar w p}(1,z),
                                   F_{J_w}^{w,\bar w p}(z)\right)
                                        dz+o(1).                \tag{LB54}
\]
Here \(U_l^{w,\bar w p}(1,\cdot)\) uses the conditional sign
likelihood after \(w\) as in §9 and \(F\) is the true cell
density in that chart with the induced grid. For \(l=0\)
the uniform filling is simply the unit interval density.
Negative \(J_w\) are allowed. Their grid has length greater
than one.

### Taking the width limit

When \(l\to\infty\) the first density in (LB54) can be replaced
in \(L^1(dz)\) by the actual conditional density at bit level
\(c_\ell l+O(1)\), taking an offset and origin nested with
the second. Indeed (LB41) with the constant test and the
actual-grid comparison give this at the terminal averages.
Removing the averages in length costs \(o(1)\) by the ordinary
boundary estimate used in (LB53). The proof applies uniformly
under earlier-word conditionings, as follows. Replace the
stationary input by its uniformly bounded likelihood, frozen
on a fixed initial length to any prescribed uniform accuracy.
On a depth-\(l\) word, uniform filling with the conditional
word mass differs in total variation from inserting the frozen
initial likelihood by at most that same approximation error.
The latter likelihood only weights the assigned components
at every tested cut. Then remove the approximation. This is
also valid with the common fractional bit origin as in (LB52).

If \(J_w\to+\infty\), the conditional integral in (LB54)
therefore agrees up to \(o(1)\) with
\(K(l,J_w/c_\ell)\) by (LB52), uniformly along such sequences.
If \(J_w\to-\infty\) the integral is at most \(2^{J_w}\)
since the second density has that upper bound and the first
is supported on \([0,1]\). If \(J_w\) stays bounded and
\(l\to\infty\), the second density is bounded and the first
tends to zero in length measure uniformly in charts by the
comparison just proved and (LB47). Thus the integral vanishes.
When \(l\) stays bounded and \(J_w\to+\infty\) use (LB47)
on the second density and boundedness of the first. These
statements also follow by taking subsequences in the ratios
of the two levels, so no uniform limiting comparison near a
discontinuous pair \((l,J_w)=(0,0)\) is assumed.

Under the weights \(\nu[w]\), if \(l/\sqrt n\to b<\infty\),
\[
         \frac{J_w}{c_\ell\sqrt n}
                 \Longrightarrow b+(u-\sigma_\phi Z_0)/\chi
\]
by the width central limit theorem, since \(k/n\to1\).
The right hand side has no atom at zero. Thus (LB54) gives the
first two cases of (LB51), using boundedness of the integral
by one. If \(l/\sqrt n\to\infty\), then
\(J_w/(c_\ell l)\to1\) in probability by the width maximal
bound. This gives the last case by (LB52), completing the proof.

For instance at \(u=0\) the crossover is the mean arcsine
probability over a centered Gaussian displacement of the
remaining horizon. No extra random chart is used in any of
these comparisons.
