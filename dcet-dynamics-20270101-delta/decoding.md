# The critical inverse on moving charts

Fix any small positive critical cosine strength in [the January critical theorem](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md). Write \(\nu\) for the stationary sign law, \(\lambda(dp)\nu_p(dz)\) for its two-sided extension and \(T_p\) for the normalized charts of [the all-parameter dimension proof](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md). Use \(d(z,z')=\exp(-|z\wedge z'|)\). The Lyapunov exponents are \(\chi,\chi_2\), with \(h=\chi\) and \(\chi_2>\chi\). This note needs no exceptional set of strengths.

## 1. A recurrence obstruction

**Theorem.** For \(\lambda\)-almost every infinite chart \(p\), the almost-sure inverse of \(T_p\) has no Hölder restriction to a set of positive projected measure, of any positive exponent. The statement also forbids every positive-\(\nu\)-mass subset of the input on which \(T_p\) has a Hölder inverse. For **every** initial chart, including the empty chart, no such subset can have inverse exponent greater than \(1/\chi_2\).

In fact a typical chart has the following stronger property at almost every input. For each \(a>0\) let \(f_a(t)\) be the fraction of the mass in the sampled ball of radius \(t\) lying in the sampled prefix of length \(\lfloor a\log(1/t)\rfloor\). Then
\[
               \limsup_{t\downarrow0}
       \frac{-\log f_a(t)}{\sqrt{\log(1/t)}}=+\infty .
\]

**Proof.** Use the stationary extension, its shift \(F\), \(p_j=z_{j-1}\cdots z_0p\), \(Z_j=z|_j\), and the normalized width \(W_j\) of the sampled cylinder. All one-step width ratios lie in \([c_-,c_+]\subset(0,1)\). For \(t>0\) put
\[
 A_k(p,z,t)=\nu_p\{x:x|_k=Z_k,\ |T_p(x)-T_p(z)|\le t\}.
\]
The exact restriction formula and conditional probability multiplication give
\[
 A_{j+l}(p,z,t)=\nu_p[Z_j] A_l(F^j(p,z),t/W_j).
 \tag{1}
\]
Use compatible versions simultaneously at every depth on a joint full-measure set.

Suppose for some \(a>0\) there is a positive-measure set \(E\) of pairs where
\[
 A_0(p,z,t)\le e^{C\sqrt{\log(1/t)}} A_{\lfloor a\log(1/t)\rfloor}(p,z,t)
                   \quad (0<t<t_0).
 \tag{2}
\]
Here \(C<\infty\) and \(0<t_0<1\) are fixed by countable exhaustion. These tests can use countably many radii, taking limits from above and including the countably many jumps of the floor function. Decreasing \(a\) only weakens them.

