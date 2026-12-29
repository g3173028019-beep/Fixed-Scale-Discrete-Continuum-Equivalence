# Independent review of EP and EP5

**Finding.** I found no blocking defect in [EP or EP5](lead_endpoint.md). The estimate at the threshold controls the **signed linear remainder** as well as the compression away from the exceptional direction. At \(\theta=b_2>K_{5/2}^{\ell}(b)\) the untouched retained modes can use a non-strict upper bound; every block subsequently tuned has strict slack. The free-prescription infimum is therefore attained exactly when \(b_2>K_{5/2}^{\ell}(b)\) under the stated hypothesis \(w_2=b_2\). Section 5 below gives an independent family with a diverging signed fifth moment showing that the exceptional direction itself cannot be discarded.

## 1. Parameters and the exact deficits

Take \(p=5/2,\ c=3/5,\ \ell_0=\max(\ell,-D_p(b))\) and \(u,h,\rho,r,a_0\) from [SPF](review_spectral.md). Then
\[
  2a_0\sqrt{\rho}=(1-h)/\cosh u,\qquad
  L_s=h+2a_0\sqrt\rho\cosh((1-s/p)u).
\]
At the breakpoint the defining equation for \(u\) gives \(h=0\). Above the breakpoint the ratio \(\cosh(cu)/\cosh u\) decreases to below \(b\), so \(0<h<1\). In particular \(L_0=L_5=1,\ L_1=b,\ L_p=\kappa,\ L_2=L_3=\gamma\). All the three-node weights are nonnegative and sum to one. The node 1 can have zero weight without causing either interpolation to fail.

The two low projections of \(H=|g|^p\) and \(\sigma H\) are controlled by the moments of orders \(5/2\) and \(7/2\), hence by the fourth bound. The lower bound in (E3) is SPF and its upper bound is obtained by splitting the two orthonormal eigenvectors \(1,g\) off the quadratic form. The constants never require an upper bound on \(m=\mathbb E|g|^5\).

