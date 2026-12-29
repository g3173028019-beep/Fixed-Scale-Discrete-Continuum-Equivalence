# Active pair energies and sharp mixed thresholds on point-separating four-manifolds

## 1. Counting the measured directions

Keep the hypotheses and common mixed protocol of [FMU](five_mixed_upper.md). For a finite complete band \(V\), let
\[
  Z_\lambda=\operatorname{span}\{\Pi_\lambda(fg):f,g\in V\},
       \qquad A(E)=\sum_{1+\lambda\le E}\dim Z_\lambda .
\]
Unit products are included. This counting function uses only the stationary tensors through order four. Indeed divide away the outside heat multipliers on an eigenbasis of \(V\). The matrix of all central powers \(k\ge1\) gives the moments of the positive matrix-valued spectral measure of all pairs \(fg\) at one chosen heat time. Its restriction to positive multipliers is determined by ordinary polynomial approximation. The atom at \(e^{-t\lambda}\) is the Gram matrix of the projected pairs, hence has rank \(\dim Z_\lambda\). For a fixed band, also counting distinct active energies gives the same polynomial exponent because each rank is bounded by \(\dim\operatorname{Sym}^2 V\).

**Theorem FMA.** If \(A(E)\le C E^h\) for some positive integer \(h\), then the bounds \(n\ge rh\) through four and \(n\ge(r+1)h\) through five in FMU hold with **this** \(h\), independently of the ambient smooth dimension. The realized pair space may be proper even when the band separates every point. The upper comparisons have the same positivity, common cutoff and locality properties as FMU. If the active spectral support is finite, a line suffices through five for every finite list, by applying a single positive cubature to a sufficiently large auxiliary spectral cutoff as explained below.

### Restriction to the active high directions

Keep **all** the smooth eigenfunctions in the low cutoff \(1+\lambda<R\). Within each higher eigenspace use only an orthonormal basis of \(Z_\lambda\). This gives a reducing space for all heat times containing every band pair product. On its high directions, listed by increasing energy, one has
\[
                 \lambda_i\ge c_0(R+i^{1/h}).
\]
The low space and all upper bounds for the conditional low law still use the full manifold. For four observations the module argument of [FMU, Section 5.1](five_mixed_upper.md) now takes place in the full active pair space before restricting to its high part. This space contains all pair products, is heat invariant, and has finite energy multiplicities. Thus the algebraic argument and the fixed-degree representations go through unchanged. For five observations replace all high-high operators in FE and FMU by their compressions to the active high space and the high vectors of products of observed and arbitrary low modes by their projections onto that space. All high entries are then computed with the chosen adapted eigenbasis. Formula (FE6) is an identity of compressed matrices. Formula (FE7) requires only these entries. Whenever both inputs are observed their full product belongs to the chosen space, so the exact pair-kernel statement is unchanged.

The high-high tuple which the construction must realize is now the compression of \(M_f\) to the chosen high space, with the angular modification in (FE6). It is still obtained from the finite positive operator decomposition in FMU Section 4.1, by compressing each coefficient function to this high subspace. All norm bounds of (FE2) and (FE8) continue to hold because the high vectors are orthonormal eigenfunctions of the original smooth operator. The primary and low dimensions are at most polynomial in \(R\) by the full Weyl bound. The heat density lower estimate continues to use the complete low cutoff and the entire smooth heat tail as an upper bound for its error. The identified subspace need not be invariant under pointwise multiplication by the probes. For the fifth comparison, if \(U\) is its isometry and \(\mathcal H_R\) is this subspace, what is obtained is
\[
              U^*M_{Uf}U=\Pi_{\mathcal H_R}M_f|_{\mathcal H_R}.
\]
This is exactly what is tested between the two transported pairs.

### Rescaling the profile when the low list is larger

There is one quantitative change. The vector count \(q=m|I|\) for the five-insertion cross conditions can be \(O(R^{d/2})\) even when \(h<d/2\), so \(l_i^{1/h}\le C(R+i^{1/h})\) is no longer automatic. The following version of the path profile avoids any such restriction and works whenever \(q\) is bounded by a fixed polynomial in \(R\).

Write \(Q_0=q+1\) and \(\gamma=1/h\). Use the same lengths as FMU Section 2, but put
\[
      p_0=1,\qquad
      p_v=\epsilon_0 Q_0^{-1/2}\exp[-\alpha(v/Q_0)^\gamma]
                                     \qquad(v\ge1).
\]
Then \(\sum_{v\ge1}p_v^2\le C_\alpha\epsilon_0^2\) by integral comparison. The path recurrence is unchanged. Its cumulative drop through depth \(l_i\) is bounded by
\[
 C_\alpha \vartheta_{a,i}\epsilon_0^{-2}
                  Q_0 l_i\exp[2\alpha(l_i/Q_0)^\gamma].
\]
Now \(l_i/Q_0\le C(1+i)\), and \(Q_0 l_i\) is at most polynomial in \(R+i\). Taking \(\alpha\) sufficiently small gives (U4) exactly as before, after slightly decreasing its exponent constant. The normalized terminal coordinates have products \(F_i\) uniformly close to one by choosing \(\epsilon_0\) small. This is compatible with the five-insertion compression.

