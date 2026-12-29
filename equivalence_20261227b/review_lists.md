# Independent review of the arbitrary-list lower bound

**Assessment.** I found no blocking error in [ML](lead_lists.md) for the comparison class of [MA](lead_mixed.md). Retain the bounded real probe assumption in the growth assertion, or the \(L^{6+\delta}\) version justified by the truncation estimate in MA. A normalized eigenprobe and a gap alone are not the integrability input used by that proof. The exact worst-case dimension \(r+2\) in dimension four follows for each fixed finite positive list of rational rank \(r\ge3\), with the upper bound from [MD](mixed_device.md). The residual lower-bound set can depend on the prescribed list.

## 1. The simultaneous approximation argument

For any three rationally independent times the normalized numbers \(1,\alpha,\beta\) remain rationally independent. The approximation errors
\[
             e(q)=\max(\|q\alpha\|_{\mathbb T},\|q\beta\|_{\mathbb T})
\]
are positive. Partitioning the square into \(n^2\) boxes and using the first \(n^2+1\) multiples gives \(\delta(n^2)\le1/n\), so the sequence of strict improvements is infinite. Two consecutive integer triples \(v_j=(q_j,p_j,s_j)\) cannot be proportional, since proportionality would multiply both residual coordinates by the number \(q_{j+1}/q_j>1\).

If \(H\delta(H)\) were bounded at all sufficiently large integers, then
\[
                   e(q_j)=\delta(q_{j+1}-1)\le C/q_{j+1}
\]
after increasing the constant by at most a factor of two. Subtracting \(\alpha\) and \(\beta\) times the first column from the other two in the three-row determinant leaves the signed residuals. Each determinant term has one denominator and residuals from two distinct rows. Their product is at most \(q_{j+1}e(q_{j-1})e(q_j)\). Therefore the integer determinant has magnitude at most \(6C^2/q_j\), eventually zero. Consecutive pairs are independent, so overlapping triples force one fixed plane through the origin spanned by two integer vectors. Their normalized successors converge to \((1,\alpha,\beta)\), contradicting rational independence. This proves (ML2). It furnishes unbounded excess along a subsequence, with no power gain asserted.

## 2. A version of ML3 with explicit constants

One may take \(M\delta(H)\ge10\) and \(C_0=\sqrt6\) in ML3. With \(m=\lfloor H/3\rfloor\) and \(a_j=(m-|j|)_+\), the squared modulus of the length-\(m\) geometric sum has Fourier coefficients \(a_j\). Thus its fourth power in modulus, denoted \(K_m\) in ML, satisfies the exact identities
\[
 \begin{aligned}
        \int K_m&=\sum_j a_j^2=(2m^3+m)/3,\\
        \int (1-\cos 2\pi x)K_m(x)\,dx
                        &=\tfrac12\sum_j(a_{j+1}-a_j)^2=m .
 \end{aligned}
\]
Use \(P_H=(3/m^2-1+\cos 2\pi x)K_m\). Its degree is at most \(2m-1\le H\), its mean is \(m+1/m\), and each absolute Fourier coefficient is at most \(3m+1/m\) by splitting the two nonnegative terms before taking absolute values. On \(|x|\le1/2\) we have \(1-\cos 2\pi x\ge8x^2\), so positivity requires \(|x|<\sqrt{3/8}/m\le\sqrt6/H\) since \(m\ge H/4\) for \(H\ge10\).

A sum of two independent uniform integers on \(\{0,\ldots,M-1\}\) has character average the square of the original geometric average. Its modulus is bounded by \(\min(1,(2M\|h\xi\|_{\mathbb T})^{-2})\) at the indicated frequency, using value one when the denominator is zero. Independence across the two coordinates gives the product. For \(0\le h\le H\) the corresponding points of the two-torus are separated by \(\delta=\delta(H)\) in sup distance, since their nonzero index differences have magnitude at most \(H\).

On each signed half-axis use bins of absolute coordinate in \([j\delta/2,(j+1)\delta/2)\), \(j\ge0\), clipped to the centered square, assigning each boundary to just one bin. Each product cell contains at most one point. A nonzero \(h\) cannot have both indices zero by separation from the origin. The four sign choices are harmless even at an axis. The sum over positive frequencies of the modulus bounds is therefore at most
\[
                    4\left[\left(1+\frac2{(M\delta)^2}\right)^2-1\right],
\]
using \(\sum_{j\ge1}j^{-2}<2\). With negative frequencies and the Fourier coefficient to mean ratio bounded by three, the total nonconstant contribution relative to the mean is at most
\[
                    24\big((1+2/100)^2-1\big)=0.9696<1 .
\]
This proves positivity of the average at every translate with absolute constants and no logarithmic loss. The sampled integers are at most \(2M-2\).

