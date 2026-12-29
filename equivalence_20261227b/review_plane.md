# Independent review of the planar five-insertion construction

**Verdict.** I found no blocking defect in [FP](five_max_plane.md) after checking the flag parity, spectral block inversion, local rotations, Gram identities, scale layout and the inherited [FE](five_max.md) conditional laws. The result gives a planar upper bound for every closed connected smooth source at any one positive time. Together with the separate [F5](five_lower.md) line obstruction it gives the sharp minimum two for generic smooth metrics in dimension \(d\ge2\), including four, with a nontrivial complete band. The lower bound uses the complete cutoff to obtain the requisite gap. The review of FP uses F5 as an input and does not repeat the separate [review of its spectral windows](review_five_lower.md).

## 1. The flag parity argument

I checked [P1](five_max_plane.md) directly on the **constrained** frame manifold. When \(q<N\), put \(p=N-q\). The first \(q\) rows are fixed vectors with span containing the prescribed family. The remaining rows form \(O(p)\), with its free left action by the \(p\) independent last-row signs. The \(\frac12p(p-1)\) scalar equations transform by their respective sign products, where a fixed row always contributes \(+1\). The proof needs equivariance only for this subgroup. The cases \(p=1\) and \(q\ge N\) impose no equations.

For the model \(B\), suppose that rows up to \(j+q-1\) have already been shown to equal the corresponding \(v_i^{\mathsf T}\) up to sign. The equations with second index \(j\) force \(B u_j\) into the span through \(j+q\). Its projection orthogonal to the first \(j+q-1\) rows is exactly \(\pm v_{j+q}\). Thus the next row is fixed up to sign. This still works at \(j+q=N\), when the orthogonal complement is a line. Consequently the model has precisely one orbit of solutions. Fixing the initial rows is important to this count.

At the all-positive frame the derivative is \([X,\widehat B]\), with \(\widehat B\) the matrix of \(B\) in the \(v_i\) basis and \(X\) skew on the last \(p\) indices, zero elsewhere. For \(i>j+q\) it equals
\[
             X_{i,j+q}+X_{i,j-q}-X_{i-q,j}-X_{i+q,j}
\]
with missing indices deleted. The first terms run bijectively through the free strictly lower-triangular entries. All the others have strictly smaller column index whenever nonzero, since \(i-q>j\). The differential is triangular with unit diagonal. By the sign action every model zero is regular.

For the interior homotopy a perturbation \(Z\) independent of the parameter \(s\) suffices. At any fixed \(s\in(0,1)\), conjugation by the given orthogonal matrix is onto the symmetric matrices, and the indicated strict lower entries can be prescribed independently. Thus the joint interior zero set is smooth. A regular value of its projection to \(Z\) gives transversality in \((s,U)\) for that parameter, by ordinary finite-dimensional linear algebra. Sard's theorem applies also to the open interior. At the starting endpoint surjectivity in \(U\) alone gives transversality to the boundary. If the other endpoint had no zero, compactness would give a compact smooth one-manifold with boundary and free finite sign action. After quotient its boundary would have cardinality one. This is impossible even for a disconnected, unoriented frame space. In particular counting the zeros before quotient would miss the obstruction.

