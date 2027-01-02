# Decoding a single prescribed forecast at criticality

Assume the sufficiently weak positive cosine experiment of the January edition at \(h=\chi\). Write \(v^2>0\) for the asymptotic variance of \(\psi-\phi\). We use the [entropy transfer estimates](critical-tangents.md), the [record and endpoint tests](review-one-reading.md), and the [endpoint synchronization proof](one-reading.md). Here a prescribed initial chart \(q\) can be finite, infinite or empty. The input is the actual stationary sign law \(\nu\).

**Theorem CR.** The single signed scalar \(Y=T_q(x)\) has an almost-sure inverse at every sufficiently weak critical strength, for every prescribed \(q\). In particular the actual next-plus probability determines the sampled sign history almost surely at the critical curve.

Together with [Theorem O+](one-reading.md) and [FC14](fixed-chart.md), this gives a sharp criterion throughout the sufficiently weak cosine window. For each prescribed chart, measured history recovery from the scalar alone holds exactly when \(h\le\chi\). At equality the projected law is singular of dimension one, and the critical support is a full interval. Intersecting the full-measure inverse domain with its countably many shift preimages gives the measurable realization of deletion on the scalar. Section 6 also proves vanishing finite-resolution error for every sublinear requested block length.

The large rise used to select samples is observable from \(Y\) alone. Its Gaussian cost agrees to leading order with that of an increase of the conditional density given a long prefix. Consequently both putative histories have very little additional local information at the scales responsible for the rise. The same scales lie close to genuine record times on both inputs. Their number is of order \(K\sqrt N\) on an event of probability roughly \(\exp(-C K^2)\). Exceptional probabilities \(o_N(1)\) are harmless at each fixed \(K\). An expected exceptional count \(o_J(1)\sqrt N\) alone would not suffice uniformly in \(K\).

## 1. A common, infrequent increase

