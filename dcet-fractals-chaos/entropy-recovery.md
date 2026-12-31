# Recovering active directions from the entropy of one bit

Use [the untagged sign experiment](scalar-torus.md) at a fixed time \(t>0\), with
\[
        f=\sqrt2\sum_i a_i\cos x_i,\qquad b_i=a_i^2>0,\qquad
        \sum b_i=1,\qquad P_k=\sum_i b_i^k,\qquad r=e^{-t}.
\]
For signs of conditional mean \(\epsilon f\), write \(h_f(\epsilon)\) for the stationary sign entropy rate and \(D_f=\log2-h_f\). Varying strength can be implemented by independent sign flips from any stronger admissible readout. The microscopic spacing stays fixed.

**Theorem 25.** The entropy germ at zero strength determines the multiset of \(b_i\) and hence the minimum \(d+1\) in Theorem 24. If \(P_1,\ldots,P_{k-1}\) agree for two experiments, the entropy coefficients through order \(4k-1\) agree and
\[
 [\epsilon^{4k}] (D_f-D_g)=
          \tfrac12(P_k(f)^2-P_k(g)^2)B_k(r),\qquad B_k(r)>0 .      \tag{54}
\]
Here \(B_k\) is the sum of squares of the joint cumulants of a single \(\sqrt2\cos x\) along its stationary heat path at all strictly increasing \(2k\)-tuples of integer times starting at zero. Thus the first coefficient sensitive to the number of equally weighted directions occurs at order **eight**.

## 1. Why a cumulant square appears

For \(N\) signs put \(s_A=\prod_{j\in A}s_j\). Relative to independent fair signs the density is
\[
 R_N(s)=1+\sum_{\varnothing\ne A\subseteq[1,N]}
             \epsilon^{|A|}m_A s_A,\qquad
 m_A=\mathbb E\prod_{j\in A}f(X_j).
\]
The block deficit is \(\mathbb E_0 R_N\log R_N\). Treating the moments as formal variables gives derivative \(\epsilon^{|A|}\mathbb E_0 s_A\log R_N\) in \(m_A\). The sets in a contributing term of the logarithm must have symmetric difference \(A\). Their total size is at least \(|A|\), with equality exactly for a partition. Thus the derivative begins at order \(2|A|\) with coefficient
\[
 \kappa_A=\sum_{\mathcal B\text{ partition of }A}
         (-1)^{|\mathcal B|-1}(|\mathcal B|-1)!\prod_{B\in\mathcal B}m_B.
\]
This is the joint cumulant, affine in \(m_A\) with slope one. Holding smaller moments fixed, the dependence of the order \(4k\) deficit on all \(2k\)-point moments is therefore exactly \(\frac12\sum_{|A|=2k}\kappa_A^2\), up to a constant. Higher moments cannot contribute. Odd moments vanish. Independence of coordinate processes adds their log moment generating functions, so the order-\(2k\) cumulants are \(P_k\) times the one-circle cumulants. This proves the finite-block identity.

For passage to the rate, (3) of [the filter proof](prediction.md) on the full centered space gives contractions on a fixed ball for all sufficiently small complex strengths, with factor \(\kappa<1\). Simplicity is unnecessary for contraction. The conditional probabilities are \(1/2+O(|\epsilon|^2)\), with analytic logs. Total absolute mass on length-\(N\) words is at most \((1+C|\epsilon|^2)^N\). When increasing conditioning length by one, average the two conditional entropies over the longer words by stationarity. The common suffix gives a difference per history \(O(\kappa^N)\) up to a fixed factor. Shrinking the disk so \(\kappa(1+C|\epsilon|^2)<1\) proves uniform analytic convergence, also for the Cesàro means giving the block rate. Thus coefficients converge.

Each cumulant is \(O_k(r^G)\) for largest gap \(G\): replace heat across that gap by the constant projection, making the two groups independent and the cumulant zero. Each changed moment costs at most a constant times \(r^G\). Polynomial counting of gap lists proves square summability. Each pattern has asymptotically \(N\) translates, giving (54).

For positivity the one-circle cumulant is a polynomial in the successive \(r^{g_j}\), since the Fourier paths are finite with integer squared energies. Vanishing at every positive integer gap tuple implies identical vanishing by successive univariate interpolation. At zero gaps the polynomial gives the ordinary cumulant of \(U=\sqrt2\cos x\). Its generating function \(\varphi(z)=\mathbb E e^{zU}=\sum_{j\ge0}(z^2/2)^j/(j!)^2\) satisfies \(\varphi''+\varphi'/z=2\varphi\). Writing \(\varphi'/\varphi=\sum c_j z^{2j-1}\) gives \(c_1=1\) and \(2j c_j=-\sum_{a+b=j}c_a c_b\) for \(j>1\). Strict alternating signs prove nonvanishing. This is a polynomial argument on smooth data, using only positive gaps in the comparison. The positive power sums determine the multiset by Newton identities.

For four times with gaps \(a,b,c\), the one-circle cumulant is \(r^{a+c}(r^{4b}/2-2r^{2b})\), by applying heat to \(U^2=1+\cos2x\) and subtracting the pairings. Summing gives
\[
 B_2(r)=\left(\frac{r^2}{1-r^2}\right)^2
       \left[\frac{r^8}{4(1-r^8)}-\frac{2r^6}{1-r^6}
                         +\frac{4r^4}{1-r^4}\right].
\]

## 2. A geometric inversion for equal weights

For \(a_i=1/\sqrt d\), reflection and permutation invariance leave a single reached first eigenline. Put \(p=P_2=1/d\). In \(f^2-1\) the squared norm at energy four is \(p/2\) from double cosines, and at energy two it is \(2(1-p)\) from distinct coordinate pairs. Substitution into [Theorem 5, (9)](dimensions.md) gives, for \(r\le1/2\) and \(\alpha=\log2/|\log r|\),
\[
 \lim_{\epsilon\downarrow0}\frac{2|\log r|}{\epsilon^4}
       (D-D_{\rm law})
       =\sum_{k\ge1}\left[r^k+\alpha p(2r^k-r^{3k}/2)\right]^2.     \tag{55}
\]
The right side increases strictly in \(p\ge0\). Thus the quartic dimension gap between the real forecast set and its stationary law alone recovers \(d\) in the equal-weight family. For unequal weights spectral isolation can fail, while (54) retains its stated scope.