In (U6) replace \(v^\gamma\) and \((u-C_4 Q_0)_+^\gamma\) by \((v/Q_0)^\gamma\) and \(((u-C_4 Q_0)_+/Q_0)^\gamma\) respectively. Indeed the leading term is supported through \(C_3Q_0+v\), and the high-column error term still has the stronger original estimate in the positive part of \((u-v)/C_3-Q_0\). Since \(L_R\ge C_5 Q_0\), taking \(C_5\) sufficiently large again gives (U7). Only a polynomial number of slots occurs per cell, so the final rapid estimate survives. The remaining proof is that of FMU. This proves the infinite-active part of FMA. \(\square\)

### Finite active support

Choose a larger finite complete cutoff containing all the pair products. Use one finite cubature for products through degree three in that cutoff and degree four if needed for the squared pair identities. A pointwise product of two probes is already exactly a finite linear combination of modes of that cutoff, so evaluating it at the cubature nodes gives precisely that identity. For every time in the fixed finite list take on those nodes the Markov density
\[
                       1+\sum_{i\ {\rm low}} b_i(t)
                                           \phi_i(y)\phi_i(y').
\]
Choose the cutoff large enough that all such finite heat sums are strictly positive, using the positive minimum and the absolutely summable uniform tail. The sampled modes are orthonormal, the steps commute and have exactly their smooth multipliers on these modes and zero elsewhere. Pair products are exact and the observed multiplier compressions follow from the cubature. Thus the finite list of nodes, spaced anywhere along a line with fixed separation, suffices through five, including all mixed gaps.

If the entire lattice is desired, repeat this same finite law in every cell of \(\mathbb Z\) and use the tensor product of each of its steps with the same sharply biased positive semidefinite mean motion of FE. The nonconstant spectrum of the latter can be kept strictly below every observed threshold. The observed modes are independent of the cell, giving all the same correlations. The placement and common probability floor follow as in FE.

## 2. A sharp example with full four-dimensional differential rank

**Theorem FM4.** There are smooth metrics on \(S^2\times S^2\) and complete bands jointly embedding that four-manifold, for which the least Euclidean dimension of a bounded-jump realization at any fixed spacing is
\[
 \begin{array}{c|c}
 \text{number of insertions allowed}&\text{minimum for a common list of rank }r\\ \hline
             \text{through four}& r\\
             \text{through five}& r+1\\
             \text{through six}& \text{no finite dimension}.
 \end{array}
\]
These are the same metric and band for **every** nonempty finite list of positive times. The dependence on \(r\) concerns the mixed protocol. The lattice and its steps can depend on the list.

**Proof.** Start with two unit round two-spheres. On each take a sufficiently small smooth metric perturbation so the first three positive eigenvalues remain in \((1.8,2.2)\) and the next is above 5. The combined eigenspace of this first cluster still embeds the sphere. Indeed the isolated spectral cluster projection applied to the three round coordinate functions gives a basis converging in \(C^1\) to those functions, by continuity of finite isolated spectral projections and elliptic regularity. Embeddings of a compact manifold are open in \(C^1\): a finite cover by coordinate patches gives local injectivity with a uniform lower bound under small perturbations, and pairs outside a neighborhood of the diagonal remain separated by compactness. Any change of basis of the cluster preserves embedding. The asserted open neighborhood is nonempty since the round energies of the first two clusters are 2 and 6.

Choose the first perturbed metric also in the residual sets of [FM](five_mixed_lower.md), [EC](../dimensions_20261227/generic_cyclicity.md) and [CP–CE](../dimensions_20261227/curvature_surface.md). The second sphere may be round, or any metric in this open neighborhood. Take the product metric and the complete cutoff \(\Lambda=3\). The first mixed energy is above \(3.6\). Thus the nonconstant part of the complete band consists exactly of the two pulled-back three-dimensional clusters. Their joint evaluation embeds the four-manifold, and its differential has rank four everywhere.

A pair product within one cluster is a function on one sphere. Its spectral support lies entirely in that factor's energy list. A cross product of two eigenbasis elements from opposite clusters is itself a single eigenfunction of the sum Laplacian. The number of active energies up to \(E\) is therefore \(O(E)\) by the two surface Weyl bounds and the fixed finite number of cross terms. Multiplicity of the full product spectrum cannot increase the dimension contributed per energy beyond the fixed pair count. Hence \(A(E)=O(E)\), so FMA gives the stated upper bounds with \(h=1\).

For the lower bounds observe just the unit and one first-cluster eigenfunction of the first sphere. Their entire mixed records on the product agree with the records on that factor alone, by product measure and invariance under every heat step. Any full-band comparison on the product has a bounded image of that probe with the correct eigenvalues and a gap on the orthogonal complement of the constants for each step. The scalar theorem FM on the first factor gives respectively \(n\ge r\) and \(n\ge r+1\).

At order six retain a single step and the same scalar probe. Its square is cyclic on the first sphere by EC. The six-insertion conclusion of [CF, Section 7](../dimensions_20261227/curvature_four.md) upgrades the scalar comparison on that sphere to the full positive-gap protocol. Then CE forces exponential support growth even from this scalar, contradicting Euclidean packing in every finite dimension. It is enough to have cyclicity on the first sphere. No cyclicity of that scalar on the product has been assumed. \(\square\)

The same proof supplies a point-separating example in every smooth dimension \(d\ge2\). Append near-round two-spheres and, if needed, one circle scaled to first energy 2. The unit, cluster bounds and cutoff are unchanged, and cross products between distinct factors still contribute only finitely many energies. The count \(A(E)=O(E)\) is preserved. No generic assertion about arbitrary metrics on these products follows from this example.
