# O7. Polynomial growth of the propagated operators suffices for finite Euclidean dimension

This is a general extension of [O4](orders.md) and [O5](orders_extension.md). The new part is a noncommuting replacement for [O3](orders_dictionary.md). It uses [the operator networks of O6](orders_network.md), [the placement theorem P](placement.md), [the symmetric routing lemma O2](orders_routing.md) and [the conditional probability construction O1](orders_replication.md).

## 1. Statement

On a closed connected smooth probability-volume manifold take a complete finite Laplace band \(V=\operatorname{span}\{1,f_1,\dots,f_m\}\) with centered real orthonormal eigenletters, \(m\ge1\). Fix a nonempty finite list \(t_a>0\), write \(K_a=e^{-t_a L}\), and let \(W\) be any real closed subspace reducing these heats, or its complexification. Include the unit \(f_0=1\) among the letters in the following test. Put
\[
            D_{p,a}=\Pi_W M_{f_p}K_a|_W,\qquad
            d(k)=\dim \operatorname{span}\{D_w:|w|\le k\}.        \tag{O7.1}
\]
Here \(w\) is a word in the finite list of pairs and includes the empty word. Distinct products may be linearly dependent. The test concerns dimension of operators, not only the dimension of the orbit of a preferred vector.

**Theorem O7.** Suppose \(d(k)\le C(1+k)^C\). Then there exists a finite-dimensional separated Euclidean comparison, at any fixed positive spacing, with common strictly positive stationary masses, bounded band labels and reversible stochastic bounded-jump steps \(P_a\) with the entire prescribed cutoffs. It has an isometry \(\mathcal U\) on the full smooth-side \(L^2\) preserving the unit, and for \(g_p=\mathcal U f_p\),
\[
 \begin{split}
 P_a\mathcal U&=\mathcal U K_a,\qquad
 \mathcal U^*M_{g_p}\mathcal U=M_{f_p},\\
 P_a M_{g_p}\mathcal U v&=\mathcal U K_a M_{f_p}v\quad(v\in W).
 \end{split}                                                      \tag{O7.2}
\]
One can use the entire lattice. One may in addition insist on **positive semidefinite steps at the original times** by [the tagged construction OG](review_growth.md). The direct version below allows negative complementary spectrum. It also gives positive semidefinite steps by a simpler squaring argument if (O7.1) is available at the half-times.

A constant-only band can be handled by enlarging the working cutoff through the first positive level, applying the theorem with zero working subspace, then restricting to the unit. Its propagation on all inputs follows from the heat intertwining. The point case is immediate. For \(W=\mathcal R_j\) this realizes all words through \(2j+3\) by [O5](orders_extension.md). The test is intrinsic to the record through \(2j+1\). For the entire reached space \(W=\overline{\bigcup_j\mathcal R_j}\) it realizes **all** positive-gap words. No extra symmetry, commutative product law for the \(D_{p,a}\), or choice of an observation dictionary on the microscopic sites is assumed.

**Equivalent uniform version.** In (O7.1) polynomial growth is equivalent to a uniform polynomial bound on the dimension of \(\operatorname{span}\{D_w v:|w|\le k\}\) over all \(v\in W\). To see sufficiency, let \(\mathcal A\) be the operator span at length \(k\), and choose \(v\) maximizing \(s=\dim\mathcal A v\). If \(B\in\mathcal A\) annihilates \(v\), then \({\rm ran}\,B\subset\mathcal A v\). Indeed append \(B(v+t u)\) to a basis list \(B_i(v+t u)\) for which \(B_i v\) form a basis of \(\mathcal A v\). Divide the last column by \(t\) and pass to zero. Dependence holds for every nonzero \(t\) and persists at zero. The kernel of the evaluation at \(v\) therefore has dimension at most \(s\sup_x\dim\mathcal A^* x\) by evaluating adjoints on a basis of \(\mathcal A v\). For these words reversing adjoints gives a leading heat, a product through length \(k-1\), and a final compressed letter, with only a fixed finite choice of the two ends. This bounds the adjoint orbit by a constant times the same polynomial. Adding \(s\) bounds \(\dim\mathcal A\).

## 2. A filtration protected against products in the forward direction

