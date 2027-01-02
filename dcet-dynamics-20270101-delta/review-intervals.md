# Projected Gibbs spectra, endpoint concentration and the Sobolev boundary

This note checks [the interval analysis](intervals.md) and strengthens three conclusions. The low-order spectrum reduces to a single pressure derivative test. At the high-order pressure boundary the grid \(L^q\) costs grow at least logarithmically, even though \(D_q=1\). In the disconnected positive-pressure window the fractional Sobolev obstruction is strict, including its endpoint.

## 1. Scope of the check

Use the same small positive cosine window, widths \(W_w(p)\), scalar charts \(T_p\), geometric potentials \(\phi,\xi\) and zero \(P(S\phi)=0\) as in [intervals.md](intervals.md). The following audit takes [January (D3), (D5), (D16) and §8](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md) as inputs. In particular the arbitrary ergodic input statement in January §8 is essential. This is not a separate proof of the dimension-growth theorem there.

* The congestion estimate (1) applies to closed hulls and finite as well as infinite charts. At a partial prefix of length \(j\), the possible error from inverting the one common center is at most \((5/2)(2/3)^{n-j}\) when \(W_w\ge t/3\). The chart-padding error tends uniformly to zero with \(j\). Cesàro averaging gives the required uniform \(o(n)\) loss even at the two ends of a word. Periodic empirical laws are invariant, and backward frequencies identify ergodic components using the past alone. Thus taking a finite cover of invariant laws is legitimate. The strict pressure gap away from equilibrium uses upper semicontinuity of the posterior entropy, obtained by the continuous trial probabilities.
* For the Assouad bound (3), after restarting an exact fiber in a cylinder the new target is known exactly. There is no width cutoff to preserve. Each metric scales by the prefix diameter up to bounded distortion, so the uniform count at scale \(r/R\) suffices. The conditional cylinder entropy and ordinary Birkhoff cost statements pass jointly to typical conditional measures by disintegration. On a fixed first-sign piece (D3) identifies the state metric on the fiber with the \(\xi\)-metric. The sharpness statement is over the family of charts. It need not exhibit a maximal fiber in each prescribed finite chart.
* For the moment bounds (4)–(5), the exponent for \(q>1\) really is affine in the ergodic decomposition because the posterior entropy is affine there. For \(q<1\) the expression involving \(\min(h,\chi)\) need not be affine. Entropy approximation by random-phase independent blocks resolves the latter lower bound. Section 2 below gives a second route avoiding this approximation. The critical hull-count and information-dimension arguments have the indicated scopes.
* The protected-gap argument in (6) uses the bounded-run restriction from [the earlier interior proof](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/interior.md). The original estimates extend to infinite initial charts by uniform limits and the positive strict margins in the construction. Copying a sufficiently long prefix before appending growing runs gives a hole at every scale with a fixed relative length for the given experiment. The one-sign replacement is needed for holes on both sides, whereas one hole per scale suffices for the regularity estimate below.

## 2. The low-order spectrum has at most one transition

