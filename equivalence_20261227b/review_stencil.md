# Review of the common-stencil threshold for flat quotients

27 December 2026. I checked [SQ](stencil_quotient.md) against [Q1–Q3](../dimensions_20261227/duality_max_quotients.md), the auxiliary graph and box constructions and the stated external zero-set theorem.

**Verdict.** The proof supports \(n\ge r+2\) as necessary and sufficient for existence with a common finite displacement set. It allows one real sum with the full joint support in the lower argument. I found one rescaling detail to correct in the abstract growth-envelope upper bound. It does not affect the threshold.

## 1. The rescaling

The imported statements of [Q](../dimensions_20261227/duality_max_quotients.md) and [E](../dimensions_20261227/duality_max_growth.md) give \(C(1+R)^r\widetilde L(1+R)\). Thus use \(\widetilde L(t)=L(\max(1,t/4))\) when citing them directly. The reciprocal dyadic sum is still finite. After squaring, the ball is bounded by
\[
 C' R (1+2R)^r\,\widetilde L(1+2R)
      \le C'' R^{r+1}L(R),\qquad R\ge1 .
\]
The earlier divisor two alone allows the argument \(R+1/2\) of \(L\), which need not be controlled by a multiple of \(L(R)\). This adjustment avoids any continuity or doubling requirement. An equivalent repair is to rescale the envelope once more before quoting Q in the \(R^r\) convention.

## 2. Moving templates and descent

For the comparison at \(i<j\), writing \(s_j=\sum_{\ell>j}v_\ell\) gives the energy difference
\[
 2D(p+s_j,v_i-v_j)+Q(v_i)-Q(v_j)
    +2D\Big(v_i,\sum_{i<\ell\le j}v_\ell\Big).
\]
Only the leading pairing sees the long suffix. For a normal difference the sign of the pairing with \(p\) is fixed on the slice. In application order each completed outside string increases that signed pairing. A partial string costs a bounded amount independently of the counts. Throughout the middle the initial \(Bk\) strings supply at least the \(O(k)\) margin needed there, and the complete middle has zero sum. This is why one threshold \(T_V\) independent of \(k\) suffices. Nonnormal differences are handled by a single generic integral line inside the slice after the template is fixed. The choice can depend on the template. It does not enlarge any Laurent exponent list.

The short-comparison proof of Q3 uses the distinct first sublist in each block, consecutive blocks and the repeated two- and three-letter sublists. None uses total endpoint zero. With nonzero endpoint the products of Fourier coefficients may differ across images. Keeping these products in the sum and interpolating \(F_0\) at the trivial-stabilizer witness is sufficient. The free middle block shifts preserve slack in written order and still produce each variable monomial in the prescribed exponent range. Every baseline scalar removed before combining words is nonzero and common to all surviving images for that schedule.

In (8), if \(u-\gamma u\in V\) for \(u\in L_V\), orthogonality gives \(\|\gamma u\|_D^2=\|u\|_D^2+\|u-\gamma u\|_D^2\), hence \(\gamma u=u\). This justifies removing only \(O(k^{m-1})\) unwanted diagonal incidences. The off-diagonal graph needs only bounded out-degree, since this gives the same bound on half the average undirected degree in every induced subgraph. Intersections with nonparallel covering slices have strictly smaller \(h\) by the double-annihilator hypothesis and maximality.

