# Finite spectral patches and sharp finite-order jump bounds

**Verdict.** [AJ1 and AJ2](audit_pure.md) pass, including the fixed integer endpoint, with the freely chosen high-rank quantifier of [F](../dcet2/lead_frame.md). Section 1 checks closedness and gives a direct replacement for the interpolation step. Sections 2–5 give a different finite-order result. For a flat torus the jump needed to maintain a fixed observation depth has a sharp logarithmic penalty at the visible dimension. A finite comparison of optimal cardinality and diameter realizes this bound.

## 1. Audit of AJ1 and AJ2

The number used for \(K'\) in the necessity proof can bound the **whole** enlarged edge list in [PU4](unbounded_review_pp.md), including labels whose coefficient happens to vanish. The stage constraints count nonzero coefficients only. For a fixed label \(\lambda\) use the cardinal polynomial on its original group. Each numerator has coefficient sum at most \(1+K'\) about the group's initial level and each denominator is at least \(\delta_\lambda\). This proves (AJ3), including a singleton group with the empty product equal to one. For the one-point spectrum take \(\delta_0=1\). Every fixed column has a generating list of finite projected words by taking the spectral projections in F and using finite multiplicity at its endpoint. Estimating each row operation on a closed \(l\)-ball gives exactly the cost in (AJ2). Intermediate energies in this calculation can lie beyond the current \(F_R\). The constants for the basis are computed from their actual finite word presentations before restricting the variables.

Here is a short direct check of (AJ6)–(AJ7) in the necessary direction. Extend the values by zero on the entire spectrum and consider an original group \(G\), including any labels omitted at the stage. For any sublist of diameter at most one there is a common integer-centered window of radius one, for example with center the ceiling of the first node. Its divided difference is bounded by \(2^{-c\lambda_G}\). For diameter greater than one the ordinary recursion divides by a number greater than one. Induction bounds every order-\(k\) difference on the group by \(2^k 2^{-c\lambda_G}\). Newton interpolation and conversion to powers centered at \(\lambda_G\) cost only a fixed factor by the group diameter and cardinality bounds. Apply PU13 and sum over at most \(K'\) groups. This proves (AJ7) after one enlargement of \(C\), independent of how the exhaustion cuts the original groups. Only finitely many nontrivial windows enter (AJ6), and its degree-zero tests bound each free variable. In the converse, testing a fixed compactly supported smooth function eventually uses its whole spectral restriction. For a surviving edge take the union of its surviving coefficient labels and endpoint labels. Centered powers through degree \(K'+2K-1\) times cutoffs equal to one on the group hull and supported in its \(1/3\)-neighborhood have the stated weighted derivative bound. This recovers PU13 on the enlarged list without assuming persistence of any old group.