Work at the given times, without halving for the moment. On the **whole** smooth-side Hilbert space take the finite operator list
\[
          B_i\in\{K_a,\ \Pi_W M_{f_p}K_a:\ 1\le p\le m\}.
\]
Enlarge the alphabet for counting and the filtration by \(\Pi_W,I-\Pi_W\). Its word span through length \(k\) is polynomial. Indeed the heats preserve \(W,W^\perp\), and a projected letter leaves its output in \(W\). A nonzero word on \(W^\perp\) either stays there by pure heats or first enters \(W\) through one projected letter after a commuting product of heats. The remaining word acts on \(W\) by (O7.1). Projections can be removed by this splitting. The adjoint word span has the same bound.

Take \(R\) large. Set \(F_0\) equal to the full low spectral space of energies \(<R\), including the unit. For \(k\ge1\) take \(F_k\) to be the \(W,W^\perp\) projection closure of the span of the following finite-dimensional spaces:
\[
 \begin{gathered}
 F_{k-1},\quad {\bf1}_{[0,R(k+1))}(L)L^2,\quad
 B_i F_{k-1},\quad M_{f_p} F_{h(k)},\\
         B_w^* F_{h(k)}\ (|w|\le k),\qquad
                 h(k)=\lfloor\sqrt{k-1}\rfloor .                \tag{O7.3}
 \end{gathered}
\]
Here projection closure simply includes both projections. All vectors are smooth by spectral Sobolev contraction under \(\Pi_W\) and the use of smooth letters. Let \(N(k)=\dim F_k\). Unroll the forward recursion, using words in the enlarged alphabet of length at most \(2k+2\). Every inhomogeneous term at stages through \(k\) lies in the sum of the spectral prefix through \(R(k+1)\), the images of \(F_{h(k)}\) by the fixed multipliers and the adjoint word span through length \(k\). Hence
\[
                  N(k)\le C(1+k)^C\big(R^C+N(h(k))\big)
                               \le C'(R(1+k))^{C'} .
\]
The final induction is the one in [O4 §2](orders.md).

Take raw levels \(H_k=F_k\ominus F_{k-1}\) for \(k\ge1\), and \(H=F_0^\perp\). Their bases respect \(W\) and \(W^\perp\). Put \(E=W\cap H\). All the high cross terms \(h_{pi}\) of O1 lie in \(H_1\). The heats are tridiagonal and \(\|K_a|_{F_{k-1}^\perp}\|\le e^{-s_*Rk}\), \(s_*=\min_a t_a\). The full compressed multipliers \(A_p\) on \(H\) move at most one shell in the squared-endpoint shells of O3, by the slow clause \(M_{f_p} F_{h(k)}\) and self-adjointness as in O5.

