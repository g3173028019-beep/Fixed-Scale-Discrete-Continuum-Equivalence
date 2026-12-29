# Independent review of the genuine fifth-order Fourier Jacobian

**Verdict.** I found no blocking error in the [reference Fourier calculation](five_genuine_fourier.md). The selection of the first eigenfunction, the normalized cosine coefficients, the two mixed variations, the polynomial filter error and the determinant scale are consistent with [GE](five_genuine_entropy.md), including \(d=4\). This review verifies the reference calculation and its interface with GE. It is not an independent proof of the line-cover theorem or a claim beyond the stated torus topology and fixed time.

## 1. Symmetry, multiplicity and the admissible perturbations

The horizontal symmetry is simultaneous inversion of the entire horizontal vector \(x\), not reflection of its individual coordinates. It admits the off-diagonal cometric \(G\). At the reference an orthogonal basis in the specified symmetry space consists of the horizontal cosines indexed modulo \(k\sim-k\) times the angular cosines of nonnegative degree, with constants normalized separately. Rational independence of the upper triangular entries of \(G\) together with 1 implies
\[
          \Lambda(k)+j^2=\Lambda(l)+i^2
             \quad\Longrightarrow\quad
           kk^{\mathsf T}=ll^{\mathsf T},\qquad i=j
\]
for nonnegative angular indices. The horizontal equality gives \(l=\pm k\), including \(k=0\). Thus the selected projection is simple inside this symmetry space, although the same energy is multiple on the full torus. The selected indices all have positive second coordinate and contain no opposite pair. The example with \(z^{1},\ldots,z^{m(m+1)/2}\) has the claimed independence by the degree of \(z\), and the fixed rational perturbation can be taken small enough to preserve the strict matrix lower bound. The entries in the first row also separate \((Gk)_1\) for distinct \(k\).

For indices of size at most any fixed power of \(K_0\), each nonzero energy difference becomes an algebraic integer after multiplication by a fixed common denominator. The other embeddings in the fixed number field have polynomial upper bounds. The same reasoning applies to differences of \((Gk)_1\) and to their nonzero individual values. This gives inverse-polynomial lower bounds with constants independent of the number of selected indices. It covers the high frequencies \(q_a=O(K_0^{2m+4})\) as well.

