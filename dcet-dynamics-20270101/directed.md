# Hidden chaos forced by the complete output law

Take a stationary heat process on a compact connected manifold, at one fixed positive step \(K=e^{-t\Delta}\) with normalized invariant volume. A finite alphabet has strictly positive likelihoods \(a_i\) summing to one. We use the unconditioned stationary output law, including all consecutively observed words. The competing realization is any stationary countable-state Markov chain \(H_j\) with arbitrary state likelihoods and conditionally independent output symbols \(Y_j\). It can be directed, and a hidden likelihood can vanish.

Put
\[
  X_i=K^{1/2}M_{a_i}K^{1/2},\qquad
  \mathcal V=\overline{\operatorname{span}}\{X_w1:w\text{ a finite word}\}.
\]
Work over the reals. Assume \(\mathcal V=L^2\) of the separated quotient, of infinite dimension. This holds for the separating homogeneous experiments of [HP](../dcet-fractals-chaos/homogeneous-precision.md) by its word reconstruction. On a square torus with the first band, each Fourier mode is already a scalar multiple of a product of the signed Fourier letters applied to one.

Write \(\kappa=\max_i\max a_i/\min a_i\). Suppose infinitely many spectral cuts of \(K\), exhausting the space, have
\[
       \frac{\text{largest omitted eigenvalue}}
            {\text{smallest retained eigenvalue}}\le\kappa^{-1}.        \tag{D1}
\]
Whole eigenspaces are retained. On a square torus with first positive Laplace eigenvalue one this holds whenever \(\kappa\le e^t\), in particular for a sufficiently weak spanning readout at **any** fixed positive time. If the Laplace eigenvalues have arbitrarily large gaps, every fixed strictly positive finite readout meets the cut condition.

**Theorem D.** Under these assumptions every countable realization has the following properties.

1. The posterior distribution of \(H_0\) given the entire two-sided output has infinite support almost surely. For every fixed \(k\), the probability that a prescribed set of \(k\) sites carries posterior mass at least \(1-\varepsilon\) tends to zero uniformly in the set and in the realization.
2. Even given the entire output, the hidden path has strictly positive conditional entropy rate, witnessed by a finite partition of hidden sites. In each ergodic class the conditional law of the future hidden path has positive lower local dimension almost everywhere for every fixed exponential prefix metric. Almost every output supports a Cantor family of compatible hidden paths.

The amount in part 2 may depend on the realization. The exponential metric supplies a scale. The ambiguity and its exponential growth are forced by the observed law. No spatial placement or hidden detailed balance is used. Sections 5–6 below give additional restrictions on a directed line without (D1).

## 1. Half-history vectors and a spectral cone

Let \(m\) be the law of a one-sided output, written from the cut outward. The two sides have this same law by reversibility of the target. The normalized vectors
\[
 u_w=X_w1/\langle1,X_w1\rangle
\]
converge along the prefixes of almost every history \(s\) to a vector \(u_s\). Indeed \(u_w\) is the conditional density of an intermediate hidden point half a heat step before the first observation, given the finite output word. These are a Hilbert-space martingale uniformly bounded in norm, since the half-step kernel bounds the densities above and below by positive constants. Thus
\[
 \int_{[w]} u_s\,dm(s)=X_w1,\qquad
 u_{ws}=\frac{X_wu_s}{\langle1,X_wu_s\rangle} .                  \tag{D2}
\]
The density of past and future relative to \(m\otimes m\) at an adjacent cut is
\[
                    L(s,z)=\langle u_s,u_z\rangle.                  \tag{D3}
\]
This follows first on rectangles of cylinders by the word formula, then on the full product. It lies between fixed positive constants \(l,B\). In particular the conditional tail after any fixed prefix has density between \(l\) and \(B\) relative to \(m\), so (D2) holds for all fixed prefixes off a common null set.

**Lemma.** For every nonzero \(v\) one has \(m\{s:\langle v,u_s\rangle=0\}=0\).

Choose a cut as in (D1) with retained projection \(E\), omitted projection \(F\), eigenvalue ratio \(q\), and \(\|Fv\|\le\|Ev\|\). This cone is invariant under every \(X_i\). In fact for \(w=K^{1/2}v\), one has \(\|Fw\|\le\sqrt q\|Ew\|\). Up to a positive factor, \(M_{a_i}=I+D\) with
\[
           \|D\|\le(\kappa-1)/(\kappa+1)\le(1-q)/(1+q).
\]
Hence
\[
 \|E(I+D)w\|-\sqrt q\,\|F(I+D)w\|
 \ge (1-q)\|Ew\|-\sqrt{1+q}\,\|Dw\|\ge0.
\]
The remaining half step proves invariance. Strict positivity and injectivity ensure the image is nonzero.

