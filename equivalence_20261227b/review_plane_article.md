# Independent audit of the standalone planar article

**Verdict.** [The planar article](plane.tex) gives a valid proof of the planar upper bound for every closed connected smooth Riemannian source at one fixed positive heat time and every nontrivial finite complete band. The entire construction uses one stationary law and one step on the prescribed square lattice. I found no blocking change from [FP](five_max_plane.md) or [FE](five_max.md). The generic minima in the introductory comparison additionally use the cited companion results. The analytic proof of the upper bound does not use the genericity claims.

I checked the two finite lemmas, the simultaneous bounds on the infinitely many scale blocks, the geometry of individual entries, the conditional moments and the spectral conclusion against the source proofs and the earlier [finite-block review](review_plane.md), [placement review](review_plane_layout.md) and [conditional-law review](review_five_max.md). The revised text includes both standalone clarifications. It specifies \(0<\Lambda<\infty\) and exhibits the factor \(\eta\) on all the paths of Lemma 2, including any padding.

## 1. Frame selection and exact finite heat blocks

The sign argument in Lemma 1 takes place on the constrained copy of \(O(N-q)\) obtained by fixing the first \(q\) **rows**. The remaining row signs act freely even on a disconnected frame space. There are \((N-q)(N-q-1)/2\) independent lower entries to be made zero. For the model symmetric matrix the successive equations force the rows \(q+1,\ldots,N\) in order up to signs. At the last row its one-dimensional orthogonal complement suffices. In the derivative
\[
                X_{i,j+q}+X_{i,j-q}-X_{i-q,j}-X_{i+q,j}
                        \qquad(i>j+q),
\]
the first terms enumerate exactly the independent skew variables. Every other nonzero term has smaller column index in the lower triangle. Hence the derivative has unit triangular determinant in a suitable ordering.

The symmetric perturbation of the homotopy is onto the required entries at every interior parameter because the conjugating frame is invertible. The regular-value argument for the projection onto the perturbation parameters is legitimate on the open interior. At the model endpoint the derivative with respect to the frame alone is onto. If the opposite endpoint had no zeros, the fixed regular perturbation would give a compact one-manifold with boundary. Its free finite quotient would have exactly one boundary point. Thus the parity contradiction needs no choice of orientation or connectedness of the frame space. The cases \(q\ge N\) or \(N-q=1\) have no equations.

For the path form, subtract the kernel vector with the same terminal value. Its error at depth \(v\) is the sum of the first \(v\) edge errors. Summing the Cauchy–Schwarz estimate gives squared distance at most \(l_j(l_j+1)/2\) times the energy. This proves the lower spectral bound \(g=L_*^{-2}\). The two different smallness estimates needed later are
\[
             (D+L_*)r_E L_*^2=o(1),\qquad
             \chi_E/r_E^2=e^\tau e^{-\tau E/6}=o(1).
\]
The first uses \(\log L_*=o(E)\) uniformly and \(1/32<1/6\). It allows a Neumann expansion on the circle of radius \(g/2\) about zero. The second controls the derivative in the inverse problem. The real spectral projection is orthogonal and within distance less than one of the initial kernel projection, hence of the same rank. The transpose used in the complex extension keeps the analytic dependence. Differentiating \(F\) at zero gives the identity since the terms involving the derivative of \(W\) vanish against \(L_0J_0=0\), and \(J_\partial^*J_0=C_0\).

For \(\|A\|\le2\chi_E\), Cauchy on \(A+zH\) with \(\|H\|\le1\) and \(|z|=\chi_E\) bounds the derivative of the quadratic remainder by \(O(\chi_E/r_E^2)\). Taking scalar matrix coefficients against arbitrary unit vectors before this estimate avoids losses depending on the growing dimension. Thus the fixed-point inverse is smooth on the required matrix ball. Pathwise constant signs intertwine both initial maps and the perturbed matrix, giving sign equivariance by uniqueness. The small block is positive because its prescribed matrix is \(U\Theta U^*\). No positivity of the perturbing matrix \(A\) by itself is needed.

Each degree-\(b\) term in the resolvent changes the path index by at most \(bq\), and bandwidth bounds add in the inverse square-root products. Since the prescribed inputs start in the first \(q\) positions after applying the selected frame, they use only paths through \((b+1)q\) at this degree. The bound \(2\chi_E/r_E\le e^{-\tau E/4}\) holds uniformly for large \(R\). The smallest singular value of the initial terminal map is at least \((1+L_*/D)^{-1/2}\), and its change is \(O(\chi_E/r_E)\). Thus \(P_0\) has the stated inverse bound even for repeated or very close heat multipliers.

