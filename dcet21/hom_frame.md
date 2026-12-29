# HF. Directed spectral frames and sparse relations without iterative branching

## 1. A conversion theorem

Use the reached real Hilbert space \(\mathcal H\) with heat generator \(L\), centered bounded observed multiplications \(M_1,\ldots,M_b\), and the freely chosen all-order high-rank question of [US](unbounded_signed.md). The high-rank requirement is one infinite bounded-jump comparison on some positive time set, equivalently some list of rational rank above the proposed dimension. A sufficiently late positive interval suffices for this question.

Suppose there is a Parseval analysis \(Q:\mathcal H\to\ell^2(X)\) on a graph \(X\) of uniform polynomial growth. Each row \(v_i=Q^*e_i\) lies in a single energy \(\lambda_i\). Write \(I_\lambda=\{i:\lambda_i=\lambda\}\). Require only polynomially many rows through energy \(R\), and discard zero rows when convenient, retaining any old distances via graph powers where needed. In the statement below zero rows with their assigned energies can also stay. Define \(P=QQ^*\), block diagonal on the \(I_\lambda\).

We distinguish the following three conditions.

1. **Directed equations.** There are real finite-propagation matrices \(T_p\) on \(X\), with no symmetry requirement, satisfying
\[
                           T_p Q=Q M_p.                         \tag{HF1}
\]
These are row identities. Allow \(|T_p(i,j)|\le C\exp(c\lambda_i)\). Thus they may be exponentially large at the **row** energy.
2. **Bounded compression.** There are bounded symmetric finite-propagation \(B_p\) with \(Q^*B_pQ=M_p\). This is automatic for bounded directed matrices, by \(B_p=(T_p+T_p^*)/2\).
3. **Relations.** Take \(J\) a common propagation bound, and \(N_\lambda\) the union of the closed \(J\)-balls about \(I_\lambda\). On each of the finite sets \(Y=I_\lambda,N_\lambda\), require that any vector \(h\) supported there with \(Q^* h=0\) be expressible as a sum of vectors \(h_\nu\) supported there, each with
\[
        Q^*h_\nu=0,\qquad |\operatorname{supp}h_\nu|\le m,\qquad
                  \sum_\nu\|h_\nu\|_1\le C e^{c\lambda}\|h\|_1 .    \tag{HF2}
\]
Here \(m\) is fixed. The summands may be far apart in \(X\), and their supports need not have bounded diameter. It suffices to test the particular vectors in Section 2. An equivalent weaker interface there allows a prescribed decomposition of the defect into left and right relations without assuming (HF2) for arbitrary \(h\).

**Theorem HF.** These conditions suffice for a finite-dimensional separated common stochastic comparison at all orders on every sufficiently late compact interval, with the same identification and law on the late ray, bounded jumps on compact subintervals, positive semidefinite reversible steps and exact complete cutoffs. None of the assumptions requires bounded energy multiplicities, a common conditioning bound on the frame directions, or uniformly bounded coefficients in (HF1). In particular the conclusion holds with any row cost \(C_\epsilon e^{\epsilon\lambda_i}\) for each \(\epsilon>0\), provided the bounded compression and relation hypotheses hold. There is no assertion of early-time positivity in this theorem.

We will construct a new local **symmetric** step on an enlarged polynomial-growth graph. It satisfies the signed requirements of US. The new energy rows are copies of the old rows or zero. In particular no intermediate vector is formed by summing an unbounded number of frame directions and then asking for its one-step energy spread. Such a sum may have unbounded spread even when each of its summands has just two outgoing energies.

## 2. The exact relation requirement

