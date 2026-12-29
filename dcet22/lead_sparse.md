# Sparse factorizations without a diameter bound

## 1. The result

Use the all-order record of [F](../dcet2/lead_frame.md) on a closed connected smooth manifold with a complete nonconstant finite band. Let \(A_p\) denote the centered observed multiplications on the reached Hilbert space \(\mathcal H\), with energy spaces \(H_\lambda\). Assume full gradient rank at one point. Suppose all nonzero individual blocks \(B=\Pi_\mu A_p|_{H_\lambda}\) have rank at most a common finite \(s\). We study existence in some finite dimension \(n\) at some time list of rational rank greater than \(n\), with fixed positive spacing throughout.

Use separate orthonormal bases of the initial spaces \(F_B=\operatorname{ran}B^*\) on each energy. Write their union, retaining indices, as \((r_i)_{i\in I_\lambda}\), and
\[
       z(v)=(\langle r_i,v\rangle)_{i\in I_\lambda},
                 \qquad C_\lambda=(\langle r_i,r_j\rangle)_{ij}.
\]
The support of \(v\) here means \(\operatorname{supp}z(v)\). The vectors span since a common orthogonal vector is killed by every \(A_p\), impossible for a nonzero smooth eigenvector by unique continuation for one eigenletter. We use two tests.

1. Each level has a spanning family on which every individual vector reaches at most a common finite number of distinct terminal energies in exactly two projected multiplications. All intermediate energies and both letter choices are allowed.
2. Each \(C_\lambda\) is a sum of positive semidefinite matrices supported on at most \(k\) indices each, for a fixed integer \(k\). No restriction is placed on the diameter of these sets. Equivalently each level has a Parseval family of support sizes at most \(k\).