Suppose inversion fails. There exists a probability on pairs \(x,x'\) of equal output with a fixed finite first-disagreement bound and both marginals dominated by \(C\nu\). Indeed take the common part of the two projected restrictions to incompatible words whose posteriors are simultaneously positive on a set of positive mass, normalize, and lift conditionally within each word. Call this coupling \(\mathbb P\). The one-sample probabilities in scalar likelihoods always use the original \(\nu\). Attach genuine infinite pasts by the stationary conditional kernels, preserving domination by \(C\widehat\nu\) for each marginal separately.

For \(n\ge0\) set
\[
 P_n=\nu[x|_n],\qquad W_n=W_{x|_n}(q),\qquad
 R_n=\log(P_n/W_n)
\]
and use primes on the other path. The difference between \(R_n\) and \(S_n(\psi-\phi)\) is bounded. A forward martingale \(S_n^*\) adapted to the actual two-sided history through the first \(n\) signs stays within bounded distance of \(R_n\) by [January C17–C18](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md), shifting the start index by one. Its increments are bounded and conditional block variance over a fixed number of steps is uniformly bounded below.

Fix
\[
                  k=0.6,\qquad a=0.75,\qquad b=0.9,\qquad
                  m=\lfloor kN\rfloor .
\]
Thus \(k<a<b\), \(k>(\chi/\chi_2)b\), and in the weak window the elementary chart forgetting error \(0.52^m\) is negligible even compared with \(0.49^{N-m}\). Let \(Y_j\) be the containing dyadic cell of \(Y\) at mesh \(2^{-j}\). Write
\[
 \begin{split}
     d_j&=j\log2+\log\Pr(Y_j),\\
     d_j^m&=j\log2+\log\Pr(Y_j,Z_m),\qquad Z_m=x|_m,\\
     j_t&=\lfloor\chi Nt/\log2\rfloor,\qquad
     M_N(t)=\max_{m\le i\le\lfloor Nt\rfloor} R_i .
 \end{split}
\]
The joint log density \(d_j^m\) also has a primed version using \(x'\). Uniformly on a slightly enlarged interval about \([a,b]\),
\[
            d_{j_t}^m=M_N(t)+o_{\Pr}(\sqrt N).                    \tag{C1}
\]
This is [arcsine (1)](arcsine.md) and its tightness extension in [CT5](critical-tangents.md). In particular the increments of \(d_j^m-d_j\) agree with cumulative **nonnegative** conditional KL costs up to \(o_{\Pr}(\sqrt N)\). The same holds for the increments of \(d_j\) and \(d_j^m\) separately against the fair child reference. The martingale and approximation statements pass to the dominated marginals.

Use the observable event
\[
                      E_K=\{d_{j_b}-d_{j_a}\ge K\sqrt N\}.
\]
Take \(N\to\infty\) first at each fixed large \(K\), then \(K\to\infty\). In this order
\[
 \begin{split}
   \liminf_N\mathbb P(E_K)&\ge
       c\,\Pr\{v\sqrt{b-a}\,G>K+C\},\\
   \frac{d_{j_b}-d_{j_a}}{K\sqrt N}&\longrightarrow1,\qquad
   \frac{d_{j_b}^m-d_{j_a}^m}{K\sqrt N}\longrightarrow1
                                      \quad\text{given }E_K ,
 \end{split}                                                     \tag{C2}
\]
with \(G\) standard Gaussian and constants independent of \(K\). The conditional limits are in probability on **both** paths.


For the lower bound, \(d_{j_a}/\sqrt N\) is tight by the known-prefix entropy bound [arcsine (6)](arcsine.md) and (C1). It has a tight upper majorant depending only on the first \(\lfloor aN+N^{2/3}\rfloor\) symbols, outside probability tending to zero. Complete those symbols arbitrarily to obtain a value \(\widetilde Y\) and use
\[
       \big(j_a\log2+\log\Pr\{T_q(x)\in
                   B(\widetilde Y,2^{1-j_a})\}\big)/\sqrt N ,
\]
where the center is held fixed in computing the mass. The cylinder width is smaller than the mesh with probability tending to one. Then the ball contains the sampled cell and is contained in a fixed number of its neighbors. The log of the mass ratio has a uniform exponential upper tail by summing neighboring masses. Thus the event that this majorant is at most \(C\) and \(R_{\lfloor aN+N^{2/3}\rfloor}/\sqrt N\ge-C\) has probability at least \(1/2\) under the coupling for fixed large \(C\).

Under \(\nu\), given the early symbols, the next macroscopic sum up to \(\lfloor bN-N^{2/3}\rfloor\) has Gaussian limit \(v\sqrt{b-a}\,G\) after division by \(\sqrt N\), uniformly in the prefix. Drop the first \(N^{1/4}\) terms and use [relative mixing](review-decoding.md). The same factorization against any bounded early test holds under the fixed first marginal of the coupling by approximation of its bounded likelihood by finite-cylinder functions in \(L^1\). At the later depth the sampled width exceeds the mesh at \(j_b\) with high probability, so counting the intersected cells gives \(d_{j_b}\ge R_{\lfloor bN-N^{2/3}\rfloor}-O(\log N)\) with high probability. This proves the lower bound after enlarging \(C\).

For the upper comparison use (C1) and the nonnegative KL approximation. The increment of the running maximum is at most the maximum of the increments from \(\lfloor aN\rfloor\) until \(\lfloor bN\rfloor\), whose normalized limit under \(\nu\) is \(v\sqrt{b-a}|G|\). Thus on either path an increment exceeding \((1+\eta)K\sqrt N\), for fixed \(\eta>0\), has probability negligible relative to the lower bound as \(K\to\infty\), by Gaussian tails and marginal domination. This proves (C2). Taking a sufficiently large fixed \(C_1\), we may also impose
\[
                    \max_{i\le 2N}|R_i|\le C_1 K\sqrt N         \tag{C3}
\]
on both sides with conditional probability tending to one, by the martingale exponential bound. We may always impose the uniform law of large numbers for widths at cost \(o_N(1)\).

## 2. Predictable windows at symbolic records

The following estimates are for a single path. Probabilities \(o_N(1)\) for each fixed \(K\) pass to either marginal in (C2). In this and the next section write \(Q=K\sqrt N\). For fixed \(H\), call \(n\in[m,N]\) eligible when
\[
                     \max_{m\le i\le n}R_i-R_n\le H .
\]
We can enlarge this class by a fixed constant, using the corresponding drawdown of \(S^*\), to obtain a predictable test at the cut just before sign \(x_n\). In addition to [the predictable occupation estimates (Q45)–(Q48)](review-one-reading.md), we will use a uniform control on the older layers of eligible observations. All constants multiplying \(Q\) below are independent of \(K\). We work on (C3).

First, the number of indices with martingale drawdown at most \(H\) is at most \(C(H+1)Q+o_{\Pr}(\sqrt N)\) for fixed \(H\), by (Q45). For a fixed central window event \(G\) on indices \([n-l,n+r)\), among these visits with \(n\ge m+l\) the count satisfies
\[
         \#G\ \le C(H+l+1)\widehat\nu(G)\,Q+o_{\Pr}(\sqrt N).
 \tag{C4}
\]
Indeed at the earlier cut \(n-l\) the drawdown is at most \(H+C l\) by bounded increments. From this predictable enlarged event the probability of the specified window is bounded by a fixed multiple of its stationary probability by Gibbs comparison. Subtract the conditional expectations and split the centered terms into residue classes modulo \(l+r+1\). Orthogonality and the expected occupation bound \(O_H((1+l)\sqrt N)\) give the negligible error at fixed \(l,r\). This holds also for bounded nonnegative tests. In particular the leading constant is independent of the number of specified **future** digits.


For the remainder we use the stronger [Q49–Q55 estimates](review-one-reading.md). Here are their precise uses. Fix \(0<\rho<1/6\). A range called central below can be taken as \([0.72N,0.93N]\). This has strict margins for the slightly enlarged ranges in those estimates. For each fixed \(H,M\) and \(J\to\infty\), except at a set of eligible central times of conditional expected count at most
\[
                          (e_J+o_N(1))Q,\qquad e_J\to0 ,        \tag{C5}
\]
one has all the conclusions of (Q54)–(Q55). The conditional event here can be \(E_K\) restricted by (C3), which at fixed sufficiently large \(K\) has positive liminf probability. The number \(e_J\) is independent of \(K\), although the threshold in \(N\) need not be. In particular the subprobability \(\sigma_m=(T_q)_*(\nu|_{[Z_m]})\) satisfies
\[
    \sigma_m(B(Y,M W_{n-l}))\le C_{H,M,J} W_{n-l} e^{R_n}
                                  \quad (0\le l\le n-m).        \tag{C6}
\]
In the centered blowup at width \(W_n\), with mass normalized by \(P_n\), the contribution on \([-M,M]\) of splits before the last \(J\) ancestors, still after the cut \(m\), is at most \(C_M\sum_{j\ge J}e^{-j^\rho/2}\). These are estimates of the actual finite experiment.

For clarity, the uniformity in (C5) comes from the two-order summation in that proof. At each fixed lag \(j\) a failure of the backward growth bound costs at most \(C_H(1+j^\rho)^3 j^{-3/2}\) times \(Q\), up to \(o_N(\sqrt N)\) by predictable occupation and the two-ended survival test. The opposite-branch mass failure costs \(C_{H,M}(1+j)^2 e^{-j^\rho/2}\) times \(Q\) with the same convention, by padding the local test and (B10). Both are summable. The unconditional estimates with \(\sqrt N\) in place of \(Q\) control the omitted tail at **each fixed** \(K\), even after division by the small event probability. No small exceptional count is divided directly by a vanishing Gaussian tail in the second limit.

We also need that at most a small multiple of \(Q\) true ladder times have an unusually small cell contribution. For \(i\) set
\[
                      j(i)=\lfloor-\log W_i/\log2\rfloor .
\]
For every \(\eta>0\) there is \(C_2<\infty\) independent of \(K\) such that, except at at most \(\eta Q+o_{\Pr}(\sqrt N)\) eligible times with a fixed drawdown bound \(H_0\),
\[
                           d_{j(i)}^m\ge R_i-C_2 .              \tag{C7}
\]
Indeed \(2^{-j(i)}\) lies in \([W_i,2 W_i)\). If the center is at least \(\delta W_i\) from the grid boundaries, a whole sampled descendant a fixed number of signs deeper lies in that cell, so its probability is at least \(c_\delta P_i\). The bad boundary event is covered by a test of finitely many next signs depending on \(\delta\): truncate the continuation at width below \(\delta/2\) in the normalized chart. Given the actual prefix, the enlarged test has probability at most \(C_\epsilon\delta^{1/2}\) by [B2](bridges.md) and Gibbs domination. This remains true given the complete past. The test can depend on the prefix since its bound is conditional. Multiply by the predictable enlarged visit condition above and apply the finite-residue martingale comparison of (C4). Choose \(\delta\) sufficiently small. This proves (C7), with no assumption on the relative positions of the grids and the symbolic intervals.


## 3. Most observed entropy growth lies on short record intervals on both paths

Write \(b_j\) for the KL divergence from the fair binary vector of the child probabilities given \(Y_j\), and \(b_j^m\) for its counterpart given \(Y_j,Z_m\). Let \(e_j\) denote the KL divergence of the latter child vector relative to the former. In [CT2–CT5](critical-tangents.md) this last quantity is denoted by \(d_j\). Here \(d_j\) always denotes a sampled log density. On the integer interval \(I=[j_a,j_b)\), (C1)–(C2) and the conditional KL approximations give
\[
    \sum_I b_j=(1+o_{\Pr}(1))Q,\qquad
    \sum_I b_j^m=(1+o_{\Pr}(1))Q,\qquad
    \sum_I e_j=o_{\Pr}(Q)                                    \tag{C8}
\]
under the conditional double limit. Consequently
\[
                         \sum_I|b_j-b_j^m|=o_{\Pr}(Q).           \tag{C9}
\]
Indeed \(u\mapsto\sqrt{\log2-H(\sin^2 u,\,\cos^2 u)}\) is Lipschitz on \([0,\pi/2]\): the endpoint derivatives are bounded by the factor \(\sin(2u)\) times a log, and the expression at the midpoint vanishes linearly. The angle distance is bounded by a constant times the Euclidean distance of the square-root probability vectors. The square of that distance is bounded by KL by the log inequality. Thus \((\sqrt{b_j}-\sqrt{b_j^m})^2\le C e_j\), and Cauchy–Schwarz proves (C9). This argument avoids confusing two different predictable filtrations.

For any \(0\le t\le\log2\), let \(n(j,t)\) be the first index with \(W_n\le2^{-j}e^{-t}\), and define \(n'(j,t)\) similarly. We claim that for a sufficiently large **fixed** \(H\), with conditional probability bounded below by \(0.9\) for large \(K\) and then sufficiently large \(N\),
\[
 \sum_{j\in I} b_j\,{\bf1}\{\text{both }n(j,t),n'(j,t)
      \text{ are central and eligible for every }0\le t\le\log2\}
                          \ \ge\ \tfrac12 Q .                  \tag{C10}
\]
Here and below only a fixed positive probability is needed. The total weight is observable without either prefix. We will retain only an intersection of high-weight subsets on the two paths.

**Proof on one path.** Fix a small tolerance \(\delta>0\), eventually sufficiently small compared with \(1/100\). Work on (C3) and the high conditional probability event in (C8)–(C9). Choose a constant ladder spacing \(A_0\) larger than twice the martingale increment bound plus one. Starting at \(m\) let \(n_i\) be the successive first passages of \(S^*-S_m^*\) above the heights \(iA_0\), \(i=1,2,\ldots\). All are finite almost surely by [C19](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md). No two occur at the same step. Write \(\ell_i=j(n_i)\). Keep the consecutive indices whose \(\ell_i\) lie between \(j_a\) and \(j_b\), endpoints allowed. Their number is
\[
                         (1+o_{\Pr}(1))Q/A_0 .
\]
Indeed it is the increase in the symbolic running maximum, divided by \(A_0\), up to bounded rounding and a bounded discrepancy between \(S^*\) and \(R\). The actual two width-clock cut indices are \(aN+o_{\Pr}(N),bN+o_{\Pr}(N)\). Functional tightness changes the maxima by \(o_{\Pr}(\sqrt N)\) on making these replacements. Now use (C1)–(C2). Repetitions of the integer grid index have bounded multiplicity by the width ratios. All retained times are central with high probability and have drawdown bounded by a constant \(H_0\).

There is a fixed \(C_3\), independent of \(K\), such that except at most \(\delta Q/A_0\) of these indices, with arbitrarily high conditional probability,
\[
                    |d_{\ell_i}^m-S_m^*-iA_0|\le C_3 .         \tag{C11}
\]
For the lower bound use (C7) and bounded overshoot. For the upper bound use (C6) with \(M=2,l=0\), the inclusion of the sampled cell in the ball, and bounded overshoot. Choose \(J\) sufficiently large in (C5) and use Markov's inequality before fixing \(C_3\). Importantly the choice is made for the original fixed spacing \(A_0\).

Fix a large integer \(r\) after \(C_3\) is known. For sufficiently large fixed \(B\), all but at most \(\delta Q/A_0\) of the retained pairs \(i,i+r\) satisfy \(n_{i+r}-n_i\le B\), with high conditional probability. In fact at the stopping time \(n_i\), [C19](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md) bounds the conditional probability of a longer wait by \(C(rA_0+1)/\sqrt B\). For each residue class modulo \(r\), compare the indicators with their conditional expectations using the filtration at successive passages in that class. Long-wait events are known by the later passage. The sum of the centered differences over \(O(Q)\) deterministic indices is \(o_{\Pr}(\sqrt N)\) for fixed \(K,r\) by the variance bound. It suffices to consider indices up to a fixed multiple of \(Q/A_0\) by (C3). These estimates are proved before imposing the rare event. They survive it because \(K\) is fixed in the first limit.

Delete pairs with a bad endpoint or long wait. Choose the residue class modulo \(r\) containing the largest number of remaining pairs. This gives at least \((1-5\delta)Q/(rA_0)\) disjoint intervals \([\ell_i,\ell_{i+r})\), ignoring negligible rounding and convergence errors. The number of retained intervals is at most \(2Q/(rA_0)\). Each has net increase of \(d_j^m\) at least \(rA_0-2C_3\). For large \(r\) they are therefore nonempty. Every scale inside them has \(n(j,t)\) at bounded distance from the associated record, uniformly in \(t\), by the bounded wait and the width ratios. This implies eligibility for a fixed \(H\) depending on \(B\) and centrality on the enlarged range.


The selected intervals may depend on the future, so one cannot simply take conditional expectations over them. Apply [the martingale variation estimate CT11](critical-tangents.md) on the full deterministic interval \(I\) to the log density \(d_j^m\) minus its predictable cumulative \(b_j^m\). Its budget is at most \(2Q\) by (C8). On **every** collection of at most \(2Q/(rA_0)\) disjoint intervals the sum of the absolute martingale changes is at most \(C Q/\sqrt{rA_0}+o_{\Pr}(\sqrt N)\). Thus after choosing \(r\) large enough the selected intervals carry at least \((1-8\delta)Q\) of the \(b_j^m\) weights. By (C9) they carry the same lower bound up to \(o_{\Pr}(Q)\) of the \(b_j\) weights. Taking the intersection of the two one-path conclusions and using the upper bound on their common total in (C8) proves (C10). This is why the rare large rise is useful: the discrepancy between observed and prefix-conditioned weighting becomes small in **relative** size even though each total need not be bounded.

## 4. Marked limits on the common scales

We recall the needed consequence of [Q48](review-one-reading.md). Fix \(m\), the central range, \(H\), a terminal width comparison \(C_w\), and a mass bound \(C_4\). Consider indices \(n\) of the first path for which there exists a central \(n'\) on the same second path with
\[
\begin{gathered}
   n\text{ eligible},\quad C_w^{-1}\le W_n/W'_{n'}\le C_w,\qquad
   \sigma'_{m}(B(Y,r))\le C_4 r\,e^{R'_{n'}}
                                   \quad(r\ge W'_{n'}),\\
   x|_n,\ x'|_{n'}\text{ distinct but agreeing in their last }L
                                   \text{ signs}.
\end{gathered}                                                    \tag{C12}
\]
For any fixed \(h_0>0\) there is a finite \(L\), independent of \(K\), such that on (C3) and conditional on \(E_K\), the probability of having at least \(h_0 Q\) such indices tends to zero in the double limit. Indeed in (Q41) fix the trial enlargement \(C_r\ge C_w\) using just the width comparison and uniform width distortion. Then \(r=C_r W_{n-l}\ge W'_{n'}\), so the bound in (C12) applies with total factor \(C_4 C_r\) before \(W_{n-l}e^{R'_{n'}}\). This enlargement does not depend on \(C_4\). Choose the adjustable \(A_0\) of (Q48), unrelated to our ladder spacing, large enough for its Gaussian upper bound to beat the Gaussian lower bound (C2). Then choose its \(L\) and pass to the limits in the stipulated order.