Fix a letter and suppress \(p\). Write \(K=T-B\). The only property required of (HF2) is the following decomposition, for all rows of energy \(\lambda\):
\[
                \mathbf1_{I_\lambda}K=C_\lambda+D_\lambda.        \tag{HF3}
\]
All columns of \(C_\lambda\) are sums of null vectors as in (HF2) supported inside \(I_\lambda\). All transposed rows of \(D_\lambda\) are sums of null vectors as in (HF2) supported inside \(N_\lambda\). Both matrices are supported in \(I_\lambda\times N_\lambda\), and the total absolute sum of all summands through this **one** level is at most \(C e^{c'\lambda}\) for some fixed \(c'\). In particular \(C_\lambda^* Q=0\), \(D_\lambda Q=0\). One may assume this condition directly for the choice of \(B,T\). The cancellation is after aggregating contributions at prescribed row and column indices.

Indeed \(P K P=0\) entrywise. The sums are well-defined row by row, since \(P\) has finite rows and \(Q\) is an isometry. To see the identity explicitly apply \(TQ=QM_p\) and \(Q^* B Q=M_p\). Since \(P\) is block diagonal, take
\[
     C_\lambda=(I-P)\mathbf1_{I_\lambda}K,\qquad
     D_\lambda=P\mathbf1_{I_\lambda}K .
\]
Their supports are as asserted and \(\|P\|\le1\). In particular the row support of \(D_\lambda\) is in \(N_\lambda\) even if other rows in one of the neighboring energies are arbitrarily remote. Formula (HF2) and the polynomial size of \(I_\lambda,N_\lambda\) give (HF3) with a changed exponent. Directly assuming (HF3) can be much weaker. For instance a bounded symmetric lift \(T=B\) uses zero relations, regardless of the geometry or dimension of the kernel.

When \(T\) is bounded and \(B=(T+T^*)/2\), \(K\) is skew. In that case it suffices to have \(K=C-C^*\) with columns of \(C\) satisfying the left condition of (HF3), source positions in \(N_\lambda\) for rows of energy \(\lambda\), and with the transpose fitting the analogous support and exponent at its row energies. This variant avoids factoring the Gram kernel itself.

## 3. Positions and redundant copies

We use the address lemma [O7, Section 6](../dcet2/orders_growth.md) on \(X\) with scale \(1+\lfloor\lambda_i\rfloor\). The lemma requires polynomial growth of all graph balls and polynomial count through a given scale. It imposes no scale comparability along edges. It gives a fixed integer \(q\), bounded-occupancy integer addresses \(z_i\in\mathbb Z^q\) with bounded displacement on graph edges and
\[
                       |z_i|_\infty\le C(1+\lambda_i)^{1/2}.
\]
In particular on \(I_\lambda\cup N_\lambda\) all addresses have norm at most \(C'(1+\lambda)^{1/2}\). A fixed dilation and use of residues make the addresses distinct. We can use the bounded-displacement spatial graph from now on.

Set \(l=m+3\), let \(Y=(\mathbb Z^q)^l\), and take a probability \(\mu(u)=c_q e^{-|u|_1}\) on \(\mathbb Z^q\). A copy of \(i\) consists of a coordinate position \(a\in\{1,\ldots,l\}\) and a point \(z\in Y\) with \(z_a=z_i\). The position is \(z\), the distinguished coordinate is \(a\). Denote the copy by \(i'\). Put
\[
 w(i')=l^{-1/2}\prod_{h\ne a}\sqrt{\mu(z_h)},\qquad
         (\mathcal D c)_{i'}=w(i')c_i,\qquad Q'=\mathcal D Q .
\]
The index map \(\mathcal D\) is an isometry. At most \(l\) copies occur at a position, and every lifted row uses its original energy. Zero rows may be added at empty positions for purposes of connectivity. Since the original unit occupies a finite set of rows, the entries of \(Q'1\) decay exponentially in distance to the origin of the product grid. The copies on all of \(Y\) are an aid to balancing linear equations. The final stochastic construction uses US, whose frame test allows zeros and does not require a count through energy.

Lift \(T,B,K\) directly to \(T',B',K'\) by applying each entry simultaneously at every orientation and every common choice of the free coordinates. This preserves the action on replicated vectors, preserves symmetry of \(B\), and retains the operator norm of \(B\) since the lift is a direct sum of copies. The lifted matrices have bounded displacement, and the weights at the two ends of a lifted edge are equal. We will prove the existence of real matrices \(U_p\) with the same fixed displacement convention, writing \(U\) for one, satisfying
\[
       U^*Q'=0,\qquad UQ'=K'Q',\qquad
          |U(i',j')|\le C\exp(c''\lambda_i).                    \tag{HF4}
\]
The transpose equation is tested row by row. The matrices need not define bounded operators before the heat factors are inserted.


## 4. Routing a defect between copies

It is convenient to use scalar entries \(t(i',j')=w(i')U(i',j')w(j')\). For each **original pair** \((i,j)\), specify scalar marginals of a matrix on the copies of \(i\) and \(j\). These marginals can have either sign. Sum its row marginals against \(v_j\), and its column marginals against \(v_i\), to obtain the two vector expressions after replication. We describe both marginals and a bounded-displacement matrix realizing them.

Fix \(\lambda\), \(i\in I_\lambda\), \(j\in N_\lambda\). Each term of the transposed row \(D_\lambda(i,\cdot)\) in (HF3) is a null relation \(\sum_{j\in S} d_j v_j=0\) with \(|S|\le m\). Assign it to one copy of \(i\) at a product point with one coordinate fixed at \(z_i\), one other distinct coordinate at each \(z_j,\ j\in S\), and all remaining coordinates zero. Repeated values of the addresses can still be used in distinct coordinates. At this copy the relation contributes \(-d_j\) to the row marginal for pair \((i,j)\). Similarly a term \(\sum_{i\in S}c_i v_i=0\) in column \(C_\lambda(\cdot,j)\) is assigned to one copy of \(j\), anchoring the addresses in the relation as its other coordinates. It contributes \(c_i\) to the column marginal for pair \((i,j)\). Finally every copy \(i'\) receives the additional row marginal \(w(i')^2 K(i,j)\). This last contribution occurs only on old edges. The total row marginal for a pair is
\[
                      K(i,j)-D_\lambda(i,j)=C_\lambda(i,j),
\]
which is exactly its total column marginal. At each fixed row copy all relation contributions annihilate in synthesis against the \(v_j\). Every column margin consists entirely of null relations in synthesis against \(v_i\).

For scalar transport use the bipartite graph whose left vertices are the copies of \(i\), right vertices are the copies of \(j\), and which permits all edges whose product positions differ by at most \(B\) in sup norm, with \(B\) the maximum of 1 and the original propagation displacement. Left and right copies are kept distinct even if \(i=j\). An alternating path from a left vertex to a right one with signed entries \(c,-c,c,\ldots,c\) realizes marginals \(c,c\) at the endpoints and zero elsewhere. A path between two left vertices gives opposite row marginals and zero column marginals, and likewise on the right. We will route the preceding data to one left-right pair at the same product point, and connect the totals there.

**The bounded part of the routing.** Call a left-right pair at the same point locked if the distinguished coordinates are different, so one coordinate anchors \(z_i\) and another anchors \(z_j\). All relation contributions were placed at vertices belonging to such pairs. With two fixed distinct distinguished coordinates, one can vary any free coordinate by a unit along alternating paths, simply using the opposite side at the corresponding product position. To change the left distinguished coordinate, first set a spare coordinate equal to \(z_i\) and use a right vertex at the common position to pass to that new orientation. The same holds on the right. Thus every ordered pair of distinct orientations can be changed to \((1,2)\). For instance when the two need to be interchanged the third spare position permits three successive changes. All other coordinates can then be moved to zero. This gives a common locked pair, joining every relation contribution by paths of length \(O(1+\sqrt{1+\lambda})\), with all coordinates of norm at most \(C(1+\sqrt{1+\lambda})\). The weights and their reciprocals there are bounded above by \(C\exp(C\sqrt{1+\lambda})\).

**The distributed row marginal.** If \(K(i,j)\ne0\), then \(\|z_i-z_j\|_\infty\le B\). At any fixed orientation a left copy can therefore move its free coordinates one lattice step at a time along two-edge paths, using right copies at the same orientation and matching free coordinates. Move the distributed row marginal \(w(i')^2 K(i,j)\) to the origin of the free coordinates in that orientation. More precisely, take a nearest-neighbor tree toward zero on the free integer coordinates, decreasing \(\ell^1\)-norm by one at each parent step. For each nonroot free point put the total weight in its descendant subtree times \(K(i,j)\) on the edge from its left copy to the corresponding right copy, and the negative of this value on the edge from its left parent to that same right copy. Each right marginal is zero. Each nonroot left marginal is the prescribed value. At the root there remains the task of putting \(K(i,j)/l\) into its left marginal. The descendant weight sum is at most a constant times the squared weight there. At depth \(h\) below a point there are at most \((2h+1)^{q(l-1)}\) descendants, each with weight squared smaller by \(e^{-h}\). Hence division by the two endpoint weights in each edge changes these subtree entries into coefficients bounded by \(C|K(i,j)|\). This argument has a uniform bound even at arbitrarily remote free coordinates. The series is absolutely summable before division for this fixed pair.

The remaining root can be taken to a locked pair by first moving one free coordinate from zero to \(z_j\) in the same orientation by the two-edge moves just used, then using that new coordinate as the right distinguished one. These moves are now in the bounded part of the routing. This proves the asserted scalar transport. The sum of all estimates in the bounded region for one level is \(C e^{c''\lambda}\) after division by weights, by the coefficient bound of (HF3), the number of original entries at that level, and the bounded-part cost. In the distributed region a row is involved only in its original bounded number of \(K\)-edges. Products stay inside a fixed displacement radius in the product grid. Each row copy involves only its own row energy \(\lambda\). The bounded occupancy of the grid also gives boundedly many possible incident edges at any column copy, even if it is named as a neighbor at many energies. For a column-relation contribution all its incident pairs are at the same spatial product point with the indicated orientation labels available; their synthesized sum vanishes there. To see that the formal column cancellation is legitimate also after summing over \(\lambda\), at a fixed column copy only boundedly many distinct row copies are adjacent. Each original row has one designated energy. If scalar marginals cancel at a vertex, the routing creates no nonzero scalar contribution to its total there. Thus summation of the vector equations uses only finite sums over incident row types. This verifies (HF4) after dividing the scalar marginals by \(w(i')\) and \(w(j')\), respectively.

## 5. The symmetric step and positivity

Take one additional copy of the replicated coordinate space per letter, with zero frame vectors there. Use the notations
\[
       Q''=(Q',0,\ldots,0)^\top,\qquad
       A=[I,U_1,\ldots,U_b],\qquad
       S=A^*\operatorname{diag}(e^{-\tau\lambda_i})A .
\]
All product sums defining \(S\) are finite entrywise. For \(\tau>2c''\), \(S\) is bounded since \(\operatorname{diag}(e^{-\tau\lambda_i/2})A\) has uniformly bounded entries and bounded degree on both sides. The last factor has finite propagation, hence \(S\) is a real symmetric finite-propagation matrix. Define \(D_p\) to have \(B'_p\) on the first block, identity in both off-diagonals joining that block to copy \(p\), and all other blocks zero. These matrices are bounded, symmetric and local. Equations (HF1) and (HF4) give
\[
             A D_p Q''=B'_p Q'+U_p Q'=Q'M_p,\qquad
             A^*Q'=Q''.
\]
Here \(U_p Q'\) and \(A^*Q'\) are read as row identities, so even before heating their specified outputs are well-defined. Since the replicated frame is pure in energy, multiplying by the heat gives
\[
              S Q''=Q''e^{-\tau L},\qquad
             S D_p Q''=Q'' e^{-\tau L} M_p .
\]
These are bounded operator identities. In particular the products use no unresolved combinations of several energies in a row.

The exponent of the product grid is finite and its occupancy is uniformly bounded. The local splitting in [UJ, Section 10](unbounded_channel.md) replaces the symmetric \(D_p\) by a common diagonal finite alphabet with a bounded number of copies per address. For precision, put one cell for each edge and vertex. Split each coordinate isometrically among its incident cells with equal amplitudes. On an edge cell use the symmetric off-diagonal entries multiplied by the reciprocals of the endpoint amplitudes and on a vertex cell the correspondingly rescaled diagonals. These still have uniformly bounded norm. Express each resulting family \(B_j\) as the compression of diagonal values \(\pm M e_j\) by stacking the square roots of \(I/(2b)\pm B_j/(2M)\), with large fixed \(M\). Write \(W\) for this local splitting isometry. Then \(WSW^*\) and \(WQ''\) retain both signed identities, and each row of the latter occupies at most two energies. Retain all nearest grid adjacencies when defining a connected testing graph, padding by zeros when needed. Exponential decay of the unit in product coordinates gives (US1) because graph distance from an occupied origin to a row is at most a constant times one plus its grid distance. The two signed identities give (US2) directly. By [US](unbounded_signed.md) this proves HF. \(\square\)

The graph introduced by replication need not retain the original minimal exponent. This is a finiteness theorem. It differs from the sharp bounded matrix criterion [L](lead_lift.md), which starts from a symmetric sparse extension and additional algebraic or positive constraints, and which handles early specified positive times.


## 6. Finite excess and skew rank

The defect condition (HF3) has a useful consequence independent of any bounds on Gram inverses. Let \(r_\lambda=\dim\ker(Q^*|_{\ell^2(I_\lambda)})\) be the Parseval excess at one energy. For an original graph of degree at most \(a-1\) after taking the fixed propagation power, assume the excess is bounded above by \(r\), with no bound on the number of nonzero singular values of an individual letter block. Then for any finite-propagation matrix \(K\) with \(P K P=0\), its \(\lambda,\mu\) submatrix has rank at most \(2r\). Indeed
\[
        K_{\lambda\mu}=(I-P_\lambda)K_{\lambda\mu}
                                +P_\lambda K_{\lambda\mu}(I-P_\mu).
\]
Here \(P_\lambda=P|_{\ell^2(I_\lambda)}\). Hence \(K_{\lambda\mu}\) has nonzero entries on at most \(2ra\) different rows and the same number of columns. Choose a row basis from its own rows, and all other rows are supported in the union of those supports. Apply the same proof to columns.

To split this submatrix **without enlarging its row or column support**, write \(I,J\) for these two supports, and \(U\) for orthogonal projection in \(\mathbb R^I\) onto \(\ker(Q^*|_{\mathbb R^I})\). The matrix \(U K_{\lambda\mu}\) has null columns supported inside \(I\). The remaining matrix \((I_I-U)K_{\lambda\mu}\) has null rows supported inside \(J\): for every \(w\), \(K_{\lambda\mu} Q w\) belongs to that column kernel, by the original compression. Thus (HF3) follows with arity \(2ra\), since all its column indices still lie in \(N_\lambda\). Norms increase only by a fixed factor in the coefficient sums. In particular, for bounded \(T\) in (HF1) take its symmetric part as \(B\). This proves:

**Corollary HF5.** A pure-energy Parseval frame of polynomial row count and uniformly finite excess at every energy, on a graph of polynomial uniform growth with bounded directed multiplication lifts, suffices for a late-ray comparison in some finite separated dimension. No hypothesis on the ranks of transitions or on the algebra of the outgoing range projections is used.

One can replace finite excess by a uniform bound on the rank of each ordered energy pair of the skew defect \(T-T^*\) in this bounded-lift case. In particular finite excess is not necessary when the directed lifting already happens to be symmetric. If the nonzero entries of \(T\) are allowed exponential size at the row energy, the same proof works assuming any bounded local symmetric compression and the bounded excess or the corresponding rank condition on \(T-B\). There is no conditioning requirement on the possibly nearly dependent rows in a relation, since orthogonal projection was used only on a bounded finite set and entered with operator norm one.

## 7. An algebraic alternative for genuinely unbounded coefficients

We give another sufficient condition, which does **not** assume a bounded compression. Suppose
\[
  |T_p(i,j)|\le C\exp(c\min(\lambda_i,\lambda_j))                   \tag{HF6}
\]
on the directed edges. Suppose finite excess or bounded rank of the skew on every energy pair as above. Suppose in addition that the observed tuple satisfies
\[
                        \sum_{p=1}^b d_p f_p^2=1,\qquad d_p>0.     \tag{HF7}
\]
For example a complete invariant band under a transitive group has constant sum of squares, normalized by its dimension. The same proof allows any positive-definite quadratic identity in the centered letters, after a fixed linear change. This is an algebraic identity only on the smooth source.

**Theorem HF8.** Under (HF1), (HF6)–(HF7), the given row and graph count hypotheses and the stated finite excess or skew ranks, some finite-dimensional high-rank late comparison exists. No uniform bound on the directed matrix entries is needed. If the original \(T_p\) are symmetric one can omit the excess or skew-rank hypotheses entirely.

**Proof.** Use \(B_p=(T_p+T_p^*)/2\) and \(K_p=T_p-B_p\) for the algebra up to and including (HF4). Here \(B_p\) may be unbounded. Its only use in the transport is in the row identities \(P K_p P=0\), valid entrywise on the finite energy pairs. The construction of Section 6 splits each pair separately with no support enlargement beyond its own active row and column sets. In every subsequent transport of that pair the original labels at the two endpoints of every matrix entry still have energies \(\lambda,\mu\). For the bounded-position part of its transport one may arrange that all free-coordinate addresses cost at most \(C(1+\min(\lambda,\mu))^{1/2}\). Indeed every active row of the pair is within the fixed propagation distance of one of its active columns and conversely. Thus each address is small by either endpoint estimate. The arity is bounded and so is the total number of nonzero entries of the pair. The subtree part has a fixed cost in the rescaled matrix entries as already proved. This gives a bound as in (HF6) with a changed constant and exponent for \(U_p\) on the replicated space. Now set
\[
                       D_p=B'_p+U_p+U_p^* .
\]
These symmetric matrices have finite propagation and \(D_p Q'=Q'M_p\) entrywise. They satisfy (HF6) on the replicated labels. For symmetric \(T_p\) take simply \(D_p=T_p\), \(Q'=Q\) with no replication.

Stack the following local operations in one column:
\[
                 V=2^{-1/2}(I,\sqrt{d_1}D_1,\ldots,
                                            \sqrt{d_b}D_b)^\top .
\]
Write \(\widehat Q=VQ'\). The expression is well-defined because each block row is a known bounded operation on the range of \(Q'\). Then \(V^*VQ'=Q'\) entrywise by (HF7), and \(\widehat Q\) is a Hilbert isometry by the same identity and the actual inner products on the physical space. Its rows have bounded spectral support since they are combinations of boundedly many pure-energy rows. The unit image decays exponentially with grid distance: \(Q'1\) has this property by construction, and the other slots are scalar multiples of \(Q'f_p\) whose base-frame indices likewise lie in finite sets.

Let \(B'_p\) now denote the bounded symmetric matrix on the stacked space with entries \(1/\sqrt{d_p}\) joining block zero to block \(p\), and all other entries zero. Then \(V^* B'_p V=D_p\). Use
\[
                       S=V\operatorname{diag}(e^{-\tau\lambda_i})V^* .
\]
The column bound in (HF6) makes this a bounded symmetric finite-propagation operator for sufficiently large \(\tau\), by factoring at half the time. The pure-energy rows of \(Q'\) imply, entrywise and hence as bounded operators,
\[
                 S\widehat Q=\widehat Q e^{-\tau L},
       \qquad S B'_p\widehat Q=\widehat Q e^{-\tau L}M_p .
\]
For instance the first equation uses \(V^*VQ'=Q'\); the second uses \(V^*B'_pVQ'=D_pQ'=Q'M_p\). Local multiplication of finite matrices per row justifies both even without assuming that \(V\) is bounded on its full sequence space. Section 5 and US now finish. \(\square\)

The construction in this section also works with a symmetric lift of arbitrary size whose **columns** alone satisfy the exponential bound at their own energy, since symmetry gives the row and minimum bounds automatically. For general directed lifts (HF6) imposes both. Controlling only the row exponent and having no bounded compression is a different problem.


## 8. Quotienting by chains of short relations

Here is a more general way to verify the hypothesis of Section 6. It allows an unbounded number of short relations, and skew rank is needed only on the residual space. Fix the finite energy pair \(I=I_\lambda,\ J=I_\mu\), and let \(K_{IJ}\) be its defect from (HF3). Let \(A\subseteq I,\ D\subseteq J\) be its active row and column supports. Write \(R_A\) for the orthogonal projection onto the span of all null vectors with at most \(m\) nonzero entries in \(A\), using \(Q^*\) restricted to \(A\). Define \(R_D\) likewise. Suppose:

* The kernel of \(Q^*\) inside each of \(A,D\) has dimension at most \(r\) larger than the corresponding short-relation space.
* A vector \(h\) in either short-relation space can be expanded in the indicated \(m\)-term null vectors there with total coefficient norm at most \(C e^{c\lambda}\|h\|_1\), using normalized null vectors. Here \(\lambda\) is the row energy.
* Each of the projections \(R_A,R_D\) has at most a fixed number \(m'\) of nonzero entries per row.

These requirements are per pair, uniform in all the labels. They hold, for example, if the local null vectors are orthogonal sums within disjoint groups of bounded size and the remaining excess is bounded. They also hold with overlapping groups when the stated projection and coefficient bounds are available.

Apply the splitting
\[
 K_{IJ}=R_A K_{IJ}+(I_A-R_A)K_{IJ}R_D+
                          (I_A-R_A)K_{IJ}(I_D-R_D).
\]
The first summand has columns in the short-relation span and the second has transposed rows there. They meet (HF3), by the assumed estimates. Since \(I_A-R_A\) and \(I_D-R_D\) are finite-dimensional orthogonal projections, no eigenvalue gap is inverted in these algebraic steps. The last summand still has zero physical compression, is supported in \(A\times D\), and has bounded row and column valence by the third condition. Its rank is at most \(2r\) by the proof in Section 6 on the two reduced index spaces, since the remaining kernels have dimension at most \(r\). The rank-to-support argument of that section now applies. The active addresses, even after mixing inside \(A,D\), have sizes controlled by both energies, since every original active index touched at least one edge of the original propagation graph for this same pair. Thus the use of (HF3) remains legitimate despite the support changes within the finite rectangles.

This proves the same conclusion as HF. It also proves the analogue of HF8 using (HF6) provided the coefficient bound in the second bullet is taken with \(e^{c\min(\lambda,\mu)}\). A fixed number of successive reductions by short-relation spaces works as well. At each stage use null vectors in the remaining kernel subspace, expressed in the original coordinates with bounded support, and retain a uniform bound on the number of entries per row of their orthogonal projection. Each projection kills actual physical vectors, and a bounded number of such products only changes the constants in the last argument.

## 9. Why a simple O6 scalar split does not suffice for UJ7

The following obstruction is to an intermediate operation in one proof strategy. It does not refute a general converse to [UJ7](unbounded_channel.md). We use the finite square-grid examples of [UX](unbounded_new.md). On the \(L\times L\) torus graph \(Y\), write \(N=L^2\) and \(P=I-\mathbf1\mathbf1^*/N\). The central frame rows are \(v_y=P e_y\), all on one energy, with one null relation \(\sum_y v_y=0\). Keep a distinct leaf energy per oriented edge of the graph and the directed difference operator \(d\) and its transpose as in UX. The lifted matrix is bounded, sparse and symmetric on the enlarged coordinate space, and every single frame vector has projected growth \(O((1+k)^2)\).

Suppose the central relation is implemented by an arbitrary bounded-arity expression tree that partitions its summands, storing the partial sum of each subset as a new frame direction. At the root all \(N\) labels occur once, and the children partition each nonterminal subset, with at most \(a\ge2\) children. A leaf is a singleton. Follow a largest child until its size first drops to at most \(N/2\). The corresponding subset \(S\) has
\[
                        N/(2a)< |S|\le N/2.
\]
Its partial sum \(v_S=P\mathbf1_S\) has at least \(c_a L\) distinct output energies under one application of the multiplier. Indeed \(d v_S=d\mathbf1_S\) is supported on the edge boundary of \(S\). If at least \(L/(4a)\) horizontal rows are mixed, each supplies two boundary edges. Otherwise \(S\) has a full row since the mixed rows have fewer than \(N/(4a)\) points, and it has an empty row by the complement size. Every vertical column is now mixed and supplies two boundary edges.

An intermediate direction of this kind therefore cannot be assigned a fixed bounded number of children of uniformly bounded spectral support that span its projected letter action. The number of required children diverges with \(L\). The obstacle remains even if the partial relation is normalized and even though all coefficients of the original relation and of the one-step local multiplication are bounded by one. The example concerns the exact partial sums in a partitioning expansion. It does not exclude other bases, hidden coordinates, joint cancellations of neighboring relations, or the successful symmetric realization of UX itself.

The comparison with HB clarifies the obstruction. In O6 used on a true spectral block, any linear combination of the input vectors within that block already has boundedly many possible next blocks. This holds even during coefficient-splitting. In UJ7 it is only the chosen frame vectors which have the one-letter bound. Arbitrary partial linear combinations need not retain it. The routing in Sections 3–5 avoids such directions by realizing scalar marginals of bounded-arity relations simultaneously in several spatial coordinates, while Section 6 handles an unbounded support relation when the skew rank is small. An arbitrary directed frame of unbounded excess and no control on short relations is still outside this proof. In particular bounded degree and the UJ7 estimates alone have not been converted into a positive realization here.


## 10. Compact real algebraic image and higher-degree identities

One can weaken the spherical relation (HF7) to a compactness condition on the whole real locus when the individual lifts can be multiplied a fixed number of times with exponential column control. The following variant states the extra control explicitly.

**Theorem HF10.** Let \(Q'\) be an isometry on a polynomial-growth graph with pure-energy rows, allowing zero rows. Suppose \(Q'1\) decays exponentially in distance from a root, and there are real symmetric finite-propagation matrices \(D_p\) with \(D_p Q'=Q'M_p\) entrywise. Assume every fixed word \(D_w\) has entries bounded in modulus by \(C_w e^{c_w\lambda_j}\) at column \(j\) of energy \(\lambda_j\). Assume the real common zero set of all polynomial identities of the observed tuple is compact. Then a late-ray all-order comparison exists in every integer dimension strictly above the growth exponent of that graph.

For the statement just made no bounds on the abundance of the nonconstant eigenvalues in the frame are required. The wordwise condition follows, for instance, from (HF6) and a common adjacent-energy bound \(1+\lambda_i\asymp1+\lambda_j\) on the nonzero lifted entries, by bounded degree. Polynomial loss in such energy comparisons is allowed when the entry bounds are correspondingly better. For example polynomial entry bounds and a fixed polynomial bound on adjacent energies in each direction suffice since the required word lengths are fixed.

**Proof.** There are finitely many polynomial identities \(g_1,\ldots,g_q\) with the same common zero set by Noetherianity. Choose \(\delta>0\) so small that \(1-\delta(1+\sum x_i^2)\) is strictly positive there. By [Schmüdgen's Positivstellensatz, in Schweighofer's formulation](https://www.math.uni-konstanz.de/~schweigh/publications/schmuedgen.pdf#page=1), applied to the \(2q\) inequalities \(g_j,-g_j\), this polynomial equals a sum of squares modulo the ideal generated by the \(g_j\). Indeed every nonempty product of the defining inequalities vanishes modulo that ideal. Thus a finite family \(p_\nu\) satisfies
\[
           \delta(1+\sum_p f_p^2)+\sum_\nu p_\nu(f)^2=1.
\]
Evaluate each \(p_\nu\) in any fixed monomial order to form a finite-propagation operator \(R_\nu\). The real symmetry of each \(D_p\) implies that both \(R_\nu Q'\) and \(R_\nu^*Q'\) equal \(Q'p_\nu(M)\) as row identities, since on the reached subspace the operators \(M_p\) commute.

Stack \(V=(\sqrt\delta I,(\sqrt\delta D_p)_p,(R_\nu)_\nu)^\top\). Then \(V^*VQ'=Q'\) entrywise and \(\widehat Q=VQ'\) is an isometry. The appropriate symmetric bounded mark joining the first slot to the \(p\)-th letter slot has both entries \(1/(2\delta)\), giving \(V^*B_p V=D_p\). The new analysis has a fixed bound on the number of energies per row, by locality and bounded degree. The column of the unit still decays exponentially. Here is the verification in the case of infinitely repeated energies. Each finite word in the letters applied to the unit has finite spectral support. Indeed the pure rows span each energy, and on each such row \(M_p\) is a finite combination of neighboring rows by the transpose of \(D_p Q'=Q'M_p\), using symmetry. Finite dimensionality therefore suffices for every finite spectral input. For any \(R_\nu\) the entries at column energy zero are uniformly bounded by assumption. Only such columns can contribute to \(R_\nu Q'1\), so the finite-propagation estimate preserves the exponential bound, with a changed multiplicative constant.

Choose \(\tau\) exceeding twice the largest exponential constant for the finitely many lifted words used in \(V\). The matrix \(V\operatorname{diag}(e^{-\tau\lambda_i})V^*\) is bounded by heat weighting on the columns of \(V\), with both support degrees uniformly bounded. The same calculation as in HF8 gives the two signed identities. Splitting the marks and applying US proves the claim, including preservation of any logarithmically improved volume bound sufficient in US. \(\square\)

Under the directed hypotheses of Section 7 the additionally constructed symmetric lift \(D_p\) on the product graph still obeys any common adjacent-energy comparability of the original nonzero pairs: all transported terms for an energy pair connect copies at those same two energies. This gives a second route from directed equations with unbounded coefficients to a positive comparison, at the expense of extra spatial dimensions. The compact real-locus assumption here is about polynomial relations of the observed tuple, not the boundedness of the smooth image alone. In contrast to [L](lead_lift.md), HF10 permits unbounded matrix entries away from the physical range. It proves existence on a sufficiently late ray.


## 11. A sparse zero compression may have no short relation certificate

The extra relation assumption in Section 2 cannot be deduced solely from bounded degree, polynomial volume and the identity \(P K P=0\). Here is a finite family demonstrating this, even for skew defects. Take the alternating bilinear form on \(\mathbb R^{2m}\) with matrix
\[
                K=\begin{pmatrix}0&I_m\\-I_m&0\end{pmatrix}.
\]
Its graph is a matching. A connected graph containing the matching has linear uniform volume with uniform constants by ordering the matched pairs consecutively along a line. Take a real symmetric \(m\times m\) matrix \(A\) with all square minors nonzero, and the isometry
\[
               Q=\binom{I_m}{A}(I_m+A^2)^{-1/2}.
\]
For instance \(A_{ij}=1/(x_i+x_j)\) with \(0<x_1<\cdots<x_m\) has this property. A linear relation on a square minor of size \(j\) would give a rational function \(\sum_{l=1}^j c_l/(x+y_l)\) with \(j\) distinct positive zeros, for distinct positive \(y_l\). The numerator has degree at most \(j-1\), so all residues vanish. We have \(Q^*KQ=0\) by symmetry. But every \(m\) rows of \(Q\) are independent, by column elimination of the selected identity rows and the nonzero minors just checked. Thus there is no nonzero null relation among \(m\) or fewer rows. Any decomposition (HF3) of this \(K\) needs arity larger than \(m\). This example is about a prescribed compression defect, not about all possible choices of lifts for a smooth record. For instance zero operators could themselves be lifted by zero.

A coefficient issue is also independent of local arity. Consider Parseval rows \(v_1=\epsilon e_1,\ v_2=(1-\epsilon^2)^{1/2}e_1,\ v_3=e_2\) of a two-dimensional space with a common energy \(\lambda\). For \(M e_1=e_2,\ M e_2=e_1\), impose that row 3 can only use rows 1 and 3, using the graph path \(2,1,3\). The necessary coefficient of row 1 in its directed expansion is \(1/\epsilon\). Taking \(\epsilon=\exp(-\lambda^2)\) defeats any fixed heat damping at that prescribed radius. This illustrates the need to check uniformity of the coefficient estimates, not only algebraic solvability. Enlarging the radius to two removes this particular difficulty. The example is no obstruction to a different graph or a different realization.
