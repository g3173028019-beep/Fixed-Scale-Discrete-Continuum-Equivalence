# A local alternative to the global expansion test

The spectral-gap condition in [CS](closure-review.md) can be replaced by **single-site mass comparisons in one window**. The window may grow arbitrarily slowly. Its stationary mass can tend to zero. The rest of the model can have any number of widely separated components and arbitrarily severe bottlenecks. The key is to remove exiting edges by conditioning the transition, which costs little in relative entropy per tick even when a long trajectory would almost certainly exit.

## 1. Finite hierarchy at the same integer

**Theorem CE.** In [Theorem 16](finite-test.md) retain the word errors, finite lattice box, jump bound, reversibility and averaged waiting test (40). Replace (39) as follows, measuring distances in spacing units. Take a common integer \(D\ge 1\), and a site \(o_j\) of maximal mass in the model. In a window of radius \(R_j\to\infty\), require
\[
 D<|x-o_j|\le R_j
  \quad\Longrightarrow\quad
  \text{there exists }y\text{ with }|y-x|\le D,\quad \pi_y\ge 2\pi_x .
                                                               \tag{CE1}
\]
The neighbor may lie outside the window. One may prescribe **any** diverging sequence of finite window radii. Equivalently, require witnesses with arbitrarily large simultaneous depth and window radius, with all constants fixed. The resulting criterion still characterizes exact complete-cutoff existence in the same dimension at freely chosen high-rank times.

**Necessity.** A family satisfying (39) satisfies (CE1) everywhere after one common choice of \(D\). Indeed, balls about a maximum-mass site have mass \(>1/2\) within a uniform radius \(D_0\) by packing and expansion, as in CS. About any other site \(x\) grow balls by the fixed expansion radius for \(k\) steps, with \(k\) fixed so large that the growth factor \((1+h)^k\) exceeds twice the packing bound there. Either a site of mass at least \(2\pi_x\) is present or the ball already has mass greater than half, so it meets the core ball about the maximum. The latter possibility implies \(|x-o_j|\le D_0+k r\), where \(r,h\) are the expansion constants. Increase \(D\) accordingly.

**Relative concentration and a limiting gap.** Write \(p_j=\pi_{o_j}\), so \(p_j\ge(2Cj+1)^{-n}\). Follow moves in (CE1) to heavier sites until first entering the core or leaving the window. From any site at distance \(s\le R_j/2\) at least \((s-D)_+/D\) moves are needed. Hence
\[
             \pi_x/p_j\le 2^{-(s-D)_+/D}\quad(s\le R_j/2).
\]
On \(A_j=B(o_j,R_j/2)\) this gives a uniform exponential tail for the relative weights by packing. The outbound flow divided by \(\pi(A_j)\) tends to zero by the bounded jumps, since only the outer shell of fixed thickness contributes. Translate the anchors to zero and take coordinatewise limits of \(\pi_x/p_j\), transitions and emissions locally. On positive limiting sites every row remains stochastic and reversible by bounded degree, bounded jumps and detailed balance. Normalize the limiting relative weights to a probability law. The anchored normalized restrictions to \(A_j\) converge to this law by the relative tail bound. Every positive limiting site outside the core has a neighbor of at least twice its mass within distance \(D\), since there are only finitely many candidates there.

On this limiting support the mass comparisons imply (CR3). Choose one heavier parent for every site outside the core. For \(U\) of mass at most half, if it misses the core then every parent chain from \(U\) exits it. For a first outside site \(y\), the total mass of sites exiting there is at most
\[
                 \pi_y \sum_{k\ge1} (1+2Dk)^n 2^{-k}
\]
by packing at distance at most \(Dk\). Such \(y\) are in the exterior \(D\)-neighborhood. If \(U\) meets the core, enlarge the radius once so the neighborhood of any core point contains one fixed ball of mass at least \(3/4\). Then the exterior mass is at least \(1/4\). This proves the expansion assertion on the limit. The waiting minors also vanish there, since for any fixed positive limiting site \(\pi_x\gtrsim_x p_j\) and \(2^{-j}/p_j\to0\).

## 2. Why a vanishing part still has the right word law

