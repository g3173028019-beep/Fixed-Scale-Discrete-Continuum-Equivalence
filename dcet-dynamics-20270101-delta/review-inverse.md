# One conditional distribution recovers an unknown stationary source

The calibrated lag-one inverse below separates two ingredients. The **sensor** is the cosine forecast map of the weak family, with unknown strength and multiplier. The **source** can be a different stationary binary process. In particular the sensor need not compute the conditional probabilities of the sampled source. One distribution on the ordinary probability line, of the next sensor reading given one unspecified current reading, recovers the sensor, the conditioning value and the entire source law. The result includes nonergodic mixtures and does not impose a finite-dimensional family on the source. It uses a known one-step gap.

## 1. Audit of the earlier inverse and two-reading law

I find the arguments of [review-fiber §§1–6](review-fiber.md) and [deletion §8](deletion.md) sound under the stated chart, Gibbs and Fourier inputs. Here are the checks and scopes.

* In F1–F4 the cyclic type is stationary at order \(l\). Each starting indexed word determines a closed path of length \(n\) on the order-\(l\) contexts, and the product of its own type transitions is \(e^{-nH_p}\). The trace bound allows unused states. Both \(\log L_n/n=O(n^{-1/2}\log n)\) and \(0.52^{\lfloor\log_2(n)/2\rfloor}=O(n^{-0.47})\) are below the stated error scale. The lower bound needs good conditional mass at each large depth, which follows by disintegration and convergence of its indicator from [FC8](fixed-chart.md). It does not need a single type carrying that mass at all depths.
* For the two periodic rates at \(r=1/2\) the sums \(\sum_{k>0}(r^{3k}/2-2r^k)\) and \(\sum_{k>0}(-1)^k(r^{3k}/2-2r^k)\) are \(1/14-2\) and \(-1/18+2/3\). Subtracting one gives precisely \(-41/14,-7/18\). For a length-\(m\) cylinder, \(m\le(\log_2 n)/36+O(1)\), the relative mass error has exponent at least \(1/6-\log_2(2/0.45)/36>1/10\). The periodic variation error has exponent \(\log_2(1/0.52)/36>1/50\). Thus the stated finite-depth rates are conservative. The chart uniqueness uses two distinct same-first-sign codes, guaranteed by exponential occupancy. The almost sure estimator separates typical data laws and does not rule out an exceptional datum in a competing model.
* The checks in §3 of that note correctly isolate the dependence of [Q2–Q10](review-arcsine.md) on signed-band estimates and common analytic versions. In F8–F10 the comparison with the infinite stationary history needs only finite chart forgetting after smoothing. The next visit to a positive-frequency event has sublinear delay by the ergodic theorem. The lower density comparison along that delay and the upper sampled tail bound give the required subexponential error. These are assertions at each fixed tilt, sufficient by a countable dense set and convexity for F6. They do not require a common null set for arbitrary real tilts.
* The third pressure derivative in F11 counts six ordered edge triples for each time-ordered triangle. At \(r=1/2\) all coefficients \(3r^j-r^{3j}/2\) are positive. The two ratios \(T/V\) and \(D(T/V)^2/V\) cancel the unknown metric power; their cross derivative test is nondegenerate. In F12 the implicit sign is correct since \(\int\xi=-\chi_2\). Both nonconstant arguments in the covariance term of the third derivative cost \(O(e)\), and \(s''=O(e^2)\), so that term is \(O(e^4)\). In F13–F14 one must sum over the finite sign and continuation pieces before taking logarithmic limits. For orders below one the neighboring-mass Hölder argument is needed and has the displayed direction. No separation of different projected pieces is assumed.
* In F15 the actual next-sign likelihood cancels the normalizer in the state update. This relies on matching source and sensor, unlike the argument in §2 below. For F16, positive fixed rescaling preserves the polynomial degree in the distinct-map test, and the count of matched scalar intervals changes by a constant depending on that rescaling. In the identical-map case the multiplier cancels in two successive distance ratios. The density-point test supplies one partner at each large split depth on a positive projected subset; choose the density point also outside the countably many exceptional shifted-tail events. The common-run and reflected-endpoint comparisons then apply. Only countably many scale factors \(r^{m-m'}\) are needed. Compact-image measurability never requires selecting a distinguished continuation when the inverse is nonunique.
* In deletion §8, subtracting the two corrected first-coordinate outputs in D9 costs at most \(2\epsilon\|H_{\ge3}\|\le\|P_2H\|/2\) after division by \(|l'_2|\), with an additional \(O(\epsilon)\|P_2H\|\) for the denominator terms. This uses the same-first-sign restriction. The random split-depth lower cutoff \(J-C_5\) follows by uniform contraction of the second width. D10 uses the lower cell count only at depths at least \(J\), where subdividing the first-coordinate interval suffices. Its upper estimate bins the first width before applying the stationary sibling estimate, without conditioning it on a random stopping time. The functional limit preserves both stopping endpoints and gives the Brownian maximum over \([\theta,1]\); monotonicity suffices at the two boundary fractions. Polynomially small exceptions cost \(o(\sqrt N)\) in expected log loss by the finite-prefix second-moment estimate.
* For the universal decoder only the finitely many smaller or equal gaps have to be excluded for each fixed true gap. The compact images for incorrect labels are separate from almost every exact pair, with distance depending on the sample. In the absolute-value version take closures at zeros and ties, which do not meet a typical nonzero untied pair on that boundary. Unfolding an absolute cell on a fixed orientation event gives a scaled rectangular grid. The conditional event probability tends to one on that event by continuous approximation, even for grids not nested. With known labels, conditioning on the orientation changes the posterior by \(o_{\Pr}(1)\) there, as needed for the success comparison. No uniformity under growing gaps follows.

## 2. A calibrated one-step inverse with an independent source

Use \(e=\epsilon^2>0\), and the sufficiently weak window
\(r=1/2+e/2+\rho e^2,\ |\rho|\le1\). The sensor is
\[
      P(z)=\tfrac12(1+e A(z)),\qquad A(z)=v_1(z),
                 \qquad B(z)=2P(z)-1 .
\]
Its normalized empty chart is \(T_\varnothing\). Let \(X\) be a binary history under a stationary source \(\omega\), and let \(s\in\{-,+\}\) be the new sign in the stationary extension. Write \(Y_0=P(X)\), \(Y_1=P(sX)\). Only the probability measure
\[
                        {\cal L}_\omega(Y_1\mid Y_0=y)           \tag{R1}
\]
is supplied, on the calibrated probability line. The conditioning value is withheld.

Call an ergodic component \(\mu\) admissible if both next signs have strictly positive probabilities almost surely given the history, and, for every finite word \(w\) including the empty word, \(P_*(1_{[w]}\mu)\) is equivalent to length on \(P([w])\). Assume the geometric pressure \(P_{\rm top}(\phi)>0\).

**Theorem R.** If almost every ergodic component of \(\omega\) is admissible, then for almost every conditioning value (R1) determines \(y,\epsilon,r\) and the full stationary source \(\omega\). In particular the recovered object includes its mixing law when it is not ergodic. Section 4 verifies admissibility for an open-ended class of Hölder Gibbs sources, including ones without reversal symmetry.

### Which support is seen

The observation law of \(Y_0\) is equivalent to length on the sensor support, and the analogous statement holds for its restriction to any cylinder. Consequently the support of the history posterior given \(Y_0=y\) is the entire compact fiber \(E_y=\{x:P(x)=y\}\) for almost every such \(y\). Indeed a cylinder then has positive posterior mass exactly when its sensor image contains \(y\), simultaneously for countably many words. Positivity of both sign probabilities means that each new-sign submeasure has the same history support. By continuity, the support of (R1) is therefore precisely the union of the two compact sets \(P(+E_y)\), \(P(-E_y)\).

Here is the geometric number needed in the inverse. Write \(d>0\) for the unique root
\[
                         P_{\rm top}(\phi+d\xi)=0.               \tag{R2}
\]
Then each of the two sets above has Hausdorff dimension \(d\) at length-almost every \(y\). For the upper bound use the all-fiber bound in [intervals §2](intervals.md) for second-width distance, and the two-reading comparison D9 on each of the two first-symbol parts of \(E_y\). For the lower bound let \(\mu_*\) be equilibrium for \(\phi+d\xi\). Its entropy exceeds its first cost by \(d\chi_{2,*}>0\). Its cylinder projections are equivalent to length with uniform \(L^p\) bounds on normalized residuals for some \(p>1\), as verified in §4. At almost every output its posterior has cylinder information
\[
               -\log \mu_{*,y}[Z_n]=d(-S_n\xi)+O(\log n)
\]
at posterior-almost every input by the argument of [FC8–FC14](fixed-chart.md): divide the cylinder mass by its first width, then use the polynomial sampled density bounds on residual and original charts. Disintegration and the mass distribution principle give dimension at least \(d\) in second-width distance. D9 on the first-symbol pieces gives the same lower bound for either specified new sign. In particular neither branch support is a singleton.

### Reading the two branches

Change the measured coordinate to the centered bias \(2Y_1-1\). With \(b=2y-1\) the exact sign update is
\[
             B(sx)=r\,\frac{b+s\,e C(x)}{1+s b},
           \qquad C(x)=1+\epsilon v_2(x)/\sqrt2,\quad x\in E_y .
                                                               \tag{R3}
\]
Uniformly \(C=1+O(e)\), \(b=O(e)\). Thus each branch has diameter \(O(e^2)\), while the positive-sign branch lies above the negative-sign branch by at least \(c e\). The largest interior complementary interval in the measured support separates the branches uniquely, whether or not either branch is connected. Order them by sign and let \(d_\pm>0\) be their diameters, \(m_\pm\) the midpoints of their respective hulls.

The same compact set \(C(E_y)\) appears in both affine images, with opposite orientations. Taking diameters and then adding the two weighted midpoints gives
\[
                  b=\frac{d_- - d_+}{d_-+d_+},\qquad
                  r=\frac{(1+b)m_++(1-b)m_-}{2b}.               \tag{R4}
\]
The exceptional \(b=0\) has probability zero. The midpoints need not lie in the supports. No transition probability is used in (R4). In particular the first formula determines the conditioning level even with a common unknown increasing affine calibration of the later reading.

With \(r\) determined, the measured branch dimension \(d\) determines \(e\) locally throughout the weak window. Indeed both potentials have analytic reversible minor representatives near \((r,e)=(1/2,0)\). At that point the pressure root is zero and the derivative in \(d\) is \(4\log(1/2)\). At fixed \(r\), the derivative in \(e\) of \(P_{\rm top}(\phi)\) is \(-1\), by the expansion used in F1–F4 and the zero pair correlations of the fair equilibrium there. Hence
\[
                 \partial_e d\big|_{(1/2,0)}
                          =-1/(4\log 2)\ne0 .
\]
The implicit function theorem gives one analytic branch through this point, uniformly strictly decreasing in \(e\) on a sufficiently small rectangle. This proves parameter recovery.

## 3. Recovering the source, including mixture weights

The ambiguity in the lag-one plane projects to a set of first readings of Hausdorff dimension \(O(\epsilon^4)<1\) by [deletion §2](deletion.md). This geometric bound holds independently of the sampling law. Exclude that null set of \(y\)'s. For every later reading in the support the pair of calibrated readings identifies the earlier history and the new sign. The inverse on this fixed compact set is continuous by compact injectivity. Push (R1) through this inverse and drop the new sign. This recovers the entire posterior of \(X\) on the known fiber.

When \(\omega\) is ergodic, any posterior-typical history at almost every conditioning level has the block frequencies of \(\omega\), by disintegration of the ergodic theorem. Equivalently, the posterior distribution of the empirical-process limit is the point mass at \(\omega\). This already identifies an arbitrary admissible ergodic source.

For a general stationary source write \(\omega=\int\mu\,d\mathfrak m(\mu)\) for its ergodic decomposition. On the canonical history space take the empirical limit map \(x\mapsto \mathcal E(x)\) given by all limiting block frequencies, with any Borel default outside its convergence set. For \(\mathfrak m\)-almost every component \(\mu\), \(\mathcal E=\mu\) holds \(\mu\)-almost surely. The recovered posterior gives the probability \(\mathfrak m_y\) of \(\mathcal E(X)\) given \(Y_0=y\).

Using the known sensor and a proposed probability \(\mu\), define \(f_\mu(y)\) by the limit of the centered interval masses of \(P_*\mu\) divided by their lengths along dyadic radii, with default zero when the limit is not finite. This is a jointly measurable version of the density for each admissible component. For almost every \(y\) in the common support, \(0<f_\mu(y)<\infty\) for \(\mathfrak m\)-almost every \(\mu\), by equivalence and Fubini. Bayes' identity gives
\[
  d\mathfrak m_y(\mu)
       =\frac{f_\mu(y)\,d\mathfrak m(\mu)}
                    {\int f_\lambda(y)\,d\mathfrak m(\lambda)},
 \qquad
  d\mathfrak m(\mu)=
       \frac{f_\mu(y)^{-1}\,d\mathfrak m_y(\mu)}
                    {\int f_\lambda(y)^{-1}\,d\mathfrak m_y(\lambda)} .
                                                               \tag{R5}
\]
Both denominators are positive and finite there. Thus averaging the components under the second probability in (R5) recovers the original source. Simply averaging under the measured posterior would in general return the wrong mixture.

The inverse is an almost sure identification from exact distributions. Support endpoints and complementary gaps can be read by countable open-interval tests, and dimension of a compact subset of the line by finite rational covers at shrinking meshes. The conditioning level may be atypical for an unrelated competing source. As in the earlier inverse, the statement provides a common recovery procedure correct almost surely in each model.

## 4. Admissibility without reversibility

Fix \(C<\infty\) and \(0<\vartheta<1\). Make the weak window sufficiently small depending on these bounds. Take any stationary full-shift Gibbs law \(\mu\) with normalized log potential \(g\), with variations at positive depths bounded by \(C\vartheta^j\), and satisfying
\[
                  h_\mu>\chi_\mu=-\int\phi\,d\mu .              \tag{R6}
\]
Then \(\mu\) is admissible. In fact every chart projection has positive fractional \(W^{s,1}\) order and a uniform \(L^p\) bound for some \(p>1\), also for normalized input continuations. The orders and bounds may depend on the source and parameter, especially on the strict margin in (R6).

We detail the transfer from [bridges](bridges.md) and [fixed-chart](fixed-chart.md). The reversal of \(\mu\), denoted by \(\lambda\), supplies the chart histories throughout the argument. In particular the geometric minor symmetry is retained, but **the two sampling laws need not agree**.

### Near-fairness and tail densities

The normalized probabilities are uniformly near \(1/2\) in the shrinking window. Otherwise take a sequence tending to zero strength with a fixed departure from fairness. Since \(-\phi=\log 2+o(1)\) up to the uniform minor representative, the entropies tend to \(\log2\). Any weak limit is fair by upper semicontinuity of entropy and uniqueness at maximal entropy. The continuous conditional probabilities are equicontinuous by the variation hypothesis, so a subsequence converges uniformly. The conditional probability identity against each continuous test passes to the limit, hence this uniform limit equals \(1/2\) on the full support of the fair law, a contradiction. In particular all word masses, forward or reversed, are at most \((1/2+\eta)^n\) for any prescribed sufficiently small \(\eta>0\) after shrinking the window.

For the tail after a prefix \(u\) write \(g_u^\mu(x)=\exp S_{|u|}g(ux)/\mu[u]\) for the density relative to \(\mu\). Its upper and lower bounds are uniform by summing variations. Its spatial variation after \(j\) common signs is \(O(\vartheta^j)\). Two prefixes ending in the same \(j\) signs likewise give densities uniformly \(O(\vartheta^j)\) apart, by cancelling the shared terms and normalizing the integral. The same estimates hold in reverse. Indeed for a tail word \(v\),
\[
  \frac{\lambda[uv]}{\lambda[u]\lambda[v]}
             =\frac{1}{\mu[\bar u]}
                        \int_{[\bar u]}g_{\bar v}^\mu(x)\,d\mu(x).
\]
As \(v\) extends, the right side converges uniformly at the suffix variation rate of \(g^\mu_{\bar v}\). When \(u\) varies with fixed suffix, use the spatial variation bound in the displayed integral. This proves the corresponding bounds on \(g_u^\lambda\).

### Fourier and sibling estimates with two sampling laws

Put \(\theta_0=\max(0.52,\vartheta)<1\). In the projective Fourier lemma choose its small constant \(\beta>0\) so that both its block-length requirements and
\(\omega^{2\beta}\theta_0^{\lfloor n/3\rfloor}\le\omega^{-\beta}\)
hold for \(n=\lfloor(1-\beta)\log_8\omega\rfloor\) and large \(\omega\). This choice depends on \(\vartheta\). The resulting exponent \(\gamma=0.05\beta\) can be fixed before the final choice of the weak window and the near-fairness tolerance.

* By [the all-location word count](intervals.md) and near-fairness, (B2) holds for either input with any prescribed small absolute exponent loss. In (B3) use independent half words from \(\lambda\). The reversed left half now has law \(\mu\); its box estimate is available just as for the right half. The bilinear phase and Plancherel bound are unchanged. Gibbs comparison for \(\lambda\) gives (B4).
* In (B7) the chart law is \(\lambda\). The quarter-dimensional bound uses its cylinder upper bound \(0.51^n\). Conditional tail replacement costs \(O(\theta_0^{\lfloor n/3\rfloor})\) by the density calculation above. A bounded weight with variations \(O(\theta_0^n)\) can also be frozen there. Thus (B9) holds for the conditional chart law. The symmetric cosine coordinates and the transversality test (B8) use only the fixed sensor. In (B11) the two future laws are \(\mu\), so the weighted box bounds follow from its (B2). This gives (B10) with histories sampled from \(\lambda\) and independent futures from \(\mu\).
* At common word \(w\) the variable change \(q=\bar w p\) in (B16) pays \(1/(\lambda[\bar w]g^\lambda_{\bar w}(p))\). The pair weight is \(\mu[w]^2\), so what remains is \(\mu[w]/g^\lambda_{\bar w}(p)\) times the two future factors \(g_w^\mu\). This is precisely the factor required in the good-word argument (FC10). For \(n=|w|\ge\zeta\log_2 R\) keep only the words whose mass-to-width ratio is at most \(e^{-n(h_\mu-\chi_\mu)/2}\). The omitted input probability is exponentially small in \(\zeta\log R\) by the strict pressure drift. Integrating the absolute kernel by width bins and (B10) costs \(O((1+n)e^{-n(h_\mu-\chi_\mu)/2})\) per retained depth, as in FC10.
* At shorter depths take \(\zeta<0.005\). When freezing (B16) after the first \(D\)-scale crossing at \(R^{-0.9}\), the chart tail \(p\) is fixed through at least \(0.26\log_2R\) signs. Thus the relative error in freezing \(1/g^\lambda_{\bar w}\) and the geometric factors is \(O(R^{-b_0})\), \(b_0=\min(0.15,0.25\log_2(1/\theta_0))>0\). With \(a_w\ge c R^{-2\zeta}\), the integrated kernel error is \(O(R^{-b_0+2\zeta})\) by (B15) and (B10). The frozen estimate of FC10 costs \(O(R^{-0.08\gamma+2\eta+2\zeta})\), since \(\mu[w]/a_w\le C R^{2\zeta}\). Choose \(\zeta<\min(b_0/4,0.005,0.01\gamma)\) and the box loss \(\eta<0.01\gamma\), shrinking the weak window for these choices. All powers are favorable. This verifies the weighted version of (FC10) with the two stated sampling laws, including arbitrary bounded weights on the futures fixed independently of the averaging history.

### Passing back to a prescribed chart

The direct suffix square-sum in (FC11) would not converge for all allowed \(\vartheta\). Instead the preceding signed-band estimate and the proof of (FC12) give, for each fixed bounded weight \(H\),
\[
  \int\sup_{d\asymp 1/R}\|\Omega_d*(T_p)_*(H\mu)\|_1
                                      \,d\lambda(p)
                         \le C R^{-b_1}\|H\|_\infty             \tag{R7}
\]
for some \(b_1>0\). As in [Q5](review-arcsine.md), a single enlarged frequency annulus controls the supremum, and discarded mass is estimated in \(L^1\).

In the stopping argument of FC13 at scale \(t\), take \(R=t^{-1/3}\) and words of widths \(W_w\asymp t^{2/3}\). The residual weights \(g^\mu_{aw}\) for any preceding word \(a\) can be replaced by the densities for their final \(l=\lfloor\kappa\log R\rfloor\) signs at cost \(O(\theta_0^l)\) in \(L^1\). Choose \(\kappa>0\) small enough that \(l\le |w|\) and \(\kappa\log2<b_1/2\). Apply (R7) separately for the at most \(2^l\) choices. As in FC13, average the chart over \([\bar w]\) under \(\lambda\); the mass \(\mu[w]=\lambda[\bar w]\) cancels this denominator and the reversed cylinders have bounded overlap by minor symmetry. Replacing the chart by the prescribed residual costs \(O(t^{0.6-1/3})\). Thus the final bound is
\[
      C\big(\theta_0^l+2^lR^{-b_1}+t^{0.6-1/3}\big)\le C t^{b_2}
\]
for some \(b_2>0\). Dyadic summation and interpolation with the elementary annular \(L^\infty\) bound \(C/t\) give absolute continuity, positive fractional order and a uniform \(L^p\) bound for some \(p>1\). If a projected null set had positive length inside the support, at a density point stop in a cylinder of width between \(t/3\) and \(t\). The normalized residual \(L^p\) bound forces the complement of the null set in the hull to have length at least \(ct\), a contradiction. This proves equivalence in every chart and on all cylinders, hence admissibility.

For the auxiliary law \(\mu_*\) in §2 the minor representatives for \(\phi,\xi\) are \(\varphi_2-2\varphi_1,\ \varphi_3-\varphi_2-\varphi_1\) as in [M17](multifractal.md). Since \(d\to0\) and the derivative costs are uniformly bounded Hölder, the normalized potential of \(\mu_*\) obeys a fixed such variation bound by the transfer gap. The strict margin \(h_*-\chi_*=d\chi_{2,*}\) therefore suffices, however small at the chosen parameter. This argument only uses the signed-band estimates and does not depend on any freezing or multifractal endpoint conclusion.

## 5. Unknown metric power and unknown lag in a family of sources

There is a tradeoff. Retain just a metric probability space for the later reading, with metric comparable to \(|x-x'|^a\) for an unknown \(a>0\). Now allow any unknown fixed positive gap \(m\), with no uniformity as the gap grows. The following result uses a known family of possible sources. It recovers the source and sensor without the ordinary probability coordinate, but does not identify the gap or level.

Start near any sufficiently weak cosine pair \((r,e)\) with the matched sign law satisfying strict \(h>\chi\). Fix a nearby base distance power. Denote the log potential of the matched sign law by \(\psi_{r,e}\). For a real Hölder perturbation \(V\), take source potential
\[
              g=\psi_{r,e}+V-P_{\rm top}(\psi_{r,e}+V).
\]
Use a common Hölder norm, for example the Lipschitz norm for \(0.6^{|x\wedge x'|}\). All geometric potentials can use the analytic minor representatives in this norm. The source and sensor remain separate in this experiment.

**Theorem S.** For every finite \(k\) and a generic choice of \(k\) finite-range functions \(F_i\) of sufficiently large range, take \(V=\sum_{i=1}^k\lambda_i F_i\). In a neighborhood of the base with \(\lambda=0\), a single metric conditional distribution determines \(a,r,e,\lambda_1,\ldots,\lambda_k\), using only \(k+3\) real ball moments in the sense of F6. Generic here means outside a polynomial zero set of Lebesgue measure zero in the finite coefficient space. Moreover there are fixed finite-range directions \(F_i\) and positive bounds \(b_i\) with \(\sum_i b_i\|F_i\|_{\mathcal H}<\infty\) such that the same inverse holds on a full compact product of intervals for \(a,r,e\) and the countably many coefficients \(|\lambda_i|\le b_i\). The latter is an existence statement for a particular infinite family, not all Hölder perturbations under a distorted metric.

### Intrinsic readings

Define \(s(t)\) near zero by
\[
                P_{\rm top}(g+t(g-\phi)+s(t)\xi)=0 .
\]
The intrinsic log ball moment in F6 for the later observation equals \(L(t)=s(t)/a\). To check this with perturbed input, take the equilibrium of the displayed zero-pressure potential, writing it \(\eta_t\). In a neighborhood of the base the source and these tilts have strict entropy excess by continuity. All their projections are equivalent to length with uniform-in-chart \(L^p\) bounds and positive \(L^1\) smoothing gain. This follows from §4, or directly by the local analytic perturbation [Q2–Q6](review-arcsine.md) at the original sign potential. In the latter argument the estimates are uniform on a small Hölder ball since the tail variation, bounded distortion, transfer gap and perturbation norm are the only tilt-dependent inputs. Applying the transfer estimate to the perturbed eigenfunction gives the projected equilibrium, as in Q9. Interpolation of the uniform annular gain gives a common \(p>1\). Equivalence follows again by the cylinder density test.

Therefore the fixed-tilt argument F8–F10 applies with \(g\) in place of \(\psi\) and with the common geometric second width. Equivalently apply (M4) and (M11) of [the posterior spectrum proof](multifractal.md) with the perturbed source as base. For any one fixed \(t\) sufficiently small the tilted typical sample satisfies
\[
 \frac{\log\pi^{g}_y[Z_n]}{n}\longrightarrow\int(g-\phi)\,d\eta_t,
 \qquad
 -\frac{\log\pi^{\eta_t}_y[Z_n]}n\longrightarrow
                         h_{\eta_t}+\int\phi\,d\eta_t ,
\]
at length-almost every fixed \(y\). Here the posteriors are those of the indicated Gibbs probabilities, and the sample in both limits is drawn from the second posterior. Use bounded cylinder distortion if \(g\) is not transfer-normalized. The stopping and power-sum argument F13 then gives \(s(t)\). Likelihoods of fixed words of length \(m\) are bounded above and below. D9 on each first-symbol piece and the finite-sum comparison F14 convert this to \(s(t)/a\) for the single real-line distribution with power-distorted metric. Thus the formula holds simultaneously for a countable prescribed set of \(t\)'s, and all fixed gaps, on a common set of full measure. It is unaffected by using one fixed nonempty continuation instead of a random one.

### Recovering finitely many interactions

The derivative of this reading with respect to adding a function \(F\) to the unnormalized source potential is
\[
             D_V L(t)[F]
                  =\frac{1+t}{a\,\chi_{2,\eta_t}}
                         \left(\int F\,d\eta_t-\int F\,d\eta_0\right).
                                                               \tag{R8}
\]
This follows by differentiating pressure, including the source normalization. At the matched base \(s''(0)>0\) by F12 and the positive leading coefficient in its derivative calculation. Restrict the parameters, perturbation norm and interval of \(t\) so \(s''(t)>0\) throughout, by continuity of the pressure derivatives. Distinct \(t\)'s then give distinct ergodic laws: \(s'(t)=\int(g-\phi)\,d\eta_t/\chi_{2,\eta_t}\), which is strictly increasing. For any finite list of distinct nonzero \(t\)'s, the functionals (R8) are linearly independent, since the corresponding Gibbs laws together with \(\eta_0\) are distinct ergodic probabilities and hence mutually singular. They remain independent on the union of finite-cylinder function spaces by uniform approximation of continuous functions. Consequently the map from cylinder functions to the list of derivatives in (R8) is onto, already at a finite maximum cylinder length.

At \(V=0\), the three derivative readings at zero used in F14 have nonsingular Jacobian in \((r,e,a)\) by the triangular inverse test in review-fiber §5.3. Hence the three functions of \(t\) obtained by varying the three parameters are linearly independent. Choose three arbitrarily small distinct nonzero rational sample points giving rank three, and add any \(k\) further distinct small nonzero rational points. By (R8) one can complete the three columns to an invertible matrix with \(k\) cylinder functions. The determinant is a nonzero polynomial in their coefficients. This proves the finite-dimensional assertion by the inverse function theorem. No independence assumption about the nonlinear response at separate orders was made.

### Keeping countably many genuine directions

Start with a compact parameter box \(K_0\) in \((r,e,a)\), with nonempty interior in the strict region, on which the three initial readings are injective with full-rank derivative. Suppose the first \(n\) directions have been chosen, giving a compact box \(K_n\) of dimension \(d=3+n\) embedded with full-rank derivative by a finite list of readings. Use normalized coefficient coordinates in \([-1,1]\) for the additional intervals. Enlarge the list to \(M>2d\) distinct rational parameters within the fixed interval. Call the resulting map \(J\) and the derivative for an extra potential at \(x\in K_n\) the map \(A_x:F\mapsto\mathbb R^M\) of (R8).

One finite-dimensional space of cylinder functions suffices to make all \(A_x\) onto. Indeed surjectivity at each point persists on a neighborhood and the cylinder spaces are nested, so use compactness. On this finite-dimensional space choose \(F\) uniformly in a Euclidean unit ball. Let \(P_x\) be the orthogonal projection onto the complement of the \(d\)-dimensional image of \(DJ(x)\). The linear map \(P_x A_x\) has rank \(M-d\), with smallest nonzero singular value uniformly positive on the box by continuity. Thus
\[
                      \Pr\{\|P_x A_xF\|\le h\}\le C h^{M-d}.
\]
This follows by slicing the unit ball along the kernel. The maps \(x\mapsto P_x A_x\) are uniformly Lipschitz by analytic dependence in this finite-dimensional family and the full-rank bound on \(DJ\). A mesh of \(O(h^{-d})\) points therefore bounds the probability of any zero on \(K_n\) by \(O(h^{M-2d})\). Sending \(h\downarrow0\) gives a finite-range \(F_{n+1}\) transverse everywhere.

For a sufficiently small but positive \(b_{n+1}\), adding the coefficient in \([-b_{n+1},b_{n+1}]\) gives an injective full-rank extension on \(K_{n+1}\). Rank follows by compactness. If injectivity failed for every thickness tending to zero, a subsequence of colliding pairs would converge to a pair on \(K_n\) with identical readings. These limit points agree by induction, contradicting local injectivity of the enlarged full-rank map about that point. This argument uses ambient parameter neighborhoods also at the boundary of the boxes.

Finally take the bounds small enough to preserve separations in the infinite product. On normalized coordinates use any bounded metric on \(K_0\) plus \(\sum_i2^{-i}|x_i-x_i'|\). At each stage \(n\ge1\) record the minimum distance \(m_n>0\) between the stage-\(n\) reading vectors for pairs in \(K_n\) at parameter distance at least \(1/n\), skipping empty sets. At a later stage \(j>n\) require that adding its coefficient moves each prior stage-\(n\) vector by less than \(2^{-(j-n+3)}m_n\) uniformly. There are only finitely many constraints at each stage. Also require \(b_j\|F_j\|_{\mathcal H}\le c\,2^{-j}\) with \(c\) within the initial norm neighborhood. Each thickness remains positive. In the limit distinct parameter pairs have truncated distance at least \(1/n\) for some sufficiently large \(n\). Their stage-\(n\) readings remain distinct by the summable bounds. The series of potentials converges in Hölder norm, and continuity of pressure gives the limiting reading functions. This proves the countable assertion.

This family is constructed so the intrinsic pressure data separate its members. Theorem R instead allows arbitrary mixtures of admissible sources and uses the calibration and one-step gap to reconstruct individual histories before unbiasing the ergodic components.
