# Audit of the weighted inverse and a quantitative spectral estimate

I checked [Theorem U](inverse3.md), including the logarithm comparison, product rigidity, quotient measure, the two commutator arguments and the reductions from arc and finite-order data. I found no substantive gap in U. The proof of Lemma U4 does not require operator monotonicity of the exponential or a bounded inverse heat step. The open-arc and finite-order applications below use the stated [GL](arc.md), [I1](inverse.md) and [J2–J7](inverse2.md) results on their respective hypotheses.

One strengthening follows directly from the spectral estimates. In the setting of Lemma U2,
\[
 \sqrt H-\sqrt L \quad\text{extends boundedly on } L^2,\qquad
                  \|(H-L)v\|\le C\|(1+L)^{1/2}v\|                \tag{V1}
\]
for \(v\) in the common operator domain. In particular (U6) has error \(O_{h,v}(1/n)\) on the form domain. The constants may depend on the fixed experiment. No quantitative stability of the entire inverse is asserted.

## 1. The logarithm and the principal metric

Retain \(B=M e^{-L}M\), \(H=-\log B\), with \(M\) a strictly positive smooth multiplier on a closed manifold, \(\|B\|\le1\), and \(L\) the nonnegative Laplacian including any fixed positive scaling. Put \(P_j=\mathbf1_{[j,j+1)}(\sqrt L)\), \(Q_k=\mathbf1_{[k,k+1)}(\sqrt H)\), \(j,k\ge0\). Use \(P(I),Q(I)\) for projections of \(L,H\) themselves. Injectivity of \(B\) gives a densely defined nonnegative \(H\), with finite-rank bounded spectral bands by compactness.

For any integer \(m\ge1\), smooth multiplier \(F\), and \(b>a\ge0\), the proof of equation (U4) gives
\[
 \|P([b,\infty)) F P([0,a])\|
                 \le C_m(1+a)^{m/2}(b-a)^{-m}.                  \tag{V2}
\]
Indeed the iterated commutator \(\operatorname{ad}_L^m F\) has differential order at most \(m\), hence the numerator by elliptic estimates. Across the indicated gap, each inverse commutator acting on a block \(Y\) is integration of \(e^{-sL_{\rm hi}}Y e^{sL_{\rm lo}}\) from zero to infinity. The norm integral is bounded by \(\|Y\|/(b-a)\). The input space is finite dimensional and smooth, so differentiation on individual spectral inputs justifies each inversion.

Compression of \(B\) and of \(e^{-L}=M^{-1}BM^{-1}\) gives
\[
 \|Q([b,\infty)) M P([0,a])\|,\quad
 \|P([b,\infty)) M^{-1}Q([0,a])\|\ \le e^{-(b-a)/2}.
\]
For instance \(Q([b,\infty))B Q([b,\infty))\le e^{-b}I\), while its lower bound retaining the \(L\)-modes through \(a\) is \(e^{-a}\) times the product of the first block with its adjoint.

For \(k\ge j+2\) take \(a=(j+1)^2,\ b=k^2,\ c=(a+b)/2\). In \(Q_k M M^{-1}P_j\) insert the \(L\)-cutoff at \(c\) between the multipliers. The low intermediate piece uses the exponential estimate and the high piece uses (V2) for \(M^{-1}\). In \(P_k M M^{-1}Q_j\) the low intermediate piece uses (V2) for \(M\), the high piece the reverse exponential estimate. Since \(b-a=(k-j-1)(k+j+1)\), both estimates give, also by taking adjoints for the reverse ordering,
\[
                     \|Q_kP_j\|\le C_m(1+|k-j|)^{-m}             \tag{V3}
\]
for every \(m\). Equal and neighboring bins use the trivial bound. By the block Schur test this gives equality with equivalent norms of all positive power domains. In detail, multiplication of the block norms by \((1+k)^d(1+j)^{-d}\) costs at most \((1+|k-j|)^d\). The row and column sums remain bounded when \(m>d+1\). Reverse the roles for the other inclusion.

