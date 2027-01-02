# Finite precision at a prescribed chart

Fix a sufficiently weak critical cosine experiment \(h=\chi\) and any one prescribed chart \(q\), finite or infinite. The empty chart gives the original signed forecast up to affine normalization. Give the observer only the scalar cell of mesh \(e^{-\chi N}\), with any deterministic grid translation, and ask for the first \(k_N\) signs. Write \(S_N(k_N)\) for optimal success. Use natural logarithms. In particular write \(R_j=\log(\nu[Z_j]/W_j)\), with true prefix \(Z_j\) and width in the prescribed chart, and \(X=vB\) for its Brownian limit at scale \(\sqrt N\).

**Theorem PR.** There is \(c>0\) depending on the experiment and chart, independent of the requested fraction and grid translations, such that for \(k_N/N\to a\in(0,1)\),
\[
      c\frac2\pi\arccos\sqrt a
                \le\liminf_N S_N(k_N)\le\limsup_N S_N(k_N).
                                                               \tag{PR1}
\]
For \(a\ge\theta=\chi/\chi_2\) the last quantity is at most \((2/\pi)\arccos\sqrt a\) by [arcsine §4](arcsine.md). Thus the endpoint decay is exactly of order \(\sqrt{1-a}\) in the successive limits \(N\to\infty,\ a\uparrow1\). In particular every fixed fraction strictly below one has a strictly positive lower success bound, in addition to the previously proved strictly positive error. The two endpoint limits \(1,0\) at \(a=0,1\) follow from [CR §6](critical-reading.md) and the upper bound. This does not by itself identify the leading coefficient of the square root.

## 1. A large-rise test works up to the actual observation scale

