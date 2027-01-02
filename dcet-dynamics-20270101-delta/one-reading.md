# One exact forecast and the sharp cost of recovering a history

At every sufficiently weak cosine parameter with \(h<\chi\), a single actual forecast determines the sampled history almost surely, even when its support is a full interval. Theorem O+ in §13 uses the [two-sided scenery comparison](review-tangents.md) and [endpoint recognition](review-one-reading.md). Section 12 gives a direct proof below the support pressure boundary. For \(h>\chi\) the posterior is nonatomic with exact information rate \(h-\chi\). At equality the unaugmented inverse is left open here.

Across all three regimes the minimum limiting entropy rate of a deterministic supplementary record of individual signs is \((h-\chi)_+\) nats per sign, attained in every initial chart. In the supercritical case independent sampling succeeds exactly at and above this threshold in record entropy. With zero-density adaptive queries the positive residual rate cannot be reduced at all. Sections 7 and 9–11 give these results for the actual forecast. Sections 1–6 concern the separate question of which remote blocks the forecast can or cannot distinguish. Section 8 treats irregular deterministic schedules in the stationary chart ensemble and supplies the collision bound used in the actual-chart proofs.

Let \(\nu\) be the actual sign law in the sufficiently weak cosine window. Write \(h=h_\nu\), \(\chi=-\nu(\phi)\), \(\chi_2=-\nu(\xi)\) and assume \(b=h-\chi>0\) in §§1–6 and 8–11. Section 7 treats all regimes and §§12–13 assume \(h<\chi\). For \(z\sim\nu\), define
\[
          Z_n=z|_n,\qquad V_{n,k}=z_n\cdots z_{n+k-1},
          \qquad \alpha=\frac{h-\chi}{\chi}.
\]
We use exact scalar observations. For the actual forecast, the chart is the empty one. A prescribed finite or infinite chart \(q\) gives \(Y=T_q(z)\). In the stationary version an infinite chart \(p\) is revealed and the input has its stationary conditional law given \(p\); then \(Y\) denotes \((p,T_p(z))\). All quantities refer to the original sign spacing.

The posterior of the complete history has positive information rate \(b\) by [FC14](fixed-chart.md). That fact allows the newest signs to be informative about the output. It does not decide how far into the history the exact reading predicts a block, or whether knowing a remote block suffices to recover the missing beginning.

**Theorem R.** Let \(k/n\to a>0\). The limiting statements with strict inequalities have exponentially small errors. Constants can depend on the strict margins and on the fixed experiment.

1. In the stationary version, for \(a<\alpha\),
\[
  \mathbb E\,d_{\rm TV}\big(\mathcal L(V_{n,k}\mid Y),
                           \mathcal L(V_{n,k})\big)\le C e^{-cn}.
 \tag{R1}
\]
   For \(a>\alpha\) the left side tends to one. In that range a decoder given \(Y\) and \(V_{n,k}\) recovers \(Z_n\) with probability at least \(1-Ce^{-cn}\). Below \(\alpha\), even this augmented recovery has success at most \(C e^{-cn}\).
2. For **every prescribed chart**, including the actual forecast, (R1) holds at least for
\[
                   a<\frac{b(1-\chi/\chi_2)}
                                {\chi+b\chi/\chi_2}.
 \tag{R2}
\]
   For \(a>\alpha\) the left side tends to one. Below \(\alpha\), recovery of \(Z_n\) given the scalar and the block again has exponentially small success. Above \(C_0\alpha\), this recovery succeeds with exponentially small error for an absolute constant \(C_0\).

In particular the actual forecast predicts no single sufficiently remote sign with appreciable advantage over the prior. For each fixed chart and almost every exact output the conditional laws of the short blocks in (R2) converge exponentially to the prior in total variation, by Markov and summability. This is compatible with a positive amount of information in the **joint** law of longer blocks.

## 1. A sibling collision with a matching block

The following strengthening of [B10](bridges.md) is central. Let \(\mathcal V\) be a list of length-\(k\) words with individual mass at most \(M\), and let \(D_v=\{x:V_{g,k}(x)=v\}\), \(g\ge0\). For sufficiently weak strength, with an absolute \(c_1>0\),
\[
\begin{split}
 &\iiint {\bf1}_{x_0\ne y_0,\ |T_p(x)-T_p(y)|\le t}
       \sum_{v\in\mathcal V}{\bf1}_{D_v}(x){\bf1}_{D_v}(y)
                \,d\nu(x)\,d\nu(y)\,d\nu(p)\\
 &\hspace{30mm}\le C_\epsilon t\left(M+ e^{-c_1(g+k)}\right).
\end{split}                                                      \tag{R3}
\]
The exponent \(c_1\) may be small but does not shrink with \(b\). Reversibility identifies the stationary history marginal with \(\nu\).

**Proof.** Use the corrected coordinates \(G_p\), which have uniformly comparable differences. Restrict the independent samples to opposite first signs and to the indicated common block. Write \(\omega\) for the resulting finite measure of the difference of corrected coordinates. The signed band estimate (B11) holds for \(\omega\), uniformly in \(g,k,\mathcal V\). In fact it holds for **any** list of disjoint measurable future events \(D_v\). In the near-pair proof there replace the box transforms \(F_I\) by those weighted by \(1_{D_v}\), and take
\[
           H_{I,v}^2=C_\epsilon R^\eta\nu([I]\cap D_v).
\]
The same Gaussian majorant uses (B2) on one factor and the restricted mass on the other. The Taylor error for the chart displacement has the same \(R^{-0.08}\) gain with \(H_{I,v}\), since the multiplying factors are bounded on the box. The main and error terms are bounded separately on each box pair before summation. Cauchy–Schwarz gives \(\sum_v H_{I,v}H_{J,v}\le H_I H_J\), leaving the same degree bound as in (B11). Far pairs use absolute kernel estimates and the pair indicator is at most one. All weights are independent of the unfrozen chart parameter.

Consequently for \(R_0\ge2\) the quantity \(t^{-1}\omega([-t,t])\) is bounded by
\[
       C R_0\int (1+R_0|x|)^{-4}\,d\omega(x)
                                   + C_\epsilon R_0^{-c_2}
 \tag{R4}
\]
when \(t\le R_0^{-1}\), with absolute \(c_2>0\). Indeed majorize the indicator by the Gaussian of scale \(t\), split the Fourier integral with a smooth low cutoff at \(R_0\), and sum the signed dyadic bounds above \(R_0\). The low kernel has the indicated majorant by rescaling and integration by parts.

Take \(R_0=\exp(c_3(g+k))\) with \(c_3>0\) small and absolute, absorbing bounded lengths into constants. If \(k>g\), the total mass of \(\omega\) is at most \(\sum_v\nu[v]^2\le C(0.51)^k\). Hence the low-frequency term is exponentially small in \(g+k\). If \(g\ge k\), on each length-\(g\) cylinder the variation of the scalar coordinate is \(O_\epsilon(0.51^g)\ll R_0^{-1}\). Thus the low kernel is comparable throughout each product of two such cylinders. The relative probability of a matching listed block in such a pair is at most \(C\sum_v\nu[v]^2\le CM\) by Gibbs comparison. Dropping the marker after this bound costs only a constant by (B10) summed on distance annuli. The same two arguments work for \(t>R_0^{-1}\) directly with the ball enlarged by a constant. This proves (R3), decreasing \(c_1\) if necessary.

## 2. Stationary invisibility below the threshold

Let \(g_u\) denote the density relative to \(\nu\) of the continuation after any finite or infinite history \(u\), including the empty one. They are uniformly bounded above and below, with variation \(O(0.52^j)\) in the first \(j\) tail digits. Histories agreeing on the \(j\) most recent symbols give densities within \(O(0.52^j)\) in supremum norm by [FC10–FC11](fixed-chart.md). We prove the stronger averaged estimate
\[
 \int\sup_u\sum_{|v|=k}
  \big\|(T_p)_*\big(g_u({\bf1}_{V_{n,k}=v}-\nu[v])\nu\big)\big\|_1
                     \,d\nu(p)\le C e^{-cn},                     \tag{R5}
\]
where the norm is the full variation of signed measures, and equals the integral of the absolute density by FC9. For the actual stationary pair choose the true past for \(u\). The sum integrated against the past then equals twice the variation distance in (R1).

We first fix \(u\). For \(k/n\to a\in(0,b/\chi)\), choose a small \(\eta>0\) and retain the words
\[
     \mathcal V=\{v:e^{-(h+\eta)k}\le\nu[v]\le e^{-(h-\eta)k}\}.
\]
Their number is at most \(e^{(h+\eta)k}\), and the discarded mass is exponentially small by Gibbs concentration. Let \(a_w\) be the reversible minor width of [bridges](bridges.md), uniformly comparable to all chart widths. Fix a small absolute \(\zeta>0\), chosen below, and retain input strings in the event
\[
    G=\{\nu[Z_l]/a_{Z_l}\le e^{-(b-\eta)l}
                                      \text{ for all }l\ge\zeta n\}.
\]
The omitted probability is \(O(e^{-cn})\) by the pressure estimates for \(\psi-\phi\). All trimming bounds also hold under \(g_u\nu\).

**Middle frequencies.** Write
\(\rho_{p,v}=(T_p)_*(g_u{\bf1}_{G}{\bf1}_{V_{n,k}=v}\nu)\).
For a fixed smooth nonnegative annular cutoff \(A\) and \(R\ge e^{c_0 n}\), \(c_0=0.01\), we claim
\[
\begin{split}
   \sum_{v\in\mathcal V}\iint A(\xi/R)|\widehat\rho_{p,v}(\xi)|^2
                                                        \,d\xi\,d\nu(p)
    \le C_\epsilon\Big[&
       e^{-c_4n}+
       \sum_{\zeta n\le l<n}(l+1)e^{-(b-\eta)l}
                 \big(e^{-(h-\eta)k}+e^{-c_1(n-l+k)}\big)\\
       &+\sum_{l\ge n+k}(l+1)e^{-(b-\eta)l}\Big]
\end{split}                                                       \tag{R6}
\]
with \(c_4>0\) absolute. The significance of the missing range \(n\le l<n+k\) is that the two codes have **the same block** there and cannot first split inside it.

Split the pair integral by its first disagreement \(l\). For \(l<\zeta n\) apply the signed short-prefix estimate in [FC10](fixed-chart.md). Choose \(\zeta\) small enough that \(\zeta n\) lies below its short-prefix cutoff \(\zeta'\log_2R\) for all \(R\ge e^{c_0 n}\). The conditional weights \(g_u(wx){\bf1}_G(wx){\bf1}_{V_{n,k}(wx)=v}\) are fixed after the prefix \(w\) in (B16) is frozen, and are uniformly bounded. One may sum the box estimates over \(v\) exactly as in (R3): the restricted squared norms sum to at most the unrestricted majorant times a fixed constant, and the far-pair and freezing errors use the disjointness of the marker events. The short-depth estimates in FC10 then give the first exponential in (R6). Specifically the powers \(R^{-0.13}\) and \(R^{-0.08\gamma+2\eta'+2\zeta'}\) there have absolute slack when \(\eta',\zeta'<0.01\gamma\); \(\eta'\) here is the box exponent, independent of the Gibbs tolerance \(\eta\).

For \(l\ge\zeta n\), use the absolute kernel \(C R(1+c R a_w |T_{p'}(x)-T_{p'}(y)|)^{-4}\), with \(p'=\bar w p\), on the opposite-sign tails \(x,y\). Changing variables to \(p'\) costs one prefix mass out of the two, up to a bounded factor by reversibility and Gibbs comparison. The remaining factor is at most \(a_w e^{-(b-\eta)l}\). Divide the widths into \(O(l+1)\) dyadic ranges. Within each replace \(a_w\) by a comparable constant, remove the other prefix restrictions in this positive bound, and sum distance annuli using (R3) when \(l<n\), with \(g=n-l\) and \(M=e^{-(h-\eta)k}\). For \(l\ge n+k\) use (B10). This proves (R6).

By taking the weak window sufficiently small we have \(b\ll\min(c_1,c_4)\), since \(b=O(\epsilon^4)\), and \(\chi\) is bounded away from zero. After multiplying (R6) by \(e^{(h+\eta)k}\) every term is still exponentially small for sufficiently small \(\eta>0\). For the first part of the middle sum the margin is \((b-\eta)\zeta n-2\eta k\). For the second part its smallest margin occurs at \(l=n\) and is
\[
          (b-\eta)n+c_1 k-(h+\eta)k .
\]
This is positive with linear slack as soon as the last sum has that property, because \(c_1>b\). The latter margin is
\[
             (b-\eta)(n+k)-(h+\eta)k=bn-\chi k-O(\eta(n+k)).
\]
This is where the threshold enters.

**Rest of the frequencies.** Use the smooth approximate identities \(\Phi_t\) and their successive dyadic differences from [FC12–FC13](fixed-chart.md). On every middle band \(e^{c_0 n}\lesssim R\lesssim e^{C_0n}\), the sum over \(\mathcal V\) of the averaged \(L^1\) norms after band convolution is exponentially small. Indeed on \([-1,2]\) use Plancherel and Cauchy–Schwarz over \(v,p\) with (R6). The number of words is exactly the factor already allowed for in squaring this estimate. Outside that interval use the Schwartz tail and the total input mass bound. Removing \(G\) and restoring all discarded words costs only exponentially small total \(L^1\) per band. For the scalar terms with factors \(\nu[v]\), the high-band estimate follows directly by summing the weights and applying FC13. Only \(O(n)\) middle bands are used.

