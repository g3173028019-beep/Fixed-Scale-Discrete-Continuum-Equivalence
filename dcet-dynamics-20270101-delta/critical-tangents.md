# Critical log-density clocks and conditional dissipation

Use the actual critical sign law, [the late-suffix estimates](arcsine.md) and nested dyadic grids. All statements concern a fixed sufficiently weak positive cosine parameter at \(h=\chi\). Logarithms are natural. The results below isolate the transfer needed when a pair of independently lifted histories has the same scalar, including when the lift is selected using the entire scalar or history.

## 1. The universal record clock

For a standard Brownian motion \(B\), \(v>0\), deterministic \(a\ge0\) and \(t\ge a\), write
\[
 X=vB,\qquad M^a(t)=\max_{a\le u\le t}X(u),\qquad
 \mathcal R^a=\{t\ge a:X(t)=M^a(t)\}.
\]
For \(r\) sufficiently small put \(h_*(r)=\sqrt{r\log\log(1/r)}\). Use one convention for Hausdorff measure on the time line. There is a universal deterministic constant \(C_*>0\) such that almost surely, as measures,
\[
                    dM^a=C_*v\,\mathcal H^{h_*}|_{\mathcal R^a}.
                                                                \tag{CT1}
\]
This holds simultaneously for any countable list of deterministic starts \(a\), and under any coupling of two such processes. In particular restrictions of the two clocks, even with different starts, agree exactly on the common record set when the variance parameters agree. The conclusion persists if the joint law has only absolutely continuous Brownian marginals; independence and adaptedness to the other process are unnecessary.

