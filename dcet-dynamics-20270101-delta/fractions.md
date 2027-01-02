# Fractional reading at every strength

Fix any sufficiently small critical cosine strength. Use [the two experiments of the preceding note](review-decoding.md). In the first, a finite or infinite initial chart \(q\) is arbitrary and the input is \(\nu\). In the second, chart and input are stationary \(\lambda(dp)\nu_p(dz)\), with the chart known. Write \(L=\chi N\), \(k=\lfloor aN\rfloor\), \(0<a<1\). Use a grid of mesh \(e^{-L}\), with any translation measurable in the known initial chart. Let \(P_{N,a}\) be the conditional probability of the sampled word of length \(k\) given the chart and sampled grid cell. Denote optimal exact-word success by \(S_N(a)\). All constants below can depend on the fixed experiment.

**Fraction theorem.** In both experiments, for each fixed \(a\in(0,1)\), uniformly in the initial chart in the first experiment and in the grid translations,
\[
 \begin{split}
 \limsup_N \Pr\{-\log P_{N,a}\le x\sqrt N\}
                       &\le C(\sqrt{1-a}+x)\quad(x\ge0),\\
 \limsup_N S_N(a)      &\le C\sqrt{1-a}.
 \end{split}                                                    \tag{F1}
\]
The constant \(C\) is independent of \(a,x\). The exponent \(1/2\) in the second line cannot be improved as a general assertion. At almost every critical strength the empty-chart limit is \((2/\pi)\arccos\sqrt a\sim(2/\pi)\sqrt{1-a}\), by [the January theorem](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md).

There is also a positive bound on error far from the horizon. Put \(a_*=\chi/\chi_2\) in the first experiment and \(a_*=0\) in the stationary experiment. Uniformly as above, for each \(a>a_*\), writing \(u=a-a_*\),
\[
        \liminf_N \Pr\{-\log P_{N,a}\ge c u\sqrt N\}\ge c u .
 \tag{F2}
\]
Consequently the optimal error has liminf at least \(c u\), and the conditional entropy divided by \(\sqrt N\) has liminf at least \(c^2u^2\). In particular (F2) holds for the actual empty chart above the fraction \(\chi/\chi_2\), which approaches \(1/4\) in the weak cosine family.

## 1. A walk with marks dependent on the increments

The next comparison permits arbitrary correlation between a mark and its own increment. Take independent identically distributed pairs \((X_i,V_i)\), where the first marginal is a standard Gaussian and the second is uniform on \([0,1]\). Start a walk at \(y\). Before step \(i\) kill it if its current position is negative and \(V_i>1-p\), where \(0<p\le1\). Otherwise add \(X_i\). For \(n\ge1\),
\[
 \Pr_y\{\text{survive }n\text{ tests}\}
       \le \frac{C(1+y_++p^{-1/2})}{\sqrt n}.
 \tag{F3}
\]

**Proof.** The probability \(q_l\) that \(l\) consecutive partial sums of a free walk from zero are negative is \(\binom{2l}{l}/4^l\asymp(l+1)^{-1/2}\). Indeed the unique maximum among times \(0,\ldots,l\) falls at \(j\) with probability \(q_j q_{l-j}\), by reversal, symmetry and independence. Summing and taking generating functions gives \((\sum q_l z^l)^2=1/(1-z)\).

From any negative starting position a negative excursion is killed before returning to the nonnegative half-line with probability at least \(c\sqrt p\). To see this, choose \(m=\lceil K/p\rceil\) with \(K\) a large absolute constant. Couple to the free walk from zero and require its first \(m-1\) partial sums to be negative. This event has probability \(q_{m-1}\) and ensures that all \(m\) tests would be at negative positions. The probability of this event with no kill is at most
\[
            q_{\lfloor m/2\rfloor}(1-p)^{m-\lfloor m/2\rfloor}.
\]
Only the first half of the partial-sum tests and the last half of the mark tests were retained. This is at most \(q_{m-1}/2\) for large \(K\). Thus the expected number of negative excursions entered is \(O(p^{-1/2})\). The expected total number of negative tests, including the killing test, is at most \(1/p\) by the conditional hazard at each such test.

A free nonnegative excursion starting at \(w\ge0\) has expected duration truncated at \(n\) at most \(C(1+w)\sqrt n\). For completeness let \(h=\sqrt n\) and first take \(w\le h\). Stop at the first exit from \([0,h]\) or time \(n\). Conditional on either exit, the overshoot has bounded first and second moments uniformly, since for \(b,t\ge0\)
\[
             \Pr(X>b+t)/\Pr(X>b)\le e^{-t^2/2}.
\]
The stopped mean gives probability of upper exit at most \((w+C)/h\). For the stopped value \(Y\), the positive contribution to \(Y^2-hY\) is at most \(O(h+1)\) in expectation by the overshoot bounds. Hence the stopped second-moment identity bounds expected stopped time by \(h w+O(h+1)\). Charge another \(n\) on upper exit. This proves the claim, trivially also for \(w>h\).