On finite spectral inputs, subtracting a common scalar on the two sides of \(Q_kP_j\) gives
\[
\begin{aligned}
 \|Q_k(\sqrt H-\sqrt L)P_j\|&\le (|k-j|+2)\|Q_kP_j\|,\\
 \|Q_k(H-L)P_j\|&\le C(1+j+k)(1+|k-j|)\|Q_kP_j\|.
\end{aligned}
\]
For the second bound first divide on the input by \(\sqrt{1+L}\), costing a factor \(O((1+j)^{-1})\). Both resulting bounds have summable rows and columns by (V3). Spectral approximation in the common domains proves (V1), and in particular the form estimates (U3) by squaring and Young's inequality.

Taking \(w_n=e^{inh}uv\) as in (U6), \(\|w_n\|=O(1)\) and \(\|\sqrt Lw_n\|=O(1+n)\). Equation (V1) bounds the difference of the quadratic forms of \(H\) and \(L\) on \(w_n\) by \(O_{h,v}(1+n)\). The Dirichlet form of \(L=tL_g\) has leading term \(n^2t\int |uv|^2\Gamma_g(h,h)\,d\mu\) and remainder of the same order \(O_{h,v}(1+n)\). Multiplication by \(N\) and division by \(n^2\) give (U6) for \(g_*=g/(Nt)\) with the asserted rate. This test uses neither a change of step nor a change of microscopic spacing.

## 2. The weighted-power lemma

I checked the following claims in Lemma U4 separately from the logarithm comparison. The \(P,Q\) in this section belong to the two Schrödinger operators \(L_0,L_1\), whose difference is the bounded smooth potential \(V\).

**Fractional comparison.** For \(0<\tau<1\) and \(K\ge0\) bounded, the compression inequality in (U8) gives the explicit two-sided bound
\[
 \|M\|^{2\tau-2}M K^\tau M
      \le (M K M)^\tau
      \le \|M^{-1}\|^{2-2\tau} M K^\tau M.
\]
For the lower estimate use the isometric column with entries \(M/\|M\|\) and \(\sqrt{I-M^2/\|M\|^2}\), and the inverse variational formula at each positive resolvent shift. Subtracting the inverse inequality times the shift from the identity reverses it, giving the correct direction for \(x/(x+v)\). The scalar fractional integral is finite at both endpoints and yields the asserted bound. Apply the lower estimate to \(M^{-1}\) and \(MKM\) to obtain the upper. The case \(\tau=1\) is immediate. After taking the unique positive operator root in U4, conjugating by \(M_1^{-1}\) gives (U9) with \(s=1/n_1\).

**The multiplier ratio.** Write \(h=M_0/M_1\) for the ratio function. For \(b>a\), compression gives
\(\|Q_{\ge b} M_h P_{\le a}\|\le C e^{-s(b-a)/2}\).
For \(c=(a+b)/2\), the cross-generator Sylvester identity has right side \(P_{\ge b}(L_0-L_1)Q_{\le c}\) and hence
\(\|P_{\ge b}Q_{\le c}\|\le \|V\|/(b-c)\). Inserting the \(Q\)-split at \(c\), using the trivial bound at small gaps, proves (U10). No comparison of spectral bases within a common cluster is necessary.

The rectangular decomposition for (U11) is valid. For a pair of unit bins with indices differing by at least two, take the coarsest dyadic level at which the containing bins have index difference at least two. Their parent indices are adjacent, so the original difference at that level is two or three. Every pair of unit bins in the resulting rectangle has this same assignment. Thus there is no additional triangular cutoff within a selected block. At width \(D\) the gap is at least \(D\), giving multiplier block norm \(O(D^{-1})\). Subtracting one common scalar from the two spectral windows costs at most \(4D\) on either side. Each row and each column at that level has at most four partners, so the commutator costs \(O(1)\) per level. The remaining unit blocks have bounded norm and at most three partners. This yields \(O(\log(2+R))\) after enlargement to a dyadic cutoff.

