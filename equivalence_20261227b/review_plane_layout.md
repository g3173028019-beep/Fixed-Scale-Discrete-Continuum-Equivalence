# Independent review of the planar five-insertion construction

**Finding.** I found no blocking defect in [FP](five_max_plane.md), including the superexponential scales, annular overlap and the common probability construction. With [F5](five_lower.md) this gives generic minimum two for five insertions in dimensions \(d\ge2\), in the stated complete-band comparison. The upper proof uses [FE](five_max.md) for the conditional probabilities, mean motion and the final order-five comparison.

## 1. The equivariant banding lemma

Fixing the first \(q\) rows leaves \(O(N-q)\) with dimension \((N-q)(N-q-1)/2\), precisely the number of prescribed lower-triangular zeros. The elementary chain model in P1 really has one orbit. At stage \(j\) the earlier rows through \(j+q-1\) have been determined up to signs. The portion of \(Bu_j\) orthogonal to them is \(\pm v_{j+q}\), so the missing row is fixed up to sign. For the skew tangent \(X\) on the unfixed rows, the leading variable in equation \(i>j+q\) is \(X_{i,j+q}\). Each of \(X_{i,j-q},X_{i-q,j},X_{i+q,j}\) has smaller column index in the lower triangle or is absent. The derivative is invertible. The model with \(N-q=1\) has zero equations and is immediate.

In the interior of the homotopy, varying the symmetric perturbation \(Z\) covers every listed matrix entry, so a regular parameter follows by projecting the regular zero locus to the parameter space and applying Sard's theorem. At the initial endpoint regularity in the frame variables alone gives transversality to the endpoint. The assumed absence of final zeros gives a compact one-dimensional zero manifold with just the initial orbit as boundary. The free sign quotient is still a compact one-dimensional manifold. A single boundary point is impossible. No orientation or simplicity of eigenvalues is required.

## 2. Path inverse and the prescribed inputs

