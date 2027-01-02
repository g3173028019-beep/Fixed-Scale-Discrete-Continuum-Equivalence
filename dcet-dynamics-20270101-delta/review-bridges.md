# A Fourier audit and an entropy bridge to the prescribed chart

The audit concerns (B1)–(B11) of [the Fourier note](bridges.md), with the January chart identities and [the uniform word estimate](intervals.md) as inputs. The new consequences in §§2–5 use (B10) at a fixed positive critical cosine strength, with \(h=\chi\), without averaging over strength. Write \(v^2>0\) for the asymptotic variance of \(U=\psi-\phi\), the log probability minus the log width potential. Define
\[
        d=v\sqrt{2/\pi},\qquad
        \delta=\frac{\chi_2-\chi}{\chi},\qquad
        a_*=\frac1{1+\delta}=\frac\chi{\chi_2}.
\]
Here \(\chi_2\) is the second log contraction cost, so \(\delta\to3\) in the weak family.

## 1. Checks on the Fourier argument

I find the stationary sibling estimate (B10) supported by its proof. The following details specify what is checked.

**At the cut.** The self-adjoint letters transpose under reversal, even though the product generally does not equal its transpose. The leading coordinates of \(\wedge^i M_w\) on \(E_i\) obey (B1) by inserting the inner product at the cut. For \(H_w=\wedge^2(\wedge^2 M_w)\), the determinant of the four bordered minors with rows and columns \(01,02\) is \(N_1(w)N_3(w)\) by the order-three determinant identity. At zero the three largest diagonal entries in \(\wedge^2 M_s\) are \(r,r^4,r^5\). This gives the next relative contraction \(r=1/2\) for \(H_s\) and \(D\)-ratio \(r^3=1/8\), with the indicated perturbative margins.

**The bilinear step (B3).** With \(d_0=\lfloor0.4\log_2\tau\rfloor\), the savings in \(0.14^{d_0}\), \(0.51^{3d_0}\), \(0.09^{d_0}\) have exponents above \(1.13,1.16,1.38\), respectively. In the derivative \(P\) used there, the residual after subtracting the first row times \(Pe_1/P_{11}\) has entries \((P_{11}P_{ij}-P_{i1}P_{1j})/P_{11}\), precisely a compression of \(\wedge^2P/P_{11}\). Thus the transverse estimate is an operator-norm bound also in the infinite-dimensional ambient space. One-variable phases can be absorbed before smoothing, leaving only the mixed phase to vary. The total-variation ball estimate for each resulting complex measure uses the unrestricted positive measure and incurs no division by its box mass. Smoothing at \(\tau^{-1.04}\) costs \(O(\tau^{-0.04})\) times the box-pair mass. The summed Plancherel exponent is \(-1/2+0.4+1.04(0.01)=-0.0896\), sufficient for (B3).

**Many cuts and residual cancellation.** In (B4) the Gibbs domination is usable for a positive small-interval event, not directly on a complex characteristic function. Under the independent comparison measure the buffer approximation separates the phases. At a buffer cut, changing the context beyond the buffer changes its interaction by \(O(0.51^l)\), while the single-side part cancels in the block difference. A fixed hundred terms do not change the exponent. The smoothed interval bound follows since \(100(0.02)=2>1\). The conditional B7 proof similarly first plugs a fixed tail law into a positive mean square and uses (B4) only after that replacement. The exponent \(-0.95+1.05(3/4)=-0.1625\) survives Cauchy–Schwarz. The absolute exponent can be tiny. The allowed strength window must be sufficiently weak after it is fixed.