With the inner product linear in its second entry, integration by parts gives
\[
 \langle\chi e^{ijh},[L_0,M_h]\chi e^{ijh}\rangle
                       =-2ij\int\chi^2|\nabla h|^2\,d\mu .
\]
The sign follows from \([-\Delta,M_h]v=(-\Delta h)v-2\Gamma(h,v)\). For \(R=j^4\) the rejected vector has norm \(O(j^{-2})\), while the full and retained vectors have \(H^1\) norm \(O(j)\) by the energy bound and boundedness of the potential. Skew symmetry moves the first-order commutator off the discarded vector in either error term, giving an error \(O(j^{-1})\). The weaker \(O(1)\) in the original argument suffices. The contradiction with (U11) when the integral is positive proves constancy.

**The potential.** Once \(h\) is constant, the symmetric exponential comparison gives \(\|Q_kP_j\|\le C e^{-s|k-j|/2}\) for unit **energy** bins, absorbing the endpoint offset into \(C\). On each block use
\[
 Q_k V P_j=(L_1-k)Q_kP_j-Q_kP_j(L_0-k).
\]
Its norm is at most \(C(1+|k-j|)e^{-s|k-j|/2}\). The same operation again gives a squared polynomial times the exponential for \(Q_k(L_1 V - V L_0)P_j\). The row and column sums are finite, proving boundedness first on finite \(L_0\)-spectral sums. These sums approximate a smooth input in \(H^1\), and the expression \([L_0,V]+V^2\) is continuous from \(H^1\) to \(L^2\). Thus the bounded extension agrees with that expression on every smooth test vector. The oscillatory test above with phase \(V\) proves \(V\) constant. Equality of bottom eigenvalues forces \(V=0\).

**Different powers.** With \(M_1=cM_0\) and \(K=e^{-L_0/n_0}\), each polar factor in the last step of U4 is unitary. The two original operators and their adjoints have trivial kernels. Right multiplication by the bounded \(K^{(1-\tau)/2}\) and cancellation of the injective \(B^{\tau/2}\) give exactly
\[
       K^{1-\tau}=c^2 U_0^* B^{1-\tau} U_0 .
\]
The normalizations \(\|K\|=\|B\|=1\) hold by the bottom eigenvalue and the norm-one hypothesis. Thus \(c=1\) if \(0<\tau<1\), and positive functional calculus gives \(K=U_0^*BU_0=K^{1/2}M_0^2K^{1/2}\). Density of the range of \(K^{1/2}\) forces \(M_0=I\). When \(\tau=1\) the original equality gives \(c=1\) directly without forcing \(M_0=I\). This part of the operator lemma also works for positive real \(n_0,n_1\) defined by spectral powers. Only positive integer strides are used in the observation theorem.

## 3. Reached spaces, submersion and the hidden density

The [positive-gap Gram construction](inverse.md) applies to the driven step because it is injective and self-adjoint. Its reached subspace reduces both that step and the sensor multiplier. The spectral form domain is dense in each reducing summand by spectral truncation. For any smooth reached multiplier, the oscillatory form has zero polarized cross terms between these summands. Passing to (U6) yields reduction of multiplication by the gradient square, and real polarization gives the pairs. This reasoning works on the reached spaces of both realizations without invoking observable products at zero time gap.

For \(p=F(f)=\beta+\delta f/(1+\eta f)\), \(F'=\delta/(1+\eta f)^2>0\). Iterating \(\nabla p\) gives the leading triangular factor \(F'^{\,j+1}\) in the \(j\)-th gradient observable for \(j\ge1\). Thus the separating property really is preserved. Stone–Weierstrass on the separating side and full support of both driven measures justify the continuous quotient and pullback from the joint gradient list. Equality of all log-generator power domains with the ordinary smooth-vector domains gives smoothness via cutoff coordinates. Applying (U6) to every smooth pullback then gives the isometric cotangent embedding.