For a path of length \(l\), subtract the kernel vector with the same terminal coordinate. Each of the other coordinates is the sum of at most \(l\) successive edge errors. Summing the squared Cauchy–Schwarz bounds gives \(l^2\) times the form, sufficient for the nonzero spectral gap \(g=L_*^{-2}\). The normalized end value at depth \(l_j\) is exactly \((D+l_j)^{-1/2}\). Thus the derivative of the selected small block with respect to \(A\) is the identity. Both derivative terms involving \(W'(0)\) vanish since \(L_0J_0=0\).

The complex resolvent argument has dimension-free margins provided \(\log(2+L_*)=o(E)\) uniformly. Indeed the ratio of perturbation norm to gap on \(\|A\|\le2r_E\) is at most
\[
             2(D+L_*)L_*^2 e^{-\tau E/6}
                \le \exp\big(-(1/6-1/32)\tau E+o(E)\big).
\]
The projection and inverse square root are then holomorphic by their norm-convergent series. The complex extension uses transpose throughout, preserving symmetry and analyticity. The quadratic Taylor remainder from the ball estimate costs \(O(\|A\|^2/r_E^2)\). The derivative estimate on a scalar disk of radius \(\chi_E\) about any point of norm at most \(2\chi_E\) costs \(O(\chi_E/r_E^2)=O(e^{\tau-\tau E/6})\). This gives the asserted contraction and smooth local inverse, with sign equivariance by uniqueness. The rest of the spectrum remains positive by the gap perturbation estimate, while the selected block is positive for nonnegative input \(T\).

In (P6), the smallest unperturbed terminal singular value is at least \((1+L_*/D)^{-1/2}\), which tends uniformly to 1 under the same scale hypothesis. The change at the inverse solution is \(O(\chi_E/r_E)\). Each occurrence of the perturbation shifts path indices by at most \(q\), while the unperturbed resolvent and kernel inclusion preserve them. Products in the inverse square root add both degrees and bandwidth bounds. Together with the first \(q\)-row concentration of the prescribed vectors this justifies the support and norm estimates of (P7).

## 3. Staggered orthogonal layers

Condition (P8) persists at the start of each QR column because earlier columns only use smaller cutoff rows. For \(r>c\) with \(r\le s+Bc\), the elimination time lies between \(2c+1\) and \(s+(B+1)c\), below \(l_c\). A weak reversal of order between columns \(c<c'\) requires \(r'-r\ge(B+2)(c'-c)\), hence disjoint pairs. After time \(l_j\) the \(j\)-th coordinate is isolated up to sign. It is therefore valid to restrict the orthogonal frame at variable depth to just the surviving paths.

Writing \(P_v\) for deletion of coordinates absent at depth \(v\), the full-frame expression for the off-level coupling is proportional to \(P_v R_v R_{v-1}^{\mathsf T} P_{v-1}^{\mathsf T}=P_v G_v P_{v-1}^{\mathsf T}\). Isolation of absent coordinates justifies replacing the actual restrictions by this expression. The lone ending coordinate with a different diagonal value is already isolated too. The perturbation couples only the isolated endpoints with index distance at most \(q\), hence with depth distance at most \((B+2)q\). For a degree-\(b\) term on the prescribed family, \(j\le(b+1)q\) before conjugation and the terminal column supports grow by at most one per level. Consequently \(u\le s+Bj+v,\ v\le s+(B+2)j+2\), as required in (P9).

## 4. Scale selection and terminal compressions

The first bridge from powers of \(R\) to \(E_C=e^{\sqrt R}\) satisfies \(E_C>E_{C-1}^{A_*}\) for large \(R\) since \(C,A_*\) are fixed. If \(E_{j+1}\ge E_j^{A_*}\), then \(\sqrt{E_{j+1}}\ge A_*\sqrt{E_j}\) uniformly, giving the inductive bridge at \(j+C\). In particular for fixed \(0\le a\le C\) one has \(\log E_{j+a}\le\sqrt{E_j}\), and
\[
       \frac{E_{j+1}^{d/2+1}}{\log E_{j+C+2}}
           \le E_{j+1}^{d/2+1-A_*/2}\longrightarrow0
\]
uniformly in \(j\). This gives small analytic perturbations on whole overlapping groups of at most \(2T\) blocks while keeping the primary dimension polynomial in \(R\).

An important distinction from the original dyadic construction is that \(H_j\) has no asserted polynomial dimension bound in \(E_j\). For the rapid tails, sum the squared coefficient bounds over dyadic shells of the **actual** higher energy \(u\). The number of pairs up through each shell is \(O(u^d)\), even when the entire earlier input space below \(E_{k-1}\) is used. For shifted energy \(u\ge E_k\), that earlier space has shifted energies below \(u/2\), so (FE2) supplies any inverse power of \(u\). The resulting Hilbert–Schmidt bound is rapid in \(E_k\), and stays so after multiplication by bounded scalar factors entry by entry. For the prescribed vectors one uses the same argument with a fixed low input index, uniformly over indices below \(R\) on the later blocks. Their \(H_0\) part vanishes for unobserved low inputs. The observed products are fixed smooth functions. This proves the needed uniformity of (FE8) without a spurious factor of \(E_{j+1}\).

For a group, \(P_0\) is the terminal block of the isometry before the terminal changes, including the initial orthogonal choice \(U\). The matrices \(H_\alpha\) represent the desired forms by congruence, with sum \((1-\delta/4)P_0^{-\mathsf T}P_0^{-1}\le I\) for large \(R\). The surplus is positive. Interleaving upper-triangular factors gives the required first \(Bi\) support for column \(i\), including for singular factors by adaptation to successive spans. The allowance in the multiplier alphabet is sufficient since
\[
    (1+2\delta)(1-\delta)(1-\delta/4)-(1+\delta/4)
                 =\delta/2-9\delta^2/4+\delta^3/2>0.
\]
The two scalar factors cancel in the weighted compression. No inverse terminal block is applied to the heat eigenvectors themselves, which preserves the intertwining.

For a near pair, the operator \(M\) in (P13) has norm at most \((1+o(1))^2/2\). The positive block Gram matrix with off-diagonal block \(M\) gives an isometry on each side after alternating the column order. In the common adapted output basis, every column \(i\) on either side is supported through row \(2i\). Truncating the shorter side to twice its dimension therefore loses no overlap, even for very unequal dimensions. The sum-difference rotation with opposite diagonal values produces exactly the off-diagonal matrix \(\omega\kappa P_j^{\mathsf T} M P_k\). The ordinary Gram cost is \(\omega\) per input, independent of the two widths.

## 5. Distant blocks and simultaneous costs

For tag \(k\ge C+2\) the last participating lower block is \(k-C-2\). Its upper shifted energy endpoint is \(E_{k-C-1}\), so the whole lower input count is at most \(C' E_{k-C-1}^{d/2}\). On the other hand
\[
         \log E_k=\sqrt{E_{k-C}}\ge E_{k-C-1}^{A_*/2}.
\]
This proves (P14), with room to spare for every fixed dimension. The block-diagonal terminal inverse on the lower side has norm the maximum of its component norms. Its use in (P13) therefore incurs no count factor. Each lower device has offset zero and width \(N_j\le C'E_{j+1}^{d/2}\), so the perturbation estimate uses its own \(o(E_j)\) logarithmic length. Row concatenation is a subsequent translation by at most \(N_{\rm low}\). Charging this translation to the length of a fixed lower device would not have been justified. The specified construction keeps it separate.

The upper offset is \(s=N_{\rm low}\) and \(N'=N+s\). Both \(\log E_{k+1}\le \sqrt{E_k}\) and \(s=O(\log E_k)\) give \(\log(2+s+N')=o(E_k)\) uniformly. The first \(s\) rows of the upper isometry carry the whole rectangular matrix \(M\), and the auxiliary triangular factor of \(I-M^{\mathsf T}M\) uses at most the next \(i\) positions for column \(i\). Thus (P8) holds. At depth zero these first \(s\) rows are in exact one-to-one correspondence with the lower concatenation. The same interval offsets at all lower depths ensure that endpoint and interlevel couplings retain their displacement bound. Omitting ended paths without closing their vacant positions is essential and is explicitly respected.

The Gram cost of nonadjacent near interactions is rapidly small uniformly at each block. For the combined distant interactions each lower input is charged once for the given upper tag and probe, regardless of the number of other lower inputs in that same interaction. The sum over higher tags is uniformly small because \(E_{k+1}\ge E_k^{A_*}\). The same input, acting as an upper member, is charged at most one combined interaction per probe. The adjacent contributions have at most \(2m\) incidences of cost at most \(\delta/(8m)\). Together with the group cost \(1-\delta\), this leaves at least \(\delta/2\) in each diagonal Gram slot for the filler. No inverse multiplier is used in the Gram calculation.

## 6. Geometry and overlap of different scales

The two-dimensional placement needs four separate bounds.

1. Every within-device edge has row and depth displacement at most \((B+2)q\). The tile side \((B+3)(q+1)\) is strictly larger, so each floor coordinate in (P15) moves by at most one. Every terminal rotation joins slots of identical row and depth. Conjugating by these rotations therefore leaves the cell displacement bound unchanged.
2. At a fixed row and depth there is one slot in a group or filler, at most two in a near pair, and at most two in a combined interaction. In the last case all lower row intervals are disjoint, and a single upper device can overlap each of them. This remains a two-slot bound even if the tag contains a very large number of lower blocks. One summand contributes at most \(2L_R^2\) slots to a tile.
3. The number of summands with a fixed tag is bounded independently of \(R\) and the tag. For a near pair the tag is its **lower** block, leaving at most \((C+1)m\) such summands. For a combined summand it is the **upper** block, giving at most \(m\). Fillers contribute one. Group supports have length at most \(2T\) and their prescribed starting intervals have bounded overlap. Empty blocks, if discarded, cannot make arbitrarily many groups start at one participating block, because all such groups must contain it.
4. At tag \(j\) the worst upper endpoint of a near pair occurs at \(k=j+C+1\), giving \(E_{j+C+2}\) as its exclusive shifted energy bound. Group, filler and combined dimensions obey the same coarser bound. Formula (P3) and the offset estimate therefore place every such tile within
\[
            a_j\le \|x\|_\infty\le C' E_{j+C+2}^{d/2+1}.
\]
The lower inequality holds because the row coordinate only increases from the tag. To test separation of two annuli write \(D_j=E_{j+C+2}\). Then
\[
      a_{j+2C+3}\ \ge\ \log E_{j+2C+3}
          =\sqrt{E_{j+C+3}}\ \ge\ D_j^{A_*/2}
          > C' D_j^{d/2+1}.
\]
The final strict inequality is uniform once \(R\) is large since \(D_j\ge R\) and \(A_*/2>d/2+1\). Thus coincident tags have index diameter at most \(2C+2\), giving at most \(2C+3\) different tags at every cell. This bound allows the substantial intersections of nearby annuli. An assumption of pairwise disjointness for successive tags would have been false.

It follows that the total number of slots per cell is \(O(L_R^2)=O((1+q)^2)\), which is polynomial in \(R\). The origin is excluded by \(a_j\ge1\). Keeping all higher coordinates zero for the secondary arrays in \(n>2\) is compatible with the full-lattice mean chain.

## 7. Spatial masses and the final comparison

Every degree-\(b\) contribution on the prescribed family has unscaled norm at most \(2e^{-\tau E b/4}\|z'\|\) by (P7). The restriction \(z'\) includes the input weights before selecting the frame, as required by Lemma P1. Its row and depth support from (P9), divided by \(L_R\), has radius \(O(1+\log E_j+b)\) at tag \(j\), since \(q/L_R\le1\). The only nonzero offset and the lower concatenation length are both \(O(\log E_j)\). On combined lower blocks, taking the direct sum of degree-\(b\) terms gives the same norm bound with \(E\) replaced by \(R\) and the whole weighted input norm. No sum of operator norms over a growing lower list is necessary. The terminal rotations preserve the norm inside each cell.

By (FE5), division by the stationary square root thus costs \(C E_j^{C'} e^{C'b}\). The input norm is rapidly small in the tag energy on groups, fillers and near pairs by (FE8). On the combined lower side the unweighted restriction may include fixed low indices, but the single scalar \(\sqrt{\omega}\) already gives arbitrary inverse powers of the upper tag energy. The resulting geometric series has ratio at most \(\exp(C'-\tau R/4)\), uniformly bounded away from 1 for large \(R\). The proved bound on overlapping tags and summands now gives (P18). This bound concerns the norm of the full cell vector, sufficient for the covariance correction in FE §7.

All primary quantities remain polynomial in \(R\) since the primary angles finish within \(W<C\) blocks. The secondary operator has norm at most \(5\eta\), and only the polynomial number of labels per cell enters the density estimate. The final conditional-outcome count can be much larger, but is finite and uniform over cells after the single choice of \(R\). The checked hypotheses of [FE §§7–8](review_five_max.md) are therefore met. The argument concerns one prescribed positive time and a fixed spacing. It does not give a common family of discrete semigroup operators on the hidden channels, and it has no six-insertion conclusion of existence.

This review was analytic. It checks the finite-dimensional constructions and the uniform estimates over the infinite list of energy scales without relying on a numerical approximation to that list.