Test 1 gives bounded overlap of the \(F_B\) at each level. Indeed select at most \(s\) tested vectors at the opposite level whose images by \(B^*\) span \(F_B\). Each nonorthogonal neighbor \(F_{B'}\) contributes a nonzero output by \(B'B^*\) on one of these vectors, and at most the number of letters can share an endpoint. Thus the overlap degree is bounded. Coloring gives \(|I_\lambda|\le C\dim H_\lambda\). Conversely initial directions give test 1 from bounded overlap, by [AU](../dcet21/audit_ug.md). The equivalence in test 2 follows by representing a factorization as \(W^*W=C_\lambda\) and mapping \(r_i\) to the corresponding column of \(W\). Support sizes depend on the bases by at most a factor \(s\).

**Theorem SG.** Suppose one can select a basis among the features \(r_i\) in each \(H_\lambda\) whose Hilbert dual vectors \(h_a\) have uniformly bounded supports and \(\|h_a\|\le C e^{c\lambda}\). It is enough to require this hypothesis after test 1 passes. Then the two tests together are equivalent to a finite-dimensional free high-rank comparison, and also to [UJ7](../dcet21/unbounded_channel.md) at some finite exponent. In particular this applies whenever
\[
             \sup_\lambda (|I_\lambda|-\dim H_\lambda)<\infty .
                                                               \tag{SG1}
\]
One can use this last bound separately on each orthogonal component of the overlap graph. No lower bound on nonzero singular values of the individual transition matrices is needed.

The positive conclusion gives a common comparison on sufficiently late time intervals. We do not infer an exact dimension or existence at prescribed early times. The new point is that even extremely nonlocal supports of a Gram factor may be used without a condition on the growth of the graph enlarged by those supports. A polynomial identity in the centered letters with nonzero constant term is unnecessary.

## 2. Preliminary bounds

By [UG-B §6](../dcet21/unbounded_new_gram.md), under test 1 the feature bases can be chosen so that the graph of nonzero Gram entries and nonzero reversal entries in the multiplication blocks has uniform polynomial growth. This uses the argument before the local factorization. Write
\[
 A_p=\sum_{i,j} a^p_{ij}\,r_i r_j^*,\qquad a^p_{ij}=a^p_{ji}.
\]
The coefficients are the block entries between the chosen bases of \(F_B,F_{B^*}\), including diagonal blocks, once per ordered block. They are uniformly bounded with bounded numbers of partners. The same holds for Gram entries. The graph is connected by the simple unit and cyclicity, since distinct components span orthogonal reducing spaces. By [O7 §6](../dcet2/orders_growth.md) there are distinct integer addresses \(x_i\in\mathbb Z^q\) in some fixed dimension, with bounded displacement on edges and
\[
                 |x_i|_\infty\le C\sqrt{1+\lambda_i}.              \tag{SG2}
\]
Here \(\lambda_i\) is the energy of \(r_i\), and the count through energy \(R\) is polynomial by coloring and the Weyl bound.

The dual-basis hypothesis may use other choices of bases. Keep the same dual vectors \(h_a\) to selected old features \(u_a\), so \(v=\sum_a\langle u_a,v\rangle h_a\) at that energy. Each \(u_a\) is a combination of at most \(s\) new features. Each new feature occurs in at most \(s\) such expansions. Thus this decomposition still has bounded arity on vectors of bounded support, and each \(h_a\) has bounded support.

We also have
\[
       \|z(v)\|^2\ge c(1+\lambda)^{-C}\|v\|^2,\qquad v\in H_\lambda .
                                                                  \tag{SG3}
\]
Indeed the left side controls \(\sum_p\|A_p v\|^2\) by the uniform block norm bound. A fixed nonconstant eigenletter has a power sublevel-set estimate by finite vanishing order and compactness, while normalized eigenvectors have polynomially bounded sup norms, as in [UG §2](../dcet21/unbounded_new_gram.md). On any orthogonal component take a basis of maximal absolute determinant in orthonormal coordinates on its span. By Cramer's rule its dual vectors have all feature pairings bounded by one. With (SG1) on each component at most a fixed number are nonzero. Equation (SG3) gives the required polynomial bound.

## 3. Adding specified rows

**Insertion lemma.** With test 2 we may require a Parseval family containing the following two lists of rows, with bounded support for every remaining row.
\[
                  \sqrt{\delta}\,r_i,\qquad
                  \epsilon_\lambda h_a\quad(\lambda_a=\lambda),
               \qquad \delta>0,\quad\epsilon_\lambda\ge c e^{-C\lambda}.
                                                                  \tag{SG4}
\]
The number of rows through any energy \(R\) is polynomial.

Work on one energy. Let \(R\) be synthesis of the \(r_i\), \(S=RR^*\), \(C=R^*R\). Choose a fixed \(\delta>0\) so small that \(I-\delta C\) is diagonally dominant with nonnegative diagonal and \(G=I-\delta S\ge I/2\), using bounded Gram degree. Then
\[
         G=(I-\delta S)^2+\delta R(I-\delta C)R^*.
\]
This writes \(G\) as a sum of outer products of bounded-support vectors. For the square apply \(I-\delta S\) to the Parseval family, first reduced by conic Carathéodory to polynomial cardinality. Each support gains only immediate Gram neighbors. For the other term use the two-index positive decomposition of the diagonally dominant matrix.

Write \(G=\sum_j v_jv_j^*\) with support bound \(k_0\), and let \(l\) bound the supports of \(h_a\). A real symmetric form \(B\) nonnegative on vectors of support at most \(k_0+l\) satisfies
\[
       B(h,h)\le\langle h,G^{-1}h\rangle\,\operatorname{tr}(BG)
                   \quad\text{if }|\operatorname{supp}z(h)|\le l.
\]
Indeed write \(h=\sum_j\langle v_j,G^{-1}h\rangle v_j\), and apply first the two-vector Cauchy inequality for \(B\) on the span of \(h,v_j\), then ordinary Cauchy–Schwarz. Choose \(\epsilon_\lambda\) so that \(2\epsilon_\lambda^2\sum_a\|h_a\|^2\le1\), with the claimed lower bound by the norm and count hypotheses. Thus \(B\) pairs nonnegatively with \(G-\epsilon_\lambda^2\sum h_a h_a^*\). The cone of sums of outer products of vectors supported on at most \(k_0+l\) indices is closed, by compactness of its trace-one slice. Separation puts this difference in the cone. A second application of conic Carathéodory gives polynomially many residual rows. This proves the lemma.

## 4. The scalar equations before placement

Write the Parseval family as \(v_a\), indexed by a disjoint union of feature rows, distinguished dual rows and residual rows. Write \(\iota(i)\) for the row \(\sqrt\delta r_i\). Let \(Q\) be the analysis. Define matrices by
\[
 T^p_{a,\iota(j)}
       =\delta^{-1/2}\sum_i a^p_{ij}\langle v_a,r_i\rangle,
 \qquad B^p_{\iota(i),\iota(j)}=\delta^{-1}a^p_{ij}
\]
and put zero elsewhere. Then \(T^pQ=QA_p\), \(Q^*B^pQ=A_p\), and \(B^p\) is bounded symmetric. Each row of \(T^p\) has bounded support and entries, although its column counts can grow.

Put \(K=T^p-B^p\). Each column of \(K\) is a null relation for synthesis. It splits into a bounded sum over neighbors \(i\) of \(j\), each on the one energy \(\lambda_i\), of multiples of
\[
          \sum_a\langle v_a,r_i\rangle v_a-\delta^{-1/2}v_{\iota(i)}=0 .
                                                                  \tag{SG5}
\]
In this display a sum for a given energy uses only that finite level. Every term on the left has a bounded-arity decomposition \(v_a=\sum_{b\in D(a)} c_{ab}v_b\) into distinguished dual rows at the same energy, with \(|c_{ab}|\le C e^{C\lambda_a}\). For a distinguished dual row use itself. For every other row take coefficients \(\langle u_b,v_a\rangle/\epsilon_{\lambda_a}\), omitting zeros. Thus replacing each individual \(v_a\) in (SG5) by its short decomposition leaves zero coefficient on every dual row by independence. This includes the negative term of (SG5). The total absolute cost in each relation is \(O(e^{C\lambda_i})\). In particular each column of \(K\) splits into short relations with exactly the original scalar column total at each row index after summing, even if those totals vanish.

## 5. Placing the copies of a row

The next step differs from [HF §§3–4](../dcet21/hom_frame.md) in that a row may need **several** simultaneous addresses. For each feature row use the single anchor \(x_i\). For every other row \(v_a\) take all distinct \(x_i\) in its support plus a unique identifying address \(x'_a\) of norm at most \(C\sqrt{1+\lambda_a}\). Such identifying addresses exist in a possibly enlarged integer grid by polynomial counting and enumeration. Reserve disjoint residues for the two kinds of addresses. Remove any zero rows. The ordered list of anchors of row \(a\) has length \(1\le d_a\le D\) for a uniform \(D\). Distinct rows have distinct identifiers, taking the anchor itself as identifier on a feature row. There is a constant \(J\ge1\) such that
\[
 K(a,\iota(j))\ne0\quad\Longrightarrow\quad
        x_j\text{ is within }J\text{ of some anchor of }a .
\]
For nonfeature rows this follows from the formula for \(T^p\), and for features it uses the original Gram and reversal graph. The same \(J\) bounds the displacement of \(B^p\) on single anchors.

Choose a fixed integer \(l>(1+\max_a|D(a)|)D+2D+3\). On \(Y=(\mathbb Z^q)^l\) put a copy \(a'\) of \(a\) at every injection of its ordered anchors into the \(l\) coordinates, with arbitrary values on all the remaining coordinates. Call the injection its orientation. Write \(\mu(x)=c_q e^{-|x|_1}\) for a probability on one coordinate. For a copy with orientation \(\theta\) and position \(y\) put
\[
   w(a')=(l(l-1)\cdots(l-d_a+1))^{-1/2}
                 \prod_{h\notin\operatorname{im}\theta}\sqrt{\mu(y_h)} .
\]
The weights give an isometric copying map \(\mathcal D\) and analysis \(Q'=\mathcal DQ\). Occupancy is bounded since one coordinate identifies the row and there are only boundedly many orientations at a point. The unit has exponential decay after padding with empty positions of the grid, since only finitely many original zero-energy rows occur. Lift \(B^p\) as \(B'\) on feature copies of identical orientation and free coordinates. This bounded symmetric matrix is a sum over disjoint copies of the feature matrix, with \(B'Q'=\mathcal D B^p Q\) and bounded jumps.

## 6. Realizing the two marginal systems

We construct a local matrix \(U\) between general copies \(a'\) and feature copies \(b'\), writing \(b=\iota(j)\), with
\[
          U^*Q'=0,\qquad U Q'=\mathcal D KQ,\qquad
               |U(a',b')|\le C e^{C\lambda_a}.                   \tag{SG6}
\]
For each original pair \((a,b)\) use the bipartite graph of its copies with edges for positions at sup distance at most \(J+1\). Construct signed scalar entries \(t(a',b')=w(a')U(a',b')w(b')\).

Require row marginals \(w(a')^2 K(a,b)\). For the column marginals expand the column \(K(\cdot,b)\) into short null relations as in Section 4. At one copy of \(b\) place all coefficients of each such relation, with distinct coordinates holding the anchor of \(b\) and the entire lists for all participating \(a\)'s. Use disjoint coordinate sets for the participants, even if some anchor values coincide. Other coordinates are zero. The choice of \(l\) suffices. Every such contribution is adjacent to a copy of \(a\) at the same position. The total column marginal for the original pair is \(K(a,b)\), equal to its total row marginal. Each column copy has zero synthesized marginal against the original \(v_a\), precisely because entire relations were placed together.

For each original pair use alternating paths, with edge entries successively \(c,-c,c,\ldots\), to transfer the signed marginals to a common pair. Such a path has zero total at each interior vertex. We verify access and estimates, including pairs where \(K(a,b)=0\) but individual column marginals are nonzero.

A coincident pair of copies with disjoint anchor coordinate sets can move its free coordinates in unit steps, by alternating through copies of the opposite side. It can also change which coordinates carry the anchors. First set a free coordinate to the value of the anchor to be moved, then use the opposite vertex at that same point to change the orientation of that anchor. Freeing the previous coordinate permits repetition. A spare coordinate suffices for a permutation. This connects all coincident pairs of the indicated kind to one chosen pair with prescribed orientation and all free coordinates zero. For each short column relation on a level \(\lambda_a\) the anchor values of all participants have size \(O(\sqrt{1+\lambda_a})\) by (SG2), including \(x_j\) because it is within bounded distance of the original \(x_i\) in (SG5). Thus the routing lengths and all coordinate sizes during these moves are \(O(1+\sqrt{1+\lambda_a})\). In this part both reciprocal weights are at most \(C e^{C\sqrt{1+\lambda_a}}\). The polynomial total count and exponential coefficient estimates apply to the sum of all contributions from this energy, since the total number of original pairs generating terms on this level is polynomial in \(1+\lambda_a\).

For distributed row marginals take \(K(a,b)\ne0\). In each row orientation one anchor of \(a\) is within \(J\) of \(x_j\). Use that same coordinate for the single anchor of \(b\), keeping every other coordinate unchanged in the chosen \(b\) vertex. Each such right vertex joins two left copies differing by one unit in a free coordinate. Root the free grid at zero by decreasing \(\ell^1\) distance at each parent step. At a nonroot left vertex use on its edge to this right vertex the total row marginal of its descendant subtree, and the negative on the edge from its parent to that right vertex. This produces the desired nonroot row sums and zero column sums. Subtree totals are bounded by \(C w(a')^2 |K(a,b)|\) because the count at depth \(h\) below a given vertex is polynomial in \(1+h\) and squared weights decrease by \(e^{-h}\). The right weight at these edges differs from the left weight by the factors for the additional anchors of \(a\), every one of size \(O(\sqrt{1+\lambda_a})\), and by a bounded factor for a parent step. Thus division by the two weights still costs at most \(C e^{C\sqrt{1+\lambda_a}}\) in the resulting entries. This estimate is uniform even arbitrarily far in the free coordinates.

The remaining row sum at the root of each orientation is the total for that orientation. Move a spare coordinate from zero to \(x_j\) by these same two-edge moves, then anchor the right copy there. We have reached a coincident pair with disjoint anchor sets. The rest of the routing is in the bounded region already treated. As the totals match for each original pair, these operations produce every prescribed marginal, joining final opposite marginals by one edge. For fixed \(a',b'\) the distributed part has only finitely many orientations, and contributions from the bounded region have the already proved bound. Bounded grid occupancy and the fixed jump ensure bounded rows and columns in support cardinality. Each scalar pair construction has finite sums at each copy. At a fixed column copy the grouped short relations involve only boundedly many original row identities because their anchors must be present there. This proves the zero synthesis after summation. Dividing the row and column equations by their respective copy weights proves (SG6).

Now \(T'=B'+U\) has \(T'Q'=Q'A_p\), \((T')^* Q'=B' Q'\), with the exponential row bound. These are exactly the sufficient conditions (P2) of [PP §3](../dcet21/lead_pure.md), which require no numerical spectral gap condition in this direction. The grid has uniform polynomial growth. One can pad with zero rows and keep every grid adjacency. This gives a common late-time realization in finite dimension. Necessity and the equivalent formulation with UJ7 follow from [UJ §9](../dcet21/unbounded_channel.md) as described in Section 1. \(\square\)
