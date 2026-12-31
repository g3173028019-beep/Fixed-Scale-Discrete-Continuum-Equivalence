# Three future symbols resolve a whole torus band

[The vector forecast theorem](multi-forecast.md) gives a residual set of one-step forecasts with Cantor fibers when \(qr>1\). For binary coordinates on the full first band of a square torus, a short joint prediction recovers all those hidden histories near the threshold. The same horizon works in every dimension.

## A sharp three-symbol theorem

On \(\mathbb T^d\) take the \(2d\) letters \(\sqrt2\cos x_j,\sqrt2\sin x_j\), heat multipliers \(\lambda_k=r^{|k|^2}\), and one symbol \(s\in\prod_{i=1}^{2d}\{-w_i,w_i\}\) at each time, \(w_i>0\). Use the single affine likelihood \(2^{-2d}(1+\epsilon\,s\cdot f)\). Write \(\Pi_\ell(z)\) for the conditional joint law of the next \(\ell\) symbols given past \(z\), using the continuous version obtained by cylinder ratios.

**Theorem.** For fixed \(d,w\) there are \(\delta,\epsilon_0>0\) such that whenever \(|r-1/2|<\delta\) and \(0<\epsilon<\epsilon_0\), the map \(z\mapsto\Pi_3(z)\) is injective. Its image is homeomorphic to the full one-sided \(2^{2d}\)-shift space. Deleting the latest past symbol on that image has entropy \(2d\log 2\).

This horizon is sharp uniformly over the window. For unit weights there is an analytic curve
\[
                      r_0(\epsilon)=\tfrac12+d\epsilon^2+O(\epsilon^4)
\]
on which two distinct pasts have identical \(\Pi_2\). For any fixed \(1/2<r<1/2+\delta\) and sufficiently small strength, a residual set of one-step forecasts has Cantor fibers by [the interior theorem](multi-forecast.md), yet every three-symbol forecast has a singleton fiber. On the four-torus each symbol is one vector of eight signs. The theorem concerns three successive observations of that vector.

## 1. What the future law sees

Write \(1+\epsilon v(z)\) for the predicted density. Each signed coordinate \(s_i/w_i^2\) has conditional expectation \(\epsilon f_i(X)\) given the state. Complex linear combinations therefore yield statistics with conditional expectations \(\epsilon e^{\pm i x_j}\). Given \(\ell\) successive observations, multiply one such statistic per time, selecting signed unit frequencies \(k_1,\dots,k_\ell\). The conditional expectation given \(z\) equals
\[
 \epsilon^\ell
 \left(\prod_{a=2}^{\ell}\lambda_{k_a+\cdots+k_\ell}\right)
 \int e^{i(k_1+\cdots+k_\ell)\cdot x}(1+\epsilon v(z,x))\,dx ,
\]
where \(dx\) is probability volume. This follows by successive heat propagation from the last factor. All prefactors are nonzero. Marginalizing shorter blocks, \(\Pi_3\) therefore determines all modes of \(v\) with \(0<|k|_1\le3\).

Let \(P\) project onto frequencies \(0<|k|^2\le R_d\), where
\[
             R_1=9,\qquad R_2=5,\qquad R_d=3\quad(d\ge3).
\]
In each case these frequencies have \(|k|_1\le3\). The particular cutoffs capture a third-order frequency with the smallest possible squared length among frequencies of \(\ell^1\) length three. This gives a spectral gap below \(P\), even in dimensions where some unobserved fourth-order modes decay more slowly than the third harmonic on a single axis.

## 2. The first differing symbol

For a past \(z\), write \(s_j(z)\) for its symbol at lag \(j\), newest first. At zero strength
\[
                 v^{[0]}(z)=\sum_{j\ge0}r^{j+1}s_j(z)\cdot f .
\]
The analytic expansion \(v=\sum_{\ell\ge0}\epsilon^\ell v^{[\ell]}\) is uniform on the compact past space for \(r\) near \(1/2\), by the fixed-ball contraction in [the filter construction](multi-forecast.md), continued to small complex strength. The coefficient \(v^{[\ell]}\) contains only frequencies of \(\ell^1\) length at most \(\ell+1\), since multiplication by a letter shifts frequency by one and the scalar normalizer starts at second order.