The low cutoff at spatial scale \(s\asymp e^{-c_0 n}\) in (R5) is exponentially small even for each \(p\). Freeze \(T_p\) and \(g_u\) on prefixes of length \(\lfloor n/2\rfloor\). This costs \(O_\epsilon(0.52^{n/2}/s)\) after convolution in total \(L^1\) over the words, since \(\|\Phi_s'\|_1=O(1/s)\). The remaining marker weights, integrated within each prefix, differ from their independent values by relative \(O(e^{-cn})\) by [the relative mixing estimate](review-decoding.md). The convolution has bounded \(L^1\) norm. This proves the low-cutoff estimate.

We record the uniform fine-scale estimate more precisely. For any fixed \(\eta_0>0\), write \(\sigma_{q,v}=(T_q)_*(g_u{\bf1}_{V_{n,k}=v}\nu)\). If \(s\le e^{-(\chi+\eta_0)(n+k)}\) then
\[
     \sum_{|v|=k}\|\sigma_{q,v}-\Phi_s*\sigma_{q,v}\|_1
                                     \le C e^{-c(n+k)}
 \tag{R7}
\]
uniformly in \(q,u\). Indeed decompose into the length-\((n+k)\) cylinders. Except on total mass \(O(e^{-c(n+k)})\), their widths are at least \(e^{-(\chi+\eta_0/2)(n+k)}\) by the Hölder width deviations. On each good cylinder pull back the smoothing to scale \(s/W\) in its normalized chart. The tail is a conditional continuation and its smoothed error in \(L^1\) is \(O((s/W)^{b_2})\) by the dyadic sum of FC13. Affine rescaling costs just the cylinder probability. The constants for non-dyadic starting scales follow by summing at their successive halvings. This proves (R7); it also applies after summing the word laws. Taking \(C_0\) large completes the estimate at fixed \(u\).

Finally approximate \(u\) by its last \(\lfloor c' n\rfloor\) symbols when longer. The change in the entire sum in (R5) is \(O(0.52^{c'n})\) by conditional density forgetting and the triangle inequality before projection. There are \(O(2^{c'n})\) shorter histories, so taking \(c'>0\) small and summing the fixed-\(u\) bounds proves (R5).

## 3. The actual scalar

For the prescribed chart \(q\) take \(m=\lfloor d n\rfloor\) with
\[
                 \frac{\chi}{\chi_2}(1+a)<d<1-\frac{a\chi}{b}.
\]
Such a \(d\) exists precisely in (R2). Condition first on \(Z_m=w\). The normalized chart is now \(Q=T_{\bar w q}\) and the tail input is \(g_w\nu\). The marker starts at \(n-m\). Average a stationary chart \(T_p\) over the cylinder \([\bar w]\) using the marginal of the reversed histories. There exists a postcomposition \(M\), depending on these charts, with
\[
          \|Q-M\circ T_p\|_\infty
                    \le C_\epsilon D(\bar w),\qquad
          D(\bar w)\asymp \exp S_m(\xi-\phi)(z),\quad z\in[w].
 \tag{R8}
\]
Indeed use the corrected coordinates \(G\) of [January §8](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior.md), in which differences are bounded by a constant times the projective separation [in (B5)](bridges.md). The two monotone fractional changes of range yield \(M\) on the interval in question; their denominators stay away from zero on a common slightly enlarged interval. The last comparison is the reversible minor identity and uses \(D(\bar w)=D(w)\). This removes the slower variation of the discarded fractional factor.

Take \(s=e^{-(\chi+\eta_0)(n-m+k)}\), with \(\eta_0>0\) small. Outside exponentially small prefix mass, \(D(\bar w)/s\) is exponentially small by the strict lower bound on \(d\) and the width deviations. In the normalized chart use (R7) at this scale for the discrepancy in (R5) with \(n-m\) in place of \(n\). The unsmoothed total variation is at most the smoothed one plus an exponentially small error. Change the smoothed observations to \(M\circ T_p\). The total \(L^1\) cost over all words is \(O_\epsilon(D(\bar w)/s)\). Now discard smoothing and \(M\) in the upper estimate, at cost at most the constant \(\|\Phi\|_1\) by variation contraction. Average over \(p\in[\bar w]\), multiply by \(\nu[w]\) and sum. Since the reversed words are disjoint at fixed depth and \(\nu[w]=\nu[\bar w]\), (R5) gives an exponentially small bound by the strict upper bound on \(d\). Removing the preliminary prefix from the observation only decreases the distance from the product law. This proves (R2) for the actual forecast and all other prescribed charts.

## 4. Converse and recovery at a stationary chart

For any of the experiments in Theorem R, write \(P_j=\Pr(Z_j\text{ equals its sampled word}\mid Y)\). Uniformly over prescribed charts,
\[
    \Pr\big\{|-\log P_j-bj|>\eta j\big\}\le C_\eta e^{-c_\eta j}.
 \tag{R9}
\]
Indeed the proof of [FC14](fixed-chart.md) writes the posterior as the mass-to-width ratio times a ratio of sampled densities, in both the initial and restricted charts. In a normalized continuation with density \(f\) of uniformly bounded \(L^p\) norm for some \(p>1\), the sampled lower and upper log tails beyond \(t\) are \(O(e^{-t})\) and \(O(e^{-(p-1)t})\). The remaining Hölder sum concentrates exponentially. The same argument holds with the stationary history given, by the uniform continuation estimates.

If \(hk>b(n+k)\) with linear slack, list for each observation all \((n+k)\)-words with posterior at least \(e^{-(b+\eta)(n+k)}\), retaining only their block portions of prior mass at most \(e^{-(h-\eta)k}\). By (R9) and Gibbs concentration the sampled block belongs to this observation-dependent list with probability \(1-O(e^{-cn})\). Its prior mass is at most \(e^{(b+\eta)(n+k)-(h-\eta)k}\), exponentially small. This proves the distance-one assertion. Conversely if \(hk<b(n+k)\) with linear slack, a decoder given the observation and a block of prior mass at least \(e^{-(h+\eta)k}\) can propose at most \(e^{(h+\eta)k}\) full words for each observation. Each sampled word outside the exceptional event in (R9) has posterior at most \(e^{-(b-\eta)(n+k)}\). Summing and charging the atypical block mass proves exponentially small success. These two arguments apply on either side of \(a=b/\chi\).

**Recovery above the threshold when the chart is stationary.** Use independent futures \(z,x\) with law \(\nu\) and independent history \(p\) with law \(\nu\) before bounded Gibbs changes. Keep only sampled \(z\) satisfying
\[
       \nu[Z_l]/a_{Z_l}\le e^{-(b-\eta)l+\eta n}
                         \quad(0\le l\le n),
       \qquad V_{n,k}(z)\in\mathcal V .
\]
These tests cost exponentially small mass by the width and Gibbs bounds and a union over \(l\); for short \(l\) the additive allowance makes the assertion deterministic. For \(t>0\), the probability of a split before \(n\), identical marked block and \(|T_p(z)-T_p(x)|\le t\), under these restrictions, is at most
\[
 C t\,e^{\eta n}
 \sum_{l<n}(l+1)e^{-(b-\eta)l}
          \big(e^{-(h-\eta)k}+e^{-c_1(n-l+k)}\big).
 \tag{R10}
\]
This is the positive kernel calculation of (R6) using (R3) at **every** \(l<n\). No signed cancellation after the common prefix is needed. We may give the sampled \(z\) its stationary law conditional on \(p\), by uniform Gibbs domination.

Take \(t=e^{-(\chi-\eta)(n+k)}\). A word of length \(n+k\) is admissible if its mass is at least \(e^{-(h+\eta)(n+k)}\) and its normalized width in every initial chart is at most \(t\). The sampled word is admissible except with exponentially small probability. If any admissible competitor with the same block, different beginning and the exact output exists, its entire cylinder contributes to (R10), with mass at least the displayed minimum. Divide (R10) by that minimum. After absorbing polynomial factors and arbitrarily small \(O(\eta(n+k))\) losses, the two exponents are at most
\[
              bn-\chi k,\qquad -(c_1-b)k,
\]
respectively. They are both strictly negative with linear slack for \(a>b/\chi\). Hence the unique admissible beginning realizing the exact data gives the stated decoder. The tests use compact cylinder images. One can allow measurement error a fixed multiple of \(t\) by a constant enlargement of the distance test. This completes the stationary dichotomy.


## 5. Recovering the beginning in every prescribed chart

Here is a direct large-block argument which works at the initial chart rather than at a stationary random chart. It uses the **last** discrepancy in the two proposed beginnings.

For \(1\le i\le n\), keep candidate prefixes \(w\) of length \(i\) satisfying
\[
              \nu[w]\ge e^{-hi-\eta n},\qquad
              W_w(q)\le r_i=e^{-\chi i+\eta n}.
\]
The sampled history passes every test except with exponentially small probability by pressure concentration and the uniform distortion bounds. For a sampled passing word \(u\) of length \(i\), count the passing \(w\) of that length whose closed chart hull meets the hull of \(u\). Except with exponentially small probability these counts are simultaneously at most
\[
                            C e^{bi+3\eta n}.                    \tag{R11}
\]
Indeed all corresponding outputs are in \(B(T_q(z),2r_i)\). The projected law has uniformly bounded \(L^p\) density by FC9. For such a law \(\sigma\),
\[
    \Pr_{X\sim\sigma}\{\sigma(B(X,2r))>C r e^{\eta n}\}
                     \le C' e^{-(p-1)\eta n}.
\]
To see this, partition into cells of width \(r\). Bound each ball by the sum over its fixed number of neighboring cells. The sum of the \(p\)-th powers of these enlarged masses is \(O(r^{p-1})\) by Hölder's inequality and bounded overlap. Sum the masses over enlarged cells above the threshold to conclude. Dividing by the individual mass lower bound proves (R11) with slack. Importantly, the test in (R11) itself is a test of the sampled **prefix alone**.

For each retained \(u,w\) with different last signs the probability, conditional on \(u\), that their continuations can agree in the next \(g\) signs and yield identical readings is at most
\[
                              C_\epsilon e^{-c_5g}.              \tag{R12}
\]
Here \(c_5>0\) is absolute. This follows from [the common-run proof of P4](posterior.md) with the uniform constants of [DL4–DL5](review-deletion-lag.md). To be explicit, after \(j\) common signs the difference on identical tails has supremum at least \(c\epsilon^2\theta^j\) times the larger current width. For \(j\le c' g\) and \(g\) above \(C\log(2/\epsilon)\), changing the other tail beyond the common run costs less than half this supremum. A whole next cylinder of a fixed absolute depth is excluded by (DL4). Its sampled conditional probability is bounded below uniformly by the Gibbs lower bounds near the fair law. Test on disjoint blocks through the allowed part of the run; bounded shorter runs are absorbed into \(C_\epsilon\).

If two admissible length-\(n\) beginnings with the given block realize the exact reading, let \(i\) be one plus the last disagreement index, using zero-based indexing. Their next \(g=n+k-i\) signs agree. Condition on the sampled length-\(i\) prefix, **without conditioning on the later part of the beginning or the block**. The number of possible competing prefixes is at most (R11). Applying (R12) and summing over \(i\) bounds the ambiguity probability, apart from the exponential exceptions, by
\[
                 C_\epsilon\sum_{i=1}^{n}
                           e^{bi+3\eta n-c_5(n+k-i)}.
\]
For \(a>b/c_5\) this is exponentially small after taking \(\eta\) sufficiently small. Since \(\chi\) is uniformly bounded, this proves the \(C_0\alpha\) assertion. Thus a single exact forecast together with any one sufficiently long remote block determines the missing beginning with probability tending to one exponentially.

## 6. Entropy consequences

For stationary charts, the limiting conditional block entropy at every \(a\ge0\) is
\[
             \lim_{k/n\to a}\frac{H(V_{n,k}\mid Y)}{n}
                               =\min\{ha,\ b(1+a)\}.
 \tag{R13}
\]
Below \(\alpha\), (R1) gives entropy agreement with the prior up to an exponentially small error by the finite-alphabet entropy continuity bound. Above \(\alpha\), successful recovery and Fano's inequality give \(H(Z_n\mid V_{n,k},Y)=o(1)\); (R9) gives \(H(Z_{n+k}\mid Y)/(n+k)\to b\) by integration, using the elementary information tail bound \(2^{n+k}e^{-t}\) beyond \(t\). This proves (R13) off the boundary, which follows by monotonicity in \(k\) and continuity of the formula. The same proof gives the two corresponding parts for prescribed charts in the smaller ranges of Theorem R.


## 7. Exact reconstruction with zero-density sign readings

The following criterion holds at every sufficiently weak cosine strength, on either side of the entropy threshold and at equality. It includes the empty chart. Fix the initial chart \(q\). One observes \(T_q(z)\) exactly and may additionally read **individual actual signs**, without encoding a block into one observation. For a set of indices \(J\subset\mathbb N_0\), zero density means \(\#(J\cap[0,n))=o(n)\).

**Theorem Z.** A deterministic zero-density set of additional readings allowing recovery of the sampled history almost surely exists **if and only if**
\[
                                  h\le\chi .
\]
The following stronger statements hold.

* For \(h<\chi\) the number of readings in \([0,n)\) may be bounded by **any** prescribed nondecreasing function tending to infinity. This follows already from atomicity and distance separation. The stronger Theorem O+ in §13 dispenses with every supplementary sign.
* For \(h=\chi\), one can use \(O(\sqrt n/(\log n)^\eta)\) through \(n\), for some \(\eta>0\), by [P5](posterior.md).
* For \(h>\chi\), allow the reader to choose each next index by any measurable rule depending on the exact forecast, all previously revealed signs and independent randomization, with no order restriction on indices. Assume the eventual set of queried indices has zero density almost surely. Even after the complete, possibly infinite, transcript, the conditional probability \(\pi^*[Z_n]\) of the sampled \(n\)-prefix satisfies
\[
                    -\frac1n\log \pi^*[Z_n]\longrightarrow h-\chi
                                      \quad\text{almost surely}. \tag{Z1}
\]
  The limit also holds in mean. In particular every such protocol leaves a nonatomic posterior, with exactly its original symbolic dimension in the metric \(e^{-|z\wedge z'|}\).

The last assertion prohibits an asymptotic information gain at positive rate even from querying extremely distant signs first. Ordinary cardinality bounds for prefix messages do not suffice for this: signs outside the prefix could in principle reveal information about it once the exact real reading is given.

**Proof below threshold.** By [FC15–FC16](fixed-chart.md), for almost every output the conditional law is concentrated on a countable set of atoms. By [P4](posterior.md), for almost every sampled code every distinct competitor in its fiber has disagreements of lower density at least some \(\delta>0\). Both properties hold simultaneously for every positive-mass atom at almost every output. Choose disjoint successive intervals \([N_{j-1},N_j)\) with \(N_{j-1}/N_j\le\delta/4\), \(N_{j-1}\ge j^2\), and the allowed count at \(N_{j-1}\) at least \(j\). Sample one position uniformly and independently in each. Each fixed pair of distinct posterior atoms has disagreement probability at least \(\delta/2\) in every sufficiently late interval, so is separated almost surely. Countability on each fiber and Fubini give a deterministic schedule with the stated budget. A formal measurable test uses two conditionally independent samples given the forecast. The probability of their being distinct but agreeing on all sampled indices is zero for almost every schedule. Since the original posterior is atomic, this implies injectivity on its atoms almost surely and hence a point-mass disintegration given the extra readings.

### 7.1. Uniform smoothing for partial observations

For the rest of the proof \(b=h-\chi>0\). Let \(D\) be any finite event prescribing specified signs at specified places, with no restrictions on the other digits. Denote by \(\nu_u=g_u\nu\) a conditional continuation after a word or history \(u\). Let \(f_{q,u,D}\) be the density of \(T_q\) under \(\nu_u\) conditioned on \(D\). It exists by [FC9](fixed-chart.md), since conditioning on a fixed positive probability event preserves absolute continuity. We will need bounds uniform over **all** sparse events, including ones chosen based on the scalar.

First there are constants \(c,C>0\) such that for every finite specification \(D\),
\[
 \left\|\Omega_{2^{-l}}*(T_q)_*({\bf1}_D\nu_u)\right\|_1
                                      \le C e^{-cl}\qquad(l\ge1).
 \tag{Z2}
\]
This is a bound for the unnormalized measure, with no dependence on the last prescribed index. Here \(\Omega_s=\Phi_s-\Phi_{2s}\) as in FC12. To verify it, stop at width \(2^{-2l/3}\) as in [FC13](fixed-chart.md). On a surviving prefix \(w\) the remaining specification \(D'\) depends on \(|w|\), not on the values of the signs of \(w\). For any fixed \(D'\), (FC10) holds with the factor \({\bf1}_{D'}\) multiplying every continuation weight. The suffix telescope of (FC11) remains valid since the same factor multiplies every difference of densities. In (FC12) the discarded mass and spatial tails can only decrease in their absolute majorants. The change of chart estimate in (FC13) uses only the upper bound on total mass. Thus averaging over \([\bar w]\) cancels the original coefficient \(\nu_u[w]\asymp\nu[\bar w]\) exactly as in that proof, with some prefixes omitted. Sum over the \(O(l)\) possible lengths, absorbing this factor by decreasing the exponent. Infinite initial histories follow by uniform limits of continuation weights. This proves (Z2).


**Ignoring the far constraints at a fixed resolution.** Write \(D_{<L}\) for the part of any specification using only indices below \(L\). There are an integer \(K\) and \(c>0\) such that, with \(L=Kl\),
\[
  \left\|\Omega_{2^{-l}}*
       (f_{q,u,D}-f_{q,u,D_{<L}})\right\|_\infty\le C e^{-cl}.
 \tag{Z3}
\]
This statement uses **normalized** probabilities. It remains uniform even if the omitted event has extremely small probability.

To prove it take \(m=\lfloor L/2\rfloor\). Conditional on \(u\), a complete compatible word of length \(m\), and the observed part from \(m\) through \(L-1\), the normalized state at \(L\) is obtained by the specified sign updates and by \(K_{\rm heat}\) at unspecified positions. Indeed averaging over a missing sign cancels the scalar normalizer exactly. The sign process is reversible, so this applies in the given address order as well. On the common invariant state ball all these updates contract by some \(\lambda<1\) by [the cosine state estimates](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/prediction.md); the missing-sign map has centered norm \(r<1\). The two states resulting from any two compatible length-\(m\) words therefore differ by \(O(\lambda^{L-m})\). The likelihood ratio of **all** remaining prescribed observations has log magnitude \(O(\lambda^{L-m})\) between those two inputs, by summing the Lipschitz variations of the log sign probabilities under the same contracting sequence, with zero contribution at missing signs. Consequently conditioning on these further observations changes the relative weights of the compatible \(m\)-words by at most the same order, including after normalization. This argument extends to \(u\) infinite by contraction.

The convolution kernel has sup norm \(O(2^l)\) and derivative norm \(O(2^{2l})\). Freeze the chart at one point of each \(m\)-word, at cost \(O(2^{2l}0.51^m)\). The compatible word comparison costs \(O(2^l\lambda^{L-m})\). Choosing \(K\) sufficiently large proves (Z3).

**Uniform density bound at the sampled residual value.** For \(\theta>0\) and integer \(n\), let \(\mathcal D_{n,\theta}\) be all finite specifications on the tail whose number of prescribed positions below every \(R\ge1\) is at most \(\theta(n+R)\). For every \(\kappa>0\) one can take \(\theta>0\) sufficiently small so that, outside a set of length \(O(e^{-c_\kappa n})\) in \([0,1]\),
\[
              \sup_{D\in\mathcal D_{n,\theta}} f_{q,u,D}(y')
                                          \le C e^{\kappa n}.
 \tag{Z4}
\]
Here the exceptional set may depend on \(q,u,n\), but the constants are uniform.

Indeed at each band \(l\ge\lceil\kappa n\rceil\) use (Z3). For the first \(Kl\) positions the maximal prescribed fraction is at most \(\alpha_0=\theta(1+1/(K\kappa))\). The number of truncated specifications is at most
\(\exp(Kl[h_2(\alpha_0)+\alpha_0\log2])\), with \(h_2\) binary entropy in nats and \(\alpha_0<1/2\). Each has probability at least \(c_0^{\alpha_0 Kl}\) under any continuation, as the conditional sign probabilities remain bounded away from zero with any pattern of preceding missing signs. Normalize (Z2) for these truncated events and sum over them. Since \(h_2(t)\to0\), one gets for sufficiently small \(\theta\)
\[
          \int_0^1\sup_{D\in\mathcal D_{n,\theta}}
                      |\Omega_{2^{-l}}*f_{q,u,D}|\,dy'
                            \le C e^{-c' l}.
\]
In using (Z3) the pointwise truncation error is taken once after the supremum. Sum over all these bands. The remaining smoothed density has sup norm \(O(2^{\kappa n})\) by unit mass. The countable family of telescoping series represents the actual densities simultaneously almost everywhere by approximate identity convergence. Markov's inequality proves (Z4).

Take \(w=Z_n\), \(q_w=\bar w q\) and \(Y_n=T_{q_w}(\sigma^n z)\). Conditional on \(Z_n=w\), the law of \(Y_n\) has uniformly bounded \(L^p\) density for some \(p>1\) by FC9. The length exception in (Z4) with \(q_w\) and continuation after \(w\) therefore has exponentially small sampled probability, still so upon summing over the mutually exclusive prefixes. Thus for almost every input,
\[
       \sup_{D\in\mathcal D_{n,\theta}}
            f_{q_w,w,D}(Y_n)\le C e^{\kappa n}
                      \quad\text{eventually}.                  \tag{Z5}
\]
A countable sequence \(\kappa\downarrow0\) suffices.


### 7.2. Adaptive positions and infinitely long transcripts

Let \(\pi_y\) be the posterior given the chart reading \(y\) before the sign queries. Freeze the observation and the independent random seed. A realized finite transcript specifies a cylinder event \(D\) on the chosen indices. For these fixed external data it is exactly the set of inputs which would produce this transcript; this remains true if the indices are queried out of order or repeated. Conditional on the reading and seed the true probability of the transcript is \(\pi_y(D)\). Feed the **same rule with the same fixed reading and seed** an independent input of law \(\nu\); its transcript probability is \(\nu(D)\). Along the sampled transcripts \(D_j\),
\[
                       \sup_{j\ge0}\frac{\nu(D_j)}{\pi_y(D_j)}
                                    <\infty \quad\text{a.s.}   \tag{Z6}
\]
Indeed these likelihood ratios form a nonnegative supermartingale starting at one: conditioning on a transcript sums the comparison probabilities of its children of positive true probability, at most its own comparison probability. The maximal inequality proves (Z6), then one integrates over the conditioning and seed. A stopped protocol may simply retain the last transcript forever.

For every finite compatible specification \(D\), put \(D'=D_{\ge n}\) with its prescribed positions shifted down by \(n\), and let \(d_n(D)\) count its distinct prescribed indices before \(n\) in the original coordinates. The exact conditional mass of the prefix \(w=Z_n\) after that transcript is
\[
 \frac{\pi_y([w]\cap D)}{\pi_y(D)}
       =\frac{\nu[w]\,\nu_w(D')}{W_w(q)\, f_q(y)\,\pi_y(D)}
                                                f_{q_w,w,D'}(Y_n).
 \tag{Z7}
\]
Here \(f_q\) is the original projected density. This is affine disintegration of the conditional continuations. The identities hold simultaneously for all words and all finite specifications, a countable list, so one may use them **after** adaptive selection. Gibbs comparison and the probability bound for omitted signs give
\[
                    \nu_w(D')/\nu(D)\le C\, c_0^{-d_n(D)} .
\]
In fact \(\nu(D)\gtrsim\nu(D_{<n})\nu(D')\), and \(\nu_w(D')\lesssim\nu(D')\).

On any realized zero-density path, simultaneously for every finite transcript and all sufficiently large \(n\), one has \(d_n(D)=o(n)\) uniformly, and \(D'\in\mathcal D_{n,\theta}\) for each fixed \(\theta>0\). For the latter assertion use the eventual density bound on the whole queried set through \(n+R\), for every \(R\). Combining (Z5)–(Z7) gives
\[
       \sup_{j\ge0}\Pr\{Z_n\text{ is the sampled word}
                     \mid Y,\text{seed},\text{transcript through }j\}
             \le \frac{\nu[Z_n]}{W_{Z_n}(q)}\,e^{o(n)}
                       =e^{-bn+o(n)}
\]
almost surely. We use only that \(0<f_q(Y)<\infty\) almost surely. Pass to the infinite transcript by martingale convergence for each finite prefix. In the other direction the sampled posterior likelihood ratio before and after this refinement satisfies
\[
                         \mathbb E[\pi_Y[Z_n]/\pi^*[Z_n]]\le1
\]
by summing over the refined probability vector. Markov, Borel–Cantelli and FC14 give the reverse exponential rate in (Z1). The elementary tail bound \(2^n e^{-t}\) for sampled word information above \(t\) gives convergence in mean. The independent seed was included in the enhanced observation, so withholding any part of that seed cannot restore exact recovery.

The argument even gives a positive lower bound on the asymptotic query density for exact adaptive reconstruction. Fix \(\kappa<b/4\) and then take a constant \(\theta_*>0\) smaller than the corresponding \(\theta\) of (Z5), with \(\theta_*|\log c_0|<b/4\). On the event of upper query density strictly less than \(\theta_*\), the same pathwise estimates give lower information rate at least \(b/2\). An almost-sure inverse therefore forces upper query density at least \(\theta_*\) almost surely. No optimality of this constant is claimed.


## 8. Exact information threshold for a deterministic set of readings

This section gives more when the initial chart is stationary and known. Fix **any deterministic** set \(J\) of sign positions, and write
\[
          M_n=(z_i:i\in J\cap[0,n)),\qquad m_n=H_\nu(M_n).
\]
Use \(M_\infty\) for the entire record. The cost \(m_n\) accounts for correlations and can be smaller than the number of readings times \(\log2\).

**Theorem M.** In a sufficiently weak supercritical window, with \(b=h-\chi>0\):

1. If \(\limsup m_n/n<b\), then given the stationary chart, its exact scalar and \(M_\infty\), the conditional law of the history is almost surely nonatomic.
2. If \(m_n\ge bn-C\sqrt n\) infinitely often for some finite \(C\), these observations recover the history almost surely. In particular this holds if \(\limsup m_n/n>b\), and at the balanced schedule \(m_n=bn+O(1)\).

Such a balanced schedule exists. Add the next digit whenever the current entropy is at most \(bn\), and otherwise pass over that digit. A selected digit adds between a fixed positive lower entropy and \(\log2\), since conditional probabilities lie uniformly near \(1/2\). The lower bound exceeds \(b\), so induction traps the discrepancy in a fixed bounded interval. Thus the minimum possible limsup record entropy rate is exactly \(b\) in the stationary version. This is an information-rate conclusion for deterministic positions; it does not prescribe the density of optimal adaptive readings.

### 8.1. Matching a whole sparse record in a sibling pair

Here use independent futures of law \(\nu\) and the stationary chart history marginal \(\nu\). Conditioning the input on its chart changes the joint law by bounded factors, so conclusions about point masses and full-measure inverses transfer. Let
\[
       W_d(x,y)=
               \frac{{\bf1}_{M_d(x)=M_d(y)}}{\nu\{M_d=M_d(x)\}}.
\]
For this lemma \(M_d\) may use any deterministic set of positions on these two tails. Suppose
\[
       \#(J\cap[0,d))\le L+\zeta d
                         \qquad(d\ge0),                          \tag{M1}
\]
with \(\zeta>0\) sufficiently small and absolute, \(L\ge0\) arbitrary. Then, uniformly in finite \(D\) and all \(t>0\),
\[
   \iiint {\bf1}_{x_0\ne y_0,\ |T_p(x)-T_p(y)|\le t}\,
                 W_D(x,y)\,d\nu(x)d\nu(y)d\nu(p)
                                  \le C_\epsilon e^{C L} t .    \tag{M2}
\]


We use a sharper, stopped version. Starting at depth zero, stop revealing prescribed digits at the first depth \(j\) at which the sampled record information exceeds \(L_0+\zeta_0 j\), or at \(D\), whichever comes first, where \(L_0\ge0\) is in nats and \(\zeta_0>0\) is a sufficiently small absolute constant. The stopped record partitions the space by its finite outcomes. Give a matching pair the reciprocal probability of its common stopped outcome, and a mismatched pair zero. Then (M2) holds for this stopped weight with right side \(C_\epsilon e^{L_0}t\). The bound in (M1) implies the unstopped version by the uniform lower sign probability and a small enough \(\zeta\).

**Proof.** Use corrected coordinates and majorize the ball indicator divided by \(t\) by a Gaussian of integral bounded by an absolute constant after adjusting the scale by a fixed factor. Telescope the stopped weights as new signs are appended. The initial weight one costs a constant by (B10). For the increment appending the sign at position \(j\), frequencies at least \(R_0=e^{\gamma j}\) cost
\[
                  C_\epsilon e^{L_0+\zeta_0 j} R_0^{-c_2}
\]
by the disjoint-event signed band bound in §1 applied separately before and after the step. All reciprocal outcome masses are at most \(C e^{L_0+\zeta_0 j}\) at these two truncated stages: the overshoot at stopping is bounded by the uniform lower sign probability. The Gaussian multiplier has uniform rescaled derivatives, so this estimate is valid even if \(1/t<R_0\).

For the low frequencies the spatial kernel has supremum \(O(R_0)\) and derivative \(O(R_0^2)\). Freeze the two continuations after their first \(\lfloor j/2\rfloor\) signs. This determines the opposite-first-sign test when \(j\ge2\). Since both weights have integral one before the opposite-sign restriction, the total error is \(O_\epsilon(R_0^2\,0.51^{\lfloor j/2\rfloor})\). Conditional on any common unstopped record through \(j-1\) the two samples are independent under the corresponding conditional law, with mixing weight equal to that record's probability. Given this record and both frozen prefixes, let the respective probabilities of the next sign be \(p_i,r_i\), \(i=\pm\), and write \(q_i\) for its probabilities given just the common record. The expected multiplying factor in the new weight is
\[
                              \sum_{i=\pm} p_i r_i/q_i .
\]
Each of \(p_i,r_i\) differs from \(q_i\) by \(O(\lambda^{\lfloor j/2\rfloor})\) by the common intervening observed and missing signs, as in (Z3). Thus the expectation differs from one by the same order. Already stopped outcomes do not change. This proves a low-frequency increment bound \(O_\epsilon(R_0\lambda^{\lfloor j/2\rfloor}+R_0^2 0.51^{\lfloor j/2\rfloor})\). Take \(\gamma>0\) sufficiently small, then \(\zeta_0<c_2\gamma/2\), with all choices absolute in a weak window. Summation gives the stopped estimate, absorbing the bounded initial steps.

### 8.2. Concentration of irregularly sampled records

Uniformly over deterministic subsets of \(d\) positions, the sampled information \(I=-\log\nu[M]\) obeys, for \(d\ge1\),
\[
                        \Pr\{|I-\mathbb E I|>x\}
                     \le 2\exp(-c x^2/(\epsilon^4 d)) .          \tag{M3}
\]
Indeed write it as a sum of letter information increments in chronological address order. Each increment differs from \(\log2\) by \(O(\epsilon^2)\). Expose the recorded signs one at a time. The conditional expectations of the \(j\)-th increment after exposing the \(i\)-th sign, for \(j>i\), differ between the two choices at \(i\) by at most \(C\epsilon^2\lambda_1^{j-i}\) for some absolute \(\lambda_1<1\). For this assertion replace the increment by one using only the record from the midpoint between \(i,j\); this costs \(O(\epsilon^2\lambda^{\lfloor(j-i)/2\rfloor})\) by filter contraction. The distribution of those later observations under the two choices differs in variation by \(O(\lambda^{\lfloor(j-i)/2\rfloor})\), since all intermediate observations before that midpoint are averaged out and their updates are ordinary heat steps. Compare the later observation laws by summing log likelihood variations. Apply this to the centered increment of size \(O(\epsilon^2)\). Thus the Doob martingale of the final sum has differences bounded by \(C\epsilon^2\). The bounded difference inequality gives (M3).


### 8.3. The diffuse side

Work first with chart \(p\) independent of the input, with both laws \(\nu\). Write \(m^*=\limsup m_n/n<b\) and take \(m^*<b_1<b_2<b\). By (M3), Gibbs concentration and Borel–Cantelli, the increasing sets \(G_D\) of inputs satisfying, at every length \(l\),
\[
                   \nu[Z_l]/a_{Z_l}\le e^{D-b_2 l},\qquad
                   -\log\nu[M_l]\le D+b_1 l
 \tag{M4}
\]
exhaust full measure as the positive integer \(D\to\infty\). Let \(\eta_\omega\) denote the input law given the complete record \(\omega=M_\infty\), and let \(\lambda_J\) be the record law. For any \(t>0\) and integer \(n\ge0\),
\[
\begin{split}
 \int\!\int
   (\eta_\omega|_{G_D}\times\eta_\omega|_{G_D})
       \{Z_n(x)=Z_n(y),\ |T_p(x)-T_p(y)|<t\}
           \,d\lambda_J(\omega)d\nu(p)\\
                   \le C_D t\sum_{l\ge n}(l+1)^2e^{-(b_2-b_1)l}.
\end{split}                                                        \tag{M5}
\]

To prove (M5), impose first a finite record horizon \(N\), so the pair integral before chart averaging has exactly the weight \(W_N\) on the independent pair. Split by the first disagreement \(l\ge n\), with common word \(w\). Reversing \(w\) into the shifted chart history as in (R6) costs one word mass. After the normalized radius correction, the other contributes at most \(e^{D-b_2l}\). Group widths into \(O(l+1)\) dyadic ranges as before.

When \(N\le l\), the reciprocal record probability costs at most \(e^{D+b_1 l}\) on the good event, so (B10) applies after removing all remaining restrictions in the positive integral. When \(N>l\), also group the information of the common record through \(l\) into unit bins \([j,j+1)\), \(0\le j\le D+b_1 l\). By Gibbs comparison the reciprocal full matched weight is at most a fixed constant times \(e^{j+1}\) times the matching weight for the remaining record under the unconditioned tail law. For each intermediate length \(d\) of this tail, the tail-record information on the good set is at most
\[
                           D+b_1 l-j+C+b_1 d .
\]
Choose the weak window so \(b<\zeta_0\). We may therefore bound the remaining matching weight on the good set by the stopped weight of §8.1 with \(L_0=D+b_1 l-j+C\), enlarging \(C\) to make the bound strict. Crucially this stopping rule depends only on the bin and the deterministic tail positions. Drop all other restrictions and apply the stopped estimate. The \(e^{j+1}\) and \(e^{-j}\) factors cancel. Summing over the two sets of bins proves (M5) for finite records. To pass to \(M_\infty\), conditional expectations of every restricted cylinder indicator converge simultaneously by martingale convergence. This gives weak convergence of the restricted conditional measures on the compact shift. Use the open distance test in (M5), the clopen prefix test and Fatou.

Now use the dyadic \(L^2\) density approximants of the projected restricted measures for the individual length-\(n\) prefixes. Their summed squared norms are bounded in expectation by the right side of (M5) divided by \(t\), taking \(t\) equal to the mesh, since points in the same half-open cell differ by less than the mesh. The norms increase under refinement. Thus these projected measures have \(L^2\) densities \(f^D_{p,\omega,w}\), with
\[
   \mathbb E_{p,\omega}\sum_{|w|=n}\|f^D_{p,\omega,w}\|_2^2
                  \le C_D (1+n)^2e^{-(b_2-b_1)n}.                \tag{M6}
\]
For \(n=0\) and all \(D\), exhaustion gives absolute continuity of the entire projection given \(p,\omega\); denote its density by \(f_{p,\omega}\). At almost every sampled point it is positive and finite. The posterior mass of \([w]\cap G_D\) is \(f^D_{p,\omega,w}/f_{p,\omega}\). For almost every sample in \(G_D\), (M6) implies
\[
              f^D_{p,\omega,Z_n}(T_p(z))
                     \le e^{-(b_2-b_1-\eta)n}
                    \quad\text{eventually for every }\eta>0.
\]
Indeed the expectation of this density evaluated at the sampled restricted word and output, with the sample indicator of \(G_D\), is exactly the left side of (M6). By martingale convergence along prefix cylinders the posterior fraction of \(G_D\) in \(Z_n\) tends to one on \(G_D\). Sending the tolerances to zero, then exhausting the good sets, proves the lower information rate \(b-m^*\).

In fact the lower limit is exactly \(b-m^*\). From (R9) the posterior before revealing the record has sampled log mass \(-bn+o(n)\). The record probabilities conditional on \(p,T_p\) are absolutely continuous with respect to the record law for almost every such observation: the joint law of \(p,\omega,T_p\) has density \(f_{p,\omega}(y)\) relative to \(d\nu(p)d\lambda_J(\omega)dy\). The restricted likelihood ratios of \(M_n\) therefore converge to a finite limit almost surely under the joint law. Hence the sampled probability of the record prefix given the initial observation is at most \(\nu[M_n]e^{o(n)}\). Conditioning the \(n\)-word on this record prefix divides its probability by exactly that quantity. Passing to the full record cannot decrease the sampled probability by an exponential factor infinitely often, by the same posterior ratio argument as in (Z1). Since \(-\log\nu[M_n]=m_n+o(n)\) by (M3), this gives the reverse liminf and the upper limsup \(b-\liminf m_n/n\). In particular a record entropy rate \(s<b\) leaves exact posterior rate \(b-s\). The stationary joint chart and input law is comparable to the independent one, so their sampled posterior cylinder masses differ by bounded factors, as required.


### 8.4. Singularity forces inversion at low record density

Assume \(\#(J\cap[0,n))\le L+\zeta n\) as in (M1). For each fixed finite word \(w\), the two projected submeasures from \(w+\) and \(w-\), conditional on the record and history, have no **singular common part** almost surely. This statement applies also if their total projection has an absolutely continuous part.

Indeed keep \(w\) fixed in the pair argument of (M5), omit \(G_D\), and use (M2) on the shifted record. The reciprocal probability of the initial prescribed symbols and the change of history cost constants depending on \(w,L\) only. The shifted record satisfies (M1) with \(L\) enlarged by \(\zeta|w|\). Thus the expected cross-collision probability with distance \(<t\) is \(O_{w,L}(t)\), also for the infinite record by the same martingale passage. The common submeasure, the minimum of the two densities with respect to their sum, has expected squared dyadic density norm bounded uniformly in the mesh by this cross estimate. It therefore has an \(L^2\) density almost surely. Taking all \(w\) proves the assertion. On the singular part of the entire projected law, no pair of siblings can both have positive posterior mass, so the posterior there is almost surely a point mass.

In particular an inverse exists if
\[
            \limsup_n\{\log(\nu[Z_n]/a_{Z_n})-\log\nu[M_n]\}
                          =+\infty\qquad \nu\text{-a.s.}         \tag{M7}
\]
Indeed \(\eta_\omega[Z_n]\asymp\nu[Z_n]/\nu[M_n]\) at sampled inputs, by Gibbs comparison before and after the \(n\)-cut and passage from finite to infinite record. A ball of radius comparable to \(a_{Z_n}\) contains the full projected cylinder. Thus (M7) forces infinite upper length density almost surely, excluding any absolutely continuous part by differentiation. The first part of this subsection now gives exact inversion.

### 8.5. Centered fluctuations at the balanced schedule

Suppose \(m_n\ge bn-C\sqrt n\) infinitely often. Thin the deterministic schedule, if needed, by accepting its next available position only when the entropy of previously accepted signs is at most \(bn\) at the current depth \(n\). The accepted entropy \(m'_n\) is at most \(bn+\log2\) at all depths. If infinitely many positions are rejected, \(m'_n>bn\) infinitely often. Otherwise the finite loss of symbols costs only bounded entropy. Thus \(m'_n\ge bn-C'\sqrt n\) on an infinite deterministic subsequence in either case. Each accepted sign adds entropy bounded below by an absolute positive constant. The thinned schedule therefore satisfies (M1) for sufficiently weak strength, because \(b=O(\epsilon^4)\). Exact recovery from the thinned record implies recovery from the original one.

Use the thinned schedule from now on. By the ordinary Gibbs central limit theorem the centered log ratio
\[
                \big(\log(\nu[Z_n]/a_{Z_n})+bn\big)/\sqrt n
\]
has a centered Gaussian limit with variance \(v^2\asymp\epsilon^4\); the leading variance term is given by [the January expansion](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md). For \(A\ge\max(1,C'+1)\) the limiting probability of exceeding \(3A\) is at least \(\exp(-C_1 A^2/\epsilon^4)\), with \(C_1\) absolute. The probability that the record information falls below \(m'_n-A\sqrt n\) is at most \(2\exp(-c_2 A^2/(\epsilon^4 b))\) for large \(n\), by (M3) and the count of accepted positions. This is strictly smaller than half the first bound throughout a sufficiently weak window, without independence. Along the chosen subsequence the sum in (M7) therefore exceeds \(A\sqrt n\) with probability bounded away from zero. Its infinite upper excursion has positive probability by the elementary limsup inequality.

The event in (M7) is a tail event even for an irregular deterministic schedule. Changing a fixed number of initial signs changes the log cylinder and width costs by a bounded amount, and the masked word log probabilities also change by a bounded amount by Gibbs comparison at that cut. Thus infinite upper excursion is unchanged. Tail triviality follows from the relative mixing estimate against arbitrarily remote events. This proves (M7) almost surely and finishes the proof of Theorem M.

### 8.6. Density comparison

The entropy threshold gives a concrete density interval at each fixed weak strength. For the stationary revealed-chart experiment, every deterministic recovering set has upper density at least \(b/\log 2\). The balanced schedule has limiting upper density at most \(b/(\log2-C\epsilon^4)\), since every conditional sign probability equals \(1/2+O(\epsilon^2)\). One may improve that estimate by spacing the selected signs, but the exact threshold here concerns entropy. For every prescribed chart, §5 gives a recovery schedule of upper density at most \(C b\): take blocks \([n_j,n_j+k_j)\) with \(k_j=\lceil A b n_j\rceil\) for a sufficiently large absolute \(A\), and \(n_{j+1}/n_j\to\infty\). Their error probabilities are summable. The successive decoded beginnings stabilize to the full history almost surely. The stationary arguments in §8 use an average over the revealed history in (M2). They do not transfer automatically to the empty chart.


## 9. Exact remaining rate in the actual chart with an irregular sign schedule

For a deterministic set \(J\) suppose its record entropy has a rate
\[
                        \frac{m_n}{n}\longrightarrow s<b .
\]
No bound on individual spacings or runs of consecutive readings is imposed. For every finite or infinite prescribed chart \(q\), including the original empty chart, the exact conditional law given \(T_q(z)\) and \(M_\infty\) satisfies
\[
           -\frac1n\log\Pr\{Z_n\text{ is the sampled word}
                        \mid T_q(z),M_\infty\}
                              \longrightarrow b-s
                      \quad\text{a.s. and in mean}.             \tag{R14}
\]
Thus each deterministic recovering schedule with a limiting record entropy rate must spend at least \(h-\chi\) nats per sign, hence must have upper density at least \((h-\chi)/\log2\). We do not assume a limiting rate in the zero-density adaptive theorem of §7.

### 9.1. Averaged bands with a shifted observation set

Let \(J(j)=\{i\ge0:i+j\in J\}\). For each fixed \(B<\infty\) and \(\eta>0\), uniformly for \(0\le j\le B L,\ l\ge\eta L\), the entropy of the \(J(j)\) record through \(l\) under \(\nu\) is
\[
                         (s+o(1))l\qquad (L\to\infty).
\]
Indeed it differs from \(m_{j+l}-m_j\) by a bounded amount by Gibbs comparison at the cut. The rate hypothesis then gives uniformity. The number of prescribed signs in each such record is at most \(C b l\) eventually, since every observed sign contributes conditional entropy bounded below independently of the weak parameter.

For \(r\asymp e^{-L}\), let \(\mathcal E\) denote the partition by the \(J(j)\) record to depth \(D=\lceil K_0 L\rceil\), where \(K_0\) is a fixed large absolute constant as in (Z3), converting from dyadic to natural logarithms. We claim
\[
 \int \sup_{u,\ r\asymp e^{-L}}\ \sum_{E\in\mathcal E}
       \|\Omega_r*(T_p)_*({\bf1}_E g_u\nu)\|_1\,d\nu(p)
                                 \le C e^{-cL}.                 \tag{R15}
\]
The radius comparison constants are fixed. The exponent can be chosen independently of \(B\); the minimum sufficient \(L\) can depend on \(B\) and the rate of convergence of \(m_n/n\). The left side has the same bound for any shorter or longer finite horizon. Shorter horizons follow by merging events. For longer horizons, apply (Z3) to each normalized law and weight by its probability under \(g_u\nu\); the errors sum to \(O(e^{-cL})\) on \([-1,2]\). The tails outside this interval are uniformly negligible by the kernel decay.

**Proof.** Fix \(s<b_1<b_2<b\). Retain the event \(G\) on which both tests (M4) with additive allowance zero hold for every \(l\ge\zeta L\), with the shifted mask and \(\zeta\) a small absolute constant. Its complement has mass \(O(e^{-cL})\) by (M3), the preceding entropy estimate and Gibbs concentration. Fix \(u\) for the moment. In the annular \(L^2\) estimate use
\[
      \sum_{E\in\mathcal E}\frac{1}{\nu(E)}
       \iint A(\xi e^{-L})
        \big|\widehat{(T_p)_*({\bf1}_{E\cap G}g_u\nu)}(\xi)\big|^2
                                                     d\xi\,d\nu(p)
\]
with a fixed smooth nonnegative cutoff covering all the chosen annuli. This gives exactly the reciprocal matched weight used in (M5).

At common depth \(l\ge\zeta L\) use the absolute kernel \(C e^L(1+e^L|x-y|)^{-4}\) on the projected pair. The calculation of (M5) applies on this range by summing distance annuli. All the good tests it uses are at \(l\) or later when \(l\le D\). If \(l>D\), use the information test at \(D\ge\zeta L\). The cost summed over these depths is at most
\[
                C\sum_{l\ge\zeta L}(1+l)^2 e^{-(b_2-b_1)l}.
\]
For shorter common prefixes the signed argument of (R6) gives \(C_\epsilon e^{-c_*L}\) before the reciprocal weights, with an absolute \(c_*>0\) by choosing \(\zeta\) sufficiently small. Its absolute estimates after the frequency integral sum over the disjoint events before taking the supremum reciprocal mass. The number of observed digits through \(D\) is at most \(CbD\), so \(\max_E\nu(E)^{-1}\le\exp(C' b K_0 L)\) by the uniform sign probability floor. The window can be taken sufficiently weak that \(C' b K_0<c_*/2\). Thus the weighted sum of band energies is exponentially small.

Use Plancherel on the enlarged annulus controlling each scale and take Cauchy–Schwarz in the events with weights \(\nu(E)\) summing to one. The \(L^1\) cost on the bounded spatial interval is then exponentially small in mean over histories. Outside use the Schwartz tails; restoring the removed input costs \(O(\nu(G^c))\) in total \(L^1\). To pass to the supremum over \(u\), truncate histories to \(\lfloor c' L\rfloor\) signs as in (R5). This proves (R15).


### 9.2. Transfer and disintegration

Let \(\eta_{u,\omega}^{(j)}\) denote the conditional input under \(\nu_u\) given its entire \(J(j)\) record \(\omega\). For every \(q,u\) and \(0\le j\le B L\),
\[
       \mathbb E_\omega
        \|\Omega_{e^{-L}}*(T_q)_*\eta_{u,\omega}^{(j)}\|_1
                          \le C e^{-c L}.                       \tag{R16}
\]
The expectation uses the record law under \(\nu_u\). To see this, first work at a finite record horizon. The norm in expectation is the sum of norms for the unnormalized input restrictions to its events. Stop the original words \(w\) at width \(W\asymp e^{-2L/3}\). Each retained piece has continuation density \(g_{uw}\), and upon summing over the events the residual record runs over the partition for \(J(j+|w|)\) at the remaining horizon. Restrictions inside \(w\) are already resolved by that word. Pull back the kernel to radius \(e^{-L}/W\asymp e^{-L/3}\). The chart replacement \(T_{\bar w q}\to T_p\) for \(p\in[\bar w]\) costs \(O(e^{-(0.6-1/3)L})\) over all the residual events together, since their masses sum to one. Average over that cylinder, and cancel its probability against \(\nu_u[w]\asymp\nu[w]=\nu[\bar w]\). For each fixed word length the reversed cylinders are disjoint, the shifted mask is common, and (R15) at scale \(L/3\) applies with an enlarged constant \(B\). There are only \(O(L)\) lengths. This proves (R16) for finite records, with an exponent still independent of \(B\). Conditional weak convergence and Fatou give the infinite-record estimate.

Interpolating with the \(O(e^L)\) supremum bound, then summing dyadic bands, gives the existence almost surely of densities \(f_{q,u,\omega}^{(j)}\) of these conditional projections and, for some \(p>1\),
\[
 \sup_{q,u}\mathbb E_\omega
                  \|f_{q,u,\omega}^{(j)}\|_p^p \le e^{o(j)}
                             \qquad(j\to\infty).                 \tag{R17}
\]
In detail, take \(p-1<c/2\) in (R16). For every small \(\kappa>0\) the \(p\)-th moments of the band norms are \(O(e^{-cL/2})\) for \(L\ge\kappa j\) once \(j\) is large, by taking \(B=1/\kappa\). Use Minkowski in the product of the record space and length. The smoothed low part at that starting scale has norm at most \(C e^{\kappa j}\). Let \(\kappa\downarrow0\). The same summation with fixed \(j\), including zero, gives finite moments and convergence to the actual projected density by distributional uniqueness.

Condition first on the complete record. Before the scalar is observed, the sampled probability of the compatible prefix \(w=Z_n\) is comparable to \(\nu[w]/\nu[M_n]\) by Gibbs comparison. Adding the scalar multiplies it exactly by the ratio of the residual density after \(w\), evaluated at the normalized residual output, to the root density at the sampled output, with factor \(1/W_w(q)\). The respective densities are the ones in (R17) for \(j=n\) with continuation after \(w\), and for \(j=0\). At the sampled residual output the upper log tail beyond \(\eta n\), averaged over the remaining record and conditional on each \(w\), is at most \(e^{-(p-1)\eta n+o(n)}\). The lower tail is at most \(e^{-\eta n}\) by support length one. By summability, the log ratio of densities is \(o(n)\) almost surely. Thus
\[
    -\log\pi^*[Z_n]=-\log(\nu[Z_n]/W_{Z_n}(q))+\log\nu[M_n]+o(n)
                                    =(b-s)n+o(n)
\]
by ergodicity and (M3). Counting the possible word outcomes gives uniform integrability after division by \(n\), proving (R14).


## 10. Sharp sampling costs for the actual forecast

All assertions in this section apply to **each initial chart**, including the empty chart, at every sufficiently weak fixed strength with \(b=h-\chi>0\). The minimum limiting entropy rate of a deterministic sign schedule permitting almost-sure recovery is exactly
\[
                                        b .                    \tag{R18}
\]
The minimum is attained. The decoder sees one exact scalar forecast and the signs at the specified positions. No labels of the other signs are supplied. We also determine a sharp threshold for independent sampling and the first correction to the minimum density of deterministic schedules.

### 10.1. From zero residual rate to point masses

We first record an implication of [P4](posterior.md). Let \(O\) be any observation that includes the exact reading \(T_q(z)\) and suppose
\[
              -n^{-1}\log\Pr\{Z_n\text{ is the sampled word}
                                             \mid O\}\to0
                         \quad\text{almost surely}.             \tag{R19}
\]
Then a deterministic zero-density set of additional individual signs suffices for exact decoding. Also independent Bernoulli readings at **any** fixed positive density suffice almost surely in the choice of positions.

Indeed let \(\delta>0\) be the simultaneous lower Hamming separation in (P8). Pick \(a_j\downarrow0\) positive and deterministic increasing depths \(n_j\) so large that \(a_j n_j\ge j^2\) and, with probability at least \(1-2^{-j}\), the sampled prefix belongs to the list of posterior masses at least \(e^{-\delta a_j n_j/2}\). This uses (R19). Use versions supported on the exact fiber, discarding any candidate not extending to the exact reading. Sample positions independently with probability \(a_j\) on \([n_{j-1},n_j)\), with \(n_0=0\) and \(a_j\le1\). Almost every resulting set has zero density by the strong law for independent bounded variables. For fixed typical data, eventually the true word belongs to every list. Every listed word disagreeing within its first half then differs from the true word in at least \(\delta n_j\) positions by (P8). The chance of matching the probes is at most \(e^{-\delta a_j n_j}\) for each such word. Their number is at most \(e^{\delta a_j n_j/2}\), so the error probabilities are summable. The first half of any surviving word gives the true answer eventually. This yields a Borel inverse by stabilization and a deterministic set by Fubini. A fixed positive sampling probability dominates the required \(a_j\)'s eventually, with bounded initial losses, proving the other assertion.

### 10.2. Exact threshold for independent sampling

For a deterministic two-sided mask \(\omega\in\{0,1\}^{\mathbb Z}\) define
\[
      H_*(\omega)=\omega_0
       H_\nu\big(z_0\mid z_i:\ i<0,\ \omega_i=1\big)
\]
using the stationary extension of the sign law; this is a number, averaged over the selected signs. The function on masks is continuous with exponentially small variations. Indeed fix the last \(j\) mask positions and compare to using only the selected signs there. Arbitrary earlier conditional states in the invariant ball give final probabilities within \(O(\lambda^j)\) by the common observed and omitted updates of (Z3). The entropy function is Lipschitz in the allowed probability range. Average over the common recent sign marginal. Thus for the mask shift \(T\) and any extension of a deterministic schedule to negative indices,
\[
                       m_n=\sum_{i<n} H_*(T^i\omega)+O(1),
                 \qquad\text{sum from }i=0 .                   \tag{R20}
\]
For independent sampling at density \(d\), put \(s(d)=\int H_*\,d\mathbb B_d\) for the Bernoulli mask law. Almost every such schedule has limiting entropy \(s(d)\). This function is continuous and strictly increasing from \(0\) to \(h\). Coupling by common independent uniform variables gives for \(d'>d\)
\[
    c_0(d'-d)\le s(d')-s(d)\le(\log2)(d'-d)
\]
for a constant \(c_0>0\). Indeed every newly exposed sign has entropy at least \(c_0\) even given any other prescribed signs, because conditional independence given the hidden trajectory leaves its probability uniformly away from zero and one.

There is therefore a unique \(d_*\) with \(s(d_*)=b\). Below \(d_*\) almost every independent mask leaves exact posterior information rate \(b-s(d)>0\) by (R14). At \(d_*\) the residual rate is zero. To prove the latter, couple the mask with a countable increasing family of thinner masks \(d_j\uparrow d_*\). For almost every mask family the thinner posterior rates all hold. Refining to the full \(d_*\) record can only decrease their sampled log losses up to \(o(n)\) almost surely by the likelihood-ratio bound used in (Z1). Let \(j\to\infty\). This proves (R19). Adding the zero-density schedule from §10.1 preserves both limiting density and limiting entropy, proving attainability in (R18). Necessity among schedules having a limiting entropy follows from (R14).

For any \(d>d_*\), take the union of an independent \(d_*\)-mask and independent extra probes of density \((d-d_*)/(1-d_*)\). By §10.1 almost every such pair permits decoding. The union has the Bernoulli law at \(d\), and exact decodability is a property of the union of known positions. More explicitly, it is equivalent to zero limiting prediction error for each finite prefix as increasing finite parts of the supplied mask are revealed with the scalar. These errors are measurable in the mask. Thus Fubini gives almost-sure exact decoding for the Bernoulli schedule at \(d\). To dispense with extra probes at \(d_*\) itself requires one further argument.


### 10.3. Exact recovery at the Bernoulli threshold

In fact the endpoint in §10.2 **itself succeeds almost surely**, for every prescribed initial chart in this strictly supercritical experiment. The proof uses the positive baseline sampling probability \(d_*\). It does not apply at \(h=\chi\).

**Square-root information budget.** Let \(J\) have the Bernoulli law of density \(d_*\), independently of the signs, and let \(I_i=-\log\nu[M_i]\) be the sampled record information for its realized indices. We claim that
\[
               H(Z_n\mid T_q(z),J,M_\infty)\le C\sqrt n .       \tag{R21}
\]
The expectation includes the random positions. Indeed \(\mathbb E I_i=bi+O(1)\) by (R20). Conditional on fixed indices use (M3); the cost \(m_i\) itself has sub-Gaussian tails about its expectation at scale \(\sqrt i\) by bounded differences in the independent mask positions, since toggling one position costs at most \(\log2\). The same applies to every subinterval of length \(i\). By Gibbs comparison the information on a subinterval differs from the difference of the two accumulated records by \(O(1)\). Thus
\[
      \mathbb E\max_{i\le l}|I_i-bi|\le C\sqrt l,\qquad
      \mathbb E\max_{i\le l}|R_i+bi|\le C\sqrt l,\qquad
                         R_i=S_i(\psi-\phi).
 \tag{R22}
\]
For the first maximal estimate take a dyadic horizon between \(l\) and \(2l\) and decompose each initial interval into at most one dyadic interval per level. The expected largest centered increment at level \(r\) is \(O(\sqrt{l\,2^{-r}(1+r)}+1)\) by the union and tail bounds. Sum over levels. The second estimate follows from the Gibbs martingale maximal inequality.

Take \(j\le l\le2j\), choose \(\chi<\beta<\chi_2/2\), and use a grid of mesh \(t=e^{-\beta l}\). Give the decoder the first \(j\) signs and the observed signs at the mask positions from \(j\) through \(l-1\). We bound its posterior log loss on \(Z_l\). Except with exponentially small probability the prefix of length \(j\) has second width at most \(t\), and the width at \(l\) in chart \(q\) exceeds \(t\). This uses the two strict margins in the choice of \(\beta\). In the sampled cell the prior mass \(A_l\) from the true \(l\)-word satisfies
\[
                       A_l\ge t\, e^{R_l} l^{-C}
\]
outside probability \(O(l^{-6})\), by the counting lower estimate. For \(j\le i<l\), let \(B_i\) be the prior mass in the cell first splitting at index \(i\) and matching the observed signs through \(l-1\). Then, outside probability \(O(l^{-5})\) including the width failures, simultaneously
\[
                B_i\le t\, e^{R_i}\,
                    \nu[M_{[i,l)}]\, l^C,                      \tag{R23}
\]
where \(\nu[M_{[i,l)}]\) is the probability of the realized mask word on this interval.


Indeed on the second-width event, [D3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md) sends every such pair to a ball test of radius \(Ct\) in any coupled stationary history. After the shared prefix move to the shifted history and divide by its width. As in §1 of [arcsine](arcsine.md), divide that width into \(O(l)\) deterministic dyadic bins; the ratio \(\nu[Z_i]/W_i\) is comparable to \(e^{R_i}\). In each bin apply (M2), with the matching record on the next \(l-i\) signs. This is exactly the weight after dividing by \(\nu[M_{[i,l)}]\). The expectation of the resulting normalized bound over the random positions is \(O(l)\). In fact the required \(L\) in (M1) has uniformly bounded \(\mathbb E e^{C L}\). If \(N_g\) counts the first \(g\) mask ones from \(i\), then for a fixed \(t_0>C\),
\[
            \mathbb E e^{t_0(N_g-\zeta g)}
              =[(1+d_*(e^{t_0}-1))e^{-t_0\zeta}]^g
                         \le e^{-t_0\zeta g/2}
\]
in a sufficiently weak window, since \(d_*=O(b)\). Sum over \(g\) to bound the moment of the supremum. Markov's inequality and the union over \(i\) prove (R23).

The desired sampled posterior is \(A_l/(A_l+\sum B_i)\). Equations (R22)–(R23) bound its log loss by
\[
             \max_{j\le i\le l}(R_i+I_i)-(R_l+I_l)+O(\log l)
\]
on the good event, since \(\log\nu[M_{[i,l)}]=I_i-I_l+O(1)\). The exceptional events cost \(o(1)\) in expectation by the \(O(l^2)\) second moment bound for posterior log loss, by counting its possible words. This gives an expected bound \(C\sqrt l\). Conditioning on the whole mask and exact scalar only improves expected loss. Sum the entropy chain over successive dyadic intervals, truncating the last one at \(n\) and charging the first digit separately. This gives (R21).

**Removing the extra probes.** For a fixed \(K>0\) add independent probes of probability \(K/\sqrt n\) in the first \(n\) positions, taking \(n>K^2\). Given the baseline observations, list the \(n\)-words with posterior at least \(e^{-\delta K\sqrt n/2}\), using \(\delta\) from (P8). The true word is omitted with probability at most \(2C/(\delta K)\) by (R21). The union argument of §10.1 bounds the chance of any surviving disagreement in the first half by \(e^{-\delta K\sqrt n/2}+O(e^{-cn})\). In particular the expected optimal error for any fixed prefix length under the enhanced mask has limsup at most \(2C/(\delta K)\). Revealing the origin of each probe, baseline or extra, does not change this optimal error, since conditional on the union the origin labels are independent of the signs and the scalar.

The enhanced mask law relative to the baseline product law has a likelihood \(L_n\) depending on the first \(n\) positions only, with
\[
       \mathbb E L_n^2
             =\left(1+\frac{(1-d_*)K^2}{d_* n}\right)^n
                    \le e^{(1-d_*)K^2/d_*}.
\]
For each fixed \(K\), its integral against every fixed bounded measurable function of the infinite mask tends to the baseline integral. This follows first for finite-coordinate tests by convergence of the finite marginals, then in general by \(L^2\) approximation and the displayed uniform bound. Apply this to the optimal conditional error for a **fixed** target prefix as a function of the entire mask. It is measurable by the finite-mask approximation in §10.2. Therefore its baseline mean is at most \(2C/(\delta K)\). Let \(K\to\infty\), after the limit in \(n\). Every fixed prefix has zero error almost surely in the baseline mask. Taking all prefix lengths proves endpoint inversion. The second-moment bound need not be uniform in \(K\).

Consequently the complete Bernoulli result at each prescribed chart is
\[
 \boxed{\quad s(d)<b\ \Rightarrow\ \text{exact posterior rate }b-s(d)>0,
 \qquad s(d)\ge b\ \Rightarrow\ \text{almost-sure inversion}.\quad}
 \tag{R24}
\]
The almost-sure statement is in the independent mask and sampled sign law. For a fixed mask that succeeds, the observation consists just of that schedule's signs and one scalar.


## 11. How often individual signs must be read

Among deterministic schedules with both a limiting density and a limiting record entropy rate, let \(d_{\min}\) be the least possible density allowing almost-sure reconstruction in the given chart. It is the same in every prescribed chart. With \(T\) the shift on two-sided binary masks,
\[
      d_{\min}
         =\min\left\{\int\omega_0\,d\lambda(\omega):
           \lambda\ \text{shift invariant},\
           \int H_*\,d\lambda\ge b\right\}.                       \tag{R25}
\]
This is a continuous optimization over invariant probabilities on the schedule space, using (R20). In particular the minimum on the left is attained.

For the lower bound take any empirical limit of the mask. The two integrals are its two given rates by (R20), and (R14) forces the constraint. For the converse choose an invariant optimizer, which exists by compactness. Its entropy integral must equal \(b\), by mixing with the all-zero schedule if necessary. Choose a one-sided mask generic for this measure. For completeness such a mask can be made by concatenating independent length-\(j\) samples of the invariant measure for \(j=1,2,\ldots\). For each fixed word, occurrences crossing joints have vanishing frequency. The centered counts in the independent blocks have variances \(O(j^2)\), so after division by the cumulative lengths of order \(j^2\) the variance series is summable. The strong law by summing these normalized increments and partial summation gives the desired frequencies; partial final blocks are negligible.

Thin this generic mask independently with retention parameter \(p\). Each fixed finite mask statistic then has the average predicted by the original invariant measure thinned at \(p\), almost surely: the expected averages converge by genericity, and splitting positions into residue classes of the window length permits the independent strong law. Use uniform approximation for \(H_*\). Along a countable sequence \(p\uparrow1\) the thinned entropy rates increase strictly to \(b\), by the same uniform conditional entropy lower bound as in §10.2. The nested refinement argument thus gives (R19) for the original generic mask. The zero-density completion preserves its density and entropy rate. This proves (R25).

### The first correction to the counting bound

Set \(H_0=\log2\), \(d_0=b/H_0\), \(\ell=1/d_0\), \(L=\lfloor\ell\rfloor\) and \(\theta=\ell-L\). In the weak window define the continuous piecewise linear function \(F\) by interpolation of \(F(j)=r^{2j}\) at positive integers \(j\). Then
\[
           d_{\min}=d_0+
                \frac{b\epsilon^4}{2H_0^2}
               \big((1-\theta)r^{2L}+\theta r^{2(L+1)}\big)
                   \big(1+O(r^L)\big).
 \tag{R26}
\]
The exponentially small correction is positive even though for very sparse schedules the density is extremely close to \(b/\log2\).

Indeed for successive recorded signs separated by \(g\) unit steps,
\(\mathbb E z_i z_{i+g}=\epsilon^2 r^g\) by the eigenfunction identity and unit normalization. Symmetry gives unbiased signs. The entropy of the later sign conditioned on all preceding recorded signs is at most its entropy given just this neighbor, which is at most
\(H_0-\epsilon^4 r^{2g}/2\) by the binary entropy expansion or Pinsker. For density \(d>0\) the mean gap tends to \(1/d\). Convexity of \(F\), including across integer intervals, gives
\[
                       b\le d\big(H_0-\epsilon^4 F(1/d)/2\big)
\]
for any recovering regular schedule. Since \(d\ge d_0\) and \(F\) decreases, this already gives the lower bound with the displayed leading correction.

For an upper bound use gaps only \(\lfloor1/d\rfloor,\lceil1/d\rceil\), with the relative frequencies giving mean \(1/d\). Such a stationary schedule law exists, for example by taking positions \(j\) with \(\lfloor (j+1)d+U\rfloor>\lfloor jd+U\rfloor\) for a uniform phase \(U\). Suppose the smaller gap is at least \(L-1\). The conditional sign mean after a gap \(g\) is
\[
                    \epsilon^2 r^g(z_{\rm previous}+O(r^{L-1})).
\]
In detail, before a selected sign the centered scaled state has norm \(O(r^{L-1})\), since its last normalized likelihood update is bounded and there have been at least \(L-1\) heat steps. Multiplication by the new letter and normalization, before heat propagation, gives first coefficient equal to that sign plus \(O(r^{L-1})\). The \(g\) heat steps give the displayed mean. This applies with any earlier record and passes to the infinite past. The binary entropy series therefore gives a lower bound on the record rate
\[
                  d\big(H_0-\tfrac12\epsilon^4 F(1/d)
                                                  (1+C r^L)\big).
\]
Take \(d=d_0+b\epsilon^4 F(\ell)(1+C' r^L)/(2H_0^2)\). Then \(1/d=\ell+O(\epsilon^4 L r^{2L})\), so the minimum gap is at least \(L-1\), and \(F(1/d)=F(\ell)(1+O(r^L))\) by the bounded logarithmic slope of the interpolation and \(Lr^L=O(1)\). For large absolute \(C'\) the lower bound is at least \(b\). Apply (R25) to obtain (R26).

The positive-density thresholds assume additional readings are individual symbols at specified positions. They do not charge a real-valued side observation as a single binary symbol. The [two-reading reconstruction](deletion.md) uses a different observation model.


## 12. Exact decoding below the pressure boundary

We return to the **single reading alone**. No supplementary signs, second reading, timing information about a hidden prefix or random initial chart are supplied. In this section the only hypothesis beyond the sufficiently weak positive cosine window is
\[
                               S<1,\qquad P(S\phi)=0 .
\]
In particular \(h<\chi\). Formal overlaps are allowed.

**Theorem O.** At every parameter with \(S<1\), and for every prescribed finite or infinite chart \(q\), \(T_q\) has an almost-sure inverse under the actual stationary law. In particular this holds for the original signed forecast at every strength on this side of the pressure boundary. The almost-everywhere assertion is essential for charts with collisions. It concerns uniqueness on a full-measure set of inputs.

The proof matches two hypothetical inverse branches at small scales. Agreement of their limiting supports near a single interior gap synchronizes their reverse histories. At matched geometric scales this forces agreement of long stretches of symbols up to very few insertions and deletions, contradicting [the edit exclusion](review-deletion-lag.md).

### 12.1. A stationary observation excludes even arbitrary competitors

Use the equilibrium law \(\mu_S\) of \(S\phi\), with \(\mu_S[w]\asymp W_w(p)^S\) uniformly in all charts. In (B10) the sampled future can have law \(\nu\), the competing future \(\mu_S\), and the chart history law \(\nu\):
\[
 \iiint_{{x_0\ne y_0}}{\bf1}_{|T_p(x)-T_p(y)|\le t}
                   \,d\nu(x)d\mu_S(y)d\nu(p)\le C_\epsilon t.
 \tag{O1}
\]
Here one needs only the change of **one future** in [bridges §§4–5](bridges.md). Indeed the uniform congestion bound (1) gives the future estimate (B2) for \(\mu_S\) with any fixed small exponent loss when the window is sufficiently weak: the stopped masses are \(O_\epsilon(t^S)\), the multiplicity is \(t^{-o(1)}\) for \(S<1\), and \(S\to1\) uniformly. The history Fourier estimate (B9) is unchanged. In the box estimates for (B11), use \(C_\epsilon R^\eta\nu[I]\) and \(C_\epsilon R^\eta\mu_S[I']\) respectively for the squared bounds. The same degree bound and Cauchy–Schwarz sum the mixed products. The Gaussian summation to (B10) is identical. No assertion of positive length for \(\mu_S\) is used.

Thus for stationary \((p,x)\), with the actual joint two-sided law,
\[
 \Pr\{\exists y:\ y_0\ne x_0,\ |T_p(x)-T_p(y)|\le t\}
                                      \le C_\epsilon t^{1-S}.
 \tag{O2}
\]
Indeed stop the competing code at width \(t\). The entire cylinder gives distance at most \(2t\) and has \(\mu_S\)-mass at least \(c t^S\). Use (O1) and the bounded conditional likelihood of the true future. Taking \(t\to0\) and then applying this assertion after each finite shift shows that a stationary pair has a unique address in its chart, even against nongeneric competitors.

A second full-measure property concerns endpoints. For \(\nu\)-almost every infinite history \(p\), **every two distinct eventually constant tails** have different \(T_p\)-values. Fix opposite-sign tails \(x,y\). At a putative equality point \(p\), every sufficiently long prefix \(w\) has corrected value difference \(|G_w(x)-G_w(y)|\le\epsilon^4\) by continuity. The distribution over continuations in that history cylinder of the corrected difference has Fourier decay by [B8–B9](bridges.md), so has no atom at zero. For example, integrate its characteristic function against a narrowing Gaussian test for that atom. Countably many words suffice. For tails with a common prefix, remove it by the restriction identity; prepending a fixed word to the history gives a law absolutely continuous relative to \(\nu\). Take the countable intersection over all eventually constant pairs.

### 12.2. A gap germ synchronizes two local copies

Let \(p,p'\) satisfy the endpoint property just proved. Suppose two increasing affine embeddings
\[
                   A(t)=a+u t,\qquad A'(t)=a'+u't,\qquad u,u'>0
\]
give identical supports \(A(K_p)\) and \(A'(K_{p'})\) on an open interval \(I\) containing a common point. Here identical on \(I\) means that the intersections with \(I\) coincide. Each chart image is perfect by positive cylinder widths and shrinking cylinders and has empty interior since \(S<1\). Thus a complementary gap with both endpoints in \(I\) exists.

**Synchronization lemma.** Up to interchanging the copies, there is a finite word \(v\), possibly empty, such that
\[
           p'=\bar v p,\qquad
           A'\circ T_{p'}(x)=A\circ T_p(vx)\quad(x\in\Sigma).
 \tag{O3}
\]
The relation is global even though the support test was local.

**Proof.** Use the left endpoint of the chosen gap. Each of its addresses is eventually constantly plus: a sufficiently small cylinder containing the endpoint must have its right endpoint there, since a larger right endpoint within less than the gap width would land in the gap. There is a unique address by the assumed endpoint property and the uniqueness of the extreme address in every cylinder. Hence near this endpoint only one prescribed initial cylinder of that address contributes, since the rest is compact. The same holds in the second copy.

In that cylinder the right endpoint is its maximum. The [R1 score argument](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/rigidity.md) applies to its own initial chart. We spell out the required uniformity. If \(r_U\) is the upper root in the transition window, all chart gaps have positive part bounded by \((2+O(\epsilon^2))(r_U-r)\) in units of parent width, by (R2), (T7)–(T8) and passage from finite to infinite histories. The limiting positive relative gap at repeated plus is \(\gamma=(2+O(\epsilon^2))(r_U-r)>0\). Indeed \(S<1\) excludes interval filling, and the same limiting plus chart is reached from every initial chart. The plus child width ratio tends to a common \(c_+=1/2+O(\epsilon^2)\). For all large \(j\), the inner gap of the cylinder \(+^j\) after the chosen prefix is a genuine gap. Its points are closer to the extreme than any other child of a strict ancestor, by the comparison of distances \((1/2+O(\epsilon^2))W_{+^j}\) and \((1/2+O(\epsilon^2))W_{+^{j-1}}\). Its score, length divided by distance from midpoint to the extreme, tends to \(\gamma/(c_++\gamma/2)\). Every other true gap is contained in a formal gap at a word of form \(+^k-w\), obtained by following its midpoint through child hulls until both miss. Such a word has width at most \((1/2+O(\epsilon^2))W_{+^k}\) and distance from the maximum at least \((1/2-O(\epsilon^2))W_{+^k}\). Thus its score is at most \((1+O(\epsilon^2))\gamma\). These estimates also hold after the initial cylinder embedding.

Consequently the gaps with score above three quarters of the limiting maximal score are exactly the consecutive repeated-plus gaps sufficiently near that endpoint. They agree in the two charts in order, with indices differing by a fixed integer. The right endpoints of **three successive** such gaps, together with the extreme, give the four values on
\[
                         -^\infty,\quad +-^\infty,\quad
                         ++-^\infty,\quad +^\infty
\]
in a repeated-plus cylinder common to the comparison. Indeed the first right endpoint is the left endpoint of the next plus child. Its right endpoint is the common extreme, and the next two gap right endpoints give the indicated interior readings. These are the sign-reflected landmarks of [January (11)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior.md). Equality of the four images identifies the two normalized restriction charts by that injective cross-ratio and sign symmetry, and also identifies the full affine placements of those cylinders.

Call the resulting words \(w,w'\) in the original two copies. Then \(\bar w p=\overline{w'}p'\). Suppose \(|w|\ge |w'|\); then \(w=vw'\) and \(p'=\bar v p\). The embedding of the second chart must be exactly the affine embedding of \(T_{\bar v p}\) in the first via restriction to \(v\): these two embeddings agree at the two distinct endpoints of the \(w'\) restriction. This proves (O3).


### 12.3. Isolating a single ancestor at a typical scale

Suppose an almost-sure inverse does not exist. By [FC15](fixed-chart.md) and countability there are disjoint compact pieces \(E,E'\) on which \(T_q\) is injective, with positive common projected mass. Indeed, at a failure the conditional law gives positive mass to two disjoint prefix cylinders on a positive set of readings. Intersect both with the countable full-measure compact decomposition. On each of the two chosen pieces, writing \(W_j=W_{Z_j}(q)\), the estimate
\[
                 |T_q(x)-T_q(y)|\ge c(1+j)^{-A_0} W_j(x)
                        \quad (|x\wedge y|=j)                   \tag{O4}
\]
holds for some fixed \(c,A_0\). Let \(\sigma,\sigma'\) be the projections of \(\nu|_E,\nu|_{E'}\), and sample \(Y\) from their normalized common part. Lift it uniquely in the pieces to \(x,x'\). Each marginal is bounded by a fixed multiple of \(\nu\).

Choose a real \(L\) uniformly on \([T,2T]\) independently of this pair. Put \(t=e^{-L}\) and
\[
              n=\min\{j:W_j(x)\le t\},\qquad
              n'=\min\{j:W_j(x')\le t\}.
\]
Both indices are between positive constant multiples of \(T\). For fixed \(J\ge1\), the following event has probability at least \(1-C_\epsilon e^{-c_\epsilon J}-o_T(1)\):
\[
 \begin{split}
  \{z\in E: |T_q(z)-Y|\le t\}&\subset [x|_{n-J}],\\
  \{z\in E':|T_q(z)-Y|\le t\}&\subset [x'|_{n'-J}].
 \end{split}                                                    \tag{O5}
\]
Constants here can also depend on the fixed two pieces and their common mass.

To prove this for \(E\), (O4) and the upper child width ratio \(c_*<1\) exclude splits before \(n-C\log n\) for large \(n\). At the remaining split depths \(j<n-J\) the second width satisfies \(B_{Z_j}=o(t)\) uniformly by the strict exponent gap and \(W_n\asymp t\). Thus, attaching a stationary history \(p\) to \(x\) under the reference input law, [D3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md) gives distance at most \(C_\epsilon t\) in that chart too. The shifted pair at depth \(j\) then fails the uniqueness test of (O2) at radius \(C'_\epsilon c_*^{n-j}\). For fixed \(n,j\) this has probability \(O_\epsilon(c_*^{(n-j)(1-S)})\) under the reference law, since the shifted sample is stationary. To handle the random stopping depth, integrate in \(L\) first. For each fixed \(x\) the set of \(L\) giving index \(n\) has length at most a fixed constant. Thus summing over the \(O(T)\) possible \(n\) costs a bounded factor after division by \(T\). Sum geometrically over \(n-j>J\), using marginal domination. This proves (O5). The argument does not need independence between the two lifted inputs.

### 12.4. Matching the width clocks

Write \(l_j(x)=-\log W_j(x)\). For every \(\delta>0\), under the above sampling as \(T\to\infty\),
\[
     \Pr\{x_n\ne x'_{n'}\ \text{or}\
                    |l_n(x)-l_{n'}(x')|\ge\delta\}\longrightarrow0 .
 \tag{O6}
\]
Signs are indexed from zero, so these are the signs immediately following the stopped prefixes.

**Proof.** Otherwise along a subsequence the failure probability is at least some \(\eta>0\). Fix \(J\) large enough that (O5) removes less than \(\eta/4\) for large \(T\). Write \(u=x|_{n-J}\), and form the triple
\[
              (p_0,z_0,R_0)
                   =(\bar u q,\ \sigma_{\rm sh}^{\,n-J}x,\ W_{n-J}(x)/t)
\]
where \(\sigma_{\rm sh}\) is the symbol shift. Form the analogous triple for \(x'\). The third coordinates are bounded above and away from zero by constants depending on \(J\). Histories are in the compact finite-or-infinite history space with a termination symbol.

Every subsequential weak limit of either triple, even for the unnormalized restriction to the retained failure event, is dominated by a constant times the stationary two-sided pair law times Lebesgue measure in \(\log R_0\) on its bounded range. To see this, take a nonnegative continuous test. Replace the finite extension \(\bar u q\) by the actual stationary past after \(n-J\) shifts, at uniformly vanishing cost by common prefix length. Use domination of the input marginal by \(\nu\). Sum over the \(O(T)\) deterministic indices \(n\); for each, the variable \(\log R_0=L-l_{n-J}(x)\) has Jacobian one in \(L\). Enlarge its allowed range to the whole fixed bounded interval, drop the stopping condition, and use stationarity at the deterministic shift. The division by \(T\) proves the domination. Thus almost every limiting triple has the endpoint uniqueness and center uniqueness of §12.1. Furthermore the first crossing below relative width one in the limit occurs **strictly at step \(J\)**. Indeed the inequalities hold weakly by continuity and the equality boundaries are null by the Lebesgue factor. The statements include the possibility of both triples being dependent.


We justify that a positive-mass limiting failure still supplies equal supports locally. Relative to \(\sigma+\sigma'\) the densities of \(\sigma,\sigma'\) at \(Y\) are both positive almost surely under the common part. Restrict once to both densities bounded below by a fixed positive constant, losing less than \(\eta/4\). By differentiation, on \(I_t=[Y-t,Y+t]\), the two measures after assignment of their own unit total masses on \(I_t\) differ in total variation by \(o(1)\). Indeed their two densities have vanishing mean absolute deviations from the values at the center, relative to \((\sigma+\sigma')(I_t)\). Also
\[
         \nu(E\mid [u])\to1,\qquad \nu(E'\mid [u'])\to1
\]
by differentiation along symbolic prefixes. All these errors tend to zero in probability under the sampled pairs, hence can be required to tend to zero along the retained subsequence, with vanishing further loss of mass. The masses \(\sigma(I_t)\) and \(\nu[u]\) are comparable with constants depending on \(J\) on these events. The upper bound is (O5). For the lower bound the sampled \(n\)-cylinder lies in the preimage of \(I_t\) and has mass at least \(c_J\nu[u]\), whereas \([u]\setminus E\) has mass \(o(\nu[u])\). The primed comparison holds too.

Take a joint weak limit of the restricted triple pairs. It has positive mass. Choose a support point satisfying the stated full-measure properties, and a sequence of retained pairs converging to it. Denote the limiting triples by \((p,z,R),(p',z',R')\). On the open interval \((-1,1)\) the two sets
\[
    R(K_p-T_p(z)),\qquad R'(K_{p'}-T_{p'}(z'))
 \tag{O7}
\]
agree. Indeed evaluate continuous test functions supported in that interval after centering at \(Y\) and dividing distances by \(t\). By (O5) each unnormalized projected piece receives only its chosen ancestor. Replacing its restriction to \(E\) by the full ancestor costs \(o(1)\) after normalization by \(\sigma(I_t)\). The tail laws in the ancestors have weakly convergent subsequences with full support by uniform two-sided Gibbs comparison. The bounded, positive ancestor normalization factors also have convergent subsequences. Exact affine restriction and uniform convergence of charts show that the limits on the open interval are the corresponding affine projections of these full-support laws times positive constants. The total variation comparison proves equality on all these tests, hence equality of the relative supports. This avoids any need to pass an equality of small-scale sets through differentiation.

Apply (O3) to (O7). Up to interchanging the triples there is a word \(v\) with \(p'=\bar v p\) and
\[
   R'(T_{p'}(x)-T_{p'}(z'))=
               R(T_p(vx)-T_p(z))\qquad(x\in\Sigma).
\]
Setting \(x=z'\) and using center uniqueness gives \(z=vz'\). The affine scale is \(R'=R W_v(p)\). Thus the second limiting triple is exactly the first after \(|v|\) steps of symbolic restriction, including its scale. Both clocks first cross below one at step \(J\). Strictly decreasing widths force \(|v|=0\), so the triples coincide. This contradicts the retained failure: the signs after \(J\) steps and the logarithms of the widths relative to \(t\) there depend continuously on the triples, and the asserted discrepancy is closed. We conclude (O6).

### 12.5. Eliminating the common part

Take \(\delta\) less than a third of the minimum one-step log width cost. Integrate (O6) over logarithmic time \([0,T]\) rather than \([T,2T]\), by summing the geometrically decreasing half-intervals. The expected proportion of bad time tends to zero. Every pair of indices matched at a good time has identical next signs and right clock endpoints within \(\delta\). Such matched indices are strictly order preserving and one-to-one, since successive clock endpoints on either path have gaps greater than \(3\delta\). A full tick missed by the matching contributes at least the minimum log width cost in bad time. The boundary ticks and the initial symbol cost only \(O(1)\). Thus the two strings through their stopping times at \(T\) have insertion-deletion distance \(o_{\Pr}(T)\). By the width law both stopping lengths are \(T/\chi+o_{\Pr}(T)\), so truncating to the common deterministic length \(\lfloor T/\chi\rfloor\) still gives \(o_{\Pr}(T)\) edit distance.

This is impossible for the two lifted samples. Their first discrepancy is bounded because they lie in fixed disjoint compact pieces. The [edit exclusion (DL3)](review-deletion-lag.md) bounds the number of length-\(n\) words admitting a competitor with the same scalar, a split by \(n/2\), and edit distance at most \(c_0 n/\log(2/\epsilon)\), by \(2^n e^{-c_1 n}\) with absolute \(c_1>0\). The statement applies to a prescribed initial chart \(q\) as well: in the common-run proof (DL4) both restricted charts are obtained by prepending reversed words to \(q\), and the canonical alignment starts each new comparison after two differing digits or after termination of one prefix. The possible one-sided termination case for nonempty \(q\) is addressed below. The maximum \(\nu\)-mass of a cylinder is at most \((1/2+C\epsilon^2)^n\), so for sufficiently weak strength the probability of the excluded comparison tends to zero, including under the dominated marginal of \(x\). The contradiction proves Theorem O for the empty chart.


**One-sided starts in a general chart.** In the canonical common-subsequence alignment of DL3, a run may start at zero on one side and a positive index on the other. The normalized charts could then even agree when \(q\) is periodic. The actual widths in this case are separated. Before the run their ratio, smaller over larger, is at most \(0.51\). Throughout any identical continuation the ratio changes by a factor \(1+o_{\epsilon\to0}(1)\) uniformly in the continuation length. Indeed the log child-width ratios after \(j\) common symbols differ by at most \(\min(C\epsilon^2,C\,0.6^j)\), by the uniform relative-width expansion and chart forgetting. The constants here are uniform near zero by the bounded pullback recursions and the endpoint normalization in [the chart proof](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior.md). Summing this minimum gives \(o(1)\). Equivalently the normalized chord functions on the state ball tend in \(C^1\) to the same affine first-coordinate function, so their values on two extreme images of a common word have chord lengths in ratio \(1+o(1)\) by the narrow cone for ordered differences. Thus the smaller width remains at most \(0.7\) times the larger. The difference on identical tails has endpoint change at least \(0.3\) times the larger width. This supplies the lower bound for (DL4) at every comparison inside the run, so the forbidden continuation argument and the combinatorial count hold unchanged. This proves Theorem O for all prescribed charts.

**Consequences and boundary.** For \(S<1\) the original scalar is thus a measure-theoretic coding of the full stationary deletion system. In the subcritical finite-precision result [FC §7](fixed-chart.md) the maximal exact atom factor is one in this whole range. The strict pressure inequality in (O2) is used for summability of contaminating support from larger scales. Section 13 removes that pressure restriction by comparing endpoint masses.


## 13. Synchronizing two copies through the masses at endpoint addresses

We replace the support-gap step (O3) by one-sided endpoint charges in the measured scenery. The estimates of the sign-change penalty and the synchronization argument use only the weak cosine window. For the full result the infinite scenery and recognition of its endpoints are supplied by the [tangent comparison](review-tangents.md) and [the endpoint test](review-one-reading.md).

### 13.1. The action of a finite change of sign pattern

For an infinite past \(p\) let \(Q(p,s)=\nu_p[s]\) be the conditional next-sign probability and \(c(p,s)=W_s(p)\) the relative width, \(s=\pm1\). Use the order of signs added to \(p\), so \(p_{i+1}=z_i p_i\), \(p_0=p\). At the two constant fixed histories the two corresponding values are the same by symmetry. Put
\[
 \alpha_c=\frac{\log Q(+^\infty,+)}{\log c(+^\infty,+)},\qquad
 g(p,s)=\log Q(p,s)-\alpha_c\log c(p,s).
\]
Then \(\alpha_c=1+O(\epsilon^2)\), and \(g\) vanishes at both constant fixed histories. It is Hölder by the sign and chart recursions. For a tail \(z\) eventually constant define
\[
  J(p,z)=\exp\!\left(\sum_{i\ge0}g(p_i,z_i)\right)
          =\lim_{n\to\infty}\frac{\nu_p[Z_n]}{W_{Z_n}(p)^{\alpha_c}}.
 \tag{O8}
\]
The limit exists and is positive by exponential forgetting after the last change of sign.

Take a two-sided path \(\mathbf z\) constant near both ends, with a finite number \(K\) of adjacent changes. Define
\[
     D_j(\mathbf z)=\#\{i\in\mathbb Z:z_i\ne z_{i+j}\},\quad
     \mathcal J(\mathbf z)=\sum_{i\in\mathbb Z}g(p_i,z_i)
\]
using its actual preceding infinite histories. Thus \(D_1=K\) and \(D_j\le jK\). We claim uniformly over all such paths
\[
 \mathcal J(\mathbf z)
      = -2\epsilon^2 \sum_{j\ge1}c_j D_j(\mathbf z)
                                   +O(\epsilon^4 K),\qquad
       c_j=(1+2\alpha_c)r^j-\tfrac12\alpha_c r^{3j}>0 .
 \tag{O9}
\]
Uniformity in the time between changes is important.

To justify the change of orientation, on every periodic sign orbit the period sum of \(g\) equals that of \(\psi-\alpha_c\phi\) evaluated in the ordinary forward order of the path. Indeed the product of the \(Q\) values is the conditional word probability, comparable to the unconditional one. The width product is comparable to the ordinary geometric Birkhoff product. Take arbitrarily many periods and divide the bounded log errors by the number of periods. In the cosine family the normalized probabilities and geometric potential have even periodic sums in strength by sign conjugation of the linear letters and the minor formula of [bridges §6](bridges.md). Their constant-sequence values give zero for \(\psi-\alpha_c\phi\). In [the expansion (13)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/dimensions.md) average the two strength signs and subtract the constant-sequence value. This gives the order-\(\epsilon^2\) pair sum with coefficients \(c_j\) and a remainder of Hölder norm \(O(\epsilon^4)\) vanishing at both constant sequences. On a periodic path with \(K'\) changes per period, the sum of that remainder is \(O(\epsilon^4 K')\): group the positions by distance to the next change and sum the geometric variations.

If the two ends of \(\mathbf z\) agree, close the finite changing part into a period with longer and longer constant buffers. If the ends differ, use two consecutive copies of the changing part, the second with all signs reversed, again with long constant buffers. These give respectively \(K\) and \(2K\) changes in a period. The sums of \(g\) converge to \(\mathcal J\) and \(2\mathcal J\), respectively, by Hölder variation and sign symmetry. The lag counts converge termwise in the same way, dominated by \(2jK\). This proves (O9).

It follows that
\[
       \log J(p,z)\le C_\epsilon-c\epsilon^2 K(z)
 \tag{O10}
\]
for the number of changes within the one-sided eventually constant \(z\), uniformly in \(p\). Replace the preceding past by the constant sequence of the first future sign; this changes the sum by a uniformly bounded amount. Apply (O9) and retain \(j=1\).

When the two constant ends of \(\mathbf z\) are **opposite**, there is a stronger strict ranking. Let \(\mathcal J_1\) be the action of one switch. For every such path with more than one switch,
\[
                 \mathcal J(\mathbf z)
                 \le \mathcal J_1-c\epsilon^2(K-1).
 \tag{O11}
\]
Indeed in each residue class modulo \(j\) there is at least one switch along the progression of stride \(j\). Thus \(D_j\ge j\) for every \(j\), with equality at every lag for a single switch. For \(K>1\) the strict excess at \(j=1\) absorbs \(O(\epsilon^4(K+1))\), since \(K\ge3\). The restriction to opposite ends avoids any comparison with a short excursion returning to its original sign.


### 13.2. Measured charges and their accumulation

Use the notation of [TS2](review-tangents.md). For a stationary triple \((p,z,R)\), the \(j\)-th ancestor has initial history \(r_j=p^{(j)}\), scalar embedding
\[
       A_j(t)=\frac{R}{W_j}\big(t-T_{r_j}(u_j z)\big),
              \qquad W_j=W_{u_j}(r_j),\quad P_j=\nu_{r_j}[u_j],
\]
and gives the contribution \(P_j^{-1}(A_j\circ T_{r_j})_*\nu_{r_j}\). These contributions are nested. The whole scenery is their increasing limit \(\tau\). We call the points recognized by [the endpoint criterion (Q25)](review-one-reading.md) marks, and use its intrinsic orientation: plus for a terminal plus address, minus for a terminal minus address. Their charges are
\[
                     C_\tau(y)=\limsup_{t\downarrow0}
                                t^{-\alpha_c}\tau([y-t,y+t]).
\]
They are finite and strictly positive. More precisely at any eventually constant address \(x\) in ancestor \(j\),
\[
                 C_\tau(A_j T_{r_j}(x))
                    = C_*\,P_j^{-1}(R/W_j)^{-\alpha_c}J(r_j,x)
 \tag{O12}
\]
with the same constant \(0<C_*<\infty\) for both signs and all ancestors.

To see the constant, consider the bare chart with history \(q\) and conditional law \(\nu_q\) at its right endpoint. Pick \(0<d<1/4\) so that a right-end ball of radius below \(d\) never meets the opposite child. Divide its radius successively by the relative plus widths, stopping at the first normalized radius at least \(d\). If the depth is \(l\), the normalized mass-to-radius-power ratio is the ratio for the chart \(+^l q\) at that last radius multiplied by \(\nu_q[+^l]/W_{+^l}(q)^{\alpha_c}\). The multiplier tends to \(J(q,+^\infty)\). The limiting bare chart has history \(+^\infty\), with plus width \(c_\infty\). Its law is nonatomic by [January D1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md) and conditional comparability. Uniform convergence of its distribution functions along \(+^l q\) follows by weak convergence and continuity. Every radius in \((d,d/c_\infty)\) occurs as a limiting normalized radius by taking the original radius to be that multiple of \(W_{+^l}(q)\). Thus \(C_*\) is the supremum of the limiting bare ratio over \([d,d/c_\infty]\), positive and finite. Reflection gives the identical constant at the other end. At an eventual endpoint restrict to any cylinder after which the code is constant. Its multiplicative factor combines with the tail factor by (O8), and the remaining contributions are \(O_y(t^{\alpha_c+\delta_y})\) by Theorem E in the endpoint proof. This proves (O12).

**Local finiteness of the ancestors of large marks.** On every compact interval, all marks of charge at least \(d_0>0\) are already represented in one finite ancestor. Indeed for a mark first represented at a large ancestor \(j\) its address lies in the additional sibling there, since all eventual endpoint addresses within a given ancestor are distinct almost surely by (Q28). Stop on that address when the width in the scenery coordinates first drops to at most one. For large \(j\) this occurs inside the additional sibling, at width at least \(c_-\). Its entire mass is bounded by the mass of that sibling on the compact interval enlarged by one, at most \(C e^{-cj}\) by (TS3). Applying (O12) inside this cylinder, the remaining factor is uniformly bounded by (O10). Thus the charge is at most \(C' e^{-cj}\). Nesting proves the assertion. Within any fixed ancestor the addresses of all marks above the threshold have a bounded number of switches, by (O10)–(O12). The set of binary sequences with at most a fixed number of switches is compact and consists entirely of eventually constant tails.

### 13.3. Recognizing the repeated-plus landmarks

Fix a plus mark \(y\). Among minus marks approaching it, one has
\[
      \limsup_{\substack{x\to y\\ x\ {\rm minus\ mark}}}
                 \frac{C_\tau(x)}{C_\tau(y)}
                                    =e^{\mathcal J_1}.           \tag{O13}
\]
More strongly, if \(0<c_0\) is less than the strict gap coefficient in (O11), then **sufficiently near \(y\)** the minus marks whose charge ratio exceeds \(e^{\mathcal J_1-c_0\epsilon^2}\) are precisely the consecutive single-switch points
\[
                   A_j T_{r_j}(w +^n -^\infty)
                           \qquad\text{for all large }n,         \tag{O14}
\]
where \(w+^\infty\) represents \(y\) in any fixed ancestor \(j\) containing it.

Indeed these points approach \(y\), and the charge ratio tends to \(e^{\mathcal J_1}\) by (O8) and the convergence of the history before the change to \(+^\infty\). For the converse take any sequence of qualifying minus marks tending to \(y\). By local finiteness we can work in a single larger ancestor. Its representatives have bounded switch counts. All their subsequential limits must represent \(y\), and by compactness of bounded-switch paths and uniqueness among eventual addresses this forces convergence to the designated plus address. Thus after \(w\) (with the fixed additional ancestor prefix prepended if needed) their first change from the long plus run occurs at \(n\to\infty\). The ratio is unaffected by dropping the common initial words. The log ratio differs by \(o(1)\) from the action of the remaining finite defect with preceding infinite plus history, since the error in the sums from replacing the common past is \(O_\epsilon(\theta^n)\) for some \(\theta<1\) by Hölder variation. This bound is uniform over the entire remaining tail. The defect ends in minus. By (O11) any further changes after the first contradict the threshold for large \(n\). Thus the points are exactly (O14). They are ordered strictly by distance to \(y\), equal to successive nested positive widths. Passing to an earlier ancestor merely prepends a fixed word to this representation.


### 13.4. The single-reading theorem on the entire strict entropy side

**Theorem O+.** At every sufficiently weak fixed positive cosine parameter with
\[
                                    h<\chi
\]
the actual signed scalar forecast determines the sampled sign history almost surely. More generally the conclusion holds for **every prescribed finite or infinite starting chart**, with the full-measure input set allowed to depend on that chart. This includes both signs of the support pressure and its zero. In particular all disconnected-support strengths in the stated weak window are covered. Indeed the [threshold expansions](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/overlap-law.md) put the upper topological threshold strictly below the entropy threshold, with strict parameter ordering for sufficiently weak strengths.

**Proof.** In view of [Theorem TS](review-tangents.md) it suffices to prove the following uniqueness on the strict crossing section:
\[
 \begin{gathered}
      R<1<R/W_1,\qquad R'<1<R'/W'_1,\qquad
              \tau(p,z,R)\text{ proportional to }\tau(p',z',R')\\
         \Longrightarrow\quad R=R',\qquad z_0=z'_0 .
 \end{gathered}                                                  \tag{O15}
\]
Restrict both triples to the common full-measure conditions of (TS3), the endpoint test (Q25), endpoint uniqueness in all finite ancestors, and also a full-measure two-sided set invariant under all integer shifts on which each stationary history and scalar pair identifies the future. The latter set exists by [January D5 and D16](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md): first take the full-measure event where the posterior given that infinite history and its scalar is a point mass at the sampled future, then intersect all its two-sided shifts. Thus if two of these typical two-sided samples agree in their history and observation, their future sequences coincide. No independence of the two samples is required.

Choose any plus mark of the first triple. Proportionality preserves (Q25), orientation and all charge ratios. In some finite ancestor of each triple represent this mark by an eventually plus address. By (O13)–(O14) the consecutive minus landmarks near it agree as actual points in the common real coordinate, up to a fixed shift of their indices. The mark and three successive landmarks give exactly the four reflected readings used in §12.2. Consequently two finite restrictions in these ancestors have the same normalized chart and the same increasing affine embedding.

Write the two ancestor embeddings as \(A,A'\) and the ancestor states as \((p_a,z_a),(p'_b,z'_b)\), respectively \(a,b\) steps before the two present triples. Then \(A T_{p_a}(z_a)=A'T_{p'_b}(z'_b)=0\). Cancellation of the common final word, as in (O3), gives after a possible interchange
\[
         p'_b=\bar v p_a,\qquad
         A' T_{p'_b}(x)=A T_{p_a}(vx)\quad(x\in\Sigma)
\]
for some finite word \(v\). At \(x=z'_b\), the samples \((p_a,z_a)\) and \((p_a,vz'_b)\) therefore have the same history and scalar. The second sample is the backward shift by \(|v|\) of \((p'_b,z'_b)\). Both lie in the chosen invariant full-measure set, whence \(z_a=vz'_b\).

The second ancestor is exactly \(|v|\) restriction steps ahead of the first, including the width factor and the location of the center. Along this shared two-sided orbit the widths decrease strictly at each step. The first present triple crosses below unit width at step \(a\) counted from the first ancestor; the second crosses at step \(|v|+b\) in the same count. The strict inequalities make the crossing unique, even if either chosen ancestor was already at the crossing. Hence \(a=|v|+b\), and the present triples agree. This proves (O15). Theorem TS and the edit argument of §12.5 now prove O+.

For the empty chart the inverse realizes measured deletion directly from the scalar, after a countable intersection ensuring the inverse is valid on the entire forward orbit. With [FC §7](fixed-chart.md) the limiting optimal probability of reading the first \(k\) signs at mesh \(e^{-\chi N}\) tends to one for \(k/N\to a<1\) and zero for \(a>1\), without an exceptional strength. On the other strict side \(h>\chi\), (FC14) gives nonatomic conditional laws and (R24) gives the exact cost threshold for independent sign readings. At equality the infinite tangent summation in (TS3) loses its exponential slack. No claim of a universal single-forecast inverse at equality is made here.
