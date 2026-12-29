# Many independent surfaces, two complete cutoffs, and sorted coordinates

Use the exact spaced comparison and notation \(n_q\) of [P1](product.md). Times form an arbitrary finite nonempty positive list of rational rank \(r\). The smooth metric below is fixed before this list.

**Theorem PS.** For \(k\ge1,\ l\ge0\), on the manifold \((S^2)^k\times(S^1)^l\) of dimension \(d=2k+l\) one can choose a smooth product metric with these properties. For \(m=1\) use cutoff \(5/2\), and for \(m=2\), available when \(k\ge2\), use cutoff 5. Both complete bands embed the manifold. At both cutoffs the same metric gives

| Order | \(m=1\) | \(m=2\) |
|---|---|---|
| Four | \(r\) | between \(r\) and \(r+1\), equal to 1 if \(r=1\) |
| Five | \(r\) | \(r+1\) |
| Six, seven | at least \(2r+1\) | at least \(3r+1\) |
| Eight and above | infinite | infinite |

The claims at six and seven here are lower bounds only. With the indicated \(m\), the count of ball sites through six is at least \(cD^{(m+1)r+1/2}\) at every large radius, with the arithmetic improvements in [CH3](../equivalence_20261227b/last_chain.md). Through eight it is at least \((2\cdot 4^{D-1}+2)^m\) at each integer radius \(D\ge1\).

The rank of the reached pair space below \(E\), and the count of its distinct energies, both have the asymptotic
\[
                 \frac{E^m}{m!}\sum_{|I|=m}\prod_{i\in I} c_i ,
                                                               \tag{PS1}
\]
where \(I\subset\{1,\ldots,k\}\) and \(c_i\) is the Weyl coefficient of the even sector on sphere \(i\). Thus one fixed embedding manifold in every \(d\ge4\) exhibits \(r\to r+1\) at order five when the permitted energy increases, with the measured spectral count changing from linear to quadratic. The upper bounds through five use full lattices at the prescribed spacing, commuting positive semidefinite steps, finite-image observed labels, bounded jumps and a common positive floor on positive transitions.

## 1. Why the complete product band needs care

An elementary obstruction rules out extending the full tensor band of two first triples to three such factors by changing their relative scales. Let \(f_1,\ldots,f_h\) be real orthonormal odd eigenfunctions of a measure-preserving isometric involution on a connected closed probability-volume manifold, with \(h\ge2\) and top energy \(b\). Write \(c\) for the first positive even energy. Then
\[
                            c\le\frac{2h}{h-1} b .              \tag{PS2}
\]
Indeed set \(Q=\sum f_i^2\), \(A=\int Q^2\ge h^2\). Sum the Poincaré inequalities of the even functions \(f_i f_j-\delta_{ij}\) over ordered pairs. Their summed squared norm is \(A-h\). With \(L\) the positive Laplacian, the product rule gives
\[
 \begin{split}
   c(A-h)&\le 2\int Q\sum_i|df_i|^2+\tfrac12\int |dQ|^2\\
         &=2\int Q\sum_i\lambda_i f_i^2-\tfrac12\int|dQ|^2
             \le 2b A .
 \end{split}
\]
Use \(A\ge h^2\). For three or more factors each with \(h_i\ge3\), choose the one with smallest top energy \(b_i\). Its first positive even level costs at most \(3b_i\le\sum b_j\), and hence is in any complete cutoff containing every tensor of their top letters. This prevents that cutoff from being just the tensor product of the unit-plus-odd bands. This obstruction holds at arbitrary relative scales.

Now take the sphere chosen in [the final product proof](../equivalence_20261227b/README.md), including the events in [LD](../equivalence_20261227b/last_density.md), [CH3](../equivalence_20261227b/last_chain.md) and [EX](../equivalence_20261227b/last_review_exponential.md). Use copies with energy scales near one. Exclude the countably many proper hyperplanes giving coincidences between distinct sums of active sphere energies. Write \(F_i\) for the odd first triple and \(\mathcal E_i\) for all even functions, with \(\mathcal E_i^+\) its complement to constants. On each circle take first energy 2 and write \(F_i\) for its first two real modes. All first energies can be taken in \((1.85,2.15)\), and all subsequent single-factor levels above \(5.4\). Thus the two complete bands consist precisely of constants and products of first letters on **at most** \(m\) different factors.

