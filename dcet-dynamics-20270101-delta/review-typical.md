# What a single typical fiber determines without an address dictionary

The block construction and converse in [F8–F14](review-multifractal.md) work. They imply a level-two large-deviation law and two inverse results. The set of feasible empirical laws alone recovers the one-sided shift and geometric potential up to a coboundary. A different experiment uses no supplied empirical laws. One bit for each ternary clopen perturbation of a single fiber's metric recovers the shift. Relative dimension values at the very same amplitude recover the geometric potential and the missing absolute scale.

Throughout use the sufficiently weak window of F, a prescribed chart \(q\) and one length-typical \(y\in K_q\). Use the binary one-sided full shift \((X,T)\), denoting the entropy, potentials and excess by
\[
 B(\rho)=h_\rho(T)+\rho(\phi),\qquad U=\psi-\phi,\qquad
 u(\rho)=\rho(U),\qquad
 \mathcal A=\{\rho\in\mathcal M_T:B(\rho)\ge0\}.
\]
Here \(\rho(g)=\int g\,d\rho\). Results about occupied words and support dimension require \(P(\phi)>0\), equivalently \(S>1\) in F. Assertions using the actual posterior \(\pi_y\) assume the stronger \(B(\nu)>0\). All simultaneous null-set statements below refer to a fixed chart.

## 1. Independent checks on the block argument

* The finite-memory transition test in (F3) has pressure zero even when some memory blocks have zero mass under the target law. The added positive pseudocount makes every row stochastic and the initial memory contributes only a bounded factor at a fixed memory length. For the upper obstruction only the length integral with \(s=0\) is needed, so it applies even when the actual posterior projection is singular. At \(s=-d,P\), the signs of the resulting residual-density bounds in (F2) agree with the minus sign for that density in posterior log loss.
* In an independent block law of length \(l\), an arbitrary length-\(n\) word leaves at most \(2l\) digits outside the counted full blocks, giving the required uniform mass exponent with an \(l\)-dependent prefactor. For a segment conditional on both ends one loses at most the two partial blocks, with finite positive likelihood-ratio bounds by full support. In [B3–B7](bridges.md), align the free halves with complete blocks and retain full buffers. The left half is read backwards, for which the reversed block product gives exactly the same mass estimate. The fixed ends and cut can each be adjusted by \(O(l)\) before invoking the Fourier estimates, since the frequency tends to infinity with \(l\) fixed and the exponent comparisons have strict slack.
* At common prefix length \(n=kl+t\), write the word as full blocks followed by a \(t\)-prefix. Reversal puts the reversed partial prefix first, then the reversed full blocks in reverse order. Sampling these from the partial marginal and the independent reversed block law gives exactly the original word probability. Conditional on that new cylinder the remaining history is fresh. Hence the pair's squared word probability divided by the history-cylinder probability leaves **one** word probability, with no reciprocal history-density factor. Both true future likelihood ratios are bounded, depending only on the split block. They are fixed functions of the futures given the long history prefix used in freezing. This is enough for the signed short-prefix estimate of [FC10](fixed-chart.md). For long prefixes the common-word constraint is removed only after using its small mass-to-width bound. The fixed number of phases costs no exponent.
* At whole-block stopping depths, the future is exactly fresh. The width overshoot is bounded in logarithmic scale by a constant depending on \(l\); the reverse cylinders have bounded overlap for that same reason and the reversal comparison of minor widths. The good-word deviation estimate follows by bounded differences on the independent blocks, with one constant per changed block of fixed length. The uniform \(L^p\) and fractional \(L^1\) estimates pass through these changes. In [M4–M7](multifractal.md), use centers on block boundaries, fixed-test depth a large multiple of \(l\), and a positive test threshold chosen below the uniform overlap of the two normalized densities. The original numerical thresholds from the near-identical family are not required. Nested tests may still run through all integer depths. The testing law is Gibbs. This yields the asserted negative moment after [I8](interior.md).
* A nonergodic target is first replaced by an independent sequence of long words sampled from its finite marginal. Only this auxiliary sequence is conditioned on a typical information band. Thus the approximation never assumes pointwise information convergence to the mean entropy under the nonergodic target. Strict surplus is created by mixing a small amount of a strict-surplus law before the approximation. For the support-only assertion use \(\mu_S\) there.
* In (F10) the accumulated segment length need not be the same at every node. At each node the next cut is fixed before sampling that segment and is chosen at a block boundary. Conditional readiness of the following segment tends to one by disintegration and summability. Intersection with the current ready event therefore costs at most a factor two in every prefix probability. The square-root cutoff is negligible relative to the **previous** segment, even when the next segment is arbitrarily longer. For upper posterior loss during the short uncontrolled part, monotonicity bounds it by the segment loss at the cutoff. The charts used by all realizations are among the countably many finite-prefix charts. The countable full-measure event can therefore precede the uncountable choice of a target law or compact connected target family.
* For the upper bound on a prescribed limit set, the Hausdorff test needs one near-minimizing law and infinitely many visits to its neighborhood. The packing test uses a finite cover and eventual residence. This avoids any continuity assumption on entropy along the family. In (F12) the minimax argument uses upper semicontinuity of \(B\) and strictly positive multiplier \(k\), ensuring attainment and the slope limits even with nonunique maximizers. The moment input at negative orders does not settle an extension beyond the stated inverse-moment range.

