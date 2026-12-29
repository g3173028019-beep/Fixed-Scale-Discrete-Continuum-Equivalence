# RG. Equal-dimensional rigidity without an asymptotic dimension bound

## 1. Statements

Use graph distance on vertices. A regular map has a uniform bound on edge jumps and a uniform bound on cardinalities of point fibers. A regular map on a ball has these bounds on the induced graph, with target distances in the whole target. The bounds are to be uniform over the sequence of balls.

Let \(X\) be an infinite connected locally finite simplicial complex. The assumptions below use a fixed integer \(m\ge1\).

* \(X\) is pure of dimension \(m\), with bounded vertex degree. Each codimension-one simplex belongs to exactly two top simplices. In the star of each vertex the top simplices containing it are connected by codimension-one adjacency. In particular the entire dual graph \(X^*\) is connected. This is the normal pseudomanifold condition needed below.
* \(X\) is uniformly acyclic over \(\mathbb F_2\). For each \(r\), every finite cycle of degree \(0,\ldots,m-1\) in an induced \(r\)-ball bounds a chain in the concentric \(\rho(r)\)-ball. In degree zero take reduced cycles. Finite top cycles vanish by connectedness of the dual graph and infinitude.

Call these the complex hypotheses in dimension \(m\). They are preserved by pointed limits, using the same control functions and bounds. Indeed each star and each finite filling at fixed radius is decided inside a fixed larger ball. Pointed limits here are obtained by stabilizing marked simplicial balls up to isomorphism, without any rescaling. Uniform bounded degree permits diagonal subsequences. The dual graph is uniformly quasi-isometric to the one-skeleton by choosing a vertex in each top simplex. Every incident star has boundedly many top simplices. Any vertex path lifts in the dual graph using these stars with at most bounded cost per edge and at the endpoints.

**Theorem RG.** Suppose \(X,Y\) satisfy the complex hypotheses, with dimensions \(m,n\) respectively.

1. If \(m>n\), there are no regular maps of arbitrarily large balls of \(X\) into \(Y\) with common constants.
2. If \(m=n\), a regular map \(f:X\to Y\) has a sequence of recenterings converging on every finite ball to a quasi-isometry between pointed limits of \(X,Y\). The same conclusion holds for a family of regular maps on arbitrarily large balls, choosing centers at distances tending to infinity from the outer boundaries. Thus there are arbitrarily large source patches on which the original maps satisfy common two-sided quasi-isometric inequalities and their images coarsely cover target balls of comparable radii.
3. In the equal-dimension case every quasi-isometric embedding \(X\to Y\) is coarsely onto. If both graphs are quasi-transitive, existence of a regular map, even just a common family on arbitrarily large balls, is equivalent to quasi-isometry.

For quasi-transitivity it suffices that the underlying complexes have cocompact automorphism groups. If only the one-skeleta are quasi-transitive, use graph isomorphisms to recognize the pointed limits in the last step. The inequalities concern those graphs. There is no conclusion that every original regular map is a quasi-isometry.

**Corollary RG1.** For fundamental groups of two closed connected aspherical smooth manifolds of equal dimension, a regular map exists exactly when the groups are quasi-isometric, without any bound on asymptotic dimension. Regular maps from larger to smaller manifold dimension are impossible. This includes nonorientable manifolds.

Indeed lift finite triangulations to the contractible universal covers. The local star assumptions hold, and cocompactness and ordinary acyclicity give uniform fillings by taking a finite list of ball centers modulo deck transformations. At a fixed radius each ball has finitely many \(\mathbb F_2\) cycles. The deck groups and lifted one-skeleta are quasi-isometric by the geometric action. Quasi-isometries of bounded-degree graphs are regular and regular maps compose. For maps of balls, transfer to balls of a smaller radius by the same inequalities. The point case follows separately by counting.