We claim that for states \(H=v(z)-v(z')\) with distinct newest symbols, given any small fixed \(M>0\), uniformly in a sufficiently small fixed neighborhood of \(r=1/2,\epsilon=0\) with positive strength,
\[
                  \|P H\|\ge c\epsilon^2,\qquad
                  \epsilon\|(I-P)H\|\le M\|P H\|.                  \tag{1}
\]
The weight in the second estimate matters for \(d\ge3\), since \(P\) then omits frequency \(2e_j\) of squared length four. For the first estimate split \(P\) into \(P_\ell\) by \(\ell^1\) length \(\ell=1,2,3\). Each \(\epsilon^{1-\ell}P_\ell H\) extends continuously to zero strength. It suffices by compactness to show that the three extended vectors never vanish simultaneously at \(r=1/2,\epsilon=0\).

Suppose the first one vanishes. In every coordinate in which the newest signs differ, equality of affine sums forces the normalized sequence in one past to be \((a,-a,-a,\ldots)\), \(a=\pm1\), and in the other its negative. This follows from equality in the tail bound \(\sum_{j\ge1}2^{-j}=1\). There are two cases.

### Some but not all newest signs differ

Choose a differing coordinate \(i\) and a nondiffering coordinate \(j\) on different axes when \(d\ge2\). Such a pair exists since the graph joining coordinates on distinct axes is connected. For \(d=1\) use the cosine and sine on the same axis. The product \(u=f_i f_j\) is a pure heat eigenfunction at \(\lambda=1/4\) on different axes, or \(\lambda=1/16\) on the same axis. It belongs to \(P_2\). Its projection from a product of two letters comes only from the unordered pair \(i,j\), by orthogonality.

Write \(b_n=s_{n,j}(z)/w_j\), \(b'_n=s_{n,j}(z')/w_j\), so \(b_0=b'_0\). The coefficient along \(u\) in \(v^{[1]}(z)-v^{[1]}(z')\), dividing the inner product by \(\|u\|^2\), is
\[
       \lambda w_i w_j a\, [H_\lambda(b)+H_\lambda(b')],\quad
 H_\lambda(b)=-b_0+\sum_{n\ge1}2^{-n}
                  \left[1-\sum_{p=1}^n(2\lambda)^p\right]b_n .
 \tag{2}
\]
Indeed the first-order source at lag zero is \(a(B_1-b_0)\) after removing the weights, with \(B_k=\sum_{j\ge k}2^{-(j-k+1)}b_j\). At lag \(p\ge1\) it is \(-a(B_{p+1}+b_p)\), weighted by \(\lambda^p\) relative to the first source. Summing gives (2). Because \(0<2\lambda\le1/2\), all tail coefficients are nonnegative and sum to \(1-2\lambda/(1-\lambda)<1\). Both terms \(H_\lambda\) therefore have the strict sign of \(-b_0\), proving separation in the second projection.

### All newest signs differ

Write \(h=s_0(z)\cdot f\). The two pasts now consist of \(h\) followed by constant \(-h\), and the opposite. Denote by \(v_h\) the constant-\(h\) state, by \(F_h\) the update with that letter, and by \(c_h=\langle h,v_h\rangle\). Simultaneous translation by \(\pi\) in all axes reverses \(h\), taking \(v_h\) to \(v_{-h}\). Subtracting the constant fixed point equation from twice the linear heat part gives
\[
          F_{-h}v_h=\frac{(2K-I-\epsilon^2 c_h I)v_h}{1-\epsilon^2 c_h}.
\]
On odd frequencies the difference \(F_h v_{-h}-F_{-h}v_h\) thus has coefficient
\[
        2\frac{1-2\lambda_k+\epsilon^2 c_h}{1-\epsilon^2 c_h}
                        \widehat v_h(k).
\]
Choose \(k=3e_1\) for \(d=1\), \(k=2e_1+e_2\) for \(d=2\), and \(k=e_1+e_2+e_3\) otherwise, with \(e_i\) now unit frequency vectors. Then \(|k|^2=R_d,\ |k|_1=3\), and \(1-2\lambda_k>0\) at \(r=1/2\).

The coefficient of \(\epsilon^2\) in \(\widehat v_h(k)\) is
\[
 \frac r{1-r}\frac{\lambda_k}{1-\lambda_k}
   \sum_{\substack{p+q+s=k\\|p|_1=|q|_1=|s|_1=1}}
          \frac{\lambda_{q+s}}{1-\lambda_{q+s}}
                         \widehat h(p)\widehat h(q)\widehat h(s).
\]
This follows by applying the fixed point recurrence first to the length-two and then the length-three modes. Normalization at second order affects only length one. Every triple is a permutation of the same three positive unit frequencies, so the products coincide and are nonzero. The multipliers are strictly positive. Thus \(P_3\) separates the remaining case and proves the first estimate in (1).

To prove the second estimate, take any sequence with \(r\to1/2,\epsilon\to0^+\), passing to a convergent subsequence of past pairs. Always \((I-P)H=O(\epsilon)\), and \((I-P)H/\epsilon\) extends continuously to zero strength. If either the first or the rescaled second projection is nonzero in the limit, then \(\|PH\|\gtrsim\epsilon\) along the subsequence, so \(\epsilon\|(I-P)H\|/\|PH\|\to0\). Otherwise the limiting pair must be the full reversal just analyzed. The entire first-order difference vanishes there, since the two states differ by simultaneous translation and the first-order modes all have even parity. Thus \(\|(I-P)H\|=o(\epsilon)\), and the first bound in (1) again makes the ratio tend to zero. Compactness proves the uniform claim.

## 3. All prefixes and sharpness

The derivative averaged along the segment for a common update differs from \(K\) on centered states by at most \(C\epsilon\) in norm. On the weighted cone in (1), the new difference \(H'\) therefore satisfies
\[
 \|PH'\|\ge [r^{R_d}-C(\epsilon+M)]\|PH\|,\qquad
 \epsilon\|(I-P)H'\|\le [M r^{R_d+1}+C\epsilon(\epsilon+M)]\|PH\|.
\]
Choose \(M>0\) small compared with the uniform spectral gap \(r^{R_d}-r^{R_d+1}\) divided by \(C\), then take the neighborhood in (1) sufficiently small. Both cone invariance and projected nonvanishing follow. Expanding from the first differing symbol proves injectivity by Section 1. Continuity and compactness give the asserted topological conjugacy.

For sharpness choose unit weights and all signs positive in \(h\). By translating each coordinate, \(h\) is a constant multiple of \(\sum_j\cos x_j\). The constant-\(h\) state respects the separate reflections and all axis permutations, so its projection onto the first band is parallel to \(h\). The two inner states above have equal first-band projections when
\[
                        1-2r+\epsilon^2 c_h=0 .
\]
At strength zero \(c_h=2d\,r/(1-r)\). It is even in strength by sign reversal and translation. The implicit function theorem gives the curve stated in the theorem. On the curve the two states agree on all even modes by translation symmetry, and on the first band by the displayed equation. The two-symbol conditional law tests only constants, first letters, and products \(f_i K f_j=r f_i f_j\), so it agrees as well. Section 2 shows exactly which cubic frequency still distinguishes the histories.

## Cross-review of the one-step theorem

The cone and adjoint estimates, critical determinant expansion, and residual-fiber argument in [multi-forecast.md](multi-forecast.md) are consistent with the hypotheses given there. In particular the extension in the determinant average must be on the **left**, so the input state and tangent graph are fixed during averaging. The rank-one normalization contributes \(-\sum_i w_i^2\epsilon^2\) after averaging, while the \(D_s^*W\) term is centered. In the interior argument the pullback graph uses \(L_u^{-1}M_u\), controlled uniformly by the adjoint cone despite possible anisotropy. The residual-fiber conclusion is topological and does not require a probability assertion. The new reconstruction result concerns the conditional joint law and leaves the one-step conclusions intact.
