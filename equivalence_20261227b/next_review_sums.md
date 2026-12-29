# Independent review of the octave construction and time sums

**Verdict.** [NO](next_octaves.md) passes the audit. The conditional perturbations give one deterministic smooth source with the required packets at every sufficiently large dyadic scale. The proof yields the exponent \(r+1/3\) at every sufficiently large radius for all finite positive lists of rank \(r\), the exponent \(r+2/5\) on an unbounded sequence for every \(r\ge2\), and \(r+a/(2a+1)\) at every sufficiently large radius under the stated separation condition on \(a\) times.

For precision I would replace the phrase “algebraic independent-over-the-rationals times” by “real algebraic times linearly independent over \(\mathbb Q\)”. The number field argument uses this latter hypothesis. The hypotheses on a comparison in NO are those of [NR](next_ranks.md), including the complete cutoffs, which provide a stationary upper gap. The argument does not require commutation of the unobserved motions.

## 1. Uniform directional response

The Banach norm with weights \(e^{\log^2(2+\ell)}\) controls every fixed derivative order by the harmonic estimates in [NM](next_metric.md). A sufficiently small ball about a polynomial center therefore has the spectral isolation, patch and finite smooth bounds in [NG, Section 2](next_review_gevery.md). For the local phases only finitely many derivative orders are needed. They can be controlled uniformly by using a common smaller normal-coordinate patch.

