# Critical decoding at separated precisions

Use the critical sign law \(\nu\) of [the January theorem](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md). Put \(R_l=S_l U\), \(U=\psi-\phi\), with zero mean and asymptotic variance \(v^2>0\). The width cost is \(\chi>0\). All rates use natural logarithms. The first result applies also to the nonzero-third-moment family of that theorem.

## 1. A sharper exceptional-set bound for the actual forecast

Write \(T_{w,j}\) and \(T^\#_{w,j}\) for the sibling cross-density and its finite-word upper bound from [January §8](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md). Thus \(T_{w,j}\) is \(2^j\) times the sum of products of unnormalized masses from \(w+\) and \(w-\) in the same dyadic forecast cell of width \(2^{-j}\). Take \(L_j=j\log 2\).

**Theorem P1.** If the exact signed forecast fails to determine the sampled history almost surely, then some fixed finite \(w\) satisfies
\[
        \limsup_{j\to\infty}
        \frac{\log T_{w,j}}{\sqrt{L_j\log\log L_j}}
                            \ \ge\ v\sqrt{2/\chi}.
 \tag{P1}
\]
The same holds for \(T^\#\). Thus a strictly smaller limsup for the finite-word bound at every \(w\) suffices for an almost-sure inverse.

For each constant \(b>0\), the exceptional strengths **where**
\(v\sqrt{2/\chi}>b\) form a null set in Hausdorff measure with gauge
\[
     g_b(t)=t\exp\!\left(b\sqrt{\log(1/t)\,\log\log\log(1/t)}\right)
 \tag{P2}
\]
near zero. This improves the logarithmic scale of the January inverse-exception estimate locally along the curve. It is still a dimension-one gauge.

**Fluctuations.** We show directly that for every \(\eta>0\),
\[
        R_n\ge (1-\eta)v\sqrt{2n\log\log n}
                    \quad\text{infinitely often, almost surely}.
 \tag{P3}
\]
Consequently these excursions survive restriction to any fixed positive event. A central limit theorem conditioned on that event alone would not justify this growing threshold.

For small real \(u\), the transfer operator of \(\psi+uU\) gives
\[
 \log\mathbb E e^{uR_l}
      = l\Lambda(u)+O(1),\qquad
 \Lambda(u)=v^2u^2/2+O(u^3),
\]
where the error in the first formula is bounded through its first two derivatives by analytic spectral splitting as for [T4](transfer.md). Tilt by \(e^{uR_l}\) normalized to mean one, with \(u=(1-\eta/4)v^{-1}\sqrt{2\log\log l/l}\), \(0<\eta<1\). Under this tilt the mean is
\((1-\eta/4)v\sqrt{2l\log\log l}+O(\log\log l)\), and variance is \(O(l)\). Restrict to a fixed large multiple of \(\sqrt l\) about that mean and undo the tilt to get
\[
   \Pr\{R_l\ge(1-\eta/2)v\sqrt{2l\log\log l}\}
          \ge \exp\{ -((1-\eta/4)^2+o(1))\log\log l\}.
\]

Take \(n_i=i^i\) and disjoint blocks \([n_{i-1}+i,n_i)\). Their lengths \(l_i\sim n_i\) have \(\log\log l_i\sim\log i\). Padding each block with a fixed infinite tail costs \(O(1)\) in its sum by Hölder variation. The events that the padded sum exceeds the displayed threshold with \(1-\eta/2\) replaced by \(1-3\eta/4\) have divergent probability sum. They occur infinitely often by the relative mixing estimate of [review-decoding §1](review-decoding.md). Conditioning on any previous finite list of block failures changes the next success probability by a relative \(O(\theta^i)\), \(0<\theta<1\), and the product of the corresponding failure bounds tends to zero. The preceding sum \(R_{n_{i-1}}\) is \(O(\sqrt{n_{i-1}\log i})\) almost surely eventually by exponential martingale tails from [January §4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md). This and the \(i\)-step gap are negligible on the new scale. This proves (P3).

**Proof of P1.** Failure of point-mass disintegration gives a word \(w\), a constant \(c>0\) and an event \(E\subset [w+]\) of positive measure where the exact posterior of \(w-\) exceeds \(2c\). The grid posteriors of \(w-\) exceed \(c\) eventually almost surely on \(E\) by martingale convergence. Let \(\mu\) be the forecast law and \(Q_j(Y)\) the sampled dyadic cell. The counting lower bound of [January §3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md) holds almost surely eventually for all \(n\le C j\) with \(W_{Z_n}\ge e^{-L_j}\):
\[
                 \log\frac{\mu(Q_j(Y))}{e^{-L_j}}
                               \ge R_n-O(\log j).
\]
The exceptional probabilities in the one-word counting bound are summable even after the union over \(n\).

Fix \(0<\delta<1\), and use \(j(n)=\lceil (1+\delta)\chi n/\log 2\rceil\). The width condition holds eventually almost surely. For any \(b'<v\sqrt{2/\chi}\) choose \(\delta,\eta\) sufficiently small. By (P3), on almost all of \(E\) there are infinitely many \(j=j(n_i)\) at which the sampled \(w-\) mass divided by \(e^{-L_j}\) exceeds \(\exp(b'\sqrt{L_j\log\log L_j})\). The masses of these events inside \(E\) must have divergent sum, so are at least \(i^{-2}\) for infinitely many \(i\). Integrating the sampled sibling mass ratio over \([w+]\) proves (P1) by letting \(b'\) increase to the stated bound.

For (P2) work on a compact parameter interval of the small positive curve and fix \(w\). For rational \(b'>b\) cover all cells of the mesh \(2^{-j}\) in the strength variable where \(T^\#_{w,j}\) somewhere exceeds \(\exp(b'\sqrt{L_j\log\log L_j})\). By [January (C14)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md) the total gauge cost is at most
\[
            C_w j \exp\{-(b'-b)\sqrt{L_j\log\log L_j}\},
\]
summable in \(j\). Countable exhaustion over intervals, words and rational \(b'\) proves the assertion.

## 2. A metric saturation criterion for an exact inverse

For the stationary law let \(Y=Q(z)\) be the original next-plus probability. Distinguish the innovation \(I(z)={\bf1}_{z_0=+}-Q(\sigma z)\) from the log-ratio potential \(U\). Put
\[
       A_t(z)=Q(z)-t\sum_{j\ge0}t^j I(\sigma^j z),\qquad
       \rho_t=\operatorname{law}(A_t).
\]
These marginal laws at small \(t\) require no matching across parameters. The discounted innovation divided by \(1-t\) has the sign of the newest symbol for sufficiently small \(t\). Subtracting it from the indicator of that symbol gives \(A_t(\sigma z)\), of the required law by stationarity. This is [the identity in marginals §3](marginals.md).

**Theorem P2.** At every critical cosine strength, the unobserved part of innovation variance is exactly the deficit
\[
 \boxed{\displaystyle
     \mathbb E\operatorname{Var}(I\mid Q)
       =\int y(1-y)\,d\rho_0(y)
         -\liminf_{t\downarrow0}\frac{W_2^2(\rho_0,\rho_t)}{t^2}.}
 \tag{P4}
\]
Here \(W_2\) is the quadratic Wasserstein distance. The liminf equals the logarithmic Cesàro limit as well. Thus almost-sure inversion of the original signed forecast is equivalent to saturation by this one metric speed. In that case the quotient has an ordinary limit. Only separate marginal distributions are involved, with the second term obtainable on the line by integrating squared differences of quantiles.

Indeed the innovation variance is \(\int y(1-y)\,d\rho_0(y)\) by conditioning on the older tail. Vanishing of the conditional variance in (P4) is necessary for inversion. Conversely, \(I=H(Q)\) almost surely recovers the newest symbol by its sign and the next forecast \(Q\circ\sigma={\bf1}_{H(Q)>0}-H(Q)\). Iterating on the common full-measure set of valid shifts gives the whole sampled sequence.

**Transport lemma.** For any bounded \(Y,D\) with \(Y\) of information dimension one on the line, let \(\rho\) be the law of \(Y\), \(m(Y)=\mathbb E[D\mid Y]\), and \(\rho_t\) the law of \(Y+tD+o_{L^2}(t)\). Then
\[
       \liminf_{t\downarrow0} t^{-1} W_2(\rho,\rho_t)=\|m\|_2.
\]
The quotients converge to that value in mean square for uniform \(u=-\log t\) on \([u_0,T]\) as \(T\to\infty\), for measurable families and \(u_0\) sufficiently large. This gives (P4) with \(D=-I\) by [the January full-dimension result](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md). For a bounded exact-dimensional law of dimension one, information dimension one follows by using the sampled cell mass bounded by the corresponding ball mass, Fatou and the ambient grid count.

**Proof.** Drop the \(o_{L^2}(t)\) term by the triangle inequality. The particular coupling gives \(W_2\le t\|D\|_2\). For a smooth \(f\) with bounded second derivative, first Taylor expand the integral difference under that coupling, then under an optimal coupling. Cauchy–Schwarz gives
\[
        |\mathbb E f'(Y)m(Y)|\le
          \|f'(Y)\|_2\liminf_{t\downarrow0} t^{-1} W_2(\rho,\rho_t).
\]
Smooth derivatives are dense in \(L^2(\rho)\), proving the lower bound, and both bounds coincide for deterministic \(D=m(Y)\).

It suffices to compare the laws of \(Y+tD\) and \(Y+tm(Y)\) to cost \(o(t)\) in logarithmic mean. Quantize \(D\) to a finite label taking bounded real values, with arbitrarily small uniform error. This changes both costs divided by \(t\) by at most that error each. Assume now \(D\) finite. Write \(J_l\) for the containing dyadic cell of \(Y\) at level \(l\). Since \(D\) has finite entropy, \(H(J_l\mid D)=l\log2+o(l)\). For fixed positive integers \(h,r\), at scales \(2^{-n-1}<t\le2^{-n}\), put \(J=J_{n-h}\). The expected relative entropy of the descendant \(J_{n+r}\) given \(J,D\) from uniform is
\[
        (h+r)\log2-H(J_{n+r}\mid D)+H(J_{n-h}\mid D).
\]
Its Cesàro average tends to zero by telescoping. Thus the mean total variation from uniform has the same property by Pinsker's inequality.

Couple \(Y\) conditionally on \(J,D\) to a uniform point \(Y'\) of \(J\), maximizing agreement of descendant cells. The squared displacement is at most \(2^{-2(n+r)}\) on agreement and \(2^{-2(n-h)}\) otherwise. Consequently its mean square divided by \(t^2\), averaged over logarithmic scales, has limsup \(O(2^{-2r})\) for each fixed \(h\). Also replacing \(m(Y)\) by \(m_J=\mathbb E[D\mid J]\) has \(L^2\) error tending to zero by martingale convergence.

Given \(J\), the uniform \(Y'\) is independent of \(D\). The laws of \(Y'+tD\) and \(Y'+tm_J\) have equal distribution functions throughout the interior of \(J\) cut back by \(t\|D\|_\infty\) at both ends, since there the uniform distribution function is affine. Their monotone coupling therefore fixes all but \(O(2^{-h})\) mass, and moves every point at most \(2t\|D\|_\infty\) by comparison with the common unshifted quantile. Averaging over \(J\) gives squared cost \(O(t^2 2^{-h})\). Taking \(h,r\) arbitrarily large and removing quantization proves the lemma.

## 3. Long stretches with essentially no exact posterior loss

Use the stationary-chart sibling estimate [(B10)](bridges.md) on the small critical cosine curve. The chart \(q\) in the result below is **arbitrary**, including the empty chart. Let \(P_m\) denote the conditional probability of the sampled length-\(m\) word \(Z_m\) given the exact output \(T_q(z)\), under the actual sign law \(\nu\). Put \(H_m=-\log P_m\).

**Theorem P3.** For every fixed \(q\), at almost every input,
\[
      H_m=O\!\left(\sqrt{m\log\log m}\right).
 \tag{P5}
\]
There exist constants \(\gamma,c>0\) such that almost surely for infinitely many integers \(m\), simultaneously for all \(m\le k\le m(\log m)^\gamma\),
\[
                       1-P_k/P_m\le e^{-c\sqrt m}.
 \tag{P6}
\]
The null sets may depend on the initial chart. Thus even a putative diffuse conditional law must assign essentially its entire mass in the sampled \(m\)-cylinder to one much deeper subcylinder, infinitely often.

**A comparison at fixed multiples.** Take \(1<\alpha\), \(\alpha^2<b<\chi_2/\chi\). For a large integer \(m\), let \(r=\alpha m+O(1)\), \(l=\alpha^2m+O(1)\) be fixed rounded depths. Write \(M(i,j)=\max_{i\le h\le j}R_h\). With a deterministic \(C\), almost surely eventually,
\[
 \begin{split}
    H_r-H_m&\le \big(M(m,r)-M(r,l)\big)_++C\log m,\\
    1-P_r/P_m&\le m^C\exp\big(M(m,r)-M(r,l)\big).
 \end{split}                                                    \tag{P7}
\]
We prove this first from a grid of mesh \(t=e^{-\chi b m}\), when the starting \(m\) signs are also given. For almost every sample eventually the second width at \(m\) is below \(t\), and the projected width at \(l\) exceeds \(t\) by the two strict exponent margins.

Couple the sample to its stationary infinite history \(p\). For any \(h\in[m,r)\) consider codes \(x\) agreeing through \(h\) symbols and splitting at the next symbol, whose \(q\)-outputs lie in the sampled cell. By [D3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md) their \(T_p\)-outputs are within \(Ct\) of \(T_p(z)\). Let \(B_h\) be the \(\nu\)-mass of all such split codes passing just this latter distance test. Then
\[
                  \mathbb E[B_h/(t e^{R_h})]\le C' m .
\]
Indeed \(\nu[Z_h]\asymp W_h(p)e^{R_h}\). After restriction in chart \(p\), the width \(W_h(p)\) gives test radius \(Ct/W_h(p)\). Split \(W_h(p)\) into \(O(m)\) dyadic ranges. In each range use its upper endpoint for the mass factor and its lower endpoint for the test radius, then drop the range condition. Both the true tail given the shifted infinite history and the competing tail given the word are dominated by a fixed multiple of \(\nu\). The shifted history has law \(\lambda\). Now (B10) bounds each range by a constant after the normalization, as claimed.

Markov's inequality and summation over \(h,m\) give an eventual upper bound \(t m^C e^{M(m,r)}\) for the total mass lost between the sampled \(m\)- and \(r\)-prefixes in the cell. For the retained mass, the one-word counting bound of §1 over \(h\in[r,l]\) gives at least \(t m^{-C} e^{M(r,l)}\). Thus for the sampled coarse posterior \(P\) of \(Z_r\) given \(Z_m\) and the cell, the odds \((1-P)/P\) are at most \(m^C e^{M(m,r)-M(r,l)}\).

On refining any observation, let \(P'\) be the sampled posterior of the same discrete variable. Then
\[
                \mathbb E[P/P']\le1,\qquad
                \mathbb E[(1-P')/(1-P)]\le1
\]
with zero over zero set to zero. The first follows by summation over the refined posterior vector. For the second, each refined coordinate \(p'_i\) has conditional mean \(p_i\) given the coarse information. Thus \(\mathbb E[p'_i(1-p'_i)\mid\mathrm{coarse}]\le p_i(1-p_i)\), and division by \(1-p_i\) and summation prove the bound. Apply these inequalities to the refinement to exact information, so \(P'=P_r/P_m\). Borel–Cantelli gives (P7) with enlarged \(C\).

**Proof of the stretches.** Take \(m_i=\lfloor\alpha^i\rfloor\) and use (P7) at successive triples. Almost surely \(\max_{h\le n}|R_h|=O(\sqrt{n\log\log n})\) by the martingale maximal exponential inequality on geometric horizons and Borel–Cantelli. Indeed the reverse martingale representation of [January §4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md) gives this inequality by bounding each prefix by the total and a reversed partial sum. Summing the first inequality in (P7) geometrically and using monotonicity proves (P5).

Call block \([m_i,m_{i+1})\) good when its net increase in \(R\) exceeds \(2d\sqrt{m_i}\) and its maximum above its terminal value is below \(d\sqrt{m_i}\), with fixed \(d>0\). Require these inequalities with margins, for instance \(3d\) and \(d/2\), on the block sum with fixed padding. The Hölder distortion is bounded, so the padded tests suffice for all large \(i\). The functional central limit theorem gives these tests probability bounded below by a positive constant, since Brownian motion has positive probability of ending high within a small distance of its maximum. By the Gibbs lower comparison, conditional on any preceding symbols their probability is still at least a fixed \(p>0\).

Choose a small \(\kappa>0\). From a large \(i\) test for a run of \(\lceil\kappa\log i\rceil+1\) consecutive good blocks, then start the next test immediately after these blocks. The successive start indices are \(O(j\log j)\) at test number \(j\). Conditional success probabilities are at least \(p^{\lceil\kappa\log i\rceil+1}\), with divergent sum for \(\kappa|\log p|<1\). Hence runs succeed infinitely often by iterating conditional failure bounds.

At each pair of consecutive good blocks the second maximum exceeds the first by at least \(d\sqrt{m_i}\) for the pair starting at \(i\). Apply the second estimate of (P7) at every such pair in a successful run. The loss of the product of the ratios is at most the sum of the losses, bounded by \(e^{-c\sqrt{m_i}}\) for some \(c>0\). The depth ratio covered by the run grows at least as fast as a constant times \(i^{\kappa\log\alpha}\). This proves (P6) for every \(0<\gamma<\kappa\log\alpha\).

**A gauge for individual posteriors.** In the symbolic metric \(e^{-|z\wedge z'|}\), for almost every forecast the conditional law is carried by a set of zero Hausdorff measure for every gauge
\[
        h(t)=\exp\!\left(-A\frac{\sqrt{\log(1/t)}}
                                  {(\log\log(1/t))^\eta}\right),
        \qquad A>0,\quad 0<\eta<\gamma/2.
\]
Indeed for \(n=\lfloor m(\log m)^\gamma\rfloor\) at the ends of the stretches, (P5)–(P6) give \(H_n=o(\sqrt n/(\log n)^\eta)\). Disintegrate this almost-sure statement. In each such conditional law almost every point belongs to arbitrarily small cylinders of mass exceeding any prescribed multiple of their gauge. Using the first qualifying cylinder beyond a given depth gives a disjoint cover of the good points of total gauge cost at most the reciprocal of that multiple. This refers to a full conditional measure set and need not describe the topological fiber.

Neither the stretches nor the small gauge by themselves prove that the posterior is a point mass. The comparison is made after giving the starting prefix. The possible information loss in that prefix remains present in \(H_m\).

## 4. Any competing history must disagree at positive density

Write \(\operatorname{Ham}_n(z,z')\) for the number of disagreements in the first \(n\) positions. The next result uses the [projective chart comparison, January §8](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior.md), independently of the Fourier and critical fluctuation estimates.

**Theorem P4.** Throughout the small positive cosine window, for every finite or infinite initial chart \(q\) and every full-support Hölder Gibbs input, there are \(\delta,c,C>0\), uniform in \(q\), such that
\[
 \Pr\left\{\exists z':\ T_q(z')=T_q(z),\
               |z\wedge z'|\le n/2,\quad
               \operatorname{Ham}_n(z,z')\le\delta n\right\}
                          \le C e^{-cn}.
 \tag{P8}
\]
Thus almost surely **every** distinct competitor of any kind, even a nongeneric one, disagrees on a set of lower density at least \(\delta\).

**Uniform oscillation of a difference.** For two normalized charts \(P=T_p\), \(Q=T_{p'}\) and arbitrary constants \(a,b,d\), put \(H=a+bP-dQ\), \(M=\|H\|_\infty\). There are \(C_0<\infty\) and \(0<\omega<1\) independent of charts and constants such that
\[
       |H(x)-H(y)|\le C_0 M\omega^{|x\wedge y|},\qquad
       \max(|b|,|d|)\|P-Q\|_\infty\le4M .
 \tag{P9}
\]
Indeed the common endpoint values \(0,1\) give \(|a|\le M\), \(|b-d|\le2M\), proving the second inequality. Each individual chart is a uniformly Lipschitz function of the compact state, whose cylinders shrink exponentially. The same is true of the normalized differences \((P-Q)/\|P-Q\|_\infty\) for distinct charts. To check this explicitly, use the fractional formulas in the [proof of (13)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior.md). Their coefficients \(u_p,\beta_p,d_p\) satisfy
\[
   \|\Delta u\|+\|\Delta\beta\|+|\Delta d|
       \le C(|\Delta R|+|\Delta d|)\le C'\|P-Q\|_\infty,
\]
where \(R\) in this display is the four-tail cross-ratio. The first inequality follows from the pullback estimate and the lower bound for the differential of the cross-ratio along the pullback difference. The denominators of the chart formulas and the endpoint normalizing difference are uniformly bounded away from zero. Subtraction, also for the first derivatives on the state ball, gives the asserted Lipschitz bound. Apply it to \(H=a+(b-d)P+d(P-Q)\) to conclude (P9).

**A common run costs exponential probability.** Fix two prefixes \(u,v\) of equal positive length whose last digits differ. Consider tails agreeing in their next \(g\) signs but thereafter unrestricted, and ask for equality of their two original \(q\)-outputs. Suppose the first \(j\) of the \(g\) signs have been fixed to a word \(w\). The function
\[
                       H(x)=T_q(uwx)-T_q(vwx)
\]
has the form above, with positive coefficients \(b,d\) the two current widths. Its two normalized charts first differ as reversed histories just after the \(j\) common signs. Thus [January (12)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior.md) and Lipschitz continuity of the cross-ratio in its readings give
\[
                  M\ge c_0\max(b,d)\theta^j
                   \qquad (c_0>0,\ 0<\theta<1).
\]
By (P9) some cylinder of a **fixed** depth \(J\) has \(|H|\ge M/2\) throughout, by following a maximizer. If the actual two residual tails agree for \(g-j\) digits, replacing the second by the first costs at most \(d\,\omega_1^{g-j}\) in output, with \(\omega_1<1\) an upper child-width ratio. Choose a small fixed \(\kappa>0\) such that \(\omega_1^{1-\kappa}<\theta^\kappa\). For \(g\) large and \(j\le\kappa g\) this error is below \(M/2\). Hence at each \(j=0,J,2J,\ldots\) up to \(\kappa g\), with \(j+J\le g\), at least one length-\(J\) word is forbidden to the sampled tail, no matter what happens after the run.

Every prescribed length-\(J\) word has conditional probability bounded below given any preceding word by the Gibbs bound. The forbidden word may depend on the preceding symbols, which are known to the test. The conditional probability of surviving one full common run is at most \(e^{-c_1g+C_1}\), including bounded \(g\) after increasing \(C_1\).

**Proof of P4.** Prescribe a nonempty disagreement set in the first \(n\) positions, with \(s\) members and first discrepancy by position \(\lfloor n/2\rfloor+1\). Since the alphabet is binary, the competing prefix at any step is determined by the sampled prefix and this set. After each prescribed disagreement, run the preceding tests until the next discrepancy or the end of the \(n\) symbols. The total number of agreement positions tested in these runs before thinning to the fixed-depth tests is at least \(n/2-s\). Multiplication of conditional bounds gives
\[
                         \exp\{-c_1(n/2-s)+C_1 s\}.
\]
These constraints only involve already tested digits and the fixed proposed pattern. No distribution on competing tails was used. The number of patterns with \(s\le\delta n\) is at most \(\exp(n h_2(\delta))\), with \(h_2\) the binary entropy in nats. Choose \(\delta>0\) so small that \(h_2(\delta)+(c_1+C_1)\delta<c_1/2\). This proves (P8). Borel–Cantelli gives the simultaneous assertion for all competitors of the sampled input.

## 5. Exact decoding with a sparse sample of individual symbols

**Theorem P5.** For each fixed sufficiently small critical cosine strength and any prescribed initial chart, the exact forecast augmented with individual past signs on a deterministic set \(J\subset\mathbb N_0\) recovers the sampled history almost surely, with
\[
           \#(J\cap[0,n))=O\!\left(\frac{\sqrt n}{(\log n)^\eta}\right)
                 \quad\text{for any fixed }0<\eta<\gamma/2
 \tag{P10}
\]
using \(\gamma\) from P3. In fact almost every independent sample design including position \(i\) with probability
\[
        p_i=\min\{1,(i+2)^{-1/2}(\log(i+2))^{-\eta}\}
\]
works. The design is independent of the realized signs and the forecast. The full-probability statement is for each fixed experiment, so one may also cover any prescribed countable family with a common admissible exponent.

**Proof.** The count bound follows from the mean bound, an exponential Bernoulli tail estimate on dyadic horizons and monotonicity. Define \(b_n=\sqrt n/(\log n)^\eta\) for large \(n\). For an exact forecast \(y\) form the list of length-\(n\) words whose conditional mass given \(y\) is at least \(e^{-\delta b_n/4}\). Its size is at most \(e^{\delta b_n/4}\). By (P5)–(P6), almost surely the true prefix belongs to these lists infinitely often. Almost every conditional law is supported on the actual fiber, so every listed word extends to a genuine competitor or to the true sequence.

Fix such a typical input with the simultaneous conclusion of P4. For each large \(n\), every listed word disagreeing in the first \(\lfloor n/2\rfloor\) signs has at least \(\delta n\) disagreements. Its probability of matching the sampled signs through depth \(n\) is at most
\[
                 (1-p_{n-1})^{\delta n}\le e^{-\delta b_n/2}.
\]
After summing over the list the upper probabilities remain summable in \(n\). Almost surely in the design, eventually all surviving words match the true first \(\lfloor n/2\rfloor\) symbols, and infinitely many lists are nonempty. Choose the first survivor lexicographically at each nonempty depth. Its coordinates stabilize to the true history. These operations are measurable with Borel versions of the posteriors and arbitrary defaults on failure. Fubini gives the claimed almost-every-design conclusion.

In this construction only ordinary signs are revealed, with no encoding across signs and no feedback from the decoder. The vanishing sampling density is a sufficient augmentation, not a proof of necessity. The exact signed scalar alone remains unresolved at an arbitrary exceptional strength.

**An unknown chart.** In fact a single design and decoder work when the starting chart is unknown among any prescribed countable family at the fixed strength, including all finite charts. They recover the sampled history and the chart. No probability law on the choice of chart is necessary.

First (P8) holds with the competitor tested by \(T_{q'}(z')=T_q(z)\), uniformly over every prescribed pair \(q,q'\). After a discrepancy the two restrictions still have distinct newest reversed digits, which is the only initial separation used in the common-run bound. For each fixed \(q\), test the first \(\lfloor e^{\delta b_n/16}\rfloor\) charts of the enumeration at depth \(n\). By (P8) and summability, almost surely the disagreement lower bound holds simultaneously for these competitors eventually. Use the union of their posterior lists at threshold \(e^{-\delta b_n/8}\), discarding any word that does not extend to the exact observed output in its proposed chart. This last test is Borel because each cylinder image is compact. It avoids any reliance on versions of conditional laws at exceptional outputs in other charts. The combined list size is at most \(e^{3\delta b_n/16}\). The true chart enters the enumeration eventually and its true word survives infinitely often. The same design argument therefore recovers the history.

Finally \(T_q(z)\ne T_{q'}(z)\) almost surely for any two distinct chart histories. If their initial common reversed prefix has length \(d_0\), the proof of the common-run bound applies to the initial unbroken agreement of the two copies of \(z\), with \(\theta^{j+d_0}\) replacing \(\theta^j\). For all sufficiently large run lengths the same forbidden continuation tests apply, so equality has probability zero. Countability gives uniqueness on a single full-measure set. Evaluating the proposed charts on the recovered history now identifies the correct one.