On each sphere put \(H_i=\mathcal E_i\oplus F_i\), and on each circle use the finite Fourier space \(H_i\) through absolute frequency two. In \(\bigotimes H_i\), let \(H^{(m)}\) be the closed span of the tensor eigendirections with at most \(m\) sphere indices in the positive even sectors. Call these the varying indices. All other indices are chosen from finite sets. Every product of two observed letters belongs to \(H^{(m)}\), since a positive even sphere requires two nonconstant occurrences there. This reducing space can be larger than the reached pair space \(H\), which causes no problem in the construction below.

If exactly \(m\) positive even sphere indices occur in a measured pair, both letters used their entire support on just those factors. No further odd or circle coordinate then occurs. Conversely for any such subset \(I\), the square of the product of the first odd probes on \(I\) sees every tensor of its positive even lines. This follows from individual square visibility and the separation of the sums within that product. Even a coincidence with an unoccupied mode would not alter a spectral projection of this particular pair. The remaining sectors, with fewer positive even factors, contribute \(O((1+E)^{m-1})\) dimensions. On the size-\(m\) subsets all leading lines have distinct energies by the chosen scales. The convolution of the \(m\) even counting functions \(c_i E+o(E)\) gives \((\prod c_i)E^m/m!+o(E^m)\). This follows by rescaling their counting measures on \([0,E]\) by \(E\) and integrating over the unit simplex, whose boundary is null for the limiting product. This proves (PS1).

## 2. Ordering the few large coordinates

The upper bound works for any fixed number of factors with the spectral and support properties above, including the analogous upper bound \(r+m-1\) if a different band of this form with larger \(m\) is available. It needs no quantitative lower estimates on the sphere coefficients.

Use factor eigenbases on \(H_i\), with indices \(i_a\ge1\) in increasing energy, unit first. Choose a large auxiliary cutoff \(R\) and the full ambient low rectangle \(1+\lambda_a<R\) in every factor, including the unmeasured modes. Its dimension is polynomial in \(R\), its omitted total energies are at least \(R-1\), and the active low prefixes have lengths \(n_a=O(R)\). For circles all active indices are low. Denote by \(H_{\rm hi}\) the part of \(H^{(m)}\) outside this rectangle. Its tensor indices \(I=(i_a)\) satisfy
\[
       \lambda_I\ge R-1,\qquad
       \lambda_I\ge c(R+\textstyle\sum_a i_a),\qquad
                         \sum_a i_a\ge c'R .                    \tag{PS3}
\]
The upper and lower linear counts of the even spectra give the last two assertions for large \(R\), since at least one sphere must be outside its low prefix.

For the first positive generator \(\tau_1\) of the list use the moving orthogonal bases \(O_{a,v}\) of [NM §5](../equivalence_20261227b/next_metric.md) on each sphere, with the low prefix fixed at every layer, and the identity on circles. Such a positive independent generating list \(\tau_1,\ldots,\tau_r\) exists by [FMU §1](../equivalence_20261227b/five_mixed_upper.md). At depth zero the factor products of first letters are supported through \(n_a+C\). Changes of neighboring frames have coordinate displacement at most one. In every frame the first heat has bandwidth bounded by \(C\). Each column \(i_a\) has row support \(u_a\le C i_a+v\) and is fixed at its original index once \(v\ge C i_a\). These properties follow by applying the polynomial-module and stable-swap construction there to the finitely many factor products. Since the moving part on each sphere is entirely positive even, the tensor frame \(O_v=\bigotimes O_{a,v}\) preserves \(H^{(m)}\) and its low rectangle. This is why enlarging to \(H^{(m)}\) is useful.

For \(r\ge2\), on each high index \(I\) use the \(r-1\) paths of [NR §4](../equivalence_20261227b/next_ranks.md) of common length \(l_I=C_0(1+\sum i_a)\), long enough that the column is fixed at \(l_I-1\). The isolated-column and profile estimates rely precisely on (PS3). More explicitly the scaled path forms for the other heats have norm \(O(\eta)\), \(\eta=e^{-\tau_* R/4}\) with \(\tau_*=\min_a\tau_a\), eigenvalues \(e^{-\tau_a\lambda_I}\), and exactly the same normalized initial amplitude \(S^{-1/2}\) at every index, by the last-edge adjustment in NM. Use \(p_0=1,\ p_v=\epsilon_0 e^{-\zeta v}\) for \(v>0\), \(S=\sum p_v^2\). First take \(\zeta\) sufficiently small for \(l_I(e^{-\tau_a\lambda_I}/\eta)p_{l_I}^{-4}\le C e^{-c(R+\sum i_a)}\). Then take \(\epsilon_0\) small enough that \(S^{r-1}(1+\delta/4)\le1+2\delta\) for the fixed conditional-law margin \(\delta\) in [FE](../equivalence_20261227b/five_max.md). The first heat is scalar on the whole cube at each index. Apply the tensor frame \(O_v\) at \(v=\max(v_2,\ldots,v_r)\), restricted to the surviving rows. Missing columns and the exceptional last-edge entries are already isolated. Thus the motions have bounded displacement in every raw coordinate, intertwine the high heats, commute, and are nonnegative self-adjoint operators of exponentially small norms. Write \(Q\) for the resulting high isometry. Its depth-zero slice is \(F O_0\), \(F=S^{-(r-1)/2}\). For \(r=1\) take the depth tuple empty, \(v=0,\ F=1,\ Q=O_0\), and only the conjugated first heat.