Take a deterministic terminal depth \(n\) and work at \(t=W_n\). For \(j<n\), the radius \(t/W_j\) has negative logarithm at least \(\ell(n-j)\), with \(\ell=-\log c_+>0\). Choose \(0<\gamma<\min(1/8,a\ell/8)\). For all large residual depths \(r=n-j\), a visit to \(E\) at \(j\) gives
\[
 A_j(p,z,t)\le e^{C'\sqrt r} A_{j'}(p,z,t)
       \qquad (j\le j'\le j+4\gamma r).
 \tag{3}
\]
This follows from (1), (2) and monotonicity in prefix length, with \(C'=C\sqrt{-\log c_-}\).

With probability tending to one as \(M\to\infty\), uniformly in \(n\), each integer \(r\in[M,n]\) has a visit in
\[
        n-r\le j\le n-r+\gamma r .
\]
Indeed the backward ergodic theorem applied at \(F^n(p,z)\) gives a positive asymptotic count divided by \(r\) in these backward annuli, and stationarity makes the law of this test independent of \(n\). Choose \(M\) also large enough for (3). The first visit, for \(r=n\), may be later than zero. To control \(A_0\), start on \(E\) itself at time zero. From any visited \(j\) with \(r=n-j\ge 2M\), apply the annulus test at \(\lfloor(1-2\gamma)r\rfloor\). The next visit advances between \(\gamma r\) and \(4\gamma r\), enlarging \(M\) for rounding. Thus after \(O(\log n)\) comparisons the residual depth is at most \(2M\). Uniformly positive one-step sign probabilities give
\[
             A_0(p,z,W_n)\le \exp(C''\sqrt n+O(M))\,\nu_p[Z_n]
 \tag{4}
\]
on \(E\) outside a set of arbitrarily small probability. Here \(C''=C'/(1-\sqrt{1-\gamma})\) by geometric summation, independently of \(M\).

On the other hand, with probability tending to one,
\[
                    A_0(p,z,W_n)\ge n^{-3} W_n/2.
 \tag{5}
\]
For each \(p\) and mesh \(2^{-k}\), the mass of points in cells of mass below \(n^{-3}2^{-k}\) is \(O(n^{-3})\) on \([0,1]\). Use the \(O(n)\) possible meshes immediately below \(W_n\) and the inclusion of the sampled cell in the ball.

By bounded distortion and conditional Gibbs comparability,
\[
 \log(\nu_p[Z_n]/W_n)=S_n(\psi-\phi)(z)+O(1).
\]
Divided by \(\sqrt n\) this has the nondegenerate centered Gaussian limit of [the critical proof, §§4 and 8](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md), also under restriction to \(E\). For the latter assertion one can average the indicator of \(E\) over finitely many shifts, costing \(o(1)\) in a bounded Lipschitz test of the normalized sum, then let the number of shifts grow by ergodicity. Thus on a fixed positive fraction of \(E\) the log ratio is less than \(-(C''+1)\sqrt n\). Take \(M\) large enough that the excluded annulus event is smaller than half this mass and then \(n\) large. This contradicts (4) and (5).

This proves the ball assertion by countable exhaustion in the constants and rational \(a\). By disintegration it holds on a common full-measure set in almost every chart. It also holds along any prescribed sequence of grids of mesh \(2^{-k}\), using the sampled cell in place of the ball. Indeed take \(2^{-k}\le t<2^{1-k}\). The cell lies in the ball and uses at least as many requested signs at rate \(a\). The ball meets only a bounded number of neighboring cells. Summing neighbors bounds the probability of the sampled cell having less than \(k^{-2}\) times their total mass by \(O(k^{-2})\). Thus the cell posterior costs at most a polynomial factor in the comparison, almost surely.

If a measurable subset of inputs has a Hölder inverse of exponent \(\alpha>0\), then for a center in the subset its other points in the observed ball share the first \(\lfloor a\log(1/t)\rfloor\) symbols for all small \(t\), for any \(0<a<\alpha\). Differentiation of the projected restriction with respect to the projected probability gives a strictly positive limiting mass fraction at almost every point of the restriction. This contradicts the ball assertion. One can take a compact positive-mass subpiece throughout. The two conditional and unconditional input probabilities are equivalent.

Finally let \(q\) be arbitrary and suppose the inverse on a positive input piece has exponent \(\alpha>1/\chi_2\). For a split at \(m\) its chart separation is at least \(c\exp(-m/\alpha)\). On a uniform positive subpiece the second width \(B_{Z_m}\) is eventually at most \(\exp(-m(\chi_2-\eta))\) with \(\chi_2-\eta>1/\alpha\). The comparison [D3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md) gives
\[
       |T_q(z)-T_q(z')|\le C\bigl(|T_p(z)-T_p(z')|+B_{Z_m}\bigr)
\]
for every \(p\) and \(m\ge1\). Restrict to one sufficiently long common cylinder so the error is absorbed for all pairs. This transfers the Hölder inverse to every typical chart, a contradiction. \(\square\)

## 2. The last square-root window is unreadable in every chart

For this section let the starting chart \(q\) be arbitrary, finite or infinite, and use \(\nu\) as input. Let \(Q_N\) be any deterministic grid of mesh \(\delta_N=e^{-\chi N}\). For \(k=N+t\sqrt N+o(\sqrt N)\), with \(t\) any fixed real number, let \(P_{N,k}\) be the probability assigned to the sampled word \(Z_k\) by its posterior given the sampled cell. Let \((B_U,B_\phi)\) be the joint Brownian limit of normalized partial sums of \(U=\psi-\phi\) and \(\phi+\chi\). In particular \(B_U\) has variance rate \(v^2>0\).

**Theorem.** At every critical strength, uniformly in the initial chart and grid translation,
\[
 \liminf_N\Pr\left\{\frac{-\log P_{N,k}}{\sqrt N}>x\right\}
 \ \ge\
 \Pr\left\{\max_{0\le s\le1}B_U(s)-B_U(1)
                  +(\chi t-B_\phi(1))_+>x\right\}
 \tag{6}
\]
for every real \(x\). In particular the optimal probability of exact block recovery tends to **zero**, even when one gives up any fixed multiple of \(\sqrt N\) signs from the nominal budget. The same holds on every fixed positive-mass restriction of the input, even if the decoder knows the restriction. Also
\[
 \liminf_N\frac{H(Z_k\mid Q_N(T_q))}{\sqrt N}
 \ \ge\ v\sqrt{2/\pi}+\mathbb E(\chi t-B_\phi(1))_+ .
 \tag{7}
\]
One can replace \(N\) by the real number \(\log(1/\delta)/\chi\) for any meshes \(\delta\downarrow0\). By diagonal choice, the zero-success conclusion holds even for \(k=N-L_N\sqrt N\) with some deterministic \(L_N\to\infty\) depending on the strength. No explicit growth rate for this last sequence is asserted.

**Uniform input estimate.** For \(s\to\infty\), uniformly in charts \(p\), if \(z\sim\nu\),
\[
    \nu\{x:|T_p(x)-T_p(z)|\le e^{-s}\}
                      \le \exp(-s+o_{\Pr}(s)).
 \tag{8}
\]
Only the indicated one-sided inequality in probability is used. This is the uniform-probability version of [D17–D18](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md). To check the quantifier, for each loss tolerance choose one strictly positive continuous stationary trial predictor with expected log loss below that tolerance, available since \(b=0\). Through \(m=\lfloor(1-\eta)s/\chi\rfloor\) trials, the common-prefix approximation of the history is uniform in \(p\). The error in the rescaled cell center is at most \(e^{-s}/W_m\), exponentially small with probability tending to one uniformly by \(W_m\asymp\exp S_m\phi\). Thus the ergodic log loss bound uses a single stationary sample and has uniform exceptional probability. The trial-to-true posterior likelihood test costs at most \(e^{-\eta s}\) for each chart. The sampled cylinder has mass \(\exp(-mh+o_{\Pr}(s))\), and the probability of a ball exceeding its cell mass by a factor \(e^{\eta s}\) is at most \(3e^{-\eta s}\) by summing neighbors. Send the tolerance and \(\eta\) to zero. The same probability bound, up to fixed factors, applies under conditioning on any preceding word by Gibbs comparability. There is no assertion here of one common exceptional set for all \(p\).

**Proof of (6).** Denote the sampled cell mass by \(M_0\), and its submass in the sampled prefix by \(M_k\). All widths below are those of chart \(q\). For \(l\le N-N^{2/3}\), the width \(W_l\) is at least \(\delta_N\) simultaneously with probability tending to one by the centered maximal inequality for \(\phi+\chi\). Inside each length-\(l\) word the number of possible cells is at most \(2+W_l/\delta_N\). The probability within the word of sampling one whose relative mass is below \(N^{-3}/(2+W_l/\delta_N)\) is at most \(N^{-3}\). Maximizing over the sampled prefixes and using bounded distortion gives
\[
 \log(M_0/\delta_N)\ge
                 \max_{0\le l\le N-N^{2/3}} S_l U-O(\log N)
 \tag{9}
\]
with probability tending to one.

Set \(s_k=\chi N+\log W_k\), known from the sampled word. In its restricted chart the cell has width \(e^{-s_k}\). This random \(s_k\) is \(O_{\Pr}(\sqrt N)\). Conditioning on the word, (8) implies
\[
      \log (M_k/\nu[Z_k])\le -(s_k)_++o_{\Pr}(\sqrt N).
\]
Indeed on \(s_k\le\eta\sqrt N\) use the trivial bound and on \(\eta\sqrt N<s_k<L\sqrt N\) use (8) uniformly. Then take \(L\) large and \(\eta\) small. Consequently
\[
       \log(M_k/\delta_N)\le S_k U-(-s_k)_++o_{\Pr}(\sqrt N).
 \tag{10}
\]
Subtract (10) from (9) and use the joint functional central limit theorem, noting \(s_k/\sqrt N\Rightarrow B_\phi(1)-\chi t\). The open-set inequality gives (6). The first term on its right has the law of \(v|G|\), with \(G\) standard normal, by reversal and reflection. It is strictly positive almost surely. Hence \(P_{N,k}\to0\) in probability. The success of any decoder is bounded by \(\sqrt{\mathbb E P_{N,k}}\), since the largest cell posterior entry is bounded by the Euclidean norm of the vector. A restriction to any fixed event increases the success bound by at most the reciprocal of its probability. Finally integrate the tail bound using Fatou to obtain (7). \(\square\)

The upper bound on success uses neither a parameter average nor exact measurability of the infinite past. The term \((\chi t-B_\phi(1))_+\) comes from the random misalignment of word depth and width at the terminal scale.

## 3. Finite-resolution failures inside the linear range

Return to a sampled stationary chart \(p\), given to the decoder, and input law \(\nu_p\). For any \(a>0\) let the task at precision \(s\) be to recover \(\lfloor as\rfloor\) signs from a grid of mesh \(e^{-s}\). The grid origin may be any fixed measurable function of \(s,p\). Denote the posterior of the sampled word by \(P_s\) and the optimal error averaged over \(p\) by \(e(s)\).

**Theorem.** For some \(b,c>0\) and \(q>1\) depending on \(a\) and the fixed experiment, every sufficiently large integer \(m\) satisfies
\[
 \sum_{i=\lceil m/3\rceil}^{m}
        \Pr\{P_{q^i}\le\exp(-b\sqrt{q^i})\}\ge c,
 \qquad
 \sum_{i=\lceil m/3\rceil}^{m}e(q^i)\ge c/2.
 \tag{11}
\]
In particular \(\limsup_{s\to\infty}(\log s)e(s)>0\). This is a quantitative obstruction inside the nominal budget even for arbitrarily small fixed \(a\). It concerns random stationary charts and does not give the arcsine law.

**Proof.** Put \(s_i=q^i\), \(L=s_m\), \(r=\lceil m/3\rceil\), and \(\delta=e^{-L}\). Starting at \(j_m=0\), let \(j_i\) be the first depth with \(W_{j_i}\le e^{-L+s_i}\). With \(\ell=-\log c_+\) and \(D=-\log c_-\),
\[
 \frac{\delta}{W_{j_i}}\in[e^{-s_i},e^{D-s_i}],\qquad
   j_{i-1}-j_i\le 1+(s_i-s_{i-1})/\ell.
\]
Choose \(q>1\) close enough to one that \(j_{i-1}-j_i\le\lfloor a s_i\rfloor\) for \(i\ge r\) and large \(m\).

At these stopping depths the laws of \(F^{j_i}(p,z)\) are dominated by a fixed multiple \(K\) of the stationary law. Indeed on this invertible extension the density is the sum over \(j\ge0\) of the indicators that \(j_i(F^{-j}x)=j\). The backward sums of the positive one-step width costs at \(x\) then lie in \([L-s_i,L-s_i+D]\). Their gaps are at least \(\ell\), giving \(K=2+D/\ell\).

At resolution \(s_i\), the ball centered at the sampled point of radius \(e^{D-s_i}\) meets a bounded number of neighboring cells. Except on an event of stationary probability \(O(m^{-3})\), its mass is at most \(m^3\) times that of the sampled cell, by summing neighbors. Apply this at each stopped pair, costing total failure \(O(Km^{-2})\). If all the stopped posteriors exceed \(e^{-b\sqrt{s_i}}\), then by (1) and inclusion of the sampled cell in the ball of radius \(\delta/W_{j_i}\),
\[
     A_{j_i}(p,z,\delta)
           \le m^3 e^{b\sqrt{s_i}} A_{j_{i-1}}(p,z,\delta)
              \qquad(r\le i\le m).
\]
Multiplication and \(A_{j_{r-1}}\le\nu_p[Z_{j_{r-1}}]\) give
\[
 \log(A_0(p,z,\delta)/\delta)
 \le S_{j_{r-1}}U+s_{r-1}
        +\frac{b\sqrt L}{1-q^{-1/2}}+O(m\log m).
\]
The left side is at least \(-O(\log L)\) with high probability by cell counting. On the right \(s_{r-1}=O(L^{1/3})\) and \(j_{r-1}/L\to1/\chi\), so \(S_{j_{r-1}}U/\sqrt L\) has centered Gaussian limit with variance \(v^2/\chi>0\). Fix \(b\) small. On a fixed positive fraction of samples the inequalities conflict. Thus at least one stopped posterior must be small with probability bounded below. Summing the stopped probabilities and using the density bound \(K\) proves the first assertion of (11).

For any posterior vector in one cell, the total weight \(w\) assigned to entries at most \(\eta<1/2\) is bounded by twice the conditional optimal error. If the largest entry exceeds \(\eta\) then it is at most \(1-w\), and otherwise the error exceeds \(1/2\). Apply this with \(\eta=e^{-b\sqrt{s_i}}\) to finish. \(\square\)

## Scope

The new conclusions concern all-strength irregularity and finite reading. The per-strength empty-chart inverse at exact precision remains unresolved here. The positive-measure recurrence argument works in the stationary ensemble because the same ball restriction test can be reused after shifting. A single prescribed finite chart has no mass in that ensemble. In transferring the inverse obstruction to an arbitrary initial chart, the additive second width in D3 is exactly the barrier at exponent \(1/\chi_2\).