This extends [PM](../dcet2/placement_manifolds.md), replacing its asymptotic dimension and manifold assumptions by controlled chain fillings and local top-dimensional adjacency. [Xin Li, Corollary 4.49](https://arxiv.org/pdf/1604.07375#page=27) treats coarse embeddings in the closed aspherical setting. The regular maps here can fold over arbitrarily large distances. The proof uses the finite balance idea in [PD](../dcet2/placement_degree.md). The new point is preserving a fundamental cycle separately over preimage components at every scale, including when the ordinary degree of the map vanishes.

## 2. Chains tagged by local components

First take a global regular map \(f:X\to Y\) with jump bound \(J\) and fiber bound \(M\). Take chains over \(\mathbb F_2\). Construct an augmented chain map \(P:C_*(X)\to C_*(Y)\) agreeing with \(f\) on vertices. Fill each simplex boundary inductively in \(Y\). Images of the vertices of an input simplex are within \(J\) of each other, so the filling bounds give a common integer \(R_0\) such that all vertices of each image chain \(P\alpha\) lie within \(R_0\) of \(f(x)\) for **each** vertex \(x\) of \(\alpha\). In target top degree a finite cycle is zero, so the higher-dimensional extensions are zero if needed.

For any integer \(R\ge R_0\) and target simplex \(\sigma\), define
\[
 A_R(\sigma)=\{x\in X^{(0)}:\ d_Y(f(x),v)\le R
                                      \text{ for every vertex }v\in\sigma\}.
\]
Write \(C\) for a connected component of the induced subgraph on \(A_R(\sigma)\). Its cardinality and diameter are at most
\[
                       B_R=M\sup_y |B_Y(y,R)|.
\]
Use the formal basis \((\sigma,C)\), omitting empty sets. Each face \(\tau\) of \(\sigma\) has a unique component containing \(C\) in \(A_R(\tau)\). Use this as the face tag. Inclusions are transitive, so the usual simplicial boundary squares to zero. Write \(C_*^R\) for this chain complex, with augmentation one at each tagged vertex. It is locally finite since the tags over each simplex are finite and the target is locally finite. Increasing \(R\) sends each tagged simplex to its containing component at the larger scale and defines a chain map \(i_{R,R'}\).

Lift \(P\) to \(P_R:C_*(X)\to C_*^R\) by attaching to each \(\sigma\) in \(P\alpha\) the component containing every vertex of \(\alpha\). Such a component exists by the bound for \(P\) and the edges of \(\alpha\). The lift is a chain map. For any face term in \(\partial P\alpha\) all contributions use the component containing the vertices of \(\alpha\). In \(P\partial\alpha\) the corresponding components contain the vertices of an input face and therefore coincide with that same component. Thus all cancellations persist. Also \(i_{R,R'}P_R=P_{R'}\).

There is an augmented reverse chain map \(Q_R:C_*^R\to C_*(X)\). Choose one vertex in each tag of degree zero. On a tagged simplex of higher degree fill the already defined boundary. All containing face tags have diameter \(\le B_R\) and contain its own tag, so induction gives a uniform bound on the distance of the image from any vertex of its tag, depending on \(R\) and the dimensions. Use top-cycle vanishing in \(X\) for extensions above dimension \(m\).

These maps extend to locally finite chains. Only boundedly many vertices of \(X\) map within a fixed radius of a target vertex. Conversely, a tagged simplex whose reverse image meets a fixed ball has a tag meeting a bounded enlargement of that ball and projects within \(R\) of the image of a point there. This leaves finitely many possibilities. All control bounds in this paragraph may depend on \(R\).

The composition \(Q_R P_R\) is chain homotopic to the identity by a uniformly controlled chain homotopy at this fixed \(R\). In degree zero fill the difference of the two vertex images. Given a homotopy \(H\) on smaller simplices, fill
\[
              \alpha+Q_RP_R\alpha+H\partial\alpha .
\]
The chain is a cycle by the homotopy identity, and is supported within a fixed radius of the simplex by induction. In degree \(m\) the cycle already vanishes. The homotopy therefore extends to locally finite chains. Let \([X]\) denote the sum of all top simplices. Then
\[
                     Q_R P_R[X]=[X].                           \tag{RG1}
\]
Indeed \(\partial[X]=0\), and degree \(m+1\) chains in \(X\) vanish. In particular \(P_R[X]\ne0\) at **every** \(R\). This rules out \(m>n\) directly.

## 3. A balanced lift over large target balls

Suppose \(m=n\). Write \(c_R=P_R[X]\). Choose a tagged top simplex \((\sigma_0,C)\) with coefficient one in \(c_R\). At the fixed small scale \(R_0\), consider every top simplex \(\sigma\) in the dual ball about \(\sigma_0\) of radius \(R-R_0-3\). Keep all its small tags with coefficient one in \(c_{R_0}\) that lie in \(C\). At \(\sigma_0\) there are oddly many, because the projection of \(c_{R_0}\) to scale \(R\) is \(c_R\).

For adjacent \(\sigma,\sigma'\) in this ball let \(\tau\) be their common facet. Each tag at \(\tau\) on scale \(R_0\) lies in one component of \(A_R(\sigma_0)\). Indeed all vertices of \(\tau\) are within \(R-R_0\) of every vertex of \(\sigma_0\) by chaining shared faces, and the tag is connected. The boundary relation \(\partial c_{R_0}=0\) pairs the two incident sides by equality modulo two of the number of selected top tags mapping to each fixed facet tag. Restricting to tags in \(C\) respects this equality. Therefore each top simplex in the ball has an odd number of selected tags.

For each selected small tag choose one representative vertex of \(X\). There are at most \(B_{R_0}\) representatives at a top simplex, all mapping within \(R_0\) of every vertex of that simplex. Over adjacent simplices form the tagged union of their representatives and join those at \(X\)-distance at most \(B_{R_0}\), including pairs on the same side. Every resulting component has equal parities on both sides, since the sets contributing through one facet tag lie in a clique of that diameter. The total parity on each side is one. All these bounds are independent of \(R\).

## 4. Extraction and pointed limits

The argument of [PD, Lemma PD2](../dcet2/placement_degree.md) works with parities. Here are the details for arbitrary bounded-degree targets. Minimize the fiber cap over all such data on arbitrarily large balls of \(Y^*\), keeping the projection and adjacency constants fixed. Denote this cap by \(p\), and the adjacency threshold by \(K\). At each single fiber connect representatives at distance at most \(T\ge K\). An odd component has odd cardinality.

For some fixed \(T\), arbitrarily large data balls have exactly one odd component over every vertex. Otherwise for each \(T\), sufficiently large balls have an interior vertex with at least two odd components, arbitrarily far from the boundary by restricting first to a concentric subball. Given any desired radius \(l\), choose \(T\) with
\[
               T/12>2(K+1)p\sup_y |B_{Y^*}(y,l)|.
\]
At such a bad vertex choose two distinct odd components. Their distance is greater than \(T\). Around each choose a cut radius between \(T/4\) and \(T/3\), avoiding by more than \(K\) the distances of all representatives in the radius-\(l\) ball. The inequality permits these choices. Keeping only representatives inside a cut preserves all edge balances and propagates odd total parity from the center. The two retained subsystems have disjoint fibers and each is nonempty throughout the \(l\)-ball. One subsystem alone therefore reduces the cap, contradicting minimality. This proves the assertion.

Choose one representative from each unique odd component. Over an adjacent pair, enlarge the joining threshold to \(T\). Each joined component is a union of whole single-fiber components. Balance forces the two chosen representatives into the same joined component. Their distance is at most \((2p-1)T\). The original Lipschitz bound on \(f\) and the fixed projection error also give a uniform lower quasi-isometry inequality by the dual graph comparison. Thus there are sections over arbitrarily large dual balls, with bounded projection error and uniform edge jumps. Taking inner thirds makes the upper bound valid for every pair using paths inside the original ball.

If \(f\) itself is a quasi-isometric embedding, its ordinary top-chain coefficient at each target top simplex is constant over \(Y^*\), since \(\partial P[X]=0\). The small-scale tags at one simplex all lie at bounded mutual distances by the lower inequality for \(f\). Join them by source geodesics of uniformly bounded length. At sufficiently large \(R\), the images of those geodesics stay in \(A_R(\sigma)\) for every simplex, in the sense that their vertices belong to this preimage. Hence the active tags merge over each simplex. By (RG1) the ordinary coefficient is nonzero somewhere and thus everywhere. Every target simplex is within \(R_0\) of an image vertex, proving coarse surjectivity.

For an arbitrary regular \(f\), take the centers of the section balls and their chosen lifts as new base points. Stabilize finite balls of both complexes along a subsequence, together with \(f\) and the sections there. This is possible since the projection error and the jump bounds control images of each fixed ball. The limit has a quasi-isometric embedding of the limiting target dual graph into the limiting source, with bounded projection error. Passing from the dual graph to the one-skeleton gives a quasi-isometric embedding of the target limit itself. The preceding surjectivity argument applied to this embedding makes it coarsely onto, hence the limiting \(f\) is a quasi-isometry.

Finally for a family of maps on arbitrarily large balls, first take a pointed limit at the given source centers and their images to obtain a global regular map. Apply the preceding argument there, and realize each required finite configuration back on the original balls by stabilization. The original radii can be chosen to keep all selected centers arbitrarily deep inside their domains. On a source ball of radius \(r\) the inequalities of the limiting quasi-isometry hold after stabilization, and every target point within a sufficiently small fixed positive multiple of \(r\) is within bounded distance of its image. Indeed in the limit use coarse surjectivity and the lower quasi-isometry inequality to keep the chosen preimages inside this ball. This completes RG. \(\square\)


## 5. Exact support graphs cannot have large thin patches

We give a local strengthening of the [flat quotient obstruction Q](../dimensions_20261227/duality_max_quotients.md). Use any one positive time, a nonempty family of trigonometric-polynomial probes and the unit on a flat torus or a closed flat quotient. Assume all stationary positive-integer-gap words agree in the protocol of Q, including the unital identification and bounded observed labels. Write \(d\) for the rank of the subgroup generated by the active frequencies of the lifts, and assume \(d\ge1\). In the point-embedding case this is the continuum dimension. Write \(A\) for the union support graph, or any bounded-degree graph on the sites containing it. A fixed graph power may be used to accommodate a common bounded jump bound.

**Theorem RG2.** Let \(L\ge1\) be finite nondecreasing with
\[
                  \sum_{j\ge0}1/L(2^j)=\infty .
\]
For every constant \(C\) there is a finite radius \(r_*\) such that every \(A\)-ball of radius \(r_*\) contains a center \(x\) and an integer \(r\ge1\) with
\[
        B_A(x,r)\subseteq B_A(o,r_*),\qquad
        |B_A(x,r)|> C(1+r)^d L(1+r).                            \tag{RG2}
\]
Here \(o\) is its center. For fixed data and a common degree bound the radius is independent of the particular comparison. Thus no pointed graph limit of these supports has such a uniform envelope, even if none of its stationary masses survive the limit.

**Proof.** If the assertion fails, take balls of radii tending to infinity with the opposite upper bound on all contained subballs. Use normalized evaluation rows \(h_x\) as in Q on each comparison, so that \(\widehat h_x(0)=1\). The formal orbit \(\mathcal W_k(h_x)\) of length at most \(k\) in the letters \(M_bK\), including the unit letter, lies in the span of rows within radius \(k\) of \(x\) by the Gram identity and reversibility. The lower bound in Lemma Q5 uses only the fixed continuum data. There are constants \(c,C_2,C_3>0\) and a fixed finite group \(G\) of linear lattice automorphisms such that \(k\) frequencies in the support of a row, with pairwise \(G\)-orbits separated by more than \(C_2 k\), would give at least \(ck^{d+1}\) independent words through length \(\lceil C_3 k\rceil\).

Choose \(k\) fixed and sufficiently large that the presumed upper bound at \(\lceil C_3 k\rceil\) is smaller than this number. Such \(k\) exist since along some unbounded dyadic sequence \(L(2^j)/2^j\to0\). Choosing \(k\) just below \(2^j/(C_3+1)\) suffices. At all sites with this fixed interior buffer, a maximal family of separated orbit supports has fewer than \(k\) members. The others are covered by a bounded number of fixed-radius translates under \(G\), so the Fourier supports of those rows have a common finite bound \(T\). No continuity of Fourier coefficients or nonzero lower bound is needed.

At every such site a polynomial in the one heat \(K\) of degree at most \(T\) selects the coefficient of the constant. Thus \(1\) belongs to the local row span within radius \(T\). Starting from \(1\), the common orbit through \(l\) letters has dimension at least \(c'(1+l)^d\) by Q5 with one frequency. Therefore for all \(r\ge2T+2\) and all buffered sites, every radius-\(r\) row span contains the **same** space of dimension at least \(c''r^d\). This assertion only concerns balls inside the larger tested ball.

For completeness, apply the defect argument of [O9](../dcet2/orders_return.md) to these local data. Take a fixed large integer \(D\) and nested maximal separated sets at scales \(s_i=D8^i\), with nearest-parent assignments starting from all sites. Include the tested center \(o\) at each stage. Each level-\(i\) piece lies inside the \(2s_i\)-ball about its representative and contains its \(s_i/4\)-ball by the geometric sum of the lower scales. For a top piece \(Q\) of level \(l\) at \(o\), choose the original tested ball of radius at least \(10s_l+2T+\lceil C_3 k\rceil\). All descendant centers, bounding balls and required buffers are then inside the test. Let \(a_i\) be the number of its pieces of level \(i\), so
\[
              a_l=1,\qquad a_i\ge\frac{|Q|}{C'(s_i)^d L(2s_i+1)} .
\]
The deficit of a set is its cardinality less its row-span dimension. When merging \(h\) level-\(i\) pieces in a parent, their common subspace raises the deficit by at least \((h-1)c_0s_i^d\) above the sum. Consequently
\[
         |Q|\ \ge\ c_0\sum_{i<l}s_i^d(a_i-a_{i+1}).
\]
Since \(|Q|\ge c_0s_l^d\), summation by parts and division by \(|Q|\) bound the partial sums of \(\sum_i1/L(2s_i+1)\) independently of \(l\). This contradicts divergence, by monotonicity and fixed-ratio grouping. This proves RG2. \(\square\)

**Corollary RG3.** If the bounded-degree support \(A\) above is quasi-isometric to any complex satisfying the complex hypotheses in dimension \(d\), there is no uniformly regular family from arbitrarily large balls of \(\mathbb Z^d\) into \(A\). In particular the common-cell construction (PT2) of [PT](../dcet2/placement_transitive.md) fails on every such target, even when the type maps are requested only on arbitrarily large finite boxes with common constants.

Indeed a regular family into \(A\), followed by a quasi-isometry to the complex, would give the pointed quasi-isometry of RG from the standard triangulated lattice. The target limit has \(|B(x,r)|\le C(1+r)^d\) uniformly by coarse volume comparison. Quasi-isometries between the support and complex have quasi-inverses with fixed constants. Stabilizing these maps on the pointed balls gives a pointed support limit with this same polynomial bound, contrary to RG2 with \(L=1\). Equivalently one can transfer the bounds directly on inner balls at each finite stage. In (PT2) fix one starting site and restrict to type coordinates in a cube of growing size. Its bounded jumps and bounded label overlap give precisely the forbidden regular family.

More generally, the same exclusion holds for any source complex of dimension \(d\) under the complex hypotheses with uniform growth \(C(1+r)^dL(1+r)\) for the divergent envelope in RG2. Quasi-isometric changes enlarge the argument of \(L\) by at most a fixed linear factor, preserving divergence. In topological dimension below \(d\), RG alone excludes the regular family. **These statements do not extract a regular family from arbitrary stationary records.** The nonabelian degree-\(d+1\) support problem remains a separate question if the construction allows unbounded branching of the spectral lifts.