The bounded map \(Tv(s)=\langle v,u_s\rangle\) into \(L^2(m)\) is injective by (D2) and cyclicity. On the unit vectors of this cone its norm has a positive lower bound. Otherwise a weakly convergent subsequence with images tending to zero has a nonzero weak limit since \(E\) has finite rank and \(\|Ev\|\ge1/\sqrt2\). This contradicts injectivity. The uniform upper bound on \(\|u_s\|\) now gives a positive lower bound on the probability of a nonzero pairing throughout the unit cone.

After any prefix \(w\), the transformed normal \(X_w^*v\) remains in this cone. By (D2) and the conditional tail lower bound, the probability of a nonzero pairing conditioned on any prefix has a common strictly positive lower bound. Martingale convergence on the history space proves the lemma. In particular **every positive-measure set of half histories already spans the whole Hilbert space**.

## 2. A quantitative obstruction to locating the hidden state

For independent \(s_1,\ldots,s_r,z_1,\ldots,z_r\sim m\), put
\[
                      G_r=(L(s_i,z_j))_{i,j=1}^r .
\]
This matrix is nonsingular almost surely at every finite size. The lemma gives linear independence of the first \(r\) vectors by conditioning on the preceding ones. With these fixed, each new column avoids every given proper subspace almost surely, by applying the same lemma to the corresponding nonzero linear combination of the first vectors.

On hidden sites of positive stationary mass \(\pi_x\), let \(g_x,h_x\) be the densities of the past through time zero and the future from time one conditioned on \(H_0=x\), the past written in reverse order. These densities exist by mixture domination. Conditional independence gives
\[
 L(s,z)=\sum_x\pi_x g_x(s)h_x(z),\qquad
 \nu_{s,z}(x)=\frac{\pi_xg_x(s)h_x(z)}{L(s,z)} .                    \tag{D4}
\]
Here \(\nu\) is the two-sided posterior. Fix \(k\) sites \(D\) and set \(r=k+1\). If \(E=\{\nu(D)\ge1-\varepsilon\}\) has product probability \(p\), then with probability at least \(p^{r^2}\) all \(r^2\) pairs of the independent grid belong to \(E\). Indeed integrate over the columns conditional on all rows, apply Jensen to the \(r\)-th power, then apply Jensen again to the probability of all rows meeting one column. On this event the rank-\(\le k\) partial sum in (D4) approximates \(G_r\) entrywise to \(B\varepsilon\). Thus
\[
 \Pr\{\nu(D)\ge1-\varepsilon\}
     \le B\,\Pr\{s_{\min}(G_r)\le rB\varepsilon\}^{1/r^2}
     \longrightarrow0.                                           \tag{D5}
\]
The first probability is under the actual output law, the second under independent sampling. At \(\varepsilon=0\), a countable union over all finite sets proves the infinite-support assertion. This argument uses no claim of a uniform rate when the selected set is allowed to depend on the output.

## 3. Two different bridges are necessary

Restrict first to an irreducible stationary class. Its joint chain and output process is ergodic, and its output has the target law, since that law is ergodic. Every positive-mass state of a countable stationary chain is recurrent, so the class reduction always applies.

A **diamond** consists of a length \(b\), endpoints \(x,y\), an output word at the interior times \(1,\ldots,b-1\), and two different hidden interior paths from \(x\) to \(y\) having positive probability with that word. Suppose no diamond exists. Sample two conditionally independent hidden paths given the same two-sided output. This produces a stationary joining. On the event of agreement at time zero the paths agree at times arbitrarily far in both directions almost surely, by recurrence of this event. Between any two agreements the paths must be identical by the assumption.

Conditional on the output, two lifts starting at the same state are therefore identical almost surely. For almost every output and every positive-posterior state, the conditional lift with that state is a point mass. This holds at all integer times simultaneously. Thus the posterior mass of the realized state is exactly the conditional mass of the realized entire path, independent of the time chosen. As a positive invariant random variable in the ergodic joint process, it is a positive constant. The posterior would consequently be uniform on a fixed finite number of states, contradicting (D5). A diamond exists in every class.

## 4. Conditional fractal dimension and entropy

Fix one diamond. Let \(E\) denote its endpoint and interior-output event, of probability \(p>0\). Given these data the interior hidden bridge law is independent of exterior hidden states and exterior outputs. It is proportional to the product of transition probabilities and interior likelihoods. Its largest atom is at most \(1-\eta\) for some \(\eta>0\). Disjoint interiors with fixed endpoints have conditionally independent bridge laws. These assertions follow from the finite-cylinder factorization and persist on conditioning on the full exterior.