Let \(\mu\) be Gibbs for a Hölder potential \(\psi\) with \(P(\psi)=0\). Write \(\sigma_p=(T_p)_*\mu\). Define \(b(r)\) and its equilibrium state \(\eta_r\) by
\[
              P(r\psi+b(r)\phi)=0,\qquad
              \eta_r=\mu_{r\psi+b(r)\phi}.
\]
Then \(b(0)=S,\ b(1)=0\). The function \(b\) is analytic and convex, being the supremum of \((h_\nu+r\int\psi\,d\nu)/\chi_\nu\), where \(\chi_\nu=-\int\phi\,d\nu>0\). Put
\[
          H(r)=b(r)-r b'(r)=h_{\eta_r}/\chi_{\eta_r}.
\]
Since \(H'(r)=-r b''(r)\), this ratio is nonincreasing for \(r>0\), and strictly decreasing unless \(b\) is affine.

For \(0<q<1\) the formula is
\[
 (1-q)D_q=
 \begin{cases}
 b(q), & S\le1,\\
 1-q, & S>1,\ H(1)\ge1,\\
 1+q b'(r_*), & S>1>H(1),\quad 0<q<r_*,\\
 b(q), & S>1>H(1),\quad r_*\le q<1 .
 \end{cases}                                                    \tag{R1}
\]
In the third and fourth cases \(r_*\) is the unique point of \((0,1)\) with \(H(r_*)=1\).

Indeed the numerator of (5) is the minimum over \(q\le\theta\le1\) of
\(\theta h_\nu+q\int\psi\,d\nu+(1-\theta)\chi_\nu\). After division by \(\chi_\nu\) the supremum is bounded above by the minimum of
\[
             F(\theta)=\theta b(q/\theta)+1-\theta .
\]
At a minimizer take \(\nu=\eta_{q/\theta}\). If the minimum is interior, then \(F'(\theta)=H(q/\theta)-1=0\) and the two terms in the original minimum agree. At the left endpoint \(H(1)\ge1\), so the minimizing choice for this \(\nu\) is indeed \(\theta=q\). At the right endpoint \(H(q)\le1\), so the minimizing choice is \(\theta=1\). Thus an ergodic Gibbs law always realizes the supremum, and substitution proves (R1). Together with (4), this also gives uniformity in the initial chart at order one by squeezing finite-grid entropies between orders \(1\pm\delta\) and then sending \(\delta\downarrow0\).

## 3. Full dimension with logarithmic divergence at the upper transition

Fix \(q>1\) with
\[
                  P(q\psi-(q-1)\phi)=0.                         \tag{R2}
\]
Thus the symbolic value \(d_q\) of (4) equals 1, not just the projected value. Assume \(S>1\). Then for every chart, uniformly as \(t\downarrow0\),
\[
         t^{1-q}\sum_{I:\ {\rm mesh}\ t}\sigma_p(I)^q
                            \ \ge\ c\log(1/t).                  \tag{R3}
\]
In particular there is no \(L^q\) density. More generally, for every sufficiently small \(v>0\),
\[
              \sup_{|E|\le v}\sigma_p(E)\ge c v^{1-1/q},         \tag{R4}
\]
where \(|E|\) is Lebesgue length. These are lower bounds only.

To prove this, let \(\eta=\eta_q\). The derivative of \(P(r\psi-(r-1)\phi)\) at \(q\) equals \(\int(\psi-\phi)\,d\eta\) and is strictly positive. Indeed this convex analytic pressure vanishes at \(1,q\) and is positive at \(0\) since \(S>1\). A zero derivative would force an interval of constancy. Equivalently the projected words of the critical tilt accumulate excess log density at a positive linear rate.

Stop a code at the first word \(w\) with
\[
                         \mu[w]/W_w(p)\ge T ,
\]
for large \(T\). The ratio at the stop lies in \([T,3T]\) by the width bound. By Gibbs comparison,
\[
       \eta[w]\asymp \mu[w]^q W_w(p)^{1-q}
                     \asymp T^{q-1}\mu[w]\asymp T^q W_w(p).
\]
At least half the \(\eta\)-mass stops by depth \(\lceil A\log T\rceil\) for fixed sufficiently large \(A\), uniformly in \(p\). In fact the log ratio at this depth is the Birkhoff sum of \(\psi-\phi\) up to a uniform bounded error. Keep the resulting finite antichain. Its hulls have total length \(O(T^{-q})\) and their union has \(\sigma_p\)-mass at least \(cT^{1-q}\). This proves (R4) on choosing \(T\) a suitable constant times \(v^{-1/q}\).

All retained hulls have width at least \(3^{-\lceil A\log T\rceil}\). For \(T_0\le T\le t^{-\delta}\) with \(\delta>0\) sufficiently small, this is at least \(t\). Enlarge each hull to the mesh cells it meets, still at total length \(O(T^{-q})\). The histogram \(f_t\) with constant value \(\sigma_p(I)/t\) in each such grid cell of the full grid has integral at least \(cT^{1-q}\) on the enlarged union. Hence
\[
                    \int_{\{f_t>c'T\}} f_t\ge c''T^{1-q}
\]
for some fixed small \(c'>0\). Multiply by \(T^{q-2}\) and integrate over that range. Tonelli bounds the resulting left side by \(C_q\int f_t^q\), and the right side is at least a constant times \(\log(1/t)\). This gives (R3). Jensen would bound all these costs by \(\int f^q\) for any \(L^q\) density \(f\).

When \(S=1\), [January's zero-length theorem](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior2.md) already forbids any density in this family, without a logarithmic rate here. For \(S<1\), (R2) is impossible since \(b\) is convex and \(d_q=b(q)/(1-q)\le H(1)\le S\).

**One consequence for fractional smoothness.** If (R2) holds at \(q=q_c>1\) and \(S>1\), a density in \(W^{s,q}(\mathbb R)\) for \(1\le q<q_c\), \(0<s<1\), must satisfy \(s<1/q-1/q_c\). To see the strict endpoint directly, assume \(s_0=1/q-1/q_c\le s\). At dyadic mesh \(t\), Jensen and the part of the fractional seminorm with \(|x-y|\le t\) give \(\|f-f_t\|_q=o(t^{s_0})\). Here one may lower the seminorm order from \(s\) to \(s_0\) on distances at most one. Therefore
\[
 \|f_{t/2}-f_t\|_\infty\le C t^{-1/q}\|f-f_t\|_q
                         =o(t^{-1/q_c}).
\]
Dyadic summation gives \(\|f_t\|_\infty=o(t^{-1/q_c})\). On every set of length at most \(t\), the integrals of \(f_t\) and \(|f-f_t|\) are now \(o(t^{1-1/q_c})\), the latter by Hölder's inequality. This contradicts (R4).

## 4. Strict Sobolev obstruction from protected gaps

Assume \(S>1,\ \rho<\rho_U\) as in §4 of [intervals.md](intervals.md). Keep the protected subshift \(\Sigma_K\) of runs strictly shorter than \(K\) there. It is mixing for these large \(K\), since the run-length transitions connect all sign and length states and admit cycles of lengths 2 and 3. Write \(P_K\) for its pressure, and define
\[
            P_K(D\phi)=0,\qquad P_K(q\psi-\tau_K(q)\phi)=0 .
\]
Then \(D=\dim_H T_p(\Sigma_K)\) for every chart. Indeed each admissible word stopped at width \(t\) has restricted Gibbs mass \(\asymp t^D\) for \(D\phi\). The upper dimension follows by covering and the lower one by separation of the stopped representatives, which are mutually at distance at least \(c t\) by the protected-route estimate. This also gives \(D\ge 1-O(\epsilon^4)\) by the earlier bounded-run proof.

For any normalized Hölder Gibbs input \(\mu\), a density of \(\sigma_p\) on the line in \(W^{s,q}\), \(0<s<1,\ 1\le q<\infty\), must satisfy
\[
                       s<\frac{1-q+\tau_K(q)}q.                \tag{R5}
\]
In particular for the equilibrium law of \(S\phi\), the right side is \(S-1+(1-D)/q\). Thus equality in (7) of the interval note is excluded.

For the proof choose one protected representative \(x_w\) for each stopped admissible \(w\). In its radius-\(t\) ball the projected probability is at least \(\mu[w]\), since the entire hull lies there. The same ball contains a gap of length at least \(c't\). The family of balls has bounded multiplicity by separation. For a density \(f\), Jensen on each ball and comparison against zero on its gap give
\[
 \begin{split}
 \iint_{|x-y|\le 2t}
        \frac{|f(x)-f(y)|^q}{|x-y|^{1+sq}}\,dx\,dy
 &\ \gtrsim\ t^{1-q-sq}\sum_w\mu[w]^q \\
 &\ \asymp\ t^{1-q-sq+\tau_K(q)} .
 \end{split}
\]
The last step is the Gibbs estimate for the restricted pressure at zero. The integral on the left must tend to zero by integrability. This proves strictness without needing to sum overlapping scales. In particular the estimate concerns the actual exponent of the specified protected subshift and incurs no arbitrary dimension loss.

## 5. What remains undecided

The pressure obstruction (R2) is different from the support-gap obstruction (R5). For the equilibrium of \(S\phi\) at \(S>1\), the symbolic \(d_q\) equals \(S>1\) at every \(q>1\), so (R2) cannot apply even though every projected positive-order dimension equals one. The geometric obstruction still applies. Neither argument forces an interval in the disconnected positive-pressure regime or excludes all continuous densities. The bounds concern finite-resolution masses and regularity. They do not supply an exact decoder for a prescribed empty chart.

The mechanism also differs from [the transfer estimate](transfer.md). There a near-unit discount gives a uniform vertical ball exponent within an exponentially small error of the ambient dimension by Fourier cancellation. That bound controls every projected order \(q>1\) from below by the same exponent, since \(\sum_I\mu(I)^q\le(\max_I\mu(I))^{q-1}\). Here the pressure and conditional-word counts yield exact exponents while (R3) detects a divergence invisible to those exponents.
