# A single exact fiber identifies the law of deletion

The input to the inverse is one set. Use the sufficiently weak cosine window and a finite or infinite initial chart \(q\). Write \(\Sigma=\{-,+\}^{\mathbb N}\), \(K_q=T_q(\Sigma)\), \(P(S\phi)=0\), and \(S>1\). The fiber
\[
                    E_y=\{z\in\Sigma:T_q(z)=y\}
\]
is supplied only as a subset of the usual binary address space. Equivalently it can be supplied as a closed subset of the **binary rank interval** with its ordinary coordinate. No posterior probability, sampling weights, thickness, entropy, forecast level, initial chart, strength or heat multiplier are given.

**Theorem F.** For each initial chart, at length-almost every \(y\in K_q\), the one fiber identifies \(S\), the geometric equilibrium law \(\mu_S\), the unknown strength \(\epsilon>0\) and multiplier \(r\), and therefore the entire actual stationary sign law and its forecast dynamics. It also identifies the chart and level. The parameter conclusion holds throughout the positive-pressure window, even if the projected actual sign law is singular. At \(h_\nu>\chi_\nu\) it holds for almost every actual sampled level by [FC9](fixed-chart.md). The input coordinate supplies the binary subdivisions but does not specify any probabilities on them. Reversing that coordinate allows the corresponding sign reversal.

One can use only the finite sets of realized words at depths tending to infinity. We give an explicit estimator for \(S\) and the two model parameters with power error bounds for almost every level. The law seen directly by the estimator is the equilibrium law of \(S\phi\), which in general differs from the stationary sign law of the experiment.

## 1. Reading a pressure root from occupied prefixes

For a fiber \(E\), let \(\mathcal W_n(E)\) be the words of length \(n\) whose cylinders meet \(E\). The two possible binary expansions of a dyadic endpoint cause no difficulty: countably many eventually constant sequences produce only countably many exceptional levels in any fixed chart. All the quantities below are computed from \(\mathcal W_n\) and the binary order.

Set \(l=\lfloor(\log_2 n)/2\rfloor\). Group the realized words according to their cyclic frequencies of blocks of length \(l+1\), closing each word into a cycle. Call one set of frequencies \(p\), and denote the number of realized words of this type by \(N_n(p)\). From \(p\) form its order-\(l\) Markov law \(\eta_p\) with stationary \(l\)-block distribution given by the marginal of \(p\) and transition probabilities given by its conditional frequencies. Choices at unused vertices do not affect this stationary law. Write
\[
     H_p=H_{\eta_p}(z_l\mid z_0,\ldots,z_{l-1}),\qquad
     R_n(E)=\max_{p:N_n(p)>0,\ H_p>0}
                      \frac{\log N_n(p)}{n H_p}.
\]
Here \(H_p\) is directly computed from the finite frequencies. The maximum will range over all realized types for large \(n\). For almost every level,
\[
       R_n(E_y)=1-\frac1S+O_y(n^{-1/3}),\qquad
       \eta_{p_n}\ \Longrightarrow\ \mu_S
 \tag{F1}
\]
for any maximizing sequence \(p_n\).

**Upper estimate.** Use the representative \(\phi_0=\varphi_2-2\varphi_1\) from [the reversible minor formula](bridges.md), with variation \(O(0.52^j)\) after \(j\) common symbols. Its word sums and those of \(\phi\) differ by a bounded amount uniformly, hence all periodic and invariant averages coincide. Set \(\chi_p=-\int\phi_0\,d\eta_p\), used only in the proof. For each word \(w\) of type \(p\),
\[
      \log W_w(q)=-n\chi_p+O(1+n\,0.52^l).
 \tag{F2}
\]
Indeed the cyclic word law and the Markov extension have identical \((l+1)\)-block frequencies, and the width admits the Gibbs comparison. All \(\chi_p\) are bounded below by a positive constant.

There are at most \(2^l e^{nH_p}\) words of a given type before restricting to the fiber. Each closed path realizing that type has transition weight \(e^{-nH_p}\) in its own order-\(l\) chain. Their total weight is at most the trace of the \(n\)-th power of the stochastic matrix, hence at most \(2^l\). The number of types is at most
\[
                    L_n=(n+1)^{2^{l+1}}.
\]
Since the set of levels meeting a word has length at most its width, integrating the count \(N_n(p)\) and using (F2) gives
\[
      \int N_n(p)\,dy\le
              2^l\exp\{n(H_p-\chi_p)+O(1+n\,0.52^l)\}.
\]
Use Markov's inequality with factor \(n^2L_n\), sum over all types and apply Borel–Cantelli. Thus for almost every level, eventually for **every** realized type,
\[
       0\le n^{-1}\log N_n(p)
              \le H_p-\chi_p+O(n^{-1/3}),\qquad H_p\le S\chi_p .
 \tag{F3}
\]
The last inequality is the pressure variational bound since \(h_{\eta_p}=H_p\). In particular \(H_p\) is bounded away from zero for realized types. The upper bound in (F1) follows.