These checks concern the modifications to the geometric and Fourier estimates in B, FC and M, taking the original estimates there as input.

## 2. A conditioned level-two law

Let \(\mathcal W_n(y)\) be all length-\(n\) cylinders whose images meet the exact reading. For each such word choose any continuation \(z_w\), and let \(e_w=n^{-1}\sum_{j<n}\delta_{T^j z_w}\). With a continuous potential \(V\), consider
\[
   Z_n(E)=\sum_{\substack{w\in\mathcal W_n(y)\\e_w\in E}}
                   \pi_y[w]^r\exp(n e_w(V)).
\]
At \(r=0\) the weight before the exponential is one, including in the support-only setting where no posterior is used. Let \(d>0,p_c>1\) be the negative-moment margin and second pressure root of F.

**Theorem TL.** Almost surely, simultaneously over continuous \(V\), \(-d<r\le p_c\) and the indicated sets,
\[
 \begin{aligned}
 \limsup_n n^{-1}\log Z_n(C)
    &\le \sup_{\rho\in C\cap\mathcal A}
                [B(\rho)+r u(\rho)+\rho(V)] &&(C\text{ closed}),\\
 \liminf_n n^{-1}\log Z_n(O)
    &\ge \sup_{\rho\in O\cap\mathcal A}
                [B(\rho)+r u(\rho)+\rho(V)] &&(O\text{ open}).
 \end{aligned}                                                    \tag{TL1}
\]
Use \(-\infty\) for an empty supremum. Thus the total log partition sum per sign converges to the unconstrained-in-\(E\) maximum \(P_{r,V}^*\) over \(\mathcal A\). Normalizing the weights gives a large-deviation principle at speed \(n\) with good rate function
\[
  I_{r,V}(\rho)=
  \begin{cases}
     P_{r,V}^*-B(\rho)-r u(\rho)-\rho(V),&\rho\in\mathcal A,\\
     +\infty,&\text{otherwise}.
  \end{cases}
\]
The value \(p_c\) is included without an endpoint density moment. In the full support-only range the theorem holds for \(r=0\).

**Proof.** For every locally constant test \(G\) from the countable family, (F3) and (M11) give
\[
 \sum_w\pi_y[w]^r
       \exp n\big(e_w(G-\phi-rU)-P(G)\big)\le e^{o(n)}
                                                                    \tag{TL2}
\]
for rational \(-d<r<p_c\). The bound \(\sup_w|\log\pi_y[w]|=O_y(n)\) then passes (TL2) to all stated orders including \(p_c\), by first fixing an approximating rational order and then letting it approach the desired order. At zero the argument is just (F3) with \(s=0\). Changing a continuation costs \(o(n)\) uniformly in words for each continuous test.

For any feasible \(\rho\), choose \(G\) with \(\rho(G)-P(G)>-h_\rho-\epsilon\), using the conditional entropy approximation in F. In a sufficiently small open neighborhood of \(\rho\), (TL2) bounds the weighted sum with \(V\) by
\[
             \exp n[B(\rho)+r u(\rho)+\rho(V)+2\epsilon+o(1)] .
\]
All possible empirical limits belong to \(\mathcal A\) by (F2) and its support-only version. Thus for closed \(C\) a finite collection of these neighborhoods covering \(C\cap\mathcal A\) suffices for every large depth. This gives the first inequality.

