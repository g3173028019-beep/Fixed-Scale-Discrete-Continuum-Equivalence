# An exact three-coordinate comparison with unbounded shell ranks

The bounded shell ranks in [RD](focus_rank_dilation.md) can be replaced by two quantitative conditions on the remainder. A singular direction joining two shells can be charged a cube of side proportional to the larger energy. An individual matrix entry costs just one pair of slots. Both charges can be used at once. This gives an extension even with the full finite-offset background of [FU](focus_rank_upper_fibres.md).

The conclusion is exact for all strictly positive mixed gaps. The discarded tail of a finite-rank approximation must appear in the final multiplier, and the construction below includes it. The conditions are sufficient. They leave the unrestricted two-clock question open.

## 1. The test on measured multipliers

Let \(Y\) be a closed connected smooth four-manifold with probability volume, \(L\) its nonnegative Laplacian, and \(1,f_1,\ldots,f_m\) a real orthonormal eigenbasis of a complete finite band \(V\) through \(\Lambda\), with \(m\ge1\). With \(\Pi_\lambda=\mathbf1_{\{\lambda\}}(L)\), form
\[
 \mathcal H=\bigoplus_\lambda Z_\lambda,\qquad
 Z_\lambda=\operatorname{span}\{\Pi_\lambda(uv): u,v\in V\},
 \qquad A^p=\Pi_{\mathcal H}M_{f_p}|_{\mathcal H}.
\]
These operators and the energies on the measured subspace are determined by the pair Gram and fifth insertion at one fixed heat time. No identification of spatial points is used.

The simplest version takes the dyadic shells
\[
       H_j=\mathbf1_{\{E_j\le1+L<2E_j\}}\mathcal H,\qquad E_j=2^j,
\]
and \(D^p=0\), or arbitrary uniformly bounded real diagonal \(D^p\) in a common energy eigenbasis. More generally use the finite-offset convention (U1) of FU. Apart from finitely many exceptions, split \(\mathcal H\) into orthogonal finite-dimensional fibres on which \(L=\nu_i I+\Delta_{t(i)}\), for a finite list of diagonal offsets with minimum zero in each type. Group entire fibres by \(E_j\le1+\nu_i<2E_j\). Each \(D^p\) can be any uniformly bounded real symmetric matrix within each fibre, with no couplings between fibres. In either version \(\dim H_j=O(E_j^2)\) and all its shifted energies are between \(E_j\) and \(2E_j+C_\Delta\).

Use one eigenbasis adapted to this decomposition. On all sufficiently high shells suppose there is a decomposition of real symmetric tuples
\[
                         A^p=D^p+B^p+Y^p+Z^p                 \tag{ED1}
\]
where \(Z^p\) denotes an operator and \(Z_\lambda\) above denotes a spectral subspace. The following conditions are imposed on the high-high restriction.

1. There are \(W_j\subset H_j\) of uniformly bounded dimension with
\[
                B^p_{jk}=\Pi_{W_j} B^p_{jk}\Pi_{W_k}.
\]
2. The operators \(Y^p\) are unrestricted in shell distance. Count their **singular values by blocks**, including the diagonal blocks. For \(Z^p\) allow only \(|j-k|\le1\), and count individual entries in the specified basis. Require for all \(t\ge0\)
\[
 \begin{split}
 &\sum_{\substack{p,\ j\le k,\ l\ge1\\
                 s_l(Y^p_{jk})>e^{-t}}} E_k^3
        +\#\{(p,i,i'):i\le i',\ |Z^p_{ii'}|>e^{-t}\}\\
 &\hspace{38mm}\le C(1+t)^3 .                                \tag{ED2}
 \end{split}
\]
Here \(s_l\) are ordinary matrix singular values. A fixed ordering of all high eigenvectors is used for the triangular entry list. There is no dependence of the test on the auxiliary cutoff eventually used in the construction.

**Theorem ED.** Under (ED1)–(ED2), at any fixed finite list of positive heat times of rational rank two and for any \(a>0\), all mixed stationary words through five insertions at strictly positive gaps have a common reversible positive semidefinite realization on the full \(a\mathbb Z^3\). It has one stationary probability with strictly positive masses, one band isometry with finite-image labels, the entire specified cutoff at each time, bounded jumps, positive loops and nearest-neighbor entries and a positive floor on the nonzero entries. Global commutation on the hidden space is not required.