Select a set of times as follows. On the common event in (C10) and (C3), with total weight at most \(2Q\), keep all the indicated scales, attaching independent uniform \(t\in[0,\log2]\) for the scale factor. At the two indices \(n=n(j,t),n'=n'(j,t)\) the widths are automatically comparable. Require also the partner's broader ball bound in (C12). By (C6) on that side it holds with fixed \(C_4\) outside a set of weighted expected size as small a fraction of \(Q\) as desired. Indeed choose \(J\) large with \(M\) fixed, then extend the bound between successive radii by their bounded ratios, and above the prefix width by the total prefix mass and eligibility. Each index is visited by at most a bounded number of \(j\)'s and \(b_j\le\log2\). All these choices precede the choice of \(L\) in (C12).

The selected pairs of times carry a measure with weight \(b_j/Q\) times normalized \(dt\), averaged under \(\mathbb P(\,\cdot\mid E_K)\). Its total mass is bounded above by two and bounded below by a fixed positive constant in the double limit. Keep this finite measure without normalization. The irrelevance of the auxiliary \(t\) to the observation is useful: it places the relative physical scales strictly inside their crossing bands in the limit.


**Limiting triples.** At each chosen time put \(r_j=2^{-j}e^{-t}\), \(R=W_n/r_j\), take \(z=\sigma^n x\), and let \(p\) be the attached actual two-sided history at this cut. Use primes on the other side. For \(R\) in this triple notation the interval is \([c_-,1]\), where \(c_->0\) is a lower child-width bound. The logarithmic sums \(R_n\) retain their earlier meaning. Pass to weak limits on the compact space of the two triples, first in \(N\) and then in \(K\), retaining all high probability conditions in the double limit. Equivalently choose a diagonal sequence with errors as small as prescribed for the first successively larger finite sets of tests. We justify the properties needed in this operation.

