# Local algebra, rooted tests and autonomous Gaussian heat

This note checks [the root and line arguments](tail-line.md) and [the sparse realization and semigroup examples](collapse.md), then studies the autonomous examples of [G7 and G9–G10](graded.md). Word comparisons use one independent site likelihood per observed tick. All spacings and jump caps are fixed.

**Results.** The four-torus binary experiment G7 needs all 21 coordinates even in a directed model if the difference between its two prediction spaces is finite dimensional in the sense of (A1), or more generally has the local projection in A1. Under stationary concentration a candidate in 20 coordinates must have volume-order nonlocal dependencies in **both** orientations, quantified in A2. A3 shortens simultaneous diagonal tests on a remote group ball of radius \(L\) to \(O(L^{5/7})\) ticks. A4 rules out a critical construction by changing the linear basis in CS.

A5–A8 concern a separate question. The G7 scalar word law has no ordinary heat realization in any smooth dimension. The rotated-pair examples of CG, CT, CX and CC are excluded too. An ordinary heat step with finite affine Fourier moves and the nearly invariant offset sets of A8 must already be flat on those coordinates. A9 gives dimension-dependent lower tails and slow convergence of the rooted tests even at the attained dimension for G9–G10.

I do not know whether the directed 20-dimensional model exists outside the exclusions of A1–A4, nor a finite example with directed minimum above smooth dimension for the ordinary Laplace–Beltrami heat law. In particular a large value in (A7) is a necessary condition at the critical dimension, not a construction.

## 1. Checks of the rooted and line tests

I found no change needed to TL, TP, TS, TN, TD or TA under the stated hypotheses. The following are the points most relevant to the dimension problem.

* In TL the first-return budget supplies positive recurrence, but the loop inequalities alone do not compare the entire rooted future. Summation over continuations and Cesàro averaging cost the extra factor \(1/p\) for \(p=1/\mathbb E_o\tau\). A second average over initial shifts compares the stationary cycle law. This is enough because absolute continuity against an ergodic law fixes any stationary probability, including when the hidden chain has a period. The truncated means increase monotonically and survive local diagonal extraction. If the address graph allows a vertex without any legal outgoing row it must either be omitted as unreachable or treated consistently in the finite tests.
* In TP the return at every join contributes \(U(Q)^k\) by the Markov property, even for polynomials with different word lengths, by expanding first. The boundary-kernel estimate for the spectral radius uses two bounded kernels and the nonnegative kernel of the intervening product. In (TO1) the last incomplete cycle contributes at most the integrated survival tail. Uniform integrability for the truncated optimizers follows by considering \((\tau-R)_+\), since \(\tau{\bf1}_{\tau>2R}\le2(\tau-R)_+\). This also verifies the occupation convergence claim.
* In TS the whole row at one interval gives a linear dimension bound in degree regardless of nonnormality. In any projective chart of the leading relations the inhomogeneous linear form is invertible in the finite-dimensional quotient: every maximal ideal gives a point and no point is a zero of that form. This gives the homogeneous power relations and finite generation over one generic linear form. The row-module rank argument avoids any global assumption that the span of all matrices be finite. For the infinite family, commute a factor to the first row before its replacement by a local basis. It would not be valid to replace the matrix itself by that local relation.
* The uniform ball estimate (TN1) compares martingale differences on two separate realizations, and only the joint law of sampled controls and observations is transferred. Boundedness and the finite sphere net suffice to choose one test per coefficient vector. The flux argument for TD uses the moving-window theorem for a fixed witnessing finite schedule. One bad slab on each side of the root would contradict the lower flux out of the interval with those two inner endpoints. Thus one and the same long half-interval works in both orientations. The two-sided local condition on \(Q\) is what makes the successive finite packets disjoint: every already used column has a finite left orbit, so sufficiently distant rows never return to those columns. No uniform support length for the packets follows.
* In TA, when changing from graph distance to another proper radius, the polynomial **lower** tail bound must hold for the radius being used. Lipschitz control alone does not transfer such a lower bound to a smaller radius. With that convention the comparison of tails across widths \(\sqrt R\) and the weak convergence follow as stated. The exponential concentration required in this step is an observation hypothesis. It should not be silently imposed on the slow renewal sources of G9–G10.

### 1.1. Application to G7

Let \(T\) be the continuum kernel in G7. Write \(0<c\le T(x,y)\le C<\infty\) for its density bounds and let the fixed binary readout be used. The comparison
\[
                  c\,P(u)P(v)\le P(uv)\le C\,P(u)P(v)
\]
holds by inserting the one transition across the join. Thus TL and TP give the exact root optimization and actual finite constraints of that note also for G7. No infinite-volume heat equation is used. For a spectral formula for \(r_P(Q)\) one can use the arrival transfer \(M_i=T M_{\ell_i}\) on the torus directly. Its nonnegative bounded kernel and the two boundary estimates give \(r_P(Q)=\operatorname{spr}(M_Q)\), even without assuming a positive transition at the square root of \(T\).

The same reasoning gives the occupancy conclusions in a hypothetical arbitrary-tail placement of the four-dimensional G7 example in dimension \(n<20\). Fix a jump ratio first. The remote selectors of TG, synthesized by G7, give \(D\gtrsim s^{20}\) labels with half lengths at most \(C_1s\) and an identity at the prepared remote character. Choose one large \(s\) making \(D>V(2C_1s)\). The two exterior preparation lists are paid once. The proof of (TO2) works unchanged, with their finite cost multiplying the truncation error by a single constant. Thus every finite set \(F\) misses at least \(c_2(2+|F|)^{-b}\) stationary mass. Whenever the root optimum is positive, its truncated estimates cannot converge faster than the polynomial lower bound in (TO3). The same selection applies in every fixed finite dimension for the exponential case of G8. The kernel minorant gives the word concentration required for TA by separated-window martingales. These deductions do not penalize dimension 20 itself, because the test at that exponent does not by itself guarantee a strict rank surplus.

## 2. Checks of the sparse realization and semigroup examples

I checked the arguments CG, CS, CT, CX and CC in [collapse.md](collapse.md), including the two complementary directions of the upper and lower tests.

* For the path representation of the tree, occurrences of each vertex are uniformly bounded. The two matching slots in a middle run are distinct and spaced. Consecutive Fourier edges survive rotations because no two adjacent indices are endpoints. A matched pair reaches a common adjacent singleton, so the new graph and the original matching graph compare in both directions. The ratio polynomial isolating the edge out of zero kills the edge into zero via \(1/\lambda_1\); omitting that extra ratio would not give the asserted rank-one operator.
* The finite-rank central block in CS need not exhaust the ambient space by its observed part alone. Adding finite pieces of the common reducing complement is legitimate and yields strong convergence to the identity. The additional vectors in \(F_j L^2\ominus F_j E\) really are in \(E^\perp\). Thus the minimax tail bound and the cubature-plus-sign estimate are uniform, even with irregular cell bases. In (CS5) a switch from a centered sign channel to the scalar baseline before the high-to-low correction has zero contraction. A legitimate switch through the root row costs \(b B^k a=1\), including at \(k=0\). The assumption \(X_{s,i}^*1\) independent of \(s\) is used for the common arrival-label law. The corresponding departure construction in G2 uses the other orientation.
* In CT, the bounded perturbation \(UAU^*-A\) has the asserted smooth kernel by the summable small rotations. Finite sums of paired modes form a core for both diagonalizations because each entire pair can be retained in the finite approximation. The insertion expansion for \(A+cI-C\) is positive after the bounded correction. In CX the same expansion against the two-dimensional base gives the indicated strictly positive one-insertion bound. The marked energy changes by \(s_m\) only at vertical coordinate zero, so the vertical test distinguishes the outgoing marked ratios and leaves all unmarked zero-level inputs except the root invisible. The finitely supported preparations must be chosen afresh for the remote packet, which is legitimate before taking repetition powers.
* For CC the original matching planes and the shifted planes are disjoint, including for the two exceptional positions six apart. Thus the commutator is skew on each two-plane, with a nonzero scalar square norm there. In the seven-increment test the possible initial mixing at an ordinary endpoint cannot reach another plane before the final projection. From the special predecessor \(i-1\) the path through \(i\) reaches \(j=i+6\), whereas the initial off-diagonal choice reaches \(j+6\), outside the projected support. The final \(K\) is invertible on the matching plane so there is no cancellation of that vector. The reflected special packet has no absolute index \(i-1\), which is why its removal by a polynomial is possible for the unique-packet example.