A direct special case is an arbitrary shellwise diagonal background and a bounded-rank incoming part, plus **unbounded-rank** tridiagonal shell matrices whose individual entries, in decreasing absolute order over the whole high region, are at most \(C e^{-c l^{1/3}}\). The extra matrices can connect distinct energies with arbitrary gaps inside the allowed shell pairs. Section 5 gives a basis-independent singular value test for the near blocks of \(A-D\), requiring no entry ordering there.

## 2. Consequences of the count and preparation of the main arrays

Write \(a_\xi>0\) for a nonzero singular value or absolute entry counted in (ED2), and \(v_\xi\) for its charge \(E_k^3\) or \(1\). Then
\[
      \sum_\xi v_\xi a_\xi<\infty,\qquad
      s_1(Y^p_{jk})\le C_1 e^{-c_1 E_k}\quad(j\le k).          \tag{ED3}
\]
For the sum, partition the values at most one into the intervals \((e^{-h-1},e^{-h}]\), using (ED2) at \(h+1\). The finitely many larger ones have finite sizes. For the second bound one nonzero term forces \(E_k^3\le C(1+t)^3\) for every \(t\) with \(e^{-t}<s_1\). Thus \(Y^p,Z^p\) are sums of absolutely summable rank-one terms and their transposes, and their joint norm on shells \(j,k\ge J\) tends to zero as \(J\to\infty\). In particular \(B^p\) is bounded.

Use the two auxiliary times \(\sigma_a\) of RD, so that every listed time is \(2\sum_a k_a\sigma_a\), \(k_a\ge0\) integral. Take the primary taper and low spectral subspace of [FE](five_max.md) as adapted in FU §3, with dyadic cutoff \(R=2^J\). Low exceptions precede all retained high fibres. The finite initial region on which (ED1) was unspecified can be assigned to \(B\) for its cross entries with high shells. Enlarge each \(W_j\) by the projection of these finitely many columns, increasing its dimension by at most a fixed constant. Terms \(Y,Z\) can be taken zero at such crossings.

The secondary target on \(H=\bigoplus_{j\ge J}H_j\) has blocks
\[
        \chi_{jk} A^p_{jk},\qquad
        \chi_{jk}=\frac{1-\cos\theta_j\cos\theta_k}
                          {\sin\theta_j\sin\theta_k}.
\]
The factors are symmetric, uniformly bounded, equal one on diagonal blocks and as close to one on neighbors as desired by a sufficiently gradual taper. As in FU, use the full low heat-density approximation, the root primary correction and the true prescribed secondary vectors \(z=z_{pi}\) from (FE7) on the active low modes. Inactive low modes are given their true primary entries and no secondary cross entries. Uniformly in this list,
\[
 \|\Pi_{H_j}z\|\le C_A E_j^{-A},\qquad
 \|\Pi_{H_j\ominus W_j}z\|\le C e^{-c E_j}
              \quad(j\ge J,\ A>0).                            \tag{ED4}
\]
The first bound is (U5) of FU by smooth products and commutator decay at separated energies. For the second, observed inputs come from the finite initial region whose columns were included. At unobserved low inputs the residual vanishes on the first high block by (FE7). In all later blocks the shell distance from each low input is at least two. Thus \(D,Z\) contribute zero, the \(B\)-column lies in \(W_j\), and the remaining \(Y\)-column has exponentially small norm by (ED3). The bounded masks preserve the estimate.

Apply the main groups and partner correction of FU §§2–5 to the tuple \(D+B\), keeping the **original** low and primary equations for \(A\). The following details justify this use despite the change in high-high entries.

* The only input to the uniform positivity margin in FU §2 is proximity to a genuine compression of the smooth multipliers. Each compression of \(D+B\) on the retained high space differs from that of \(A\) by at most \(\max_p\| (Y^p+Z^p)|_{H\to H}\|=o(1)\), with the latter notation denoting high-high compression. First choose the fibre approximation and terminal inverse errors to consume less than half the strict margin in FU, then take \(R\) sufficiently large. This covers the polar replacement on the common terminals and the background on its orthogonal complement. In the case \(D=0\) the same margin follows directly by compression and the small perturbation argument of FU §2.
* On nonneighboring blocks, \(B^p_{jk}=A^p_{jk}-Y^p_{jk}\) has rapid separated-energy decay by (FE2) and (ED3). This is the norm estimate needed by the partner merging of [RD §§4–6](focus_rank_dilation.md). On neighboring blocks boundedness suffices by the gradual taper and overlapping groups. Constant fibre corrections have no cross-shell terms.
* For localization in all the main, partner and finite-template copies, use the existing seed spaces of FU on the \(W_j\) part of (ED4). On the complementary part use just the norm bound of the isometry or of a weighted copy. The error in every slot is \(O(e^{-cE_j})\), multiplied in a merged partner slot by its group amplitude. The spatial bound from (RD7) is \(O(1+j+k_0+E_j)\) before final coarsening, with \(k_0\) the least present partner, or zero for single-shell copies. The partner amplitude decreases faster than every power of \(E_{k_0}\) when \(k_0>j+1\). Thus the same fixed coarsening used for (RD5), enlarged if necessary, gives (FE14). No bound on a normalized small singular vector in a smooth function norm enters this argument.