At this point the comparison has only identified the driven measures. The extra condition \(a'\in W_Y\) enters exactly where the ordinary heat step must be recovered on the competitor. Smooth-vector intertwining makes \(a'=a_0\circ\pi\) pointwise and smooth. Multiplication by its inverse square root preserves the reached space. Conjugating the positive \(N'\)-th root of \(T'\) by that multiplier on both sides, up to the known scalar of the theoretical realization, shows that \(W_Y\) reduces \((J')^{-1}e^{-t'L_{g'}}J'\). Its simple top eigenvector \(1/u'\) pairs positively with \(1\in W_Y\), hence belongs to that space by spectral projection. Smooth-vector intertwining again gives \(u'=u_0\circ\pi\). The density is therefore \(\omega=(u/u_0)^2\).

With \(r_0=\sqrt\omega\) and \(L_*=-\Delta_{g_*}\), the sign check is
\[
 L_\omega h=L_*h-2r_0^{-1}\Gamma_{g_*}(r_0,h),\qquad
 r_0 L_\omega h=L_*(r_0 h)-(L_*r_0)h.
\]
This yields precisely \(V=-(L_*r_0)/r_0\) in (U7), with ground vector \(r_0\). The two generators have bottom zero, and their closed-manifold smooth cores identify the self-adjoint restrictions. By U4, \(V=0\) makes \(r_0\) harmonic, hence constant by connectedness and equal to one by normalization. The two multipliers then agree after restoring their normalization constants from the equal volume integrals. The invisible product-weight example is a valid reason for retaining the reached-space assumption. Constant weight leaves only the combined time \(Nt\) in the heat step. A nonconstant weight fixes the stride, with the common rescaling of metric and time still present.

## 4. Arc data, sparse probabilities and jets

The driven step has a strictly positive smooth kernel relative to its driven measure. Compactness and strict positivity give the mixing and bounded-ratio filtering estimates required by [GL](arc.md). The nonconstant continuous probe on a connected manifold has infinite-dimensional polynomial span, which the reached space contains. A finite-memory law would have finite rank across the central blank. Also \(\langle p-\nu p,T(p-\nu p)\rangle>0\) by positive injectivity. These facts check the dynamical hypotheses.

One must justify the switching estimate without requiring the positive square root of an arbitrary driven step to preserve nonnegative functions. The factorization \(X_i=T^{1/2}M_{\sqrt{p_i}}\) does so. The simple positive top vector of \(X_i^*X_i\) maps via \(X_i\) to a top vector of \(X_iX_i^*\) pairing positively with \(1\). If the top lines agreed, their common line would be a \(T\)-eigenline with nonzero constant pairing and hence constant. Then \(T^{1/2}p_i\) would be constant, impossible by injectivity. This proves both the strict switching bound and the lower bound on constant words needed in GL.

The reduction in U7 to [J3](inverse2.md) uses only the locally finite nonnegative energies \(-\log\lambda\), trace summability, a simple constant, and positive probe mean. These hold for the driven steps by weighted heat smoothing and the stated strict probabilities. The full depth-two span follows under the explicit generic tilt hypotheses of J7, persists under all integer strides by approximation of a spectral root without constant term, and is unaffected by nonconstant affine changes of the probe. Five observations suffice when both spans are full. Six eliminate the orthogonal defect for a general allowed competitor by positive injectivity of its driven step. No claim of a uniform finite cutoff in the integer \(m\) follows.

For the periodic-dimension version, the input jet includes its order-zero term with the stated symbolic marking. The two limiting fixed-point dimensions are positive. The sum \(e^{-\ell d_+}+e^{-\ell d_-}\) decreases strictly from two to zero, so it has a unique positive solution at level one. This recovers the baseline probabilities and the slow rate, with the larger baseline orienting the signs. The subsequent comparison uses the same readout parameter for the two jets. Recovering a physical unit for that parameter from uncalibrated Taylor coefficients would be a different problem.