**Lower estimate.** Only here use the auxiliary law \(\mu_S\) with its projected density \(f_q\) and exact posterior \(\mu_{q,y}\) from [FC8](fixed-chart.md). By that result and its proof, for length-almost every fixed \(y\) and for posterior-almost every \(z\in E_y\), eventually
\[
             \mu_{q,y}[Z_n]\le C_y n^2 W_{Z_n}(q)^{S-1}.
\]
In fact one takes the residual density bound \(n^2\) there, with \(0<f_q(y)<\infty\). At each large \(n\) at least half the conditional mass obeys the bound, by dominated convergence. Some type carries at least \(1/(2L_n)\) of good mass. By (F2), for that type
\[
         n^{-1}\log N_n(p)\ge(S-1)\chi_p-O_y(n^{-1/3}).
\]
Dividing by \(H_p\le S\chi_p\) gives the matching lower bound. For any maximizer in (F1) we now have
\[
             0\le S\chi_{p_n}-H_{p_n}\le C_y n^{-1/3}.
 \tag{F4}
\]
Compactness, upper semicontinuity of entropy and uniqueness of the Hölder equilibrium give the claimed weak convergence. This argument needs no choice of a typical point in the supplied set by the observer.

## 2. Recovering the two parameters

For a periodic word \(w\) of period \(p\), put \(L_w=p^{-1}S_p\phi(w^\infty)\). Gibbs bounds give
\[
                 L_w=\frac1S\lim_{j\to\infty}
                           \frac{\log\mu_S[w^j]}{jp}.
\]
The two words \(+\) and \(+-\) suffice. Use the local coordinates \(r\) and \(e=\epsilon^2\). These periodic rates are analytic in \(r,e\) near \(1/2,0\). Indeed the minor recursion is analytic at the periodic fixed points by contraction, and changing the sign of \(\epsilon\) conjugates every cosine letter by spatial translation by \(\pi\), preserving the minor products. By [the contraction expansion (13)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/dimensions.md),
\[
    L_w=\log r+
      e\left(-1+\sum_{k\ge1}(r^{3k}/2-2r^k)
                 \frac1p\sum_{i=0}^{p-1}w_iw_{i+k}\right)+O(e^2)
\]
with indices taken modulo \(p\). At \(r=1/2,e=0\) the two rows of the derivative are
\[
                        (2,-41/14),\qquad (2,-7/18).
\]
These are independent. The analytic inverse function theorem therefore identifies \(r,e\) uniquely on a whole sufficiently weak window. This recovers the symbol probabilities and the unique stationary law through the original normalized update formulas. In particular the entropy and all finite-word statistics of the deletion process become outputs of the inverse.