The raw row tuple \(u=(u_a)\) may have arbitrarily many factors, while at most \(m\) entries can exceed a fixed constant, since nonvarying indices belong to fixed finite prefixes. Let \(s_m(u)\) denote the \(m\) largest values of \(u_a-1\) written in decreasing order. Place a slot in cell
\[
  e_1+\left\lfloor L_R^{-1}\big(s_m(u),v_2,\ldots,v_r\big)\right\rfloor
      \quad\text{in }\mathbb Z^{m+r-1},
                   \qquad L_R=\lceil C_5 R\rceil .             \tag{PS4}
\]
The floor is componentwise. Here are the three facts needed about the sorting.

1. Each order statistic is 1-Lipschitz in sup distance. Thus, taking \(C_5\) sufficiently large, all allowed edges become same-cell or adjacent-cell edges. The shift avoids the root.
2. A cell holds at most \(C L_R^{m+r-1}\) slots. For fixed sorted entries the indices carrying them have finitely many assignments, depending on the number of factors. Every remaining index is bounded by the nonvarying prefix bound. Otherwise at least \(m+1\) entries would be large. Each sorted entry and each depth ranges over at most \(L_R\) integers in that cell.
3. Suppose a matrix entry at zero depth joins two row tuples differing only at coordinates which are in the first tile \(1\le u_a\le L_R\) at **both** ends. Sorting and taking the floor gives exactly the same cell at both ends. Indeed their multisets of positive tile numbers agree, and every other tile number is zero. All colliding slots are distinct labels in the cell.

## 3. The middle multiplier and completion

In a sphere factor the compression of multiplication by an odd first letter \(f_p\) to \(H_i\) is
\[
       \sum_{j=1}^3 \big(|f_p f_j\rangle\langle f_j|
                                    +|f_j\rangle\langle f_p f_j|\big).
\]
Hence in frame zero its row and column support lie in \(1,\ldots,n_a+C\), inside the first tile. On a circle all operators have fixed finite support. The unit preserves every coordinate. For an observed product \(b\) let \(A^b\) be compression of multiplication to \(H^{(m)}\), and \(A^b_{\rm hi}\) its high block. These are restrictions by coordinate projections from the tensor of the factor compressions. Those projections commute with the frames. By fact 3, the terminal tuple
\[
                              F^{-2} O_0 A^b_{\rm hi} O_0^*
\]
on the depth-zero slots acts within individual cells. Use zero on every other slot for nonconstant letters. Compression under \(Q\) is exactly \(A^b_{\rm hi}\), since the depth-zero coefficient is constant on **all** high indices. The positive effects required for this tuple are the measurable barycentric multipliers for the finite alphabet of FE, compressed to the high space, conjugated by the frame and then compressed to each terminal cell. They sum to the identity there. The alphabet scaled by \(F^{-2}=S^{r-1}\) remains in \((1+2\delta)\mathcal C\) by the chosen slack, with \(\mathcal C\) the convex hull of the observed nonconstant tuple. Use the zero letter tuple on the other slots as in [RD §6](../equivalence_20261227b/focus_rank_dilation.md).