Here are the exact scalar deficits for the branch \(\ell\ge-D_p(b)\). Use \(\mathbb E_+\) for the stationary pair of \(P_+=(P-\ell I)/(1-\ell)\), and \(b_+=(b-\ell)/(1-\ell)\), \(\kappa_+=(\kappa-\ell)/(1-\ell)\). Write \(W\) as in EP and \(A,B,C_0\) as in [PS2](lead_spectral.md). All expressions involving \(x\) in an integral below are restricted to \(ad>0\). Then
\[
\begin{split}
  A(\langle H,P_+ H\rangle-\kappa_+m)
      ={}&\mathbb E_+[(ad)^p W(x)]\\
         &+\frac B2\mathbb E_+[(a^5+d^5)\mathbf 1_{\{ad=0\}}]\\
         &+C_0\mathbb E_+[(ad)^p\cos(\pi x/u)]\\
         &+\mathbb E_+[a^4d(1-\sigma\sigma')].
\end{split}
\]
Indeed \(A\kappa_++B=b_+\), the \(\cosh x\) integral misses exactly the displayed endpoint term before the factor \(B\), and \(\mathbb E_+ a^4d\sigma\sigma'=b_+ m\). The cosine term is nonnegative by testing \(P_+\) on \(|g|^{p+\mathrm i\pi p/u}\) extended by zero at zero. The other three terms are nonnegative and each vanishes on the added identity transitions. Also the left side is \(A/(1-\ell)\) times the original slack. This gives (E4) for the original pair. For \(\ell<-D_p(b)\) the same identity holds directly for \(P\), with \(C_0=0\) and the tangent coefficients \(A,B\) of EP. There is no use of operator positivity on the original step in that branch.

For the shifted branch the scalar inequality in PS gives
\[
 W(x)\ge (F(u)-F(0))
       \left((1-(x/u)^2)^2-\cos^2(\pi x/(2u))\right).
\]
The coefficient \(F(u)-F(0)\) is positive. In the dimensionless variable \(x/u\) the quadratic coefficients at zero and one are \(\pi^2/4-2>0\) and \(4-\pi^2/4>0\). Strict convexity of \(\cos(\pi\sqrt z/2)\) below its endpoint chord for \(0<z<1\) gives strict positivity away from the nodes there. For \(x/u>1\), \(|\cos(\pi x/(2u))|\le(\pi/2)(x/u-1)<(x/u)^2-1\). For the tangent branch \(\phi(z)=\cosh(c\,\operatorname{arcosh}z)\) has strictly negative second derivative at \(z=\cosh u>1\), by differentiating \(c\sinh(cu)/\sinh u\) and using strict increase of \(u\coth u\). The tangent gap has exactly the two nonzero nodes. In both branches \(B>0\) and \(c<1\) give \(W(x)\ge c'\cosh x\) for large \(|x|\).

In (E5), outside the fixed ratio interval use \((ad)^p\cosh x=(a^5+d^5)/2\) and positivity of the gap relative to \(\cosh x\). At zero endpoints use the dedicated deficit. Sign disagreements in the bounded ratio interval are controlled by the last deficit because \(a^4d\) is comparable to both fifth powers there. On the remaining edges \(a^5\) and \((ad)^p\) are comparable. This proves both assertions of (E5), including the tangency branch where zero is an additional point in the distance set.

## 2. Good paths, transformed operators and signed averages

For a stationary path of length \(i+j\), take the maximal amplitude and one nearest bad edge. The intervening steps are good, so the maximal fifth power is bounded by a fixed multiple of the sum of endpoint fifth powers over the bad edges. This remains true if some amplitudes vanish. Every product with total exponent five is bounded by that maximal fifth power. The total contribution is \(O_{i,j}(1)\) by stationarity and (E5). Reversibility identifies the two propagated factors with the two sides of this path. Restricting to good edges throughout replaces both powers by the corresponding powers of \(Q\). Zero-length sides need no changes.

On \(d\mu=a^5d\pi\) off \(a=0\), the adjoint of \(T_s\) is \(T_{5-s}\). This follows by swapping \(X,Y\) in the restricted pair law. Both row sums are bounded by the good-edge ratio bound, giving a Schur estimate independent of \(\mu\)'s total mass. The sign commutes with the operators because it is constant on each good edge. The squared errors at \(s=0,1,p\) cost respectively at most constants times
\[
 \mathbb E[a^5\mathbf1_{\rm bad}],\qquad
 \mathbb E[a^3d^2\mathbf1_{\rm bad}],\qquad
 \mathbb E[d^5\mathbf1_{\rm bad}]+\|(P-\kappa)H\|_2^2.
\]
For \(s=1\) this uses the eigenfunction equation with the sign at the initial point, and conditional Jensen on the removed portion. The last operator term is bounded since \((\kappa-P)^2\le(\kappa-\ell)(\kappa-P)\) on the complement, the form there is nonnegative and \(O(1)\) by (E3), and the two omitted projections are bounded. Mixed powers on bad edges are controlled by the weighted arithmetic–geometric mean inequality.

For \(s=2,3\) ordinary interpolation of \(z^s\) in \(1,z,z^p\) at \(r^{-1},1,r\) is invertible since \(z^p\) is strictly convex. The error on the bounded positive ratio interval is Lipschitz and vanishes at those nodes. Squaring and applying conditional Jensen costs only (E5). Applying the three-node probability measure to the interpolant gives exactly \(L_s\). This proves the \(L^2(\mu)\) assertions, but alone would only bound the first moments by \(O(\sqrt m)\).

For the stronger signed averages, the sign change error in the quadratic form of \(\sigma H\) is bounded by \(2\mathbb E[(ad)^p\mathbf1_{\rm bad}]\). Thus both complementary quadratic forms of \(\kappa-P\) on \(H\) and on \(\sigma H\) are \(O(1)\). Their cross term is bounded by the positive-form Cauchy–Schwarz inequality, after which the two low vectors can be restored. This gives the required averages for \(s=p\) with either \(\xi=1\) or \(\xi=\sigma\). At \(s=0,1\) the direct discarded-edge bounds apply.

The signed measure \(\xi(X)(ad)^p\mathbf1_{\rm good}\,d\mathbb P\) is symmetric, even though it can have two signs. Averaging over the endpoint interchange therefore gives the even integrand \(\cosh((1-s/p)x)\). For both \(s=2,3\) this is \(\cosh(x/5)\). In the interpolation by \(1,\cosh(cx),\cosh x\), eliminating the value at 0 reduces the determinant to a nonzero multiple of
\[
       \frac{\phi(\cosh u)-\phi(1)}{\cosh u-1}-\phi'(\cosh u)>0 .
\]
Matching value and derivative at \(u\) and value at zero yields second-order vanishing at \(0,\pm u\) by evenness. On the compact good interval the absolute error is bounded by a multiple of the squared distance of (E5), so the same conclusion holds with the signed measure. The relation among \(L_p,L_1,L_0\) follows immediately by evaluating the even interpolation at zero and at \(u\) with weights \(h,2a_0\sqrt{\rho}\). This proves (E6).

Finally \(T_s^k1-L_s^k=\sum_{j=0}^{k-1}L_s^{k-1-j}T_s^j e_s\) has a bounded weighted norm for fixed \(k\). Moving the powers of \(T_2\) across the signed integral gives the powers of \(T_3\) on \(1\), with the sign commuting. The product of the two residuals has bounded integral by Cauchy–Schwarz and the constant contribution uses (E6). In the product of the two propagated terms the constant-constant piece is \(\gamma^{i+j}m_\xi\), the two mixed pieces are bounded by those signed averages, and the residual-residual term is bounded by the two norm estimates. Since \(T_2^i1=a^{-2}Q^i(a^2)\), the measure factor leaves exactly \(\xi a\) in the middle. This verifies both versions of EP.

## 3. Necessity in EP5

For a competitor at the exact eigenvalue \(b\) the complementary spectral measure of \(g^2\) is positive even with negative spectral parameters. Its moments are \(X_i-1-b^i(\int f^3)^2\). The inequalities between a positive even moment and the next odd moment force \(\theta\ge w_2=b_2\) since the smooth ratios tend to that isolated largest occupied multiplier. The inequalities pass to approximations of each fixed list. If \(\theta\le\kappa\), Jensen gives \(b^4\|g\|_4^4\le\|P(g^2)\|_2^2=X_2\). EP then bounds
\[
                    |T_{12}-\gamma T_{11}|
                 \le C_{1,2}+\gamma C_{1,1}
\]
uniformly in the candidate. The second square already allows arbitrary choices violating this bound. The approximation statement uses a fixed exact normalized eigenprobe multiplier \(b\), floor \(\ell\) and cap \(\theta\) while the word values are approximated. A varying approximate eigenvalue would require a separate argument at the threshold.

## 4. Sufficiency at the closed endpoint \(\theta=b_2>\kappa\)

I checked [PS5](lead_spectral.md), [SPF5](review_spectral.md), [F5d](five_lower_escape.md) and [F5e](review_escape.md) with this non-strict cap. There are three distinct spectral estimates.

1. **The mean and first-probe channels have strict slack.** For floor zero take the half step. At \(h=0\) the segment comparison number at its crossing is \(\sqrt\kappa<\sqrt{\theta}\). The small decrease in \(x\), followed by positive \(h\), gives \(\eta<\sqrt\theta\) with \(R_0>\sqrt b\). The choices of core parameter and exit probability make \(\max(6s+s^2,\eta)+s+\sqrt\delta<\sqrt\theta\). The root-vanishing upper estimate excludes a second top eigenvalue in either principal channel and the absolute lower estimate rules out extra high modes after squaring. For \(\ell<0\) choose \(\ell'\) just above \(\max(\ell,-D_p(b))\) and still negative. Continuity keeps \(K_p^{\ell'}(b)<\theta\). At fixed \(h>0\) decreasing \(u\) slightly makes \(R>b\), with \(h-2a\sqrt{\rho}>\ell\) and \(\eta<\theta\). The terminal mean diagonal before restoring its hold is at least \(h\) if \(\delta\le a\rho(1+r)\). The first-probe scaling \(b/R<1\) preserves the strict negative-floor margin. The two connecting bonds cost at most \(s+\sqrt\delta\), so their effects fit inside both margins. The direct construction needs no square in this case.
2. **The retained unobserved modes need no perturbation.** Take the reference truncation past the entire \(b_2\) eigenspace, which has finite multiplicity. For floor zero each retained unobserved channel is an orthogonal compression of \(\beta_i B_0\) with \(\beta_i\le\sqrt{b_2}\); for the negative-floor construction it is a compression with \(\beta_i\le b_2\). Core masses have been rescaled by a common factor, so these norms are unchanged by the mass normalization. The compressions are positive semidefinite since \(B_0\) is. Neither junction couples any of these modes to the new segment. The rotation in the cubic adjustment uses an unused direction orthogonal to every such label and leaves the channel matrices unchanged. Thus these reducing blocks satisfy the non-strict upper bound everywhere, including equality before any compression loss. There is no need for a uniform margin between their norms and the cap.
3. **The Jacobi and local corrections have separate strict slack.** The truncation can be taken far enough that the norm of the reference residual block is strictly below the appropriate cap, and below any smaller fixed positive target. Infinite support of \(f^2\) leaves a nonzero residual and infinitely many nonvanishing successive Jacobi bonds. Symmetric bond perturbations cost at most twice their maximum change. When using the direct step, including diagonal changes costs at most three times the maximum. For the latter choose that allowance also below a fixed fraction of \(-\ell\), preserving the lower spectral bound. In the squared construction the Jacobi matrix may become indefinite before squaring, but its norm stays below \(\sqrt\theta\). The local high multipliers can be chosen strictly below the corresponding cap in each case.

The ordering of the remaining choices is consistent. The cubic derivative at the reference cell is \(3\zeta>0\) in the notation of CF. This adjustment does not affect the root square coefficient or the spectral bounds. The even return moment at \(2j\) has derivative \(2d_j\prod_{k<j}d_k^2\) in the newly encountered bond. For the direct step the odd moment at \(2j+1\) has derivative \(\prod_{k\le j}d_k^2\) in the new diagonal, including derivative one at \(j=0\). The other Jacobi variables are reached later. Each fixed triangular system is therefore locally invertible. The junction distance may grow to put the desired corrections in any fixed strict perturbation allowance; uniform conditioning in the horizon is unnecessary. In both versions \(\rho r^5=1\), so every sufficiently far interior site contributes the same positive scalar capacity per unit fifth-form parameter at a fixed junction distance, up to the common normalization \(W\). Reserve enough sites for each symmetric Vandermonde tensor before fitting at the actual length. The near fifth contributions and the fourth corrections are independent of the final signed covariance parameters. The uniform entrywise margins, jump bound, and geometric estimates \(\rho r^q<1\) for \(q<5\) are unaffected by the non-strict bound on the separate low modes.

Thus the only time a strict upper bound at \(b_2\) might have been problematic is in an untouched reducing block. The closed inequality in EP5 suffices. The result concerns the family with arbitrary prescribed fifth matrices. The signed-direction estimate does not by itself exclude any one given bounded smooth record.

## 5. An independent sharpness check with nonzero signed growth

The signed leading term in EP is necessary even if both tails are present. Use the direct finite chains of SPF at the exact floor parameters \(a_0,h,r,\rho\) and \(a_e=a_0(1-\rho r)\), with levels \(0,\ldots,L\), \(L\ge2\). Give the sign variable \(z\) values \(2,-1\) with probabilities \(1/3,2/3\), so its mean is zero and \(\mathbb E z^5=10\). Keep this variable unchanged on all moves away from the root and on the bond between 0 and 1. At the root the outward probability is \(a_0\rho\) and the within-root matrix on the sign space is
\[
            (h+a_0/r) I+a_0(1-1/r)\Pi_{\rm const}.
\]
Here \(\Pi_{\rm const}\) averages in the new sign probabilities. The matrix is nonnegative, has the required remaining row sum \(h+a_0\), and is reversible for those probabilities. Use the normalized product of this sign law and the SPF level weights \(\rho^k\) below \(L\), \(\rho^L a_0/a_e\) at \(L\). On the constant and centered sign lines the two root diagonals are exactly \(h+a_0\) and \(h+a_0/r\). All other level coefficients are the same as in SPF, so both sector spectra, the floor and the complementary bound persist exactly.

Normalize \(g_L=z r^k/\|z r^\bullet\|_2\). This is a \(b\)-eigenprobe. Its normalization tends to a positive finite constant and the fourth moments are uniformly bounded since \(\rho r^4<1\). Its signed fifth integral diverges linearly in \(L\) by \(\rho r^5=1\) and \(\mathbb E z^5=10\). At levels farther than \(\max(i,j)\) from either end, both propagated squares are exactly \(P^i g_L^2=\gamma^i g_L^2\) and \(P^j g_L^2=\gamma^j g_L^2\), by the interior recurrence. The bounded number of excluded levels contribute \(O_{i,j}(1)\), since all neighboring amplitudes within this fixed horizon are bounded by a fixed multiple of the initial amplitude scale and the fifth mass per level is bounded. Thus these finite examples realize the nonzero signed growth direction in (E2) for every allowed floor. They do not purport to keep an arbitrary lower record fixed.

This review uses analytic identities and bounds, including the independent asymmetric example. It does not rely on a numerical inference at the spectral endpoint.