In the fixed round \(L^2\) coordinates each group \(e^{itL_\rho}\) has a uniform norm bound for all real \(t\), since it is unitary for the corresponding weighted measure and the density bounds are uniform. The common operator domain is \(H^2\). Writing \(h_B=JB/4\), the difference of exponentials at \(t/h_B\) applied to \(a\) costs at most
\[
    C |t| h_B^{-1}\|\rho'-\rho\|_\infty \|L_\rho a\|_2
\]
by the mixed-product derivative and the identity \(L_{\rho'}-L_\rho=((\rho-\rho')/\rho')L_\rho\). The scalar shift of the generator is a unit phase. This proves (NO4) after Fourier integration. No derivative of the density perturbation enters this bound. The energy form on the spectral support gives (NO5).

For one antipodally paired packet the round \(H^2\) cost is \(O(B^2)\), and degree projection preserves that order. The uniform sup norm after projection follows from the argument of (NG4). More explicitly, \(\|L_0^3 U_i\|_2=O(B^6)\) for one packet, so the round degree tail above \(B^2\) has supremum bounded by
\[
                 O(B^6)\sum_{\ell>B^2}O(\ell^{1/2-6})
                                      =O(B^{-3}).
\]
Nonstationary integration and positivity of \(A_{\rho_0}/\rho_0\) on the patch give uniform lower bounds before normalization. The defect \(O(B)\) under \(L_{\rho_0}-k_i^2\) gives \(O(1/J)\) leakage from the middle half-window. The constants before choosing \(J\) use only \(B\le k_i\le5B/4\). This verifies (NO6).

The critical feature in (NO7) is the factor **\(|t|\)** in the remainder. Merely estimating it by \(O(\epsilon_B/B)\) would not give the claimed short bad intervals. For two points on a line through the random block, the difference of first eigenfunctions in \(H^2\) is \(O(|t|)\) by the uniform simple gap and the bound on \(w\). The difference of round gradient squares is \(O(|t|)\) in \(H^1\), hence gains \(B^{-1}\) after filtering. The variation of the filter on the baseline \(A_{\rho_b}\) is \(O(|t|/B)\) by (NO4) and the fixed smooth bounds. In the direct multiplication term the factor \(t\) is already outside. The coefficient \(A_{\rho_b}/\rho_b\) differs in \(L^2\) from its value at \(\rho_0\) by less than every inverse power of \(B\), and (NO4) applied to the background coefficient times \(w\) costs at most
\[
             C B\,\|\rho'-\rho_0\|_\infty=o(B^{-2}).
\]
Indeed the round \(L^2\) size \(O(\epsilon_B)\) and degree bound \(B^2\) give \(O(B^2\epsilon_B)\) in supremum. The \(O(t^2)\) terms are likewise absorbed. This proves uniformity of (NO7) between two arbitrarily close points of the chord, without any requirement that the baseline packet coefficient be small.

## 2. Conditional probabilities and full spectral prefixes

The dimension \(d_B\) of the real even polynomial block is \(O(B^4)\), whereas the number of possible round degrees is \(O(B^2)\). Cauchy–Schwarz over degrees gives the stated \(CB e^{\log^2(2+B^2)}\epsilon_B\) bound on the random displacement in the Banach norm. Its logarithm is at most \(-4\log^2 B+O(\log B)\), giving uniform absolute convergence and room to keep every conditioned background inside the chosen ball.

Conditioning on all blocks except the \(B\)-block fixes the background. Overlap of the harmonic subspaces for different blocks does not alter independence of the random variables on the product probability space. For this background and each packet choose any suitable unit \(w\). Along a line parallel to \(w\), (NO6)–(NO7) give separation of filtered outputs by at least \(c_0|t|/2\) for large \(B\). Two bad points must therefore have parameter distance at most \(4\epsilon_B B^{-8}/c_0\). Slicing the ball of radius \(\epsilon_B\) gives the conditional probability bound
\[
       C B^{-8}\frac{\operatorname{vol}(\mathbb B^{d_B-1})}
                       {\operatorname{vol}(\mathbb B^{d_B})}
                       \le C' B^{-8}\sqrt{d_B}=O(B^{-6}).
\]
The failure event is measurable by the filter and eigenfunction continuity. The bound is uniform over the fixed backgrounds, so one need not select \(w\) measurably as a function of the other random blocks. A union bound over \(O(B)\) packets gives \(O(B^{-5})\) per octave. Summability and the first Borel–Cantelli argument suffice. The events at different octaves need not be independent.

On a successful window, norm equivalence, \(0\le\psi\le1\) and its support give a lower bound \(c\epsilon_B B^{-8}\) on the projection of \(A_\rho\). The square identity loses at most a further factor \(O(B^2)\). Probability normalization costs a fixed bounded factor, and \(c\epsilon_B B^{-10}>e^{-9\log^2 B}\) for sufficiently large \(B\). Thus (NO8) holds on one almost-sure event.

The separate argument for simplicity and nonvanishing is necessary and valid. On a fixed spectral chart with a stable rank-\(k\) even projection one may use the Gram determinant of the \(k\) vectors in NO. The operators \(L_\rho^j\Pi\) on that chart can be written by the same finite contour with the additional polynomial factor \(z^j\). The generalized resolvent is \((L_0-z\rho)^{-1}\rho\) up to the contour sign convention, so all required finite-direction derivatives are continuous in the background by the local inverse series. The Vandermonde determinant handles both multiple levels and zero coefficients. The density argument in [the smooth review](next_review_metric.md) also works in this Banach space since finite even polynomials are dense and the compact variation argument differentiates in those directions only.

At a zero, choose a nearby nonzero determinant in the chart, approximating its displacement by a finite even polynomial. Analyticity on the resulting short segment provides a nonzero directional derivative of some finite order at the zero. Shrink to an open set where that derivative stays nonzero. Within a fixed random block containing this polynomial direction, each conditioned line has isolated zeros in that open set, hence a zero-length section. The possible smallness of the block radius does not affect this conclusion. Countable subcovers follow from separability of the weighted space. Conditioning and Fubini therefore give probability zero for the exceptional prefixes. This justifies using both almost-sure properties of a single realization before choosing the time list.

## 3. Exponential interpolation and arithmetic separation

The \(k=m_B\asymp B\) second-factor test windows have gaps \(\gtrsim B\) after the fixed rescaling. Total spectral counting through energy \(O(B^2)\) on the surface is \(O(B^2)\), so at least one even coefficient per window has modulus \(\ge c B^{-1} e^{-9\log^2 B}\). Simplicity in that parity subspace gives the claimed individual lines.

Take the \(k\)-by-\(k\) exponential matrix at those energies and the chosen sums. The normalized determinant comparison in [JI](five_joint_filters.md) uses only interlacing displacement bounded by \(O(B^2)\) and maximum time \(O(T)\). Thus the ratio of each deleted normalized determinant to the original costs \(e^{O(TB^2)}\). Restoring the ordinary cofactor products gives a logarithmic cost at most
\[
       O(k\log k)+O(kT^{a+1})+O(TB^2)
                         =O(TB^2)
\]
since \(k\asymp B\asymp T^a\). This estimate uses the product of **\(k-1\)** time gaps in each inverse entry. The determinant itself would involve order \(k^2\) gaps and would give the wrong cost if used without the deleted-minor comparison. The square-coefficient and coefficient one-norm losses are absorbed. This proves \(\dim W_B=k\) and the inverse bound used after (NO8).

For a sublist of \(a\) independent times, all sums with coefficients in \([1,T]\) are distinct, and every difference has coefficients of size at most \(T\). There are \(T^a\ge B\ge k\) such sums for \(T=\lceil B^{1/a}\rceil\). The hypothesis of (NO3) thus suffices. For \(a=1\) the nonzero spacing is at least the single time. A finite irrationality exponent of a ratio gives polynomial separation, by applying the rational-approximation lower bound to the second coefficient as denominator and treating bounded denominators separately. For real algebraic times linearly independent over \(\mathbb Q\), multiply by one fixed denominator making them algebraic integers in a common field. A nonzero form has nonzero integer norm and each remaining conjugate is \(O(T)\), which again gives polynomial separation.

For any irrational ratio, reduced approximants with error at most \(q^{-2}\) exist at unbounded denominators. The chosen dyadic \(B\) satisfies \(q^2/32<B\le q^2/16\), so \(T=\lceil\sqrt B\rceil\le q/4+1\). For a nonzero second-index difference \(v\) one has \(0<|v|<q/2\) and \(\operatorname{dist}(vp/q,\mathbb Z)\ge1/q\), giving
\[
           |u+v\xi|\ge 1/q-|v|/q^2\ge1/(2q).
\]
If \(v=0\), the first coefficient is a nonzero integer. This supplies (NO2) on an unbounded sequence. There is no claim of bounded consecutive ratios of these good scales for arbitrary irrational pairs.

## 4. Growth exponents and dependence on the comparison

The actual input formula on \(W_B\), writing \(\psi=\sum_j d_j e^{-s_j L_2}h^2\), is
\[
 U(f\otimes\psi)=\sum_j d_j e^{s_j\lambda_f}
          P_{\alpha_j}\big(\widetilde{f\otimes h}\,
                             \widetilde{1\otimes h}\big).
\]
Here \(\alpha_j\) is any chosen word of time \(s_j\). The factor \(e^{s_j\lambda_f}\) costs \(e^{O(T)}\), absorbed by the inverse bound. Stochastic contraction supplies the uniform supremum estimate. The smooth high tail in the second factor is \(O(e^{-t_{\min} B^4+CTB^2})\), negligible since \(T=O(B)\). The gap from the complete cutoff and the bounded central multiplier give truncation error \(O(e^{-cD})\) on the whole input space after choosing \(D=\lceil C_2 T B^2\rceil\) with large fixed \(C_2\).

For the dyadic output scale \(Q\asymp B^{4r+6}\), \(m_Q\asymp Q\) dominates \(\binom{D+r}{r}=O_r(B^{3r})\). Its first-factor intervals remain ordered and disjoint after adding second-factor energies through \(B^4\). The logarithmic cost \(9\log^2 Q=O_r(\log^2 B)=o(D)\) means the truncation error is negligible on every tested projection. The true map is \(f\otimes\psi\mapsto f^2\otimes\psi\), so each test is a scalar times a near isometry by the second-factor high tail. The variation bound in [NG, Section 6](next_review_gevery.md) is independent of the growing input dimension. It counts the distinct exponential rates of the translates using all \(r\) independent times. No quantitative arithmetic on those additional translates is needed. A common zero discards at most one disjoint window, and the Gaussian variation bound leaves a zero-free window with \(o(1)\) total variation. Summation by parts then contradicts the least singular value bound as in NM.

Consequently the forced number of independent translates is \(k\binom{D+r}{r}\). Since \(D\asymp B^{2+1/a}\), one has \(k\asymp D^{a/(2a+1)}\). The factor two in the radius of (NO9) changes only constants. For lists satisfying the stated all-scale separation, successive dyadic \(B\)'s give \(D\)'s with bounded ratios. Monotonicity extends the inequality to every sufficiently large radius. This gives \(r+1/3\) for all lists and \(r+2/5\) wherever the two-time arithmetic is available at all scales. The selected-subsequence statement for a general irrational pair retains the same exponent along those radii only.

Finally take \(N=B\) in the wider tests of [NR](next_ranks.md). Their upper energy edge is at most \((1.4+o(1))B^2\), below the final narrow-window center \((25/16+o(1))B^2\), and their first lower edge is \(B^2+3B^{11/6}/10\). Their widths dominate the narrow center spacing \(O(JB)\), with \(J\) fixed. Each contains a full (NO8) interval. Since \(\log^2 B=o(B^{1/(24r)})\) for each fixed \(r\), all the required NR packet properties follow on the same density. Thus the lower estimates apply to one fixed target simultaneously for the stated time lists, with constants and any approximant subsequence allowed to depend on the list. The integer minimum uses the separate upper construction of NR. This review concerns the octave and lower-bound arguments.