For an active low basis vector \(u'\) write \(z=\Pi_{\rm hi} A^b u'\). Inactive low inputs can be prescribed zero. Each nonzero high term uses at least one high tail of a fixed smooth factor product \(f_p f_j\), with every other factor of bounded norm. Thus \(\|z\|=O_N(R^{-N})\) for each \(N\), uniformly over these inputs. The support of \(O_0z\) in each coordinate is within \(n_a+C\). At depth tuple \((v_2,\ldots,v_r)\) the leading term is
\[
                         F\Big(\prod_{a=2}^r p_{v_a}\Big) O_v z
\]
restricted to surviving rows. Its norm is \(\le C e^{-\zeta v}\|z\|\) and support is within \(C R+v\) in each row coordinate. The scalar recurrence error on any surviving input is at most \(C e^{-c(R+\sum i_a+v)}\) by the estimate preceding (PS4) before the last edge, and by \(p_{l_I}=O(e^{-\zeta l_I})\) and (PS3) on a final layer. Since \(u_a\le C i_a+v\) for every contributing column and the frame has row norm one, the error per slot is \(\le C e^{-c'(R+\max u_a+v)}\|z\|\). For \(r=1\) the error is zero. The inverse square root of cell mass costs at most \(C\exp(C'\max(\max u_a,v)/L_R)\). With fact 2 the estimates prove (FE14) for (PS4).

Use the low labels and the secondary-cell realization of [NM §6](../equivalence_20261227b/next_metric.md), taking the full ambient low rectangle, no primary slots and the above cellwise tuple. The proof there uses the rapidly small cross vectors, the positive-effect condition and polynomially many low and extra labels per cell. These have just been verified. The omission of only energies \(\ge R-1\) in the low heat-density sum and exponential smallness of all the high motions give stochastic positivity. The unobserved low energies, the mean-complement bound and the high norm give the strict cutoff bounds. The discrepancy of any pair lies in the common zero channels because the whole product belongs to \(H^{(m)}\). The exact compression of every measured multiplication follows from the low third tensor, the cross coefficients and the terminal identity. Pairing the two positively propagated products across that multiplication proves every five-letter word. Products of the positive generators give the specified steps. The equal outcome lists and lattice placement of FE finish the upper comparison in \(m+r-1\) dimensions.

## 4. Lower bounds at the different orders

One sphere's first odd square violates every finite root-exponential rearranged bound by LD. Thus [FTS](../equivalence_20261227b/five_mixed_four.md) gives \(n_4\ge r\) at both cutoffs. At \(m=1\) this is sharp also at five by §§2–3, or by P3. For \(m=2\) the subsystem of the first two spheres has the entire tensor of their first bands available. Every word in those letters agrees with its two-sphere value by product measure. A comparison on the whole product supplies bounded representatives, the correct eigenprobe identities and a spectral gap on the complement of the constants. These suffice for the lower bounds of [LD](../equivalence_20261227b/last_density.md), [CH3](../equivalence_20261227b/last_chain.md) and [EX](../equivalence_20261227b/last_review_exponential.md). In particular there is no need to assume the restriction is itself the entire microscopic cutoff. At four with \(r=1\) the earlier line construction [CF](../dimensions_20261227/curvature_four.md) applies.

For \(m=1\) use just the first sphere's unit and odd triple. Write \(\mathcal E,\mathcal O\) for its even and odd sectors. The pair space is \(\mathcal E\oplus F\), and products of even functions by the odd triple span the entire odd space since the triple has no common zero. By the propagated Gram argument [L6 §2](../equivalence_20261227b/last_six.md), six observations give a full-space isometry \(U\), heat intertwining, and
\[
       P_t M_{g_b}Uv= U K_t M_b v,\qquad U^*M_{g_b} Uv=M_bv
                                    \quad(v\in\mathcal E\oplus F).
\]
For \(Z=\mathcal E,\mathcal O\) let \(R_Z(D)=\Pi_Z U^*\operatorname{span}\{\delta_x:x\in B_D(o)\}\). The first odd letter \(f\) gives \(M_f K_t R_{\mathcal O}(D)\subset R_{\mathcal E}(D+1)\) by adjointing on even vectors. By [LAH](../equivalence_20261227b/last_analytic.md), \(M_f K_t v\) cannot be in any positive heat range for nonzero odd \(v\). Canceling the smallest heat time in a putative dependence shows that the translates of this image under the \(J_D=\binom{D+r}{r}\) distinct nonnegative sums of at most \(D\) independent times form a direct sum.