Almost every joint trajectory has at least \(pT/2\) occurrences fully inside \([0,T]\) for all large \(T\). Selecting in order gives at least \(pT/(2b)\) with disjoint interiors. For each fixed realized cylinder of hidden states, the selected locations and endpoints are fixed. Conditional on the entire output, its probability is at most
\[
                     (1-\eta)^{pT/(2b)}.                            \tag{D6}
\]
Indeed retaining the exterior constraints and integrating over those interiors gives this bound. There are countably many cylinders and choices of intervals, so the argument holds on a single full-measure set.

Take a finite partition separating the two alternative interior paths, for instance individual cells for the finitely many sites of the two paths and a remainder cell. The projected bridge law also has largest atom strictly below one. For the projected-cylinder version of (D6), include the endpoint sites as singleton cells so that the selected endpoint events are fixed by the projected word and the output. The same proof applies with a possibly smaller \(\eta\).

For prefix distance \(e^{-\gamma j}\) at the first unequal nonnegative time \(j\), the conditional lower local dimension of the projected and full path measures is at least
\[
                      \frac{p\log(1/(1-\eta))}{2b\gamma}>0 .
\]
This follows by disintegration from (D6). The finite-partition conditional entropy rate is at least the same numerator divided by \(2b\), by Fatou applied to conditional cylinder information and subadditivity. One can also use a fixed block partition and charge the strictly positive conditional bridge entropy at each occurrence on that grid. On a reducible chain any one positive-mass class supplies a strictly positive entropy lower bound after conditioning on the class. The local dimension assertion is classwise.

Finally, for almost every output pick a compatible trajectory in the support of its conditional law with infinitely many disjoint occurrences. At each selected interval retain either of the two positive bridge alternatives. Every finite set of these substitutions preserves support by the bridge law. The full product belongs to the closed conditional support by taking limits, and gives an embedded binary Cantor space. The occurrences used here need not be detectable from the observations alone.

## 5. A uniform escape bound, including domains of negligible stationary mass