Use \(A=A_j\) and \(s_x=P(x,A)\). On the internal edges take
\[
      \widehat P(x,y)=P(x,y)/s_x,\qquad
      \widehat\pi_x=\pi_xs_x/Z,\qquad Z=\sum_{x\in A}\pi_xs_x .
\]
Only \(x,y\in A\) are retained. Remove zero \(s_x\), which have no incoming internal flow by reversibility. The new chain is stationary reversible, with the old emissions. Write \(\epsilon=1-Z/\pi(A)\), tending to zero. The stationary path law \(\widehat{\mathbb P}_N\) of \(N\) ticks, including sites and emissions, has relative entropy against the original approximant bounded by
\[
 \operatorname{KL}(\widehat{\mathbb P}_N\Vert\mathbb P_N)
 \le\log(1/Z)+\frac{N-1}{Z}\sum_{x\in A}\pi_xs_x\log(1/s_x)
 \le\log(1/Z)+(N-1)\frac{\epsilon}{1-\epsilon}.                 \tag{CE2}
\]
Indeed the initial ratio is \(s_x/Z\) and each path step contributes \(1/s_x\). The second estimate uses \(s\log(1/s)\le1-s\). In particular (CE2) is \(o(N)\) for \(N=\lfloor c j\rfloor\), any fixed \(0<c\le1\). The weighted conditioning changes the anchored restricted site law by \(o(1)\) in total variation and leaves every fixed interior row unchanged eventually.

For any fixed word \(w\) and tolerance \(\eta>0\), the target probability that its empirical frequency among overlapping positions in \(N\) outputs differs from its stationary probability by more than \(\eta\) is at most \(2e^{-c(w,\eta)N}\) for large \(N\). Here is a direct justification. The process consisting of the smooth state and its sampled emission has a uniform one-step minorization of size \(\beta>0\) by positivity and compactness of the heat kernel. Couple two futures by using the common minorizing part at each tick. Their expected number of differing sites including the starting tick is at most \(1/\beta\).
Changing one emission changes the count by at most \(|w|\). Hence the Doob martingale of the count on exposing one full tick at a time has conditional ranges at most \(|w|/\beta\). The bounded-difference exponential estimate gives the claim, since the expected count is \((N-|w|+1)p(w)\).