For the reverse, take any \(\rho\in O\cap\mathcal A\). The singleton construction in F supplies a probability \(\zeta\) on generic codes for \(\rho\) in the fiber with lower local dimension at least \(B(\rho)\) for unit cost, and, when needed, posterior loss per sign tending to \(-u(\rho)\). At all large depths a mass at least one half satisfies the neighborhood, potential and loss comparisons within any fixed slack, as well as \(\zeta[w]\le e^{-n(B(\rho)-\epsilon)}\). Use a smaller neighborhood whose closure is inside \(O\) so arbitrary continuations preserve membership eventually. Counting the required words gives the lower exponent \(B(\rho)+r u(\rho)+\rho(V)-O_r(\epsilon)\), for either sign of the power. Compactness and upper semicontinuity of entropy give the good rate function.

## 3. The feasible set alone

Suppose the state space is supplied as an abstract Cantor space known to carry a one-sided full shift on a finite alphabet of at least two symbols, without specifying which map or which symbol cylinders. All identifications here are by homeomorphisms, equivalently by the unital real function algebra. First suppose the observed datum is \(\mathcal A\) as a subset of probability measures. It can be supplied as the set of limits of convergent empirical sequences on the single fiber by (F8), or as the finite-rate domain in TL. It contains less information than the numerical rate function.

**Theorem TA.** The feasible set determines the shift and the integrals of \(\phi\) on every invariant probability. If the posterior log rates at its zero-excess laws are also known, it determines the integrals of \(\psi\) as well. Only the support hypothesis \(P(\phi)>0\) is needed for the first conclusion, with strictly negative periodic averages of \(\phi\) as in the contracting model.

First recover the whole invariant simplex as the set of probabilities \(\eta\) such that
\[
       (1-t)\rho+t\eta\in\mathcal A
       \quad\text{for some }\rho\in\mathcal A,\quad 0<t\le1.
\]
Necessity follows by choosing a strict-surplus \(\rho\), and sufficiency follows by linearity of invariance. The simplex determines the one-sided full shift. Indeed its invariant point masses identify the fixed points and hence the alphabet size. The two-predecessor and incoming-edge argument of [O, §§2–3](single-state.md) applies to any two full shifts with this simplex. For clarity, over a fixed point take a point at positive depth in its backward tree. Two infinite histories entering that point through distinct predecessors and with eventually constant past equal to the chosen fixed symbol are disjoint before the point. Both closed histories are approximable by periodic cycles by repeating the finite excursion padded by the fixed symbol. Periodic containment puts the competing image in their intersection, the forward orbit. It cannot stay at the original point since that would add an invariant point mass. All first-depth points must go to the root, filling its available preimages along with the root itself. Inducting on depth fills the slots at each previous level with exactly their actual children. The union is dense. This identifies the map, so invariant entropies are now known.

Select \(\rho_0\in\mathcal A\) such that every invariant law can be mixed into it in some positive amount while remaining feasible. This is exactly \(B(\rho_0)>0\) by affinity and a negative periodic test. For every periodic probability \(\theta\), set
\[
 t_\theta=\max\{t\in[0,1]:(1-t)\rho_0+t\theta\in\mathcal A\},
 \qquad
             R_\theta=\frac{1-t_\theta}{t_\theta}.
\]
Then \(0<t_\theta<1\) and \(R_\theta=-\theta(\phi)/B(\rho_0)\). Periodic measures are dense in the invariant simplex of the full shift. One direct proof concatenates many equal-length words chosen to approximate the distribution of long words, and repeats the concatenation. The fraction of fixed test windows crossing joins tends to zero as the word length grows. Thus \(R\) extends uniquely by continuity and
\[
          B(\rho_0)=\frac{h_{\rho_0}}{1+R_{\rho_0}},\qquad
                      \eta(\phi)=-B(\rho_0)R_\eta.
\]
For \(\gamma_\theta=(1-t_\theta)\rho_0+t_\theta\theta\), (F2) and (F8) give posterior log loss per symbol exactly \(-u(\gamma_\theta)\) on every generic code for that law. Taking periodic \(\theta\to\rho_0\) recovers \(u(\rho_0)\) by continuity, then solving the affine identity recovers \(u(\theta)\) for all periodic laws. This proves TA.

