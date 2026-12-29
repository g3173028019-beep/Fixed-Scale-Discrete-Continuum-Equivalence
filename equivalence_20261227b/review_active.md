# Independent review of active pair directions and the four-dimensional mixed example

**Verdict.** I found no blocking issue in [FMA and FM4](five_mixed_active.md). Their refinement is compatible with the earlier [mixed upper review](review_mixed_upper.md) and [mixed lower review](review_mixed_lower.md). For the constructed point-separating four-manifold and one fixed complete band, the minimum dimensions through four and five are \(r\) and \(r+1\), respectively, for every nonempty finite list of positive times of rational rank \(r\). No finite Euclidean dimension works through six. This is an example on a product metric. It does not close the generic four-dimensional intervals in [FMU](five_mixed_upper.md).

## 1. What the data determine and what the reduced construction must preserve

Take an eigenbasis of the complete band and index the unordered pair products by \(u_a\), including products with the unit. Removing the two exterior eigenvalue factors from the fourth words with the same chosen step yields
\[
    \langle u_a,K^k u_b\rangle
       =\sum_\lambda e^{-k\tau\lambda}
                      \langle\Pi_\lambda u_a,\Pi_\lambda u_b\rangle ,
                             \qquad k\ge1.
\]
These are moments of a finite positive matrix-valued measure, with each scalar matrix entry determined off multiplier zero. Indeed the span of positive powers is dense in the continuous functions vanishing at zero. The atom rank is precisely \(\dim Z_\lambda\), so the active count is intrinsic to the positive-gap data. The rank of each atom is at most \(\dim\operatorname{Sym}^2V\) regardless of the ambient spectral multiplicity. The argument uses the same mixed Gram convention as in the lower review.

For the final large \(R\) let \(\mathcal H_R\) contain every mode with \(1+\lambda<R\) and only \(Z_\lambda\) at higher energies. This space reduces every heat step and contains each entire observed pair product. The fourth-order module argument can be done before choosing \(R\) in \(\bigoplus_\lambda Z_\lambda\), with Hilbert direct sum understood. A polynomial in the first heat step that sends a vector to finite spectral support can only miss additional energies at finitely many roots. Hence there is no torsion modulo finite spectral support, and the finite list of polynomial representations and their degrees can be fixed before projection to the high part. That projection commutes with the first heat step. Removing the finite initial spectral part creates no polynomial dependence of the projected basis lifts modulo finite support. This establishes the inputs to the stable swaps in FMU, including when an energy has large multiplicity outside the active list.

For the fifth-order argument let \(H\) be the high part of \(\mathcal H_R\), and let \(A^p=\Pi_H M_{f_p}|_H\). The identity
\[
             U_0 A^p U_0+V_0 B^p V_0=A^p
\]
from [FE, equation (FE6)](five_max.md) is an identity on \(H\). All the positive operator coefficients in the FMU alphabet can be compressed to \(H\) because compression preserves positivity, their sum \(I_H\), and the corresponding linear identities. No invariance of \(H\) under multiplication is required. For low \(i\), take \(h_{pi}=\Pi_H(f_p\phi_i)\). In the notation of FE the extra coordinates of the product of the site labels have the form \((\sqrt{\pi_0}R_{pi},Qz_{pi})\). Compression by \((U_0,QV_0)^*\) gives \(h_{pi}\) by (FE7). If \(i\) is itself observed the extra vector equals \((U_0 h_{pi},QV_0h_{pi})\), giving the full pair identity modulo the common kernel. For unobserved low \(i\) only the compression is needed. Thus the multiplier identity is
\[
                     U^*M_{Uf_p}U=\Pi_{\mathcal H_R}M_{f_p}|_{\mathcal H_R}.
\]
Every nonempty mixed inward gap kills the corresponding pair defect. Between two heat-translated pair products in \(\mathcal H_R\), the compressed and original multiplications have exactly the same matrix element. This verifies all fifth words, including noncommensurable delays and unit arguments. It gives no propagated multiplier identity on an arbitrary high input for a sixth observation.

The separated-energy estimate (FE2) holds uniformly for all unit eigenvectors in the chosen subspaces by the commutator estimate and polynomial eigenfunction bounds on the original manifold. The \(i>m\) inputs of (FE7) have zero remainder on the first high block and energy separation on each subsequent block. The observed inputs have rapid decay by smoothness. The same bounds therefore give (FE8), with no division by the magnitude of an active projection. The complete low cutoff, the full high tail bound for the heat kernel, and the polynomial count of low and primary directions use the ambient geometry throughout. Only the enumeration of active high inputs is reduced.

## 2. The rescaled profile

Put \(Q_0=q+1\), \(\gamma=1/h\le1\), with \(q\) bounded by a fixed polynomial in \(R\). From \(i\le A(1+\lambda_i)\le C(1+\lambda_i)^h\) and \(1+\lambda_i\ge R\), the high coordinates satisfy \(\lambda_i\ge c_0(R+i^\gamma)\) for large \(R\). For the profile in FMA,
\[
     \sum_{v\ge1}p_v^2\le
        \epsilon_0^2\int_0^\infty e^{-2\alpha z^\gamma}\,dz.
\]
The ratios \(p_v/p_{v-1}\) remain at most one and are common to all paths until their respective endpoints. This preserves the local row changes and commuting motions in the earlier upper review. In the recurrence the cumulative drop is bounded by a constant times
\[
   \vartheta_{a,i}\epsilon_0^{-2}Q_0l_i
                         \exp(2\alpha(l_i/Q_0)^\gamma).
\]
Here \(l_i=C_1i+C_2Q_0\), hence \((l_i/Q_0)^\gamma\le C(1+i^\gamma)\), and \(Q_0l_i\) grows at most polynomially in \(R+i\). Exponential decay of \(\vartheta_{a,i}\) in \(R+i^\gamma\) absorbs both terms, after choosing \(\alpha\) sufficiently small. The uniform bound on the sum of the squared profile values permits \(\epsilon_0\) to be chosen next to make the normalization factors close to one, uniformly for all \(Q_0\). The final cutoff can then be increased. This avoids any requirement that \(q^{1/h}\) be of order \(R\).

