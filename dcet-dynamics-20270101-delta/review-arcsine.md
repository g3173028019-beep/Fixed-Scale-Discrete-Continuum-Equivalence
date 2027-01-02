# Fluctuations and multifractal spectra inside a single exact fiber

The [fixed-chart theorem](fixed-chart.md) gives absolute continuity above the entropy threshold and almost sure posterior information up to logarithmic error. Its Gaussian conclusion samples the output as well as the history. Here the output can first be fixed to almost any value. In the same fiber one obtains a conditional analytic pressure expansion and a continuum of distinct Birkhoff limits with sharp dimensions. The [arcsine proof](arcsine.md) is checked separately in §1.

## 1. Audit of the critical arguments

I find no substantive gap in §§1–9 of the arcsine note, relative to (B10), the January chart comparisons and bounded martingale approximation. The following points specify the check.

* In §§1–2, the stationary sibling bound applies after a random width is rounded to a deterministic bin, summing over the bins before Markov's inequality. The late comparison uses the actual **second** width at the starting prefix, not just uniform contraction of the normalized charts. In (5) one conditions on the preceding signs as well as the fine cell. For each such event summing at most two coarse posterior vectors suffices, with no pointwise monotonicity assertion. The geometric endpoints \(n/r,n\) at horizon \(rn\) have limiting fractions \(r^{-2},r^{-1}\), giving both strict margins. The terminal counting error in §2 correctly retains the possible excess of the width cost over the target.
* In §§3–5, on subdividing a summand of (7), the horizon in the right piece can only increase. Hence the normalized cost upper envelopes decrease under refinement. The means make convergence independent of the choice of partitions in \(L^1\). The initial-end approximation uses the summable geometric costs and gives uniform integrability by approximation in \(L^1\). The strict error bound uses independence of the backward Brownian drawdown from all increments after the split. In (13) the strict inequalities \(r^2<1/\theta\) and \((1+\sqrt r)\eta<1/2\) leave the stated margins for the telescoping maximum argument, including crossing the point where the horizon becomes constant.
* For §6, the two possible conditional values of each [C17](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md) increment straddle zero unless both vanish, because both signs have positive conditional probability. A first-exit embedding with fresh randomness for the zero case therefore realizes the prescribed transition. The second moments of the elapsed times are uniformly bounded by a fixed interval exit time's second moment. The conditional means, averaged along the resulting stationary sequence, converge to the stated variance. Thus Strassen compactness transfers under the random times uniformly on compact time intervals. In (17), \(n>N^{1/4}\) ensures summability of \(O(n^{-12})\) over \(O(\log N)\) scales and all \(N\). At the right endpoint the cap is important. After (18) the inequality \(0\le g'\le(-f')_+\), with \(f=-g_{\rm target}\) and (19), forces equality of the total increments, hence the entire prescribed monotone path. The cell-to-ball sum is finite after including all depths.
* In §7.1 the killed first-passage chain gives a **sub**martingale for the proposed test. Its values are bounded by \(((1-c_0)b)^{-\gamma}\) at and before stopping, so optional sampling provides a lower probability bound. The numerical partial sum in the text is \(1.0022687715\ldots\) by the recurrence for consecutive binomial coefficients. For §7.2 the finite ratio mesh leaves a strict gap \(h_0<h'<h_1\), so the finitely many Brownian tests survive rounding. If two consecutive discrete records violated the ratio bound, the smaller time \(j/n\) would be below \(1/h_1\). There is then a next mesh point strictly above it, and the strict mesh ratio puts the new record between the two. Gibbs comparison of the unexposed block is applied at deterministic depths and then at the countably valued backward stopping index. Earlier summands cancel from all record tests. The final probability product uses conditional lower bounds on the later sigma-field, without independence of overlapping tails. In §7.3 the condition \(h_1r<h_2\) keeps both record witnesses inside the coarse stopping horizon, and the polynomial exceptions can be summed before selecting random record indices.
* In §8 the common image \([1-b,b]\) has width \(b^d\). The two composition translations coincide because \(b-b^d=1-b\). A finite modification preserves the bounded-factor comparisons, including D3 within a first-sign cylinder, by first completing the bounded artificial prefix and only then applying the old residual D3. The success upper bound correctly uses the **maximum** of the two subprobabilities and loses the mass of their common part. It is an obstruction for the abstract chart assumptions, not for the original cosine operators.
* In §9 the finite-dimensional pressure argument works for shrinking tilts since the logarithmic distortion errors for a fixed partition are \(O(1)\). The dyadic maximal estimates imply exponential tightness by summing \(2^l\exp(-cK^2u_N^2 2^{l/2})\). The comparison errors at the initial end are negligible even when \(u_N\) grows close to \(\sqrt N\), since \(x\log(1/x)\to0\) for \(x=u_N/\sqrt N\). The upper-bound compactness argument needs (27) only at finite-energy input limits, and the lower bound uses input paths forcing the desired output, so no unproved unique map of generic input paths is needed. In particular the rate function is for the stopped profile. This does not replace the unidentified central-limit-scale part in (12).

## 2. A conditional pressure theorem above threshold

Fix a sufficiently weak cosine parameter with \(h_\nu>\chi_\nu\), where \(\nu\) is the original sign law, Gibbs for the normalized potential \(\psi\), and \(\chi_\nu=-\int\phi\,d\nu\). Fix **any** initial chart \(q\), including the empty one, and let \(Y=T_q(z)\), \(z\sim\nu\), \(K_q=T_q(\Sigma)\). Write \(\nu_{q,y}\) for the conditional law of histories. By [FC9](fixed-chart.md), the law of \(Y\) and length restricted to \(K_q\) are equivalent.

Let \(F\) be any fixed real Hölder function on the one-sided shift. Set
\[
         P(t)=P_{\rm top}(\psi+tF),\qquad
         m=P'(0)=\int F\,d\nu,\quad \sigma_F^2=P''(0).
\]
Use the complex analytic germ through zero. The same constructions hold for a finite list of observables with a vector parameter.

**Theorem Q.** For length-almost every \(y\in K_q\),
\[
 \int e^{t S_n F-nP(t)}\,d\nu_{q,y}
              = A_q(y,t)+O_{q,y}(e^{-cn}),\qquad A_q(y,0)=1,     \tag{Q1}
\]
uniformly on a fixed small closed complex disk about zero, with \(A_q(y,\cdot)\) analytic on a neighborhood of the disk. The disk and \(c>0\) may be chosen independently of \(q\). The exceptional set of \(y\) can depend on \(q,F\). Thus the conditional cumulants of each fixed order \(j\) are \(nP^{(j)}(0)+O_{q,y,j}(1)\).

The proof uses the arbitrary bounded future weights in (FC10). In particular it requires the signed-band estimate, beyond mere existence of the unweighted densities. We give details because a weak limit of analytic cylinder probabilities alone would not justify conditioning at a single exact output.

### Uniform weighted wavelet bound

Choose a shift metric \(\theta_0^{|z\wedge z'|}\), \(0<\theta_0<1\), sufficiently weak that \(F,\psi,\phi\) and the charts are Lipschitz, the latter uniformly. Write \(\|\cdot\|_{\mathcal H}\) for the Lipschitz norm including the supremum. Enlarge \(\theta_0\) to at least \(0.52\). For a complex parameter \(t\) near zero and \(\|H\|_{\mathcal H}\le1\) consider the projected complex measures
\[
       \rho_{q,n,t,H}=(T_q)_*(H e^{t S_n F-nP(t)}\nu).
\]
Each fixed finite-\(n\) law has a density because the base projection does. We claim that for the annular kernel \(\Omega_r=\Phi_r-\Phi_{2r}\) of [FC12](fixed-chart.md) there exist \(b>0,\ r_0>0,\ t_0>0\) such that
\[
    \sup_{q,n,\ |t|\le t_0,\ \|H\|_{\mathcal H}\le1}
          \|\Omega_r*\rho_{q,n,t,H}\|_1 \le C r^b
                      \qquad (0<r\le r_0).                      \tag{Q2}
\]

Define \(L_t=L(e^{tF-P(t)}\cdot)\) for the normalized transfer operator of \(\nu\). By analytic perturbation of the simple leading eigenvalue, \(\|L_t^n-\Pi_t\|_{\mathcal H\to\mathcal H}\le C e^{-c_0n}\), with \(\Pi_t\) its analytic rank-one projection, on a fixed small complex disk. In particular for any test \(A\) on the shift,
\[
  \left|\int A e^{tS_nF-nP(t)}\,d\nu-\int\Pi_t A\,d\nu\right|
                    \le C e^{-c_0 n}\|A\|_{\mathcal H}.           \tag{Q3}
\]
For \(A(z)=H(z)\Omega_r(y-T_q(z))\), its norm is at most \(C r^{-2}(1+|y|)^{-3}\) by the uniform chart bounds and the Schwartz estimates. Thus it suffices for (Q2) to consider \(n\le J=\lceil C_0\log(1/r)\rceil\), replacing larger \(n\) by \(J\) at \(L^1\) cost \(O(r^{-2} e^{-c_0J})\), choosing \(C_0\) large first.

For these shorter lengths put \(R=r^{-1/3}\) and stop words \(w\) at chart width \(W=W_w(q)\asymp r^{2/3}\). As in FC13, \(l=|w|\) is between positive constant multiples of \(\log R\), the cylinders \([\bar w]\) have bounded multiplicity and \(\nu[\bar w]=\nu[w]\). Write \(j=\min(n,l)\) and fix a reference tail \(o\). On this cylinder the tilted weight factors into
\[
 \begin{split}
 C_w&=\exp(tS_j F(wo)-jP(t)),\\
 H_w(z)&=g_w^\nu(z) H(wz)
       e^{t B_w(z)}e^{tS_{n-j}F(z)-(n-j)P(t)},\\
 B_w(z)&=S_jF(wz)-S_jF(wo).
 \end{split}                                                    \tag{Q4}
\]
The factor \(g_w^\nu\) in the second line accounts for conditioning on \(w\). The original piece has prefactor \(\nu[w]C_w\). The function \(B_w\) has bounded supremum by geometric variations. If two words of length \(l\) agree in the last \(k\le l\) symbols, then their \(B_w\)'s differ by \(O(\theta_0^k)\). Indeed terms beginning inside the common suffix agree and earlier differences from the reference tail sum to this bound. The same suffix bound holds for \(g_w^\nu\) by (B1). Replace \(H(wz)\) by \(H(wo)\) and put this constant outside, at cost \(O(\theta_0^l)\) before the tilt factors.

Choose \(k=\lfloor\kappa\log R\rfloor\) for a small fixed \(\kappa>0\) with \(k\le l\). After this replacement the residual weights can be represented, up to supremum error \(C e^{C_1t_0 J}\theta_0^k\), by a list of at most \(C(1+\log R)2^k\) fixed complex weights, one for each length and final suffix. Each has supremum \(\le C e^{C_1t_0 J}\), as do the scalar factors in (Q4). All constants in exponents can be enlarged independently of sufficiently small \(t_0\). No regularity of the factor \(e^{t S_{n-j}F(z)}\) on the tail is being assumed.

For a single fixed bounded complex weight \(B\), (FC10) and the proof of (FC12) give
\[
    \int\sup_{d\asymp R^{-1}}
       \|\Omega_d*(T_p)_*(B\nu)\|_1\,d\nu(p)
                \le C R^{-b_0}\|B\|_\infty,\quad b_0>0 .        \tag{Q5}
\]
Indeed the enlarged frequency annulus controls all the displayed \(d\)'s at once by Plancherel on \([-1,2]\); the discarded mass and spatial tails cost the same bounds as in FC12. Complex weights can be split into real and imaginary parts. Here \(B\) is fixed before integrating over histories. It can depend on the scale.

For \(p\in[\bar w]\) replace \(T_{\bar w q}\) by \(T_p\) in the normalized piece at scale \(d=r/W\). The \(L^1\) cost for a unit weight is \(O(r^{0.6-1/3})\) by the derivative estimate in FC13. Average with normalized \(\nu\) on \([\bar w]\) and sum by the triangle inequality. The original masses cancel the averaging denominators. Bounded reversed overlap and (Q5), summing over the entire weight list, give the following upper bound for the left side in (Q2):
\[
    C e^{C_2t_0 J}
    \big(\theta_0^k+r^{0.6-1/3}
                    +(1+\log R)2^k R^{-b_0}\big)+C r^{-2}e^{-c_0J}.
\]
First choose \(C_0\) as above, then \(\kappa\) with \(\kappa\log2<b_0/2\), finally \(t_0\) sufficiently small. All the remaining powers are strictly favorable. This proves (Q2).

### Passing to the fiber

The test estimate (Q3) also bounds the annular \(L^\infty\) norm by \(C r^{-2}\), uniformly in \(n\). Interpolate (Q2) to \(L^p\) for some \(p>1\) sufficiently close to one, retaining a gain \(r^{b'}\) with \(b'>0\). Dyadic summation gives uniform \(L^p\) densities, denoted by \(f_{q,n,t,H}\), since the low-frequency convolution is bounded by (Q3) as well. Replacing \(\Omega_r\) by \(\Phi_r\) in the test estimate bounds the smoothed difference for \(n'\ge n\) by \(C r^{-2}e^{-c_0n}\) in \(L^p\). Taking \(r\) dyadic comparable to \(e^{-\epsilon n}\) with small \(\epsilon>0\), the remaining high frequencies cost \(O(r^{b'})\). Consequently
\[
   \|f_{q,n,t,H}-f_{q,\infty,t,H}\|_p\le C e^{-c_1 n},
        \qquad \|f_{q,\infty,t,H}\|_p\le C.                    \tag{Q6}
\]
The limit is the projection of the functional \(A\mapsto\int\Pi_t(HA)\,d\nu\) on Lipschitz tests composed with the chart. Dependence on \(t\) is analytic in \(L^p\) on the open disk, by uniform convergence. Indeed the finite-\(n\) densities have analytic versions by disintegrating the bounded weight at fixed \(n\). The same argument works for \(H=H_t\) analytic in the Lipschitz norm with uniform bounds.

For \(H=1\), write \(f_q=f_{q,n,0,1}\). Apply Cauchy's formula on a circle inside the disk and take a smaller closed disk. Summing the successive differences in (Q6), weighted by \(e^{c_1 n/2}\), gives an \(L^p\) bound for the sum of their absolute suprema on the smaller disk. This follows from Minkowski applied to the contour integrals. Hence almost everywhere the densities converge locally uniformly in \(t\) to an analytic version, with exponentially small tails. Division by \(0<f_q(y)<\infty\) on length-almost all \(K_q\) proves (Q1). The logarithm can be taken on a smaller disk depending on \(y\), by \(A_q(y,0)=1\). Differentiation there proves the cumulant assertion.

## 3. A conditional invariance principle and moderate deviations

For every prescribed chart, at length-almost every \(y\in K_q\), under the conditional input \(\nu_{q,y}\) the interpolated paths
\[
              \frac{S_{\lfloor Ns\rfloor}(F-m)}{\sqrt N},
                               \qquad 0\le s\le1
\]
converge in distribution to \(\sigma_F B\) for standard Brownian motion \(B\). If \(\sigma_F>0\), dividing instead by \(b_N=u_N\sqrt N\) for \(u_N\to\infty,\ u_N=o(\sqrt N)\) gives a large deviation principle in uniform norm with speed \(u_N^2\) and rate
\[
                       \frac1{2\sigma_F^2}\int_0^1 (f')^2,       \tag{Q7}
\]
on absolutely continuous paths starting at zero, infinite otherwise. The path need not be monotone. These conclusions apply also to the centered log posterior
\[
          -\log\nu_{q,y}[Z_j]-j(h_\nu-\chi_\nu)
\]
by taking \(F=\phi-\psi\).

### Several time blocks

For a fixed \(k\) take consecutive blocks of lengths \(n_1,\ldots,n_k\ge0\) and small independent complex tilt parameters \(t_1,\ldots,t_k\). Use the product of the corresponding normalized exponential weights from (Q1), each starting at its block boundary. On Lipschitz tests the functional is integration against \(\nu\) after applying the operator
\[
               L_{t_k}^{n_k}\cdots L_{t_1}^{n_1}.
\]
The projected densities are uniformly bounded in some \(L^p,\ p>1\), with a polydisk and constants allowed to depend on \(k\). Indeed for (Q2) clip each \(n_i\) above \(J\) to \(J\) in this operator product, at total error \(C_k r^{-2}e^{-c_0J}\) by the spectral gap and uniform boundedness of the factors. The resulting total length is at most \(kJ\). In (Q4) use the fixed piecewise constant coefficients on the prefix and remaining tail. The variations of the initial differences still sum geometrically, and for each fixed length \(l\) the positions of all coefficient changes are the same for every word. The proof applies with \(C_2\) enlarged depending on \(k\). The same bounds hold if any subset of powers is replaced by its projection \(\Pi_{t_i}\), by taking limits on smoothed tests.

Expand each factor as \(\Pi_{t_i}+(L_{t_i}^{n_i}-\Pi_{t_i})\). In the term choosing the differences on a subset \(E\), the projected density has \(L^p\) norm
\[
                            \le C_k e^{-c_k\sum_{i\in E} n_i}.
\]
In fact the smoothed low-frequency bound has \(r^{-2}\) times the product of the exponential gap errors, and the annular gain holds by expansion into at most \(2^k\) terms. Balance the two as in (Q6). This term depends on lengths only in \(E\). Sum over those lengths and use Cauchy's formula in the \(k\) variables on smaller disks. After division by \(f_q(y)\), the conditional expectations of the normalized exponential products are thus bounded by \(C_{k,y}\) locally uniformly in the parameters, simultaneously for all choices of lengths, at almost every \(y\). They equal one when all tilts vanish, hence are \(1+O_{k,y}(\max_i|t_i|)\) there. Take the intersection over integers \(k\).

### Path limits

For a fixed partition use \(t_i=i_{\rm imag}\lambda_i/\sqrt N\), where \(i_{\rm imag}^2=-1\), to get independent centered Gaussian increments of the stated variances in the limit by Taylor expansion of \(P\). For moderate deviations take \(t_i=\lambda_i u_N/\sqrt N\). The limiting scaled log generating function of the centered increments is \((\sigma_F^2/2)\sum_i \ell_i\lambda_i^2\) for interval lengths \(\ell_i\). The elementary finite-dimensional tilting proof of [arcsine §9.1](arcsine.md) applies to this fixed conditional probability.

For tightness, using \(k=2\) with first tilt zero shows uniformly in the starting position \(j\) and length \(l\ge1\) that
\[
   \Pr_{q,y}\{|S_l(F-m)\circ\sigma^j|>x\}\le C_y e^{-c x^2/l}.
\]
Indeed apply both signs of a tilt of size \(c' x/l\) with \(c'\) small; the event is empty for \(x>l\|F-m\|_\infty\). For dyadic **endpoint increments** at level \(a\le\log_2 N\), after normalization by \(u_N\sqrt N\), the probability some increment exceeds \(K2^{-a/4}\) is at most \(C_y2^a\exp(-cK^2 u_N^2 2^{a/2})\), absorbing rounding of the endpoints. Smaller scales satisfy the corresponding bound deterministically by linear interpolation and bounded increments. Dyadic chaining gives compact equicontinuous sets with arbitrarily small escape probability for \(u_N=1\), and arbitrarily large exponential cost for the moderate scaling. Finite-dimensional limits now give the asserted weak convergence. Dyadic energy refinement on these compact sets gives (Q7), by exactly the compactness argument in arcsine §9.1.

For posterior information, [FC14](fixed-chart.md) supplies the almost sure logarithmic approximation. For the exponential comparison, its proof gives
\[
 \Pr\{|-\log\nu_{q,Y}[Z_j]-S_j(\phi-\psi)|>x\}\le C e^{-cx}
\]
uniformly in \(j\), by the uniform \(L^p\) bounds for all residual densities and the sampled small-density tail. The joint expectation of a smaller positive exponential of the absolute difference is uniformly bounded. By disintegration and summation with weights \((1+j)^{-2}\), for almost every \(y\) the conditional exponential moment is at most \(C_y(1+j)^2\) for every \(j\). Thus the maximum discrepancy through \(N\) is \(o_{\Pr}(\sqrt N)\) and discrepancies exceeding \(\epsilon b_N\) are exponentially negligible at speed \(u_N^2\), as \(b_N/u_N^2\to\infty\) and \(b_N\gg\log N\). This proves both conditional path statements for the posterior.

## 4. A complete local spectrum on one fiber

Take \(U=\psi-\phi\) and \(P(t)=P_{\rm top}(\psi+tU)\). Denote its equilibrium probability by \(\mu_t\), \(u_t=P'(t)\), \(h_t=h_{\mu_t}\), \(\chi_t=-\int\phi\,d\mu_t\). Shrink a fixed closed interval \([-b,b]\), \(b>0\), about zero so that \(h_t>\chi_t\) and \(u_t<0\) throughout. In the ordinary first-disagreement metric \(e^{-|x\wedge x'|}\), at **length-almost every single \(y\in K_q\), simultaneously for all \(|t|\le b\)**,
\[
 \begin{split}
 \dim_H\{z:T_q(z)=y,\ S_nU(z)/n\to u_t\}
   &=\dim_P\{z:T_q(z)=y,\ S_nU(z)/n\to u_t\}\\
   &=P(t)-(1+t)u_t=h_t-\chi_t.                                 \tag{Q8}
 \end{split}
\]
Here \(\dim_P\) denotes packing dimension. The lower bound already holds on inputs generic for \(\mu_t\). When \(P''(0)>0\), these are a continuum of different Birkhoff levels on one fiber. For the weak cosine family the expansion of the asymptotic variance in [January (D25)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md) has strictly positive leading coefficient. In particular the levels describe the logarithmic excess of cylinder probability over forecast width, since \(\log(\nu[Z_n]/W_{Z_n}(q))=S_nU+O(1)\).

### Upper bound by length counting

For rational \(r\) in a neighborhood of zero, integrate over \(y\) the sum
\[
       \sum_{|w|=n:\ y\in I_w(q)}
                   \exp((1+r)S_n U(wo)-nP(r)),
\]
where \(I_w(q)\) is the closed cylinder hull. The integral is bounded uniformly, since its terms gain the length \(W_w(q)\asymp\exp S_n\phi(wo)\) and \(\phi+(1+r)U=\psi+rU\). For almost every \(y\), simultaneously for countably many \(r\), these sums grow at most polynomially by Markov and Borel–Cantelli. On an eventual level set with \(|S_nU/n-u_t|\le\epsilon\), the exponential rate of the number of prefixes is therefore at most \(P(r)-(1+r)u_t+|1+r|\epsilon\). Use the upper box bound on each eventual set, countable stability of packing dimension, then send \(\epsilon\to0\) and \(r\to t\). There is no uncountable intersection of exceptional sets.

### Analytic cylinder probabilities on the fibers

Write \(\Pi_t A=h_t^{\rm eig}\ell_t(A)\), with \(\int h_t^{\rm eig}d\nu=1,\ \ell_t(h_t^{\rm eig})=1\), using analytic choices. For real \(t\), \(\mu_t=h_t^{\rm eig}\ell_t\). By (Q6), its projection has an analytic density \(f_{q,t}(y)\) in the **parameter** \(t\), taking \(H_t=h_t^{\rm eig}\). Indeed the limiting integral in (Q3) is then \(\ell_t(h_t^{\rm eig} A)\). The same argument with a Hölder factor inserted gives the corresponding weighted measures.

For a word \(w\) of length \(n\) put
\[
          a_w(t)=\exp\{S_n(\psi+tU)(wo)-nP(t)\}.
\]
By the transfer identity, the tail subprobability of \(\mu_t\) after \(w\) is \(a_w(t)H_{w,t}\,d\ell_t\), where
\[
 H_{w,t}(x)=h_t^{\rm eig}(wx)
    \exp\!\big(S_n(\psi+tU)(wx)-S_n(\psi+tU)(wo)\big).
\]
The factors \(H_{w,t}\) have uniformly bounded Lipschitz norms on a small complex disk by geometric variations. On the real interval they are bounded above and below by positive constants, so \(\mu_t[w]\asymp a_w(t)\) uniformly. If \(W_w=W_w(q)\), \(c_w\) is the left hull endpoint and \(q_w=\bar w q\), the projected cylinder density is
\[
      F_w(y,t)=\frac{a_w(t)}{W_w}
             f_{q_w,\infty,t,H_{w,t}}\big((y-c_w)/W_w\big).     \tag{Q9}
\]
In particular the absolute supremum of the residual density on a smaller complex disk is bounded by a nonnegative function \(B_w\) supported in \([0,1]\) with \(\|B_w\|_p\le C\) uniformly for some \(p>1\), by (Q6) and Cauchy's formula. Shrink \(b\) so the real interval lies strictly inside that disk.

For almost every \(y\in K_q\) these analytic versions have \(f_{q,0}(y)>0\), and the nonnegative cylinder identities \(F_w=F_{w-}+F_{w+}\), \(F_\varnothing=f_{q,t}\) hold simultaneously for every real \(t\) in the interval. First take countably many rational parameters and words, then use continuity. Define \(\pi_{y,t}[w]=F_w(y,t)/f_{q,t}(y)\) when the denominator is nonzero. At each zero in the interval the ratio has a removable singularity: the denominator is analytic and not identically zero, and the ratio is bounded between zero and one on the remaining real points. Extend by its limit. Consistency gives a probability \(\pi_{y,t}\) on the shift. It is supported on \(T_q^{-1}(y)\) since words with \(y\) outside the hull have zero numerator and the widths shrink to zero. At each fixed \(t\) this gives the usual disintegration almost everywhere for the projected law.

For all these \(y,t\), let \(j\) be the order of the possible zero in the denominator, taking \(j=0\) at a nonzero value. Differentiating (Q9) \(j\) times, using the Cauchy estimate for its residual factor, yields
\[
 \pi_{y,t}[w]\le C_{y,t}(1+n)^j\,\frac{\mu_t[w]}{W_w}
                              B_w\big((y-c_w)/W_w\big).          \tag{Q10}
\]
Indeed the derivatives of order \(i\) of \(a_w\) at \(t\) are \(O_i((1+n)^i a_w(t))\) by its exponential formula. This handles zeros even when their locations depend on \(y\).

### Simultaneous typicality

Fix a real Hölder test \(V\) and \(\epsilon>0\), eventually taking all cylinder indicators, \(U,\phi,\psi\) and countably many positive tolerances tending to zero. At each \(n\) take a mesh of \(O(n)\) parameters \(r\in[-b,b]\) within \(1/n\) of every parameter. Then \(\mu_t[w]\le C\mu_r[w]\) for neighboring parameters by the formula for \(a_w\). Their test means differ by \(o(1)\) uniformly. The standard tilted pressure estimate gives, uniformly over this mesh,
\[
       \sum_{|w|=n:\ |S_n V(wo)/n-\int V\,d\mu_r|>\epsilon/2}
                               \mu_r[w]\le C_\epsilon e^{-c_\epsilon n}.
\]
This follows by the two exponential Markov inequalities for small tilts in \(V\), using the uniform Taylor remainder of the pressure on a compact neighborhood. The variation error within a word is \(O(1/n)\) on the average.

Sum the right side of (Q10) without \(C_{y,t}\), replacing \(\mu_t[w]\) by \(\mu_r[w]\), over these atypical words and all mesh parameters. Its integral over \(y\) is at most \(C(1+n)^{j+1}e^{-c_\epsilon n}\) by the uniform \(L^1\) residual bound. The analogous sum over all words with \(B_w((y-c_w)/W_w)>e^{\epsilon n}\) has integral \(O((1+n)^{j+1}e^{-(p-1)\epsilon n})\) by the \(L^p\) bound. Both are summable for each integer \(j\). Thus for almost every \(y\), **every** \(t\) has summable conditional probabilities of the two kinds of deviation, using its own finite constant \(C_{y,t}\). Borel–Cantelli under each \(\pi_{y,t}\) proves simultaneous typicality in this order of quantifiers.

It follows from (Q10) that for \(\pi_{y,t}\)-almost every sample
\[
          \liminf_n-\frac1n\log\pi_{y,t}[Z_n]\ge h_t-\chi_t ,
\]
using the Gibbs comparison and genericity for \(\mu_t\). The mass distribution principle on the fiber gives the lower half of (Q8). In fact these conditional laws are exact dimensional in the symbolic metric, since the upper counting sums on the level with rational \(r\to t\) also bound the number of admissible typical cylinders by \(e^{n(h_t-\chi_t+o(1))}\) after the usual fixed-tolerance exhaustion. At each tolerance, cylinders in that count whose probabilities are exponentially smaller have summable total probability.

The expansion (Q1) and this simultaneous spectrum concern a prescribed chart and almost every output, not every output. They do not imply that \(K_q\) contains an interval. They also use strict supercriticality, where the signed Fourier-band gain and the \(L^1\) transfer are available.
