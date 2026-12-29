# NE. Bottlenecks, ends and a rank-one support classification

## 1. Exact rank-one criterion

Take finite flat quotient bands, their visible frequency rank \(d\), and the carrier convention of [NQ](nil_quotient.md). The basic time question here is one common realization at infinitely many positive times in a compact positive interval with uniformly bounded jumps. As throughout NI and NQ, the resulting equivalences also apply at a prescribed finite list in the regimes where NQ gives its signed test, including one step if \(V_Y(R)=o(R^{d+2})\) along an unbounded sequence. For a graph with exponential growth no finite-dimensional Euclidean placement of the full support is possible. We include such graphs here to address the separate intrinsic support problem. Every graph statement has fixed positive cell separation in its graph metric.

**Theorem NE1.** Let \(Y\) be any infinite connected bounded-degree graph and \(d=1\). A realization with support quasi-isometric to \(Y\) exists if and only if there are maps \(F_j:Y\to Y\), \(j\in\mathbb N_0\), satisfying
\[
     F_0(y)=y,\qquad d_Y(F_{j+1}(y),F_j(y))\le C,\qquad
                \sup_z\#\{j:z\in F_j(Y)\}\le C.                 \tag{NE1}
\]
Consequently in this case one may require commuting positive semidefinite steps, a common floor and exact support equal to a fixed finite blow-up of a power of \(Y\). The test holds for every nonamenable graph \(Y\) of bounded degree.

**Proof.** From NQ obtain a signed test on a graph \(A\) quasi-isometric to \(Y\). Every site belongs to \(I_0\). From any incidence over \(j\), equation (NI1) in the reverse orientation guarantees a neighbor in \(I_{j+1}\) at bounded distance, since the returned margin entry is positive. Choose successively such neighbors for every starting site. Bounded overlap gives the last bound in (NE1). This test transfers by quasi-isometry as in [NA Section 2](nil_positive.md). The converse and floor statement follow there by pushing forward the root law on \(Y\) along these trajectories and using positive adjacent couplings.

For the nonamenability assertion use the bounded-degree isoperimetric convention \(|B_1(E)|\ge(1+\eta)|E|\) for every nonempty finite vertex set \(E\), with a fixed \(\eta>0\). Then \(|B_R(E)|\ge2|E|\) for one fixed integer \(R\). Hence there are injections \(i_0,i_1:Y\to Y\) with disjoint ranges and \(d_Y(i_b(y),y)\le R\). Indeed match the two copies of \(Y\) into \(Y\), each vertex having its \(R\)-ball as candidate set. For every finite list of left vertices the neighborhood condition follows by applying the inequality to its projection onto \(Y\). The finite matching lemma follows by induction, splitting at a proper nonempty tight subset when one exists and otherwise matching one vertex arbitrarily and deleting its choice. A diagonal subsequence over increasing finite lists gives the two injections by finiteness of each candidate set. Set \(F_j=i_0^{j-1}i_1\) for \(j\ge1\). Their ranges are pairwise disjoint by injectivity of \(i_0\) and disjointness from \(i_1(Y)\), while successive jumps have size at most \(R\). Thus (NE1) holds with overlap at most two. \(\square\)

The [single-step boundary theorem NB](nil_single.md) below gives additional local cut inequalities without assuming global signed transports. It applies in particular to the one-ended examples of [NY](nil_spectrum.md), including all their single-time thresholds.

## 2. A dimension bound for arbitrary finite bottlenecks

The following result needs only positive probability masses \(\mu_p\) on the states above each label \(p\in\mathbb Z^d\), with total one per label, bounded-degree \(Y\), bounded location overlap and signed transports of bounded jump \(J\) and finite total variation separately across each neighboring pair. Here location overlap bounds the number of different labels present at a single \(y\in Y\). Pushforward from a carrier by a regular map preserves it. Orthant tests are reflected separately in each coordinate as in NI. Write \(\mu_p(E)\) for the mass over a given subset of \(Y\).

For a set \(E\subset Y\), let \(b(E)\) be the number of undirected edges between \(E\) and its complement. Distinct components, if any, may contribute separately. Let \(B_Y\) be the Boolean algebra of sets with finite edge boundary. For \(d\ge2\) there is a finitely additive probability \(\omega\) on \(B_Y\), vanishing on finite sets, such that
\[
    \#\{p\in\mathbb Z^d:\mu_p(E)\ne\omega(E)\}
                    \ \le\ C_0 b(E)^{d/(d-1)}
                      \qquad(E\in B_Y).                        \tag{NE2}
\]
The constant depends only on \(d\), the overlap cap, the jump bound and the degree bound. The assertion is exact, without a norm bound on the transport coefficients. Along any sequence of labels tending to infinity, the limits on finite-boundary sets all agree.