For clarity, the growing-input estimate from [CH3 §2](../equivalence_20261227b/last_chain.md) here gives
\[
             3\dim R_{\mathcal O}(2D)\ \ge\ (k'-1)J_D
\]
at the same radii and \(k'\asymp D^{a/(a+1)}\) used there. Its perturbation test (CH4) is entirely on sphere one. In §2.2 of that proof take the input equal to the first-sphere time translates of \(f^2\) intersected with the orthogonal complement of the constant, with no tensor spectator. The measured pair is now \(f^2\) itself. The norm and spectral-tail estimates there therefore hold without the scalar from the second factor. Projecting \(U^*\mathbf1_{B_D}M_{g_{f_i}}U\) to \(\mathcal O\) approximates multiplication by each \(f_i\) on this subspace with the same exponential error. The three appended output translates have exactly the same common vector exponential polynomial relation as the partial-inner-product argument there, with multiplier \(e^{-s\lambda_h}\) replaced by 1. The polynomial approximation and contradiction to (CH4) are unchanged. Combining with the direct sum just proved gives
\[
                 |B_{3D+1}(o)|\ \ge\ (k'-1)J_D^2/3 .
\]
Thus the extra power is \(1/2\) at every large radius, \(2/3\) along unbounded radii if \(r\ge2\), and \(a/(a+1)\) at every large radius under the integer-form condition [LD3](../equivalence_20261227b/last_density.md). At eight the full adjoint identity on this one sphere holds on all inputs. Its unit-site row is nonzero by pairing with 1. Apply the one-factor minimum word-span bound of [EX §5](../equivalence_20261227b/last_review_exponential.md) to that row. This proves PS. \(\square\)

## 5. A finite saturation dimension and a strict early increase

Take two spheres of [PW](product_weights.md) with real exponents \(p_1,p_2\ge2\), generic near-unit relative scaling and the full cutoff 5. The compact-time and large-rank minimum through five is \(\lceil p_1+p_2\rceil\) by [PT](product_sparse.md), whose compact-time proof is independent of this section. For integer exponents (P8) and the ordinary tensor construction already suffice. The following small-rank argument applies directly to real exponents. On this **same** target,
\[
          n_5=r+1\qquad\text{whenever }2r<\max(p_1,p_2).        \tag{PS5}
\]
Thus the increase beyond \(r\) at small ranks does not require infinite minimum for compact time sets. For the upper bound use §§2–3. Suppose \(p_1>2r\). Choose \(r<\gamma<p_1/2\) and \(B=D^\gamma\). On the first sphere one can find \(\gtrsim B\) even eigenlines of energies in \([B^2,2B^2]\) mutually separated by \(\gtrsim B\). Indeed on a fixed patch disjoint from its antipode take a smooth real unit-gradient phase and a fixed nonzero compactly supported amplitude. The oscillatory test at frequency \(\sqrt E\) plus its antipodal reflection is even and has residual norm under \(L-E\) at most \(C\sqrt E\) times its norm, by the product rule. Hence the even spectrum meets every such interval of radius \(C\sqrt E\). Use centers spaced at a sufficiently large multiple of \(B\) in the interior. By (PW2), the square coefficient on every selected line is at least \(e^{-C B^{2/p_1}}=e^{-o(D)}\).

Fix any \(\ell\) positive even second-sphere eigenfunctions \(\psi_i\) seen by its first square, and write \(f\) for the first probe on sphere one. As in [NM §4](../equivalence_20261227b/next_metric.md), the comparison through five has the reached isometry on both the inputs \(f\otimes\psi_i\) and all outputs \(f^2\otimes\psi_i\) of the letter \(f\otimes1\). The measured images of these fixed inputs have exponentially small exterior \(L^2\) tails. Isolate each from a propagated pair by a polynomial spectral filter of the one heat, error \(O_\ell(e^{-c_\ell D})\) with degree at most a small multiple of \(D\). The absolute coefficient sum grows at most exponentially in the degree and the propagated pair is bounded, so the stationary tail absorbs it. Consequently restricting the measured middle multiplication to \(B_D(o)\) before pulling back gives the true map with \(O_\ell(e^{-c'_\ell D})\) error. Each selected first-sphere line tensored with the \(\ell\) fixed second-sphere lines gives a scaled isometry test of this map. Their enclosing total-energy intervals are disjoint and ordered since the spectator energy spread is fixed. The error is negligible relative to the smallest scale.

There are \(\gtrsim B\gg J_D\) such tests. The [angular variation argument of NR §3](../equivalence_20261227b/next_ranks.md) therefore gives \(|B_{2D}(o)|\ge \ell J_D\): a dependence would yield a nonzero vector exponential polynomial with at most \(J_D-1\) zeros and total angular variation at most \(\pi(J_D-1)\). A test with no zeros and variation \(o(1)\) contradicts its two singular bounds by summation by parts. As \(\ell\) is arbitrary, growth \(O(D^r)\) is impossible. This proves (PS5). The interval of remaining ranks is not classified here.