First sharpen [CR (C14)](critical-reading.md). Use its fixed fractions \(k=0.6,\ a_0=0.75,\ b_0=0.9\) at comparison horizon \(M\), reserving \(a\) here for the requested block fraction. Its conclusion holds unchanged for couplings satisfying
\[
              |T_q(x)-T_q(x')|\le C e^{-\chi M}                  \tag{PR2}
\]
with any fixed \(C\). In particular we can take \(M=N\) for two draws conditional on an observed cell. The larger exponent demanded there served only to simplify the comparison with the unobserved fine continuations.

Here are the modifications. Retain a fixed central enlargement \([a_-,b_+]\subset(k,1)\) of \([a_0,b_0]\) as in CR. The random translated parent grids agree on the two observations through \(j_{b_0}+O(1)\) except with probability \(O_C(M e^{-\chi(1-b_0)M})\), by independent translation. At all the symbolic terminals of the comparison, the width law on both marginals gives
\[
                   W_n,\ W'_{n'}\ge e^{-\chi b' M}
\]
with probability tending to one, using any fixed \(b_+<b'<1\). Thus rescaled centers coalesce uniformly. Earlier prefixes have at least this width too. The enlarged-hull lists in [Q41–Q48](review-one-reading.md) are consequently valid within a fixed additional factor, including the initial short list: its mesh exponent \(\beta k\) is chosen below \(\chi d_1<\chi a_-\) there.

The only remaining issue is the tiny exclusion width inside a matched run. Suppose \(n=i+l\) with the run of length \(l\) starting at \(i\). At a test after \(j\) matched symbols, the argument of [DL4–DL5](review-deletion-lag.md) supplies a discrepancy at least
\[
                c_\epsilon\, W_{i+j}\theta_0^j
\]
on the forbidden fixed block, for some absolute \(\theta_0>0\), with a fixed fraction to spare for mismatches after the run. Here the widths use the current sampled prefix. Use the tests at \(j\le\alpha l\) for one sufficiently small absolute \(\alpha>0\), with \(c_+^{1-\alpha}<\theta_0^\alpha\) for the common upper width ratio \(c_+<1\). Then
\[
             \frac{W_{i+j}\theta_0^j}{W_{i+l}}
                      \ge c_+^{-(l-j)}\theta_0^j\ge 1 .
\]
Thus even the smallest discrepancy needed is at least a fixed multiple of the **terminal** width. The tolerance (PR2) is negligible in comparison. This includes the long initial-reaching runs in Q48; if one prefix is empty the width disparity estimate of [O §12.5](one-reading.md) only improves the comparison.

There is a predictability point here. The high-probability lower bound on terminal widths involves future symbols. In bounding a trial at \(i\), impose the lower bound on \(W_{i+l}\) as part of the necessary success test, evaluated by the end of the trial. A candidate entering a forbidden block then either has terminal width too small or fails the scalar test by the preceding inequality. No conditioning on future width events is used. In the earlier prefix lists themselves one may additionally require the already known prefix width to exceed the same deterministic lower bound. All other estimates of CR, including the ladder comparison, local grid tests, and proportionality of blowups, use only resolutions strictly before \(M\). They therefore apply with (PR2). This proves the asserted sharp-horizon form of (C14).

## 2. A decoder with positive probability at a fixed early fraction

Choose \(c_0\in(2\theta,1)\), for example \(c_0=0.8\) in the sufficiently weak window. Set \(M=\lfloor c_0N\rfloor,\ m=\lfloor M/2\rfloor\). At a grid of mesh \(e^{-\chi M}\) choose a deterministic optimal decoder of \(Z_m\), breaking ties in a fixed order. Its success probability is bounded below by a fixed positive constant for all sufficiently large \(N\), uniformly over grid translations.

Indeed, for two conditionally independent draws from that grid the posterior disagreement event is \(A_M\) of (C14) and (PR2) holds. Use the independent-increment test \(B_M\) in [CR §6.2](critical-reading.md) with one fixed tolerance \(\eta<1/8\). Choose its constant \(C\) first, and then choose \(K\) fixed sufficiently large by the sharpened (C14). The proof there gives
\[
           \liminf_N \Pr(A_M^c)\ge (1-2\eta)
                       \Pr\{v\sqrt{b_0-a_0}\,G>K+C\}>0 .
\]
The averaged posterior collision probability is no larger than optimal success. The estimates hold along every deterministic sequence of coarse-grid translations, which gives the stated uniformity.

We will use a coarse grid with offset drawn independently uniformly modulo its mesh, known to the decoder. From the actual fine cell the decoder uses its midpoint to identify that coarse cell. This gives the correct coarse cell except with probability \(O(e^{-\chi(N-M)})\) by the random offset. Such independent randomization supplies only a lower bound for deterministic optimal success, since one can average over it.

Fix \(c_1\in(c_0,1)\) and write \(s_N=\lfloor c_1N\rfloor\). There is a correct-decoding event \(E_N\) for the coarse guess measurable in the offset and the first \(s_N\) symbols up to probability \(o(1)\). To see this, complete the first \(s_N\) symbols with an arbitrary fixed tail. On the width law event this changes the scalar by at most \(e^{-\chi(c_0+c_1)N/2}\), which changes the coarse cell with vanishing probability by the offset. Use the completed value to define \(E_N\). It has probability bounded below. By tightness of the rescaled partial sums, we can fix \(C_1<\infty\) and also impose
\[
                \max_{m\le i\le s_N} (R_i-R_{s_N})\le C_1\sqrt N .
                                                               \tag{PR3}
\]
This costs less than half the fixed lower bound if \(C_1\) is large enough. Both the event and (PR3) are still prefix measurable.

## 3. Reaching an arbitrary later fraction

The future rescaled partial sums over \([s_N,N]\), centered at \(R_{s_N}\), converge to a fresh Brownian path of variance rate \(v^2\), independently in the limit of the preceding event. For precision, delete the first \(\lfloor N^{1/4}\rfloor\) increments at uniformly negligible normalized cost. Replace the differences of \(R\) by the sums of the future potential \(U\) at bounded cost by Gibbs distortion. Then [relative mixing](review-decoding.md) gives asymptotic product probabilities with any bounded test of the preceding symbols and the independent offset. Apply the ordinary functional central limit theorem.

Take \(a>c_1\) for now. With this correct prefix supplied, the decoder for the remaining signs through \(k_N\) is the optimal one given the forecast cell and this prefix. By [arcsine §§1–2](arcsine.md), since \(m/N\to c_0/2>\theta\), it succeeds with error tending to zero on every fixed strict margin
\[
       \max_{k_N\le i\le N} R_i
                    >\max_{m\le i\le k_N} R_i+\beta\sqrt N ,
                  \qquad \beta>0 .                              \tag{PR4}
\]
This follows also directly from the sibling bound there on the mass outside the true word and the cylinder lower bound at the later maximizing depth, with the width hitting time replacing \(N\) at a normalized \(o_{\Pr}(1)\) cost. On the margin event, the joint probability of an incorrect late decision and a correct early guess is bounded by the unrestricted error probability of this prefix-assisted decoder there. For the corresponding conditional probability divide by the probability of the conditioning event. No independence of the decoder errors is asserted.

Write \(B\) for the fresh Brownian path on \([0,1-c_1]\) and \(b=a-c_1,\ h=1-a\). A sufficient strict limiting event for (PR4) on (PR3) is
\[
              \max_{b\le t\le b+h}vB(t)>
                        \max(C_1,\max_{0\le t\le b}vB(t)).
\]
For each fixed \(a\) take the lower bound with a positive margin first and send the margin to zero. The probability is bounded below by \(c_2\sqrt h\) uniformly for \(b\ge (1-c_1)/2\). Indeed on the first portion of length \(b\), require the final value \(vB(b)\) to lie in \([C_1+1,C_1+2]\) and its drawdown below its running maximum to be less than \(v\sqrt h\). By Brownian reflection the density of final value \(x\) and drawdown \(y\) on \(x>0,y>0\) is
\[
              \frac{2(x+2y)}{v^3 b^{3/2}\sqrt{2\pi}}\,
                      e^{-(x+2y)^2/(2v^2b)} .
\]
It is bounded below on the indicated compact ranges. A further independent rise by \(2v\sqrt h\) in the final interval has fixed positive probability. Multiplying by the fixed lower bound in §2 proves the claim near the terminal endpoint. Monotonicity in requested length covers smaller \(a\) after reducing the constant, and \(\arccos\sqrt a=\arcsin\sqrt{1-a}\) gives (PR1). This proof uses only the original smooth scalar with a deliberately coarser internal decision before the final one.


## 4. A positive power law for early prefix error

The following improves mere convergence to one at small fractions. It is a statement in the successive limits, with no rate of convergence in \(N\) for a fixed fraction.

**Theorem PE.** At each fixed experiment and prescribed chart as above there are \(c,C>0\) such that, uniformly over translations of the final grid,
\[
     \limsup_{N\to\infty}\big(1-S_N(\lfloor aN\rfloor)\big)
                            \le C a^c,\qquad 0<a\le1/2 .         \tag{PR5}
\]
The same estimate holds for expected one minus the sampled posterior of that prefix. Consequently the entropy loss divided by \(\sqrt N\) at an early fraction is \(O(a^{1/2+c/2})\) in limsup, decreasing \(c\) if necessary.

The point is to average **macroscopic comparison scales after conditioning on disagreement**. A loss from conditioning on a rare event disappears at the Brownian level if its log probability is sublinear in the number of scales. Merely applying the fixed-horizon error bound separately and taking a union would not have that property.

### 4.1. Brownian profiles seen at a random scale

For a continuous path \(x\) on \([0,2]\) with \(x(0)=0\) put
\[
          Z_b(x)=\sum_{r\ge0}\sup_{0\le t\le 2^{-r}b}|x(t)|
                     \quad(0<b\le2).
\]
For Brownian motion of variance rate \(v^2\) this is finite almost surely and has a Gaussian upper tail. Indeed the \(r\)-th term is bounded in distribution by a constant times \(2^{-r/2}\) times a standard Brownian absolute maximum on a fixed interval. Apply reflection and a union bound with thresholds proportional to \(2^{-r/4}\).

For comparison horizons \(M_i=\lfloor 2^{-i}N\rfloor\), \(i=1,\dots,H-2\), write
\[
                X_{N,i}(t)=R_{\lfloor M_i t\rfloor}/\sqrt{M_i}
\]
with linear interpolation. In the limit at fixed \(H\) one gets jointly \(X_i(t)=2^{i/2}vB(2^{-i}t)\). One may adjoin each fixed finite list of \(Z_b(X_{N,i})\)'s. The uniform expectation bound on the rescaled partial sum maxima follows from the bounded martingale approximation, so the tails beyond \(r\ge l\) have expectation \(O(2^{-l/2})\), uniformly in \(N\). For times below one step the linear interpolation through \(R_0=0\) gives the same bound. Finite truncations are continuous, proving this joint convergence.

Suppose events \(A_{H,N}\) under arbitrary couplings of two inputs of marginal law \(\nu\) have probabilities at least \(p_H>0\) along the \(N\)-subsequences under consideration, with \(\log(1/p_H)=o(H)\). Take \(H\) through any sequence tending to infinity. First condition on \(A_{H,N}\), then sample \(i\) uniformly and independently from \(1,\ldots,H-2\). On **each** marginal the selected path \(X_{N,i}\), including its \(Z_b\)'s, has the ordinary Brownian limit in the order \(N\to\infty\) then \(H\to\infty\).

Here is a direct concentration proof. Use a bounded Lipschitz test of the path and the stated finite list, and temporarily work with the limiting Brownian profiles. Write
\[
 L_j=2^{j/2}\sup_{2^{-j}<t\le2^{1-j}}
                           |vB(t)-vB(2^{-j})| .
\]
The \(L_j,\ j\ge1\), are independent, identically distributed, with finite exponential moments by Brownian scaling and reflection. In profile \(i\), replace all Brownian increments before \(2^{1-i-l}\) by zero, leaving the later increments unchanged. The resulting test variables depend on at most \(l\) consecutive shells. In each residue class modulo \(l\) they are independent, so their empirical average differs from its expectation by any fixed positive tolerance with probability \(O_l(e^{-c_l H})\), by the bounded independent-variable exponential inequality.

The error in profile \(i\) in sup norm **plus** the errors in all the \(Z_b\)'s are bounded by
\[
                 C\sum_{j\ge i+l}(1+j-i)2^{-(j-i)/2} L_j .
\]
Indeed the \(r\)-th sup in \(Z_b\) sees only increments from shells \(j\ge i+r\), and summing over \(r\) counts each removed increment at most \(1+j-i\) times. The sum of these bounds over the profiles has coefficients of the independent \(L_j\)'s bounded by \(C_l'=C\sum_{n\ge l}(1+n)2^{-n/2}\) and total coefficient sum at most \(H C_l'\). Since \(\log\mathbb E e^{u L_j}\le C u\) for \(0\le u\le1\), exponential Markov at a fixed positive parameter bounds the probability that the average error exceeds any prescribed tolerance by \(O(e^{-cH})\) after choosing \(l\) large enough. The same expectation bound controls the change of mean. Thus the original average concentrates exponentially for each fixed bounded Lipschitz test and tolerance.

For fixed \(H\), transfer the upper bound for a closed deviation event by the joint weak convergence above, with a slightly reduced tolerance. Dividing by \(p_H\) still gives a vanishing probability as \(H\to\infty\). The conditional expectation of that average is exactly the expectation of the test at the randomly selected horizon. This proves the claim, without any independence of the two input paths under their coupling.

### 4.2. Two deterministic information bounds needed for this use of conditioning

At a comparison horizon \(M\), let \(x_M(t)=R_{\lfloor Mt\rfloor}/\sqrt M\) with interpolation. Let \(a_0=0.75,\ k=0.6\) be the fractions of CR, \(j_a=\lfloor\chi M a_0/\log2\rfloor\), \(m=\lfloor kM\rfloor\), and \(j_\beta=\lfloor\beta m/\log2\rfloor\), with \(\chi<\beta<\chi_2/2\) chosen as in [the early-list argument](review-one-reading.md). Then
\[
 \begin{split}
     d_{j_a}/\sqrt M&\le C_1 Z_{a_0}(x_M)+o_{\Pr}(1),\\
   -\log\Pr(Z_m^{\rm word}\mid Y_{j_\beta})/\sqrt M
               &\le C_1 Z_k(x_M)+o_{\Pr}(1).
 \end{split}                                                    \tag{PR6}
\]
The prefix in the second line is the sampled word and the cell is evaluated at its measured scalar. The superscript distinguishes it from the path functional. The errors vanish in the ordinary unconditioned law before any selection.

For the second estimate decompose the prefix into successively halved ranges, from the right, stopping at \(O(M^{1/3})\) signs. On a range \([u,w)\) with \(u=\lfloor w/2\rfloor\), use the proof of [Q42, §11.1](review-one-reading.md) at the intermediate precision \(\beta w\). The strict inequalities \(\chi<\beta<\chi_2/2\) justify the width comparisons. The sampled cost is at most \(\max_{u\le i\le w}R_i-R_w+C\log w\) outside a polynomially small exceptional probability. Passing to the final mesh loses another \(O(\log w)\) except on such an exception. The initial \(O(M^{1/3})\) signs cost \(O_{\Pr}(M^{1/3})\) by counting, all accumulated log errors are \(O(\log^2 M)\), and the sum of the exceptional probabilities tends to zero. The sum of the maxima is bounded by twice the indicated dyadic functional up to vanishing rounding errors. For the first line take the known prefix of length \(\lfloor a_0 M/2\rfloor\), giving the maximum over the remaining interval by [arcsine (1)](arcsine.md). Bound the difference from the actual log density by the just-proved prefix estimate, taking \(\beta<2\chi\) as well so the actual mesh is finer. The extra loss of the coarse-to-fine comparison is again negligible.


### 4.3. Why a subexponential-in-\(H\) overlap contradicts the record proof

Couple two samples independently conditional on the observed grid. Let \(A_{H,N}\) be disagreement within \(\lfloor2^{-H}N\rfloor\) digits. Suppose along some \(H\to\infty\) and arbitrarily large \(N\) for each \(H\) its probability has the lower bound \(p_H\) in §4.1. Write \(\mathbb P_H\) for conditioning on this event followed by the independent random choice of \(i\) there, and take \(M=M_i\). Apply the record argument of [CR](critical-reading.md) in the order
\[
                   N\to\infty,\quad H\to\infty,\quad K\to\infty .
                                                                  \tag{PR7}
\]
We have \(|Y-Y'|\le e^{-\chi N}\le e^{-\chi M}\), and the first discrepancy precedes \(M/2\). The crucial issue is that the domination factor \(1/p_H\) is not uniform in the second limit. We separate out the uses of Gaussian probabilities.

1. **The observable rise.** Use \(E_K\) of CR on the first path over \([a_0,b_0]\) at horizon \(M\). The cell-counting lower bound gives \(d_{j_b}/\sqrt M\ge x_M(b_0)-o_{\Pr}(1)\), for instance by using the prefix of length \(b_0M-M^{2/3}\) and the partial-sum modulus. Combine this with (PR6) and §4.1. In the limiting test \(Z_{a_0}(X)\le C_2\) has positive probability for a large fixed constant at a continuity point, and is independent of \(X(b_0)-X(a_0)\). Thus in the first two limits \(\mathbb P_H(E_K)\) has liminf at least \(\exp[-(K+C_3)^2/(2v^2(b_0-a_0))]\), with fixed \(C_3\), by imposing a strict margin on that Gaussian increment.
2. **Upper comparisons.** The two prefix-joint density rises differ after normalization by \(o_{\Pr}(1)\) from the functional \(M^k(b_0)-M^k(a_0)\) applied to the respective paths by (C1) of CR. Their upper tails after the first two limits are bounded by those of \(v\sqrt{b_0-a_0}|G|\), by §4.1. The absolute maxima through \(2M\) also have Gaussian tails there. Consequently (C2)–(C3) of CR hold after conditioning further on \(E_K\) in (PR7). Neighboring-cell and randomly translated grid comparisons still apply. Every unconditional \(o_{\Pr}(1)\) error vanishes in the first limit, since \(H,K\) and the finite list of comparison indices are then fixed. One works on subsequences where the rise event under \(\mathbb P_H\) has positive probability bounded away from zero at fixed \(H,K\), possible for every sufficiently large \(H\) at fixed \(K\) by step 1.
3. **The early list.** On the second sample (PR6) gives lists of at most \(\exp(C_4 A K\sqrt m)\) early words at each coarse cell, by retaining posterior entries above the reciprocal. For \(A\ge1\) the failure probability **under \(\mathbb P_H\)** in the first two limits is at most \(C e^{-c A^2K^2}\), by the Gaussian upper tail of \(Z_k\) and §4.1. Choose \(A\) to beat the Gaussian rate in step 1. This is the only nonvanishing probability loss of [Q48](review-one-reading.md). The list size is unchanged. Occupation errors, the exponential trial-union remainder and the exclusion of runs of linear length all vanish in the first limit at fixed \(H,K\), using §1 above for approximate matching. Thus the comparison excludes the required positive fraction of matching eligible indices with a sufficiently large fixed suffix length independent of \(H,K\).
4. **Marked scales.** The predictable visit estimates, [CT11](critical-tangents.md), the empirical finite-window bounds and local grid TV estimates in CR §§2–4 have deterministic leading terms on the capped event (C3), plus errors vanishing at fixed \(H,K\). For the summable ancestor bounds of [Q54–Q55](review-one-reading.md), keep terms up to a fixed \(J_1\) by the predictable visit estimate with constants multiplying \(K\sqrt M\), independent of the conditioning probability. Beyond \(J_1\) use the unconditional summable expectation bound for the count divided by \(\sqrt M\), with the finite conditioning factor at each fixed \(H,K\). After the first limit send \(J_1\to\infty\) with \(H,K\) fixed. This leaves the same uniform summable leading bounds as in CR before the next limits. The polynomial past domination and limiting center uniqueness conditions follow as there.

Specifically, set \(Q=K\sqrt M\) separately at the chosen horizon. Steps 1, 2 and 4 give CR's bounded-mass sampling of common eligible scales, weighted by the observable fair defects divided by \(Q\), with total mass bounded below in the iterated limit. One may diagonalize (PR7) over the countably many fixed tests. Near equality of observed and prefix-conditioned increases and [CT7](critical-tangents.md) force proportional limiting sceneries. The endpoint and crossing argument in CR §§4–5 makes the two limiting triples equal. Thus the sampled mass of terminal matches of **every fixed length** approaches the selected mass. The terminal words are distinct by the initial discrepancy. Each terminal index carries only bounded weight before division by \(Q\). Step 3 contradicts this for one sufficiently large fixed length.

It follows that \(p_H^*=\limsup_N\Pr(A_{H,N})\) satisfies \(\liminf_{H\to\infty}-\log(p_H^*)/H>0\), with \(+\infty\) at zero. Otherwise take \(p_H=p_H^*/2\) on a contrary subsequence. The estimates allow arbitrary deterministic grid translations throughout. The posterior disagreement probability equals expected one minus the sampled posterior and dominates optimal error. Monotonicity and dyadic comparison give (PR5). For the entropy assertion use the second-moment bound \(O(k)\) for sampled log loss at \(k\le c_5N\) from [RC1](review-critical.md) and Cauchy–Schwarz on the event that the sampled posterior is below \(1/2\). Its complementary unscaled log loss is bounded by \(\log2\). This proves PE.


## 5. Propagation of contacts, with the information needed at earlier fractions

Use the joint clock limits of [A1–A8](full-arcsine.md) on arbitrary bounded time horizons. Write \(D(t)=D(0,t)\), \(M(t)=\max_{[0,t]}X\), and let \(\mathcal C=\{s>0:D(s)=X(s)\}\). Since \(D\ge M\), these are global record times. Almost surely the following propagation holds simultaneously:
\[
        s\in\mathcal C,\quad s\le t\le s/\theta
                    \quad\Longrightarrow\quad D(t)=M(t).
                                                               \tag{PR8}
\]
Indeed for \(s<t<s/\theta\) choose a rational \(w<s\) with \(w>\theta t\). At \(s\) one has \(M^w(s)=M(s)=D(s)\), and the increment domination in (A1) with equality (A2) for the later prefix gives
\[
          D(t)\le D(s)+M^w(t)-M^w(s)=M(t)\le D(t).
\]
Use continuity at the endpoint. The argument first takes the common full-measure set of inequalities for rational prefixes, so no adaptedness of the subsequently chosen \(s\) is required.

A consequence also valid at **early** requested fractions \(0<a<T\) is the bound
\[
        \liminf_N S_N(a,T)\ \ge\
             \Pr\{\mathcal C\cap(a,T)\ne\varnothing\}
        \ \ge\ \int_a^T\frac{c(s)}{\pi\sqrt{s(T-s)}}\,ds .        \tag{PR9}
\]
Here \(S_N(a,T)\) uses prefix length \(\lfloor aN\rfloor\) and log resolution \(\chi NT\), with either bounded mesh rounding or an arbitrary deterministic grid translation, and the liminf follows the indicated joint law. The function \(c(s)\) is the contact density (A6). In the strict late range this agrees with (A7). In the early range contact opportunities can accumulate before the time of the last maximum.

For the first bound, each occurrence of \(s\in\mathcal C\cap(a,T)\) gives rational numbers \(w,t\) with \(a<w<s<t<T,\ w>\theta t\) and
\[
                        D(t)=M^w(t),
\]
by (PR8). Conversely equality at any such pair implies a contact at a maximizing point in \([w,t]\), since \(D\) is nondecreasing and dominates \(X\). Thus the event is a countable union of late tests. For every fixed finite sublist, (A4) gives convergence of the sampled prefix posterior probabilities to the indicated equality indicators, jointly by passage to a further joint limit and uniqueness as functions of the clocks. Recovering a longer prefix implies recovering every shorter requested prefix. For nested grids, posterior success at a coarser time transfers in probability to the finer time on the event of coarse success. Explicitly, on the coarser cells whose maximum posterior exceeds \(1-\eta\), choosing the coarse maximizer errs in total probability at most \(\eta\). The expected disagreement of two independent posterior samples at the finer cell on those coarse cells is at most \(2\eta\) by comparing both to that guess. This bounds expected one minus the sampled finer posterior. For an arbitrary terminal translation use the nested grid chain with that same origin; the earlier coarse tests have the same limit by the grid comparison in A8. Use the union bound for each fixed finite list, send \(\eta\) down to zero and exhaust the countable list. This proves the first bound, with no advance knowledge by the estimator of the successful comparison time.

For the second bound use the level hitting times \(\tau_y\) of (A7). On every path the integral
\[
       \epsilon^{-1}\int_0^\infty
          {\bf1}_{\{a<\tau_y<T,\ D(\tau_y)=y\}}
                 {\bf1}_{\{M(T)<y+\epsilon\}}\,dy
\]
is bounded by the indicator of the middle event in (PR9), whether or not any last-maximum identity holds at early fractions. Its expectation tends to the right side of (PR9) by the strong Markov and Abel calculation of (A7). This proves (PR9).

**An obstruction to noncontact.** Suppose \(\mathcal C\) meets \((0,T)\) and let \(s\) be any such contact. If \(D(T)>M(T)\), there must be an open excursion interval of \(X<M\) starting after or at \(s\) with endpoints \(\ell,r\) in the global record set such that \(r>\ell/\theta\), allowing \(r\) to be the first subsequent return beyond \(T\). To see this directly, the last contact \(s_0\le T\) satisfies \(s_0/\theta<T\) by (PR8). There can be no record in \((s_0,s_0/\theta]\), as any such record would again be a contact. Thus \(X<M\) strictly throughout this interval, and Brownian recurrence gives the next return strictly later. A failure of the exact law therefore requires a mechanism across long excursions. Local record propagation alone cannot rule it out.

Theorem PE and (PR9) bound different aspects of the missing equality. They do not imply \(c(s)=1\) or the full prescribed-chart arcsine formula.


## 6. Boundary-window audit and the possible pointwise first-passage defect

The formulas in [A9–A14](full-arcsine.md) pass these checks.

* In A9 the earlier event is measurable in the limiting past at a deterministic horizon and has probability bounded below by a constant times \(\sqrt\delta\) uniformly across subsequential clocks by PR1. Thus reflection controls the conditional drawdown. Joint use of A4 at finitely many later times tests the same driving path.
* In A11 the shifted logarithmic mean costs at most \(2|\log x|/\log R\) by boundedness. In A12 dilation continuity in \(L^1\) of the horizon density gives uniformity over contact densities. For fixed terminal time the extra argument A13 is essential.
* At the first contact after \(w\), the running maximum is attained and (PR8) applies through \(w/\theta\). Strong Markov gives the kernel of A14. With zero value at and before its singular argument the kernel is lower semicontinuous, so its almost-everywhere upper bound after scaling by \(\sqrt s\) holds everywhere. This supplies the integrable majorant in A13 for each specified \(T\). The boundary coefficient and fixed-time ratio hold along **each selected clock law**. That argument alone gives no uniform convergence over varying clocks and endpoints.

In [critical-transfer §§3–4](critical-transfer.md) the late use of FT1 is valid. The strict linear margin absorbs fixed-factor radius enlargements. When dropping the bin condition one keeps only dyadic bin values for which the finite-history estimate applies at that deterministic length. The first-passage proof also works, since the simultaneous levels are correctly identified modulo the countably many plateau values of the monotone clock. FT6 is an almost-everywhere identity; FT7 holds at every fixed horizon.

One can localize the difference precisely. Use \(k,\mathcal L\) from FT6 and \(c_-\) from A13. At every \(T>0\),
\[
 e(T)=\frac{v(1-c_-(T))}{\sqrt{2\pi T}}
                -\int_{s<T,\ x>0} k(T-s,x)\,\mathcal L(ds,dx)\ge0
\]
by lower semicontinuity of both \(c_-\) and the scaled convolution, whose sum is one almost everywhere. For \(r=T-s>0\) write
\[
 H_h(r,x)=\frac{e^{-x^2/(2v^2r)}}{2\sqrt{hr}}
   \begin{cases}
    1,&r\le h,\\
    \operatorname{erf}\!\left(\dfrac{x}{v\sqrt{2r}}
                       \sqrt{\dfrac{h}{r-h}}\right),&r>h .
   \end{cases}
\]
For every \(\eta>0\) one has
\[
       e(T)=\lim_{h\downarrow0}\int_{0<T-s\le2h,\ 0<x<\eta\sqrt{T-s}}
                         H_h(T-s,x)\,\mathcal L(ds,dx).           \tag{PR10}
\]
Indeed substitute \(z=\sqrt{(T-t)/(t-s)}\) into the inner integral of FT8 at \(a=T-h\). Dividing by \(2\sqrt h\) gives exactly \(H_h\). The prefactor and A13 identify the full limiting integral with the first term in \(e(T)\). For \(r>2h\) use \(\operatorname{erf}(u)\le2u/\sqrt\pi\) to get \(H_h\le\sqrt2\,k(r,x)\), and the pointwise limit is \(k(r,x)\). For \(r\le2h\) and \(x\ge\eta\sqrt r\) one has \(H_h\le C_{v,\eta}k(r,x)\) by \(\operatorname{erf}\le1\). Dominated convergence proves PR10. Thus any unaccounted pointwise term must arise from strict off-contact increases at gaps small even on the diffusive scale. This caveat does not affect A13, FT7 or the integrated FT8.