**Proof.** Let \(S_E\) be the labels present at a location within distance \(J\) of either endpoint of a boundary edge. It has cardinality at most \(C b(E)\). For neighboring labels outside this set, all transport entries joining opposite sides of the cut vanish. By the signed margins and absolute summability \(\mu_p(E)=\mu_q(E)\). There is a unique infinite component of \(\mathbb Z^d\setminus S_E\), since outside a sufficiently large box the lattice is connected for \(d\ge2\). Denote the common value there by \(\omega(E)\). The finite set \(W\) of remaining labels, including \(S_E\), satisfies the following bound. For each coordinate direction every line parallel to it meeting \(W\) meets \(S_E\), since otherwise the whole line belongs to the infinite component. Thus every coordinate projection dropping one coordinate has image of size at most \(|S_E|\). The elementary projection inequality \(|W|^{d-1}\le\prod_i |\operatorname{pr}_{\widehat i}W|\) gives the result.

For completeness, take a uniform random point on \(W\) when nonempty. Expand the entropy of each projected tuple in the order of coordinates. Conditioning on all previous coordinates only decreases each term by concavity of entropy. Summing gives at least \(d-1\) times the entropy \(\log|W|\) of the full tuple. Each projected entropy is at most the logarithm of its support size, proving the inequality. The empty case is immediate.

Finite additivity follows from eventual equality for each of finitely many sets. For a finite set \(E\), bounded location overlap allows only finitely many labels with positive mass there. Hence \(\omega(E)=0\). This proves (NE2). \(\square\)

This \(\omega\) can also be interpreted on the graph ends. Indeed, for each ball the finitely many infinite complementary components have well-defined masses adding to one. These distributions are compatible under refinement by larger balls, and the decreasing component choices are the ends. The entire proof below only uses finite additivity on \(B_Y\).



## 3. Uniformly thin exhaustions and tree decompositions

**Theorem NE2.** Suppose that for each \(R\) a finite set \(K_R\) containing the root ball of radius \(R\) has complementary components \(U\) with \(b(U)\le b\), where \(b\) is independent of the component and \(R\). Then \(Y\) cannot be a carrier for a rank-\(d\) flat comparison in the above regime when \(d\ge2\).

**Proof.** Take a fixed finite label set \(S\) with \(|S|>C_0 b^{d/(d-1)}\). For every \(U\) at every level of the exhaustion, some \(p\in S\) has \(\mu_p(U)=\omega(U)\). The complement of a nonempty finite set has only finitely many components by bounded degree and connectedness. They are disjoint. Thus
\[
        1=\sum_U\omega(U)
          \le\sum_{p\in S}\sum_U\mu_p(U)
          =\sum_{p\in S}\mu_p(Y\setminus K_R)\longrightarrow0,
\]
a contradiction since each fixed \(\mu_p\) is a probability on a countable set. \(\square\)

In particular the exclusion applies to every bounded-degree graph admitting a tree decomposition by finite bags with uniformly bounded intersections of adjacent bags. Here every graph vertex occurs on a nonempty connected subtree of the decomposition tree, and every graph edge has both vertices together in some bag. For a given radius choose a finite connected subtree of bags whose union covers the ball. Use that finite union as \(K_R\). Each complementary component is carried in one branch of the remaining decomposition tree since vertices outside the union have their subtrees inside single branches and adjacent subtrees intersect. Any neighboring vertex of \(K_R\) must occur on both ends of the attachment edge of that branch, by connectedness of its subtree. The number of crossing edges is thus bounded by the maximal adjacent intersection size times the graph degree. This proves the asserted hypothesis. The bags themselves are allowed to grow without bound.

For an infinite regular tree of degree at least three, NE1 and NE2 give the exact classification. In the common-infinite-time question **only visible rank one** among positive ranks is possible, even allowing support merely regularly mapped into the tree in the exclusion direction. The tree is nonamenable by counting boundary edges of each finite forest, and a finite root ball has complementary branches meeting just one edge each. Universal existence for rank one on the transitive support class includes any fixed compact interval of positive times with a common floor. The negative statement for ranks \(d\ge2\) uses the signed transport reduction. Exponential volume alone does not imply this reduction at a single positive time.