## 2. Terminal rotations and their order of choice

Complete the prescribed terminal isometry to an orthogonal matrix. Its extra columns satisfy the same flag condition because \(N'\le s+BN\). In the schedule \(t(c,u)=s+(B+2)c-u+1\), the earliest possible rotation in column \(c\) occurs at or after \(2c+1\) and the last by \(s+(B+1)c\). A reversal or tie across different columns requires disjoint row pairs, so the recorded product is the serial elimination in a valid order. At time \(l_i\) all columns through \(i\) have been eliminated. Later columns only use indices greater than \(i\), so the completed rows are already isolated.

With \(\mathscr R\) the orthogonal direct sum of the retained level rotations, the precise operators are
\[
      S=\eta\,\mathscr R\big(L(A)\oplus L_{\rm pad}\big)\mathscr R^*,
         \qquad Q=\mathscr R\big(W(A)U\oplus0\big).
\]
The padding block consists of unperturbed paths. This gives \(0\le S\le5\eta I\), \(SQ=QT\) and terminal output \(OP_0\). The scalar factor is necessary also on the unused paths. Their inputs are zero but their operator norm matters on the complementary spectrum.

Let \(D_v\) denote deletion of the absent indices at depth \(v\). Since all lost columns and rows are already isolated, the interlevel coupling is a scalar times
\[
                D_vR_vR_{v-1}^*D_{v-1}^*
                         =D_vG_vD_{v-1}^* .
\]
This has row displacement at most one. A differing within-level diagonal belongs only to an ending path, also isolated. The perturbation acts on the isolated endpoints, giving row displacement at most \(q\) and depth displacement at most \((B+2)q\). For a degree-\(b\) component the possible row indices after rotation satisfy \(u\le s+Bj+v\) with \(j\le(b+1)q\) and \(v\le l_j\). Thus the support and norm estimates in (9) are simultaneous over all slots, including the terminal ones.

## 3. Spectral blocks and the three kinds of compression

The finite constants governing the normalized low labels, reference motion, angles, widths and grouping are chosen before the single auxiliary cutoff \(R\). The shrinking angular correction at adjacent blocks is \((1-\cos(\theta_j-\theta_{j+1}))/(\sin\theta_j\sin\theta_{j+1})\). The group error there is \(1-\cos(\pi/(2T))\), including across the group boundaries. The first \(W\) blocks have upper threshold \(E_W\) polynomial in \(R\) because \(W<C_*\). The full high blocks need no such polynomial bound in their own lower thresholds. From \(E_{j+1}\ge E_j^{A_*}\) and \(\log E_{j+C_*}=\sqrt{E_j}\), the logarithm of the size of every group over at most \(2T<C_*\) consecutive blocks is \(o(E_j)\) uniformly.

In (20) the unobserved indices below \(R\) have zero prescribed vector on \(H_0\). Their nonzero part on \(H_j\), \(j\ge1\), is separated in energy by a factor at least two, with bounded prefactors. Observed pairs have smooth tails even on \(H_0\). For a separated rectangle including **all** earlier indices through \(H_{k-2}\), sum squares over actual higher energies in \([u,2u)\) for \(u=2^aE_k\). The number of pairs in each such shell is \(O(u^d)\). An exponent larger than \(L+d/2\) in (11) gives \(O_L(E_k^{-L})\) Hilbert–Schmidt norm by a geometric sum, unchanged by bounded entrywise factors. This argument avoids any dependence on the much larger endpoint \(E_{k+1}\).

For groups, the sum of the ordinary effects is \((1-\delta/4)P_0^{-*}P_0^{-1}\le I\), so the extra effect is positive. The upper-triangular factors exist by adapting the coordinates to successive column spans, even for singular effects. Their interleaving satisfies the terminal support condition. The weighted compression with \(W_a\) the diagonal of \(w_a\) is
\[
 (1-\delta)W_aP_0^*
 \left(\sum_\alpha\frac{(g_\alpha)_p H_\alpha}
                             {(1-\delta)(1-\delta/4)}\right)
       P_0 W_a=W_a A^p W_a
\]
on the group's input space. The inverse terminal map appears in a congruence of effects. All actual input scalings are diagonal and commute with the heat. The margin in the alphabet bound is \(\delta/2-9\delta^2/4+\delta^3/2>0\).

For a bounded-distance pair, \(\|M\|\le (1+o(1))^2/2\). The alternating order of input columns in the positive block Gram matrix puts column \(i\) on either side in rows through \(2i\). Truncating each matrix to twice its own column count preserves its Gram and overlap even for very different sizes. The aligned sum and difference change with opposite diagonal values contributes exactly \(\omega\kappa P_j^* M P_k\) and its transpose.

For the combined distant rectangles, the entire lower dimension is \(O(E_{k-C_*-1}^{d/2})=O(\log E_k)\), since \(\log E_k=\sqrt{E_{k-C_*}}\ge E_{k-C_*-1}^{A_*/2}\). Each lower array has offset zero while its finite spectral perturbation is chosen. The later row concatenation changes no path length. The direct sum of lower terminal inverses has norm equal to their maximum. The upper path uses offset \(s=N_{\rm low}\) and \(N'=s+N\). The unrestricted first \(s\) rows and the triangular remainder obey the flag condition. The lower rows are marked at fixed offsets, retaining the blank positions of ended paths. Thus the paired terminal calculation applies over the entire rectangle.

The combined group Gram cost is \(1-\delta\). The at most \(2m\) adjacent incidences cost at most \(\delta/4\), and the rapidly decreasing nonadjacent costs sum to at most \(\delta/4\) uniformly for large \(R\). A lower input is charged once per later combined summand, independent of the count of other lower inputs. The final diagonal filler is therefore valid. In every use of Lemma 2, the prescribed vectors must include the actual input scalings. Section 7 specifies this before choosing each frame. The filler weights are known when its independent devices are chosen.

## 4. Planar placement and division by the masses

The tiling side \(L_R=(B+3)(q+1)\) exceeds each internal displacement bound \((B+2)q\). The terminal changes mix slots at identical positions, preserving the cell jump bound. At any row-depth pair the upper device of a combined rectangle meets at most one of the lower devices. This proves the bound \(2L_R^2\) per summand per cell. A fixed tag is used by boundedly many groups, by at most \((C_*+1)m\) bounded-difference pairs, by at most \(m\) combined rectangles and by one filler. The different choices of lower tag for a near pair and upper tag for a combined rectangle are necessary for these counts.

For a summand tagged \(j\), write \(D_j=E_{j+C_*+2}\). The number of inputs is \(O(D_j^{d/2})\) by Weyl counting. The stated widths, offsets and lengths therefore give the upper radius \(C D_j^{d/2+1}\) in (25). On the other hand
\[
       a_{j+2C_*+3}\ge\log E_{j+2C_*+3}
               =\sqrt{E_{j+C_*+3}}\ge D_j^{A_*/2}.
\]
This exceeds the upper radius uniformly at large \(R\). Intersecting tags have index diameter at most \(2C_*+2\), giving at most \(2C_*+3\) tags per cell. Adjacent annuli can overlap and the count allows this.

For each prescribed input the degree-\(b\) support after tiling is at radius at most \(C(1+\log E_j+b)\), including the translated lower part of a combined rectangle. The mass cost is therefore at most \(C E_j^{C'}e^{C'b}\). A lower block in the combined rectangle need not have an energy comparable to \(E_j\). Its input already carries the common rapidly small factor \(\sqrt{\omega}\) in the upper scale. Taking the orthogonal sum of all lower degree-\(b\) terms costs at most \(2e^{-\tau Rb/4}\) times the full weighted input norm. This produces no growing count factor. The geometric series in \(b\) converges uniformly once \(R\) is large, and the fixed polynomial cost in \(E_j\) is absorbed by the arbitrary inverse powers. The bounded tag overlap proves (26) on the whole vector of slots at each cell.

## 5. Conditional laws, positivity and the realized sector

The mean motion has holding at least \(4t\), since the total probability to children is at most \(t^2\) and to other nonparent edges at most \(t\). In symmetric counting coordinates the off-diagonal norm is bounded by \(2t+t\). This gives positivity in quadratic form and the \(9t\) bound on functions vanishing at the root. The two-dimensional variational argument transfers the upper bound to the orthogonal complement of constants. Adjacent mass ratios are uniformly controlled, giving the two entry floors used in (33).

In the conditional labels the continuum coefficient of (27) has third moment one and second moment \(1-\sigma^2\). For observed indices the fourth auxiliary moment is two, so the centered diagonal pair has norm one. Distinct unordered pairs are orthogonal, including pairs sharing one index. At the root the unobserved low correction contributes at most the second expression in (13) to the covariance norm. The prescribed first-block difference is a single scalar times a submatrix of \(A^p\) for each \(p\), so no factor growing with the low list occurs in this bound. The observed product tails are from a fixed finite family. Hence \(G\le I/2\) for the primary correction. The parity of the pair functions and the independent signs give the two moment identities (30).

Off the root, (26) makes the entire correction uniformly small despite the polynomial number of low pairs. In (31) the fixed slack mixture representing zero contributes the matrix \(\delta I-G\) to the covariance and zero to the measured tuple. The event \(\mathcal A\) has fixed positive probability and makes the measured value \(r f(y)\). Conditional centering of the signs, followed by cubature for \(u_l,u_l f_p\), gives the measured second moment of the extra labels. The term involving \(Y_pFF^*\) has zero expectation by the zero mean of the smooth part and parity of the low auxiliaries. In the mixed low pair the factor \(\sigma^2\) cancels the inverse in \(F\), giving (32). A common sample space including unused signs is legitimate. Its cardinality need only be finite at the final cutoff. Only the label norms and number of active channels must be polynomial beforehand.

In counting normalization the extra term from \(x\) to \(x'\) acquires the factor \(\sqrt{\pi_{x'}/\pi_x}\). Thus after dividing by \(\mathcal B_{xx'}\nu_0(z')\) its denominator is exactly \(\widehat{\mathcal B}_{xx'}\) in (33). The low error per product is bounded by \(12\epsilon M_i^2\) and the heat tail is summable. The extra operator norm times the two label-vector bounds is at most \(5e^{-\tau R/2}\) times a fixed polynomial in \(R\). All estimates hold for one final \(R\). The order of choices avoids charging the possibly much larger outcome count to this correction. Entrywise positivity, preservation of constants and reversibility follow. Equal outcome counts give the full lattice after unrolling a single axis. The coordinate differences are at most \(2M-1\) and one, respectively, and every nearest-neighbor pair lies over the same or adjacent cells.

The complementary spectral bounds are strict on nonconstant cell modes, on the finitely many unobserved low modes, on the entire extra channel space and on unused directions. The normalized extra coordinates of an observed pair equal \(\mathcal Qh_{pi}\) before any propagation by (34). Together with the matching mean and low components this puts its whole error in the unused zero space. For an arbitrary low input only the projected equality under \(\mathcal Q^*\) is needed. The high-high terms use (18) and (21), with the primary vectors extended by zero. This proves the full bounded multiplication compression without upgrading it to equality of pointwise products.

## 6. Observation order, sharpness and checks

The fifth-order split (5) needs positive inner waits and permits either outside wait to vanish. Padding by units recovers the shorter positive-gap cases. For a cyclic square the four-letter pairing determines the isometry on the dense set of propagated pairs. Testing against the unit and the eigenprobe gives their correct projections into that image and equality of their norms gives full membership. For a propagated pair \(h=K^j f^2\), the fifth words test \(PM_gJh\) against the dense image and the sixth words test its full squared norm by the central wait two. Equality of the projection norm with the full norm gives the propagated identity, which extends by boundedness. The specific planar realization has finite spectral support in each site row. Under the sixth-order identity a finite polynomial extracts the constant and two applications of \(M_fK\) give \(b f^2\) within a finite row span, contradicting cyclicity. This last step is specific to a cyclic eigenprobe.

The chapter references to [E](../dimensions_20261227/generic_growth.md), [CE](../dimensions_20261227/curvature_surface.md), [EC](../dimensions_20261227/generic_cyclicity.md) and [CF](../dimensions_20261227/curvature_four.md) match chapters 36, 37, 39 and 46 of the previous proof volume. Their stated hypotheses and the gap in [F5](five_lower.md) agree with the intended corollary, including the fixed conformal class version for surfaces. These companion theorems were checked for scope and application here. Their independent proofs are not part of this standalone upper-bound audit.

I reran [the finite path diagnostics](five_max_plane_checks.py). All 78 exact triangular derivative cases passed. The two nonlinear inversions converged in four and five iterations, respectively. The 252-slot zero-offset and 244-slot shifted examples had maximum residuals \(1.44\cdot10^{-15}\) and \(2.66\cdot10^{-15}\). These tests exercise the finite matrices and displacement calculations. The countably many scales, uniform estimates and final probability law are justified analytically.