For the positive times take \(M=\lfloor T/(4(t_1+t_2))\rfloor\). If \(T\delta(H)\ge80(t_1+t_2)\) and \(T\ge2t_0\), then \(M\delta(H)\ge10\). The two noninitial clock contributions total at most \(T/2\). Approximate the target residue in units of \(t_0\) and add the integer multiple of \(t_0\) to remove the whole part. That integer is positive since the remaining target is at least \(T/2\) and the error in these units is less than \(1/2\). The physical error is at most \(\sqrt6\,t_0/H\). If the covering points themselves are required inside the closed interval, first move endpoint targets inward by this error, doubling the bound. The interpolation proof uses strict interior intervals anyway.

## 3. The slowly widening scales

Take an increasing sequence of integers \(H\) with \(Z=H\delta(H)\to\infty\) and \(w=Z^{1/5}\to\infty\). Since \(w\le H^{1/5}\), the unsmoothed value \(H^2/w^4\) is at least \(H^{6/5}\), so the floor has negligible relative effect. For \(R=\lfloor H^2/w^4\rfloor\) and \(\sqrt R\,w^{1/4}\le E\le\sqrt R\,w\),
\[
 \begin{aligned}
       \sqrt R&\asymp H/w^2,\qquad E/H\lesssim1/w,\\
       T\delta(H)&\ge\sqrt R\,\delta(H)/w\gtrsim w^2,\qquad
                              T=R/E,\\
       E/R^{3/4}&\le w/R^{1/4}=O(H^{-1/10}).
 \end{aligned}
\]
Thus all times tend uniformly to infinity and the last bound is stronger than the asserted polynomial control. For \(D_R=R(1+\log\log w)\) the ratio of the actual mesh bound to \(T/D_R\) is \(O((1+\log\log w)/w)=o(1)\) uniformly on the entire scale list. The scales in a geometric progression of any fixed ratio \(B>1\) number
\[
                     \frac{3\log w}{4\log B}+O(1).
\]
This grows even if \(w\) tends to infinity more slowly than every fixed power of \(H\). Since \(w=O(R^{1/6})\), there are \(O(\log R)\) scales. The approximation parameter \(H_R=\log\log w\) is eventually at least one, tends to infinity and is \(o(\log R)\). The proof does not require monotonicity outside the chosen subsequence.

## 4. Adapting the determinant and clock arguments

I checked the uses of (V1) in [MV](mixed_volume.md) and [its transfer proof](mixed_volume_transfer.md), beyond merely substituting the new endpoints.

* In dimension \(d\ge4\), the candidate count obeys \(M_E/R\gtrsim E^2/R\ge w^{1/2}\). The independent-set bound after discarding close pairs only needs this ratio to diverge. The horizontal pair sum is unchanged because the boxes still have side of order \(\sqrt E\), and the deterministic angular spacing for a common horizontal index is larger than \(\varepsilon E/R\). The selection of one \(G_R\) with at least half the scales good therefore works with a fixed separation constant. The cube and that constant can be fixed before \(B\) and the actual scale labels.
* The diagonal estimates use \(TE=R\) and separation, with constants independent of \(E,H,w\). The cross-block errors use the fixed large ratio \(B\) and at most a polynomial number of entries. The count \(M\asymp R\log w\) replaces \(R\log R\) on both sides of the rectangular determinant estimate. The first variation at a selected mode remains bounded below in absolute value by a constant times \(1/E\), which costs only \(O(\log R)\) per row. These checks also follow from [the direct inverse calculation](review_volume_input.md).
* There are \(O(R\log R)\) Fourier terms with frequencies \(O(R^{3/8})\). Their sum times \(e^{-R}\) decays in every fixed smooth norm. The determinant coefficient lower bound is \(e^{-CRM}\), and the analytic upper bound has log size \(O(M\log R)\). These rates use the actual \(M\), so the relative scale loss from taking fewer good blocks does not amplify the continuation cost. The fixed transfers preserve \(O(RM)\), the single shrinking interval costs \(O(RM(1+H_R))\), and the further packet transfer is again over a fixed real interval. The result yields \(\gtrsim R\log w\) singular directions with inverse cost \(e^{O(D_R)}\). No asymptotic inequality requires \(\log w\) to dominate \(\log\log R\).
* In the conversion to actual sums choose \(J_R=\lceil C D_R\rceil\) with sufficiently large fixed \(C\). The mesh ratio above gives enough separated nodes inside each prescribed half. The error \(2^{-J_R}\) absorbs the polynomial column count and the canonical lower singular value, while the interpolation norm \(e^{O(J_R)}\) preserves the claimed exponential cost. Polynomial reproduction keeps every moment cancellation on each entire scale, including zero mean. The low projection error \(e^{O(D_R)-R^2}\) on these vectors is still negligible. The mesh here was obtained using only the three selected clocks.