The matrix identity \(M(z)=G\exp(zG^{-1}B)\) gives \(M'(0)=B\), \(M''(0)=BG^{-1}B\). Its determinant is constant. The normalized volume density in the original coordinates is therefore proportional to \((1+\alpha H_0)^{-1/2}\), with no dependence on \(v,\delta\). In particular at \(\alpha=0\) the entire angular-only sector is unchanged and the zero-horizontal-average sector is invariant. The latter has spectrum above 4 for small real perturbations by the horizontal gradient lower bound. No inverse in (F3) is being taken at an angular-only eigenvector.

For a pure angular mode of degree \(j\) the derivative of the positive Laplacian in \(\alpha\) gives \(j^2H_0\) times the mode. The eigenvalue derivative at \(f_0\) vanishes and the normalization variation has zero integral against \(f_0^2\), by the zero horizontal mean of \(H_0\). Thus
\[
                 \dot f=-(L_z-1)^{-1}(H_0 f_0).
\]
For the other contribution one has exactly \((L-4)\cos 2y=4\alpha H_0\cos 2y\). Factoring the zero of \(p_k(e^{-\tau w})\) at \(w=4\) gives the positive sign and factor 4 in (F3). The constant part of \(f_0^2\) is killed for every nearby metric by \(p_k(1)=0\). Both filtered states vanish at \(\alpha=0\) for all small \(\delta,v\), so their product only uses these first derivatives in its \(\alpha^2\) term, with the central multiplier and probability volume still at zero order. The horizontal projection amplitude at the reference is \(-2/\Lambda(k)\). In particular there is no additional factor of two from converting a second derivative to a power-series coefficient.

## 2. Filters and the exponentially small replacement error

The filter uses \(O(K_0^m)=O(N)\) distinct reference energies. The lower bound on the distances of distinct heat multipliers follows from the mean value theorem, with derivative magnitude \(\tau e^{-\tau E}\) bounded below by \(e^{-C K_0^2}\) up to fixed constants on that list. The product defining \(l_k\) thus has coefficient sum at most \(\exp(C K_0^{m+2})\). Differentiating at the node where \(l_k=1\) to build the degree-two inverse Taylor polynomial preserves this exponential order. The cubic power of \(l_k\) gives the vanishing two-jets at all other listed multipliers, while multiplication by the inverse Taylor factor gives value one and vanishing first two derivatives at the selected multiplier. Composition with the exponential preserves the required energy jets. The filter has no constant term, as needed for the high-frequency estimate and for using only positive waits.

For at most one variation in each of \(v,\delta\), the horizontal frequency changes are a shift by \(\pm q_b e_1\), a shift by \(\pm(q_a e_1+h)\), or their sum. The product variation has exactly the same alternatives as the two successive changes. A cancellation of the large parts leaves a bounded sum of original low indices. Otherwise at least one spacing \(K_0^{m+4}\) remains, up to \(O(K_0)\). The initial resolvent terms in (F3) have angular degrees one and two before multiplication by the exterior \(f_0\) in the first term. A single \(v\) variation can raise the degree by one, so every path within either filtered state has angular degree at most three. The middle \(f_0\) is applied after filtering and does not require another matched filter jet.

At these differentiation orders the resolvent expansion on an input Fourier mode uses finitely many paths with polynomially many shifts, each of polynomial differential weight. A path for the filter has at most three resolvent factors, so repeated poles require at most second derivatives of the scalar multiplier. The projector contour produces the same low residues as the matched filter, including at repeated nodes. In the difference only high residues remain. Their scalar factors and first two derivatives are bounded by
\[
        \exp\big(CK_0^{m+2}-cK_0^{2m+8}\big),
\]
since the high horizontal frequencies are at least \(K_0^{m+4}/2\) and the constant coefficient of the filter vanishes. The inverse-polynomial energy separations bound every finite-order denominator. The inverse operators in (F3) on the zero-horizontal-average sector introduce no small gap at 1 or 4. Polynomial numbers of terms and even an additional factor \(\exp(CK_0^{m+2})\) from the other filter are harmless. This verifies the mixed-derivative error scale. The lone \(v\) derivative at \(\delta=0\) is exactly zero by horizontal orthogonality before any replacement. This exact cancellation matters for the determinant extraction.

## 3. Middle multiplication and the horizontal coefficient

For \(v=0\) the selected branches in the even space are horizontal eigenvectors \(u_k(\delta)\). The middle matrix element with \(f_0\) is zero identically in \(\delta\). In the \(v\) derivative the first eigenvector variation is tested against \(f_0u_l\), of eigenvalue \(\lambda_l+1\) and norm one. The differentiated Laplacian on \(u_k\) is \(f_0 B_V(\delta)u_k\). This gives the denominator \(\lambda_k-\lambda_l-1\). The second variation gives the reversed denominator, with sum
\[
      \frac{2}{(\lambda_k-\lambda_l)^2-1}.
\]
It is \(-2\) on the diagonal. Off the diagonal the denominator cannot vanish at the reference by rational independence. The matrix element of \(B_V(0)\) between unshifted selected modes is zero, so the mixed coefficient does not differentiate the scalar amplitudes or this denominator further.

For a direct sign and multiplicity check, the gradient form of a scalar Fourier coefficient \(D\) times a constant symmetric matrix \(C\) on normalized cosines can be written
\[
    \langle g_k,-\partial_x\!\cdot(D C\,\partial_x)g_l\rangle
       =\frac{k^{\mathsf T}Cl}{2}
          \sum_{\sigma,\theta=\pm1}\sigma\theta\,
                       \widehat D(\sigma k-\theta l).
\]
At \(D=2\cos(h\cdot x)\), \(h=k+l\), the result is \(-k^{\mathsf T}Cl\), also for \(k=l\). In the product \(D_0 V_{a,h}\) exactly one of the pairs of large frequencies cancels to give that low cosine. This yields the direct term \(-k^{\mathsf T}BG^{-1}Bl\). The two shifts of \(u_k\) from a background frequency have coefficients \(d_k/(\Lambda(k)-\Lambda(k\pm q_b e_1))\), since \(Be_1=0\). Only the plus shift with \(b=a\) can pair through \(V_{a,h}\). The minus shift would require a negative sum or a difference in the second coordinate, whereas \(h_2\ge2K_0\) and \(|k_2-l_2|<K_0\). The plus-shift gradient contributes \(-k^{\mathsf T}Bl\) and its denominator is \(-q(qG_{11}+2h_k)\). These signs cancel. Including the second eigenvector variation proves (F6) with both rational terms and the doubled term when \(k=l\).

**Independent finite diagnostic.** I evaluated the four-sign convolution above in exact rational arithmetic, including the direct mixed term and both sums over all single-shift intermediate modes. For this check I used
\[
  G=\begin{pmatrix}16&1&2\\1&17&1\\2&1&15\end{pmatrix},
   \quad B=\operatorname{diag}(0,1,-236/271),\quad
   I=\{(j,4,1):0\le j\le2\},\quad q_a=1000a,\ 1\le a\le9.
\]
The six unordered output pairs, five sums and nine frequencies gave 270 comparisons to the proposed piecewise expression, all exact. The resulting \(6\times45\) matrix with the two projection factors and middle denominator had exact rank six, including the shared sum of the middle diagonal and outer off-diagonal pair. The rational test matrix is used only to check the finite convolution and signs. It does not satisfy the global nonresonance hypothesis, which is handled by the number-field argument above.

## 4. Quantitative determinant and the bridge to GE

At fixed sum \(h\) the map \(k\mapsto h-k\) pairs participating indices in disjoint unordered pairs, allowing one fixed point. Thus the pole corresponding to \(k\) belongs to exactly one row. After multiplying by \(q\prod_j(qG_{11}+2h_j)\) over distinct participating indices, the resulting polynomial has degree at most \(N+1\). At \(q=-2h_k/G_{11}\) the surviving factor of the row \(k,l\) is
\[
       (1+{\bf1}_{k=l})(k^{\mathsf T}Bl)d_k
                          \prod_{j\ne k}2(h_j-h_k).
\]
In particular there is no unremoved common pole at zero. The absolute value of this product is at least \(\exp(-CN\log K_0)\). The sampling denominator has absolute value at most \(\exp(CN\log K_0)\) at every chosen positive sample. Interpolation at \(N+2\) distinct samples incurs the same exponential order since all distances are polynomially bounded above and sample spacings exceed one. This proves the stated lower bound for the least row singular value after converting maximum norms to Euclidean norms. The scalar factors of (F5) and the projection amplitudes are bounded below in absolute value by inverse polynomials. The frequency blocks for distinct sums are disjoint before the exponentially small filter error, whose matrix norm is still negligible after multiplying by its polynomial dimensions.

For the \(n\)-row matrix there are \(O(n)\) columns. Cauchy–Binet bounds the loss from selecting one \(n\)-column minor by the square root of their number, at most \(\exp(O(n))\). Its absolute determinant is therefore at least \(\exp(-CnN\log K_0)\). In the chosen vector fields each Jacobian entry starts at \(\alpha^2\), and its coefficient at that order is divisible by \(\delta\). The derivative of the matrix exponential in the \(v\) parameter agrees with the vector field at every \((\alpha,\delta)\) of the reference family, so no frozen-field discrepancy enters this assertion. The coefficient at \(\alpha^{2n}\delta^n\) of the determinant is exactly the selected minor. Squaring gives its square at \(\alpha^{4n}\delta^{2n}\), without contamination from other terms.

The full reference has a double first eigenvalue. Along the split horizontal block of GE the cosine branch has derivative \(-1\) and the sine branch \(+1\), as follows by integrating \(\cos(2y)((f')^2-f^2)\). For positive small splitting the full simple branch agrees with the even branch. The displacement and the vector fields preserve separate horizontal and angular inversion along that split family. One may therefore continue the squared determinant in the even symmetry space back to zero splitting with a fixed isolating margin for the **first** mode. No fixed isolating neighborhoods of the growing high-frequency list are used in that continuation. The vector fields and the reference perturbations have polynomial growth in every fixed \(C^k\) norm, so inverse-polynomial parameter radii cost only \(O(n\log K_0)\) in the Cauchy estimate. The complex continuation is of the bilinear formulas, as specified in GE.

Finally at \(d=4\) one has \(m=3\), \(H=K_0^5\), \(R\asymp K_0^{11/2}\), \(n\asymp K_0^6\), and \(N\asymp K_0^3\). Thus \(H=o(R)\), \(R=o(n)\), and \(N\log K_0=o(R)\). The determinant lower bound survives both the filter cost and the coefficient-extraction cost against the claimed \(\exp(-cRn)\) upper bound. These strict scale separations persist for every \(m>3\). They do not follow from this choice at \(m=2\).