1. The two marginals satisfy [Q50–Q51](review-one-reading.md). Each history-future law is dominated by a constant times \(\Lambda(dp)\nu(dz)\), with \(\Lambda[w]\le C(1+|w|)^B\nu[w]\) for some fixed finite power. The proof uses the empirical measure of **all** predictable enlarged visits on the path to dominate the selected submeasure. The bound \(b_j\le\log2\) and the bounded number of visits per symbolic index suffice, with no independence requirement on selection. In that empirical measure one may replace a bounded cylinder test of the future by its conditional expectation given the past, up to \(o_{\Pr}(\sqrt N)\) by the finite-residue argument of (C4). The marginal bound for past cylinders follows by the earlier predictable visit in (C4). In particular the constants are uniform in the second limit. With the auxiliary phase the same domination holds also against \(d\log R\), up to a bounded factor: at a fixed \(n\), \(\log R=\log W_n+j\log2+t\) has Jacobian one and occupies the bounded crossing range. The selection conditions may be removed for this upper comparison. By chart forgetting the preceding child ratio agrees up to vanishing error with its value in the stationary triple. Thus \(R<1<R/W_1\) strictly almost surely, with \(W_1\) in the backwards ancestor convention of [TS2](review-tangents.md). The same is true for the second triple.
2. The past-to-present costs \(\log(P_i/W_i)\) in the **ancestor notation of TS2** grow at least as \(c i^\rho\) eventually on the limiting triples, for some \(\rho>0\), by (Q51). Alternatively use (C5) with the first test of (Q54) at any fixed list of lags, then let the lower cutoff tend to infinity; the differences of the actual \(R_n\)'s converge to the corresponding ancestor log ratios by continuity of normalized conditional probabilities and widths. By [Q35 and Theorem E′](review-one-reading.md) these limits have locally finite full sceneries and the endpoint recognition and charge formula needed in [one-reading §13](one-reading.md). Moreover [review-one-reading §13.3](review-one-reading.md) supplies a **common shift-invariant uniqueness set** for both limiting pairs: conditioned on the infinite history and normalized scalar, the future in this set is unique. One uses the sum of the two dominating history probabilities and their finite shifts with summable positive weights preserving the polynomial cylinder bound. This replaces the use of the unweighted stationary inverse in the subcritical synchronization argument.
3. At each selected time consider the two centered blowups at the same physical radius \(r_j\), using the original input restricted respectively to \(Z_m,Z'_m\), with mass divisors \(P_n,P'_{n'}\). They converge jointly with the triples to their entire sceneries of (TS2) in the sense of distributions of Radon measures with the vague topology. To verify this, first retain just the sampled ancestor \(n-J\) for a fixed \(J\) and its primed counterpart. Their exact restricted forms converge to the continuous \(J\)-ancestor approximants of TS2 by [TS10](review-tangents.md). Here no compact inverse pieces are used: the restriction \(Z_m\) already contains that entire later cylinder. The normalized future law given \(Z_{n-J}\) tends uniformly to the corresponding stationary conditional law because the actual prefixes and attached stationary histories share a diverging initial length. The omitted part on any fixed compact interval tends to zero in the iterated limit \(N,K\) and then \(J\to\infty\), in probability under the selected finite measures, by (C5) and (Q54). For the limiting triples the finite ancestors increase to a locally finite limit. Applying these three comparisons to a countable dense set of continuous compactly supported tests and upper cutoffs for compact sets proves the asserted joint convergence.

**Agreement of the two sceneries.** For each fixed pair of nonnegative integers \(B,l\), compare the distributions of the level-\((j+l)\) subcells given the sampled level-\((j-B)\) cell and either of the two actual prefixes of length \(m\). Use both the ordinary grid and the grid translated by \(1/3\). In the selected measure the TV differences converge to zero in probability by [CT6–CT7](critical-tangents.md). Indeed their squared sums over \(I\) are bounded up to \(o_{\Pr}(\sqrt N)\) by a constant depending on \(B,l\) times the sum of the two total KL costs in (C8). The finitely many extra endpoint terms are harmless using the bounded TV directly. The translated grid has the same normalized net costs up to \(o_{\Pr}(\sqrt N)\) by the two-grid likelihood comparison there. Divide by \(Q\), use (C8) and the weight bound, and recall the truncation of total selected mass at two, to get the claim. All countably many fixed tests can be adjoined in taking the joint limit.

It follows from [the local comparison in CT §3.1](critical-tangents.md) that the limiting sceneries are proportional. Explicitly, for a compact target in the blown-up coordinates choose \(B\) large enough that one of the two parent cells contains that whole window and \([-2,2]\) after rescaling, for every auxiliary phase. The parent masses divided by \(P_n,P'_{n'}\) remain bounded above on convergent subsequences by local finiteness and bounded below by the included sampled cylinders. Approximate any continuous function on the target by functions on the finer subcells, then let \(l\to\infty\); the auxiliary phase changes normalized mesh by at most a factor of two. Dividing the two integrals by their respective integrals of a fixed reference test equal to one on \([-1,1]\) removes both parent normalizers. This deterministic implication may be applied to convergent sequences realizing the support of the joint limit of measures and TV tests.

## 5. The contradiction

The proof of [O12–O15](one-reading.md) now applies. Its inputs are the local recognition of all oriented eventual endpoints, exponential or stretched-exponential local decay of distant siblings, the same likelihood-to-width action at each endpoint, center uniqueness at the countably many shifts, and strict width crossing. These hold by the preceding three properties. In particular, the one-switch ranking only uses the perturbative coefficient in (O9), uniform at the critical curve as well. Consequently the limiting triples are identical, including their entire reversed pasts.

For every fixed \(L\) the selected measure of pairs **failing** agreement in the last \(L\) digits before the two cuts therefore tends to zero, since this is a clopen test. On the actual pair coupling, for large \(N\) the two terminal words are distinct because the initial disagreement has a fixed finite bound. At each selected time all other conditions of (C12) hold. Each symbolic index \(n\) can supply only bounded total weight before division by \(Q\), by the width ratios. Hence for some fixed \(h_0>0\), a conditional probability bounded away from zero must have at least \(h_0Q\) distinct such matching indices. This uses only that the selected mass is bounded by two and has expectation bounded below. But for the fixed sufficiently large \(L\) in (C12), the conditional probability tends to zero. This contradiction proves Theorem CR.

The comparison concerns the exact scalar and the actual stationary sign law at a fixed parameter. It does not by itself identify the entire finite-resolution arcsine curve in every prescribed chart. At exact precision it leaves no positive-mass history ambiguity, although distinct exceptional codes can have exactly the same scalar.


## 6. Finite precision recovers every sublinear block

The same argument gives a finite-data conclusion which does not follow from almost-sure inversion alone. For a fixed prescribed chart, give the observer a single cell of mesh \(e^{-\chi N}\), with any deterministic translation. Then for every \(k_N=o(N)\), the optimal success probability of the length-\(k_N\) block tends to one. In fact the sampled posterior of that word tends to one in probability. Equivalently,
\[
      \lim_{\alpha\downarrow0}\liminf_{N\to\infty}
                  \Pr\{\text{optimal recovery of the first }
                                       \lfloor\alpha N\rfloor
                                          \text{ signs}\}=1 .  \tag{C13}
\]
The order of limits in the last formulation follows by monotonicity and diagonal selection. This conclusion leaves the exact profile at each fixed positive fraction to a separate argument.

### 6.1. Uniform comparison under exponentially close outputs

We first record the following variant of §§1–5. Use horizon \(M\) in place of \(N\), and allow a sequence of couplings with both marginals \(\nu\), whose outputs differ by at most \(e^{-D M}\) almost surely for a sufficiently large fixed \(D\). Define \(E_K\) on the **first** output at horizon \(M\). Let \(A_M\) be the event that the first \(\lfloor M/2\rfloor\) digits do not all agree. For each fixed real \(C>0\),
\[
   \lim_{K\to\infty}\limsup_{M\to\infty}
         \frac{\Pr(A_M\cap E_K)}
                    {\Pr\{v\sqrt{b-a}\,G>K+C\}}=0 .            \tag{C14}
\]
Bounds are uniform over the indicated couplings.

Here is the proof, specifying the changes required by the weaker output matching. Otherwise there would be a subsequence of \(K\)'s with events \(A_M\cap E_K\) of probability at least a fixed multiple of the denominator for arbitrarily large \(M\). Condition on these events. This gives exactly the Gaussian lower bound needed in the second part of (C2), with \(C\) now arbitrary and fixed, and it gives the same conditional estimates for the **second** path. Indeed at every level used in §1 the two output cells coincide or are neighbors. With probability tending to one the mass of either sampled cell and its two neighbors exceeds its own cell mass by a factor at most \(M^3\), by summing over cells and then taking a union over \(O(M)\) levels. Thus the two normalized log-density paths differ by \(o_{\Pr}(1)\) uniformly. The likelihood estimates on the two marginals have the same error bounds as before conditioning, transferring for each fixed \(K\) in the first limit. This proves (C8)–(C9) and the one-path conclusions of §3 on each side, with their respective predictable weights.

To use common weights in (C10), take the **first** grid translated by a uniform origin \(u\) modulo one, independent of the coupling. Retain also the second grid translated by \(u+1/3\). The normalized log densities in both grids agree with the original ones up to \(o_{\Pr}(1)\) by the two-grid mass comparison, uniformly in the translations. All one-path estimates apply uniformly in \(u\), including (C7), so they hold under this independent choice. Except with probability \(O(M2^{j_b+O(1)}e^{-D M})\), both observations belong to the same cell of each grid at all the levels used, including any fixed extra number of finer levels. This follows just by summing the boundary probabilities over \(u\), and applies also conditionally since the selection event used the original grid. Thus the two observable \(b_j\)'s now coincide and (C10)–(C11) hold as before. The centers in the two blowups differ by \(o(1)\) after scaling; uniform continuity of compactly supported tests absorbs this change in the proportionality argument.

Finally (C12) continues to exclude the selected matches. We detail the finite-tolerance check in [Q41–Q48](review-one-reading.md). Take \(D\) large enough that \(e^{-D M}=o(0.49^{2M})\), and all horizons there at most \(M\). At comparable starting widths, replace hull intersection by distance at most \(e^{-D M}\). Each prospective hull is still contained in the same fixed-factor enlargement of the sampled hull, increasing the enlargement constant once. Thus all candidate counts using (Q41) remain valid by enlarging the radius constants, including the list excluding runs of linear length. The first early prefix determines only boundedly many cells of the short-list mesh even with the extra tolerance. At a predictable trial of length \(l\), use the test that the two corresponding compact continuations come within \(e^{-D M}\). The common-run bound of [DL4–DL5](review-deletion-lag.md) excluded a whole fixed cylinder by a discrepancy at least a fixed multiple of \(\epsilon^2\theta_0^j\) times the width after the first \(j\) matched symbols, for \(j\le c l\), with \(\theta_0>0\) fixed. The tolerance is negligible compared with this quantity by increasing \(D\) once more, since \(j\le M\) and the widths are at least \(0.49^M\) up to fixed factors. The conditional trial probability, disjoint-trial argument and occupation bounds therefore retain their exponential margins, with the same independence from \(K\). No target terminal words can coincide because both lengths exceed \(M/2\) on the conditioned event. This gives the same contradiction as §5 and proves (C14).


### 6.2. Repeated independent opportunities

Couple \(x,x'\) by independent draws conditional on the actual observed cell of mesh \(e^{-\chi N}\). Each marginal is \(\nu\). Their outputs are within \(e^{-\chi N}\). Let \(A\) be disagreement in their first \(k_N\) signs. Fix a small tolerance \(\eta>0\).

At a comparison horizon \(M\to\infty\) with \(k_N<M/2\) and \(DM\le\chi N\), use the test
\[
 B_M=\left\{S_{n_2-n_1}(\psi-\phi)(\sigma^{n_1}x)>
                      (K+C)\sqrt M\right\},\qquad
 n_1=\lfloor aM+M^{2/3}\rfloor,\quad
 n_2=\lfloor bM-M^{2/3}\rfloor .
\]
Write \(p_K=\Pr\{v\sqrt{b-a}G>K+C\}\). As in the lower-bound proof of (C2), choose \(C\) sufficiently large depending on \(\eta\) **before** \(K\). With probability at least \(1-\eta\), the early upper majorant of \(d_{j_a}\) minus \(R_{n_1}\) is below \((C-1)\sqrt M\), where the indices \(j_a,j_b\) now use \(M\). This early test and \(B_M\) have asymptotically product probabilities by the same short deletion and mixing. The late counting lower estimate fails with vanishing unconditional probability. Thus at each fixed \(K\),
\[
             \Pr(B_M)\to p_K,\qquad
             \limsup_{M\to\infty}\Pr(B_M\setminus E_K)
                                                \le\eta p_K .
\]
Take \(K\) sufficiently large, fixed from now on, that (C14) bounds the limsup of \(\Pr(A\cap E_K)\) by \(\eta p_K\), since \(A\subset A_M\). Consequently
\[
                       \limsup\Pr(A\cap B_M)\le 2\eta p_K.       \tag{C15}
\]

Choose a fixed number \(H\) of comparison horizons \(M_i=\lfloor c\,2^{-i}N\rfloor\), \(1\le i\le H\), where \(c>0\) is small enough for \(DM_i\le\chi N\). Each exceeds \(2k_N\) eventually because \(H\) is fixed. The intervals \([n_1(M_i),n_2(M_i)]\) are pairwise disjoint with linearly growing separations. The joint functional central limit theorem for the first marginal gives independent limiting Gaussian increments on these fixed intervals. Hence \(\sum_i{\bf1}_{B_{M_i}}\) has limiting mean \(Hp_K\) and variance \(Hp_K(1-p_K)\). Equation (C15), summation and Cauchy–Schwarz give
\[
                         \limsup_N\Pr(A)
                                \le 2\eta+(Hp_K)^{-1/2}.
\]
Let \(H\to\infty\) and then \(\eta\downarrow0\). Conditional disagreement tends to zero in expectation. Its complement is the expected squared norm of the word posterior vector, or equivalently the expected posterior of the sampled word. This proves the asserted posterior concentration and optimal success.

In fact when \(k_N\to\infty\) the word entropy given the cell is \(o(\sqrt{k_N})\). The short-list proof in [review-one-reading §11.1](review-one-reading.md) gives a uniformly integrable bound for the sampled log loss divided by \(\sqrt{k_N}\) at the coarser horizon used there: the dyadic segment maxima have bounded second moments on their own square-root scales, summable after scaling by \(\sqrt{k_N}\). On each segment the \(O(l^{-4})\) exceptions contribute bounded second moments by the elementary word information tail. The initial \(O(k_N^{1/3})\) signs cost that order in second-moment norm by counting. Passing to the actual finer cell adds an error with an exponential upper tail because each finer cell meets at most two coarser cells. Apply uniform integrability and the sampled posterior convergence.

**Updating from a scalar.** In the empty chart, for either new sign \(s\), define the measurable update \(F_s(Y)=\pi(sx)\) at the recovered history \(x\), using the original probability scale for \(Y\). For any \(u_N=o(N)\), \(u_N\to\infty\), the input grid permits update error at most \(e^{-u_N}\) with probability tending to one. Indeed choose \(k_N=O(u_N+1)\) sufficiently large that each \(sZ_{k_N}\)-cylinder has diameter at most \(e^{-u_N}\), then evaluate at any completion of the recovered word. Conditioning also on the new sign preserves the conclusion by bounded likelihood ratios. This convergence in probability coexists with the [obstruction to a uniform modulus on a positive-measure set](stationary.md).