The crucial estimate concerns the global operators with no inserted projections onto \(H\). For \(v\) in raw levels \([k,k']\), \(k\ge4\), every \(B_w v\) of length at most \(k-1\), including every intermediate product, lies in levels
\[
                [\,1+\lfloor\sqrt{k-2}\rfloor,\ k'+|w|\,].
                                                                  \tag{O7.4}
\]
The upper endpoint is forward inclusion. The lower one follows by testing against \(F_{h(k-1)}\) and using the reverse-word clause in \(F_{k-1}\). Every nonidentity letter begins with a heat acting on this protected range. Thus a product of \(l\) nonidentity letters of that length has norm there, on the original inputs, at most
\[
                          \exp(-c R\sqrt k\,l)                 \tag{O7.5}
\]
for a fixed \(c>0\) and large \(R\), absorbing the fixed multiplier norms. These statements apply to the original global list; compression at intermediate levels is unnecessary.

## 3. Preparing the input rows and choosing scales

Use the head and initial rows of [O4 §3](orders.md) on the shells just defined, with \(H_1\) containing the low cross terms and with the same column space (O4.3) for \(E=W\cap H\). No parity is assumed. Choose the fixed integers \(N,W_*\) there for the grouping and the head, writing \(W_*\) for the angle width to distinguish it from the present subspace \(W\). Reserve filling rows \(e_i\), \(e_i\pm e_j\) exactly as in O4 §5, now for pairs in shells at distance at most **twenty**. Split each specified initial or filling direction into individual shells and normalize nonzero pieces. Call the resulting unit vectors seeds. Give each initial or filling row and its seeds distinct labels, even if some smooth vectors coincide. All seeds belonging to one such row are siblings. There are boundedly many per row and at most \(C(Rk)^C\) through shell lower endpoint \(k\). The head uses direct expansions on bounded levels.

The next sections construct a connected system of equations on normalized directions, allowing disconnected components to be joined only for placement. We describe the parameter hierarchy explicitly. Let
\[
 M=2^{100(N+W_*+30)},\quad A=100 M,\quad
 0<\epsilon<\frac1{1000 A},\qquad
                 L(k)=\max\{L_h:L_h\le k^\epsilon\}.             \tag{O7.6}
\]
Use \(L(k)\) only above a sufficiently large fixed threshold. Then \(k^{\epsilon/2}<L(k)\le k^\epsilon\), with the lower bound weakened to \(\ge\) if desired. The number \(M\) is an upper bound on the fixed powers in the level comparisons below. Only a bounded number of squarings, before and after passing through a group of at most \(2N+2\) shells or one of the reserved pairs, is needed. Constants and the initial threshold in these estimates can be arbitrarily large but independent of \(R\).

At a stage of length \(L=L(k)\), use [O6](orders_network.md) on the global alphabet \(B_i\) (without the two extra projections), with
\[
                              D_L=\exp(R L^A).
\]
The stage starts with either a seed in the shell starting at \(k\), or a vector \(v=C e_i\), \(k=k_i\) the raw level of \(e_i\), and \(C\) an actual terminal symbol of a preceding stage, interpreted in its own normalization. Allow \(C=I\) for distinguished raw starts. A formal empty word gives the distinguished raw start itself. A nonempty terminal word keeps its length parameter and the actual terminal bit label. We include only starts produced from seeds and raw vectors by the rules below. All possible starts can equivalently be obtained by taking this closure in countably many steps.

## 4. A single stage

For input \(v\) split its raw coefficients into pieces by binary prefixes of the raw label, as in O6. Start with the whole support and end with singleton raw labels \(j\). During the first third of the interval supply the new raw label bits, including a tag if needed. During the last third erase the previous start code. Keep the chosen \(j\) after it is complete. Concurrently run the length-\(L\) mechanism of O6 from its unit. At tick \(t\) use the vectors
\[
                          C_t\,\Pi_I v ,                       \tag{O7.7}
\]
where \(C_t\) is a current operator symbol and \(I\) the current piece of the raw partition. On finishing the split select raw label \(j\) and use \(C_t e_j\) instead, transferring its coefficient \(\langle e_j,v\rangle\) to that transition. After this change the vector no longer depends on the previous start, so each old digit can be erased at its scheduled tick, merging coincident states. At the terminal tick enter the new start \(C_L e_j\) directly. All values use the actual operators on the original Hilbert space.

The directed relations implement each \(B_i\) on these vectors by combining a network transition and a partition refinement, as in O6. Every coefficient has modulus at most \(D_L^{-1}\), using \(\|v\|\le1\) verified below. The identity choice gives coefficient moduli at most one. It also gives finite decomposition trees: from an arbitrary partial-stage vertex advance only by identities through the end of that stage, and then for one entire next stage. The latter network starts at the unit and outputs only the unit. Its final singleton outputs are distinguished raw vectors, where decomposition stops. For bounded starting \(k\) instead expand into raw vectors directly for the identity and the required **high** operator actions, so the last finitely many layers do not need (O7.4).

**Support and norm verification.** Uniformly for large starts of level \(k\), the starting vector lies in levels \([c_1\sqrt k,C_1 k^2]\), and has norm at most one. A seed has this property directly. Inductively the next raw label satisfies
\[
                           c_1\sqrt k\le k_j\le C_1 k^2 .         \tag{O7.8}
\]
For a raw start reached at \(j\), the preceding \(L\) is at most \(C k_j^{2\epsilon}\). By (O7.4) its terminal word on \(e_j\) in fact lies in levels \([c_1\sqrt{k_j},k_j+L]\) with one fixed \(c_1\), say \(1/4\) at sufficiently large levels. This gives the induction with \(C_1=2\). Since \(2\epsilon A<1/4\), the \(D_L\) factors on this word are absorbed by (O7.5) for large levels. Its norm is at most one. Choose the stage threshold so any new small start coming from above that threshold is still large enough for these estimates. No other small starts with nonempty histories are inserted.

For the intermediate vectors before completing the raw split, use the same argument on \(\Pi_I v\) with lower level \(c_1\sqrt k\). It gives lower level \(c_2 k^{1/4}\), upper level \(C_2 k^2\) and suppression \(\exp(-c_3 R k^{1/4})\) for every nonempty word after the scaling, since \(\epsilon A<1/4\). This absorbs the polynomial absolute sum in O6. For a unit symbol the norm bound is immediate. After completing the raw split use the same estimate on \(e_j\), whose level satisfies (O7.8). Thus every intermediate direction has norm at most one. Its raw support lies in at most twenty consecutive shells, with endpoint difference strictly less than twenty: the preceding endpoints are between \(c_2 k^{1/4}\) and \(C_2 k^2\) at large \(k\), and the large threshold can ensure the bound throughout. Small direct starts are seeds, raw vectors or products just treated. Every directed \(B_i\) above the threshold stays in the high space, so the required high operator is exactly its global action there. At bounded levels direct expansion is possible since (O7.3) gives the forward support bound, and the extra projection from low to high just removes the low coordinates.

For later estimates assign each stage vertex scale \(n=k\) while its complete old label is needed, and \(n=k_j\) once erasure begins. At a raw start or seed use its own level parameter. The erasure convention is consistent under merging. Every nonzero directed target coefficient from scale \(n\), excluding identity decompositions, is bounded by
\[
                      C(Rn)^C \exp(-cR n^{\epsilon A/4}),       \tag{O7.9}
\]
since \(L(k)\ge k^{\epsilon/2}\) and \(n\le C k^2\), with an adjusted constant on bounded levels. In particular the last high-to-low column of (O4.4) occurs only at bounded levels and admits this estimate directly.

## 5. Timing of the outer labels and uniform growth

The graph here has an edge for every directed and identity term, ignoring signs and direction. Each time a start is represented, specify its code by the following data. A seed has an enumerated seed label. A raw start has the raw label \(i\) and, if present, the preceding length \(L'\) and its terminal symbol bits. Encode raw and seed indices by a binary label of length \(O(\log(2+k))\) and **one** tag from an alphabet of size \(\le CR^C\). This is possible by the count through each level, using an enumeration in increasing level in groups of \(\lceil C R^{C_0}\rceil\). For fixed stage length \(L\), all possible start levels \(k\), raw labels \(j\) and incoming lengths \(L'\) are bounded by fixed powers of \(L\) in their scale variables, by (O7.6) and (O7.8). Terminal symbols use \(O(\log(2L'))\) bits. Use a common predetermined layout for every start at the given length, padding to code lengths \(C_4\log_2(2L)\) depending only on \(L\), with the two tags for start and new raw label separate. Include a field for the preceding length when present. The hidden tag information determines the exact level as part of its enumeration.

Schedule the outer split and erasure only on ticks of exact valuation \(\lfloor(3/5)\log_2 L\rfloor\), in the first and last thirds respectively. O6 uses strictly lower valuations for nonbase events within this network. There are enough available ticks for the outer \(O(\log(2L))\) bits since \(L\) is large. Allocate one tick per tag. Thus across an interior tick the only large branching possibilities are from the two single tags, and all other births and erasures per tick are bounded. Within a stage each vertex is specified by the live code digits, tags, length and tick. In particular identifications during erasure are made after the old basis vector has disappeared from (O7.7). A terminal empty word \(C_L=I\) means the symbol obtained from the formal unit. There is exactly one formal empty terminal code for a fixed length in this construction. Indeed in a subinterval nonempty old and new words cannot yield an empty basis component, and the base convention retains the word. We only merge this special code across stage lengths, not words that happen to evaluate to the identity. At the terminal boundary the incoming raw code and the symbol are recoded deterministically as the next start. The remaining padded bits contain no choices.

Write \(L'\) for the length of a finished stage reaching a fixed raw \(j\) with \(k_j\) large. From (O7.6) and (O7.8),
\[
                 c\, k_j^{\epsilon/4}\le L'\le C k_j^{2\epsilon}.
                                                                  \tag{O7.10}
\]
Only boundedly many values of the form \(L_h\) occur in this interval, since \(\log L_h\) doubles at each step. Thus merging empty terminal codes across these lengths has bounded degree. Keep the nonempty histories distinct as specified above. In particular one never identifies two different lengths across a nonempty terminal label. For a fixed \(L',j\), coincident terminal data are already one state because all old labels have been erased. These conventions imply counts bounded by \(C(Rn)^C\) vertices through any scale \(n\), and bound all degrees by \(CR^C\). The count follows from the polynomial number of possible \(k,j,L,L'\) at these scales, the \(O(\log(2L))\) live bits and the fixed number of tags. Add the initial and potential filling rows as vertices joined to their corresponding seed vertices. This adds disjoint stars at seed starts. The direct terms on a fixed bounded range have polynomially many vertices in \(R\) and touch only a bounded range.

**Uniform graph estimate.** At every radius \(r\ge1\) each ball in this graph has at most \(C R^C(1+r)^C\) vertices. We give the details since a polynomial count from one distinguished layer would not suffice.

For paths lying in one interval of a fixed length, there are at most \(2r+1\) possible ticks. Within that tick window, the free operator digits at any one destination tick number \(O(\log(2+r))\) by O6. For the outer bits, either \(L^{3/5}\le C r\), in which case their entire count is \(O(\log(2+r))\), or at most a constant number of their event ticks can occur. The two tags add only a factor \(C R^C\) to the count. This reasoning is valid across all starts of the same length, since erasures discard labels and all other live digits persist. It proves the estimate for a path staying within a length interval, even if different starts produce the same interior state.

Call a stage short for this argument if \(L^{3/5}\le 100(r+1)\). All short-stage vertices globally have scales bounded by a fixed power of \(r+1\), by (O7.6) and (O7.8). Their total number is polynomial in \(R,r+1\). Include the fixed direct initial levels here. In any remaining stage the first and last \(2r+1\) transitions have no outer bit events, by the valuation schedule. The stage cannot be traversed from one end to the other in \(2r\) steps. The operator mechanism may still change its digits within these end regions.

Consider a path segment of length at most \(2r\) meeting only long stages and their common boundaries. If it crosses a seed boundary, its seed is frozen on that side of the interval. It can reach only that seed and its bounded set of siblings through their single initial row. There is no incoming preceding stage at a seed. At a raw boundary the raw index \(j\) is frozen on both sides. On the first part of the outgoing interval the entire start label is frozen. On the last part of the incoming interval all old labels are already erased and the raw code is fixed. Consequently a path meeting such a boundary can move only among terminal symbols for this **same** \(j\) and their attached initial pieces of outgoing intervals. For a fixed incoming length, passages into an outgoing interval return to the same terminal symbol, and passages to a different incoming length are possible only at the unique empty symbol. There are boundedly many such lengths by (O7.10). Projecting the portions spent in each incoming length onto its terminal window therefore gives at most a polynomial in \(r+1\) number of possible terminal labels, by O6. More explicitly all excursions into other lengths start and end at its empty terminal state, so replacing them by stationary visits gives a path in this one window from its first visited label, or from the empty label. For each boundary label the outgoing initial window has the same polynomial bound. An interior path not meeting a boundary was already handled by the fixed-interval count.

If a ball meets short stages, start these estimates from the short vertices it meets and their immediate neighbors, increasing the allowed length to \(2r\) on the long pieces. More explicitly, take the last short vertex on each path, with a reverse path via the center if necessary. There are polynomially many such choices, and the preceding estimates for long segments use no constants depending on their initial scales. This proves the uniform estimate. Adding any of the direct edges from an initial row to the children of its seeds costs at most a factor two in path length, by comparison with the graph having the seed edge and then the child edge. The same estimate holds after a bounded number of copies of every direction with edges between copies, or after adding a polynomial number of bounded-level rows to a bounded region.

## 6. Converting growth to positions with radius control

We use the following consequence of [P](placement.md). Suppose a graph depending on \(R\) has \(\sup_v |B_r(v)|\le C R^C(1+r)^C\), and its vertices have integer scales \(n_v\ge1\) with at most \(C(Rn)^C\) vertices through scale \(n\). For any fixed \(\zeta>0\) there is a fixed Euclidean dimension \(d\) and grid addresses of multiplicity at most \(C'R^{C'}\), with edge displacement bounded independently of \(R\) and
\[
                          \|z_v\|_\infty\le C' n_v^\zeta .      \tag{O7.11}
\]

First attach each old vertex by a private path of length \(\lceil n_v^\zeta\rceil\) to an auxiliary integer orthant. Choose its attachment point at distance \(O(n_v^\zeta)\) from the origin by enumeration through increasing \(n_v\), using polynomial multiplicity in \(R\) and sufficiently large fixed dimension as in [O3](orders_dictionary.md). Add ordinary grid adjacency on the orthant. The enlarged graph still has the uniform polynomial bound, with changed powers. Indeed globally only polynomially many paths have length \(\le 2r\), in \(R,r+1\). Seed the estimate with their endpoints, the root of the ball and, if it lies in a longer path, that path's endpoints. A longer path cannot be crossed in \(2r\) steps. The portions of a ball in the two old graphs are thus covered by polynomially many old or grid balls of radius at most \(2r\), and at most \(2r+1\) vertices per incident path are then needed. The number of incident paths per vertex is polynomial in \(R\). This proves the claimed growth.

For precision about uniformity in P, choose the target integer dimension above the power of \(1+r\) in the enlarged volume bound. In its density argument stop at level \(j_0=\lceil C_5\log_2(2R)\rceil\). With \(C_5\) sufficiently large the graph ball estimates at every \(2^j,\ j\ge j_0\), are bounded by a **fixed** constant times a strictly smaller power of \(2^j\) than the target dimension, absorbing \(R^C\). Thus the Lipschitz constants in P are uniform. In the final rounding keep the floors of the bounded-Lipschitz map before the tie-breaking expansion. The occupancy bound \(M_0\) of that proof is polynomial in \(2^{j_0}\), hence in \(R\). Indeed the last controlled cube has side \(2^{j_0-1}\) and bounded density. The same compactness argument applies with this bounded occupancy on the countable graph. Translating the auxiliary origin to zero gives (O7.11). One may put every head row exactly at the origin since bounded scales already have bounded addresses. This argument uses the conclusion of P only in its strict-exponent case.

## 7. Completing the frame and the symmetric equations

Give each direction \(v\) from the stage construction, including the seeds and distinguished raw vectors, a zero-tuple slot and the \(2m\) slots with tuples \(\pm c_0 e_p\) as in O4 §5. All use the same power weight \(c_3(Rn)^{-C_3}\) where \(n\) is their assigned scale. The total added ordinary Gram can be made to have arbitrarily small absolute row sums uniformly in \(R\). Indeed their number and each raw support size through scale \(n\) are polynomial in \(R,n\), and their norms are at most one. The added weighted Grams vanish. Since the support of each added vector meets at most twenty consecutive shells, the reserved pairs suffice to fill every off-diagonal and then diagonal Gram entry exactly as in O4 §5. Filling amplitudes never enter denominators.

Use \(F,G_a,L'\) as in (O4.3), with \(T_a=K_a|_H\). The frame identities give the compatibility of [O2](orders_routing.md). To represent the first target component use the \(K_a\) relation for the corresponding direction, or the sum of such relations on its initial seed pieces. To represent the \(p\)-th middle component use the relation for \(\Pi_W M_{f_p}K_a\) and isolate the \(E\) projection of each resulting child by subtracting its zero-tuple row from its \(+c_0e_p\) row and dividing by \(c_0\). This works even if a child is not wholly in \(E\). All direct terms on bounded levels use the raw basis. The last component is confined to bounded levels by heat tridiagonality and support. The selected distinguished raw basis for the column space is the same triangular basis as in O4, with the extra tuple directions only for raw vectors in \(E\). For an identity decomposition first split an arbitrary initial tuple at each seed. With \(r(v,d)=(v,(d_p\Pi_E v)_p,0)\), use \(r(v,d)=r(v,0)+\sum_p(d_p/c_0)[r(v,c_0 e_p)-r(v,0)]\). Carry only the standard tuples down the identity trees and resolve them into the basis on raw directions. A raw direction in \(E^\perp\) has identical column direction for every tuple. This uses only coincident or boundedly close vertices in the graph of §5. The assignment \(\gamma_i=1\) on original and filling rows, and the power weights on the other rows, has the same meaning as in O4.

Here are the bounds for O2. For a directed term of source scale \(n\), every scale \(q\) occurring at either endpoint and on the two identity trees satisfies
\[
                  c n^{1/M}\le q\le C n^M .                    \tag{O7.12}
\]
Indeed one stage changes the level by at most a square in either direction by (O7.8), up to constants. An identity decomposition after a directed choice requires at most a partial stage and a full identity stage, allowing one more stage if the original choice has just crossed a boundary. The original seed split covers at most \(2N+2\) consecutive shells or a pair at distance at most twenty. These changes require fewer than the number of squarings allowed in (O7.6). Small layers and the head contribute only constants. Thus all relative powers in (O7.12) are independent of \(\epsilon\). Each path has length at most \(C n^{M\epsilon}\), each relation has at most \(CR^C\) terms and all products of coefficients on identity paths are bounded by \(\exp(C n^{M\epsilon}\log(2Rn))\), as are the tree sizes. This suffices for the alternative in O2 because \(M\epsilon<\epsilon A/4\) in (O7.9).

Apply §6 to the graph of the directed terms and identity expansions. Use parameters
\[
                        \nu=\epsilon/10,\qquad
                        0<\zeta<\nu/(10M^2).
\]
Choose the radius \(B_i\) of a starting row at level \(k\) to be \(\lceil C_6 k^\nu\rceil\). Use this on its whole first third. On the last third of the stage use \(\lceil C_6 k_j^\nu\rceil\) for the selected new raw level. During the middle third both labels are retained, so interpolate the two radii linearly and round up. This rule is consistent after erasure because it uses only the new level there. The change per transition is bounded since \(k_j\le C k^2\) and \(L(k)\ge k^{\epsilon/2}\). Give the head radius \(\lceil C_6\rceil\) and the initial and filling rows the starting radius of their smallest shell endpoint. A directed expansion into their seed children can only increase this radius up to bounded drops. Handling the finite initial levels directly also costs bounded drops. All radii are polynomially bounded at their scales. By (O7.12) every address on either tree is \(O(n^{M\zeta})\), and every corresponding radius is at least \(c C_6 n^{\nu/M}\), applying the same level comparison to both labels in the interpolation region. Thus a fixed large \(C_6\) gives (O2.1) and covers each row's own address.

All hypotheses of O2 now hold with common data for the finite list of targets. Duplicating the scalar rows, retaining their tuples, and compressing back the head give the exact signed equations (O1.1) and exponentially small high norms. In [O1](orders_replication.md) use the given times as its working times and stop **before the final squaring**. The stochastic steps there are reversible with absolute complementary norm strictly below the required cutoffs and give precisely (O7.2), since \(W\subset{\rm low}\oplus E\). If one starts at half times under the additional hypothesis, squaring gives positive semidefinite listed steps. For positive semidefinite steps under just (O7.1), use the independent [tagged factorization OG](review_growth.md) at this stage. The claims about words follow by the same pairing as in [O5](orders_extension.md) and iteration on the entire reached space when that is the chosen \(W\). This proves O7. \(\square\)

The hypothesis can also be tested by requiring polynomial orbit growth separately at **every** \(v\in W\), with constants and degrees initially allowed to depend on \(v\). Indeed the sets on which all ranks are bounded by \(b(1+k)^b\), for positive integers \(b\), are closed by the finite Gram tests. Baire gives one such bound on an open ball. Writing an arbitrary vector up to scaling as a difference of two vectors in that ball gives twice this uniform bound. The same argument works in the Fréchet space of smooth vectors in \(W\), followed by density in \(L^2\). Polynomial growth only at a single vector, or only on a dense algebraic span without this completeness assumption, is not covered by this argument. The [nonlocal example O8](orders_counterexample.md) separates these conditions outside the Laplace–Beltrami class.