**Plane coordinates and (B8).** In the symmetric basis the normalized state has coordinates \((V_1)_i=\epsilon r^{-i^2/2}v_i\) for \(i\ge1\), where \(v\) is the earlier scaled prediction. On the actual pullback planes, elimination of the \(0,1\) rows gives the corrected covectors
\[
       l_i=\sqrt r\,r^{-i^2/2} b_i,\qquad
       (\beta_{\rm den})_i=\epsilon r^{-i^2/2} a_i
                           \qquad(i\ge2).
\]
Indeed the plane basis \((e_0+a,e_1+b)\) has leading minor one and minors \(Z_{0i}=b_i,\ Z_{1i}=-a_i\). Its quotient has value zero, derivative one, and second derivative zero on the \(v_1\)-axis. This is the corrected ratio used in January. The inverse powers of \(r\) here are coordinate identities on actual states and rows, not a bounded inverse heat operator on a whole Hilbert ball. In particular \(d_2\) in the secant argument is a fixed nonzero multiple of the \(02\) increment, while the estimates on the remaining corrected covectors come from the original norm bounds [T9](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/transition.md) and [A3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior2.md). The term \(d_3 H_3\) has magnitude at least \(c\epsilon^3 |d_2|\). The \(2\) and \(\ge4\) contributions are \(O(\epsilon^5 |d_2|)\), and the denominator correction is \(O(\epsilon^4|d_2|)\). The secant-to-derivative error after division by \(D(w)\) tends to zero at fixed strength. For the continuation off actual planes it is the symmetric-coordinate formula of B5 that supplies bounded derivatives, which avoids any inverse-heat issue.

**The dyadic cross term (B11).** The near-pair degree estimate uses representatives of actual codes, so even when the smaller target interval only contains a representative it meets a stopped descendant or that word itself. At the chosen box depth \(R D(w)b^{d_0}=O(R^{-0.094})\) for \(b\le0.51\), sufficient for the error stated with exponent \(0.08\). The weighted Fourier bound follows by replacing the two factors in the Gaussian quadratic form by their absolute values after transformation. The near-pair sum costs \(R^{2\eta}\) by the maximum-degree inequality on the two lists of square-root masses. Thus \(2\eta<0.1\gamma\) suffices. No pointwise Fourier decay of a deterministic sibling measure or translation-uniform bound follows from B11. The history average in (B10) remains essential to this proof.

## 2. A stationary first-symbol law

Use stationary two-sided input, with \(p\) the known reversed history and \(\nu_p\) its conditional future law. For a standard normal \(G\) independent of the sample write
\[
 Y_s=T_p(z)+e^{-s}G,\quad
 e(s)=H(z_0\mid p,Y_s),\quad D(s)=-h_{\rm diff}(Y_s\mid p).
\]
All entropies use natural logs. Then
\[
                    D(\chi N)\sim d\sqrt N,\qquad
                    e(\chi N)\sim\frac{d}{2\sqrt N}.            \tag{A1}
\]
Gaussian noise is an auxiliary comparison device. For the word estimates below the final observation can be the original grid with arbitrary origin.

### Stationary mass growth

Let \(W_j\) denote the width of the sampled length-\(j\) prefix \(Z_j\), with \(W_0=1\), and \(L_j=-\log W_j\). Let \(\tau\) be the first \(j\) with \(L_j\ge s\). Then \(\tau=O(1+s)\) for \(s\ge1\), and
\[
       \log(\nu_p[Z_j]/W_j)=R_j+O(1),\qquad R_j=S_jU .
\]
For the sampled grid cell of length \(e^{-s}\) let \(D_g(s)\) be the expectation of the log of its conditional mass divided by \(e^{-s}\). I claim
\[
                   D_g(s)=\mathbb E\max_{0\le j\le\tau} R_j
                                  +O(\log(2+s)).                 \tag{A2}
\]
For the lower bound fix \(j<\tau\) and condition on its prefix and chart. The cylinder meets at most \(3e^s W_j\) cells, so the conditional chance that the full sampled cell mass is below \(b\,\nu_p[Z_j]/(e^s W_j)\) is at most \(3b\). At the stopping word the same estimate holds up to a constant since \(W_\tau\asymp e^{-s}\). A union bound and integration of the exponential tail prove the lower estimate.

For the upper bound decompose the cell mass into the contribution from the stopping cylinder and from the first differing sign at \(j<\tau\). The latter, divided by \(e^{-s}\), is at most \(C e^{R_j}\) times
\[
 B_j(s-L_j)=e^{s-L_j}\nu_{p_j}\{y:y_0\ne z_j,\
        |T_{p_j}(y)-T_{p_j}(\sigma^jz)|\le e^{-(s-L_j)}\},
 \quad p_j=\overline{Z_j}p .
\]
At each deterministic nonnegative integer argument \(l\) the expectation of \(B_j(l)\) is bounded uniformly by stationarity and (B10), with conditional input dominated by the unconditional law. At a random nonnegative argument at most \(s\), bound it above by \(e\sum_{l=0}^{\lfloor s\rfloor} B_j(l)\). Summing over the \(O(1+s)\) positions costs only a polynomial inside the logarithm. Jensen proves (A2).

