# Independent review of the five-insertion construction

**Finding.** I found no blocking defect in [Theorem FE](five_max.md). The proof gives the stated sufficient dimension \(2\lceil d/2\rceil+2\) at every fixed positive step with a complete band and all specified words. The checks here apply to the original layout independently of any improvement.

## 1. Scale choices and paths

The commutator in (FE2) has order at most \(l\) after \(l\) iterations. Energy separation by a factor of two gives \(C_l E_{\max}^{-l/2}\) for individual entries. Rectangular norms lose at most \(\sqrt{N_j N_k}\le C E_k^{d/2}\) for \(j<k\), absorbed by increasing \(l\). In (FE7) observed indices give \(V_0h_{pi}\) even outside the primary blocks. For \(i>m\) the first high block vanishes exactly and all subsequent ones differ in shifted energy by at least a factor of two. Thus (FE8) is uniform even over unobserved \(i\) growing with the cutoff.

The mean value theorem gives \(1/2\le c\le\sqrt{1+\epsilon^2}/2\), so \(\sigma>0\), \(r>1\), and (FE4) is possible before fixing \(W,T\). The nonroot probability assigned to children and nontree edges is at most \(D_*\rho+t=t^2+t\). Holding is at least \(4t\). The off-diagonal norm after symmetric normalization is at most \(2\sqrt{D_*\rho}+t=3t\), proving positivity. The Rayleigh quotient on vectors vanishing at zero is at most \(9t\). A mean-zero vector with a higher quotient, together with \(1\), would contradict this codimension-one test. The constants of (FE5) are fixed before \(R\).

With effective final value one the path differences satisfy \(\Delta_l=D_E l\vartheta\) and \(\Delta_k=\Delta_{k+1}+\vartheta x_k\) backwards. Thus \(0\le\Delta_k\le(D_E+1)l\vartheta\) while \(x_k\in[0,1]\), and summation proves \(x_k\ge3/4\) by induction. The first equation gives \(d_0=\vartheta+\Delta_1/x_0\in[0,1]\). Uniformity follows from \(D_E\vartheta\le e^\tau e^{-\tau E/4}\) and polynomial path lengths in their own \(E\). Normalization gives (FE9), including zero-parameter padding.