For clarity, stop just before the final Gram filler of FU. The overlapping groups have Gram cost \(1-\delta\), partner copies at most \(\delta/2\) per shell, and the finite-template correction to the fibre matrices costs \(\delta/4\). Their sum is scalar on each shell. The current compression is exactly \(\chi_{jk}(D^p_{jk}+B^p_{jk})\), and the unspent diagonal Gram cost is at least \(\delta/4\) at each input. Here \(\delta\) is the fixed slack of FE. The operators representing the true fifth insertion act within cells, with the finite positive operator alphabet (RD4).

## 3. Independent arrays for the residual singular directions and entries

Fix \(\kappa>0\) such that all signed coordinate tuples \(\pm\kappa e_p\) are in the convex body of the observed tuple. Each term below uses just these tuples at its active cells, with zero also allowed. A real symmetric matrix of norm at most \(\kappa\) in one probe coordinate has the two effects \((I\pm D_p/\kappa)/2\).

**One singular direction.** For \(j<k\), a singular term of \(\chi_{jk}Y^p_{jk}\) is \(\lambda u v^*\) with \(\|u\|=\|v\|=1\) and \(|\lambda|=\chi_{jk} a_\xi\). Include its transpose. Take one new [RD §3](focus_rank_dilation.md) array on each of \(H_j,H_k\), with the prescribed seed respectively \(u,v\), and terminal right inverse vectors \(c_u,c_v\) of norms at most \(1+\epsilon_1\). Namely, if \(R_j'\) is the restriction of its unscaled isometry to the terminal slots then \(R_j'^*c_u=u\). Include supplementary seeds spanning each repeated energy if needed, by using its \(l\)-th coordinate at every energy having one, one seed per \(l\). Their number is bounded by \(\dim\operatorname{Sym}^2 V\). The normalization \(F^{-2}\) seed of RD is used for the requested direction. The new arrays use the actual energies in the shells, which still satisfy the counting and lower energy bounds of FS. The terminal right inverse is unaffected by bounded offsets.

Give both arrays amplitude \(\sqrt{b_\xi}\) with
\[
              b_\xi=(1+\epsilon_1)^2|\lambda|/\kappa .
\]
Place their terminal slots together and use the symmetric off-diagonal block with rectangle \((\lambda/b_\xi)c_u c_v^*\). Its norm is at most \(\kappa\), and its compression is the desired singular term and transpose. It uses Gram \(b_\xi I\) on each participating shell. For \(j=k\) use the signed eigenvector expansion of the symmetric block. For the term \(\lambda uu^*\) one array suffices with terminal operator \((\lambda/b_\xi)c_uc_u^*\), and Gram \(b_\xi I\) on that shell.

A constant times \(E_k\) is sufficient for the raw side of a cube containing the entire new piece. Use the unmerged single-shell version of (RD7), with the tag \(Mj\) replaced by zero and one dummy partner at zero. The first terminal rows then occupy one common tile after division by \(M\). All displacements and site multiplicities are bounded independently of the block and singular index. The two sides may use distinct slots at coincident positions. No edge between different such pieces is required by any high motion.