## 4. Boolean probes and uncalibrated dimensions

One can remove the supplied empirical-law set entirely. The experiment in this section retains the clopen algebra of the **ambient** Cantor state space and lets the observer name a cost on it. The unknown shift is used inside the experiment in forming the cumulative cylinder costs of F. No names of the observed codes, chart, reading, or probabilities are needed for the support version. The answers are exact.

Use a single fixed \(0<\delta<1\) and costs \(\Lambda=1+\delta g\), where \(g\) ranges over continuous functions taking values in \(\{-1,0,1\}\). This is a countable family. Write \(D_0(\Lambda)\) for the Hausdorff dimension of the fixed fiber in this metric. Alternatively fix \(0<r<1\) and use
\[
                    D_r(\Lambda)=-\tau_{\rm post}(r;\Lambda).
\]
Here the subscript denotes a power order in this section only, and does not mean the dimension of a slope level in M. Set \(V_r=\phi+rU\) for either option, with \(V_0=\phi\).

**Theorem TB.** The following single bit per ternary probe determines the full shift up to the given identification:
\[
        \frac1{D_r(1+\delta g)}+\frac1{D_r(1-\delta g)}
                    \stackrel{?}{=}\frac2{D_r(1)} .             \tag{TB1}
\]
Relative values \(D_r(1+\delta g)/D_r(1)\) alone determine, in addition, the missing absolute scale \(D_r(1)\) and the Hölder potential \(V_r\) up to a continuous coboundary. Thus two distinct orders in \([0,1)\) recover both potentials and the actual stationary sign law in the strict regime. In the weak cosine family **order zero alone** suffices for both parameters and the stationary law, by §5 below. If the common amplitude \(\delta\) is unknown it follows from the constant probe \(g=1\).

### 4.1. The root and its flat directions

For these orders
\[
     D_r(\Lambda)=\max_{\rho\in\mathcal M_T}
            \frac{h_\rho+\rho(V_r)}{\rho(\Lambda)}>0,
                   \qquad P(V_r-D_r(\Lambda)\Lambda)=0 .          \tag{TB2}
\]
At zero use (F8)–(F9), or the occupied-word pressure bound and singleton construction. Explicitly the generic set of each feasible law supplies the lower bound. For the upper bound use the finite-cover argument of F §5.5 on the whole compact \(\mathcal A\), since every word-limit law lies there. The maximum is positive by \(P(\phi)>0\). For positive \(r<1\), (F12) gives the constrained maximum. The constraint can be dropped: \(B+u=h_\rho+\rho(\psi)\le0\), so \(B+ru=(1-r)B+r(B+u)\) cannot be positive outside \(\mathcal A\). Testing \(\nu\) gives \((1-r)B(\nu)>0\) in the numerator.

The reciprocal in (TB2) is a minimum of linear cost averages over the laws with positive numerator. If (TB1) holds, the minimizer for the center \(1\) must minimize at both endpoints, since each endpoint value is at most the linear value for this one law. This common law is Gibbs for \(V_r-D_r(1)\) and \(V_r-D_r(1+\delta g)(1+\delta g)\), both of pressure zero. Comparing its probabilities on repeated periodic words shows that \(g\) has one common average on every periodic orbit. Conversely if it does, density gives one common average on all invariant probabilities and (TB1) follows. The Gibbs argument works because clopen functions on the full shift are locally constant. A clopen function in a homeomorphically changed presentation is still locally constant in shift coordinates.

Call the tests giving equality flat. Declare points indistinguishable if all flat tests take the same values on them. All fixed points are indistinguishable by the periodic criterion. The tests
\[
                            1_C-1_C\circ T
\]
for clopen \(C\) are among the flat ternary functions, whether or not the observer recognizes them individually. Thus for two indistinguishable points \(x,y\) one has \(\delta_x-\delta_{Tx}=\delta_y-\delta_{Ty}\) by testing all clopens. Distinct such points must both be fixed. There is therefore exactly one nonsingleton class, the fixed-point set. For each flat test read its common average at any point of this class. The probabilities with exactly these integrals for every flat test are precisely the invariant simplex, again using the displayed coboundaries. Apply the first paragraph of TA. This proves the Boolean assertion.

### 4.2. Recovering numerical scale without derivatives or analytic continuation