**Finite-depth version.** The estimates \(\widehat S_n=(1-R_n)^{-1}\) and \(\eta_n=\eta_{p_n}\) give quantitative periodic readings as follows. For tests \(F\) of Lipschitz norm at most one in the \(0.52^{|z\wedge z'|}\) metric, the pressure near \(S\phi_0\) has a uniform quadratic Taylor remainder on this norm ball, by analytic perturbation of the transfer eigenvalue. Applying the pressure variational principle with both signs of \(sF\) gives from (F4)
\[
         \left|\int F\,d(\eta_n-\mu_S)\right|
                    \le C_y n^{-1/3}/s+Cs.
\]
Choose \(s=n^{-1/6}\). Hence a cylinder of length \(m\) has probability error \(O_y(2^m n^{-1/6})\). The actual equilibrium cylinder mass is at least \(c\,0.45^m\) throughout a sufficiently weak window by the width comparison and \(S\to1\).

Use \(j=\lfloor(\log_2 n)/(36p)\rfloor\) in
\[
        \widehat L_{w,n}=\frac1{p\widehat S_n}
                         \log\frac{\eta_n[w^{j+1}]}{\eta_n[w^j]} .
\]
The two probability estimates have relative error \(O_y(n^{-1/10})\) eventually. For the true probabilities the ratio has logarithm \(pSL_w+O_w(0.52^{pj})\). Indeed under the normalized potential \(\Psi\) of \(\mu_S\) the ratio averages \(\exp S_p\Psi(wx)\) on \(x\in[w^j]\) with the restricted equilibrium law. Its log oscillation is \(O_w(0.52^{pj})\), and the transfer normalizing coboundary cancels on the periodic orbit. Thus the displayed rates, and by local inversion \(r,e\), have error \(O_y(n^{-1/50})\). The exponent is conservative. Constants can depend on the fixed experiment and the level. The stated rates are for exact prefix occupancy and do not control errors in detecting occupied cells.

**Identifying the chart.** Since \(S>1\), (F1) gives exponentially many occupied words in a typical fiber. Choose two distinct members beginning with the same symbol. If a second chart were also constant there, [January (D4)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md) would force the states to agree, and then (D3) would force the histories to agree. Thus the chart is unique and its common normalized reading on the set identifies \(y\). This works for both finite and infinite initial charts. Concretely one can minimize the absolute difference of the two chart readings over the compact chart family. It vanishes at exactly one chart.

The genericity convention here is the usual one for identification from random data. The estimator agrees with the model for almost every sampled set in each experiment. In particular the distributions of the sets from distinct parameter pairs are mutually singular. The argument does not exclude a single exceptional fiber of a different model reproducing some prescribed data.

## 3. Check of the conditional pressure estimates

I find no gap in [Q2, Q6, Q9 and Q10](review-arcsine.md) relative to the transfer gap and the signed annulus estimate [FC10](fixed-chart.md). Here are the points where the order of operations matters.

* In Q2 the original sign law is stationary and reversible. The clipped depth \(J\) can be chosen first using a spectral gap uniform on an initial disk, and later shrinking that disk keeps the gap bound valid. For \(j=\min(l,n)\) in Q4, a residual Birkhoff factor on the tail is needed only if \(j=l\). Otherwise it is identically one. In comparing two length-\(l\) words with a shared suffix of length \(k\), the earlier summands of \(B_w\) have absolute bound \(2C\sum_{d>k}\theta_0^d\) in the difference, and the later summands agree. Thus the residual list indeed costs \(O((1+\log R)2^k)\). The factor \(H(wo)\) belongs outside that list. The signed annulus estimate applies before averaging for each fixed list element, even though the element used by an individual cylinder depends on that cylinder. The cost of summing the list is harmless after the choice of \(\kappa\), followed by the choice of the tilt radius. An estimate for the unweighted Fourier transform alone would not suffice here.
* In Q6 put \(\delta_p=b/p-2(1-1/p)\). The \(L^1\) gain \(r^b\) and \(L^\infty\) bound \(O(r^{-2})\) give an annular \(L^p\) gain \(r^{\delta_p}\) for \(1<p<1+b/2\). The difference of two densities at depths \(n'\ge n\) therefore has norm \(O(r^{\delta_p}+r^{-2}e^{-c_0 n})\), by summing finer annuli and using the smoothed transfer estimate at \(r\). Taking \(r\) dyadic of order \(e^{-c_0n/4}\) gives exponential convergence. Contour integration of successive differences on an interior circle followed by Minkowski really does give an almost-everywhere common analytic version on smaller disks. No exchange of conditional expectation with an unbounded pointwise transfer limit is needed.
* In Q9 the normalization \(\int h_t^{\rm eig}d\nu=1\) ensures that integrating the eigenprojection against \(\nu\) leaves precisely the dual eigenfunctional \(\ell_t\). The cylinder factor uses \(h_t^{\rm eig}(wx)\), not \(h_t^{\rm eig}(x)\), because the tail measure in that formula is \(\ell_t\). The sole geometric Jacobian is \(1/W_w\), independent of the tilt. The family \(H_{w,t}\) is uniformly Lipschitz in the tail by summing the variations after the word. The complex density formula follows first at real tilts and then by analytic uniqueness, without assuming the complex eigenfunctional is a probability.
* In Q10 a zero of order \(j\) of the denominator forces the numerator to vanish to at least that order by the real inequalities \(0\le F_w\le f_{q,t}\). Their analytic ratio thus has a removable singularity there. The residual analytic factor is bounded on a disk strictly larger than the real parameter interval, so Cauchy's estimate at the moving zero costs only a constant depending on \(j\) and that disk. The remaining derivatives of \(a_w\) cost at most \(O_j((1+n)^j a_w(t))\) for real \(t\). Taking the countable intersection over finite orders \(j\) in the summable-error arguments is sufficient; no uniform lower bound on the denominator at moving parameters is required.

The reconstruction in §§1–2 uses FC8 directly and is independent of the conditional complex extension checked here.

## 4. An inverse with no address labels and an unknown distance scale

There is a second observation model. Now one is given a single **unlabelled metric probability space**, the exact fiber with its posterior \(\pi_y=\nu_{q,y}\) for the actual stationary sign law. The metric is assumed comparable to
\[
                         d(x,x')\asymp e^{-a|x\wedge x'|},
 \tag{F5}
\]
where even \(a>0\) and the two comparison constants are unknown. No embedding in the binary tree, no time scale, chart, sign order, or shift is supplied. Assume \(h_\nu>\chi_\nu\). This part uses [Theorem Q](review-arcsine.md) and [FC9–FC14](fixed-chart.md).

**Theorem G.** At every such sufficiently weak parameter and for each chart, at length-almost every \(y\in K_q\), the metric probability space determines \(a,\epsilon,r\) and the actual stationary law of deletion, up to the global symbol convention. Bounded metric distortion is immaterial. The input consists solely of distances and posterior masses on the fiber. The recovered dynamics is the stationary full-shift model. Individual point names and the location of the fiber inside that model are not part of this conclusion.

Use the intrinsic readings, for every rational \(t\) sufficiently close to zero,
\[
   L(t)=\lim_{\delta\downarrow0}
          \frac{1}{\log(1/\delta)}
          \log\int \pi_y(B_d(x,\delta))^t\,d\pi_y(x).
\]
Put \(U=\psi-\phi\), \(P(t)=P_{\rm top}(\psi+tU)\). Then on a common full-measure set
\[
                         \boxed{L(t)=P(t)/a.}                   \tag{F6}
\]
The limits even hold for all real parameters in a neighborhood of zero by log convexity. Thus they also determine the entire real analytic pressure function divided by \(a\). In this observation model the entropy, the correlation dimension and the units in which they should be compared are all inferred.

### 4.1. Transferring residual densities along a tilted history

Write \(\mu_t\) for the Gibbs equilibrium of \(\psi+tU\), \(f_{q,t}\) for its projected density. By [Q6, Q9](review-arcsine.md), for small real \(t\) these densities and the projected densities of all continuations after any word are bounded in \(L^p\) uniformly for some \(p>1\). For the latter one can also use the direct, uniform upper and lower Gibbs comparison with \(\mu_t\). The density-point argument of [FC §3](fixed-chart.md) proves equivalence to length on each support. Indeed any projected null set misses a fixed proportion of each cylinder hull in Lebesgue measure, by Hölder's inequality for the normalized residual density. Write \(f_q=f_{q,0}\) and let \(T_q\) denote the normalized chart.

By [FC13](fixed-chart.md) and summation over finer dyadic scales, the smooth cutoff \(\Phi_s\) used there satisfies
\[
                        \|f_q-\Phi_s*f_q\|_1\le C s^b
 \tag{F7}
\]
for dyadic \(s\) and some \(b>0\), uniformly in \(q\). Use nonnegative Borel versions of the densities, jointly measurable in chart and output, for instance the almost-everywhere limits of these smoothed densities, with arbitrary nonnegative defaults. There is a useful comparison when two finite or infinite histories \(q,q'\) share \(n\) initial symbols. Uniformly for a common random tail \(x\) sampled with a law dominated by \(C\mu_t\),
\[
 \Pr\{|f_q(T_qx)-f_{q'}(T_{q'}x)|>e^{-c n}\}\le C'e^{-c n}
 \tag{F8}
\]
for some \(c>0\). To see it, chart forgetting gives \(\|T_q-T_{q'}\|_\infty\le C\theta^n\), \(0<\theta<1\). After smoothing, the two evaluations differ by \(O(s^{-2}\theta^n)\), by integrating the Lipschitz kernel on the common original input law. For each unsmoothed error, (F7) bounds the length of the set on which it exceeds \(s^{b/2}\) by \(Cs^{b/2}\). Under the tilted output law this costs \(O(s^{b(1-1/p)/2})\) by Hölder's inequality. Take dyadic \(s\asymp\theta^{n/4}\). This argument needs no pointwise continuity of the densities.

For \(z\sim\mu_t\), let \(q_n=\overline{Z_n}q\), \(z_n=\sigma^n z\), \(y_n=T_{q_n}(z_n)\), where the bar reverses the word. Couple to the two-sided stationary extension of \(\mu_t\) and write \(p_n\) for its infinite history at that shift. Given the past, \(z_n\) has law dominated by a fixed multiple of \(\mu_t\). The histories \(p_n,q_n\) share \(n\) initial signs. Thus (F8) and Borel–Cantelli apply along the entire orbit. The stationary quantities \(f_{p_n}(T_{p_n}z_n)\) are positive and finite almost surely by the equivalence of projected laws and Gibbs comparability. By ergodicity they exceed some fixed \(2c_1>0\) at positive limiting frequency. Consequently for every large \(n\) there is \(j\ge n\) with \(j-n=o(n)\) and \(f_{q_j}(y_j)\ge c_1\). This uses the next visit of a set with a positive limiting frequency, so no mixing rate for the visits is needed.

For such a visit, apply the exact affine restriction over the intervening word \(w=z_n|_{j-n}\). The density contribution of that word alone gives
\[
             f_{q_n}(y_n)\ge
                c_2\,\frac{\nu[w]}{W_w(q_n)}f_{q_j}(y_j)
                                 \ge c_3 e^{-C(j-n)}.
\]
This inequality follows from the lower Gibbs comparison of the conditional input after the word with \(\nu\). It holds simultaneously along the chosen orbit: \(q\) is fixed, its finite extensions and the intervening words are countable, and conditional on each prefix the output has a density. The upper tail of \(f_{q_n}(y_n)\) above \(e^{\eta n}\) is summably small for every \(\eta>0\) by the uniform \(L^p\) bounds on the tilted observations and Markov's inequality in length. Hence
\[
             \log f_{q_n}(y_n)=o(n)\qquad\mu_t\text{-almost surely}.
 \tag{F9}
\]

The residual density for the actual law conditioned on \(Z_n\) is comparable with \(f_{q_n}\). Thus the original cylinder posterior at this tilted sample satisfies
\[
             \log\pi_y[Z_n]=S_nU(z)+o(n)
              \qquad (y=T_qz,\ z\sim\mu_t).
 \tag{F10}
\]
The ordinary unweighted FC14 by itself is an almost-sure assertion under \(\nu\), and need not hold on a set typical for a different ergodic \(\mu_t\). The transfer in (F8)–(F9) supplies exactly this change of law.

### 4.2. Proof of the intrinsic pressure identity

Fix a small real \(t\) with \(0<1+t<p\). First use the cylinder sums
\[
                            Z_n(t,y)=\sum_{|w|=n}\pi_y[w]^{1+t}.
\]
For each \(w\) the unnormalized density of that cylinder is \(\nu[w]/W_w(q)\) times its residual density in rescaled coordinates. The uniform \(L^p\) bound, including the support-length bound for \(1+t<1\), gives
\[
        \int f_q(y)^{1+t} Z_n(t,y)\,dy
         \le C_t\sum_{|w|=n}\nu[w]^{1+t} W_w(q)^{-t}
         \le C'_t e^{nP(t)}.
\]
Markov and summation give the upper exponential rate \(P(t)\) for almost every \(y\).

For the lower bound, fix such a \(y\) where (F10) holds at almost every history under the tilted conditional probability \(\pi_{y,t}\). This is permissible by disintegration and equivalence of the projected law to length. Write \(u_t=P'(t)\). Then almost everywhere under \(\pi_{y,t}\),
\[
     n^{-1}\log\pi_y[Z_n]\to u_t,\qquad
     -n^{-1}\log\pi_{y,t}[Z_n]\to h_t-\chi_t
                            =P(t)-(1+t)u_t .
\]
The second assertion is the tilted cylinder argument in [Q8–Q10](review-arcsine.md), or follows by applying the ordinary sampled density tails directly to \(\mu_t\). At a fixed tolerance \(\eta>0\), at least half the tilted conditional mass meets both tests for large \(n\). Thus at least \(\tfrac12 e^{n(h_t-\chi_t-\eta)}\) words have original posterior mass at least \(e^{n(u_t-\eta)}\). This gives the lower exponential rate after \(\eta\downarrow0\).

For \(d\) as in (F5), balls of radius \(\delta\) lie between sampled cylinders at depths \(\log(1/\delta)/a+O(1)\). Integrating the powers in the corresponding order transfers both bounds and proves (F6). Use countably many rational \(t\) first. Convexity in \(t\) of the normalized log moments squeezes the remaining values by secant lines with rational endpoints. This also proves local uniform convergence on smaller real intervals.

### 4.3. The missing scale is determined by the third derivative

Set \(e=\epsilon^2\), and write
\[
       D=-L'(0),\qquad V=L''(0),\qquad T=L'''(0).
\]
Thus \(D=(h_\nu-\chi_\nu)/a\). In the cosine model the potentials can be taken from the analytic reversible minor recursions, even in \(\epsilon\) by sign conjugation. Up to a coboundary the order-\(e\) expansion of \(U=\psi-\phi\) is
\[
       U=-\log(2r)+ e\left(1+\sum_{j\ge1}c_j z_0z_j\right)+O(e^2),
               \qquad c_j=3r^j-r^{3j}/2>0
\]
by [the expansion (13)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/dimensions.md). Define
\[
       B(r)=\sum_{j\ge1} c_j^2,\qquad
       C(r)=6\sum_{i,j\ge1}c_i c_j c_{i+j}.
\]
Then
\[
     aD=\log(2r)+O(e),\qquad
     aV=e^2(B(r)+O(e)),\qquad aT=e^3(C(r)+O(e)).
 \tag{F11}
\]
For the last two identities, constant shifts contribute only to the first derivative. After factoring out \(e\) from the centered potential, the leading pressure derivatives are the asymptotic second and third cumulants of the pair series for independent fair signs. In the square only identical edges survive. In the cube three edges must give even degree at every vertex, hence form a triangle. In increasing vertex order their gaps are \(i,j\); each triangle has six edge orders. Dividing by the sample length and letting it grow gives precisely the displayed sums, by exponential summability. The expansions with analytic remainders follow from the analytic pressure map on Hölder potentials.

The two measured quantities
\[
                      F=T/V,\qquad G=D F^2/V
\]
eliminate \(a\). Their analytic extensions satisfy
\[
      F=e\, C(r)/B(r)+O(e^2),\qquad
      G=\log(2r)\,C(r)^2/B(r)^3+O(e).
\]
At \((r,e)=(1/2,0)\), \(F_r=0,\ F_e>0,\ G_r>0\). The inverse function theorem identifies \(r,e\) on a whole sufficiently weak window; \(V=P''(0)/a\) then identifies \(a\). In particular no temporal calibration or entropy is required to reconstruct the stationary law. The small-signal powers in (F11) also warn that the result concerns exact data.

## 5. Only one conditional distribution on a line

The unlabelled inverse survives a more intrinsic observation. Fix an unknown positive integer \(m\) and consider the stationary pair of actual scalar forecasts \(Y_0,Y_m\) separated by \(m\) steps. The observer receives **only the distribution of \(Y_m\) conditional on one value of \(Y_0\)**. The value itself, the gap and all intervening symbols can be withheld. The gap here is fixed within the conditional distribution.

**Theorem H.** Throughout the sufficiently weak \(h_\nu>\chi_\nu\) region, for almost every initial forecast, this one conditional distribution determines the two parameters and the whole stationary deletion law. The conclusion holds simultaneously for every positive integer \(m\). The distance on the supplied distribution may even be comparable to \(|x-x'|^a\) with unknown \(a>0\), which is recovered as well. A fixed nonempty prescribed continuation word instead of the random intervening word works too. Section 6 recovers more when the original probability coordinate is retained and the intervening signs are random.

### 5.1. Variable scales

Write \(\xi<0\) for the second log contraction, \(\chi_2=-\int\xi\,d\nu\). Use the pressure root \(s(t)\) near \(s(0)=0\) given by
\[
                 P_{\rm top}\big(\psi+tU+s(t)\xi\big)=0 .
 \tag{F12}
\]
The implicit derivative with respect to the last coefficient is \(-\chi_2\ne0\) at zero. Choose consistent cylinder scales \(b_w\asymp\exp S_{|w|}\xi\) decreasing by factors bounded inside \((0,1)\), for example the exponential of the supremum of the sum on the cylinder. At tolerance \(r_0\), stop words the first time \(b_w\le r_0\). Their lengths are comparable to \(\log(1/r_0)\). Write \(\mathcal C(r_0)\) for the resulting partition. We claim that for the exact empty-chart posterior \(\pi_y\),
\[
   \lim_{r_0\downarrow0}
    \frac{\log\sum_{w\in\mathcal C(r_0)}\pi_y[w]^{1+t}}
         {\log(1/r_0)}=s(t)
 \tag{F13}
\]
for almost every level, simultaneously near zero.

The argument of §4 applies to the tilt (F12). One may either use the vector tilt \((U,\xi)\) of [Q6](review-arcsine.md) or restrict its analytic argument to the analytic curve \((t,s(t))\). The projected \(L^p\) bounds and the transfer (F8)–(F10) remain in force. Denote the tilted equilibrium by \(\eta\), and set \(u_\eta=\int U\,d\eta,\ \chi_{2,\eta}=-\int\xi\,d\eta\). The integral bound for the upper estimate in §4.2 is now
\[
   C_t\sum_{w\in\mathcal C(r_0)}\nu[w]^{1+t} W_w^{-t}
         \le C'_t\sum_{w\in\mathcal C(r_0)}\eta[w] b_w^{-s(t)}
         \le C''_t r_0^{-s(t)} .
\]
Apply Markov and Borel–Cantelli on exponentially decreasing tolerances. Monotonicity of the partition moment under refinement extends the bound to all tolerances. For the lower estimate, on almost every tilted conditional sample the stopping depth divided by \(\log(1/r_0)\) tends to \(1/\chi_{2,\eta}\). Use (F10) and the tilted posterior information limit along those depths. The lower exponent is
\[
       \frac{h_\eta-\chi_\eta+(1+t)u_\eta}{\chi_{2,\eta}}
                        =s(t)
\]
by (F12). Rational tilts and convexity finish the proof of (F13).

### 5.2. Passing to the actual conditional output

The older history \(z\) is drawn from \(\pi_y\), using the affine normalization of \(Y_0\). For each intervening word \(u\) of length \(m\) the new output is \(\pi(uz)\). The conditional likelihood of that word, given \(z\), is bounded above and below by positive constants for fixed \(m\). On each first-symbol piece of the fiber, [the two-reading comparison (D9)](deletion.md) gives
\[
      |\pi(uz)-\pi(uz')|\asymp_{u,\epsilon} b_{z\wedge z'}
                    \quad(\pi(z)=\pi(z')) .
\]
Here \(z\wedge z'\) denotes the common word. Thus each of finitely many pieces has distance comparable to the stopping scales. Their images may overlap.

For a compactly supported probability \(\sigma\) on the line and \(\lambda=1+t>0\), the ball moment at radius \(r_0\) is comparable to the mesh sum \(\sum_i m_i^\lambda\) of its cell masses. In fact the ball through a point of cell \(i\) has mass between \(m_i\) and the sum \(M_i\) of that cell and its neighbors, using half-open conventions or enlarging by a bounded number of neighbors. For \(\lambda\ge1\) use \(\sum m_iM_i^{\lambda-1}\le\sum M_i^\lambda\le C\sum m_i^\lambda\). For \(0<\lambda<1\), Hölder gives
\[
        \sum m_i^\lambda\le
         \left(\sum m_i M_i^{\lambda-1}\right)^\lambda
         \left(\sum M_i^\lambda\right)^{1-\lambda},
\]
omitting empty cells, and again \(\sum M_i^\lambda\le C\sum m_i^\lambda\). The same comparisons hold for subprobabilities. A finite sum of subprobabilities has mesh moment comparable to the sum of their mesh moments, by the elementary finite-sum inequalities for the power \(\lambda\).

Apply this to the pieces indexed by \(u\) and the first symbol. Within a piece use the ball comparison with stopping cylinders at \(r_0\) times fixed constants, and the bounded word likelihood. Summing over the two symbols restores the entire stopping partition in (F13), since each sufficiently deep stopped word fixes its first sign. Summing over the finite word list changes the estimates by constants only. A final power distortion of the distances merely changes the radius to a constant multiple of its \(1/a\) power. Thus the intrinsic reading for the conditional distribution is exactly
\[
                            L(t)=s(t)/a .
 \tag{F14}
\]
This reasoning makes no disjointness assumption on the projected pieces and does not require choosing canonical versions of the conditional law on exceptional initial values.

### 5.3. Separating strength, multiplier and unknown metric power

The second potential can be taken to be the analytic representative
\[
                    \xi_0=\varphi_3-\varphi_2-\varphi_1,\qquad
  \varphi_j(z)=\log\langle E_j,(\wedge^j M_{z_0})V_j(\sigma z)\rangle .
\]
Indeed the product of the first two derivative scales is comparable to \(N_3(w)/N_1(w)^3\) by the bordered-minor identity, and the first alone to \(N_2(w)/N_1(w)^2\). Equivalently these are the first entry and the leading two-by-two minor of the derivative in the symmetric coordinates of [bridges §1](bridges.md), whose invariant cones compare those entries to the corresponding contractions. Thus \(\xi_0\) has uniformly bounded word-sum differences from \(\xi\). It equals \(4\log r+O(e)\) in a Hölder norm by the projective contraction and the symmetry under changing the sign of \(\epsilon\).

Put \(H=U+s'(0)\xi_0\) and denote the second and third derivatives of pressure at \(\psi\) by \(\mathcal B_2,\mathcal B_3\). Differentiating (F12) gives
\[
 \begin{split}
       -s'(0)&=(h_\nu-\chi_\nu)/\chi_2,\\
       \chi_2 s''(0)&=\mathcal B_2(H,H),\\
       \chi_2 s'''(0)&=\mathcal B_3(H,H,H)
                              +3s''(0)\mathcal B_2(H,\xi_0).
 \end{split}
\]
Both multilinear forms vanish on constant arguments. For each fixed nearby \(r\), \(H\) and \(\xi_0\) are constant modulo \(O(e)\). Hence the covariance correction in the last line is \(O(e^4)\). At \(r=1/2,e=0\), also \(s'(0)=0\), so the first nonconstant coefficient of \(H\) in \(e\) there equals that of \(U\) modulo constants.

Consequently \(s''(0)=e^2 B_*(r,e)\), \(s'''(0)=e^3 C_*(r,e)\) with analytic factors satisfying
\[
      B_*(1/2,0)=B(1/2)/(4\log2)>0,\qquad
      C_*(1/2,0)=C(1/2)/(4\log2)>0 .
\]
Using the same observed \(F=T/V\) and \(G=D F^2/V\) as in §4, we have
\[
        F=e\, C_*/B_*,\qquad
        G=\frac{h_\nu-\chi_\nu}{\chi_2}\frac{C_*^2}{B_*^3}.
\]
At \(e=0\), \(h_\nu-\chi_\nu=\log(2r)\). Therefore the same triangular derivative test \(F_r=0,\ F_e>0,\ G_r>0\) holds at \((1/2,0)\). This proves H. The inverse uses three intrinsic derivatives of the moment function of one probability distribution. It does not need the mass of the whole scalar support or the dimension of an externally supplied history space.

## 6. In the original probability coordinate the gap and level are identifiable

**Theorem I.** Keep the random continuation of H and the original calibrated scalar line. Then, for almost every initial forecast and simultaneously for all fixed \(m\ge1\), the distribution \(\mathcal L(Y_m\mid Y_0=y)\) also identifies \(m\) and \(y\). Once the parameters are known, its mean and almost any one later reading drawn from it suffice. They recover the whole sampled history up to that later time. Thus the conditioning level and the temporal separation need not be supplied as labels on the distribution.

First, averaging a single letter update at its actual conditional probabilities cancels the normalizing denominator, so the conditional expectation of the updated state given the current state \(v\) is \(K v\). The first coefficient has multiplier \(r\). Iteration gives
\[
            \mathbb E[Y_m\mid Y_0=y]=\tfrac12+r^m(y-\tfrac12).
 \tag{F15}
\]
We need a rescaled form of [the two-reading theorem](deletion.md). For each fixed \(c>0\) and nonempty words \(u,v\), almost every history \(x\) has no competitor \(x'\) with
\[
               A(x')=c A(x),\qquad A(vx')=A(ux)
 \tag{F16}
\]
except \(c=1,\ x'=x,\ u=v\), where \(A=(2\pi-1)/\epsilon^2\).

Here is the verification of the rescaling. In [deletion §§4–6](deletion.md) compare the two fractional maps \(\mathcal M_{u,x}(s)\) and \(\mathcal M_{v,x'}(cs)\) on \(\{|s|\le2,\ |cs|\le2\}\). The coefficient estimates and all root comparisons remain valid with constants depending on \(c\). A stopped word for the first history still allows at most \(O_c(t^{-d-o(1)})\) words at scalar scale \(t\) for the second, since the matching interval has length \(O_c(t)\), \(d=(S-1)_+\). The nonidentical-map dimension bound thus excludes these coincidences for almost all first histories. Identical maps force \(K_u(x)=cK_v(x')\) by differentiating at zero. This fixed factor cancels in the successive split-distance ratios of §6 there. On any positive projected solution set a density point therefore has identical or reflected symbol tails after the corresponding finite shift. For each pair of finite prefixes \(b,b'\), the equation \(A(b'z)=c A(bz)\) with identical tails is null unless \(b=b'\) and \(c=1\). Indeed for distinct prefixes the normalized charts after any further common prefix are distinct, so the oscillation test (P9) again rules out one fixed-depth continuation at every stage. For equal prefixes and \(c\ne1\) use non-atomicity of the scalar law. For reflected tails the endpoint changes have opposite signs, and the same test uses the sum of the two widths, the second multiplied by \(c\). This proves (F16), including \(u=v\), by the same countable comparison.

Two proposed gaps \(m,m'\) consistent with the observed mean have centered initial values in the fixed ratio \(c=r^{m-m'}\) by (F15). A matching later reading therefore satisfies (F16) for the two intervening words. Intersect the full-measure assertions over all gap pairs and words, and disintegrate over the actual initial value. This proves the stated almost-sure uniqueness. It is measurable: for each gap and word, test membership of the observed pair of mean and later reading in its compact image, then use the same test on each finite history prefix. The unique compatible gap and word are measurable functions of the two readings. In particular, using only the distribution, the true gap is the one returned with probability one when the later reading is integrated against it. Formula (F15) then gives \(y\).

The last identification uses the actual mean of the calibrated random continuation. It does not apply to an arbitrary distortion of the output axis or to a fixed prescribed word, for which the metric identification of H still holds.