For an explicit check of localization in (U6), write \(v=\max_a v_a\), \(w=(u-C_3 Q_0)_+\), and \(z=(w-v)_+\). The leading vector is zero for \(w>v\). A remainder at row \(u\) can use only input indices \(i\ge z/C_3\) by the column support bound, and hence gains \(e^{-c z^\gamma}\) up to a fixed factor by (U4) and row norm at most one. Both terms include the profile factor at most \(e^{-\alpha(v/Q_0)^\gamma}\). Since
\[
       (w/Q_0)^\gamma\le (v/Q_0)^\gamma+(z/Q_0)^\gamma,
\]
one obtains a bound \(C\|z_{\rm in}\|\exp[-c'((v/Q_0)^\gamma+(w/Q_0)^\gamma)]\) for a prescribed input \(z_{\rm in}\). With \(L_R\ge C_5Q_0\), the inverse mass cost has exponent bounded by
\[
          C''C_5^{-\gamma}
              \big(C_3^\gamma+(w/Q_0)^\gamma+(v/Q_0)^\gamma\big).
\]
A fixed sufficiently large \(C_5\) therefore suffices. At most \(L_R^{s+1}\) slots per cell cost a polynomial factor for a fixed list of times. This retains the rapid smallness in (FE14) and the stochastic-entry margins. There is no assertion that the constants remain uniform over an unbounded choice of time lists.

If only finitely many energies are active, the entire pair-product list lies in a fixed finite complete spectral cutoff. A positive cubature integrating the low orthonormality and third-moment relations preserves the pointwise pair identities at every node. The uniform tail estimate allows a larger cutoff with positive truncated heat kernels for the whole finite list. Each step has the prescribed spectrum on the sampled low modes and kills their orthogonal complement. Tensoring with a common biased line motion whose nonconstant norm lies below every threshold retains the complete cutoff, the common eigenbasis and the moments. This covers the finite-active case without an infinite layer or path construction.

## 3. The full-rank four-dimensional example

In the open neighborhood of the round two-sphere specified in FM4 the entire first positive cluster has dimension three, energies in \((1.8,2.2)\), and a next level above 5. Applying its projection to the three coordinate functions gives a \(C^1\)-small perturbation of the standard embedding. The projection varies continuously by isolated spectral perturbation and elliptic regularity. Local injectivity and immersion persist on a finite chart cover, and compactness of pairs outside a neighborhood of the diagonal ensures global injectivity. An invertible basis change does not affect these properties. This argument uses the cluster as a whole and hence allows the round metric on the second factor.

Choose the first sphere also in the residual classes of [FM](five_mixed_lower.md), [EC](../dimensions_20261227/generic_cyclicity.md) and [CP–CE](../dimensions_20261227/curvature_surface.md). The common residual set meets the indicated open neighborhood. The spectrum of the product is given by pairwise energy sums. At cutoff 3 neither the first two-factor sums, which exceed \(3.6\), nor the next single-factor energies occur. Thus the entire band consists of the unit and six pulled-back cluster modes. Its evaluation is an embedding of differential rank four, even if some eigenvalues coincide across factors.

Within a factor, pair products occupy only that sphere's spectrum, with at most \(O(E)\) energies through \(E\) by the surface Weyl law. Cross-factor pairs of basis eigenfunctions are single product eigenfunctions. Their number is finite. Coinciding energy sums cause no problem since each projected-pair rank is at most \(\dim\operatorname{Sym}^2 V=28\). This proves \(A(E)=O(E)\) and supplies the upper bounds with \(h=1\).

For the lower bounds restrict the *records* to the unit and one eigenfunction \(f\) of the first sphere's cluster. The product heat acts on that subspace of factor functions by the first sphere's heat at every time. Each candidate on the product supplies a bounded eigenprobe with the correct multipliers and a common identification. The complete product cutoff implies an upper spectral gap off constants for every listed step. This is precisely the gap used in the earlier lower review. No scalar cutoff completeness on the restricted candidate is required. Packing gives a bound \(O((1+R)^n)\) for a ball of the union support. FM rules out \(n<r\) through four and \(n\le r\) through five. The residual statement of FM is simultaneous over all finite lists, so the metric itself need not vary with the list.

For six, fix one listed step. By EC the scalar square is cyclic on the first sphere. The proof of [CF, Section 7](../dimensions_20261227/curvature_four.md) uses fourth-order pair Gram matching, the fifth-order compression, and the sixth-order equality of norms after one more propagation. The first gives the isometry on the dense factor pair span. The latter two eliminate its perpendicular error after multiplication and propagation. This argument requires only the restricted unit-preserving band identification and the words, even if other low modes remain on the atomic side. It promotes the comparison to all lengths for the scalar on the first sphere. CE then forces exponential growth, impossible in every finite Euclidean dimension. Cyclicity on the whole four-dimensional product is not used.

The check is analytic. It uses the smooth residual theorems and the two earlier mixed reviews as inputs and verifies the changes caused by projecting to active directions, including the revised path normalization and the restriction to a single factor for the lower bounds.