At a successful return to the nonnegative half-line a mark test may bias the overshoot. Nevertheless the expected entrance height **times the indicator of a successful return**, per negative excursion, is bounded uniformly. At an eligible step starting from \(-b<0\), omit its mark restriction and use \(\mathbb E(X-b)_+\le C\Pr(X\ge b)\). Summing over the possible return steps costs at most \(C\), since the events of being still in the excursion and crossing at that step, whether killed there or not, are disjoint. Future increments after a successful return are fresh. Thus the expected total duration through killing, truncated at \(n\), is at most
\[
             1/p+C\sqrt n(1+y_++p^{-1/2}).
\]
Divide by \(n\) when \(np\ge1\) and use the trivial probability bound otherwise. This proves (F3).

## 2. The square-root estimate

Use the statistics \(D_j(r)\), \(R_j=S_j(\psi-\phi)\), \(s_j=L+\log W_j\) and local mass comparisons [(12)–(13)](review-decoding.md). Write \(v>0\) for the asymptotic standard deviation of \(\psi-\phi\). It suffices to take \(a\) sufficiently close to one. Put \(\delta=1-a\),
\[
          r=2\chi\delta N,\qquad m=\lceil C_0 r\rceil,\qquad b=3m ,
\]
where \(C_0\) is large enough for the padded-block estimates and \(6C_0\chi>2\). Take \(n=\lfloor c_0/\delta\rfloor\) for a sufficiently small fixed \(c_0>0\). Choose \(\delta\) small enough for \(n\ge1\). At
\[
                 j_i=k-ib,\qquad e_i=j_i+m,\qquad 0\le i\le n
\]
all blocks \([e_i-b,e_i)\) fit in the one-sided sequence for large \(N\). The final block in chronological order may extend beyond \(N\), which is allowed for this comparison. The width law gives \(s_k\le r\) and \(s_{j_i}\ge r\) for \(1\le i\le n\) with probability tending to one. Thus simultaneously
\[
        -\log P_{N,a}\ge R_{j_i}+D_{j_i}(r)-R_k-D_k(r)-O(\log N)
                    \qquad (1\le i\le n).
 \tag{F4}
\]

To separate blocks, form the increment and corrected mark
\[
 X_i^{(N)}=\frac{R_{e_i}-R_{e_i-b}}{v\sqrt b},\qquad
 Y_i^{(N)}=\frac{D_{j_i}(r)-(R_{e_i}-R_{j_i})}{v\sqrt b}.
\]
Subtracting the final part of each increment is essential. In these variables the main right side of (F4) divided by \(v\sqrt b\) is
\[
             Y_i^{(N)}-Y_0^{(N)}-\sum_{l=0}^{i-1}X_l^{(N)} .
 \tag{F5}
\]
Make both variables functions of the block by padding to a fixed future at \(e_i\) and dropping its first \(g=\lfloor N^{1/4}\rfloor\) summands from the full increment. The bounded distortion of a Hölder sum costs \(O(1)\) for padding, and the deletion costs \(O(g)\) before normalization. The \(D\) statistic is already a function of the final \(2m\) symbols of the block. Consequently (F5) has only \(o(1)\) additional error. The resulting pairs are identically distributed and asymptotically independent in total variation, by the relative mixing estimate in [§1 of the preceding note](review-decoding.md) and the intervening gaps of length \(g\). Here \(a\) is fixed as \(N\to\infty\), so the number of pairs is fixed.

