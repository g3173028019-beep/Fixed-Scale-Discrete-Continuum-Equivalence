# Independent audit of escape at five insertions and an exact finite interpolation theorem

**Verdict.** The all-step [escape construction F5d](five_lower_escape.md) and [moment exclusion F5c](five_lower.md) are consistent. F5d defeats finite positive-tolerance tests for a fixed sufficiently large microscopic jump bound at the complete cutoff through the first simple level. There is a stronger conclusion for the generic sources of F5. Every finite list can be matched **exactly**, including the entire fourth and fifth tensors on any given finite schedule. One common line geometry and common spectral and probability margins suffice. A single line model cannot match all schedules for those sources.

## 1. Exact interpolation on every finite list

**Theorem F5e.** Take the assumptions of F5d and require also that \(f^2\) have infinite spectral support. Write \(b=e^{-\tau\lambda}\) and \(K=e^{-\tau\Delta}\). For every integer \(M\ge1\) and every real symmetric \(M\times M\) array \(T\), there is a reversible positive semidefinite stochastic transition \(P\) on the whole lattice \(a\mathbb Z\) with a bounded real unit eigenprobe \(Pg=bg\), such that
\[
\begin{split}
 \mathbb E g=0,\qquad \mathbb E g^3 &= \int f^3,\\
 \langle g^2,P^i g^2\rangle &= \langle f^2,K^i f^2\rangle
                                                    &&(1\le i\le M),\\
 \langle P^i g^2,gP^j g^2\rangle &= T_{ij}          &&(1\le i,j\le M).
\end{split}                                                       \tag{FE1}
\]
The complete spectral subspace at \([b,1]\) is exactly \(\langle1,g\rangle\). The complementary spectral top is uniformly below \(b\). The jump bound, the positive lower bound on nonzero transition probabilities, the presence of all nearest-neighbor bonds and a bound for each fixed absolute moment of order \(q<5\) are uniform over \(M,T\).

In particular, choose \(T_{ij}=\langle K^i f^2,f K^j f^2\rangle\). In any finite list with at most five insertions, remove unit factors and combine their adjacent delays. Choose \(M\) at least the maximum of the remaining inner delays. The two outer propagations on a nonconstant tuple with at least three insertions contribute the known powers of \(b\), and (FE1) gives every required equality. The result covers arbitrary inputs in the scalar band by multilinearity. Infinite spectral support holds in particular for a cyclic square on a closed positive-dimensional manifold.

**Proof.** Use [F5d, Sections 2–6](five_lower_escape.md) including the endpoint growth \(r=\rho^{-1/5}\). Keep the reference truncation and all parameters through \(u_*\) fixed before choosing \(M,T\). Let \(Q\) denote the half-step operator, \(P=Q^2\), \(\sigma=\|G\|_2\), \(g=G/\sigma\). We make two small changes in the core of [CF](../dimensions_20261227/curvature_four.md) and then choose the signs and magnitudes of the existing fifth-order corrections. Use \(j\) for the original reference coordinate and \(k=-j-N\) for the escape coordinate. The junction is \(k=0\), or \(j=-N\). Write \(\pi_j\) for the reference cell weights and \(w_k/W\) for the new ones.

### Tuning the cubic

At the single core cell \(j=-1\), where the conditional law is untilted, put
\[
       T_0=V_1^2-1,\qquad Y_t=A_1\cos t+T_0\sin t .
\]
Use \(Y_t\) in place of \(A_1\) in both the eigenprobe and its channel at that cell. By the conditional law in [CF, Section 4](../dimensions_20261227/curvature_four.md), \(T_0\) is centered, has unit norm and is orthogonal to every low linear label, to the constant and to the independent high sign. Also
\[
              \mathbb E_{\nu_{-1}} A_1^2 T_0=\zeta>0
\]
with the \(\zeta\) of CF, because \(\mathbb E V_1^4-\mathbb E V_1^2=1\). Thus all channel labels stay orthonormal and the derivative at zero of \(\mathbb E_{\nu_{-1}}Y_t^3\) is \(3\zeta\). The channel matrices, their ranks, the eigen-equation and \(\sigma\) are unchanged. The entries of \(Q\) on affected edges vary continuously, uniformly for \(N\ge4\), since the reference conditional laws are fixed and the only changed quotient term is the product of the two first labels times the channel coefficient.