## 5. Quantifiers and the final row count

For a fixed list, choose the triple, its arithmetic subsequence, and the associated scales first. The open tests of MA are then applied along this one subsequence. The approximants at inverse cost parameter \(H_R\) converge to each chosen background because \(H_R\to\infty\). The packet verification uses only sufficiently large \(R\), smooth convergence of these bases and the fixed first-gap and Morse bounds. Thus the union of successful tests on every subsequence tail is dense in the same nonempty open set as in MA. A countable intersection of these open dense unions, followed by the square-cyclicity condition, gives the residual set for the fixed list.

The \(r\) independent elements used for the row count can differ from the interpolation triple. The common mixed protocol supplies the isometry and step intertwining on the same reached space for every one of the listed steps. Consequently the \(\binom{D+r}{r}\) distinct formal monomials are evaluated at genuinely distinct time sums by rational independence. Commutation on the full hidden space is unnecessary. If the desired ball bound fails at a tested radius, the degrees in the annihilator argument of MA remain polynomial in \(R\), since \(r\) is fixed, \(D=O(R(1+\log\log w))\) and \(\ell=O(R\log w)\). The number of output windows still dominates these polynomial costs times \(e^{2R^{1/4}}\). The stationary truncation estimate absorbs the coefficient cost after choosing a large fixed multiple in \(D=\lceil A D_R\rceil\), using bounded probes or the stated stronger integrability assumption of MA.

For all sufficiently large successful indices one therefore has
\[
   \frac{|B_{2D}(o)|}{(2D)^{r+1}}
          \ \gtrsim\ \frac{\ell}{D}
          \ \gtrsim\ \frac{\log w}{1+\log\log w}\ \longrightarrow\ \infty .
\]
The constants and the initial threshold of this estimate may depend on the site and the comparison, without affecting the conclusion for every site. Separated placement with bounded jumps in dimension at most \(r+1\) contradicts this subsequence bound by packing. The matching upper theorem MD applies to any prescribed rank-\(r\) list and any finite complete band in dimension four. A larger complete band preserves the lower obstruction by restriction. On the torus the simple Morse neighborhood in MV is fixed before choosing clocks, so countably many lists can be handled on a common residual intersection there. The argument does not take an uncountable intersection of list-dependent residual sets. The lower claim in higher dimensions does not supply the four-dimensional upper theorem in those dimensions.

## 6. Additional range from the same arithmetic device

For \(d\ge5\) one can in fact obtain the lower growth claim for every prescribed list of rational rank \(r\ge2\) using only two independent times for the input. This extension does not change the critical \(d=4\) result. Write \(\alpha=t_1/t_0\) irrational. At consecutive strict improvements \(q_j,q_{j+1}\) of \(\|q\alpha\|_{\mathbb T}\), the two denominator and nearest-integer vectors have nonzero integer determinant by the same strict-decrease argument. Hence
\[
                 1\le q_{j+1}\|q_j\alpha\|_{\mathbb T}
                       +q_j\|q_{j+1}\alpha\|_{\mathbb T}
                   \le 2q_{j+1}\|q_j\alpha\|_{\mathbb T}.
\]
At \(H=q_{j+1}-1\) the minimum through \(H\) is at least \(1/(4H)\). The proof of ML3 with one coordinate uses the same kernel and the one-dimensional bin sum, even smaller than the preceding bound. Thus \(T/H\to\infty\) gives mesh \(O(1/H)\) by nonnegative sums.

Choose \(2/d<\beta_-<\beta_+<1/2\), and let \(R=H^2\) on this subsequence. Then \(T/H\ge H^{1-2\beta_+}\) and \(E(1+\log\log R)/H\to0\) uniformly. The original MV scales and \(H_R=\log\log R\) are admissible without the widening modification. The same list-dependent Baire proof and the full rank-\(r\) row count therefore give the stronger gain of MA along this subsequence, of order \(\log D/\log\log D\) over \(D^{r+1}\). This is solely a lower statement for \(d\ge5\).