Replace each padded mark \(Y\) by its randomized distributional rank
\[
          V=F_Y(Y-)+U'\big(F_Y(Y)-F_Y(Y-)\big)
\]
where \(U'\) is an auxiliary independent uniform variable, fresh at each block. Thus \(V\) is uniform on \([0,1]\) and \(V_i>V_0\) implies \(Y_i\ge Y_0\). No tightness of the original marks is needed. From any subsequence extract one on which the padded increments and ranks converge jointly to independent identically distributed pairs \((X_i,V_i)\). The first marginal is standard Gaussian by the central limit theorem and the second is uniform. The dependence within each pair remains arbitrary.

If \(-\log P_{N,a}\le x\sqrt N\), then in the limit no step \(1\le i\le n\) may have simultaneously
\[
       V_i>V_0,\qquad
       X_0+\sum_{l=1}^{i-1}X_l+\frac{x}{v\sqrt{6C_0\chi\delta}}<0.
\]
More precisely, by (F4)–(F5), each such event with a fixed strict margin in the second inequality excludes the small-loss event outside a set of vanishing probability. Apply the open-set bound to the finite union and send the margin down to zero. Conditional on the initial pair, this is survival for (F3), with \(p=1-V_0\) and start \(X_0+x/(v\sqrt{6C_0\chi\delta})\). Since \(\mathbb E p^{-1/2}=2\), (F3) bounds the limiting upper probability by
\[
                     C(1+x/\sqrt\delta)/\sqrt n
                         \le C'(\sqrt\delta+x).
\]
The bound holds for every extracted limit. This proves the first part of (F1). The chance of correctly guessing an entry whose posterior is at most \(e^{-x\sqrt N}\) is at most that number, for any decoder. Send \(x>0\) down to zero after taking the limit to obtain the second part.

## 3. Moving a stationary error to any prescribed chart

For a stationary chart at precision \(s\) and requested length \(\lfloor\alpha s\rfloor\), [the telescoping argument for (16)](review-decoding.md) gives
\[
    \liminf_{s\to\infty}
       \Pr\{P\le \exp(-c\alpha\sqrt s)\}\ge c\alpha
                     \qquad(0<\alpha\le 1/\chi).
\]
Indeed in that proof the number \(B\) of deterministic segments can be taken at most \(C/\alpha\), with the fixed starting constants from (15). Both the threshold coefficient and the probability bound are proportional to \(1/B\). This proves stationary (F2).

For prescribed \(q\), couple the input \(z\sim\nu\) to its stationary infinite history \(p\). Fix \(u=a-\chi/\chi_2>0\), and put
\[
        m=\lfloor(\chi/\chi_2+u/2)N\rfloor,\qquad
        \ell=\lfloor uN/3\rfloor .
\]
Then \(m+\ell\le k\) eventually. With high probability the sampled second width \(B_{Z_m}\) is at most \(e^{-L}\) by the strict margin in its exponent. One can choose a fixed continuation for evaluating this width on each prefix, using bounded distortion.

At shift \(m\) give the stationary decoder its new history \(p_m\), which determines \(Z_m\) and \(p\), and the cell of mesh \(e^{-L}\) in the normalized chart \(T_{p_m}\). The stationary bound gives probability at least \(c_1u\) in the liminf of sampling an \(\ell\)-word whose posterior for these data is at most \(e^{-c_1u\sqrt N}\). Inside any such cell and fixed history with small second width, all the possible \(T_q\) values of the original sequences lie in an interval of length \(O(e^{-L})\). Indeed the exact restriction in chart \(p\) gives original \(T_p\) diameter at most \(e^{-L}\). For any pair \(z,z'\) in that original prefix, [D3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md) gives
\[
      |T_q(z)-T_q(z')|\le C\big(|T_p(z)-T_p(z')|+B_{Z_m}\big)
\]
by the common prefix and decreasing second widths.

List, from the boundedly many possible \(q\)-cells, all original \(k\)-words of posterior above \(e^{-c_1u\sqrt N/2}\), using the original law \(\nu\). Retain their segments from positions \(m\) through \(m+\ell-1\). This list has at most \(C e^{c_1u\sqrt N/2}\) entries, determined by the shifted history and cell. The probability of sampling a listed entry of shifted posterior at most \(e^{-c_1u\sqrt N}\) is thus at most \(C e^{-c_1u\sqrt N/2}\). This proves (F2) upon decreasing \(c\). It does not require the two posteriors to come from the same conditioning.

## Review and limits

I find no gap in (12)–(16) of [review-decoding.md](review-decoding.md). The radius comparison in (12) uses the smaller radius for an upper bound on the density of a larger sampled ball and is made conditional on the prefix. The padded blocks in (14) need only their mutual mixing, with no independence from the path of \(R\). The shifted cell in (16) uses a mesh determined by the shifted infinite history. The posterior list comparison there therefore uses an actual conditional law.

The argument here proves the sharp general exponent near the full budget. It gives neither the exact arcsine coefficient at arbitrary exceptional strengths nor a lower success estimate there. For arbitrary initial charts the positive-error result in (F2) does not reach fractions at or below \(\chi/\chi_2\). At that threshold the second width in the chart comparison need no longer be smaller than the grid mesh with high probability.

The proof of (F1) is independent of the second width, dimension formula and exact inverse. It applies to an affine restriction family on a finite full shift with a Hölder Gibbs input if charts forget common reversed prefixes exponentially, child width ratios are uniformly bounded inside \((0,1)\), and the log width is a Hölder Birkhoff sum up to bounded error. The remaining hypotheses are the critical equality of mean costs and nonzero asymptotic variance of the log mass-to-width potential. These are precisely the ingredients of the padded comparison, mixing and Gaussian limit used in §2. The stationary part of (F2) has the same generality.