**One entry.** For the \((i,i')\) term of \(\chi_{jk}Z^p_{ii'}\) write \(\lambda=\chi_{jk} Z^p_{ii'}\). At one location put one slot for input \(i\) and, when distinct, one for \(i'\), each scaled by \(\sqrt{b_\xi}\) with \(b_\xi=|\lambda|/\kappa\). Give each the scalar heat actions at its own energy. Use the symmetric off-diagonal moment \(\lambda/b_\xi\), or the same scalar on the diagonal for a repeated input. The result has exactly that entry and its transpose, with Gram cost \(b_\xi\) on each involved input. This contribution needs one location regardless of the energies.

The coefficients \(\chi_{jk}\) are bounded independently of \(R\), so all \(b_\xi\le C a_\xi\). By (ED3) the sum of the new Gram costs over terms with both indices high is \(o(1)\) as \(J\to\infty\). Choose \(J\) sufficiently large to spend at most \(\delta/8\) at every input. The remaining Gram deficit is diagonal with entries \(\xi_i\in[\delta/8,1]\), potentially different at every spectral coordinate. On each shell use one further ordinary FS array, with zero moments, applying the diagonal weights \(\sqrt{\xi_i}\) to the inputs. Its heat action remains intertwined. Use as seeds a basis of \(\operatorname{diag}(\sqrt{\xi_i})W_j\) with the same supplementary energy seeds. Their number is bounded independently of \(R,j\). The second estimate of (ED4) is preserved as a distance estimate to that weighted space, by contraction. Thus (RD5) and the error estimate in §2 give (FE14) on the filler as well. The exact total Gram is now \(I_H\). In particular, the use of individual matrix entries does not incur a second full shell of diagonal slots at their remote locations.

## 4. Packing all the pieces without losing the stationary mass bound

Set
\[
                 t_\xi=1+\log^+(1/a_\xi).
\]
A piece is either a pair of singular-direction arrays, a single eigenvector array, or an entry as above. Give it a dyadic integer side \(l_\xi\) large enough for its cube. For a singular term take \(l_\xi\le C E_k\), using the larger index, and for an entry take a fixed side. It follows from (ED2), with the threshold increased by one for strict inequalities, that
\[
              \sum_{\{t_\xi\le t\}}l_\xi^3\le C'(1+t)^3.        \tag{ED5}
\]
We give the placement argument since a bound on the sum of volumes alone would not control the jumps within each array after arbitrary enumeration.

For every integer \(h\ge0\) take the pieces with \(2^h\le t_\xi<2^{h+1}\). Their cubes have total volume at most \(C''2^{3h}\). Choose a fixed power of two \(M_0\) with \(M_0^3>C''\) and assign the group a cube of side \(M_0 2^h\), translated by \(M_0 2^h\) on the first axis and otherwise in the nonnegative octant. The group cubes are disjoint as half-open cubes. Pack their pieces in order of decreasing dyadic side, always using a free aligned subcube of that side. Previously used cubes are unions of aligned subcubes of the current size. The volume bound guarantees a free one at every stage. These are translations of the original pieces by integer vectors. Thus the raw radius of every new slot is \(O(t_\xi)\), with uniform bounded displacement and multiplicity. This array can share sites with the main FU array in different slots.

Apply one last common integer coarsening and translate one cell in the first direction to avoid zero, as in RD §6. Each cell then contains boundedly many slots independent of \(R\), and all the auxiliary high motions stay within equal or neighboring cells. For any prescribed secondary vector \(z\), its amplitude in one piece is bounded by
\[
                 C\sqrt{a_\xi}\,\|z\|
                       \le C' e^{-t_\xi/2}\|z\|.
\]
The constant absorbs finitely many terms exceeding one. This bound uses only the unscaled isometries or scalar inputs, so it does not require \(z\) to be in the seed span of a singular-direction array. The inverse square root of the FE cell mass costs at most \(C e^{C_2 t_\xi/J_0}\) for final coarsening \(J_0\). Taking \(J_0>4C_2\) and using \(\|z\|=O_A(R^{-A})\) gives (FE14) uniformly, including the bounded multiplicity in each cell. All new motions have norm at most \(C e^{-cR}\), because the smallest shifted energy of any input is at least \(R\).

The full compression has now been constructed by absolutely convergent residual sums and the main groups. It equals \(\chi_{jk} A^p_{jk}\) exactly. The covariance completion in RD §6 applies to the direct sum of the cell effects. The original low and primary prescriptions give the correct pair identity, and the resulting common isometry of \(\mathcal H\) compresses each measured multiplier to \(A^p\). The auxiliary kernels are reversible with positive eigenvalue cutoff and the common positive floor by the heat-density margin and exponentially small high norms of FE. For each listed time \(2\sum_a k_a\sigma_a\) take \(D_0^*D_0\), where \(D_0\) is an ordered product of \(k_a\) copies of the two auxiliary kernels. This preserves the strict cutoff on the common complement, all mixed-gap identities and positivity in quadratic form, exactly as in RD. The usual enumeration of the common finite conditional labels in the first coordinate gives the entire lattice with the prescribed spacing. This proves ED. \(\square\)

## 5. A singular value criterion on near shell pairs

**Corollary ED-S.** In the same setting suppose that on sufficiently high shells the spaces
\[
             \sum_{p,\ |j-k|\ge2}\operatorname{ran} A^p_{jk}
\]
have uniformly bounded dimension at each \(j\), summing over high \(k\) only. The case of zero such entries is allowed. For \(j\le k\le j+1\) set \(T^p_{jk}=A^p_{jk}-D^p_{jk}\). Fix an integer \(L_0\ge0\) and positive numbers \(\theta_l\) with \(\sum_{l\ge1}\theta_l^{-3}<\infty\). It suffices that
\[
   s_{L_0+l}(T^p_{jk})
       \le C\exp\!\left[-c E_k\min\{\theta_l,E_k^{1/3}\}\right]
          \qquad(l\ge1).                                     \tag{ED6}
\]
The proof needs no monotonicity of the sequence \(\theta_l\). For example one may take
\[
                \theta_l=\big(l\log^{1+\epsilon}(2+l)\big)^{1/3}
                            \qquad(\epsilon>0).
\]
In (ED6) only the first \(L_0\) singular values per near block are unconstrained. There is no rank cap on the remainder. The condition applies in particular when entire shells are allowed diagonal heat-coordinate backgrounds and the remaining near-shell blocks have full rank.

**Proof.** Put all far blocks and the first \(L_0\) singular terms of each near block in \(B\), using signed eigenvectors on a diagonal block and transposes on the opposite rectangles. For a fixed \(j\) the near blocks add at most \(3m L_0\) directions to the range from the far blocks. Of the other singular terms, put those with \(\theta_l<E_k^{1/3}\) in \(Y\). For fixed \(l\), a term counted in (ED2) then requires \(E_k\le C'(1+t)/\theta_l\). Since \(E_k\) is dyadic and there are at most two near pairs per \(k\) for each probe, the total charge at this \(l\) is at most \(C''(1+t)^3\theta_l^{-3}\). Summing gives the required bound.

Put the remaining matrix in \(Z\) on each block. Its operator norm is at most \(C e^{-c E_k^{4/3}}\), since it is made of a sublist of orthogonal singular terms satisfying that bound. Every single entry is bounded by the same quantity. There are at most \(O(E_k^4)\) possible entries at fixed \(k\). Summing over \(E_k^{4/3}\le C'(1+t)\) gives \(O((1+t)^3)\), as required. This proves the corollary. \(\square\)

**A sparse version.** A different sufficient hypothesis for the near remainder \(Z\) is that at larger shell scale \(E_k\) it has at most \(C E_k^\gamma\) nonzero entries in the energy basis, each bounded by \(C e^{-c E_k^{\gamma/3}}\), for some fixed \(\gamma>0\). Summing over dyadic scales gives the entry count of (ED2). For example, with \(O(E_k)\) entries per row and \(O(E_k^2)\) rows it suffices to have \(C e^{-c E_k}\) decay. With dense \(O(E_k^4)\) blocks it suffices to have \(C e^{-c E_k^{4/3}}\). This estimate and ED-S can be used on different summands by adding their charges.

**Scope of the locality hypothesis.** Literally requiring all the \(A^p\), including the low input columns, to connect shells at distance at most a fixed \(b\) would already imply finite \(\mathcal H\). Every observed product \(f_p f_l=A^p f_l\) would have finite spectral support because \(f_l\) lies in one fixed shell. Including products with the unit does not enlarge the spectral set to an infinite one. The near-shell hypotheses here are on a high-high restriction, allowing every observed product to have long tails. In particular ED-S needs no singular value bound on the coupling from the observed sector itself.

The theorem is a sufficient test on the measured matrices. It gives no general bound on their singular values for arbitrary smooth metrics. Allowing only neighboring high shells without any control on the matrices inside them is a larger problem. Even the same-shell part alone can carry an arbitrary large rank at the level of abstract coefficient arrays. The bounded terminal inverse of one RD shell copy cannot implement such a matrix if its rank exceeds the number of terminal rows. ED allocates additional arrays and entry slots when their cost is controlled by (ED2).

**Finite verification.** As a check of the singular-direction contacts and signs, I used two orthonormal-column matrices of sizes \(20\times17\) and \(35\times31\), multiplied on the right by diagonal contractions with entries in \([0.995,1]\). The corresponding inverse vectors used the reciprocal factors. For a full \(17\times31\) rectangle and a real symmetric \(17\times17\) block, summing all singular or signed eigenvector contacts with \(\kappa=0.03\) and inverse allowance \(1.02\) gave Frobenius residuals below \(5.2\cdot10^{-19}\). Every contact respected the norm bound. This tests the local compression equations only. The infinite summability and placement are established by (ED3)–(ED5).