Indeed [Lévy's identity, Pitman and Yor, equation (78)](https://www.stat.berkeley.edu/~aldous/205B/pitman_yor_guide_bm.pdf#page=42) identifies the reflected process and its regulator after subtracting the start and dividing by \(v\), in joint process law, with absolute Brownian motion and its local time at zero. The [exact Brownian zero-set measure theorem, Perkins](https://link.springer.com/content/pdf/10.1007/BF00542642.pdf#page=1) identifies that local time, up to a deterministic positive normalization, with the gauge measure on the zero set. Apply it at rational time endpoints and use uniqueness of locally finite Borel measures. The transferred equality is a path property: gauge measure on a compact zero set in a fixed compact interval is measurable via finite rational open covers, and the reflected zero set is determined by the path. Thus after a null set is removed it holds on **all** Borel subsets of the time line, including sets selected by either path.

For one restricted interval \([l,r]\subset(a,\infty)\), if a nonnegative measure \(dD\) satisfies
\[
                     dD\le dM^a,\qquad dD\le d\widetilde M^{a'},
\]
then \(dD\) lives on the common record set. On that set the two nonnegative defect measures \(dM^a-dD\) and \(d\widetilde M^{a'}-dD\) are identical. This last sentence concerns restrictions to the common set; neither of the two full defects is necessarily small.

## 2. Log-density increments as predictable positive measures

Let \(Y_j\) be the nested dyadic cells of mesh \(2^{-j}\) containing the observed scalar in any prescribed chart, with any common grid translation. Let \(V_N\) be an additional finite observation, for example \(Z_{\lfloor aN\rfloor}\). Use the true reference law in defining
\[
 \begin{split}
 d_N(j)&=j\log2+\log\Pr(Y_j),\\
 d_N^V(j)&=j\log2+\log\Pr(Y_j,V_N),\\
 \mathcal F_j&=\sigma(Y_j,V_N).
 \end{split}
\]
The probabilities are evaluated at the sampled values. Conditioning on \(V_N\) instead of using its joint probability changes only a term constant in \(j\). Put \(t_j=j\log2/(\chi N)\), and interpolate \(D_N=d_N/\sqrt N,\ D_N^V=d_N^V/\sqrt N\) at these times. Write \(p_j\) and \(q_j\) for the two child probability vectors conditional on \(Y_j\) and on \((Y_j,V_N)\), respectively. Define \(d_j={\rm KL}(q_j\Vert p_j)\), with zero-mass entries omitted. Then
\[
       d_N^V(j+1)-d_N(j+1)-d_N^V(j)+d_N(j)
                      =\log\frac{q_j(e)}{p_j(e)}              \tag{CT2}
\]
at the actual next child \(e\). Its conditional mean given \(\mathcal F_j\) is \(d_j\ge0\). Similarly the increments of \(d_N\) have conditional means \(b_j={\rm KL}(p_j\Vert(1/2,1/2))\) under \(\sigma(Y_j)\).

Fix a compact time interval \(I\) in the interior of an interval where
\[
                  \mathbb E\sum_{t_j\in I^+}(d_j+b_j)=O(\sqrt N)
                                                                    \tag{CT3}
\]
for a fixed slightly enlarged interval \(I^+\). Then, uniformly over partial sums with endpoints in \(I\), the realized sums in (CT2) differ from their predictable sums by \(o_{\Pr}(\sqrt N)\). The same holds for \(d_N\) and the \(b_j\)'s. This is a probability statement about the sampled inputs, not an assertion that the two martingales use the same filtration.

For a proof set \(U=q_j(e)/p_j(e)\) at the sampled child. Then \(\mathbb E U\le2\): condition on \(Y_j\) and bound \(q_j(e)\le1\) before averaging over the two children under \(p_j\). Under the finer conditioning,
\[
              \mathbb E[\log U+U^{-1}-1\mid\mathcal F_j]\le d_j .
\]
The missing nonnegative \(p_j\)-mass where \(q_j=0\) accounts for the possible inequality. Use for \(u>0\)
\[
             (\log u)^2\le C(1+\log_+u)(\log u+u^{-1}-1),
\]
which follows by Taylor expansion at one and comparison at zero and infinity. Truncate the positive log at \(6\log N\). The omitted contribution to the second moment is \(O(N^{-3})\) per step since \(x^2\le C e^{x/2}\) for \(x\ge0\) and \(\mathbb E U\le2\). Thus
\[
     \mathbb E\sum_{t_j\in I^+}
              \big((\log U_j)^2+d_j^2\big)=O(\sqrt N\log N).
                                                                  \tag{CT4}
\]
For \(b_j\) the comparison to the fair law has likelihood ratio at most two. The corresponding estimate is \(O(\sqrt N)\). Martingale orthogonality and the \(L^2\) maximal inequality after division by \(\sqrt N\) prove both uniform approximations.

### Application to the critical process

For \(V_N=Z_{\lfloor aN\rfloor}\), on any compact interval in \(a<t<a/\theta\), \(\theta=\chi/\chi_2\), (CT3) holds. The sum of expected \(d_j\)'s telescopes and is bounded by the initial conditional entropy of \(V_N\) given the coarse cell, which is \(O(\sqrt N)\) by [arcsine (6)](arcsine.md). The expected child defects \(b_j\) telescope likewise, and are bounded by the final mean \(d_N(j)\) minus an initial lower bound. The final mean is \(O(\sqrt N)\) by (1),(6) there and the initial mean is nonnegative after taking the root cell to contain the entire support, or bounded below by a constant for a translated grid.

Jointly with the functional central limit theorem, [arcsine (1)](arcsine.md) gives \(D_N^V\to M^a\) in law on these compact intervals. For completeness use (1) at deterministic mesh indices with strict margins; its failure probabilities are polynomially small to arbitrary fixed order. The endpoints \(t_j\) are the actual mesh horizons and range over a compact interval, so the union bound costs \(O(N)\), and the strict margins keep the proof of (1) uniform. Width hitting depths divided by \(N\) approach \(t_j\) uniformly in probability by the maximal bound on the centered width potential. The maximum over the corresponding suffix differs by \(o_{\Pr}(1)\) on the normalized scale by tight moduli of the rescaled paths. Alternatively one may take finite dense lists of times and use the two positive approximants just obtained.

Consequently the processes \(D_N\), together with both positive measures
\[
       N^{-1/2}\sum_j b_j\delta_{t_j},\qquad
       N^{-1/2}\sum_j d_j\delta_{t_j},
\]
are locally tight. In every joint limit on such an interval they have the form \(D,dD,dM^a-dD\) with \(D\) continuous. Indeed the two positive cumulative approximants add to the increments of \(D_N^V\) up to uniformly vanishing error, so each has a tight continuous modulus in the limit; the level at one time is tight by (6). This proves
\[
                            0\le dD\le dM^a .                    \tag{CT5}
\]
All statements pass to measures with sampled-input densities bounded by a common constant, using the **original** probabilities in every log density. In this case limiting path laws are dominated by the original weak limiting laws along joint convergent subsequences. In particular it is legitimate to lift two histories over their scalar common part and then restrict to further joint events, even if the events are not stopping-time events. The logarithmic difference estimate is first proved unconditionally and only then transferred by domination.


## 3. Local total variation and the two-grid comparison

At a fixed depth \(l\ge1\) write
\[
 \tau_{j,l}=\operatorname{TV}\big(
        \Pr(Y_{j+l}\in\cdot\mid Y_j,V_N),
        \Pr(Y_{j+l}\in\cdot\mid Y_j)\big)
\]
using the supremum over events. Conditional chain rule and Pinsker give
\[
            \tau_{j,l}^2\le \tfrac12
                   \mathbb E\!\left[\sum_{i=j}^{j+l-1}d_i
                                                     \mid\mathcal F_j\right].
\]
For each residue class of \(j\) modulo \(l\) the differences between the actual sums inside the conditional expectation and their expectations are martingale differences over disjoint blocks. By (CT4) their summed second moments are \(O_l(\sqrt N\log N)\). Hence uniformly in cumulative sums the conditional and actual block costs differ by \(o_{\Pr}(\sqrt N)\) after summing over the fixed number of residue classes. Consequently every joint weak limit on the interval satisfies the measure inequality
\[
   \lim_{\rm weak}\ \frac1{\sqrt N}\sum_j\tau_{j,l}^2\delta_{t_j}
                        \le\frac l2(dM^a-dD).                     \tag{CT6}
\]
This means domination almost surely in any joint subsequential weak limit. One can first prove the bound on rational intervals by the martingale estimates and then use the continuous cumulative upper bound. A fixed integer shift of the indices has no effect on this statement.

Take also the nested grid translated by \(1/3\). Both the unconditional and prefix-joint log densities change by \(o_{\Pr}(1)\) after normalization, uniformly on compact time intervals. Indeed at a given mesh every cell intersects at most two half-open cells of the other grid. The expectation of the ratio of the second sampled mass to the first is at most two by summing the intersecting masses, also for joint masses by retaining the same prefix on each side. Use both ratio directions, the exponential log tail and a union bound over \(O(N)\) indices. Thus the limiting measures of (CT5) are the same on both grids.

For fixed \(b,l\ge0\) compare the conditional distributions between levels \(j-b\) and \(j+l\). Under a coupling of two histories over the **same scalar** the two unconditional distributions are identical. Use the original reference probabilities in every test; the joint coupling need not itself have those conditional probabilities. Denote the TV distance between the two prefix-conditioned distributions by \(T_{j,b,l}\), taking the larger value over both grids. By the triangle inequality and (CT6) at depth \(b+l\), every joint weak limit satisfies
\[
  \lim_{\rm weak}\ \frac1{\sqrt N}\sum_j T_{j,b,l}^2\delta_{t_j}
       \le 2(b+l)\big(dM^a+d\widetilde M^{a'}-2dD\big) .
                                                                  \tag{CT7}
\]
Here \(a,a'\) are the two prefix depths divided by \(N\), and the use is restricted to common strict late-suffix intervals. This still holds if one selects a subset of indices using both samples and the whole time path, since the squared defects are nonnegative. For selection on a limiting record set, take the weak limit jointly with the selected counting measure. The selected squared-error measure is dominated by both the selected counting measure and the right side of (CT7). This avoids substituting a potentially non-continuity set directly into weak convergence.

### 3.1. Turning cell comparisons into equality of entire Radon sceneries

Suppose along a selected sequence \(T_{j,b,l}\to0\) for every fixed \(b,l\). Denote by \(\sigma_i\) the original scalar law conditioned on the chosen prefix of side \(i\). If their centered blowups about the common \(Y\) at scale \(r_j=2^{-j}\), each divided by its own positive normalizer \(m_i\), tend vaguely to Radon measures \(\tau_i\) with positive mass on \([-1,1]\), then these two measures are proportional.

Indeed for any \(M>2\) take \(b\) with \(2^b/6>M+2\). One of the two parent grids places \(Y\) at least \(2^b r_j/6\) away from the boundary of its level-\(j-b\) cell \(I\), since the boundary sets are separated modulo that mesh by a third of the mesh. Use that same cell on both sides. The ratios \(\sigma_i(I)/m_i\) stay bounded above and away from zero by vague convergence, using a compactly supported upper cutoff on \([-2^b,2^b]\) and a positive lower bump on \([-1,1]\). A continuous test supported on \([-M,M]\) is approximated in scaled coordinates by a function of the subcells to the modulus of continuity at \(2^{-l}\). Conditional means given \(I\) therefore agree in the limit, taking \(j\) and then \(l\) to infinity. Dividing by the corresponding means for one fixed nonnegative reference test equal to one on \([-1,1]\) and supported in \([-2,2]\) removes the normalization factors. The same reference works for all \(M\), proving proportionality without an a priori doubling estimate.


## 4. Log likelihood at observable stopping levels

The following additional estimate yields **absolute** variation across consecutive selected levels, not just the signed net change. It uses a square-root likelihood to avoid any lower bound on rare child probabilities.

Let \(\mathcal G_j=\sigma(Y_j)\) for a fixed nested grid, and \(\mathcal F_j=\mathcal G_j\vee\sigma(V_N)\). Include any independent initial common grid randomness in both filtrations. Put
\[
            A_j=\log\frac{\Pr(Y_j,V_N)}{\Pr(Y_j)}
                              =\log\Pr(V_N\mid Y_j).
\]
Here the actual sampled values are inserted, so increments equal those of the log likelihood conditional versus unconditional. Let \(\tau_0\le\cdots\le\tau_s\) be bounded integer **\(\mathcal G\)-stopping times** inside a deterministic grid interval. Pad by repetitions to a deterministic length \(s\) if needed. For the realized increment \(X_i=A_{\tau_{i+1}}-A_{\tau_i}\) and the affinity \(H_i\) of the two conditional distributions of the next stopped cell with its time, given respectively \(\mathcal F_{\tau_i}\) and \(\mathcal G_{\tau_i}\), one has
\[
       \mathbb E[e^{-X_i/2}\mid\mathcal F_{\tau_i}]=H_i\le1,
             \qquad
       \mathbb E[e^{-X_i}\mid\mathcal F_{\tau_i}]\le1 .           \tag{CT8}
\]
The stopping rule is common to both distributions. Starting from a realized stopping cell, each allowed terminal cell has likelihood ratio \(q/p=e^{X_i}\) by Bayes' formula, since the stopped histories are determined by those cells. Its contribution to the first expectation is \(\sqrt{pq}\) and to the second is \(p\) on the \(q\)-support. This also proves the formula when some conditional supports vanish. For conditional probabilities computed directly in the stopped sigma fields the same statement holds.

Define \(g(x)=x/2+e^{-x/2}-1\ge0\). Summing the identity for \(g\) gives
\[
 \sum_{i<s}g(X_i)+\sum_{i<s}(1-H_i)
      =\tfrac12(A_{\tau_s}-A_{\tau_0})
                   +\sum_{i<s}(e^{-X_i/2}-H_i).                 \tag{CT9}
\]
The last sum is a martingale with conditional variances at most one; its maximum over all initial intervals is \(O_{\Pr}(\sqrt s)\). In particular for \(s\le C_K\sqrt N\), at each fixed \(K\) the error divided by \(\sqrt N\) tends to zero, simultaneously for all consecutive sublists. Both nonnegative sums on the left are therefore controlled on every such sublist by the signed net change and \(o_{\Pr}(\sqrt N)\). If the count is tight on this scale use deterministic truncation first. The stopping times themselves must be observable in the specified filtration, but a subsequent choice of sublist or restriction of the event may use the entire paired realization.

For a sublist of length \(r\), put \(G=\sum g(X_i)\) on it. Since \(|x|\le C(g(x)+\sqrt{g(x)})\) for all real \(x\), Taylor expansion at zero and comparison at infinity give
\[
        \sum |X_i|\le C(G+\sqrt{rG}),\qquad
        \sum\operatorname{TV}_i^2\le2\sum(1-H_i).               \tag{CT10}
\]
The second estimate compares distributions out to the next stopping time by Cauchy–Schwarz on their square roots. In particular if \(r=O(K\sqrt N)\) and the signed net change is \(o(K\sqrt N)\), then the total absolute variation is \(o(K\sqrt N)\), in the order \(N\to\infty\) first and then \(K\to\infty\). No multiplication by the number of dyadic levels skipped by a stopping interval enters the estimate.

For example take the successive first crossings of fixed-spaced levels of the observed log density \(d_N(j)\) after a deterministic start, capped at the final index. With level spacing greater than \(\log2\) there are no multiple crossings at one step apart from repeated terminal padding, because upward increments are bounded by \(\log2\). Add the two deterministic endpoints to the stopped list. Its signed net change is that of \(d_N^V-d_N\) on the full interval. On events where the observed increase is at least \(K\sqrt N\) and the prefix-joint increase is at most \((K+o(K))\sqrt N\), (CT9)–(CT10) apply with the stated absolute variation conclusion. The same proof works separately for the second marginal lift; it is the same observed stopping list.

**Order of conditioning.** All small probability estimates are first made under the original reference law and transferred to the joint experiment by marginal domination. They survive restriction to an event of probability bounded below as \(N\to\infty\) at each fixed \(K\); no bound uniform as \(K\to\infty\) is required for the vanishing martingale error. In particular conditioning on a rare event chosen by the observed log-density rise does not itself alter the square-root martingale calculation, as long as the reference probabilities in \(A_j\) and both conditional vectors remain the original ones. A direct application of (CT8) under the conditioned probability would generally be false.

One can also control (CT6)–(CT7) without a functional weak limit on such events. The residue-class estimates show that the sum of block TV squares over the selected levels is at most \(l/2\) times the full signed net change plus \(o_{\Pr}(\sqrt N)\) if the levels are distinct, for a fixed depth \(l\) and a slightly enlarged deterministic endpoint interval. Fixed shifts of either endpoint change only \(O_l(1)\) dyadic terms, negligible by (CT4). Common translations of the grids are handled by the two-grid estimate. This gives both the fixed-resolution tests and the absolute variation tests on a single observable list.


## 5. Oscillation on arbitrarily selected disjoint intervals

There is a stronger pathwise comparison for the density processes against the fair reference. It allows an arbitrary anticipative selection of disjoint intervals, even depending on the other lifted history and on all later digits. Let \(M_j\) be the martingale part of either \(d_N(j)\) under \(\mathcal G_j\) or \(d_N^V(j)\) under \(\mathcal F_j\). Thus
\[
       \Delta M_{j+1}=\log(2p(e))-b_j^*,\qquad
                   b_j^*=\mathrm{KL}(p\Vert(1/2,1/2)),
\]
where \(p\) is the relevant conditional child vector. Use a finite deterministic index window \([j_0,j_1]\) and write \(B=\sum_{j_0\le j<j_1}b_j^*\). Fix \(K>0\), \(0<\eta\le1\). On \(B\le2K\sqrt N\), simultaneously over all collections of at most \(\eta K\sqrt N\) intervals with disjoint interiors inside that window,
\[
       \sum_I \operatorname{osc}_I M
                \le C\sqrt\eta\,K\sqrt N+o_{\Pr}(\sqrt N).
                                                                  \tag{CT11}
\]
Here \(C\) is absolute and failure is unconditionally negligible with \(N\) first. Use piecewise linear interpolation if intervals have fractional endpoints. The error can be taken to be \(2N^{3/8}\) with failure probability \(O((1+K)N^{-1/4})\) for each fixed \(\eta\), independently of the window length and the conditional probability vectors.

**Proof.** Conditional second and fourth moments of each centered increment are bounded by \(C_0 b_j^*\) for an absolute \(C_0\). Indeed \(u|\log u|^r\le C_r(u\log u-u+1)\) for \(0\le u\le2\), \(r=2,4\), by comparison at zero and a Taylor estimate near one. Sum with the fair weights for \(u=2p(e)\) and center by Jensen. Stop including increments just before the next predictable cost would exceed \(2K\sqrt N\). On the event in question no increments are affected. Use the stopped process for all estimates. For any deterministic \(c\ge1\), start a tracking path \(Z\) at \(M_{j_0}\) and update by projecting \(Z_j\) onto
\([M_{j+1}-c/2,M_{j+1}+c/2]\) to obtain \(Z_{j+1}\). Put \(R_j=M_j-Z_j\). Then \(|R_j|\le c/2\) and
\[
       R_{j+1}\Delta Z_{j+1}=(c/2)|\Delta Z_{j+1}|.
\]
Expanding \((R_j+\Delta M_{j+1})^2=(R_{j+1}+\Delta Z_{j+1})^2\) and summing gives the deterministic bound
\[
     \sum_j|\Delta Z_{j+1}|
       \le\sum_j\frac{2R_j}{c}\Delta M_{j+1}
                       +\frac1c\sum_j(\Delta M_{j+1})^2 .
\]
The first term is a martingale transform of variance at most \(2C_0K\sqrt N\). The second sum before division by \(c\), minus its conditional second-moment sum, is another martingale with variance at most \(2C_0K\sqrt N\) by the fourth-moment bound. Its predictable sum is at most \(2C_0K\sqrt N\). Chebyshev at \(N^{3/8}\) gives the asserted probability bound. For any family of \(s\) disjoint intervals the left side of (CT11) is at most \(sc+\sum_j|\Delta Z_{j+1}|\), by the uniform tracking error. Choosing \(c=\eta^{-1/2}\) proves (CT11), with \(C=1+2C_0\). No conditioning on, or enumeration of, the interval selection was used.

For a fixed finite number of such martingales the same conclusion holds simultaneously by a union bound and marginal domination. In particular the log-likelihood noise of \(d_N^V-d_N\) has this oscillation bound with twice the constant when the two separate budgets hold. The two filtrations need not coincide. If a window is selected anticipatively inside a larger deterministic one, the budget here is required on the containing deterministic window. An alternative is to divide a longer horizon at predictable budget crossings before applying the same argument to individual blocks.


## 6. A common large rise with small relative dissipation

Suppose the two inputs have marginals dominated by a fixed multiple of \(\nu\), independent of \(N,K\) as for a fixed common-part coupling, and the same scalar. Fix \(0<a<b\) and \(\theta b<k<a\). Put \(i(t)=\lfloor\chi Nt/\log2\rfloor\). Consider the event defined by the observed scalar alone
\[
             \mathcal E_{K,N}=\{d_N(i(b))-d_N(i(a))\ge K\sqrt N\}.
\]
For a constant \(C\) and all sufficiently large \(K\),
\[
     \liminf_{N\to\infty}\Pr(\mathcal E_{K,N})
         \ \ge\ \exp\!\left[-\frac{(K+C)^2}{2v^2(b-a)}\right].
                                                                  \tag{CT12}
\]
On this event, with conditional probability tending to one in the order \(N\) first and then \(K\), both net log likelihood increments for \(V_N=Z_{\lfloor kN\rfloor}\) are \(o(K\sqrt N)\). In fact their upper bounds can be taken \(C'\sqrt N\) with a sufficiently large fixed \(C'\).

**Proof.** The one-sided envelope of [arcsine (7)–(9)](arcsine.md), at the two separately rescaled horizons, gives
\[
                  D(b)\ge X(b),\qquad D(a)\le X(a)+V_a
\]
in any joint subsequential limit. Here \(V_a<\infty\) almost surely is the rescaled backward envelope of that argument, measurable in \(X|_{[0,a]}\). The estimates apply at rounded dyadic horizons by the strict margins or by the bounded change of mesh before normalization. Under a fixed absolutely continuous change of sampled input, \(X\) still has the Brownian law by the conditional functional central limit theorem as in [arcsine §1](arcsine.md); joint envelope inequalities transfer by bounded domination. Choose \(C_0\) with \(\Pr(V_a<C_0)>0\). Brownian independent increments give the product probability for
\[
                     V_a<C_0,\qquad X(b)-X(a)>K+C_0 .
\]
This forces a strict exceedance in the limit. Weak convergence on the open strict-exceedance event gives (CT12), absorbing the polynomial Gaussian tail factor and initial positive probability by taking \(C>C_0\). This does not presume adaptedness of the limiting \(D\).

On either side the normalized prefix-joint increment converges in law to \(M^k(b)-M^k(a)\), bounded above by \(\max_{a\le t\le b}(X(t)-X(a))\). Its upper tail at \(K+C'\) is at most the reflected Gaussian tail with variance \(v^2(b-a)\). Taking \(C'>C\), dividing by (CT12), and using a union bound gives the assertion on the two relative upper errors. The negative part is negligible by (CT2)–(CT4), since the predictable sum is nonnegative. The same estimates show both predictable fair-reference budgets are at most \(2K\sqrt N\) with conditional probability tending to one. Errors of order \(o_{\Pr}(\sqrt N)\) are always transferred at fixed \(K\) first.

Thus for \(s\asymp K\sqrt N\) observable crossing times on this event padded by deterministic endpoints, (CT9)–(CT10) give total absolute likelihood variation \(o_{\Pr}(K\sqrt N)\) on both sides in this iterated conditional limit, and (CT7) gives vanishing average of each fixed local grid TV square. Formula (CT11) independently permits disjoint anticipative windows at the cost stated there. The Brownian exact-measure identity (CT1) is not needed for this large-rise route.


## 7. Fair entropy weights transfer on every subset

A useful strengthening is that there is a common **observable nonnegative weight at each individual dyadic level**. There is no variation loss due to the number of intervals when transferring between these weights. Write \(b_j^V=\mathrm{KL}(q_j\Vert(1/2,1/2))\), and \(b_j=\mathrm{KL}(p_j\Vert(1/2,1/2))\) as before. For an absolute \(C\),
\[
        (\sqrt{b_j^V}-\sqrt{b_j})^2\le C\,d_j .
                                                                  \tag{CT13}
\]
Indeed parametrize a binary probability vector by \((\cos^2 t,\sin^2 t)\), \(0\le t\le\pi/2\). The square root of its relative entropy to the fair vector is Lipschitz in \(t\). At the fair angle use the strictly positive quadratic Taylor coefficient, and at the two endpoints use the bounded derivative of \(t^2\log t\); the remaining compact subintervals are smooth away from the one corner. Arc distance on the quarter circle is bounded by a constant times its chord, which is the distance of the componentwise square roots. Its square is at most \(\mathrm{KL}(q_j\Vert p_j)\) by Jensen applied to the affinity, also on restricted supports. This proves (CT13).

Cauchy–Schwarz yields the pathwise estimate
\[
        \sum_j |b_j^V-b_j|
               \le C'\left(\sum_j d_j\right)^{1/2}
                       \left(\sum_j(b_j^V+b_j)\right)^{1/2}.
                                                                  \tag{CT14}
\]
Thus on the large-rise events of §6, both conditional fair-reference weight arrays differ in total variation from the same unconditional array by \(o_{\Pr}(K\sqrt N)\), in the iterated limit. This applies on **every** random subset of dyadic indices, and \(0\le b_j\le\log2\), so a set carrying a fixed fraction of the increase has at least a constant multiple of \(K\sqrt N\) distinct levels. In particular, if on either input only a small fraction of its conditional fair mass can lie away from a specified set of symbolic record windows, a common large set of levels necessarily meets both record conditions. One need not compare independently sampled crossing times.

For completeness the number of deep excursions of a bounded-increment forward martingale is controlled on the same events by a direct predictable transform. On a deterministic horizon \(O(N)\), start a return interval whenever the drawdown below the running maximum first reaches \(H>0\), ending it at the next return to the maximum. Repeat. Record the martingale increments only while inside such a return interval. This predictable transform is still a martingale with the same uniform increment bound. Each completed interval contributes at least \(H\), while a possible terminal incomplete interval contributes at least minus twice the full absolute maximum. The usual bounded-increment exponential estimate, also for the transform, shows that the number of completed intervals is at most \(C K\sqrt N/H\) with conditional probability tending to one on (CT12), taking \(C\) sufficiently large independently of \(H,K\). Only the thresholds in the tail estimates must dominate the fixed Gaussian rate in (CT12). Extending each return interval backward to the preceding record covers every excursion of depth at least \(H\). Its endpoints may then be anticipative in the dyadic filtration. Estimate (CT11) applies to this collection anyway.


## 8. Critical rigidity for different scalar changes

The [critical decoding proof CR](critical-reading.md) also extends [TR](review-tangents.md) to \(h=\chi\). This section uses the record and endpoint estimates of [the critical comparison](review-one-reading.md), in addition to §§2–7 above.

**Theorem CTR.** At each sufficiently weak fixed positive critical cosine parameter, take any two prescribed finite or infinite histories \(q,q'\) and increasing \(C^5\) diffeomorphisms \(F,G\) of neighborhoods of the unit interval onto their images. The two laws of \(F(T_q(x))\) and \(G(T_{q'}(x))\) have nonzero common part precisely when, after interchanging them if needed, some finite word \(v\), possibly empty, satisfies
\[
       q'=\bar v q,\qquad
       F(a_v(q)+W_v(q)t)=G(t)
                 \quad\text{on a positive }(T_{q'})_*\nu
                                      \text{-measure set}.        \tag{CT15}
\]
For analytic changes the equality must hold identically. In particular the original signed scalar law is mutually singular with every nontrivial translate. Both supports may be intervals with overlapping interiors.

Sufficiency follows by restriction and conditional Gibbs equivalence, and the analytic statement follows by non-atomicity. Suppose (CT15) fails and lift any normalized common part conditionally to a pair with identical transformed scalar \(Y\). Both marginals are dominated by a fixed multiple of \(\nu\). Complete agreement of the two histories after removing a finite word on just one side has probability zero. Indeed if the resulting prescribed charts differ, the one-run argument of [TS14](review-tangents.md) excludes this by testing a fixed block at each of a positive proportion of positions in arbitrarily long common runs. Otherwise failure of (CT15) makes the equalizer null. Thus one may restrict and renormalize on a positive event with a fixed finite first-disagreement bound.

**A common reference law.** Use the equal mixture of the two unconditional scalar distributions as reference. A fair coin chooses the side before generating its input, and the additional variable of §2 includes that coin with \(Z_m\). The observed log densities and predictable fair weights are common on both lifts. Their respective prefix-joint log densities change only by \(-\log2\). Both actual lifted marginals transfer vanishing probability estimates by bounded domination. This does not require the two original unconditioned child vectors to be identical.

At each side, transformed log densities and prefix-joint densities differ from the original ones by \(O_{\Pr}(\log N)\) uniformly over the \(O(N)\) meshes of the time window. Indeed the pulled-back grid meets the original one with bounded multiplicities in both directions by the bi-Lipschitz bounds. The ratio argument of §3 applies, also retaining the same prefix in the two tests. At a sampled cell the ratio of mixture to individual law is at least \(1/2\) and has expectation at most one under that individual law. The same log comparison thus holds for the mixture. Consequently the late-suffix limit and Gaussian selection of (CT12) hold with the same rates. For (CT3), the extra entropy price of the coin is at most \(\log2\); conditioned on the coin the bounded grid intersection counts change the mean prefix cost by at most a constant. Therefore (CT11) is available on the reference space and passes to both lifted marginals.

**Record windows and limits.** Keep the original symbolic widths, probabilities and log ratios on each side in CR §§2–3. Fixed factors on ball radii in the upper tests are absorbed by the derivative bounds. For the lower cell bound (C7), the transformed cylinder meets only a bounded number of boundaries at the indicated mesh and their relative \(\delta\)-neighborhoods pull back to boundedly many intervals of length \(O(\delta)\) in the normalized chart. The same conditional estimate works. At the common final scales \(r_j=2^{-j}e^{-t}\), \(0\le t\le\log2\), use the first crossing of \(F'(T_q(x))W_n\le r_j\), and likewise with \(G'\). The index changes by at most a fixed amount. Thus the bounded-wait intervals in (C10) still give eligibility at a fixed height, and raw widths are comparable up to a fixed factor. The relative scale is the derivative times the raw width divided by \(r_j\). The independent phase still gives Jacobian one in log scale. At fixed ancestor depth Taylor expansion changes each centered linearized projection by \(o(1)\); the discarded tails are controlled as before by the bi-Lipschitz bounds. The marked limiting measures, marginal domination and strict crossing argument in CR §4 apply. By (CT7) both conditional sceneries agree up to normalization in the limit. Thus synchronization implies that every fixed suffix length agrees with probability tending to one in the selected finite measures.


**The exclusion of matched suffixes.** We specify the changes to (Q41)–(Q48), especially the needed uniform exponent in the comparison of candidate counts to match probabilities.

1. The coarse prefix list of §11.1 there can use the original projection of the second side and its own mesh, transferring the desired cell by \(G^{-1}\) at the last step. The early first-side prefix determines only a bounded number of possible cells of this mesh since \(G^{-1}F\) has bounded derivative on the overlapping range. This only changes the constant in the number of candidate lists. The actual input likelihoods and widths used for the list do not change.
2. For the exclusion of a longest common suffix of length at least \(c_6N\), compare the two **transformed** prefix hulls. Their raw widths are comparable by uniform distortion along the matched suffix and terminal width comparability. The list of possible partners can be bounded using exact dimension one of the **second** scalar law at the common \(Y\), since the second marginal is dominated by that law. The mass lower bound for the true candidate follows from \(h=\chi\) on that side as before. There are at most \(C e^{2\varepsilon N}\) candidates for a suitable prefix-measurable list, just as in §11.2 of the comparison. If both starting indices are positive, the prior digits differ by maximality, so the nonlinear common-run estimate (TS14) gives exponential survival loss. For a start at zero the other index, if large, gives a persistent imbalance by width distortion. For the finitely many other initial pairs, either the restriction charts differ and (TS14) applies, or they agree and a run of length at least \(c_6N\) costs \(o(1)\) by the null equalizer argument above. The exponent here may depend on the changes since \(\varepsilon\) can be chosen arbitrarily small. Thus after excluding these long suffixes, all relevant starts exceed a fixed fraction \(d_1N\) on each side, with \(k<d_1<a\) in the choices of CR.
3. For the ensuing trials of length \(l\), the two preceding signs differ. The list bound from the second prefix law in (Q41) is unchanged up to a fixed constant: transformed hull intersection means the whole second candidate hull lies in a fixed enlarged interval about the transformed first hull. Its second-coordinate inverse lies in a ball of radius at most a constant times the earlier first-side raw width about the actual second center. Apply (C6) and comparability to obtain the same bound \(C e^{(\eta+C_0\epsilon^2)l}\). The first-side drawdown eligibility still costs \(H+C_0\epsilon^2l\).

Here the single-candidate survival estimate must have an **absolute positive rate** even for extremely distorted smooth changes. The following direct linearization suffices on these late trials. Replace each of \(F,G\) by its affine Taylor polynomial at the left endpoint of its respective raw hull at the **start** of the trial. For an initial width \(w\) the uniform remainder is \(O_{F,G}(w^2)\). Each initial width is at most \(c_+^{d_1 N}\). At a tested depth \(j\le\alpha l\) the larger current affine width \(b_*\) is at least \(c_{F,G}c_-^j\) times the larger initial width. The identical-tail affine difference has supremum at least \(c\epsilon^2\theta_0^j b_*\) and relative cylinder oscillation at most \(C0.6^L\) at depth \(L\) by [DL4](review-deletion-lag.md), with absolute constants and \(\theta_0\) any fixed small number below the cross-ratio contraction lower bound. The initial discrepancy is between opposite previous signs. Choose \(\alpha>0\) absolute so that
\[
               c_+^{1-\alpha}<\theta_0^\alpha,\qquad
               c_+^{d_1}<(c_-\theta_0)^\alpha
\]
throughout the weak window. The second inequality makes the Taylor error \(o(\epsilon^2\theta_0^j b_*)\) uniformly at all tested depths \(j\le\alpha l\le\alpha N\). The first inequality absorbs the unknown continuation after the matched run, by the affine width bound. Thus the fixed block exclusion of DL4 still works at a positive fraction of positions with **absolute** exponent for long enough \(l\), allowing the threshold to depend on the experiment. Gibbs conditional lower bounds on any fixed block are uniform for sufficiently weak strengths. The exponent therefore absorbs \(C_0\epsilon^2\) and a sufficiently small \(\eta\), as required.

These changes preserve the predictable-trial proof of (Q48). Its exponential estimate is applied before the common-part restriction, not under a modified law for subsequent signs. The final lower bound from the common marked limit contradicts (Q48) by choosing the early-list Gaussian constant large enough compared with (CT12) and then choosing a fixed sufficiently large suffix length, exactly as in CR §5. This proves (CT15). The \(C^5\) hypothesis is used in excluding long runs reaching near the beginning, not in the late affine estimate.