Write \(m_3=\int f^3\). The unnormalized probe has cubic integral
\[
 \mathbb E G^3=
 \frac{1}{W}\left[
       m_3\sum_{k\le0}w_k+
       \pi_{-1}\big(\mathbb E_{\nu_{-1}}Y_t^3-m_3\big)\right].
\]
All growing segment cubics vanish. Since \(W,\sigma\) and the unnormalized core mass tend to 1 uniformly in \(L\), the equation \(\mathbb E G^3=\sigma^3 m_3\) has a solution \(t\to0\) uniformly in \(L\) as \(N\to\infty\), by the one-variable inverse function theorem. This choice is independent of all later changes.

### Tuning the fourth waits

The scalar high residual in CF is \(h_{11}=(I-\Pi_{\rm low})f^2\), with norm \(H_0>0\). Infinite spectral support implies that no nonzero polynomial in the half heat step annihilates this residual. Every high block is therefore one-dimensional and every bond of the half-step high Jacobi matrix \(J\) is nonzero. Indeed the successive spans of the first powers have strictly increasing dimensions. A vanishing bond would make one finite initial span invariant. Choose signs so its off-diagonals \(d_i=J_{i-1,i}\), \(i\ge1\), are positive. Vary the first \(M\) of them symmetrically and call the resulting matrix \(J'\).

These perturbations have operator norm at most \(2\max_{1\le i\le M}|d_i'-d_i|\), independent of \(M\). Their entrywise contributions to the reference transition quotients are bounded by \(2\max_i|d_i'-d_i|/s\), since the high sign has absolute value one and each relevant symmetric mean entry is at least \(s/2\). Fix a common sufficiently small perturbation allowance. Together with the small cubic rotation, it preserves a fixed positive fraction of the original probability margin and preserves a fixed bound \(\|J'\|<\beta=\sqrt b\). A lower spectral bound of zero on \(J'\) is unnecessary because the final transition is \(Q^2\). The high sector is orthogonal to the unit and eigenprobe. The support remains within the original cell bonds.

In the symmetric counting coordinates of the high sector, the projection of \(G^2\) is exactly \(H_0 e_0/\sqrt W\) after choosing the initial high basis sign appropriately. Indeed [CF, equation (3)](../dimensions_20261227/curvature_four.md) gives its only coefficient in the root cell. The rotation occurs at \(j=-1\), outside the high sector \(j\ge0\). Thus
\[
         \langle G^2,P^i G^2\rangle
           =R_i+\frac{H_0^2}{W}\big((J')^{2i}\big)_{00},
                       \qquad 1\le i\le M .                       \tag{FE2}
\]
Here \(R_i\) is independent of \(J'\) and of the \(\mu_k\) in F5d. The latter independence follows because all projections of \(G^2\) on active segment channels are fixed by (E4), regardless of \(\mu_k\). Their eigenvalues \(u_k,v_k\) can be chosen anywhere in the stipulated interval before solving (FE2).

At \(J'=J\) the left side of (FE2) converges to \(\langle f^2,K^i f^2\rangle\) uniformly in \(L,u_k,v_k\) for each fixed \(i\), by F5d. The additional cubic rotation changes this by \(o(1)\). In fact its contributions are confined to paths meeting \(j=-1\) where only fixed finite neighborhoods occur for a fixed wait and large \(N\), and the amplitudes there are uniformly bounded. Equivalently, the orthonormal channel projection coefficients of the square in that one cell change by \(O(|t|)\) and the channel norms are bounded. Since \(\sigma\to1\), the sought vector of even return moments of \(J'\) in (FE2), with left side set to \(\sigma^4\langle f^2,K^i f^2\rangle\), approaches the original return vector uniformly for fixed \(M\).

The matrix of derivatives of those \(M\) moments in the first \(M\) bonds is lower triangular with nonzero diagonal. A returning walk of length \(2i\) from zero cannot cross a bond beyond \(i\). Its only way to use bond \(i\) is to go straight from zero to \(i\) and back. Consequently
\[
     \big((J')^{2i}\big)_{00}
        =\prod_{l=1}^i(d_l')^2+
          \text{a polynomial in the earlier bonds and fixed diagonals}.
\]
The derivative in \(d_i'\) at the unperturbed matrix is \(2d_i\prod_{l<i}d_l^2>0\). For fixed \(M\) the inverse function theorem supplies exact solutions within the common perturbation allowance once \(N\) is sufficiently large, uniformly in \(L\) and the segment labels. The needed \(N\) may depend very strongly on \(M\). No common conditioning of these triangular systems is required.

### Tuning the fifth matrix with the actual normalization

Fix such an \(N\). For the unnormalized \(G\), denote by \(F^{\rm near}_{ij}\) the contribution of \(k\le2M\) to the fifth entries after both preceding adjustments. For each fixed \(M\) these numbers are bounded uniformly in \(L\) and the permitted parameters. A path of length at most \(2M\) from these cells reaches only \(k\le4M\), where every amplitude is bounded by a constant depending on \(M\) and the fixed construction. Use only correction cells \(4M<k<L\), so their \(\mu_k\) cannot enter \(F^{\rm near}\).

Choose the Vandermonde basis of symmetric pair tensors as in F5d. The coefficients of
\[
                          \sigma^5 T-F^{\rm near}
\]
in this basis have an a priori finite bound for fixed \(M,T\), independent of \(L\), since the basis is fixed before the cells are assigned. At the endpoint exponent, (E5) gives each available interior cell a coefficient per unit \(\mu_k\) of
\[
              \frac{w_1\omega^5}{W\rho}
                    \epsilon^2\gamma_1\gamma_2 .
\]
For fixed \(N\) this has a strictly positive lower bound independent of \(L\). Reserve sufficiently many cells for each pair, choose \(L\) beyond them, set the \(u_k,v_k\) according to the pairs, and solve the two preceding adjustments for that actual \(L\) and those actual labels. Now compute the displayed matrix and split each coefficient equally over its reserved cells. The a priori bound ensures \(|\mu_k|\le1/8\). Set all unreserved \(\mu_k=0\). By (E5) these choices give precisely the needed correction and leave the cubic, (FE2), \(\sigma\) and the near terms unchanged. Dividing by \(\sigma\) proves (FE1).

The changed core labels stay uniformly bounded. The growing segment satisfies \(\rho r^q<1\) for each \(0<q<5\). The geometric mass estimates and \(\sigma\to1\) give the uniform moment bounds. All preceding perturbations respect the same cell count, support, probability floor and strict complementary margin independently of \(M,T\). This proves F5e. \(\square\)

## 2. Independent checks on F5d

I checked the two junctions, the finite segment and its exterior in the half-step representation. In particular
\[
  1-p_e+p_e/r=1-p-p\rho+p/r+p\rho r=h+p/r+p\rho r .
\]
The added diagonal at the entrance cancels the change \(p_0\rho_0(c\omega^2r-\beta)\) in the first-probe equation. At the other end the outgoing exterior amplitude vanishes, so restoring \(c\delta\) on the diagonal is necessary. The last-row Schur ratio for the restored mean compression is \(1-p_e(1-\sqrt\rho)<\eta\) because \(\rho r<\sqrt\rho\). The first row loses an inward term and the interior is exact. All entries are nonnegative there, so the positive-vector bound controls the absolute spectrum, including its negative side. The separate lower spectral estimate for the full channels uses the positive original core, the exterior norm bound, and the two interface bond norms. The root-vanishing Rayleigh estimate gives at most one eigenvalue at or above \(\beta\) per principal channel. The exhibited unit and first probe exhaust those possibilities. Squaring therefore cannot import a hidden mode from near \(-\beta\).

The covariance in (E4) is positive since its smallest eigenvalue is at least \(1-1/8-\sqrt{3/2}/8\). Conditioning on the two signs \(X,H\) gives \(\mathbb E(ZZ^\mathsf T\mid X,H)=I+\mu_k Y S\). This verifies the mixed moment and the zero diagonal terms used in (E5). The mean and both mean–label cross terms vanish in the fifth formula by centering and orthogonality. The upper bound on \(u_*\) comes after the strict positivity margin of the \(Y\) term is fixed, so arbitrarily many distinct small positive Vandermonde multipliers do not shrink the transition probability floor. Deep cells can be added after choosing the common jump bound. The reference truncation and every conditional outcome count stay fixed.

As an independent finite check, I tested \(b=10^{-6},0.01,0.5,0.99,0.9999\) and lengths \(3,4,16,128\) for both exponents \(2/9,1/5\). I used \(h=\sqrt b/2\) and the midpoint in \(-\tfrac12\log\rho\) between the two endpoint crossings. The terminal identity held to \(10^{-14}\), and the extremal absolute eigenvalue of each symmetric restored segment was below \(\eta+10^{-12}\). The same parameters passed the strict complement comparison below. The finite checks concern these scalar blocks only. The full smooth reference and the finite interpolation argument above are analytic.

## 3. Why the sharper moment exclusion and escape coexist

The concavity argument in [F5c](five_lower.md) checks out. Under the reweighted stationary pair law, the numerator in \(\mathbb E F(z)\) is \(2\langle |g|^{2p-1},P|g|\rangle\), by reversibility. Its denominator is \(2\|g\|_{2p}^{2p}\). Thus the sign of \(g\) causes no cancellation in the lower bound by \(b\). The concavity of \(\cosh(c\,\operatorname{arcosh} x)\) for \(0<c<1\) follows from the strict increase of \(s\coth s\), and taking its perspective preserves concavity. The inverse value is exactly \(D_p(b)\). The fourth word at \((1,2,1)\) is at least \(b_j^6\|g_j\|_4^4\) by \(P(g_j^2)\ge b_j^2 g_j^2\). Splitting the Rayleigh quotient into unit, observed and complementary components now gives (12) by Hölder. At \(p=3\) the largest required input moment is four. For \(3<p<9/2\) the required input moment \(4p/3\) is below six. The resulting common \(L^{6+\varepsilon}\) bound passes to the limit by Fatou and gives uniform integrability of all words through five. It is also sufficient for the \(L^{2+\varepsilon/3}\) estimate on \(gP^\nu g^2\) in F5. In this use the scalar data include the unit and all orders through five, in particular the fourth Gram comparisons.

One can locate the escape models strictly on the other side of the moment threshold. Write \(r=\rho^{-1/(2q)}\), so \(q=9/4\) in the first construction and \(q=5/2\) in the endpoint version. Put \(x=-\tfrac12\log\rho\), \(z=1-1/q\) and \(R=h+p/r+p\rho r\). Then
\[
        \eta=h+2p\sqrt\rho,\qquad
        R=h+2p\sqrt\rho\cosh(zx)>\beta .
\]
Let a symmetric variable \(V\) take \(0,1,-1\) with probabilities \(h/\eta,p\sqrt\rho/\eta,p\sqrt\rho/\eta\), and take independent copies \(V_1,V_2\). Then
\[
    \mathbb E\cosh(x(V_1+V_2))=\eta^{-2},\qquad
    \mathbb E\cosh(zx(V_1+V_2))=R^2/\eta^2 .
\]
Apply the same concavity as in F5c to obtain
\[
   \eta^2\cosh\!\big(z\operatorname{arcosh}(\eta^{-2})\big)
                             \ge R^2>b .
\]
Its increasing inverse gives \(\eta^2>D_q(b)>D_3(b)\). The last inequality follows because \(D_p(b)\) strictly decreases in \(p\), directly from the defining ratio in the variable \(pt\).

Indeed the actual complementary spectral top along growing segments has liminf at least \(\eta^2\). In symmetric counting coordinates take a unit constant vector on a long consecutive interior interval far from the two ends, zero elsewhere. Its mean-channel Rayleigh quotient tends to \(h+2p\sqrt\rho=\eta\). The quotient of the square is at least the squared quotient. The vector is orthogonal to \(G\) by conditional centering and its component along the stationary constant tends to zero by the mass bound on the distant interval. Removing that component proves the assertion. The small high-block perturbations in F5e leave the mean channel unchanged.

Thus the complete scalar cutoff by itself allows finite interpolation, even under uniform bounds for every absolute moment strictly below five. F5c imposes a stronger spectral hypothesis. The escape argument does not defeat exclusions for arbitrarily small prescribed jump bounds, for the stronger spectral class, for six observations or for an entire infinite collection on one model. Nor does the calculation identify the optimal threshold in the gap between the two sufficient regimes.