By the width law \(\tau/N\to1\) at \(s=\chi N\). The functional central limit theorem for the Gibbs sum and its maximal moment bound, as in [January's critical argument](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md), give \(\mathbb E\max_{j\le\tau}R_j\sim d\sqrt N\). Finally \(D(s)=D_g(s)+O(1)\) uniformly. For detail, the grid index of \(T_p(z)\) can be guessed from \(Y_s\) up to an integer error with bounded entropy, since its absolute value is at most \(1+|G|\). Conversely within a grid cell, the Gaussian channel has bounded additional mutual information by its bounded input variance in noise units. Apply the chain rule to \(I(z;Y_s\mid p)\), and subtract the Gaussian noise entropy.

### From the accumulated entropy to one sign

Write \(D_p(s)=-h_{\rm diff}(Y_s\mid p\text{ fixed})\), \(e_p(s)=H(z_0\mid Y_s,p\text{ fixed})\). The function \(e_p\) decreases with \(s\) by data processing, while \(D_p\) increases by monotonicity of entropy under independent Gaussian convolution. For \(|s|\le C N\) one has \(|D_p(s)|=O(1+N)\), uniformly, by the Gaussian noise lower bound and the variance upper bound on differential entropy.

The exact affine restriction and entropy chain rule give for every deterministic \(k\)
\[
       \sum_{j<k}\mathbb E e_{p_j}(s-L_j)
       =D(s)-\mathbb E D_{p_k}(s-L_k)+O(1).                   \tag{A3}
\]
In fact the left side is the entropy of \(Z_k\) given the observation and history. The right side has an extra \(H(Z_k\mid p)-\mathbb E L_k\), bounded since \(H(Z_k\mid p)=kh\) and \(\mathbb E L_k=k\chi+O(1)\). The latter estimate follows from bounded width distortion.

Take \(s=\chi N\), \(k=\lfloor aN\rfloor\) with \(0<a<1\). Exponential concentration of the width cost gives \(L_k\in\chi k\pm\epsilon N\) except on an exponentially small event, by the transfer gap for the Hölder potential \(-\phi\). Comparing \(D_{p_k}\) by monotonicity at the two deterministic arguments and averaging by stationarity shows that (A3) is asymptotic to
\[
                     d\sqrt N(1-\sqrt{1-a}).
\]
Here and below the tolerances are sent to zero after \(N\to\infty\). The left side is at least \(k e(\chi N)\). For the opposite bound use \(s=\chi(1+a+\epsilon)N\) instead. Except with exponentially small probability \(L_j\le L_k\le\chi(a+\epsilon)N\) for all \(j<k\), so the sum is at most \(k e(\chi N)+o(1)\). Its asymptotic value is now \(d\sqrt N(\sqrt{1+a+\epsilon}-\sqrt{1+\epsilon})\). Letting \(\epsilon\) and then \(a\) decrease to zero proves (A1).

## 3. A uniform entropy bound for every initial chart

Let \(q\) be any finite or infinite initial chart. Let the input law \(\omega\) be \(\nu\), or the conditional future given **any** finite or infinite past, unrelated to \(q\). Let \(C_N\) denote the grid cell of \(T_q(z)\) at mesh \(e^{-\chi N}\) with arbitrary fixed origin, and let \(\ell_{N,a}\) be minus the log posterior of the sampled prefix of length \(k=\lfloor aN\rfloor\), \(0<a<1\). Uniformly over these choices,
\[
 \limsup_{N\to\infty}\frac{\mathbb E_\omega\ell_{N,a}}{\sqrt N}
 \le d\,I(a),\qquad
 I(a)=\int_0^a\frac{dx}{2\sqrt{\min(\delta x,1-x)}}.             \tag{A4}
\]
The same bound with the integral from \(a\) to \(b\) holds for the extra conditional entropy from \(aN\) to \(bN\), \(0\le a<b<1\). Explicitly
\[
 I(a)=
 \begin{cases}
      \sqrt{a/\delta},& a\le a_*,\\
      \sqrt{1+1/\delta}-\sqrt{1-a},& a\ge a_* .
 \end{cases}
\]
Also, writing \(D_{q,\omega,g}(s)\) for expected log grid density at mesh \(e^{-s}\) and \(D_{q,\omega}(s)\) for the negative differential entropy after Gaussian smoothing,
\[
       d\ \le\ \liminf_N \frac{D_{q,\omega,g}(\chi N)}{\sqrt N}
       \ \le\ \limsup_N \frac{D_{q,\omega,g}(\chi N)}{\sqrt N}
       \ \le\ d\sqrt{1+1/\delta}.                              \tag{A5}
\]
All bounds are uniform and hold likewise for \(D_{q,\omega}\).

### Comparing the channels one sign at a time

Use first Gaussian observations. At position \(j\), condition on the known prefix \(w=Z_j\). By affine restriction the residual observation is
\[
       T_{\bar w q}(\sigma^j z)+e^{-(\chi N-L_j)}G .
\]
The conditional residual input law is that given the original past extended by \(w\). Two such input laws with the same most recent \(l\) symbols differ in total variation by \(O(\theta^l)\), some \(\theta<1\). For instance (B1) at \(i=1\) writes the likelihood ratio on any finite future as a ratio of uniformly positive inner products with first arguments \(O(0.51^l)\) apart, and the estimate passes to limits. Moreover the law of any block beginning \(g\) steps after the start differs from its stationary marginal by \(O(\theta^g)\) in total variation uniformly in the initial past. This follows from the relative mixing argument of [review-decoding §1](review-decoding.md), first for finite conditioning words, then by convergence for all infinite histories using the continuous conditional versions.

Take \(l=\lfloor(1-\epsilon)j\rfloor\) for a small \(\epsilon>0\), and conditionally on \(w\) draw an infinite stationary history \(p'\) ending in its final \(l\) signs, with the remaining history sampled from the stationary conditional law for those signs. This extra randomization is independent of the actual residual future given \(w\). Averaged over \(w\), the law of \(p'\) differs from the stationary history law in total variation by \(O(\theta^{j-l})\).

The corrected chart coordinates \(G_{\bar w q}\) and \(G_{p'}\) differ uniformly by at most \(C_\epsilon' D(\overline{w_{\rm last\ }l})\) by (B5), where \(D(\cdot)\) here denotes the **word ratio in B1**, not entropy. Its value is comparable to the second width divided by the first. In fact the leading derivative of the normalized action of \(M_w\) is \(N_2/N_1^2\), the leading exterior-square derivative minor is \(N_3/N_1^3\), and the second-to-first ratio is \(N_1N_3/N_2^2\). Equivalently use [January (14)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior.md) and the chart contraction bound. Thus outside a set of probability \(O_\epsilon(e^{-c_\epsilon j})\),
\[
   \sup_z|G_{\bar w q}(z)-G_{p'}(z)|
     \le \exp[-(1-2\epsilon)(\chi_2-\chi)j]
\]
for large \(j\), by exponential concentration of the two Hölder costs. The uniform Gibbs domination of \(\omega\) by \(C\nu\) permits this estimate on the suffix. The Möbius changes between each \(T\) and its own \(G\) on its range are uniformly bi-Lipschitz. The small difference concerns the corrected \(G\)'s. It would be unjustified to assert the same fast convergence directly for the normalized \(T\)'s.

At \(1\le j\le aN,\ a<1\), set \(s_j^*=(1-3\epsilon)\chi\min(\delta j,N-j)\). Exponential width concentration gives \(\chi N-L_j\ge(1-\epsilon)\chi(N-j)\) outside an exponentially small exceptional probability uniform on this range, with constants depending on \(a,\epsilon\). To see this also for small \(j\), use the deterministic width bound if \(j\) is a sufficiently small multiple of \(N\), and the usual exponential deviation estimate for the remaining \(j\).

From the actual observation, transform to its own corrected coordinate, then to the stationary chart \(T_{p'}\), clipping to the relevant ranges. Finally add an independent Gaussian of standard deviation \(e^{-s_j^*}\). The joint law of this output and the sampled sign differs from the ideal stationary experiment at \(p'\), at that precision, by \(O_\epsilon(e^{-c_\epsilon j})\) outside the exceptional prefixes. Indeed the mean displacement before the last Gaussian is bounded by a constant times the original noise scale plus the corrected-chart error. Dividing by \(e^{-s_j^*}\) bounds total variation of the translated Gaussians. Add the preceding total variation comparison of the residual laws. The exponent here may depend on \(a\). Constants absorb bounded \(j\).

Data processing gives an upper bound on the actual conditional sign entropy by that of the simulated observation. A total variation error \(b\) changes a binary conditional entropy by at most \(H_{\rm bin}(b)+b\log2\), by splitting the common part of the joint measures. Average first over \(p'\) given \(w\), then over prefixes, using the preceding mixing estimate. The resulting bound is \(e(s_j^*)+O_\epsilon(e^{-c'_\epsilon j})\), reducing the exponential constant if necessary. Sum, use (A1), and take Riemann sums with the integrable \(x^{-1/2}\) bound at zero. Letting \(\epsilon\downarrow0\) proves (A4) for Gaussian observations.

The difference between grid and Gaussian conditional entropies of **any** requested word, also given any fixed shorter prefix, is \(O(1)\). Indeed the cost of guessing the grid index from the Gaussian output and the extra mutual information within each grid cell are bounded as in §2. Thus the result holds for grids. The same comparison with exact observations at \(j=1,\ldots,k-1\) uses \(s_j^*=(1-3\epsilon)(\chi_2-\chi)j\) without the width-of-noise condition. In particular
\[
      H_\omega(Z_k\mid T_q(z))\le (d/\sqrt\delta+o(1))\sqrt k .   \tag{A6}
\]

## 4. Entropy of a fine reading

To finish (A5), the lower half of (A2) applies without the sibling estimate at every initial chart. Its maximum has the same asymptotic mean uniformly in the stated input laws. Indeed the first \(\lceil N^{1/4}\rceil\) summands and their partial maxima contribute \(o(\sqrt N)\) deterministically. The remaining sequence has law exponentially close in total variation to the stationary one by §3. Widths have bounded distortion and the stopping-time comparison uses just the width law and the maximal moment estimate.

For the upper half fix \(a_*<a<1\). Let \(q_k=\overline{Z_k}q\), \(\omega_k\) the actual conditional tail law, and now use \(L_k=-\log W_{Z_k}(q)\). The Gaussian entropy identity gives
\[
 D_{q,\omega}(\chi N)
   =\mathbb E_\omega\ell_{N,a}
          +\mathbb E_\omega D_{q_k,\omega_k}(\chi N-L_k)+O(1).   \tag{A7}
\]
As in (A3) this uses \(H_\omega(Z_k)-\mathbb E_\omega L_k=O(1)\), by the Gibbs bounds and exponential mixing from the initial history, and the bounded grid-to-Gaussian cost. The second expectation divided by \(\sqrt N\) tends to \(d\sqrt{1-a}\). Here is the comparison in detail.

Choose \(\epsilon>0\) so small that \((1-2\epsilon)\delta a>1-a+2\epsilon\). Outside exponentially small probability, sandwich the residual argument between \(s_\pm=\chi(1-a\pm\epsilon)N\) by monotonicity. Couple \(p'\) after position \(k\) as in §3. At either fixed argument the two corrected coordinates differ by less than \(e^{-s_+}\) uniformly, outside exponentially small probability. Thus their normalized chart grid partitions at mesh \(e^{-s_\pm}\) meet with bounded multiplicity in both directions, since the separate coordinate changes are uniformly bi-Lipschitz. For any common input their entropies differ by \(O(1)\). Replacing \(\omega_k\) by \(\nu_{p'}\) costs \(o(1)\) in grid entropy because the total variation error is exponentially small and the log grid cardinality is \(O(N)\). Averaging over \(p'\) therefore gives \(D(s_\pm)+O(1)\), using mixing and the Gaussian-to-grid comparison again. The exceptional errors cost \(o(1)\) since all the relevant entropies are \(O(N)\). Send \(\epsilon\downarrow0\) and apply (A1).

Consequently (A4), (A7) give the upper coefficient
\(d(I(a)+\sqrt{1-a})=d\sqrt{1+1/\delta}\), as asserted. In particular for \(a>a_*\) the mean log loss differs from \(D_{q,\omega}(\chi N)-d\sqrt{(1-a)N}\) by \(o(\sqrt N)\). For all \(0<a<1\), subtract the segment upper bound (A4) from the lower bound at any later fraction \(b>\max(a,a_*)\). This gives
\[
 \liminf_N \mathbb E_\omega\ell_{N,a}/\sqrt N
       \ \ge\ d\big(I(a)-\sqrt{1+1/\delta}+1\big).               \tag{A8}
\]
The expression is positive for \(a>(\sqrt{1+\delta}-\sqrt\delta)^2\). The actual lower bound is positive at **every** fixed positive fraction by the next argument.

## 5. Every positive fraction has a nonvanishing error probability

Let \(G_0\) be standard normal and write \(B=d\sqrt{1+1/\delta}\). For \(0<a<1,\ x\ge0\), the following hold uniformly over all fixed initial charts and all grid translations:
\[
\begin{split}
 \liminf_N \Pr\{\ell_{N,a}>x\sqrt N\}
  &\ge\sup_{y>B\sqrt{1-a}}
       \left(1-\frac{B\sqrt{1-a}}{y}\right)
       \Pr\{v\sqrt a\,|G_0|>x+y\}>0,\\
 \liminf_N \mathbb E_\omega\ell_{N,a}/\sqrt N
  &\ge\mathbb E\big(v\sqrt a\,|G_0|-B\sqrt{1-a}\big)_+>0.         \tag{A9}
\end{split}
\]
In particular optimal word decoding has success bounded strictly below one at *every* positive linear reading rate, in the empty chart as well as all other charts. This removes the earlier fraction restriction for positivity in [F2](fractions.md). The lower bound in (A9) can be extremely small as \(a\downarrow0\).

**Proof.** Condition on the actual length-\(k\) prefix \(w\). Inside its image the measurement grid becomes a residual grid of mesh \(e^{-(\chi N-L_k)}\), with known translation. Let \(D_{\rm tail}\) be the sampled log mass in that residual grid divided out by its mesh, i.e. the log of the mass-to-mesh ratio under \(\omega_k\). It is random given \(w\). For prefixes with \(|L_k-\chi k|\le N^{3/4}\), the uniform bound (A5) gives
\[
       \mathbb E[(D_{\rm tail})_+\mid w]
                     \le (B\sqrt{1-a}+o(1))\sqrt N .             \tag{A10}
\]
Indeed \(s=\chi N-L_k\sim\chi(1-a)N\) uniformly and the expected negative part is bounded by the grid count, since the probability of mass below \(e^{-s-y}\) is at most \(3e^{-y}\). These prefixes have probability tending to one.

Let \(M_k=\max_{0\le j\le k}R_j\). The lower counting argument of (A2) gives a bound for the sampled full log mass-to-mesh ratio from below by \(M_k-O(\log N)\), with probability tending to one, on these prefixes. Its expected shortfall there is also \(O(\log N)\) by the same union bound. The log mass-to-mesh ratio for the contribution of the sampled prefix is \(R_k+D_{\rm tail}+O(1)\) by the Gibbs estimate. Thus, on the good prefixes,
\[
              \ell_{N,a}\ge M_k-R_k-(D_{\rm tail})_+-E_N,
          \qquad E_N\ge0,\quad \mathbb E E_N=O(\log N).
\]
Replace \(M_k-R_k\) by a function of the prefix alone at bounded error, by using an arbitrary fixed extension of \(w\) and bounded distortion. Denote this function by \(B_k(w)\). The functional central limit theorem with reversal of Brownian increments gives \(B_k/\sqrt N\Rightarrow v\sqrt a\,|G_0|\). This convergence also holds uniformly under initial histories by the same short deletion and mixing used in §4.

Choose prefixes for which \(B_k>(x+y+\epsilon)\sqrt N\), and apply Markov's inequality to (A10) separately on **each** such prefix. This is where uniformity over initial charts and tail laws is needed. Discard the event \(E_N>\epsilon\sqrt N\) at a cost \(o(1)\), then send \(\epsilon\downarrow0\). This proves the first inequality. For the second, condition on the prefix and use nonnegativity together with (A10). The lower bound is the expectation of \((B_k-(B\sqrt{1-a}+o(1))\sqrt N)_+\) on the good prefixes, up to \(O(\log N)\). Truncation and weak convergence give the claim. Finally any decoder's success contribution from \(\ell_{N,a}>x\sqrt N\) with \(x>0\) is at most \(e^{-x\sqrt N}\). This proves the error assertion.

## 6. The sharp arcsine upper bound at late fractions

For every \(a_*\le a<1\), uniformly over initial charts and grid origins, the optimal success satisfies
\[
        \limsup_N S_N(a)\le\frac2\pi\arccos\sqrt a .             \tag{A11}
\]
This matches the known empty-chart limit at almost every strength, throughout the stated fraction range. Here it holds at every sufficiently weak critical strength. In fact, with \(k=\lfloor aN\rfloor\), for every \(\eta>0\)
\[
  \Pr\left\{\ell_{N,a}<
       \max_{j\le N}R_j-\max_{k\le j\le N}R_j-\eta\sqrt N\right\}
                                      \longrightarrow0 .        \tag{A12}
\]

**Proof.** First use stationary input \(\nu\) with the prescribed chart \(q\). Attach its stationary two-sided extension, with reversed past \(p\). At position \(k\) the two corrected residual charts from \(q,p\) differ by \(o(e^{-s})\) with high probability, for \(s=\chi N-L_k\). Indeed the difference is \(O(\exp(-(\chi_2-\chi)k+o(N)))\), and \(s=\chi(1-a)N+o(N)\), with strict margin by \(a>a_*\). The residual sampled grid cell therefore lies in a stationary-chart ball around the same sampled tail of radius \(Ce^{-s}\), using the two uniform coordinate changes. Its mass under the prescribed conditional tail law is at most \(C\) times that under \(\nu_{p_k}\) by Gibbs comparison.

Write \(L'_i=-\log W_i(p_k)\) for the stationary residual widths evaluated on the residual sample, and \(\tau'\) for the first index with \(L'_i\ge s\). In that chart the upper sibling decomposition from (A2) applies to the ball just described, including its constant radius multiplier. Even for this random \(s=O(N)\), the sum of normalized sibling terms has expectation \(O(N^2)\) after restriction to \(s\ge0\), by rounding each nonnegative argument down and summing over all \(O(N)\) possible integers at the \(O(N)\) positions. The unconditional distribution at every position is stationary. Markov's inequality therefore gives
\[
         D_{\rm tail}\le
             \max_{0\le i\le\tau'}(R_{k+i}-R_k)+O(\log N)
\]
with probability tending to one. The stopping time satisfies \(\tau'/N\to1-a\) in probability by the width law. The corresponding lower estimate for the full sampled grid mass uses the counting half of (A2) in the prescribed chart up to its full stopping time \(\tau\), with \(\tau/N\to1\). The functional central limit theorem allows either random endpoint in a maximum to be replaced by its deterministic equivalent at cost \(o_{\Pr}(\sqrt N)\). Subtracting the log numerator from the log denominator gives (A12). For other allowed initial input laws, domination by a constant times \(\nu\) transfers the high-probability event, and uniform two-sided Gibbs comparison changes sampled log posteriors by only \(O(1)\).

For the endpoint \(a=a_*\), compare to \(b>a_*\). The difference \(\ell_{N,b}-\ell_{N,a_*}\) is nonnegative, and by the segment version of (A4) its mean divided by \(\sqrt N\) has upper limit at most \(d(I(b)-I(a_*))\). Also the drawdown on the right of (A12) only increases with the prefix length. Apply (A12) at \(b\) with half the tolerance, use Markov's inequality for the difference, and send \(b\downarrow a_*\).

The Brownian maximum over \([0,1]\) coincides with that over \([a,1]\) precisely when its almost surely unique maximizer falls in the latter interval. The arcsine law gives the probability in (A11). For any fixed positive tolerance, success on samples with log loss larger than that tolerance times \(\sqrt N\) tends to zero. Use (A12), then send the tolerance to zero.

These conclusions allow decoding of each fixed finite prefix from the exact scalar. In the opposite direction (A6) is a square-root upper bound on unresolved exact information, not vanishing of that information. Neither the all-strength empty-chart exact inverse nor the full empty-chart arcsine law follows from these estimates.