Write \(V=V_r\), \(D=P(V)>0\) and \(\mu\) for the equilibrium probability of \(V\). For a clopen \(E\) put
\[
      D_E=D_r(1+\delta 1_E),\qquad d_E=D_E/D.
\]
Only \(d_E\) is supplied. Let \(E\) be a union of cylinders of a common length \(l\ge1\). There are constants independent of \(l,E\) such that
\[
               c\,\mu(E)/l\le 1-d_E\le C\,\mu(E).               \tag{TB3}
\]
Indeed \(D/(1+\delta)\le D_E\le D\), and
\[
             D_E=P(V-\delta D_E1_E).
\]
Testing \(\mu\) gives the upper bound on the loss. For the lower bound the pressure difference is
\[
 D_E-D=\lim_{n\to\infty}\frac1n\log
       \int\exp\left(-\delta D_E\sum_{i<n}1_E(T^ix)\right)d\mu(x).
\]
This follows by the Gibbs estimate applied to length-\(n\) partition sums, with bounded distortion for the fixed locally constant perturbation. Keep only the hits at multiples of \(l\), increasing the integrand. The conditional probability of a hit at each such trial given the preceding complete blocks is at least \(c_0\mu(E)\), by the Gibbs lower product bound on concatenations. Hence the expectation is at most
\[
       [1-c_0(1-e^{-\delta D/(1+\delta)})\mu(E)]^{\lfloor n/l\rfloor}.
\]
Taking log rates proves (TB3). No mixing rate for shrinking targets is used.

For a periodic point \(x\), choose a sufficiently fine finite clopen partition \(\mathcal P\) and let \(E_n\) be its orbit-name atom at \(x\) for times \(0,\ldots,n-1\), now using the recovered map. Fineness here only requires refining the initial-symbol partition in some shift presentation. Any sequence of partitions of mesh tending to zero eventually suffices. If \(\mathcal P\) uses at most \(l_0\) initial symbols, the atom lies between the ordinary length-\(n\) cylinder and its length-\(n+l_0\) refinement containing \(x\). Gibbs and (TB3) give
\[
       \lim_{n\to\infty}\frac1n\log(1-d_{E_n})
                       =\rho_x(V)-D,                            \tag{TB4}
\]
where \(\rho_x\) is its uniform orbit law. These numbers determine the continuous affine integral functional of \(\widetilde V=V-D\) on all invariant probabilities by periodic density.

Choose a clopen \(E\) separating two fixed points. The function
\[
       t\longmapsto P(\widetilde V-\delta d_E t1_E)+t(1-d_E)
                                                                    \tag{TB5}
\]
is now determined by the variational principle from the recovered dynamics and integrals. It vanishes at zero and at \(t=D\). It is strictly convex: equality on a nontrivial chord would make a midpoint equilibrium law Gibbs at both endpoints, forcing all periodic averages of \(1_E\) to coincide. Thus \(D\) is its unique positive zero. This recovers the absolute scale.

For completeness, equal periodic averages of Hölder potentials identify them up to a Hölder coboundary. On a dense forward orbit define a transfer function by the partial sums of their difference. If two tails at distance \(k\) in time agree through \(l\) symbols, the earlier tail agrees with the periodic repetition of the intervening word through \(k+l\) symbols. The corresponding \(k\)-sum is bounded by \(C\theta^l\) by summing variations and using the zero periodic sum. Hence the transfer extends Hölder continuously and gives the required coboundary. A homeomorphism intertwining two full shifts has finite symbolic anticipation in each direction by compactness applied to the first symbol, so it preserves Hölder regularity. This completes TB.

## 5. The weak cosine model even identifies an unreported power order

Use \(b\) for the heat multiplier near \(1/2\), \(e=\epsilon^2>0\) for the squared strength, and \(r\in[0,1)\) for the power order of the supplied response in §4. An order-zero support response requires only \(S>1\); positive orders here still require the strict actual excess. A still smaller common weak window is allowed.

**Theorem TC.** The relative ternary responses in TB identify \((b,\epsilon,r)\) even when the **single** order \(r\) is not reported. They determine the actual stationary sign law, its entropy and the forecast dynamics, up to the global binary symbol convention. The recovered shift and invariant integrals suffice. Neither the chart nor the sampled level is determined by these responses, which are the same for almost every level of each prescribed chart.