The local-vector alternative (CG4) is a property of the hidden row and column closures, not of an arbitrary finite reachable set. In particular the finite-dimensionality of \(\mathcal P\cap\mathcal Y^\perp\) puts a finitely supported nonzero-mean vector in the required closure by finite-coordinate separation. The analogous conclusion need not follow just from a sparse realization at one root. For G9–G10 the direct agreement test at a cut needs neither such a vector nor concentration of empirical words.

## 3. A directed critical obstruction without adjunction or concentration

Consider the autonomous binary four-torus of [G7](graded.md). Denote by \(\mathscr A\) the unital complex algebra of **padded lists** at the observed tick on the hidden space \(H=L^2(\pi)\), with formal lifts on the reference space. Thus there is a transition at each end of a nonempty list and at least one between consecutive measured positions. The reference step is self-adjoint. A formally reversed list is available in \(\mathscr A\), but the actual adjoint of a hidden list need not be. Set
\[
        Y=\overline{\mathscr A1},\qquad
        V=\overline{\mathscr A^*1},\qquad Z=V\cap Y^\perp .
 \tag{A1}
\]
Use positive-mass sites only. The space \(Z\) is invariant under actual adjoints of the hidden lists. Exact word matching means all the scalar pairings between prefix and suffix lists agree. No other intertwining is assumed.

**Theorem A1.** If \(Z\) is finite dimensional, the directed placement dimension of this experiment is at least **21**, with *no stationary tail condition*. The same holds if \(Y\cap V^\perp\) is finite dimensional. In these classes the minimum is exactly 21 by the reversible upper construction. More generally the proof below allows an infinite-dimensional defect with a local linear projection away from finitely many exceptional sites.

This improves the one-sided ball-count argument in [CG4](collapse.md) at the critical dimension for the nonabelian examples. It rules out, in particular, any critical directed model whose invisible adjoint components are generated by uniformly local independent blocks, even if their number is infinite. The conclusion applies to the other nonabelian polynomial-growth examples of G6–G8 with \(p+1\) in place of 21, using [TG](review-tails.md).

### 3.1. Exact actions modulo the invisible space

Write \(e_p\) for the characters on the recovered zero sector, omitting \(J_0\). For each \(p\) choose a finite padded preparation \(U_p1=e_p\) on the continuum and let
\[
                        h_p=(U_p^{\rm rev})_{\rm hid}^*1\in V .
\]
The hidden reverse in this formula runs the same forward step with the formal reversed letter list. For clarity take the inner product conjugate-linear in its first entry. For each hidden column \(W_{\rm hid}1\) the pairing with \(h_p\) equals \(\langle e_p,W1\rangle\), by the word law. In particular \(h_p\notin Z\). Whenever a padded operator \(D\) on the continuum has \(D^*e_p=c e_q\), its hidden version satisfies
\[
                  D_{\rm hid}^*h_p-c h_q\in Z .
 \tag{A2}
\]
Indeed both terms lie in \(V\) and pair identically against every column. These identities also hold for the diagonal filters of TG-B on a specified finite set of labels, where \(c\) is the conjugate multiplier at the selected label. In G7 both the synthesized operators and their adjoints preserve sector zero, as required here.

Let \(B\) be a finite set of sites whose evaluations are coordinates on the finite-dimensional space \(Z\). Such a set exists by linear independence of a basis as functions, and can be empty. Write \(R\) for the linear map subtracting the unique member of \(Z\) with the same coordinates on \(B\). Thus \(RZ=0,\ h-Rh\in Z\), and the row of \(R\) at \(x\) uses only \(x\) and \(B\). It is a bounded projection on \(H\) because these are bounded evaluations on a finite list of positive-mass sites. Put
\[
                    u_p=R h_p,\qquad E_p=\{x:u_p(x)\ne0\}.
\]
Each \(E_p\) is nonempty. The exact action on these representatives is
\[
                R D_{\rm hid}^* u_p=c\,u_q .
 \tag{A3}
\]
The problem compared with the reversible proof is that a row in (A3) can use the distinguished sites of \(B\) no matter how far it lies from them.

In the rest of the proof one can instead assume a bounded linear map \(R:V\to V\) with \(RZ=0\) and \(h-Rh\in Z\), for which each row agrees on \(V\) with a functional supported in \(B_{b}(x)\cup B_b(B)\) for a common finite \(b\) and a fixed finite set \(B\). Here balls use undirected jumps; a fixed physical radius works equally well in fixed spacing units. For example if \(Z\) is an orthogonal sum of subspaces on disjoint sets of uniformly bounded diameter, take \(R=I-\Pi_Z\). The row condition survives addition of a finite-dimensional summand to such a defect: first remove the local subspace orthogonally, then interpolate the remaining finite-dimensional subspace using finitely many coordinates as above.

### 3.2. A finite set of exceptional sites can affect only finitely many tested labels

Suppose a model in the critical dimension \(p=20\) exists. We use the following concrete properties proved in TG for the frequency group \(\Gamma=UT_5(\mathbb Z)\).

* With its right-invariant word distance, each radius-\(s\) ball has cardinality between \(c s^p\) and \(C s^p\) for \(s\ge1\). A group move of length \(l\) has a padded realization of cost \(C(1+l)\) with nonzero multiplier, and a formal adjoint with the inverse frequency action.
* On any finite region of the group and for finitely many integer scales \(s\), choose a common integer starting frequency \(v\) whose labels \(g v\) are distinct throughout the enlarged region. On a union of \(k\) group balls of radius \(s\ge2k\) there are diagonal lists of length \(C s\) interpolating arbitrary individual coordinates. The constant is independent of \(k,s\), of the region and of \(v\). For this example the lists act on sector zero through [G7 sections 7.3–7.4](graded.md). Their formal adjoints have the adjoint action there.

