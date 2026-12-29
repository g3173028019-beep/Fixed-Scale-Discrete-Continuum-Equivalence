# Review of the Euclidean replication, symmetric routing and commuting heat dictionary

**Verdict.** [O1](orders_replication.md) and [O2](orders_routing.md) pass under their stated hypotheses. [O3](orders_dictionary.md) passes with the bounded-level address hypothesis now present in its first section. The geometric and algebraic bounds are uniform in the auxiliary energy cutoff where required. The final stochastic model uses one fixed large cutoff. Its microscopic spacing can be any fixed positive number.

The original O3 hypothesis of \(o(k^\varepsilon)\) at infinity uniformly in \(R\) by itself left a gap. For instance one seed at level one with address \(\lceil R\rceil\) and no other seeds satisfies that asymptotic condition, even for zero heat operators on a one-dimensional first layer. The conclusion would bound its address independently of \(R\). The added requirement of a uniform bound in every bounded level range fixes both that conclusion and the short direct edges at the initial levels.

## 1. O1, geometry and the stochastic identities

Let \(p\) denote the dyadic scale, \(a\) one signed cube index and \(\sigma=(-1)^a\) in one coordinate. Writing \(a=2b\) or \(a=2b+1\) shows
\[
                    (2a+1)p+\sigma p=(4b+2)p .
\]
This is exactly the center of the parent interval, including for negative \(b\). The first \(q+1\) coordinates reach it at the midpoint and the last at the scale change. At the transition from cubes of side one to side two the change is at most one per coordinate. Following a common lattice point in two intersecting blocks bounds the displacement since the offset change and the absolute change of the sup norm are both bounded by \(\|z-z'\|_\infty\).

For a fixed output position try the two phases separately. The valuation of the nonmoving extra coordinate specifies \(p\) in the first phase and \(2p\) in the second. These coordinates are nonzero signed odd multiples of the indicated powers of two. Each initial center has only a bounded number of possibilities in each coordinate because it lies within \(5p\) of the output coordinate and the grid pitch is \(2p\). With the centers fixed, the moving extra coordinate determines \(t\), so the remaining coordinates determine \(z\). At levels zero and one there are only \(3^q\) possible offsets. This proves the occupancy estimate without a factor growing in the radius.

Let \(C\) denote the orthogonal projection onto the direct sum of block-constant functions in the copy factor, and let \(\iota x=x\otimes1\). Then \(C\iota=\iota\). The ordinary multipliers are scalar on each slot, and the head projection is common to the whole head. Thus \(C(S_a\otimes I)C\) gives the exact new equations on \(\iota Q,\iota J,\iota D_p Q|_{H'}\), with no norm increase. In normalized counting coordinates the interaction of two copies carries the factor
\[
                \frac{\nu(C_1\cap C_2)}
                     {\sqrt{\nu(C_1)\nu(C_2)}} .
\]
The overlap restriction used in the displacement argument is therefore exact. No lower bound on this factor is needed.

The conditional construction from [D, Sections 2–5](../equivalence_20261227b/degree.md) has the necessary hypotheses. In particular \(E\) is the isometric subspace inclusion. The head basis \(\psi\) of \(V_*\), extended by zeros, satisfies \(\int f_p\phi_i\psi=(E_*c_{pi},0)\) since \(h_{pi}\) belongs to \(V_*\). Its ordinary Gram is \(I_{V_*}\oplus0\). The truncation argument of (D21) uses these identities, the specified head multiplier Gram, a polynomial number of head coordinates and the low eigenfunction bounds. The noise estimate (D19) uses \(\|(c_{pi})_{i\in I}\|\le\|f_p\|_\infty\) for each \(p\), by compression of multiplication. These estimates justify application to ill-conditioned smooth spans. Ordinary tuples may vary across infinitely many cells. The outcome law uses a common finite cubature and independent signs, with the chosen positive matrices changing the values of the labels, so no uniform lower bound on a cubature weight as \(R\to\infty\) is required.

In the head over \(y\), the normalized high coefficient of \(Y_pY_i\) is \(\sqrt{\nu_y d_0}\,d_0^{-1/2}J_{\rm head}c_{pi}\). For a high input the low coefficient of \(Y_p\mathcal U v\) against \(Y_i\), in probability coordinates, is
\[
             d_0^{-1}\langle J_{\rm head} c_{pi}, Q_{\rm head}v\rangle
                  =d_0^{-1}\langle h_{pi},v\rangle .
\]
It vanishes at ordinary cells. The head conditional mass \(d_0\) gives exactly the correct average above every \(y\). The mean is zero on this high input by orthogonality. The normalized high coefficient is the copied \(D_p Qv\). This gives the compression on all inputs by \(Q^* D_p Q=A_p\), and the propagated identity on \(H'\) by \(S_aD_pQ|_{H'}=QT_aA_p|_{H'}\). On low inputs the \(J\) equation and the low triples give the propagated identity. Applying the half step again requires only the ordinary intertwining on the full image, so \(H'\) need not be invariant under the multipliers.

The quotient parent-chain argument only needs a connected bounded-degree graph with loops supplied by the holding probability. The selected graph has these properties. The counting entry lower bound follows from the quotient floor and the two conditional square roots, polynomially small at worst. The correction in (D23) tends to zero even with the polynomial head norm and this denominator. The low approximation is uniform over the finite time list by the smallest half time for the summable tail and the minimum of the positive heat densities for the margin. The half steps have complementary absolute spectral norm below each cutoff. Squaring preserves stochasticity and gives the desired positive semidefinite steps. Positive holds preserve every allowed edge after squaring. Tiling along the first axis with the common fixed number of outcomes per quotient address gives the whole lattice. A step across a tile boundary uses a nearest-neighbor quotient edge, and a step within a tile uses its hold.

## 2. O2, the transpose correction

For one directed summand and one orientation let \(N_i=|C_i|\), \(\alpha_i=\gamma_i/\sqrt{2N_i}\) and \(u=t/(\sqrt{2N_i}\alpha_j)\). The spanning-tree contributions give row sum \(u\) at each source. All nonroot contributions cancel in the target column sum, even if clamping identifies several columns. The surviving transpose contribution is \(N_i u\alpha_i r_i=\gamma_i t r_i/(2\alpha_j)\). Its negative gives exactly the initial charge in O2. This computation also covers \(i=j\), because \(X+X^*\) counts a diagonal entry twice.

One alternating correction for a term \(c_{uh}r_h\) contributes \(q c_{uh}r_h/\alpha_v\) at the demand site and \(q c_{uh}r_v/\alpha_h\) at the other. Thus its new charge is \(-q c_{uh}\). The opposite orientation ensures distinct indices, including when both addresses coincide. Both partner coordinates exist by the cross-tree hypothesis (O2.1). Alternation is deterministic, so a pair of tree paths and a continuation length for repeated leaves give the stated count. A zero direction with empty expansion is resolved when that direction is requested. Only distinguished basis leaves require terminal pairing.

For the residual \(Z\), symmetry of \((DF)^*Z\) follows by subtracting the symmetric corrections from \(F^*G\). Every terminal demand contributes \(q r_\alpha r_\beta^*\) to this product, with all copy weights canceled. Testing on the dual Riesz basis proves equality of the sums for the two reversed ordered pairs. One distinguished type per direction makes the terminal location unambiguous. Reflection across the coordinate blocks gives half the sum at each orientation, so the two requests at a common position are equal, including their signs. The edge division and same-type diagonal division in Section 4 solve those equations.

All inverse row factors used in a correction belong to the two trees of the original term. The copy counts are polynomial by the radius bound in fixed dimension. A charge carries at most one downward coefficient product per tree. Hence the sum of the absolute sizes of all matrix entries created by a term has only the stated polynomial or subexponential loss. For the alternative estimate,
\[
        \sup_{n\ge1}
        \frac{n^{b'}\log(2Rn)}{Rn^b}
              = O\!\left(\frac{1+\log R}{R}\right)
                        \quad(b'<b).
\]
The losses, including polynomial multiplicities, can be absorbed before summing \(e^{-cRn^b/2}\). This gives absolute convergence, the small norm, and legitimate rearrangement of the terminal sums. Head compression is harmless because \(DF,DG\) are already constant on each head fiber, and the head radii are uniformly bounded.

As a finite diagnostic, I separately implemented the signed sums on six row types with 56 total copies. The row directions were \((1,0),(0,1),(1,1),(1,-1),(0,0),(0,2)\), the factors were \(1,-2,3,1/2,1,-1/4\), and the one-dimensional radii were \(1,2,3,1,2,2\). The last direction was decomposed as the third minus the fourth. The zero row had a nonzero directed target. The calculation included clamping, self terms, shared positions and repeated leaves. The maximum absolute entry of \(S-S^*\) was zero, the paired charge discrepancy was below \(2\cdot10^{-15}\), and the residual \(SDF-DG\) was below \(2\cdot10^{-14}\) entrywise. The infinite estimates above are analytic.

## 3. O3, the dictionary and its interface with O2

The raw codes can be assigned uniformly. If the cumulative count is at most \(C R^A k^A\), group \(\lceil C R^A\rceil\) tags at each lattice code and take dimension at least \(4A/\varepsilon\). The output codes through level \(k\) have norm \(O(k^{\varepsilon/4})\). Through the shell ending before \(k^2\), their maximum is \(O(k^{\varepsilon/2})=o(L(k))\). The largest exponent tuple at a raw start has size at most \(8L(k_i)\). For large levels every intermediate vector of that raw power is supported above \(k_i/2\), proving the normalization bound. In the splitting stage the initial floor \(a\) is at least \(k/2\) and every intermediate tail begins above \(a-L(k)\ge a/2\). The exponent \(c_2<c/10\) is admissible in both cases.

For a parent piece \(I\) with children \(I'\), the exact relation follows from
\[
     T_b T^\beta \Pi_I v
              =\sum_{I'\subset I} T^{\beta+\mathbf e_b}\Pi_{I'}v .
\]
Only the heat operators commute. No heat has been moved through a coordinate projection. The singleton conversion coefficient has modulus at most one because \(k_j\ge a\), so neither the heat nor identity bound is lost there. At the final tag split there are at most polynomially many tags in \(R\) per point. The dyadic child travel consumes \(L-1\) ticks, leaving exactly one for that split.

During erasure the current raw label and tuple determine the vector. The starting vector and all discarded history affect only incoming coefficients. Retaining the orientation, the old residual coordinates and the tick coordinate determines the next movement. The number of erasure ticks is at most \(\lceil8L/100\rceil\), so the new exponent length is at most \(2L\). For raw starts \(k_j\ge k-8L(k)\), which implies \(L(k_j)\ge L(k)/2\) for large \(k\). For seed starts \(k_j\ge k\). Thus the exponent remains legal. The graded support floor drops by at most one across every edge and can jump up at the singleton conversion.

The old code and tick identify a splitting state up to polynomially many tags in \(R\), and the current raw code and tuple do so during erasure once the remaining coordinates are fixed. In the latter stage, distinct paths that coincide use the same subsequent relations. A partial identity block can leave a nonzero tuple. The next complete identity block resets the new tuple to zero. If needed one last block changes the orientation and then stops at the first-block distinguished copy. An identity branch can encounter an increase from \(k\) to order \(k^2\) only at its original seed. All subsequent raw starts move levels by \(O(L(k_j))\) around their current levels. This gives the uniform two-sided level bound over an identity tree or one heat followed by such trees. A bounded number of blocks with polynomially many pieces and ticks gives polynomial total size. The shell enlargement follows from the \(O(k^\varepsilon)\) spread of powers around a shell, much smaller than either adjacent shell width at large levels. The fixed initial levels use the corrected bounded-address assumption.

There is a useful explicit compatibility check for the two abstract lemmas. For a direct heat term whose source has floor \(n\), all nodes on both of the trees supplied by O3 have floors between \(c n\) and \(C(n+1)^2\). Consequently addresses on those trees have norm at most \(C'(n+1)^{2\varepsilon}\). Assign
\[
             B_i=\left\lceil C_* \,l(i)^{2\varepsilon}\right\rceil
\]
with sufficiently large fixed \(C_*\). This enforces both cross-tree bounds of O2.1. The radius drop on a directed heat term is uniformly bounded since \(l(j)\ge l(i)-1\) and \(2\varepsilon<1\). The counts and coefficient products satisfy the O2 size budgets for these terms. Applications that introduce extra directed terms between separate dictionaries still have to verify the radius, coefficient, location and Riesz-basis hypotheses for those additional terms.

The [two-parity application](orders.md) does introduce extra terms. Its Sections 5–7 use \(M\) with scales between \(c n^{1/M}\) and \(C n^M\) on each pair of trees. The exponents there satisfy \(M\varepsilon_E<\theta_0/M\), \(\theta_0<\theta_O/M\) and \(\theta_O<\theta_E/M\). The first inequality pays for both partner addresses even at the smallest radius. The next two bound the radius drop for a directed term entering a list from an initial or filling row, or going from the odd to the even list. Both supplied seed address families are uniformly bounded through every fixed level by the reverse scale estimate. The tuple slots at distinguished even vectors form fixed triangular basis changes, and each initial or filling row can absorb an arbitrarily small amplitude into its row direction with \(\gamma_i=1\). These checks resolve the interface with O2 and the corrected O3.

The detailed review covers O1–O3 and this interface. Polynomial word counts alone do not establish the hypotheses of the three lemmas. An application also needs a frame with the required weighted Gram, a compatible directed target and the assumed controls over its decomposition trees.