In the rotation schedule a reversal or tie across columns \(c<c'\) forces \(r'\ge r+2(c'-c)\), hence disjoint row pairs. Within-column order is unchanged. With cumulative orthogonals obtained by successive left multiplication, consecutive-level interactions are scalar multiples of one layer. The sole input-dependent diagonal is at the unrotated initial level. The terminal pair transformations add intra-cell entries and interactions with the two penultimate levels. Paired terminal slots have identical spatial coordinates, preserving locality.

## 2. Distant blocks and infinite sums

The alphabet matrices sum to the identity. Moving the prescribed span into the first \(q\) rows at each alphabet value commutes with that value, and the permutation carries the labels with it. Scaling by \(1/F_i\) makes the actual terminal output have this support. The group costs sum at each coordinate to at most \((1-\delta)(1+e^{-\tau R/4})\le1-3\delta/4\). The discrepancy on diagonal blocks is zero. On adjacent blocks the two changes are bounded by the displayed angle correction and group loss, including across group boundaries.

For one probe write \(\omega_{jk}=\|E^p_{H_j,H_k}\|/\kappa\). The two adjacent contributions summed over all \(m\) probes with the factor \(F^{-2}\le2\) cost at most \(\delta/4\). For far pairs at a fixed input block \(j\),
\[
 \sum_{i=J}^{j-2}\omega_{ij}+\sum_{k\ge j+2}\omega_{jk}
       \le C_L\left(j+1+\frac{1}{2^L-1}\right)2^{-Lj}
\]
for every \(L>0\), uniformly in \(J\). The supremum for \(j\ge J\) tends to zero. There is no extra count of entries in the rectangular block. The contraction dilation is an isometry on the upper block, and its cost is \(\omega_{jk}/F_i^2\) per input. The remaining Gram deficit is therefore at least \(\delta/4\). The direct sums are bounded operators and the matrix identities extend by continuity.

The matched terminal transformation gives \(\kappa\bigl(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\bigr)\) on the original pair. This gives exactly \(Z,Z^{\mathsf T}\) without a factor of two in either block. The lower row offset is at most \(q\), independent of the upper width, and the lower circuit length is controlled solely by \(E_j\).

## 3. Cell placement and the mass estimate

On moving to a new serpentine subcube the entry bit along the moving coordinate stays unchanged and all other bits flip. This proves the parity rule and adjoining-corner assertion, with the last subcube entered at its lower corner. Tiling by \(L_R\) gives at most \(L_R^2\) slots per path per cell. At most two paths per summand and boundedly many summands per tag suffice.

The lower interior of a far pair contributes at most
\[
 C E_k^{C'}\sqrt{\omega_{jk}}\,
       e^{-(\tau/8-C''/R)E_j}\|z|_{H_j}\|
\]
to (FE14). Choose \(R\) so \(C''/R<\tau/16\). For a target power \(L\), use the far estimate with exponent \(>2(C'+L)\). The result is \(O(R^{-L})\), uniformly even at fixed \(j\) and unbounded \(k\). The upper side has \(E_k\) in the exponential. At terminals the two path coordinates vanish on the prescribed vectors by the prefix bound. Only the polynomial tag cost remains. For the other groups the fixed scale ratio and (FE8) suffice. These estimates apply to the norm of an entire contributing vector. They do not require summing bounds over the cells or making a separate mass allocation to each circuit.

## 4. Conditional moments, spectrum and protocol

If \(a_0\) denotes the continuum coefficient in (FE15), then \(\mathbb E a_0^2+\sigma^2=1\) and \(\mathbb E a_0^3=1\). The diagonal variables \(V_p^2-1\) have variance one. Unordered pairs are consistent by symmetry on observed pairs in both root and secondary prescriptions. The repeated diagonal \(p=i\) contributes with coefficient one. The root covariance correction from \(i>m\) is bounded by (FE4), using a submatrix of each \(A^p\). The finitely many observed product tails add vanishing norm. The primary third moments follow by simultaneous parity of the low auxiliaries.

The secondary positive matrices \(H_l\) sum to \(I-G\), and their tuple moments give \(D\) because the slack mixture has mean zero. The dependence of \(W_l\) on the observed auxiliaries produces no unintended triple terms. Terms with one independent sign vanish, \(Y_pFF^{\mathsf T}\) averages to zero by parity and centering, and the surviving square terms give \(\mathbb E Y_p W_l=r(v_l)_p\). This verifies (FE16). The outcome count may grow rapidly with \(R\). Only the label norms need polynomial growth because the minimum outcome probability is used after fixing \(R\).

The entry formula in §8 has the correct factor \(1/\widehat B_{xx'}\). After division by \(B_{xx'}\nu(z')\) the density error is below \(c_*/2\) and the extra-channel correction below \(c_*/4\). All complementary spectral bounds are strict. For two observed modes the normalized extra coordinate of their product equals the full vector \(\mathcal Q h_{pi}\). For one arbitrary low mode only the compression is required. This yields the pair-kernel identity and separately the full multiplier compression. These are exactly the two facts used to compare five letters, including zero outer gaps.

The six-letter failure for a cyclic square follows from [CF, §7](../dimensions_20261227/curvature_four.md). The isometry determined by dense propagated pairs is the same \(U\) by the pair-kernel identity. Each site row has finite spectral support. A polynomial in \(K\) extracts \(1\) from it, and full propagation would recover the observed square in a finite neighborhood's row span. For a noneigenfunction \(f\) in the finite band one may first obtain \(K^{-1}f\) within that band, then apply \(M_fK\). This contradicts cyclicity on an infinite-dimensional space.

This was an analytic review of the estimates, constructions and hypotheses. It does not constitute an independent literature search or numerical approximation of an infinite realization.