For any one generator move from frequency label \(a\) to \(a'\), (A3), applied in the appropriate orientation, gives
\[
                 E_{a'}\subset B_D(E_a)
                  \quad\text{unless } E_a\cap B_D(B)\ne\varnothing
 \tag{A4}
\]
for a fixed \(D\), absorbing \(b\). In fact if \(x\in E_{a'}\) the corresponding output at \(x\) uses input evaluation sites only in \(B_D(x)\cup B_D(B)\). The converse move is available too. For an arbitrary length-\(s\) group move the same statement holds with \(D\) replaced by \(D(1+s)\), using (A3) **once on the entire list**. Thus if \(E_{a'}\) meets a spatial radius-\(s\) ball around \(z\), the support of each neighboring label within group distance \(s\) meets a spatial radius-\(C_0s\) ball about \(z\) or about one of the finitely many sites of \(B\).

There is a fixed integer \(k\) with the following property. For any \(s\ge2k\), within the finite region using the simultaneous tests above, a spatial \(s\)-ball cannot meet supports of \(k\) group labels of mutual distance greater than \(3s\). Otherwise their \(k\) disjoint group balls have at least \(c k s^p\) labels. Every label \(a\) in the union has a site \(x_a\in E_a\) within the enlarged spatial region just described. Apply its diagonal interpolant by (A3) and evaluate at \(x_a\). On the columns \(u_{a'}\) of this union the resulting matrix is diagonal with nonzero diagonal. All its rows factor through ordinary site evaluations on a union of at most \(1+|B|\) spatial balls of radius \(C_1 s\), including the extra evaluations of \(R\). There are at most \(C_2(1+|B|)s^p\) sites by packing. Choose \(k\) larger than \(C_2(1+|B|)/c\) to get a contradiction.

Now fix a single \(s_0\ge2k\) large enough to cover \(B_D(B)\) by \(|B|\) spatial \(s_0\)-balls. The group labels in the tested region for which the exception in (A4) occurs are contained in at most \(k|B|\) group balls of radius \(3s_0\), by maximal separation. Thus there are **at most a constant number of exceptional labels**, independently of the radius of the tested region. This conclusion uses an exact support test rather than any lower bound on the size of a nonzero entry.

### 3.3. Excluding the critical dimension

At any large integer \(L\) perform the simultaneous tests on a group ball of radius \(C_3 L\), with the extra neighborhoods needed in TG-B and including the fixed scale \(s_0\) and all scales through \(L\). Choose \(C_3\) so large that some group ball of radius \(10L\) within the region avoids the exceptional labels. This is possible since deleting a fixed number of balls of radius \(10L+1\) leaves space for a center, by the growth estimates. Translate the center to the identity by right translation of the group. On the clean ball the generator form of (A4) has no exceptions. Chaining along shortest paths therefore gives ordinary two-sided Hausdorff propagation for the support relation in its inner radius-\(3L\) ball. Such paths stay within the clean ball. The preceding uniform inverse packing bound remains valid.

These are precisely the hypotheses used in [T12 sections 14.3–14.4](tails.md) and [TG section 4.3](review-tails.md). For clarity, divide the spatial and group distances by \(L\), centering at one site of the central label. A compact subsequential relation on bounded balls has nonempty fibers, local Hausdorff propagation and a uniform bound on the number of separated group points represented in any small spatial ball. Integrating this last bound over a cover of spatial space gives finite fibers almost everywhere. One branch on a positive-volume subset is then Lipschitz and retains the inverse packing bound. In \(UT_5(\mathbb R)\), the small dilation of a central commutator is a product of horizontal moves with zero total first-layer parameter. Line differentiation and local \(L^1\) continuity under translation make its image displacement \(o(r)\) in \(L^1_{\rm loc}\) at scale \(r\). The finitely many separated translates of a positive-measure subset used in T12 violate inverse packing. This rules out dimension \(p\) and hence every smaller dimension by padding.

The argument works with the finite-index nilpotent subgroup and cone in TG for its other nonabelian cases. The opposite defect \(Y\cap V^\perp\) is covered by reversing the stationary hidden model, since the original observable table is time symmetric. A reversible realization has \(Y=V\), so \(Z=0\) and the advertised upper bound is in this class. The proof of A1 is complete.

## 4. A necessary bulk of invisible directions at the critical dimension

There is a second way to obtain the critical obstruction, which avoids projecting out the defect by prescribed rows. It combines a rank compression of the alternating experiment with detection on small balls. Distances in this section are physical Euclidean distances in separation units, using the maximum norm for cubes. For a set of sites \(C\) write \(E_C\) for restriction to \(C\), extended by zero. Use the spaces (A1) and put
\[
              z(r)=\sup_C \left(\dim E_C Z-\dim(Z\cap H_C)\right),
 \tag{A5}
\]
where \(C\) ranges over half-open cubes of side \(r\) and \(H_C\) denotes vectors supported there. This counts local restrictions of invisible vectors after removing the vectors already invisible with support in that cube.

**Theorem A2.** In a directed critical \(p=20\) placement of G7 satisfying stationary concentration
\[
                 \log N_\pi(e^{-u})=o(u),
 \tag{A6}
\]
one necessarily has
\[
                     \liminf_{r\to\infty} r^{-p} z(r)>0
 \tag{A7}
\]
in **each** time orientation. Thus even an infinite-dimensional defect with subvolume local ranks along an unbounded sequence forces at least 21 coordinates under (A6). No projection with local rows is assumed. The same result holds at the nonabelian critical dimensions of TG.

### 4.1. Compressing the cut space without preserving individual restricted paths

Let \(\Lambda\) be a finite group ball at scale \(L\), of order at least \(cL^p\), with all the tested labels \(a=g v\) distinct. Write \(o=v\) for the central frequency. Choose the lists of TG5 so that \(W_a e_o=e_a\), \(T_a e_b=\delta_{ab}e_o\). We may use for \(T_a\) a diagonal filter at the input frequency followed by a weighted inverse permutation, normalized at \(a\). Its actual continuum adjoint then satisfies \(T_a^* e_o=e_a\). Similarly, by putting a filter on the initial \(e_o\) in \(W_a\) we may require \(W_a^* e_b=\delta_{ab}e_o\) on these inputs. Indeed the possible preimages are labels in a group ball of radius \(2L\); TG-B supplies the input filter at cost \(O(L)\). Thus the adjoint evolution of \(e_o\) under successive \(T_a^*,W_b^*\) stays in the span of this finite list, also when the output vanishes.

Use superscript \(*\) on the **actual hidden adjoints** in the next calculation. Put \(V_\Lambda=Z+\operatorname{span}\{h_a:a\in\Lambda v\}\). Equation (A2) gives the same containment on the alternating evolution, allowing arbitrary vectors in \(Z\), since \(Z\) is invariant under adjoints. Partition the physical space into side-\(L\) cubes and let \(F\) denote the orthogonal projection onto the direct sum of the local spaces \(E_C V_\Lambda\ominus (Z\cap H_C)\). Then for every \(v'\in V_\Lambda\) the difference \(Fv'-v'\) belongs to \(Z\), by closedness under the norm-convergent orthogonal sum. In the adjoint evolution from \(h_o\), insert \(F\) after each half-list. All scalar equalities stay exact because the added errors remain in \(Z\) and the final column annihilates \(Z\). There is no claim that a prefix conditioned on an earlier cube remains in the original global space.

Specifically the alternating expectation
\[
        \langle h_o,T_{a_1}W_{b_1}\cdots
                          T_{a_k} W_{b_k} y_o\rangle
\]
with the usual even swaps is the identity of size \(|\Lambda|^k\), where \(y_o\) is a finite-list hidden preparation of \(e_o\). Inserting the projections at the indicated seams, including before the first list, does not change it by the preceding adjoint argument. All vectors at the cuts can now be indexed by a cube and a basis coordinate in the projected space. Put \(d_L=\sup_C(\dim E_C V_\Lambda-\dim(Z\cap H_C))\) for this partition. Between successive cuts only a bounded number \(C_0\) of cubes are accessible from any starting cube. The two intervening half-lists cost at most \(C_1 L\) jumps and each inserted projection moves within its own cube. These bounds are uniform in \(L\), \(v\) and the interpolation coefficients.

For the first cut truncate the starting \(h_o\) first, keeping cubes meeting a set of at most \(N_\pi(e^{-Ak})\) sites carrying mass \(1-e^{-Ak}\). The vector \(h_o\) is bounded for this fixed preparation, since it is evaluated using the stationary reversed step and bounded marks. The truncated \(L^2\) error is at most \(\|h_o\|_\infty e^{-Ak/2}\). The inserted projections have norm at most one. For fixed \(L,v\) the resulting scalar matrix error is bounded by \(C_2 C_3^k e^{-Ak/2}\), absorbing the matrix size into \(C_3\). Choose \(A\) large at this fixed scale. Counting the tuples of cut coordinates now bounds the full rank by
\[
             |\Lambda|^k\le C_4 N_\pi(e^{-Ak}) d_L
                                       (C_0 d_L)^{k-1}.
\]
Each tuple still gives rank one, since all the projections are independent of the two index lists. Taking roots using (A6) gives
\[
                      d_L\ge c_0 L^p .
 \tag{A8}
\]
This lower rank refers to the local restrictions of the selected finite list plus its invisible directions. It does not require finite support of a preparation.

### 4.2. Small witnesses need only propagate to a nearby label

Call a frequency \(a\) detected on a physical region \(D\) if \(E_D h_a\notin E_D Z\). Equivalently on a bounded region there is a vector \(u\in Z^\perp\) supported there with \(\langle u,h_a\rangle\ne0\). The choice of representative of \(h_a\) is immaterial. Since \(Z^\perp\) is invariant under the hidden lists, (A2) implies the following. From a detecting vector one obtains a detecting vector for every label at group distance at most \(s\), supported within the original support enlarged by \(C(1+s)\). Indeed apply the list whose continuum adjoint carries the latter label back to the former with nonzero weight.

Suppose (A7) fails, so \(z(r)=o(r^p)\) along some \(r\to\infty\). Use grid cubes of side \(r\). Take integers \(L/r\to\infty\), adjusting \(r\) or the larger cell convention only as needed. In detail one can take \(L\) integral and the large spatial cubes in (A8) of side \(\lceil L/r\rceil r\in[L,2L]\), since the block count there only uses comparability. Choose the remote starting frequency for all TG-B tests on a much larger region, say a ball of radius \(100L\), at all scales through \(10L\), before applying (A8) to the inner group ball of radius \(L\).

Some label in the inner ball must be detected in a grid cube of side \(r\). Otherwise \(E_C V_\Lambda\) on each large cube is contained in the sum of the restricted \(E_D Z\) over its smaller cubes. Since the sum of \(Z\cap H_D\) over its subcubes lies in \(Z\cap H_C\), the resulting bound
\[
                     d_L\le \lceil L/r\rceil^p z(r)=o(L^p)
\]
contradicts (A8). Recenter the group on such a label by right translation and the spatial coordinates on such a cube. Use the relation between group points and the centers of their detecting \(r\)-cubes, on the group ball of radius \(4L\). All ensuing constants are independent of \(r,L\) and the frequency chosen.

There are two estimates for this relation.

**Inverse packing.** For any \(s\ge r\) and sufficiently large \(r\), only a bounded number of group labels separated by more than \(3s\) can be detected by cubes centered in the same spatial \(s\)-ball. Otherwise choose \(k\) such labels, with \(k\) a fixed sufficiently large integer. Their disjoint group \(s\)-balls have a union of cardinality \(\gtrsim k s^p\). All labels there have detecting vectors supported in the same spatial ball enlarged to radius \(C_5s\) by the propagation just proved. For each label apply its TG-B test to its detecting vector before pairing against the \(h_a\)'s of the union. Equation (A2) makes the resulting matrix diagonal with nonzero diagonal. This procedure retains orthogonality to \(Z\). All row vectors are supported in a single physical ball of radius \(C_6s\). The packing inequality gives the contradiction for fixed large \(k\). As in A1 we only need scales \(s\le L\).

**Forward propagation with small group error.** Suppose \(a\) is detected on a cube at \(x\), and \(b\) lies within group distance \(s\) of \(a\), where \(r\le s\le 5L\). For every fixed \(0<\eta<1\), for all sufficiently large \(r\) there is a label \(b'\) at group distance at most \(\eta s+1\) of \(b\), detected by a cube whose center is within \(C_7s\) of \(x\). Here \(C_7\) is independent of \(\eta\).

Indeed take the group ball of radius \(\lceil\eta s\rceil\) at \(b\). Every one of its \(\gtrsim (\eta s)^p\) labels has a detecting vector in the spatial ball of radius \(C_8s\) about \(x\), by propagation from \(a\). Use TG-B on this single ball and its respective detecting vectors as in the inverse packing argument. The resulting diagonal matrix shows that the restrictions of the \(h_{b'}\)'s to a union of \(O((s/r)^p)\) grid cubes there are independent even modulo the restrictions of global \(Z\), since all the row vectors annihilate \(Z\). If none of these labels were detected on any individual cube of the union, the dimension modulo those restrictions would be at most \(C_9(s/r)^p z(r)\), by subtracting the direct sum of the \(Z\cap H_D\) as above. This contradicts the lower bound at large \(r\).

Divide the distances by \(L\) as in A1. The cube side \(r/L\) tends to zero. On a compact limit of the relation the second estimate gives genuine local Lipschitz propagation: for two limiting group points at positive distance apply it at an integer scale converging after division to that distance, then let \(\eta\downarrow0\) and use closedness. Use the initial detected center to obtain nonempty fibers over the unit ball, keeping a fixed larger spatial ball as a margin. The inverse packing bound passes to every sufficiently small positive scaled radius as before. The same positive-measure branch and central translation argument now contradict critical packing. This proves (A7). Reversing the hidden chain proves the assertion in the other orientation.

In particular, the quantity in (A7) must count genuinely nonlocal dependencies. An invisible space with large dimension on each cube but generated by vectors of a common bounded support diameter satisfies \(z(r)=O(r^{p-1})\). The restrictions of generators supported inside the cube are already in \(Z\cap H_C\), and the remaining ones restrict just to a bounded-width boundary strip. This remains true for the closed span since the finite restriction space is finite dimensional. This condition permits unbounded overlap of the generators, unlike a direct decomposition into disjoint finite blocks.

### 4.3. The exact alternative with no concentration hypothesis

**Corollary A2a.** In every critical directed model, either (A7) holds, or the stationary probabilities outside finite sets obey a polynomial lower bound
\[
                       \pi(F^c)\ge c(1+|F|)^{-\beta}
\]
for every finite set \(F\). The same lower bound, with possibly different constants, holds for the squared-mass distributions of the initial frequency rows in the deficient patch.

Indeed if (A7) fails, section 4.2 proves that (A8) with the cut-count constant must fail for some finite patch. More precisely choose the threshold \(d_L\ge|\Lambda|/C_0\) from the last cut calculation of section 4.1. A strict deficit \(C_0 d_L<|\Lambda|\) must occur at some fixed \(L,v\), or that proof would give the same contradiction without using (A6). At this fixed scale retain the initial cubes meeting \(F\) in the projected alternating calculation. The rank bound is at most \(C_4 |F|d_L(C_0 d_L)^{k-1}\), while the norm error is at most \(C_2 C_3^k\|{\bf1}_{F^c}h_o\|_2\). Take the first \(k\) making the rank bound fall below \(|\Lambda|^k\), of order at most \(C\log(2+|F|)\). The error is at least one. This proves the claim for \(h_o\), and hence for the stationary distribution by boundedness. For another initial label in the patch, move to the central frequency by a fixed finite test with nonzero multiplier, or use that label as starting frequency with two extra fixed end preparations. The same projected interior rank bound applies.

More generally use any \(\gamma\in H\) with
\[
                    \langle\gamma,A_{\rm hid}1\rangle
                             =\langle1,A_{\rm ref}1\rangle
                      \qquad(A\text{ a padded list}).
\]
Set \(V=\overline{\mathscr A^*\gamma}\) in (A1) and replace \(1\) by \(\gamma\) in the definition of \(h_a\). All adjoint congruences, ranks and local arguments remain valid. If (A7) fails for this new defect, then the squared-mass distribution of \(\gamma\) must itself have a polynomial lower tail outside finite sets. Indeed a fixed finite list sends a truncation on \(F\) into at most \(C_L|F|\) sites with \(L^2\) error at most a constant times the original truncation error. Apply the preceding bound for \(h_o\). In particular A2 applies when the original stationarity is unconcentrated but some such preparation has concentrated squared masses. Unlike a generic nonzero-mean vector, this preparation must give the actual stationary word functional on the tested algebra.

## 5. Shorter diagonal tests in the simple-shear family

The local interpolation used above can be shortened substantially on a single large remote ball of the four-dimensional example. This is useful for separating the cost of testing a frequency from the cost of reaching it.

**Theorem A3.** In G7 for the three simple shears in dimension four, take \(\Gamma=UT_5(\mathbb Z)\) with the affine chart of last coordinate one. For every large integer \(L\) there is an integer vector \(v\) such that the labels \(g v\), \(g\) in the group ball of radius \(L\), are distinct and every diagonal function on those labels is obtainable by a linear combination of padded lists of length at most
\[
                               C L^{5/7}.
 \tag{A9}
\]
The same argument in dimension \(d\) with all simple shears gives exponent \((d+1)/(d+3)\). No coefficient bound independent of \(L\) is asserted. The remote labels depend on \(L\); the exponent concerns actual numbers of hidden transitions per expanded term.

**Proof.** Write \(x_{d+1}=1\) in the affine chart. At cost \(O(s)\), for integer \(s\ge1\), a common positive factor \(R_s(x)\) times each of the following functions can be tested:
\[
                   \exp\left(4a\sum_{i<j\le d+1} u_{ij} x_i x_j\right),
           \qquad 0\le u_{ij}\le s^{j-i+1},\quad u_{ij}\in\mathbb Z .
 \tag{A10}
\]
Indeed an elementary shear of amount \(b\), \(|b|\le s^{j-i}\), in slot \((i,j)\) has group cost \(O(s)\) by the integer commutator calculation in [T14](tails.md). The two Gaussian probes of TG-A at opposite such shears have ratio \(\exp(4ab x_i x_j)\), using the isotropic heat \(H_a\) on sector zero. To obtain every \(u_{ij}\) use \(s\) copies at \(b=s^{j-i}\) and a binary list up to the latter amount for the remainder. A shift in the last column is simply a translation and satisfies the same cost estimate. For each copy choose one of the opposite probes, factoring out all the baseline choices together. The resulting products have total degree \(O(s)\) in probes of group cost \(O(s)\). TG-A at a fixed multiple of \(s\) gives (A10) with a single positive multiplier. As in G7, the cancellation inside TG-A uses genuine formal adjoints and is independent of the amplitudes in the affine moves.

For \(g\) of length at most \(L\) each entry \(g_{ij}\) is bounded by \(C L^{j-i}\). Choose \(v_i\) as a sufficiently rapidly descending hierarchy of integer powers of a common base depending on \(L\), ending with \(v_{d+1}=1\). For example \(v_i=(L^{10d+20})^{d+1-i}\) works for all sufficiently large \(L\). Then \(x=gv\) determines \(g\) uniquely by the leading differing coefficient in each row. Moreover at every fixed tuple of later coordinates \((x_{i+1},\ldots,x_{d+1})\) the slopes
\[
                          \sum_{j>i} u_{ij} x_j
\]
are distinct for all the indicated digit vectors in (A10) when \(s\le L\), since the ratios of consecutive coordinates still dominate the polynomial digit bounds.

Fix the later coordinates. The number of possible values of \(x_i\) is at most \(C L^{w(w+1)/2}\) for \(w=d+1-i\), by counting entries in the \(i\)-th row. The number of slopes is at least \(s^{w(w+3)/2}\). Take \(s\) a sufficiently large fixed multiple of \(L^{(d+1)/(d+3)}\), rounded up. This supplies enough slopes at every row. Real exponentials of any \(b\) distinct real slopes interpolate on \(b\) distinct real points; a nonzero linear combination has at most \(b-1\) real zeros by factoring the first exponential, differentiating and applying Rolle's theorem inductively. Thus one can interpolate first in \(x_1\), choosing coefficients separately at each later tuple, then interpolate those coefficients in \(x_2\) at each still later tuple, and continue. Expanding gives precisely the products in (A10), since the exponent parameters used at different rows are independent. Divide the target values by \(R_s\) before interpolating. This proves A3.

One consequence is that, at the physical scale \(L\), all diagonal subsets of the \(\asymp L^{20}\) remote labels can be selected by lists crossing only a vanishing fraction of the side of a cube. The shifts required to prepare or return those labels can still cost order \(L\) inside the patch, and the original exterior preparation can cost more. A3 alone gives no locality of the quotient by \(Z\).

### 5.1. Few remote labels per small physical tester

In every critical directed realization, without (A6), at most
\[
                         C\,(r+L^{5/7})^{20}
 \tag{A10a}
\]
of the remote labels of A3 are detected on any one physical ball of radius \(r\) in the sense of section 4.2. For each detected label use its local detecting functional and the corresponding A3 diagonal interpolant. The same diagonal pairing as in section 4.2 factors through the evaluations on the ball enlarged by \(O(L^{5/7})\). Thus (A10a) follows by packing. At fixed physical radius, the detectable fraction is at most \(O(L^{-40/7})\). This bounds the union of the labels detectable by *any* such local functionals, including adaptively chosen ones, at the chosen ball.

### 5.2. The dual equation alternative

The conclusion (A7) is unaffected by exchanging a defect and its orthogonal complement. Indeed for any closed space \(Z\) and a finite site set \(C\),
\[
      \dim E_C Z=|C|-\dim(Z^\perp\cap H_C).
\]
Hence the rank difference in (A5) is symmetric in \(Z,Z^\perp\). In particular A2 excludes a defect defined by **any system of local linear equations of a common bounded diameter**. Its orthogonal complement is the closed span of the rows of the equations. The boundary strip argument applies, without an assumption of independence, closed range of the equation operator, or a bounded projection solving the equations. One may also adjoin a fixed finite number of arbitrary global equations since this changes the rank difference by a bounded amount.

## 6. A change of basis cannot attain the missing dimension

**Theorem A4.** In the four-dimensional G7 example no real or complex orthonormal basis on the reached space of the symmetric transfers
\[
                X_i=T^{1/2}M_{\ell_i}T^{1/2}
\]
can have a bounded-fiber assignment to \(\mathbb Z^{20}\) with bounded displacement on all nonzero matrix elements of the two transfers. The same holds on any larger common reducing space, and for a system of finite-dimensional cells of uniformly bounded dimension with bounded spatial multiplicity. This obstruction applies even if no stationary model is requested. In particular the sparse-basis route [CS section 5.3](collapse.md) cannot produce a directed critical realization by a more ingenious choice of basis.

**Proof.** A nonempty padded list \(A\) in the original step and marks can be written
\[
                         A=T^{1/2} \widehat A\,T^{1/2}
\]
where \(\widehat A\) is a product of symmetric transfers and blanks, or the identity for a single blank transition. Replace each adjacent pair of half powers in the interior by a full step; at a marked position use \(X_i\). Linear combinations are taken term by term. All lists needed for the frequency moves and diagonal tests in G7 can be chosen nonempty and padded. In particular the signed tests before (G25) have this property, and ordinary heat on sector zero is one blank. If necessary add outer blank steps to every list, which are nonvanishing diagonal weights there.

On sector zero the vectors \(J_0 e_v\) are eigenvectors of \(T^{1/2}\) of eigenvalues \(e^{-a|v|^2/2}>0\). Thus whenever \(A J_0 e_v=c J_0 e_w\), injectivity gives
\[
           \widehat A J_0e_v
                   = c\, e^{a(|v|^2+|w|^2)/2} J_0e_w .
\]
The same formula applies to zero outputs. In particular these eigenvectors belong to the reached space by the translation lists from the constant. The strip of half powers does not disturb the selected frequencies or zeros of a diagonal interpolant. Every group move and local interpolant therefore has a finite-propagation realization in the alleged basis at the same order of length.

Take as \(E_v\) the nonempty set of positions where the coordinates of \(J_0e_v\) in this basis are nonzero. A group move and its formal inverse propagate these sets at bounded speed in both directions. On a union of \(k\) group balls the interpolating operators at cost \(O(s)\) give the exact diagonal pairing by choosing one nonzero coordinate per label. The support packing and critical nonabelian exclusion of section 3 apply with no exceptional sites. This contradicts dimension 20. The same argument works for cells by taking coordinates within each cell. \(\square\)

The proof only uses the existence of nonzero coordinate columns carrying the frequency actions exactly. In particular the obstruction extends to any linear embedding of the algebraic character span into arbitrary functions on a locally finite set with \(O(r^{20})\) Euclidean packing in 20 coordinates, provided the moves and the diagonal tests act by finite-propagation lifts of the indicated costs. A surjective algebraic synthesis from finitely supported site vectors with the corresponding intertwining is excluded as well, by transposing and using the reverse moves. No norm or orthogonality condition is used in this last extension. A general directed subquotient need not supply either type of lift.

## 7. The G7 binary law itself cannot be ordinary heat

It is not enough to see that the presented kernel was constructed using nonlocal operators. A different smooth source might in principle give all the same binary words. For the scalar in G7 this possibility can be excluded intrinsically.

**Theorem A5.** The binary word law of the four-dimensional simple-shear example in G7 has no realization by ordinary heat on any closed smooth Riemannian manifold at any positive tick, even with arbitrary bounded measurable likelihoods. The obstruction is the third commutator with the scalar multiplication on the observable space. It also applies to a smooth weighted elliptic diffusion with the same self-adjointness and regularity properties.

**Recovering the commutator.** For a positive injective self-adjoint stochastic step \(T\) and a bounded real binary mark \(f\) use the self-adjoint operators \(T\) and \(T^{1/2}M_f T^{1/2}\). Their word columns on the unit have Gram matrix given by the original table, using signed combinations of the two letters. Let \(\mathcal H\) be their closed span. It reduces both operators. It also reduces \(M_f\): \(T^{1/2}\) reduces the two complementary summands with dense range on each, and testing the off-diagonal block of the sandwiched multiplier gives zero on these dense ranges. Equal tables therefore give a unitary between the two reached spaces intertwining \(T\), the sandwiched multiplier, and \(M_f\) itself, by the same dense-range argument. Spectral calculus intertwines
\[
                            L=-\log T
\]
including its domains and powers. This proves an intrinsic test of the unbounded generator using one fixed-tick word table.

For ordinary heat the generator is a positive scalar multiple of the nonnegative Laplace operator. For every smooth function \(g\), applying three commutators by \(M_g\) to any differential operator of order at most two gives zero on smooth functions, since each commutator lowers order by one. In the G7 presentation each Fourier polynomial belongs to every power domain of \(L\), because its Fourier support lies in a finite sum of the one- and two-dimensional reducing blocks of (G20). In particular \(M_f1\) has this property. Thus in any ordinary heat competitor the corresponding measurable mark agrees almost everywhere with a smooth function by elliptic regularity and Sobolev embedding. The same holds for the images of all reached Fourier polynomials. All domain assertions in the test on these vectors are therefore justified.

**Calculation on a single oriented shear.** Choose one of the three simple shears \(B_i\) of the four-dimensional example and put \(q=B_i p\), choosing the integer vector \(p\) so that \(q\ne p\) and \(q\) is different from every other possible affine image of \(p\) under the list of moves and their inverses, except for the identical shear. Such a choice excludes finitely many proper affine subspaces. The reflected move of this linear shear is itself. Let \(v=J_0 e_p\), \(w=J_0 e_q\), both reached by the weighted translation lists. The logarithm of (G20) has off-diagonal coefficient
\[
                    \gamma_i=-\tfrac12\log(\lambda_i^+/\lambda_i^-)\ne0
\]
in the positive and reflected pairs. Its part depending on \(p\) is diagonal. No residue wrap occurs through three multiplications by \(f\).

In \(\langle w,(\operatorname{ad}_{M_f})^3(L)v\rangle\) the two terms with \(L\) at one end vanish since the total reduced frequency would have to stay fixed. In the term \(\langle w,M_f L M_f^2 v\rangle\), producing \(q\) would require an outgoing \(b_i\) sector from the shear, which cannot then return to zero in a single multiplication. The opposite orientation \(b_i\) to \(a_i\) has the wrong frequency action. In the remaining term,
\[
\begin{split}
       \langle w,M_f^2 L M_f v\rangle
          &=2\gamma_i\,\Re\left(
                  \widehat f(a_i)\overline{\widehat{f^2}(b_i)}
                               \right)\\
          &=4\gamma_i\eta^3 .
\end{split}
 \tag{A11}
\]
Indeed \(b_i\) is the sum of the two ordered versions of each pair \(c_{ih},d_{ih}\), for \(h=1,2\). Their coefficient sum is \(2\eta^2(1+\mathrm i)\). There are no other decompositions. For the small frequency design in G7 section 7.5, the congruences modulo 7 and 301 give the same statement: the two summands must both have residue one modulo 7 and their secondary residues must be opposite modulo 43. Those are precisely the matching \(c,d\) pairs, and their exact sum picks out the index \(i\). Thus the third commutator entry is \(-12\gamma_i\eta^3\ne0\), with \(\operatorname{ad}_A(B)=AB-BA\). This contradicts the required differential identity. No phase or labeling of the ordinary-heat competitor entered the test.

## 8. A rigidity theorem for all finite Fourier packets

**Theorem A6.** Let \(T\) be a positive injective self-adjoint Markov step on a Haar torus. Assume every Fourier character belongs to a finite-dimensional \(T\)-invariant space of trigonometric polynomials. There is no uniform dimension or frequency-diameter assumption on these spaces. Suppose the letter span contains the coordinate sine and cosine pairs. Then the entire stationary word table comes from ordinary heat on some closed smooth manifold, with arbitrary bounded measurable competing likelihoods, if and only if
\[
                         T e_p=e^{-Q(p)} e_p
 \tag{A12}
\]
for a positive definite quadratic form \(Q\). The comparison is at one fixed tick. Thus even widely separated finite rotations among Fourier modes cannot produce a new ordinary heat example by changing the hidden smooth manifold.

**Proof.** The recovered space in section 7 reduces each measured multiplication. The coordinate shifts applied to the constant already generate every character, so the recovered space is the entire torus \(L^2\). The finite packets are reducing since \(T\) is self-adjoint. Thus their elements are in every power domain of \(L=-\log T\) and \(L\) preserves the trigonometric polynomials. If an ordinary heat competitor exists, the images of the coordinate shifts applied to the unit are smooth by the same domain argument as in A5. Every iterated commutator of length three by coordinate multiplications therefore vanishes on the trigonometric polynomials, with different coordinates allowed at the three positions.

For each \(r\in\mathbb Z^d\) write
\[
                     l_r(p)=\langle e_{p+r}, L e_p\rangle .
\]
The commutator with the shift by the \(j\)-th unit vector replaces the coefficient by minus its first difference in direction \(j\) on the corresponding shifted diagonal. All mixed third differences of each \(l_r\) vanish. Each second difference is constant, and subtracting the quadratic with these second differences leaves constant first differences. Thus every \(l_r\) is a polynomial of total degree at most two on the integer lattice. Only finitely many are nonzero. Indeed evaluate them on a fixed finite unisolvent set for quadratics, and use that each of those finitely many \(L e_p\)'s has finite Fourier support.

If a nonzero shift occurs, choose an extreme shift \(r\ne0\) uniquely maximizing a real linear functional over the finite set of shifts and zero, with strictly positive maximum. There is some \(p\in\mathbb Z^d\) such that \(l_r(p+jr)\ne0\) for every \(j\ge0\). Start on an integer line where this polynomial is nonzero at one point and advance past all its finitely many roots along that line. In \(L^m e_p\) the coefficient at \(p+mr\) is exactly
\(\prod_{j=0}^{m-1}l_r(p+jr)\), since each of the \(m\) moves must maximize that functional. These vectors have unbounded Fourier support union, contradicting the original finite invariant space of \(e_p\). Thus \(L\) is diagonal.

The remaining polynomial \(l_0\) is real, even by reality, vanishes at zero and is nonnegative on the lattice. Homogeneity gives a nonnegative quadratic form on the real space. The recovered ordinary heat operator is compact at a positive tick, so this form is positive definite. Otherwise integer points rounded from an unbounded ray in its nullspace have bounded quadratic values and cannot have multipliers tending to zero. This proves (A12). Conversely the flat cometric prescribed by \(Q\) gives this tick directly on the same torus with the same observations. \(\square\)

All the rotated circle and two-torus examples CG, CT, CX and CC have finite Fourier packets and coordinate quadratures in the letter span. The rotations there genuinely mix two unequal eigenvalues. Thus A6 excludes ordinary heat on **any** smooth competitor for those tables as well, including the cases where the examples themselves are true smooth Markov semigroups. For G7 the original scalar by itself need not generate the coordinate multiplications; the separate nonzero entry (A11) is why that example is also covered. A6 leaves open ordinary heat with more general spectral reach. In particular it does not turn a single-tick sparse basis for the *sandwiched transfers* into finite Fourier packets for \(T\).

## 9. One positive ordinary heat time rules out all virtually unipotent frequency moves

The finite-packet assumption of A6 can be relaxed in a different direction. In particular the individual Fourier orbits can now be infinite. The proof uses spectral tilting of high-frequency waves at the fixed positive tick.

**Theorem A7.** Let \(M\) be a closed smooth Riemannian manifold with normalized volume, let \(F:M\to\mathbb T^d\) be smooth and push this probability to Haar measure, and put \(T=e^{-t\Delta_M}\) at one fixed \(t>0\), with nonnegative Laplacian. Use \(u_p=e_p\circ F\). Suppose a finite list \(\mathcal D\) of pairs \((B,l)\) with \(B\in GL_d(\mathbb Z)\) and \(l\in\mathbb Z^d\) satisfies
\[
                      T u_p\in\operatorname{span}\{u_{Bp+l}:
                                        (B,l)\in\mathcal D\}
                                    \qquad(p\in\mathbb Z^d).
 \tag{A13}
\]
If the group generated by the \(B\)'s is virtually unipotent, then \(T u_p=e^{-Q(p)}u_p\) for a positive definite quadratic form \(Q\). In fact \(F\) is a Riemannian submersion with minimal fibers onto the corresponding flat torus in common time units. No assumption of constant rank is needed. The conclusion holds in particular for families of candidate shifts with polynomial affine group growth. In the case \(M=\mathbb T^d,F=\mathrm{id}\) it says that the cometric in the given coordinates is constant.

This rules out generating a new ordinary-heat placement obstruction by implementing the simple shears, any finite list of upper unitriangular moves, or even a fixed finite Fourier bandwidth directly in the action of heat at one positive time. It does not exclude a general sparse action only in an unrelated basis.

### 9.1. Variational inequality for the principal symbol

Write \(L=t\Delta_M\), and use the global angular one-forms of \(F\) to define
\[
         a_\theta(x)=\theta^\top A(x)\theta,\qquad
         A_{ij}(x)=t\langle dF_i(x),dF_j(x)\rangle_g,\qquad
         m_\theta=\min_{x\in M}a_\theta(x).
\]
We claim the following statement **without** the group condition:
\[
        \text{For every real }\theta\ne0\text{ there is some }B
        \text{ in }\mathcal D\text{ such that }
                 \max_x a_{B\theta}(x)\le m_\theta .
 \tag{A14}
\]
Take integer vectors \(p_k=k\theta+O(1)\) by rounding. For each fixed integer \(j\ge0\) the product rule gives
\[
                  k^{-2j} L^j u_{p_k}
                     =u_{p_k}\big(a_\theta^j+O_j(k^{-1})\big)
 \tag{A15}
\]
uniformly on \(M\). Indeed the term with all \(2j\) derivatives on the exponentials gives the principal symbol to power \(j\). Every other term uses at most \(2j-1\) frequency factors. This argument is local in lifted angular coordinates and uniform by compactness. The same estimate holds with any uniformly smooth amplitude multiplying \(u_{p_k}\), with the leading term multiplied by that amplitude.

The spectral probability of \(L/k^2\) at the unit vector \(u_{p_k}\) therefore converges weakly to the distribution of \(a_\theta\) under volume. All moments converge by (A15). Bounded higher moments imply tightness and moment convergence along weak subsequences, and the candidate compactly supported law is moment determining. Equivalently its even-moment bounds force any other limiting law to have the same compact support bound, where polynomial approximation applies. In particular every interval \([0,m_\theta+\delta]\) has probability bounded below for \(k\) sufficiently large at fixed \(\delta>0\), by continuity and full volume support.

The normalized vector \(T u_{p_k}/\|T u_{p_k}\|\) has spectral probability obtained by weighting with \(e^{-2k^2 s}\) in the spectral variable \(s\), then normalizing. Its probability above \(m_\theta+2\delta\) tends to zero exponentially in \(k^2\), by using the preceding lower bound in the denominator. Thus any weak limit is supported in \([0,m_\theta]\).

Now expand that normalized vector using (A13), grouping terms with the same limiting direction \(\xi=B\theta\). Within one group the differences of frequencies are bounded integers, so pass to a subsequence with these differences fixed, combining collisions. The coefficients in the remaining orthonormal Fourier family are bounded. Pass further to coefficient limits. We can now write the vector as
\[
                   \sum_\xi u_{q_{\xi,k}} W_{\xi,k}(F),
          \qquad q_{\xi,k}=k\xi+O(1),
\]
with fixed-support trigonometric polynomials \(W_{\xi,k}\) tending smoothly to \(W_\xi\) and \(\sum_\xi\|W_\xi\|_2^2=1\). Apply (A15) with amplitudes. Cross terms for distinct \(\xi\)'s tend to zero. In fact the remaining continuous weight on \(M\) pushes forward under \(F\) to a measure with bounded density relative to Haar, and the frequency difference tends to infinity. The Fourier coefficients therefore vanish by the Riemann–Lebesgue lemma. The limiting spectral law is
\[
                     \sum_\xi (a_\xi)_*
                                   \big(|W_\xi(F)|^2\,d{\rm vol}\big).
\]
It has the same compact support bound just proved. Every nonzero \(W_\xi\) is nonvanishing almost everywhere for Haar probability, by Fubini and one-variable uniqueness. Thus the corresponding measure on \(M\) has full support. This proves (A14).

Since \(F\) is onto, it has a regular point by Sard's theorem. At that point \(A\) is positive definite. If \(m_\theta=0\), (A14) at that point contradicts invertibility of every \(B\). Thus \(A\) is positive definite everywhere and uniformly so by compactness. This proves submersivity before using any group information.

### 9.2. Minimizing on invariant affine fibers

Write \(\mathcal G=\langle B\rangle\) and choose a normal finite-index subgroup \(\mathcal G_0\) simultaneously unipotent upper triangular in some basis, passing to the finite-index core if necessary. For the polynomial-growth case the elementary reduction in [TG section 1.1](review-tails.md) gives precisely this subgroup. Put
\[
        U_0=\mathbb R^d,\qquad U_{j+1}=\sum_{g\in\mathcal G_0}(g-I)U_j .
\]
These are \(\mathcal G\)-invariant by normality, terminate at zero by triangularity, and on each \(W_j=U_j/U_{j+1}\) the group acts through a finite group \(G_j\).

For a fixed \(j,x\) and \(b\in W_j\), let \(R_x b\in U_j\) minimize \(a_v(x)\) over vectors \(v\) projecting to \(b\), and write \(q_x(b)=a_{R_x b}(x)\). Strict positive definiteness makes the lifting linear and the minimum quadratic in \(b\), both continuous in \(x\). We show that neither depends on \(x\).

Fix \(b\ne0\). Minimize \(a_v(x)\) simultaneously in \(x\) and over the finite union of affine fibers projecting to \(G_j b\), and take a minimizing \(v\). Existence follows by compactness and uniform coercivity. By (A14) some \(Bv\) has \(a_{Bv}(x)\) at most that same minimum at **every** \(x\). Since \(Bv\) is still in the union, equality holds throughout. For \(b'\) the image of \(Bv\) in \(W_j\), the unique minimizer is therefore \(R_x b'=Bv\) for all \(x\), and \(q_x(b')\) is constant.

The set of \(b'\) with both properties meets every \(G_j\)-orbit. If any one of the maps \(R_x-R_{x_0}\) or \(q_x-q_{x_0}\) were nonzero, this set would lie in the zero set of a nonzero polynomial on \(W_j\). Its finitely many group translates could not cover \(W_j\), by taking the product polynomial. This proves the independence claimed above. In particular
\[
            U_j=R W_j\oplus U_{j+1}
\]
is one fixed decomposition orthogonal for **every** \(A(x)\), with the quadratic form on the first summand independent of \(x\). Iterating gives \(A(x)=A_*\) constant on the entire space.

Finally the closed pullback space of \(L^2(\mathbb T^d)\) reduces \(T\) by (A13) and self-adjointness, hence reduces \(L\) by spectral calculus. Its Dirichlet form on characters is
\[
 \langle u_p,L u_q\rangle
       =\int_M e^{\mathrm i(q-p)\cdot F}\,p^\top A_* q\,d{\rm vol}
       ={\bf1}_{p=q}\,p^\top A_*p .
\]
As these vectors are smooth and span the reducing space this proves (A12) there. The differential is a Riemannian submersion to the flat metric with cometric \(A_*/t\). Its fibers are minimal: on pullbacks the Laplace operator agrees with the base Laplace operator on every character, and the first-order difference is pairing against the horizontal trace of the second fundamental form of the fibers. To see this take an orthonormal horizontal lift of a base frame and a vertical orthonormal frame. The horizontal trace of the Hessian on a pullback is the base trace by the submersion property. The vertical trace is minus the derivative in the direction of the horizontal sum of the vertical covariant derivatives. Since character differentials span the horizontal cotangent space, that sum vanishes. This completes A7.

### 9.3. Application to comparison via a measurable tuple

Suppose the stationary torus table in A6 instead has (A13) for one tick on trigonometric coordinates, with a virtually unipotent list of matrices. It suffices here to assume the competing likelihood tuple smooth. The reached-space unitary sends coordinate characters to the corresponding smooth complex combinations of the competing marks. Their absolute values are one almost everywhere by intertwining, hence everywhere. Thus the tuple produces a smooth map \(F\) to the torus carrying the volume to Haar measure by the moments of all characters. Intertwining gives (A13), so A7 applies.

One can allow arbitrary bounded measurable competitors if finitely many trigonometric polynomials among the functions \(T e_p\) together embed the torus smoothly. Indeed first obtain the measurable map from the character combinations. The selected functions pulled back by this map agree almost everywhere with smooth functions because each is one heat step of a bounded input. The resulting smooth tuple lies in the compact embedded image everywhere by full volume support, so the smooth inverse on that image gives a smooth version of the map. This covers all the finite packets of A6 as well, since every coordinate character there is a finite linear combination of the \(T e_p\)'s on its packet.

## 10. Extending the heat rigidity by a simultaneous dimension count

In fact one needs only a nearly invariant finite set of offsets, not a unipotent flag. It is important to keep multiplicities of nearby input waves in this argument. A single surviving direction in (A14) can lose information when several possible moves contract toward the same frequency.

**Theorem A8.** In A7 replace virtual unipotence by the following condition. For every \(\epsilon>0\) there is a finite nonempty \(\Omega\subset\mathbb Z^d\) with
\[
               \left|\bigcup_{(B,l)\in\mathcal D}(B\Omega+l)\right|
                             \le(1+\epsilon)|\Omega|.
 \tag{A16}
\]
Then the same conclusion holds. In particular it applies to all powers of one fixed integer automorphism and bounded translations, even when the automorphism is hyperbolic. It applies also to pure linear moves from an arbitrary finite list, by taking \(\Omega=\{0\}\). More generally, simultaneous affine conjugation fixing one integer point permits its singleton as well.

**Proof.** By (A14) the principal symbol is uniformly positive definite. For a fixed \(M_0>0\) take two finite sets of integer directions
\[
         I=\{p:\min_x a_p(x)\le M_0\},\qquad
         J=\{p:\max_x a_p(x)\le M_0\}\subset I .
\]
Take any finite offset set \(\Omega\), and denote the union on the left of (A16) by \(\Omega'\). For large \(k\) the input vectors \(u_{kp+b}\) with \(p\in I,b\in\Omega\) are orthonormal, and (A13) places their images in the span of \(u_{kq+c}\) for the finite direction list \(q\in\bigcup_B B I\) and offsets \(c\in\Omega'\).

Every sequence of unit input vectors in this input span admits a subsequence with convergent coefficients. Its limiting spectral law under \(L/k^2\) has the form
\[
                    \sum_{p\in I}(a_p)_*
                                (|W_p(F)|^2\,d{\rm vol})
\]
by the argument of section 9.1, with at least one nonzero trigonometric polynomial \(W_p\). Such a term gives positive mass to \([0,M_0+\delta]\) for each \(\delta>0\), since its amplitude does not vanish on any set of positive volume. This includes the zero direction, for which the symbol is zero. Thus the normalized image of the sequence under \(T\) has all subsequential limiting spectral mass in \([0,M_0]\).

For each \(k\) choose \(|I||\Omega|\) orthonormal vectors in the **image** span. This number is available by injectivity of \(T\). Each is the normalized image of some unit input, even if the inverse amplification is extremely large. Along one common subsequence take limits of their input and output coefficients in the indicated finite lists. The output limits remain orthonormal. Applying the output spectral law as in (A14), every nonzero output component must have its direction in \(J\). This gives the dimension bound
\[
                               |I||\Omega|\le |J||\Omega'|.
 \tag{A17}
\]
In (A16) let \(\epsilon\) decrease at fixed \(M_0\), with the high-frequency comparison done separately for each fixed finite offset list. This yields \(I=J\). Applying the result with \(M_0=\min_x a_p(x)\) to each nonzero integer direction proves that every \(a_p\) is constant. Polarization gives the constant matrix \(A_*\), and the final argument of A7 finishes the proof.

**Checking (A16).** A sufficient condition is a sequence of finitely supported probabilities on the integer lattice tending in total variation to each of their images under the given finite list. Indeed the integral over thresholds of the cardinality of the union of the images of a superlevel set is at most \(1+\sum_D\|\nu-D_*\nu\|_1\), by integrating their pointwise maximum. The corresponding integral for the original superlevel set is one. Some threshold gives the claimed ratio.

For powers of \(B\), average the images under \(B^j,\ -m\le j\le m\), of the uniform measure on a very large integer cube. Every fixed linear power changes this average by \(O(1/m)\). For fixed \(m\), translations from a fixed finite list act on each such image with arbitrarily small cost by making the cube large, since they pull back to finitely many fixed translations. This proves the hyperbolic assertion. The same construction with the uniform measure on a finite set of linear parts almost invariant under multiplication by the generators works whenever such sets exist. For polynomial group growth take a subsequence of word balls with next-ball volume ratio tending to one. This gives an independent proof in the polynomial case. All the arguments are at one fixed positive heat time.

## 11. Stationary tails and exact root budgets for the noisy Cantor examples

G9–G10 give an unrestricted minimum rather than a conditional one. They also permit quantitative lower bounds on stationary occupancy for **every** realization, including at the attaining dimension. The estimates in this section use the original probabilities \(p_j\propto2^{-j}j^{-4}\) of G9 and \(p_j\propto2^{-j}j^{-5}\) of G10. Fix a finite target minimum \(n\ge2\). Write \(b=4,5\) respectively, \(M_j=2^{nj}\) for the number of messages, and \(\rho_j=c_*2^{-j}j^{-b}\) for the intensity of level-\(j\) centers per tick, including the type probability for G10. The symbol \(M_j\) here counts messages, independently of the marker duration in G9.

**Theorem A9.** In every stationary countable realization of either noisy observed law, every sufficiently large finite set \(F\) satisfies
\[
                 \pi(F^c)\ \ge\
                c(1+|F|)^{-1/n}\log^{-b}(2+|F|).
 \tag{A18}
\]
Thus no model at *any* dimension has (A6). For a separated placement in \(k\ge n\) dimensions with jump cap \(A\) in spacing units, every spatial ball about any site has
\[
        \pi\{|X-o|>R\}
                \ \ge\ c_A R^{1-k/n}\log^{-b}(2+R)
                 \qquad(R\text{ sufficiently large}).
 \tag{A19}
\]
The same lower bound holds in graph distance when the ball count is bounded by \(C(1+R)^k\). In particular at the attaining dimension no positive moment of distance is finite. In higher dimensions the moment of order \(\alpha>k/n-1\) is infinite. This sharpens the concentration distinction: the variant with finite stationary entropy in G9–G10 is consistent with a compulsory heavy spatial tail.

**Proof.** In the observation law use the two tests of G9 at cut \(t\), or their fixed-stride versions from G10. As in (G27a) a hidden site has one assigned message for level \(j\), depending on the realization but independent of \(t\). The probability of a matched answer different from that assigned value is at most \(\delta_j=o(\rho_j)\), by the conditional product inequality and the noise bound. The probability that a true center at a specified tick fails to give its actual message is also at most \(\delta_j\), increasing it by a constant factor. For G9 the choice of the common slot coefficient \(C_0\) makes the exponential error decay faster than \(2^{-j}j^{-b}\). G10 uses quadratic inspection lengths and any one fixed strictly positive signal amplitude.

Let \(|F|\le M_j/2\), and let \(D\) be the assigned message set of \(F\). The true center at a specified time has an independent uniform message conditional on being a level-\(j\) center. Therefore the observed event of a matched answer outside \(D\) has probability at least \(\rho_j/2-\delta_j\). Moving to the proposed hidden realization, this event requires \(X_t\notin F\) except on a set of probability at most \(\delta_j\). Taking the smallest \(j\) meeting the cardinality condition proves (A18).

There is an additional factor of order \(R\) in (A19). For a spatial ball of radius \(R\) use \(F\) equal to the ball of radius \(2R\). Choose \(j\) the least large integer with \(M_j\ge 2 C(1+2R)^k\), using the common packing bound. A window of \(L=\lfloor R/(1+A)\rfloor\) consecutive cuts has at most one true level-\(j\) center in the signal model: every relevant complete excursion has length at least \(c2^j j^2\) with the center far from either end, and \(2^j\gtrsim R^{k/n}\). Thus the probability of at least one matched answer outside \(D\) in that window is at least \(L(\rho_j/2-\delta_j)\). This inference uses the disjoint true centers in the signal model, not disjointness of noisy test events. In the hidden model at most \(L\delta_j\) more probability is lost by requiring a site outside \(F\) at one of those times. Bounded speed then requires the site at the start of the window to lie outside the radius-\(R\) ball. This proves (A19), and graph distance uses the same proof with unit speed. The moment assertion follows from the tail integral.

### 11.1. Slow convergence of optimal root tests even at the correct dimension

Use the fixed degree and address constraints of TL on a particular placement graph with a feasible positive-mass root. Denote the optimal mean by \(a\). For any fixed \(B\ge a\) use \(U(w)\le B P(w)\) as a *fixed* constraint throughout, minimizing just the truncated first-return mean at level \(R\). Denote that minimum by \(a_R(B)\). The compactness and domination proof of TL gives \(a_R(B)\uparrow a\). Indeed any limiting finite mean gives the full target even with the coefficient \(B\) independent of that mean, while an optimal irreducible model satisfies the constraint by \(\pi_o=1/a\). A known witness supplies an admissible \(B\). This argument does not require the extra upper product inequality of TP.

For a root optimizer its integrated return tail \(\mathbb E_o(\tau-R)_+\) is at most \(a-a_R(B)\). On the other hand it dominates \(a\) times the stationary mass beyond graph radius \(R\), by cycle occupation. At the sharp packing exponent \(n\), (A19) therefore gives
\[
                   a-a_R(B)\ge c\,a\,\log^{-b}(2+R).
 \tag{A20}
\]
This is a necessary logarithmically slow approach for these finite optimization tests despite the existence of an exact placement in that very dimension. The argument uses no selector surplus and no exponential observation concentration.