Equivalently one may replace (AJ6)–(AJ7) by only these cutoff tests. Use every pair of reached endpoints \(a\le b\) in \(F_R\) with \(b-a\le K'+2K\) and with all reached levels in \([a-1/3,b+1/3]\) included in \(F_R\). Test the functional on
\[
        (z-a)^k\psi_{a,b}(z),\qquad 0\le k<K'+2K,
\]
with right sides \(C2^{c\lceil a\rceil}\) and the same endpoint weights. The cutoff equals one on the interval and declines to zero on the two shoulders of width \(1/3\). A polynomial transition from zero to one on the rescaled unit interval is the normalized integral of \(u^{K'}(1-u)^{K'}\). The resulting functions are \(C^{K'}\), with all derivatives through \(K'\) uniformly bounded before exponential weighting. Necessity follows from the preceding argument and the divided-difference mean-value formula, after enlarging \(C\). Every final group hull eventually occurs with its entire collar, proving sufficiency. This variant retains (AJ4) for compact extraction and avoids vertex enumeration of the divided-difference polytope.

For (AJ5), \(P_-\) commutes with all spectral cutoffs. On the output side the factor multiplied by \(A_p\) already lies in the one fixed level \(\lambda\). Pairing the equation with a shorter input \(v\) uses \(\langle v_{x,\lambda},A_p v\rangle\), available even at order \(2j\). Thus unseen higher coordinates cannot contribute to a fixed equation. Finite mark bounds and (AJ4) give compactness at every fixed coordinate. Any violation of the support counts is witnessed on finitely many coordinates. For (AJ8), first fix the columns, pass on a fixed ball of radius \(r\), and bound the remaining terms uniformly by \(A_iA_j T_r\), with a factor \(M\) for compressions. Then let \(r\) increase. The unit therefore retains mass one. No uniform estimate in the moving column index is required.

The limiting positive vertices need not contain the old root. On crossing edges (AJ4) forces all coefficients to vanish. Starting from the unit and iterating the shorter-input equations then gives zero rows at deleted vertices. Finite degree and unit total make the sum of all edge capacities finite, so exhaustion extends the cut test to any positive component. A nontrivial split contradicts the test. Retaining all induced power edges on the surviving vertices preserves jumps up to the factor \(l\), even when a shortest path used a zero vertex. Exponential decay in the new graph follows afresh by PU1. In AJ2 there is no deletion, since signed zero-unit rows can participate. Fixed graph powers and bounded duplication preserve each power or power-log upper bound up to constants. A positive rational exponent uses an integer majorant \(p\ge1\). A finite graph passes every positive power after changing constants and gives infimum zero.

At all orders the bounded selector identities give square summability successively on every projected word. Symmetry gives orthogonality across levels and intertwining of the Gram blocks along each projected multiplication. The normalized unit then forces the entire Gram. At odd finite depth the extra nonconstant compression pairs the selector equation on shorter inputs with any final row column, forcing the Gram to fix the resulting projected words. Unit letters can be omitted. At even finite depth this argument only transfers along pairs whose lengths sum to at most \(j\). The separate (AJ8) conditions cover all remaining entries. For example, on the circle with the first sine and cosine band, take \(2j\) equally spaced nodes with uniform masses and ordinary evaluation of modes through degree \(j\), \(j\ge2\). Use the true evaluation marks. The discrete Fourier projections onto the real pairs of residues \(\pm h\) for \(0\le h\le j\) give symmetric selectors for \(h^2\), including the one-dimensional Nyquist residue. On shorter inputs the product lies in degree at most \(j\), so both selector equations hold exactly. Yet the last sine column vanishes and the normalized last cosine has squared norm two. Replicating all points twice makes every partial row norm at most one. On the replicas lift projections by the constant-copy isometry. The finite complete graph meets all localization, placement, cut and coefficient bounds for some constants. Thus transfer alone really can lose a final Gram entry.

## 2. A sharp depth versus displacement theorem

Fix a nonconstant complete heat band on a flat torus. Let \(r\ge1\) be the rank of the group generated by the observed frequencies. At any prescribed single positive step or compact positive interval of steps, write \(J_{N,n}\) for the infimum jump cap divided by the fixed separation in \(n\ge1\) Euclidean coordinates, with the complete cutoffs and all mixed positive-gap words through order \(N\). Then
\[
 J_{N,n}\asymp
 \begin{cases}
 N^{r/n-1},&n<r,\\
 (1+\log N)^{1/r},&n=r,\\
 1,&n>r .
 \end{cases}                                                     \tag{AP1}
\]
The upper bound uses **finite** models with \(\asymp N^r\) sites and diameter in spacing units \(\asymp N^{r/n}\), simultaneously optimal. The steps can be commuting and positive semidefinite, with bounded observed labels uniformly in \(N\). For the four-torus with full visible rank the critical jump is of order \((1+\log N)^{1/4}\). Constants may depend on the source, the band, \(n\) and the fixed interval. The lower jump bound uses any single time from the interval and its constants are independent of that time. The all-order model in dimension \(r+1\) remains a separate statement.

## 3. Local Fourier interpolation within the observation depth

Use one listed step. Write \(W_j\) as in F with \(j=\lfloor N/2\rfloor\). After complexifying, \(W_l\) is exactly the span of characters with frequency of word length at most \(l\) in the finite symmetric generating set of the observed frequencies. This follows by multiplication of characters and nonzero heat eigenvalues. In particular \(\dim W_l\asymp(1+l)^r\), by lattice coordinates and \(r\) independent generators. Let \(h_x\in W_j\) be the evaluation row of the isometry in stationary coordinates, with constant coefficient one. Let \(P_l\) project to \(W_l\). For a signed observed frequency or zero, write \(A_s=M_{\chi_s}K\) with \(K\chi_p=e^{-Q(p)}\chi_p\), \(Q\) positive definite on the generated group, and \(D\) its polar bilinear form. The adjoint of F1 gives
\[
 P_l A_s P_{l+1}h_x \in \operatorname{span}\{P_l h_y:y\in B_1(x)\},
                    \qquad 0\le l<j .
\]
Indeed \(P_l A_s=P_l A_s P_{l+1}\) by the word lengths, and the conjugate letter is available. Iterating, every length-\(b\) forward word applied to \(h_x\), projected to \(W_m\), lies in the span of \(P_m h_y\) on \(B_b(x)\) if \(b+m\le j\). Intermediate projections introduce no loss by the same identity.

Set \(m=\lfloor j/3\rfloor\). The zero-endpoint words of [C6, §1](../reconstruction_20261226/dimension_count_flat.md) of length \(b=2g\lceil\sqrt m\rceil\), where \(g\) is the number of unsigned generators, realize all multipliers
\[
            e^{-bQ(p)} e^{-2D(p,S)}
\]
up to individual nonzero constant factors, for every \(S\) of word length at most \(m\). Explicitly use a separate block of \(2\lceil\sqrt m\rceil\) consecutive weights for each generator. Opposite letters on symmetric pairs, or two zeros, yield the signed sums of consecutive odd integers, filling the whole integer interval from \(-\lceil\sqrt m\rceil^2\) to \(+\lceil\sqrt m\rceil^2\). Each block has zero net shift. No basis subset of the generators is needed.

Take \(S=-q\) for every \(q\) in this same frequency ball. The matrix \((e^{2D(p,q)})_{p,q}\) is strictly positive definite by expansion into tensor powers followed by polynomial interpolation on a finite set of distinct points. A linear combination of length-\(b\) words therefore acts as the projection onto the constant on \(W_m\). On \(h_x\) all initial frequencies outside this ball still lie outside it after the zero-endpoint words. Hence every \(B_b(x)\) spans the unit after projecting its rows to \(W_m\), provided \(N\) is sufficiently large. Now apply any \(s\le m/2\) further forward letters, projecting initially to \(W_{m-s}\) at the output, then to the common \(W_{\lfloor m/2\rfloor}\). The character reached from the unit is merely rescaled by a nonzero number. Consequently the **same** row assignment \(P_{\lfloor m/2\rfloor}h_y\) satisfies
\[
        W_s\subset\operatorname{span}\{P_{\lfloor m/2\rfloor}h_y:
                              y\in B_{b+s}(x)\}
          \quad(0\le s\le \lfloor m/2\rfloor,\ \text{every }x).     \tag{AP2}
\]

Let \(J\) be the jump in spacing units. It is at least one by nontriviality and the strict centered spectral upper bound. Packing and (AP2) at the top scale give \(J^n\gtrsim N^{r-n}\). To get the critical factor, take scales \(R_i=R_0 8^i\) from \(R_0=\lceil 16(b+1)\rceil\) through the last \(R_k\le m\). The nested nets of [O9](../dcet2/orders_return.md) starting at the full graph one level earlier give cubes containing \(B_{\lfloor R_i/4\rfloor}\) around their centers, contained in \(B_{2R_i}\). Indeed the total drift before selecting the level-\(i\) parent is less than \(R_i/7\), ensuring the nearest-parent choice on the inner ball. Every such cube spans a common subspace of dimension \(d_i\ge cR_i^r\) by taking \(s=\lfloor R_i/8\rfloor\). Use \(d_i=\lfloor cR_i^r\rfloor\) with a sufficiently small fixed \(c\). For a top cube \(Q_*\) let \(A_i\) count its level-\(i\) descendants. Then
\[
 |Q_*|\ge\sum_{i<k}d_i(A_i-A_{i+1})
 =d_0 A_0+\sum_{0<i<k}(d_i-d_{i-1})A_i-d_{k-1}.
\]
This counts the loss in rank when child spans have a common intersection. Since \(d_{k-1}\le |Q_*|\) and \(A_i\gtrsim |Q_*|/(J R_i)^n\) by packing, it gives \(J^n\gtrsim\sum_{0<i<k} R_i^{r-n}\). For \(r=n\) there are \(\asymp\log N\) terms, as claimed. The Gram rank \(\dim W_j\) also gives the required cardinality lower bound, hence the diameter bound by packing.


## 4. Finite spatial construction at the three exponents

Here is the upper construction in a slightly wider setting. It works for any smooth compact source with bounded-change labels in [D, (1)](../dimensions_20261227/duality_max.md) of dimension \(r\). A torus reduces to this setting by using the generated lattice with the restricted quadratic form and the real sine and cosine basis, labeled by componentwise absolute values of frequency coordinates. This reduction has the same band and all word integrals. In the wider setting the upper bounds hold without the lower-rank assertion.

To avoid conflict with the order \(N\), call the mixing power in D \(P\). Retain every basis index of label height at most \(R=C_0+lN\), with \(l\) the fixed label change bound and \(C_0\) a sufficiently large fixed integer. Use types \(u\in\{0,\ldots,T\}^r\) with \(T=R+2\), \(t=\|u\|_\infty\). This includes all types needed by the final tensor profiles of D (9). The spatial base is the finite torus \(X=(\mathbb Z/M\mathbb Z)^n\) with \(M\) dyadic, chosen by rounding up
\[
 M\asymp
 \begin{cases}
  8T,& n<r,\\
  T/(1+\log T)^{1/r},&n=r,\\
  C_1T^{r/n},&n>r ,
 \end{cases}
\]
using a large fixed \(C_1\) in the last case. The bounded small values of \(T\) may be handled by increasing \(C_0\). Distances here use cyclic sup distance. For each type partition the base into cells. Take one cluster per cell and type, with location \(F_u(C)\) in \(X\). At \(t=0,1\) use singleton cells at their original locations.

We need displacement \(O(t+1)\) from a cell point to the cluster, bounded change of location when varying \(u\) by one in sup norm at a common base point, and nested partitions whose consecutive child counts are uniformly bounded. We also require the number of clusters at any location to be \(O(H)\), where
\[
 H=\begin{cases}T^{r-n},&n<r,\\ 1+\log T,&n=r,\\1,&n>r.\end{cases}
\]
All bounds except the occupancy are independent of the growing type cap, including the number and diameter of the clusters of one unit type face over a coarsest cell. The latter follows by nesting and comparison at a common base point with a coarsest representative.

**When \(n\le r\)** use the spatial part of [E, §5](../dimensions_20261227/duality_max_growth.md). For \(2\le t\le M\), choose \(q\le t-1<2q\) dyadic and put \(s=t-1-q\). In \([0,M)^n\) use cubes of side \(2q\), lower corner \(2qh\), center \(c=(2h+\mathbf1)q\) and signs \(\sigma_i=(-1)^{h_i}\). The location modulo \(M\) is
\[
        c+\sigma s+(0,u_1-u_r,\ldots,u_{n-1}-u_r).
\]
The center path reaches the parent center in one further tick at the seam. Cell displacement and bounded increments follow directly, including the changes of the offset. At fixed location and scale there are only \(O_n(1)\) possible cells, since the center is within \(O(q)\) cyclic distance. The first coordinate fixes \(s\) for each such cell. The residues of the \(n-1\) differences each have \(O(1)\) lifts in \([-t,t]\). With the differences fixed and \(t\) known, the remaining count is \(O((1+q)^{r-n})\). Indeed if the maximum occurs among the constrained coordinates or \(u_r\), then \(u_r\) is determined. If it occurs elsewhere, one free coordinate is fixed and \(u_r\) may vary. Summing over dyadic \(q\) gives \(O(H)\).

For \(t>M\), needed only when \(n=r\), take the whole base as one cell and use
\[
              (t-1)\mathbf 1+(0,u_1-u_r,\ldots,u_{r-1}-u_r)
                       \pmod M .
\]
This continues the seam since at \(t=M\) the unshifted center path is \((M-1)\mathbf 1\). Each location fixes the residues of \(t\) and all the differences. Their lifts determine \(u\), so this costs \(O((1+T/M)^r)=O(H)\).

**When \(n>r\)** use [D, §2](../dimensions_20261227/duality_max.md) modulo \(M\) through \(2\le t<2M\). Take \(2q\le t<4q\), \(s=t-2q\), the same cells of side \(2q\), and \(v=(u_i-u_r)_{1\le i<r}\). Move the center by \(\sigma_i\min(s,q)\) on every axis except the second, on which the motion is \(\sigma_2\max(s-q,0)\). Add \(v\) on axes \(3,\ldots,r+1\). These changes have the same nesting and bounded displacement properties. In the first half of a scale the second coordinate is an odd multiple of \(q\), and in the second half the first is an odd multiple of \(2q\). These determine the scale from the residue, allowing the last \(2q=M\) separately. For each of the boundedly many possible cells the running coordinate determines \(s\) within its half. Each component of \(v\) has only boundedly many lifts, and \((t,v)\) determines the whole type.

At \(t=2M\) all cells have merged and the unshifted center path reaches zero modulo \(M\). On this and subsequent types put \(\tau=t-2M\), \(w=(\tau,v)\). Use \(w\) on axes \(1,3,\ldots,r+1\). On the remaining \(n-r\) axes use
\[
           \left\lfloor B\big(\tau,\min(1,\tau/M)v\big)\right\rfloor
                      \pmod M ,
\]
with \(B\) an \((n-r)\times r\) matrix in \([0,1]\). This joins the seam with bounded changes, including during the ramp because \(\|v\|_\infty\le3M\) there. For \(0\le\tau<M\), residues of \(w\) give only bounded multiplicity. For \(\tau\ge M\) choose \(B\) so that
\[
  \operatorname{dist}_\infty(Bk,\mathbb Z^{n-r})>1/M
        \quad\left(0<\|k\|_\infty\le 2T/M,\ k\in\mathbb Z^r\right).
\]
For independent uniform entries the failure probability is at most \(C_{n,r} T^r/M^n<1\) for large \(C_1\), since the dot product with any nonzero integer vector is uniform modulo one in each row. If the index set is empty there is no condition. Coincident addresses for two post-ramp types would imply \(w-w'=Mk\) with the forbidden approximation, unless \(k=0\). This proves the occupancy bound.

## 5. Uniform stochastic parameters and the final lattice

Use type probabilities \(p_u\propto\delta^t\) on the finite type cube. Give the base the product probability \(\mu(x)\propto\beta^{\sum_i d_{\rm cyc}(x_i,0)}\), say \(\beta=1/32\). Each cluster has mass \(p_u\mu(C)\). Neighbor mass ratios on the base are bounded independently of \(M\). A uniformly gapped positive semidefinite stochastic base step is the product of the one-coordinate parent motions of D §4, with parent toward zero and one choice at the antipode. The finite tree has at most two children per vertex, with child-to-parent mass ratio \(\beta\). Thus the parent pullback off zero has norm at most \(\sqrt{2\beta}\). With parent probability \(2/5\), child probability \(2\beta/5\) and holding otherwise, D's factorization gives positivity and centered upper bound \(1-(2/5)(1-\sqrt{2\beta})^2\). The bound on the subspace vanishing at zero suffices by intersecting that subspace with the plane generated by a centered test vector and the constant. The product retains this bound.

Route the mass \(\delta^t\mu(x)\) for each \(t\ge2\) from \(F_u(x)\) back to \(x\) on shortest base paths. The total outgoing amount at \(y\) is bounded by
\[
  \mu(y)\sum_{t\ge2}(1+t)^r\delta^t
             (2C(t+1)+1)^n\beta^{-nC(t+1)}
       \le \delta\mu(y)/2
\]
for a fixed sufficiently small \(\delta>0\), using the displacement constant \(C\). Split the type \((1,0,\ldots,0)\) at \(y\) according to its outgoing amounts, moving each piece by at most one and keeping the rest in place, exactly as in D2. By net flow the total location mass is now \(\mu(y)\). The head proportion is exactly \(p_0\), with \(p_0,1-p_0\) bounded below uniformly. Grouping by original bases on any unit type face \(A\), the conditional type proportions over a coarsest cell are \(p_u/p_A\), where \(p_A=\sum_{u\in A}p_u\). The split increases occupancy by a fixed factor.

For clarity the uniform constants in the remaining use of [D, §§4–6](../dimensions_20261227/duality_max.md) are as follows. Average the identity, the location projection, the unit-face averaging step with diagonal fill, and the lifted base step with equal weights. Their \(P\)-th power \(B_0\) has centered norm below \(e^{-t_1\Lambda}\) for a fixed \(P\), by the base gap. It dominates each location projection and each individual face projection entrywise by fixed positive multiples, since at most \(3^r\) faces meet a type. Only faces inside the type cube enter. All steps have uniformly bounded cyclic displacement. Apply D (9)–(13) on the finite type cube, taking the common profile \((\sqrt{p_u})_u\), the rotation to the head, a plateau, then the moving tensor profiles. The tensor supports fit since every retained index has height at most \(R\) and \(T>R+1\). The uniform domination constant for the channel steps \(W_i\) by \(B_0\) depends only on \(P,p_0^{-1},(1-p_0)^{-1},2^r/\delta,3^r\). The conditional profile identities therefore hold with constants independent of \(R\).

Choose the low height, perturbation size and rotation length as in D (8), using those uniform bounds, the fixed positive kernel minimum, and the full absolutely summable heat majorant on the interval. Increase \(C_0\) to include the low part and the plateau. D (14)–(16) use a uniformly bounded number of conditional atoms per cluster, since the active count depends only on the fixed profiles and the label multiplicity. In the positivity estimate of D (17) the omitted indices are included in the same high tail of the smooth kernel. The retained steps are an orthogonal sum of \(B_0\), the channel matrices \(e^{-t\lambda_i}W_i\), and zero. Hence positivity, reversibility, commutation and the complete cutoff follow exactly as in D. The propagation on an input basis vector gives the true multiplier followed by heat whenever its product with the observed letter lies in the retained span. Every vector reached before a required multiplication through order \(N\) has this property by the height bound \(C_0+lN\). Thus all requested words agree exactly.

Fold each cycle into a line by the cyclic ordering \(0,2,\ldots,M-2,M-1,M-3,\ldots,1\). Adjacent cyclic positions differ by at most two in the line. Each base location has a head and at most \(C H\) atoms. By splitting positive masses into identical copies make the count at every location exactly \(b^n\), \(b=\lceil(CH)^{1/n}\rceil\). As in D §6 split the destination probabilities proportionally, adding only zero spectral directions. Place each such group in its own block of side \(b\) on the lattice at the prescribed spacing. This fills a box of side \(Mb\), uses \((Mb)^n\asymp T^r\) atoms and has jump in spacing units \(O(b)\). This proves (AP1) and the simultaneous upper bounds. No assertion about a uniform positive transition floor or the presence of every lattice nearest-neighbor edge is needed.