Return to the exact stationary spanning homogeneous experiment of dimension \(d\) in [HP](../dcet-fractals-chaos/homogeneous-precision.md). Neither this section nor §6 requires the spectral cuts in (D1). Let \(P_D\) be the transition killed upon leaving an arbitrary set \(D\) of \(N\) positive-mass sites. Then
\[
  1-r(P_D)\ge e^{-C N^{3/d}},\qquad
  \sup_{x\in D}\mathbb E_x T_{D^c}\le e^{C' N^{3/d}},\qquad
  \frac{\sum_{x\in D,y\notin D}\pi_xP_{xy}}{\pi(D)}
                        \ge e^{-C' N^{3/d}} .                      \tag{D7}
\]
All constants are independent of the placement, the transition probabilities and the mass of the domain.

For the first assertion, take any irreducible subblock attaining \(r=r(P_D)>0\), with positive Perron vector \(h\). Its stochastic transform \(Q_{xy}=P_{xy}h_y/(r h_x)\) has a stationary probability \(\sigma\). Use the same emission rules. On \(T\) ticks the joint relative entropy against the original model is
\[
                         D(\sigma\|\pi)+(T-1)\log(1/r).
\]
Indeed the logarithms of the endpoint Perron factors cancel in expectation. The output relative entropy is no larger.

Every stationary model of at most \(N\) sites has a word of length \(L\le C(1+N^{1/d})\) whose probability differs from the target by at least \(e^{-C N^{3/d}}\). This is the finite-rank word test in [HP, §1](../dcet-fractals-chaos/homogeneous-precision.md), obtained there by choosing polynomial degree just large enough to have more than \(N\) independent coordinates and comparing their Gram matrix. The relative entropy per tick of any stationary law with such a word difference \(\delta\) is at least \(c\delta^2/L^2\). To see this, the target empirical word fraction \(Z\) in a \(T\)-tick record, \(T\ge2L\), satisfies
\[
       \log\mathbb E\exp(u(Z-\mathbb E Z))\le C u^2L^2/T .
\]
The heat kernel has a common positive one-step minorant, also for the state augmented by its output. In the reveal martingale two possible continuations couple after bounded mean time. Each unmatched tick changes at most \(L\) windows, giving increment ranges \(O(L/T)\) and the stated bound. Apply the entropy variational inequality to \(u(Z-\mathbb EZ)\) in the competing law and optimize over real \(u\). This proves the per-tick estimate on taking the lower limit. The first bound of (D7) follows, including \(r=0\) by enlarging the constant.

For \(G=(I-P_D)^{-1}\), first hitting a site before counting visits gives \(G(x,y)\le G(y,y)\). Every row sum is thus bounded by \(\operatorname{tr}G\le N/(1-r)\), by the eigenvalue formula for the trace. This proves the exit estimate. Stationarity gives \(\pi|_D=(\pi|_{D^c})P_{D^c,D}G\), and incoming and outgoing fluxes agree. Summing proves the flux bound.

In dimension four the logarithm of the maximal mean residence time in **any** \(N\)-site trap is at most \(O(N^{3/4})\). Long-lived isolated finite approximations hidden behind still smaller access probabilities cannot evade this estimate.

## 6. Directed tapes and rare regions

Suppose a bounded real test \(g\) on the alphabet has conditional expectation a nonconstant centered heat eigenfunction \(f\), with \(Kf=\rho f\), \(0<\rho<1\). The first band provides such a test. Every finite hidden path satisfies
\[
             \Pr\{H_1=x_1,\ldots,H_T=x_T\}\le C e^{-cT}.            \tag{D8}
\]
This holds without spatial assumptions, any stationary entropy bound or (D1).

Indeed, condition on an arbitrary finite observed prefix. The next continuum hidden point has a density bounded below by the heat minimum, and the conditional covariance of the next two \(g\)-values is \(\rho\operatorname{Var}(f)\) under this predictive distribution, uniformly positive. By compactness of the finite probability simplex, the Hellinger affinity \(\sum\sqrt{p_i q_i}\) of this next-pair law with **any** product law is at most a fixed \(a<1\). Successively summing out the last pair bounds the affinity of the entire output law with any product law by \(a^{\lfloor T/2\rfloor}\). The product law conditioned on the prescribed hidden path enters the output mixture with weight equal to its path probability. The affinity is at least the square root of this weight. This proves (D8).

For bounded out-degree \(D_0\), let \(b(x)=1-\max_y P_{xy}\). There are \(\theta,c_1>0\) such that for any finite starting set \(F\),
\[
 \Pr\left\{H_0\in F,\quad T^{-1}\sum_{i=0}^{T-1}b(H_i)\le\theta\right\}
              \le C(1+|F|)e^{-c_1T}.                              \tag{D9}
\]
Pick one preferred maximum-probability successor per row. The number of nonpreferred choices differs from \(\sum b(H_i)\) by a bounded-increment martingale. Except with exponentially small probability, the displayed event has at most \(2\theta T\) nonpreferred choices. The possible paths from \(F\) then number at most
\[
          |F|\exp\{T[H_2(2\theta)+2\theta\log D_0]\}
\]
for small \(\theta\), where \(H_2\) is binary entropy in nats. Choose \(\theta\) so this exponent is below \(c\) from (D8), and sum the path bound. The same result holds for the stationary reverse if its out-degree is bounded.

**Consequence for the unresolved directed line.** With unit-separated placement, bounded jumps \(A\), and \(d=4\), take \(F\) to be a shell \(R\le |x|<2R\) and \(T=\lfloor R/(2A)\rfloor\). If \(b\) is uniformly below \(\theta\) beyond some radius, (D9) gives an exponentially small mass for every sufficiently distant shell. Summation contradicts the stationary tail lower bound \(\exp(-C R^{3/4})\) from [the directed null-word test](../dcet-fractals-chaos/directed.md). Thus neither the forward nor the reverse chain can be asymptotically deterministic, even if an infinite-entropy initial position were available as a source of output patterns. Equivalently, deterministic transport on remote stretches cannot be the sole source of the previously required persistent circulation. The same argument works in \(n\) placement coordinates whenever \(d>3n\).

There is also a geometric strengthening. On the line let \(Z=\{x:b(x)>\theta\}\). For all large \(R\), each interval of length \(2L\) disjoint from \(Z\) carries at most \(C(1+L)e^{-c_2 L}\) mass on its middle half, by taking \(T=\lfloor L/(2A)\rfloor\) in (D9) (take a slightly smaller integer at endpoints). If an annulus \(R\le |x|<2R\) contains a site \(x\) of mass \(\ge e^{-C_0R^{3/4}}\), then within \([x-R/2,x+R/2]\) **at least one side of \(x\)** has no interval of length \(K R^{3/4}\) disjoint from \(Z\), for \(K\) sufficiently large depending on \(C_0\). Otherwise choose the midpoints of two such intervals as cuts surrounding \(x\). The intervening domain contains \(O(R)\) sites. Its flux is at most \(C(1+KR^{3/4})e^{-c_3 K R^{3/4}}\) since jumps cross the cuts only in their middle halves. By (D7) its mass would be below that of \(x\). The stationary tail lower bound guarantees such sites in infinitely many dyadic annuli for a sufficiently large fixed \(C_0\), by summing the contrary estimates using linear packing. In particular these scales contain stretches of length \(R/2\) with at least \(c R^{1/4}\) genuinely branching sites. The assertion applies separately to each time orientation.

These restrictions do not decide existence on the directed line. In particular they allow a recurrent, irregular environment with persistent stochastic branching, nonzero circulation and substantial conditional ambiguity. The [directed construction](construction.md) addresses a different placement dimension.