To clarify the absence of an address dictionary, one may choose any conjugacy of the recovered system to the binary one-sided shift. Two such conjugacies differ only by a simultaneous symbol permutation. Here is a proof. A commuting homeomorphism has finite anticipation by continuity of its first output symbol. On the two possible predecessors of every fixed tail it acts bijectively, so its rule has the form
\[
              y_i=x_i\oplus f(x_{i+1},\ldots,x_{i+m})
\]
in binary coordinates, with \(m\) minimal. The inverse has the same form with rule \(g\) and length \(l\). If \(m,l>0\), prescribe \(x_{l+1},\ldots,x_{l+m-1}\) so varying \(x_{l+m}\) changes \(y_l\). Choose \(x_{l-1},\ldots,x_1\) backwards to make \(y_1,\ldots,y_{l-1}\) a witness for essential dependence of \(g\) on its last argument, taking \(x_l\) arbitrary before doing so. These earlier outputs and \(y_0\) are unaffected by changing \(x_{l+m}\). Thus the inverse rule for \(x_0\) would change, a contradiction. If either anticipation is zero both maps are symbol permutations.

For \(j=1,2,3,4\) let \(\rho_j\) be the stationary law formed by drawing independent successive blocks of \(j\) fair signs, writing each block **twice** in succession, and averaging the \(2j\) phases. Its lag-\(k\) correlation for \(k\ge1\) is \(1/2\) when \(k=j\), zero otherwise. Let \(\rho_0\) be the independent fair law. These are invariant probes, regardless of their feasibility as generic laws on the observed fiber. Their definition is unchanged by exchanging the two signs.

By (TB4) and periodic density we know
\[
                   Z_j=2(\rho_j-\rho_0)(V_r)
\]
even before restoring the additive pressure constant. The analytic geometric and log-ratio expansions in [the periodic inverse and (F11)](review-fiber.md) give
\[
 Z_j=e\left[\frac{1-r}{2} b^{3j}+(3r-2)b^j\right]+O(e^2).
                                                                  \tag{TC1}
\]
Indeed the lag coefficient of \(\phi\) is \(b^{3j}/2-2b^j\), and that of \(U\) is \(3b^j-b^{3j}/2\). Constant and coboundary terms vanish on these differences. The remainder is analytic in \(b,e\) and affine in \(r\), including the extension to \(r=1\).

Write \(v(x)=(x,x^2,x^3,x^4)\) and
\[
         a(b,r)=\tfrac{1-r}{2}v(b^3)+(3r-2)v(b).
\]
The two coefficients never vanish simultaneously, so this vector stays away from zero in a compact neighborhood of \(b=1/2,\ 0\le r\le1\). The projective direction \(a/\|a\|\) at \(b=1/2\) determines \(r\), since the coefficient pair and its derivative in \(r\) have determinant \(1/2\). Its derivatives with respect to \(b,r\) are linearly independent after normalization. Indeed
\[
                 v(b),\quad v(b^3),\quad v'(b),\quad v'(b^3)
\]
are independent: a linear functional annihilating them gives a polynomial of degree at most four vanishing at zero and to order at least two at both distinct nonzero arguments. Thus it is identically zero. The \(b\)-derivative has a nonzero component in the last two directions, whereas \(a\) and its \(r\)-derivative span the first two.

For the vector \(Z=(Z_j)_{j=1}^4\) consider
\[
             \left(\frac{Z}{\|Z\|},\ \|Z\|\right)
       =\left(\frac{Z/e}{\|Z/e\|},\ e\|Z/e\|\right).
\]
The right-hand side extends smoothly through \(e=0\). There it separates the points of the compact central line \(b=1/2,\ 0\le r\le1\), and its derivative has rank three by the last coordinate and the preceding two-dimensional rank. It is therefore injective on a uniform sufficiently small neighborhood of this line within the parameter domain. Otherwise two sequences of distinct, equal-image points approaching the line would have subsequences limiting to the same line point, contradicting local injectivity by a nonsingular minor there. This proves TC. With known order zero one can instead use just the two periodic rates in [§2 of the original inverse](review-fiber.md).

**Scope.** The ternary probes retain the ambient clopen algebra and the rule for changing the metric. They do not require displaying the unknown shift, its names on the fiber or its transition graph. This differs from observing a bare metric probability space with no available change of cost. The exact bit test and the logarithms of exponentially small changes in (TB4) are not claims of numerical stability.