The external input [Evertse, Schlickewei and Schmidt, Theorem 1.1](https://arxiv.org/pdf/math/0409604#page=2) does give a bound uniform over nonzero complex coefficients in a multiplicative group of finite rank. Here the tuple of characters is an image of the finitely generated additive lattice \(V_{\mathbb Z}\). Minimal vanishing subsums remove the degenerate solutions, and each tuple preimage is a slice with at least one extra independent pairing condition. Combining coincident characters before taking subsums is essential and present. The invariant sums used in (9) have disjoint character sets for distinct orbits modulo \(L_V\), and positive constant ratios within coincident classes. Hence the linear dependence after testing at one endpoint cannot vanish identically on its whole slice.

## 3. The simultaneous Laurent recursion

With \(E A(u,j)=A(u,j-1)\), evaluating the defect at transverse offset \(z+b_0\) produces the desired term \(C_{b_0}(E)A_{y,z}\) with a minus sign inside the defect. Solving for this term gives precisely (11). Every other row term has a strictly larger transverse functional, including the term with scalar \(g(y)\). The shift operators commute, so each recursive expansion may consume one remaining copy of \(C(E)\), even after other \(C_b(E)\)'s occur. The procedure never divides by \(C\).

Disjointness of the tested lines for the whole family \((u,z)\) implies at most \(T\) active offsets for each row simultaneously over all endpoints. It is then impossible to visit \(T+1\) active offsets along a branch. Before discarding the inactive terms one must form a common exceptional set for all rows in the chosen ball. Its size is bounded at the fixed scale, however large compared with \(k^2\). The loss in longitudinal width is at most \(TM\) since at most one new Laurent factor is introduced per consumed power. The surviving maps of the defect space are common restrictions and shifts. Their scalar coefficients may vary with \(y\) without increasing the rank bound (12).

For the lower estimate, \(|d_0-d|\le 2W_0\), so spacing \(>4W_0\) and deletion of \(J+[-2W_0,2W_0]_{\mathbb Z}\) give distinct preimages off the exceptional set. All lie on one strict side of the reflection center, making the interpolation in (10) valid also in the two-sign case. There are at most \(k^2+1\) prescribed nodes per endpoint and no cross-endpoint interference. The coefficient \(\lambda_{d_0}\) survives at each selected test. The factor \(k^{r-1}\) from endpoint thinning therefore persists after convolution. I reran the [exact checks](stencil_checks.py), obtaining 4,224 coefficient comparisons and three exact isolated tests on 21 interpolation nodes.

## 4. Rank one and the final incidence count

Multiplying by the product of all \(z^d(g(y)-f(z))\) expresses each column in (14) by a polynomial combination of a fixed basis of the defects. A nonzero maximal minor yields a relation of bounded degrees at the fixed scale. A common factor can be cancelled outside its finite zero set as an \(L^2\) identity. In (16) symmetric Laurent powers remain independent after rescaling their argument. Their common additional filter is nonzero by Q3. Its order at zero is independent of the shift, which is needed in (18).

In the second relation the least time \(t_*\) gives the terms at \(Y=0\). Among those, the highest shift \(j_*\) is the leading diagonal in the system using the chosen state. The terms at smaller shifts gain order at least \(2t_*|j-j_*|-4k\) before state substitution, which costs at most \(2B_0|j-j_*|\). The strict inequality \(t_*>B_0+2k\) thus leaves positive order. Terms at larger shifts retain a positive power of \(Y\) since the state matrices involve only \(X\). This proves the nonzero determinant claim. The real-zero induction applies after clearing denominators because the remaining exponent pairs are distinct and real.

The defect incidence in Section 7 uses a unique extremal frequency in a connected component of the finite support and a unique maximizing letter. Both are valid with a generic real functional. The two-layer truncation gives at least \(j/2\) sites for a nonvanishing defect at a center, and the stated clean radius covers all the local uses of (13). The multiplicity count and subsequence argument require only monotonicity of \(L\). For a common stencil the row translated back by the unique maximal displacement sees the minimal support point alone. Reversibility gives a symmetric support graph for the ball arguments.

In the upper construction, [GU Section 4](../dimensions_20261227/growth_max_uniform.md) takes the finite group orbit on an independent regular label. Its free left action survives fixed points on the reduced angle torus. The invariance argument and [GB](../dimensions_20261227/growth_max_stencil_box.md) therefore use the invariant cutoff with the needed cell sizes. In the graph construction the stationary horizontal operator is positive semidefinite, so each diagonal entry is positive by the two-by-two principal minors and stochasticity. The longer holding displacement isolates a maximal-height site; self-adjointness gives the same kernel after squaring. These checks complete the review with the envelope adjustment above.
