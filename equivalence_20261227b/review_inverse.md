# Independent review of the analytic inverse and the four-observation examples

**Verdict.** I find no gap in the analytic inverse of [FSI](four_sharp_inverse.md) or the upper and lower coefficient bounds in [FS3](four_sharp_examples.md). Their dimension conclusions use the common mixed observations, bounded representatives and identification of the complete atomic cutoffs in [FTS](five_mixed_four.md). These conventions should be explicit in the theorem statements. One scope correction matters in the last paragraph of FSI. The assertion about a single commensurability class giving a line by [CF](../dimensions_20261227/curvature_four.md) must say **finite** list. An infinite set of rational times in \([1,2]\) has rational rank one, and the uniform jump requirement still forces the full infinite-set obstruction. In particular its minimum is \(s\) in FSI. No assertion of a semigroup law on hidden channels is involved.

The same quotient torus used for FSI with \(s=3\) also proves FS3, including the stronger combination with a simple first eigenvalue. Section 5 gives this reduction and a sparse prescription variant.

## 1. Analyticity in the weighted input and output spaces

The input norm is precisely the \(\mathcal A_2\) norm on the allowed Fourier modes in the notation of FSI. These functions have vanishing derivative at both endpoints of the even Neumann interval, so conjugating by \(\sqrt{\rho_l}\) leaves the boundary condition unchanged. The normalization is analytic on a complex neighborhood of zero by the scalar square-root branch at one. Direct differentiation gives \(V_l=l''+(l')^2\) with the positive signs of FSI. This is an analytic map from \(\mathcal A_2\) into \(\mathcal A_0\).

For complex \(l\) near zero the free resolvents on all the circles of radius \(1/3\) have Hilbert norm at most \(3\). A common small ball therefore suffices for the convergent resolvent series and for rank-one Riesz projections. The projection is symmetric for the bilinear extension of the flat inner product, since each perturbed operator is symmetric for that pairing. Consequently
\[
 \langle P_m e_m,P_m e_m\rangle=d_m,\qquad
 \langle v,\psi_m\rangle=d_m^{-1/2}\langle e_m,P_m v\rangle .
\]
Both identities persist at complex inputs. The analytic maps for \(d_m\) and \(\mu_m-m^2\) really take values in \(\ell^\infty\). For the latter, the numerator contour has the bounded factor \(z-m^2\) and equals \((\mu_m-m^2)d_m\). Uniform convergence of the power series and division by uniformly nonzero \(d_m\) suffice.

The matrix estimate is valid even though the contour varies with the output row. Let \(M_{aj}=e^{b|a-j|/2}|\mathcal V_{aj}|\) on the nonnegative cosine labels. Up to a universal normalization constant, \(\mathcal V_{aj}\) is bounded by the sum of the absolute Fourier coefficients at \(a-j\) and \(a+j\). The columns of \(M\) thus have sums at most \(C\|V_l\|_{\mathcal A_0}\), including the zero mode. Write \(B^{(h)}\) for the term with \(h\ge1\) inserted potentials. Then
\[
 \frac{(1+m)^2e^{bm/2}}{(1+k)^2e^{bk/2}}\,
          |B^{(h)}_{mk}|\le C\,3^{h-1}(M^h)_{mk}.
\]
Indeed the initial denominator is canceled in absolute value by the contour length factor. For \(m\ne k\) the last denominator has modulus at least \(|m^2-k^2|-1/3\ge (2/3)|m-k|^2\), and it has modulus \(1/3\) for \(m=k\). This pays the entire polynomial ratio. Along the path the exponential weight is absorbed by the sum of the successive frequency distances. Column summation gives the claimed norm convergence. The same bound with \(h\) distinct matrices controls the associated multilinear coefficients, so analyticity holds in the operator norm without any reduction in strip width. The order-zero term is the identity.

For \(\psi_1\) the final free resolvent on its fixed contour maps \(\mathcal A_0\) to \(\mathcal A_2\) boundedly, with all preceding factors controlled in \(\mathcal A_0\). Hence \(f\) is analytic as an \(\mathcal A_2\)-valued map. The original equation
\[
              f''=-2l'f'-\mu_1 f
\]
puts the right side in \(\mathcal A_1\). Inverting \(\partial_x^2\) off frequency zero and retaining the already controlled constant coefficient gives \(f\in\mathcal A_3\) analytically. In particular \(\sqrt{\rho_l}(f')^2\in\mathcal A_2\) analytically. The sign in (I3) follows from \(L_l(f^2)=2\mu_1 f^2-2(f')^2\). Multiplying the transformed coefficient vector by the uniformly analytic diagonal \(m^2/(\mu_m-2\mu_1)\) for \(m\ge4\) now proves precisely the mapping property in (I2). Neither the differentiated potential nor the transformed square requires a missing derivative.

## 2. Linearization, inversion and the prescribed tail

For \(l\) varying along \(\cos(kx)\) the inhomogeneous term for \(\cos(nx)\) is
\[
         2(-k\sin kx)(-n\sin nx)
          =kn\big(\cos((k-n)x)-\cos((k+n)x)\big).
\]
Omit the parallel forcing component before applying the reduced resolvent. All parallel normalization changes disappear from the three-factor integral since the flat coefficient vanishes for \(m\ge4\). For the variation of \(f\) only frequencies \(m-1,m+1\) can enter. For the variation of \(\phi_m\) only \(0,2\) can enter. Together with the density term, only \(k=m-2,m,m+2\) contribute. In units \(2\sqrt2\) their sums are respectively
\[
 \begin{aligned}
  -1/(2m)-m/(4(m+2))+1/4&=-1/(m(m+2)),\\
  \tfrac12(1/(m-2)-1/(m+2))-1/2+1/2&=2/(m^2-4),\\
  1/(2m)-m/(4(m-2))+1/4&=-1/(m(m-2)).
 \end{aligned}
\]
At \(m=4,k=2\) the parallel term in the \(f\) variation has no \(m-1\) or \(m+1\) component, so the same formula applies. At \(k=m\) the variation of \(\phi_m\) at zero uses the constant cosine with norm one, which gives the middle \(-1/2\) above. This checks (I4), including the relevant normalization factors.

For the weighted \(\ell^1\) operator the shift \(S\) is onto because the first output index is two. Its inverse runs one index toward the origin. The weight ratio for that step is at most \(e^{-b}\). The diagonal of \(T\) has maximum \(8/3\), and the other entry in its column costs at most \(2e^{-b}\). Thus
\[
    \|S^{-1}T\|\le \tfrac32 e^{-b}(8/3+2e^{-b})<1/4
                  \quad(b=5).
\]
The inverse function theorem applies between the specified real Banach spaces. For the target \(-\mathbf1_{\{2\}}\), the leading inverse \(S^{-1}\) has value \(3/2\) at coordinate one and vanishes elsewhere. A relative error below \(1/3\) in the weighted norm preserves that sign, as the entire leading norm lies at that coordinate. A small perturbation of the direction still has positive first inverse derivative. A sufficiently short positive parameter segment therefore gives positive \(b_1\) and the required nonlinear coefficients exactly. The chosen tail belongs to the target space even at \(s=3\), since \(D>b\) suffices after the polynomial factor. The factor \(j^{-2}\) in the actual coefficients is absorbed in the exponential constants in (I5).

## 3. Spectral and geometric scope of FSI

At the flat weight the normalized first cosine and sine have Rayleigh variations \(-2b_1\) and \(2b_1\) since their derivative-square minus square is respectively \(-2\cos(2x)\) and \(2\cos(2x)\). The two parities reduce the perturbed operator. The simple cosine branch consequently lies strictly below the sine branch on a small positive inverse curve. Uniform bounded perturbation in the conjugated problem keeps all other relevant levels separated. Half-period translation preserves parity on this circle and its signs remain fixed by simplicity within each parity.

For (I6) the volume factor is a constant times \(\exp(2\sum_i l(x_i))\), and the vertical energy at nonzero frequency is bounded below as stated. On the sector of vertical frequency zero the three factors separate. Invariance under the four even translations is exactly the sign condition that all three half-period signs coincide, since flipping any pair must act by \(+1\). The all-positive sector has first nonconstant energy above \(3.9\), while the all-negative sector has the unique lowest product of the three first cosines with energy at most \(3.15\cdot1.01\). Normalized integration of invariant functions agrees before and after the finite covering. This proves simplicity, normalization, and the complete first cutoff.

The excluded coincidences of active energies are proper hyperplanes because the one-variable even Neumann labels are simple. Accidental equality with an inactive sector does not affect the coefficient norm. Only the even, period-\(\pi\) functions in each coordinate occur in \(F^2\). There is one nonzero projection per ordered nonnegative triple, including the constant triple, with norm \(\prod_i|c_{2j_i}|\). The energy is comparable to the sum of squared labels up to an additive constant. Thus the count is \(\asymp E^{3/2}\). A cube of side \(K\) gives at least \(K^3\) coefficients bounded below by \(c e^{-C K^{3/s}}\), and every coefficient outside it is bounded above by \(C e^{-c K^{3/s}}\). This proves the rearranged bounds in (I1).

For \(n<s\le r\) the condition \(n<r\) in FTS is met, and its necessary decay is incompatible with the lower bound in (I1). Sufficiency in \(s\) dimensions has no rank restriction. The analogous necessity for an infinite set requires the uniform jump bound. For a finite rank-one list one can choose a common positive substep and use nonnegative-spectrum integer powers in CF. An infinite commensurable list need not admit that reduction with bounded powers. The case \(s=3,r=2\) still only gives \(2\le n_*\le3\) here.

## 4. The separate embedding construction

The use of [JW](five_joint_windows.md) is confined to (J8). At \(n=1\) in (J7), \(h=\cos(kx)\), the leading integral converges uniformly to \(\sqrt{2/\pi}\int\sqrt{w_l}(f')^2\,dx/2\) in the sense that the difference tends uniformly to zero. This follows from (J3) and one integration by parts against \(\cos(2kx)\) on the bounded smooth neighborhood. The limit is uniformly positive there. The \(O(k^{-3})\) error in (J7) then suffices. Conditioning on all variables except one leaves the entire varying segment inside that neighborhood, so the bad interval has length at most \(C n^2 e^{-2n}\). Dividing by \(2\epsilon e^{-n}\) gives a summable probability. Independence of the bad events is unnecessary. The resulting coefficients are nonzero with the stated quantitative lower bound for all sufficiently large indices.

For the upper estimate, each low eigenfunction and hence each pair has only finitely many vertical frequencies by the vertical energy bound. On each such frequency the horizontal operator is a bounded-potential perturbation of the constant elliptic three-torus operator. It has at most \(C_m(1+E)^{3/2}\) eigenvalues with multiplicity below \(E\). In the conjugated Fourier equation, the truncated weight \(M_N\) makes every expression finite. At \(|k|>k_0\), division by a denominator of modulus greater than \(2C_b\) gives weighted tail norm at most half the full norm. The low part is bounded independently of \(N\), so the full weighted norm is uniformly bounded. After taking \(N\) to infinity, Cauchy–Schwarz with a slightly smaller exponent gives the required weighted \(\ell^1\) norm. All lists here are finite for each fixed cutoff.

The bound for \(H_m^p\) follows by paying \(C(p/s)^2\) at each of the \(p\) losses of strip width \(s/p\). Taking \(p=\lfloor c_0\sqrt\lambda\rfloor\) with \(C'c_0^2<1\) yields exponential decay in \(\sqrt\lambda\), and the count converts this to the upper bound in (X1). The lower bound from the box \(K\le n_i\le2K\) uses a single pair \(F,F\) and cannot be weakened by other sectors. Projection of a finite coordinate embedding to the complete cutoff gives \(C^1\) convergence by smooth spectral convergence. Local injectivity is uniform on sufficiently small chart boxes by a lower derivative bound after projecting to a suitable full-rank coordinate block and shrinking each box. Separation on the remaining compact set of pairs is stable under uniform perturbations. This validates the claimed embedding for every sufficiently large cutoff.

## 5. Two useful consequences of the inverse estimate

**A unified example.** Take the quotient torus of FSI at \(s=3\). Every complete band containing its simple first mode has pair weights at least those from \(F,F\) level by level, so its lower count and lower rearrangement survive. The upper estimate of FS3 applies on the finite cover verbatim with \(m^2 e^{-4l}\) replaced by \(\delta^{-2}m^2 e^{-4l}\). Restricting to the invariant sector cannot increase the counting function, and the normalized lifted pair projections agree with those on the quotient because the sector reduces heat. For the embedding use sine and cosine functions of a basis of the dual lattice of the enlarged quotient lattice. Projection gives embeddings for all sufficiently high complete cutoffs. Thus one analytic torus has minimum three already at its simple first band and at every larger complete band, including the embedding bands, for finite ranks \(r\ge3\) and for the specified infinite sets. This route to FS3 also avoids the probabilistic input.

**Sparse prescription.** More generally fix an increasing sequence \(j_k\ge3\) of integers and a nonincreasing positive sequence \(q_k\) satisfying
\[
                    \sum_{k\ge1}(1+j_k)^4 e^{b j_k}q_k<\infty .
\]
In the inverse direction retain \(y_2=-1\), prescribe \(y_{j_k}=\epsilon (2j_k)^2q_k/(2\sqrt2)\), and set all other \(y_j\), \(j\ge3\), to zero. The summability is precisely enough for a small perturbation of the direction. After the positive parameter scaling the active one-dimensional tail coefficients are a fixed positive multiple of \(q_k\), with all other tail coefficients zero. The geometric construction and generic choice of \(a_i\) are unchanged. If \(A(t)=3+\#\{k:j_k\le t\}\), the count of active energies through \(E\) lies between \(A(c\sqrt E)^3\) and \(A(C\sqrt E)^3\) for large \(E\). The three additional indices are \(0,1,2\) in the label \(j\).

For any positive integer \(n\) the FTS decay test for this square is equivalent to
\[
                             q_k\le C e^{-c k^{3/n}} .
\]
Indeed the first \(k\) tail coefficients in each factor give \(k^3\) products of size at least \(c' q_k^3\). Outside the cube formed by these indices and the three exceptional ones, every product is bounded above by \(C' q_{k+1}\). These two estimates prove necessity and sufficiency of the displayed decay for the rearrangement, independently of the gaps in the active energy labels. For example \(j_k=\lceil k^a\rceil+2\), \(q_k=e^{-D k^p}\), with \(1\le a\le p\) and sufficiently large \(D\), gives active count \(\asymp E^{3/(2a)}\) and minimum \(\lceil 3/p\rceil\) whenever the finite rank is at least that integer, or for the prescribed infinite time sets. This separates spectral sparsity from coefficient size within the same inverse construction.