This verifies the mod-two argument without invoking a specialized flag theorem. For comparison, the Stiefel result of [Chan, Chen, Frick and Hull](https://arxiv.org/abs/1902.00935) concerns a related sign-action setting. Here some of the coordinates carry products of two nontrivial row signs, so the explicit model and its regularity calculation matter.

## 2. Inverting the finite spectral block

On a length-\(l\) path subtract the kernel vector having the same terminal coordinate. The remaining entry at \(v\ge1\) is a sum of the first \(v\) edge errors, including \(x_1-x_0/\sqrt D\). The squared norm is at most \(l(l+1)/2\) times the energy. This proves the claimed \(L_*^{-2}\) lower bound on the positive spectrum. Absolute row sums bound the upper end by four.

The two distinct smallness tests are
\[
  (D+L_*)r_E L_*^2\longrightarrow0,\qquad
  \chi_E/r_E^2=e^\tau e^{-\tau E/6}\longrightarrow0.
\]
The first follows from \(\log L_*=o(E)\) and \(1/32<1/6\), and controls the resolvent on the circle of radius \(g/2\) by a Neumann series around the unperturbed self-adjoint matrix. The second controls the inverse map. The estimates are dimension independent. On the complex symmetric matrix ball the transpose in \(W(A)^{\mathsf T}L(A)W(A)\) preserves analytic dependence. The real projection is orthogonal, and its distance less than one from the kernel projection fixes the rank. The two derivative terms involving \(W'(0)\) vanish since \(L_0J_0=0\). The remaining one is exactly the direction matrix by \(J_\partial^{\mathsf T}J_0=C_0\).

For \(\|A\|\le2\chi_E\), apply the complex scalar Cauchy estimate to \(F(A+\zeta H)-(A+\zeta H)\), \(\|H\|\le1,\ |\zeta|=\chi_E\). The quadratic remainder there is \(O(\chi_E^2/r_E^2)\), so the derivative error is \(O(\chi_E/r_E^2)\). Testing against arbitrary unit vectors avoids any factor depending on the path count. This gives the contraction and the smooth local inverse on an open neighborhood of the needed closed ball. Pathwise constant signs intertwine \(L_0,J_0,J_\partial,C_0\) with the corresponding input signs. Uniqueness of the local inverse gives the precise equivariance for P1. The spectral complement remains positive by the original gap. Positivity of the chosen small block follows from its prescribed matrix \(T\), without any requirement that \(\Psi(T)\) itself be positive.

Each degree-\(b\) term of \(W\) changes path index by at most \(bq\). In the resolvent expansion each perturbation changes it by at most \(q\), and each degree in the inverse square-root expansion is a finite sum of products with additive total degree. On the prescribed vectors the initial frame confines the inputs to the first \(q\) rows. The norm bound follows from \(2\chi_E/r_E=2e^\tau e^{-\tau E/3}\le e^{-\tau E/4}\) for all sufficiently large \(R\). The terminal map \(P_0\) of \(W(A)U\) is within \(O(\chi_E/r_E)\) of the diagonal kernel-terminal weights times \(U\). The smallest unperturbed weight is at least \((1+L_*/D)^{-1/2}\). This proves (P6) with no hypothesis on eigenvalue separation.

## 3. Varying path lengths and rotations

For (P8), extending the columns to an orthogonal basis does not break the upper support bound, since \(N'\le s+BN\). Earlier elimination columns use smaller row maxima. Any skipped rotation would therefore be below the current column support. A tie or reversal between columns \(c<c'\) in the new schedule requires \(r'-r\ge(B+2)(c'-c)\). The reordered pairs are disjoint, so the same elimination is effected. Every rotation in column \(c\le i\) occurs before \(l_i\), since \(r\ge c+1\) gives \(t(c,r)\le s+(B+1)c\). Later columns cannot touch rows at or below index \(i\) in the sense of indices \(\le i\). The signed coordinate columns already eliminated can be removed at their path ends.

In particular a path ending at depth \(v-1\) is decoupled from all remaining indices in both level rotations at \(v-1,v\). Restricting the interlevel product to active rows therefore gives precisely the retained rows and columns of \(G_v\). The special scalar coupling at the terminal level is common to all paths of that array. The only exceptional within-level diagonal occurs at an already isolated ending coordinate. The endpoints in (P4) are also isolated up to signs, and their depth difference is at most \((B+2)q\). Finally a degree-\(b\) contribution originating from a path \(j\le (b+1)q\) visits depths through \(l_j\), and row indices at most \(s+Bj+v\). This gives (P9) while retaining the full vector norm estimate. It is valid for the terminal level and all interior levels together.

## 4. Energy growth, block norms and terminal compression

The only exceptionally large initial requirement in (P11) is \(\exp(\sqrt R)\ge R^{A_*^C}\). With \(C,A_*\) fixed before the cutoff, it holds eventually. The induction then gives \(E_{j+1}\ge E_j^{A_*}\) uniformly in \(j\). The scale constraints follow since \(\log E_{j+C}=\sqrt{E_j}\) and \(\log E_{j+C+2}\ge E_{j+1}^{A_*/2}\). The primary indices have energies below \(E_W=R^{A_*^W}\), which makes their counts and suprema polynomial in \(R\). For any group of at most \(2T<C\) consecutive blocks starting at \(j\), the logarithm of the width is \(O(1+\sqrt{E_j})\). This verifies the required subexponential size even though the number of spectral modes within one block can be far larger than any polynomial in its lower endpoint.

For a nonadjacent rectangle, sum the squares of (FE2) over higher dyadic shells \([2^aE_k,2^{a+1}E_k)\). The number of pairs in each shell is at most \(C(2^aE_k)^d\), allowing **all** earlier separated indices. A bound with exponent \(L'>L+d/2\) in (FE2) thus gives Hilbert–Schmidt norm \(O_L(E_k^{-L})\) on the whole rectangle. The same reasoning works after bounded entrywise changes, and proves the uniform (FE8) bound beyond the first high block for an arbitrary growing low index. For observed low indices the products are from a fixed finite smooth family, and direct spectral tail estimates apply including on the first block. No upper block endpoint is charged against the inverse-power estimate at its lower endpoint.

In the overlapping groups let \(W_a\) denote the diagonal input weights \(w_a(j(i))\). The active embedding of Section 3 is isometric. Its unrotated terminal block \(P_0\) need not commute with the heat matrix. The inverse of \(P_0\) is used only in forming positive effects on the terminal space, never to rescale the eigenvectors. In detail,
\[
     \sum_{\alpha\ {\rm ordinary}}H_\alpha
               =(1-\delta/4)P_0^{-\mathsf T}P_0^{-1}\le I
\]
uniformly for large \(R\). The extra effect fills out the identity. Upper-triangular square factors exist for positive semidefinite matrices by unpivoted orthogonal triangularization of the square root, allowing rank-deficient successive spans. Interleaving makes column \(i\) supported in the first \((s_0+1)i\) rows. The output multiplier times its conjugate embedding gives exactly
\[
 (1-\delta)W_a P_0^{\mathsf T}
 \left(\sum_\alpha
      \frac{(g_\alpha)_p H_\alpha}{(1-\delta)(1-\delta/4)}\right)
                 P_0 W_a=W_a A^p W_a .
\]
The extra effect has zero multiplier. The positive margin for the alphabet bound is
\[
 (1+2\delta)(1-\delta)(1-\delta/4)-(1+\delta/4)
                  =\delta(1/2-9\delta/4+\delta^2/2)>0 .
\]
All the actual input scalings commute with the diagonal heat matrix and the sum of group Gram costs is exactly \(1-\delta\).

On a near pair, (P13) has norm at most \((1+o(1))^2/2\), with no dependence on the rectangular aspect ratio. The positive Gram matrix with diagonal identities and off-diagonal \(M,M^{\mathsf T}\) has a Gram realization in the alternating column order. Column \(i\) of either list occurs at global position at most \(2i\). Orthogonal triangularization therefore permits removing every row beyond twice the length of a shorter list from that list alone, keeping the overlap exact under zero extension. The two terminal slots carry after conjugation the multiplier \(\kappa\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\) on the original slots. There is no extra factor of two in the desired rectangular matrix. Both motions and embeddings are conjugated, so positivity, the heat intertwining and the Gram matrix are unaffected.

For \(k\ge C+2\), the lower-side dimension before combining the distant interactions is at most \(C'E_{k-C-1}^{d/2}\), bounded by \(C'\log E_k\) since \(\log E_k=\sqrt{E_{k-C}}\). Concatenating these arrays changes their row offsets in the plane but does not alter their own internal path lengths. This distinction is necessary when a fixed low block occurs for arbitrarily high \(k\). The direct sum of the lower terminal inverses has norm equal to their maximum. With \(s=N_{\rm low}\) on the upper side, the isometry with top block \(M\) and triangular bottom block factoring \(I-M^{\mathsf T}M\) has column \(i\) supported in at most \(s+i\) initial rows. Thus all paths meet (P8) and the same overlap calculation works for the combined interaction.

The two adjacent incidences per probe cost at most \(2m\cdot2\kappa\delta/(16m\kappa)=\delta/4\). For nonadjacent incidences, an upper input is charged once per combined lower array and a lower input once per larger combined array, per probe. The sum is bounded by a fixed multiple of \(E_j^{-L}+\sum_{k>j}E_k^{-L}\), hence uniformly below \(\delta/4\) at large \(R\). The nonnegative diagonal filler has at least \(\delta/2\) slack available before filling. The diagonal costs sum to one, so the infinite direct sum is isometric. The common bounds on multiplier tuples and the motions then promote the matrix entry identities to bounded operator identities.

## 5. Planar layout and prescribed vectors

The common tile side exceeds both displacement bounds in Section 3.2. Even when two depths differ by \((B+2)q\), their tile indices differ by at most one. Pair changes occur at coincident terminal positions. Disjoint lower row intervals in a combined summand ensure at most two slots per row-depth pair. The total number of slots per cell per summand is therefore at most \(2L_R^2\).

The largest possible participating shifted energy at tag \(j\) is below \(E_{j+C+2}\), including the near pair with upper block \(j+C+1\). Moreover
\[
  a_{j+2C+3}\ \ge\ \sqrt{E_{j+C+3}}
          \ \ge\ E_{j+C+2}^{A_*/2}\ \gg\ E_{j+C+2}^{d/2+1}.
\]
Consequently no two tags differing by \(2C+3\) or more can meet a cell. The constants here and the number of summands per tag are independent of \(R\). All secondary slots are away from the origin. This is a polynomial per-cell bound despite the large widths of the individual arrays.

For every application of P1 the prescribed vectors are the input restrictions **after** the relevant diagonal weights. This includes the Gram filler. For a combined lower collection use the orthogonal sum of its degree-\(b\) pieces. The norm is bounded by \(2 e^{-\tau Rb/4}\) times the combined weighted input norm, with no factor from the number of lower blocks. Both the upper linear offset and all lower spatial offsets in that summand are \(O(\log E_k)\). For all other arrays (P9) has zero offset. Since \(q/L_R\le1\), the inverse square-root site mass contributes at most \(C E_j^{C}e^{Cb}\) on the degree-\(b\) support at tag \(j\), using constants independent of \(R,j,b\). The terminal pair changes are orthogonal within each cell. Summing the degree bounds thus costs a uniformly bounded geometric series once \(\tau R/4>C+1\). The arbitrarily high inverse-power input bound absorbs all powers of the tag energy. This proves (P18), including the stationary mass cost, at one sufficiently large finite \(R\).

## 6. Inherited Gram identities, probability and the scope of sharpness

I checked the dependence on the changed block scales in FE Sections 2, 3, 7 and 8. The normalized mean motion has off-diagonal operator norm at most \(3t\) and holding at least \(4t\). Away from zero holding is at most \(6t\), so restricting the Rayleigh quotient to vectors vanishing at zero gives at most \(9t\). Since the stationary vector has eigenvalue one, the two-dimensional variational argument gives this upper bound on its orthogonal complement. Every nonzero mean entry and its symmetric normalization have a fixed strictly positive lower bound. The geometric cell masses satisfy (FE5).

The observed pair case of (FE7) is \(z_{pi}=V_0 h_{pi}\) on all high blocks, including those with no primary slots. For \(i>m\) the first high block cancels identically, and the higher ones have the separated-energy bounds from Section 4 of this review. At the root the correction for \(i>m\) uses the first high block only. For each \(p\) its operator norm is bounded by
\[
     \frac{(\sqrt{\pi_0}\cos\theta_0)^{-1}-1}{\sigma^3}M_p .
\]
The sum of squares is controlled by (FE4). The remaining finitely many observed product tails vanish in squared norm. Hence the root covariance correction still admits the positive square root. The norm of the primary label vector is polynomial in \(R\), since all primary energies are bounded by \(E_W\).

For the low probability law, the common random coefficient of the cubature sample in (FE15) has second moment \(1-\sigma^2\) and third moment one. The observed auxiliary fourth moment two gives unit variance of the centered squares. Diagonal and distinct unordered products of the low auxiliaries are orthonormal under the stated convention. Their parity and centering give exactly the low tensor, the \(\sigma^3\) root corrections and the \(\sigma^2\) secondary corrections. At each nonroot cell the number of pairs and label coordinates is polynomial in \(R\), so (P18) makes the secondary covariance \(G\le\delta I\) uniformly. The matrices \(H_l\) are positive and sum to \(I-G\). The zero-mean convex mixture removes the whole matrix correction from their observed first moments. In particular off-diagonal correlations of \(G\) cause no defect in (FE16). The square terms with auxiliary signs use \(\mathbb E(Y_p W_l)=r(v_l)_p\) exactly. All terms linear in an independent sign vanish. The common finite outcome law may be very large, but its smallest mass is needed only after \(R\) has been chosen.

The normalized site transition entry in FE Section 8 contains the denominator \(\widehat B_{xx'}\) because the extra coefficients use \(\sqrt{\pi_x}\) normalization. Its extra-channel correction is at most \(O(e^{-\tau R/2})\) times a polynomial and the fixed reciprocal floor. The low term differs from the strictly positive heat density by less than half its minimum, by (FE15) and the absolutely summable spectral tail. The upper spectral bounds on the unwanted mean, low and extra sectors are strict relative to the cutoff. This yields a stochastic positive semidefinite operator with the full required band, and the final finite expansion of the first cell coordinate places the sites on the whole lattice at positive spacing.

For an observed \(p\) and an arbitrary low \(i\), projection of \((\sqrt{\pi_0}R_{pi},Qz_{pi})\) by \(\mathcal Q^*\) gives \(h_{pi}\). For \(i\le m\) the entire vector equals \(\mathcal Q h_{pi}\). These are respectively the low-high compression and the stronger product identity modulo the zero sector. High-high compression follows from (FE6), the root third tensor and (FE10). Consequently the two inner positive waits in a five-letter word kill the two pair errors and the middle letter uses precisely the multiplier compression. This requires no extra sixth-order property. On a source satisfying F5, the complete nontrivial band supplies a normalized nonconstant eigenprobe and the needed gap below one. Hence the upper bound and that independent obstruction apply to the same protocol. Neither a universal minimum for nongeneric sources nor an all-length planar equivalence follows.