Choose \(c\) so small that the alphabet cardinality \(b_*\) satisfies \(c\log b_*<\log2\). The absolute errors in Theorem 16 give output total variation at horizon \(N\) at most \(b_*^N2^{-j}\). Thus the deviation event \(E\) still has probability at most \(e^{-c' N}\) in the original approximant. The binary entropy inequality
\[
        \widehat{\mathbb P}_N(E)\log(1/\mathbb P_N(E))
                \le \operatorname{KL}(\widehat{\mathbb P}_N\Vert\mathbb P_N)
                       +\log2
\]
follows by grouping paths into the two events and using convexity. Consequently the conditioned stationary chain has empirical frequencies converging in probability to the target probabilities. Boundedness and stationarity identify their expectations with its own word probabilities, which therefore converge too.

The local limit in §1 now realizes the exact target word law by tightness and bounded jumps. The waiting argument in [Theorem 16, §3](finite-test.md) and the auxiliary-gap correction of [CS](closure-review.md) give the exact comparison at the same integer. This proves CE. In particular (39) can be dropped on the entire exterior even if the window grows more slowly than \(\log\log j\).

## 3. Fixed high-rank schedules and an intrinsic local formulation

The same argument treats [Theorem 13](word-closure.md) without (40). Fix a finite list of rank \(>n\), and sample step indices independently uniformly, recording the chosen index at each tick along with its output. Use the index at tick \(k\) for the transition to tick \(k+1\). The random-schedule law determines every prescribed finite mixed law by conditioning on the indices. The augmented smooth chain still has uniform minorization, using the minimum over the finite list of heat kernels.

For sufficiency it is enough to have models and horizons \(N_j\to\infty\) for which the augmented output laws are within \(e^{-cN_j}\) in total variation at that horizon, for one fixed \(c>0\), and anchors satisfying
\[
    \log(1/\pi_{o_j})=o(N_j),\qquad
    \max_{x\in B(o_j,R_j)}\pi_x\le C'\pi_{o_j}
\]
with (CE1) in that window. Use \(B(o_j,R_j/3)\) as the retained region. The relative tail bound there still follows by stopping ascent at the first exit from the half-radius ball or entry into the core. Finite-depth pointwise convergence alone allows a diagonal choice of horizons with the total variation bound. The anchor estimate must hold for the same choice.

Use \(s_x\) from the **average** transition and normalize the entire internal marked kernel
\[
     \mathbb P(i,y\mid x)=P_i(x,y)/(|T|s_x),\qquad y\in A .
\]
The restricted site law \(\pi_xs_x/Z\) is stationary by reversibility of the average. This intermediate process may choose indices nonuniformly near the boundary. Estimate (CE2) applies unchanged on recording the transition indices, with at most \(N\) transitions for \(N\) recorded indices. Every fixed interior site recovers the uniform schedule and all original rows in the limit. With arbitrary separated positions take converging relative positions on bounded balls as in CS. Concentration then gives every exact mixed word identity. The limit has (CR3) and finite spectral row support by high-rank interpolation, so CS applies without a change of dimension.

Conversely an exact complete-cutoff witness at freely chosen high-rank steps supplies this condition by its gap and fixed maximal atom. One can instead clamp to finite boxes with exponentially small horizon error by taking their radii sufficiently large, as in [Theorem 16](finite-test.md). This is an existential equivalence at free times and sufficiently weak fixed readout. No conclusion for a prescribed early cutoff is made.

## 4. What exponential decay alone buys

A local exponential **growth** estimate toward higher masses suffices for (CE1). For example, assume at every site under test that
\(\pi(B(x,r))\ge c_1 e^{c_2 r}\pi_x\)
at one fixed radius \(r\) so large that \(c_1e^{c_2r}>2(1+2r)^n\). Packing gives the heavier neighbor. One can also allow failure at sites of mass \(o(\pi_{o_j})\) uniformly in the tested window if the inner restricted masses remain relatively tight and their relative boundary flows vanish. Indeed these are the only estimates needed before passing to the limit, and every positive limiting site still satisfies the ascent condition outside the core.

A global exponential **upper tail** about one anchor is a different assumption. Suppose it replaces (39) in Theorem 16, or is imposed uniformly in a convergent family for Theorem 13. It gives an exact complete-cutoff comparison in **at most one extra dimension**, without any rank bound on individual energy spaces. Indeed the tail gives tightness directly, so the anchored limit is an exact countable reversible readout. Its rows are uniformly spectrally finite by (40) in the single-time case or by interpolation in the high-rank case. In symmetric counting coordinates the isometry \(J\) has unit column \(\sqrt\pi\), exponentially decaying in ambient distance. It satisfies (US4) of [US](../dcet21/unbounded_signed.md) by (29). Round the separated sites injectively to a fine integer grid, adjoin zero rows on all unused grid sites, and include lattice adjacency and the bounded-displacement step edges. The resulting graph has uniform growth \(O(R^n)\), and graph distance from the anchor is at most a constant times one plus the original Euclidean distance. Thus (US1) holds. The bounded-mark splitting of US §2 gives its finite mark alphabet, preserving these bounds. Theorem US applies in dimension \(n+1\).

There is a same-integer refinement for spatially sparse limits. Suppose \(n>1\) and, in every ambient ball of radius \(R\ge2\), the limiting sites have cardinality at most
\[
           C R^n/\log^b(2+R),\qquad b> n(n+1)/(n-1).
\]
The original support graph can have arbitrarily long detours. We can nevertheless make (US1) hold **without filling the grid**. After rounding and anchoring at zero, at each dyadic scale \(s=1,2,4,\ldots\) use the aligned half-open cubes of side \(s\) containing old sites. Choose the corner of each closed cube nearest zero. Connect each old site to its unit-cube corner and each chosen corner to its parent's corner by a coordinate path, taking unit lattice steps. Give all additional sites zero rows and retain the old step edges. A site of radius \(R\) reaches zero in \(O(1+R)\) steps since the selected ancestor corner is zero once the scale exceeds its maximum coordinate modulus.

Inside a ball of radius \(R\), the contributions of all scales \(s\ge R\) lie on the coordinate lines of a single dyadic grid of spacing between \(R\) and \(2R\), hence cost \(O(R)\) vertices altogether. At \(s<R\) every contributing cube contains a site in a fixed enlargement of the ball. Its paths cost in total at most
\[
          C s\min\left\{R^n/\log^b(2+R),\ (R/s)^n\right\}.
\]
Summing over dyadic \(s\), splitting at \(\log^{b/n}(2+R)\), gives \(O(R^n/\log^{b(1-1/n)}(2+R))\). Bounded jumps transfer this ambient bound to graph balls. Since \(b(1-1/n)>n+1\), the endpoint of US now supplies dimension \(n\).

An upper tail alone need not imply local ascent for the *given* masses. On the half-line use weights proportional to \(e^{-k}\) at \(k=2^l\), \(l\ge1\), and \(e^{-3k}\) at all other nonnegative integers. The total tail is \(O(e^{-R})\), but every fixed-radius exterior neighborhood of a distant single spike has negligible mass relative to that spike. This distinguishes the hypotheses on a witness. It does not disprove the possibility of a same-dimensional replacement for general exponentially tight word laws.