## 4. Quantitative boundary growth for finite complements

For a witness as in NI suppose also that the spectrum of \(B\) off the root is bounded by \(\theta<1\). Under a regular map to \(Y\) this gives constants \(c,C>0\), with an arbitrarily fixed origin, such that
\[
                \mu_p(Y\setminus B_Y(o,R))
                 \le \exp\{C(1+|p|_1)^3-cR\}.                 \tag{NE3}
\]
Indeed each signed normalized transfer is entrywise dominated by the power of \(B\) in (NI2), and \(B^D\sigma_0=\sigma_0\). Composing along a shortest label path bounds each amplitude by the corresponding quadratic-exponential product times \(\sigma_0\). The root probability has exponential tails outside graph balls by applying the root gap to the complement of a set reachable in \(l\) steps from any fixed positive-mass vertex, as in [R2](../dcet2/recognition.md). The regular location map only changes constants. This proves (NE3), also after reflecting the labels.

If \(d\ge2\), every finite set \(K\) containing the radius-\(R\) ball must have some complementary component \(U\) satisfying
\[
                      b(U)\ge c'\,R^{(d-1)/3}                  \tag{NE4}
\]
for all large \(R\). Indeed all labels of norm at most \(\eta R^{1/3}\), for a sufficiently small fixed \(\eta>0\), have total probability outside \(K\) at most \(e^{-cR/2}\) individually. Their number is at least \(c_\eta R^{d/3}\) and at most \(C_\eta R^{d/3}\). If every boundary were smaller than the right side with \(c'\) small enough, the proof of NE2 using this finite list would contradict \(1\le C_\eta R^{d/3}e^{-cR/2}\).

When transport is nonnegative, (NE4) improves to \(b(U)\ge c' R^{d-1}\). In that case iterated couplings give \(\mu_p(Y\setminus B_R)\le\mu_0(Y\setminus B_{R-J|p|_1})\). Even without any root tail estimate the same improved bound follows by using twice the discrepancy allowance of (NE2): if a label list of size \(l\) has at least \(l/2\) exactly correct values on each component, then \(\sum_{p\in S}\mu_p(Y\setminus K)\ge l/2\), while for \(|p|_1\le R/(2J)\) the mean mass outside \(K\) tends to zero by tightness of \(\mu_0\).

For one-ended carriers and more generally for a bounded number of exits, there is a different proof of this last power bound using only positivity of the margins, as explained next.



## 5. The unrestricted cut bound and finitely many ends

For every positive label rank \(d\ge2\), every location \(y\) carrying at least one state, and every finite set \(K\supseteq B_Y(y,R)\), the following inequality holds:
\[
            \sum_{\substack{U\text{ component of }Y\setminus K\\\omega(U)>0}}
                    b(U)^{d/(d-1)}\ \ge\ c R^d .                \tag{NE5}
\]
Indeed let \(p_*\) be the label of a state at \(y\). All labels within \(\lfloor R/J\rfloor\) of \(p_*\) occur somewhere in \(K\), by path lifting from that state, since each signed edge has strictly positive specified margin and all jumps have size at most \(J\) (increase \(J\) to one if needed). For every such label the mass on \(K\) is strictly positive. As the complementary components have total \(\omega\)-mass one, each of these labels differs from \(\omega\) at at least one of the positive components. Summing (NE2) proves (NE5). Neither a uniform bound on absolute flow mass nor the spectral gap was used.

In particular the total size of the boundary towards positive ends is always at least \(c'R^{d-1}\). If the end probability has finite support of cardinality at most \(l\), some complementary component has boundary at least \(c' l^{-(d-1)/d}R^{d-1}\). This applies automatically to carriers with at most \(l\) ends. If the placement is coarsely onto, the initial location can be chosen within uniformly bounded distance of an arbitrary center, so these are uniform metric-ball bounds after changing constants.

The total-boundary exponent \(d-1\) cannot generally be increased for bounded-degree carriers over the whole class. The thin graphs in [GE](../dimensions_20261227/growth_max_envelopes.md) admit comparison with ball counts \(O(R^d\log^2(2+R))\). In a fixed ball annulus \([R,2R]\) some sphere has at most \(C R^{d-1}\log^2(2+R)\) vertices by averaging. Its boundary count is at most a bounded multiple. Thus no positive increase in the exponent can work uniformly. The separate maximum-boundary estimate in (NE4), for unrestricted many-ended carriers with signed transports, is weaker and no sharp exponent for it is asserted.
