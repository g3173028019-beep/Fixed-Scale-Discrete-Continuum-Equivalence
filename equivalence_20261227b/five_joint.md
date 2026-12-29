# A smooth four-manifold requiring more than the time rank plus one at order five

## 1. Statement

**Theorem J.** For every integer \(r\ge4\) there exists a closed connected smooth Riemannian four-manifold with a real normalized positive-energy eigenfunction \(F\), and a fixed finite list of positive times of rational rank \(r\), such that any common stationary reversible atomic comparison of the scalar records through five insertions at all positive mixed gaps obeys
\[
      \limsup_{R\to\infty}
          \frac{|B_R(x_0)|}{R^{r+1}\log(2+R)}>0
                            \quad\text{at each fixed site }x_0 . \tag{J12}
\]
Assume the measured image \(g\) is bounded, \(P_tg=e^{-t\lambda(F)}g\) for the listed times, and \(\sup\sigma(P_{t'}|_{1^\perp})<1\) at one of them. The graph in (J12) is the union of the supports of the microscopic steps. No commutation on hidden vectors is required. A separated Euclidean realization with bounded jumps must therefore have
\[
                             n\ge r+2.                            \tag{J13}
\]
This applies in particular to any finite complete band containing \(F\), with bounded representatives and the whole corresponding microscopic cutoff. One can require this band to embed the four-manifold. The explicit time list is \(1,2^{1/r},\ldots,2^{(r-1)/r}\). A single example works for all \(r\ge4\) as explained in Section 5. The same obstruction holds for almost every positive time list of each length \(r\ge4\) by Section 6.

The result rules out a universal five-insertion upper bound of \(r+1\), even in smooth dimension four. It distinguishes different smooth four-manifolds with point-separating finite bands: [FM4](five_mixed_active.md) attains \(r+1\) for every finite list. This is not a generic assertion in the space of all metrics. The proof requires two additional lemmas, [JW](five_joint_windows.md) and [JI and the heat filters](five_joint_filters.md).

## 2. The smooth metric and its scalar sector

Use four coordinates of period \(2\pi\) on a torus. With \(l_i\) from JW and \(a_i\in[1,2]\) as in the filters, put
\[
        ds^2=\sum_{i=1}^3 a_i^{-1} dx_i^2+
                  \exp(4l_1(x_1)+4l_2(x_2)+4l_3(x_3))\,dy^2 .   \tag{J14}
\]
On functions independent of \(y\) and even in each \(x_i\), normalized volume is the product of the three weights \(w_{l_i}\,dx_i\) of JW after restriction to the half intervals. Indeed the metric density is a constant times \(\exp(2\sum_i l_i)\). The positive Laplacian acts there by \(\sum_i a_i L_{l_i}\), by the divergence formula. The sector is reducing, either by the coordinate isometries or by the orthonormal product eigenbasis \(\Phi_{\bf n}\). It is closed under multiplication of bounded functions.

Take \(F=\prod_{i=1}^3 f_i\), a normalized eigenfunction with energy \(\sum_i a_i\mu^{(i)}_1>0\). The coefficient of \(F^2\) at \(\Phi_{\bf n}\) is \(\prod_i c_{n_i}^{(i)}\), nonzero by JW. The eigenvalue sums in this sector are simple by the choice of \({\bf a}\). Thus the closure of the span of the positive heat powers of \(F^2\) at a single base time equals this whole sector. This follows by polynomial approximation on the heat multipliers, since the heat has no zero eigenvalue. Degeneracies with energies outside the sector do not affect the assertion.

A sufficiently large finite complete cutoff containing \(F\) can be made point-separating and immersive. For example take the eight sine and cosine coordinates of the torus and approximate them simultaneously in \(C^1\) by their full Laplace expansions through a common finite cutoff. Convergence follows from smoothness, elliptic estimates and Sobolev embedding. A sufficiently close approximation to this fixed embedding is an embedding by compactness and local coordinate injectivity. The full band containing these approximations also embeds the torus. The scalar comparison alone will give the obstruction, so the particular sufficiently large cutoff need not be specified.

## 3. Measured vectors and spatial truncation

Suppose that for some center \(x_0\) the ratio in (J12) tends to zero. Let \(E_D\) be the span of \(h_x=U^*(\mathbf1_x/\sqrt{\pi_x})\) for \(x\in B_D(x_0)\), using the pair isometry from [FM Section 2](five_mixed_lower.md) on the reducing sector just constructed. Explicitly, for any nonempty composition \(\alpha\) of the step list write \(P_\alpha\) for its microscopic product and \(K_\alpha\) for the heat at the sum of its times. Then
\[
   P_t U=U K_t,\qquad U K_\alpha F^2=P_\alpha g^2,\qquad
                U^*(g P_\alpha g^2)=F K_\alpha F^2 .              \tag{J15}
\]
The last equality holds on the sector because both smooth functions belong to it. Four observations give the Gram matrix for the first two identities, removing the outer eigenvalues and reversing one mixed list. Five give the third by testing against the dense propagated pairs. No extra factor or coincident observation is used.

Take \(R=\lceil(\log N)^3\rceil\) along the unbounded common sequence of JW and (I4). Let \(v_1,\ldots,v_\ell\) be those filters. For each composition in (I4) choose one of its representations as a nonempty mixed gap. Define
\[
       b_j=\sum_{E,\nu} d_{j,E,\nu}\,gP_{t_{E,\nu}}g^2,\qquad
       Y_j=U^*b_j=F v_j,\qquad
       Y_{j,D}=U^*\mathbf1_{B_D(x_0)} b_j\in E_D ,
\]
where \(P_{t_{E,\nu}}\) means the chosen composition. The Markov contractions on \(L^\infty\) give \(\|b_j\|_\infty\le e^{C_2R}\|g\|_\infty^3\), with \(C_2\) from (I4). By the assumed upper gap, the lazified step on the complement of constants has norm \(\delta<1\). Its \(D\)-th power on the normalized point density approximates the constant with squared error at most \(\delta^{2D}/\pi_{x_0}\) and is supported in \(B_D(x_0)\). Taking a fixed sufficiently large \(A>0\), dependent on the comparison, gives at \(D=\lceil A R\rceil\)
\[
                      \|Y_j-Y_{j,D}\|\le C e^{-c R}.            \tag{J16}
\]
This cost absorbs the exponentially growing filter coefficients. In fact \(L^{6+\epsilon}\) for \(g\) also suffices, replacing the sup norm by \(L^{2+\epsilon/3}\) and using Hölder.

At every output window \(h=1,\ldots,m_N\) let \(Y^{(h)}\) be the matrix with columns \(\Pi_{\mathcal W_{h,N}}Y_j\). The components of \(v_j\) outside \(\mathcal V_R\) in (I4) with first index zero are killed exactly by this projection after multiplication by \(F\). The remaining omitted parts contribute at most \(O(\sqrt{\ell}\,e^{-cR^2})\) in operator norm. On \(\mathcal V_R\) the inputs are orthonormal, so (J11) gives
\[
    \sigma_{\min}(Y^{(h)})\ge \tfrac12 e^{-2(\log N)^2},\qquad
    \|Y^{(h)}\|\le 2 e^{2\sqrt{\log N}}\sigma_{\min}(Y^{(h)}).
                                                                  \tag{J17}
\]
The constants hold uniformly in the window index. All output levels of \(\mathcal W_{h,N}\) lie in disjoint real energy intervals as \(h\) varies, in the sense of one common enclosing interval per window. Indeed their centers are \(a_1 M_h^2\), their radii are \(O(N^{5/4}+R^4)\), and consecutive centers differ by at least \(cN^{3/2}\), by (J1) and \(\mu_k=k^2+O(1)\). No assertion that each window fills its whole enclosing interval is needed.

## 4. The row calculation with a growing number of probes

For clarity we detail the extension of [FM Sections 5–6](five_mixed_lower.md) to this growing list. Set \(X=(K_1,K_\theta,\ldots,K_{\theta^{r-1}})\) on the sector, with \(\theta=2^{1/r}\). The monomials of degree at most \(D\) correspond to \(\binom{D+r}{r}\) distinct times. By (J15) every such monomial sends each row in the radius-\(D\) ball into \(E_{2D}\). Choose a maximal set \(v'_1,\ldots,v'_b\) of rows of this ball for which all their degree-through-\(D\) translates are jointly independent. Then
\[
        b\binom{D+r}{r}\le |B_{2D}(x_0)|
                              =o(D^{r+1}\log D),\qquad
                    b=o(R\log R)<\ell                            \tag{J18}
\]
for sufficiently large \(R\), because \(D=\lceil AR\rceil\) and \(\ell\ge cR\log R\). The small-o condition makes this work for arbitrary fixed \(A\).

As in (M7), every other row is related to these rows by polynomials of degree at most \(D\) in \(X\), with a nonzero denominator polynomial. Multiplying denominators over the ball gives
\[
          d(X) Y_{j,D}=\sum_{a=1}^b H_{ja}(X)v'_a .
\]
Here \(d\) is a nonzero polynomial and all degrees are at most \(D|B_D|=O(R^{r+2}\log R)\). A nonzero vector of signed minors of size at most \(b\) gives a polynomial \(c\in\mathbb R[X]^\ell\) with \(c^{\mathsf T}H=0\), of degrees \(O(R^{r+3}(\log R)^2)\) by (J18). Use a constant coordinate vector if \(H=0\).

Evaluating \(X\) at the scalar multipliers of energy \(\lambda\) gives a unit vector \(u(\lambda)=c[\lambda]/\|c[\lambda]\|\) except where \(c[\lambda]=0\) or \(d[\lambda]=0\). The number of exceptions and the total variation summed over the complementary intervals are polynomial in \(R\). Indeed the number of variables is the fixed \(r\), all degrees and the vector length are polynomial in \(R\), and rational independence makes the polynomial substitution injective. Nonzero exponential polynomials with \(k\) terms have at most \(k-1\) distinct real zeros by Rolle's theorem. The derivative of each normalized coordinate has numerator of degree at most three times the degree of \(c\) in the same exponentials, so each coordinate is monotone on polynomially many intervals, or constant there if that numerator vanishes identically. Summing coordinate variations incurs a factor at most \(\ell\). Away from the exceptions
\[
                         \sum_j u_j(\lambda)
                                       \Pi_\lambda Y_{j,D}=0 .    \tag{J19}
\]
Everything here is over the reals, and the conclusion applies at each individual energy, independent of how well the minors are conditioned.

For \(\varepsilon_N=e^{-4\sqrt{\log N}}\), at least one of the disjoint enclosing intervals of Section 3 has no exceptional point and has oscillation of \(u\) at most \(\varepsilon_N\). Indeed the number lost is at most a polynomial in \(R\) times \(1+\varepsilon_N^{-1}\), which is \(o(N^{1/16})\). Fix such a window \(h\) and a constant unit vector \(u_0\) equal to the direction at some point in that interval. Write \(Y_D^{(h)}\) for the corresponding projected truncated columns. Subtract (J19) at each energy in \(\mathcal W_{h,N}\), using the orthogonal energy decomposition in the simple sector. Then
\[
 \|Y_D^{(h)}u_0\|\le \varepsilon_N\|Y_D^{(h)}\|_{\rm HS}.
\]
By (J16) this gives
\[
   \sigma_{\min}(Y^{(h)})\le
        \varepsilon_N\sqrt\ell\,\|Y^{(h)}\|
                     +O(\sqrt\ell\,e^{-cR}).
\]
The first term is \(o(\sigma_{\min}(Y^{(h)}))\) by (J17), since \(\ell=O(R\log R)\) and \(R=\lceil(\log N)^3\rceil\). The second is also negligible by (J17). This contradiction proves (J12). Uniform Euclidean packing bounds give (J13). \(\square\)

## 5. Simultaneous examples and scope

To use one example for all \(r\ge4\), in (I2) choose fixed \(2/3<\beta_-<\beta_+<3/4\). The separated-energy extraction in the heat filters uses a constant independent of the clock list. For each fixed \(r\), the determinant and low-scale suppression bounds may need a larger fixed scale ratio \(L\). We may instead retain one base geometric progression \(E=L_0^j\), say \(L_0=128\). Select a positive-measure set of \({\bf a}\)'s with good scales of positive proportion on infinitely many of the common \(R\)'s in that progression, as in Section 2 of the filters, excluding all energy coincidences. Fix any such \({\bf a}\). For the desired \(L\) thin the good progression by taking its most populated residue class modulo an integer \(s\) with \(L_0^s\ge L\). This retains \(\gtrsim_s \log R\) scales and guarantees the required ratios. The class can vary with \(R\), since only the ratios and number are used in (I3)–(I4). This proves the simultaneous assertion.

The proof also works for any fixed rank-\(r\) list supplying \(R\) nonnegative mixed sums in \([R/E,2R/E]\) separated by \(c/E\) at the indicated scales. It proves no such property for every irrational list. In particular the interval (I2) does not apply to \(r=2,3\) in this four-dimensional construction. The argument supplies a lower bound, not an exact dimension above the threshold. A finite upper bound is guaranteed by [FMU](five_mixed_upper.md), at most \(2r+2\) for this full four-dimensional band. Spacing is fixed throughout. All large-frequency perturbations in JW are used only to obtain a single smooth metric.

## 6. Almost every choice of geometric scales and clocks

The requirements on \({\bf a}\) hold for Lebesgue almost every point of \([1,2]^3\), for the fixed weights and the sequence of JW. Indeed in [the energy counting proof](five_joint_filters.md), retaining the explicit separation constant \(\delta>0\) bounds the probability that fewer than half the base scales are good by \(C\delta\). The corresponding limsup event of good lists has measure at least \(1-C\delta\). Taking the union over \(\delta=2^{-j}\) gives full measure for the existence of **some fixed** positive separation constant. Its dependence on \({\bf a}\) affects only the fixed scale thinning and filter costs.

For every such metric the lower bound (J12) also holds for almost every positive list of length \(r\), for each integer \(r\ge4\). Here is an elementary verification independent of the metric.

Write \(d'=r-1\), fix \(\beta_+<1-1/r\) as in Section 5, and choose \(0<\epsilon<d'\) so that \((1-\beta_+)(d'+1-\epsilon)>1\). For almost every \(\alpha\in\mathbb R^{d'}\), all sufficiently large dyadic integers \(M\) have the following covering property. The \(M^{d'}\) points \(\{{\bf n}\cdot\alpha\}\) on the unit circle, \(0\le n_i<M\), are within \(\delta_M=M^{-d'+\epsilon}\) of every point.

To prove it use a nonnegative smooth bump supported in \((-1,1)\), scaled to width \(\delta_M\) and periodized. Its mean is \(c_0\delta_M>0\). Its Fourier coefficients are bounded by \(C\delta_M(1+|k|\delta_M)^{-2}\) by two integrations by parts. On averaging each nonconstant character over the stated grid the absolute result is at most
\[
                     \prod_{i=1}^{d'}
                       \min(1,(2M\|k\alpha_i\|_{\mathbb R/\mathbb Z})^{-1})
\]
by the geometric sum. Integration over the \(\alpha\)-cube gives \(O((\log M/M)^{d'})\) uniformly in \(k\ne0\), since multiplication by a nonzero integer preserves normalized circle measure. Summing with the absolute Fourier coefficients gives the same bound in expectation for the supremum of the absolute deviation from the mean over all translates of the bump. The probability of a deviation at least \(c_0\delta_M/2\) is \(O((\log M)^{d'}M^{-\epsilon})\). This is summable on the dyadic sequence. Borel–Cantelli proves the covering assertion, extended by periodicity.

For a list \(\tau_1,\ldots,\tau_r\) apply this to \(\alpha_i=\tau_{i+1}/\tau_1\), permissible almost everywhere by a change of variables. We can assume rational independence, since rational relations form countably many null hyperplanes. Given \(T=R/E\) choose a dyadic \(M\asymp T\) small enough that \(\sum_{i=2}^r (M-1)\tau_i\le T/2\). For every target \(t\in[5T/4,7T/4]\), apply the covering assertion to \(\{t/\tau_1\}\) and then add a suitable nonnegative integer multiple of \(\tau_1\). The resulting allowed sum is within \(\tau_1\delta_M\) of the target, where
\[
          \frac{\tau_1\delta_M}{T/R}\ \le\
                         C R T^{-(d'+1-\epsilon)}=o(1).
\]
The estimate is uniform since \(T\ge R^{1-\beta_+}\). Taking \(R\) evenly spaced targets supplies the required \(R\) allowed sums in \([T,2T]\) separated by \(cT/R\). This proves the assertion for almost every list.

## 7. Uniform version along selected radii

The proof of Section 4 actually gives \(|B_{2D}(x_0)|\ge\ell\binom{D+r}{r}\) for all sufficiently large selected \(N\). Otherwise use the failure of this inequality along an infinite subsequence instead of the small-o hypothesis. It supplies both \(b<\ell\) and the polynomial bound on \(|B_D|\) used after (J18). For bounded probes and a common positive lower bound on the upper spectral gap, one can choose \(A\) in \(D=\lceil AR\rceil\) uniformly over all comparisons and centers. Their individual probe norms and inverse masses at \(x_0\) affect only how far along the sequence one must go. Thus for a fixed complete band and list the positive lower bound on the limsup in (J12) can be taken independent of the model and center. See also [the independent review](review_joint_lower.md).

## 8. Finite diagnostics

The [diagnostic script](five_joint_checks.py) verifies 197 first derivatives of low square coefficients at the flat weight in rational arithmetic after removing the common normalization factor. Three \(30\times30\) triangular minors of the high-window derivative are checked at carrier frequencies \(89,1024,10^6\). The derived diagonal, divided by \(2\sqrt2\), at input \(n\) and output \(k+n+1\) is \(-n(k+n+1)/((k+2)(k+2n)(k+2n+2))\). For the filters the script verifies 36 exact moment cancellations and uses 180-digit arithmetic on three synthetic scales with 18 retained directions. The diagonal-block minimum singular value was \(1.23\cdot10^{-16}\) and the largest off-block norm \(1.72\cdot10^{-52}\). These checks concern finite identities and conditioning only. They do not supply the density or limsup arguments for the fixed smooth example.
