# Regular maps between graphs modeled on manifolds

## 1. Equal dimensions

A regular map of connected bounded-degree graphs is a map of vertices with bounded jumps along edges and uniformly bounded point multiplicities. Quasi-isometries are regular. The reverse implication on the level of **existence** holds for a much larger class than the nilpotent groups of [PD](placement_degree.md).

**Theorem PM.** Let \(X,Y\) be connected bounded-degree graphs quasi-isometric respectively to connected contractible complete Riemannian manifolds \(M,N\) without boundary. Suppose each manifold admits a cocompact isometry action and
\[
       \dim M=\operatorname{asdim}M
             =\dim N=\operatorname{asdim}N=m .
\]
There exists a regular map \(X\to Y\) if and only if \(X,Y\) are quasi-isometric.

In particular, if \(M,N\) have dimension four and satisfy the indicated large-scale assumptions, the existence of a bounded-jump separated placement of one discrete net in the other implies that the geometries are quasi-isometric. A particular placement can fold and need not itself be a quasi-isometry. This theorem compares the geometries of supports. It makes no assertion of exact equality of the observed tensors of two transition laws.

The generalization of PD replaces the nilpotent group tiling by the nerve of a cover. It also applies to graphs quasi-isometric to connected Lie groups of the same asymptotic dimension, even at exponential growth, as proved in Section 6. The cases \(m=0,1\) are immediate because a connected contractible complete manifold without boundary of these dimensions is a point or a line. Take \(m\ge2\).

For comparison, [Xin Li, Corollary 4.49](https://arxiv.org/pdf/1604.07375#page=27) gives coarse equivalence from a coarse embedding in the case of two fundamental groups of closed aspherical manifolds of the same dimension. A regular map in PM may identify pairs at arbitrarily large distance. Section 4 extracts a quasi-isometric embedding in the reverse direction from such a map, before any surjectivity argument.

## 2. Bounded covers and smooth extensions

Both manifolds are orientable and uniformly contractible. For the latter, for each \(r\) take a compact set meeting every orbit. Every closed radius-\(r\) ball moves by an isometry inside its compact \(r\)-neighborhood. Restrict a contraction of the whole manifold to this compact neighborhood. Its track is bounded, giving a uniform \(R(r)\) such that each \(r\)-ball contracts in the concentric \(R(r)\)-ball.

**Lemma PM1.** A connected oriented complete uniformly contractible Riemannian \(m\)-manifold without boundary has no uniformly bounded open cover of multiplicity at most \(m\).

**Proof.** Suppose it has such a cover. We may take it locally finite, by a locally finite open refinement, assigning each refined set to a containing original set and merging those with the same assignment. The nerve \(K\) is then a locally finite simplicial complex of dimension at most \(m-1\), because the members have compact closures. A subordinate partition of unity gives a proper map \(p:M\to |K|\). Indeed a compact subset of the locally finite realization lies in a finite subcomplex, so its preimage is closed and contained in a finite union of bounded sets.

Send each vertex of \(K\) to a point of its corresponding cover member. On every simplex these chosen points are at uniformly bounded distances by the common intersection property. Extend over simplices in increasing dimension by uniform contractibility, obtaining a continuous \(h:|K|\to M\) with a uniform diameter bound on images of simplices. At each induction step the boundary image lies in a fixed-radius ball about any one vertex image, since the faces have bounded images and common vertices connect them. The extensions agree by construction. The map \(h\) is proper because a simplex meeting a compact target test set in its image has vertex representatives within a fixed bounded enlargement, and local finiteness leaves only finitely many possibilities.

The composition \(hp\) is uniformly close to the identity and properly homotopic to it. For detail, use a locally finite triangulation of the smooth manifold refined to have mesh at most one. On the prisms over the simplices, extend the homotopy from both ends in order of increasing dimension, first joining corresponding vertex images. The same uniform contractibility argument bounds the entire homotopy on each prism within a fixed distance of its base. This makes the homotopy proper. Now \(hp\) induces the identity on \(H_c^m(M;\mathbb Z)\cong\mathbb Z\) by orientation and Poincaré duality, yet it factors through \(H_c^m(|K|;\mathbb Z)=0\) by dimension and local finiteness. This contradiction proves the lemma. \(\square\)

Choose quasi-isometries \(i_X:X\to M,\ i_Y:Y\to N\) and a coarse inverse \(q_X:M\to X\). For a regular map \(f:X\to Y\), the assignment \(i_Y f q_X\) moves bounded sets to uniformly bounded sets at each fixed scale. It has a smooth approximation \(F:M\to N\) at bounded distance. Indeed, use its values on the vertices of a triangulation of mesh at most one, extend over simplices by the same uniform contractibility induction in \(N\), then apply the Whitney approximation theorem to within pointwise distance one. This gives a constant \(C\) such that
\[
               d_N(F(x),i_Y f q_X(x))\le C .
               \tag{PM1}
\]
Consequently \(F\) is proper, and for every \(s\) the preimage of a set of diameter at most \(s\) lies in at most \(M_s\) balls of some fixed radius \(A\) in \(M\). Indeed the possible \(Y\)-vertices have uniformly bounded diameter by the lower quasi-isometry bound, hence uniformly bounded cardinality. Their preimages under \(f\) have bounded cardinality, and \(x\) is uniformly close to \(i_Xq_X(x)\). Every connected part of this preimage has diameter at most \(2 A M_s\).

## 3. The nerve forces degree on a large target region

**Lemma PM2.** Given \(R>0\), there is a bounded connected open subset \(V\subset N\) containing a metric ball of radius \(R\) and a component \(W\subset F^{-1}(V)\) on which \(F:W\to V\) is proper of nonzero degree.

**Proof.** By \(\operatorname{asdim}N\le m\), cover \(N\) by \(m+1\) families of uniformly bounded sets \(D_i\) with distinct members of each family at distance greater than \(20R\). Use smooth functions \(v_i,w_i\) in \([0,1]\) such that
\[
 \begin{array}{c|cc}
     &\text{identically one on}&\text{zero outside}\\ \hline
 v_i & \overline{D_i} & B(D_i,2R)\\
 w_i & \overline{B(D_i,3R)} & B(D_i,4R).
 \end{array}
\]
This is possible by smooth separation of compact sets from the complement of their neighborhoods. The neighborhoods are locally finite by properness and separation.

Set \(u_i=v_i+\epsilon w_i\), \(0<\epsilon<1/(m+1)\). The normalized coordinates \(p_i=u_i/\sum_j u_j\) give a proper map \(p:N\to|K|\) into the locally finite nerve of \(\{u_i>0\}\), of dimension at most \(m\). Indeed the denominator is at least one and at most one member of each family can be active at a point. If \(p(y)\) is the barycenter of an \(m\)-simplex \(\sigma\), each of its \(m+1\) coordinates uses \(u_i(y)\ge 1/(m+1)>\epsilon\). Thus \(v_i(y)>0\), and \(w_i\) stays one on the radius-\(R\) ball about \(y\). On that ball all \(m+1\) coordinates remain positive. We have proved
\[
       p(y)=\mathrm{barycenter}(\sigma)
            \quad\Longrightarrow\quad
       B_N(y,R)\subset p^{-1}(\mathrm{int}\,\sigma).
       \tag{PM2}
\]

Suppose every component of \((pF)^{-1}(\mathrm{int}\,\sigma)\), for every \(m\)-simplex \(\sigma\), had degree zero into that simplex interior. The restrictions are proper maps of oriented \(m\)-manifolds and are smooth there in the simplex coordinates. Apply the cancellation argument of [Lemma PD1](placement_degree.md) inside each such component. Namely, choose one regular value inside each \(m\)-simplex, enclose its finitely many preimages component by component in embedded closed balls, and use degree zero to fill the boundary maps missing the value. Retract the punctured simplices onto their boundaries. All changes are locally finite. The resulting continuous map
\[
                   g:M\longrightarrow |K^{(m-1)}|
\]
has the key property that every positive coordinate of \(g(x)\) was positive for \(pF(x)\). This holds because only points mapping into a top simplex interior are changed, and they stay in its closure.

Pull back open vertex stars of the skeleton under \(g\), and split each inverse image into its connected components. The result is an open cover of multiplicity at most \(m\). Each member lies in \(F^{-1}(\{u_i>0\})\) for some \(i\). Since these target sets have uniformly bounded diameter, the final bound of Section 2 gives a uniform diameter bound on the connected components. This contradicts PM1.

Thus for some \(\sigma\) and some component \(W\), \(pF:W\to\mathrm{int}\,\sigma\) has nonzero degree. Let \(V\) be the component of \(p^{-1}(\mathrm{int}\,\sigma)\) containing \(F(W)\). It is bounded by the support of any one coordinate of \(\sigma\), and \(W\) is a component of \(F^{-1}(V)\). Both restrictions \(F:W\to V\) and \(p:V\to\mathrm{int}\,\sigma\) are proper, since components are closed in the respective open preimages. Degree multiplicativity gives a nonzero degree for each. In particular \(p(V)\) contains the barycenter, and by (PM2) and connectedness the corresponding ball belongs to \(V\). This proves PM2. \(\square\)

## 4. A reverse quasi-isometric embedding

Use [PD, Sections 4–5](placement_degree.md) with Lemma PM2. The proof of the signed lift conditions is unchanged after replacing each lattice point by its image under \(i_X\) or \(i_Y\), and assigning a preimage \(x\) the label \(q_X(x)\). Indeed there are graph balls in \(Y\) of arbitrarily large radius whose images under \(i_Y\) stay inside \(V\) with any prescribed fixed buffer, by coarse density and the upper quasi-isometry inequality. Choose regular values within one of the images of the vertices. For each adjacent pair a fixed-radius ball inside \(V\) contains both values. The bounded-diameter conclusion of Section 2 places all labels from a single connected preimage component of this smaller ball within a fixed graph distance of one another. Proper degree gives the same balance of the signed weights.

The minimal-cardinality argument of Lemma PD2 uses only bounded degree. Replace the size of the group ball there by \(\sup_y|B_Y(y,l)|\). The conclusion is maps \(s_j:B_Y(y_j,j)\to X\) with uniform upper and lower quasi-isometry inequalities on these balls, after first taking the inner third of each ball so that the edge bound controls distances by ambient shortest paths.

To recenter, each graph has quasi-isometries with common constants taking any vertex within bounded distance of any other. In fact compose its quasi-isometry to the manifold, an isometry there moving one image near the other by cocompactness, and a coarse inverse. Precompose \(s_j\) by such a quasi-isometry moving a fixed origin close to \(y_j\), and postcompose by one moving \(s_j(y_j)\) near a fixed origin in \(X\). The resulting maps are defined on balls of radii tending to infinity about a fixed center, with uniform inequalities and bounded images of the origin. A subsequence stabilizing on finite balls yields a quasi-isometric embedding \(s:Y\to X\). The recentered map need not be a section of the original \(f\).

## 5. Coarse density

Apply Sections 2–3 in reverse to \(s\), which itself is regular. Its smooth approximation \(S:N\to M\) satisfies both quasi-isometric embedding inequalities because (PM1) is a bounded perturbation of such a map. In particular every point fiber has diameter at most a fixed \(D_0\). Two preimages of one point are joined by a geodesic of length at most \(D_0\), whose entire image stays within a fixed distance \(D_1\) of that point by the upper inequality.

Choose the region and component of Lemma PM2 for \(S\) with \(R>D_1+2\). A regular value within one of the ball center has a preimage on the component of nonzero degree. Every other preimage belongs to that same component by the preceding geodesic argument. The global degree of \(S\) is therefore nonzero, so \(S\) is onto \(M\). It follows from (PM1) for \(S\) that \(s(Y)\) is coarsely dense in \(X\), as required. This argument is the [surjectivity observation in the degree review](review_degree.md). The reverse implication of PM follows from the regularity of quasi-isometries. \(\square\)

## 6. Connected Lie groups

**Corollary PM3.** Let \(X,Y\) be connected bounded-degree graphs quasi-isometric to connected Lie groups with left-invariant Riemannian distances. If they have the same asymptotic dimension, the existence of a regular map from \(X\) to \(Y\) is equivalent to quasi-isometry. In particular this holds for connected graph nets of the Lie groups and for their cocompact lattices.

**Proof.** By [Cornulier and Tessera, Lemma 3.A.1](https://www.normalesup.org/~cornulier/liedehn.pdf#page=30), each connected Lie group is quasi-isometric to a simply connected solvable Lie group. These models are homogeneous complete Riemannian manifolds under a left-invariant metric. We recall why their manifold and asymptotic dimensions agree.

A nontrivial simply connected solvable Lie group \(G\) admits a smooth surjective homomorphism \(p:G\to\mathbb R\) obtained by integrating a nonzero linear functional on the abelianization of its Lie algebra. A one-parameter subgroup \(s(t)\) splits it. The diffeomorphism \((u,t)\mapsto u s(t)\) identifies \(G\) with its kernel \(H\) times \(\mathbb R\) as a manifold. In particular \(H\) is again connected simply connected solvable. Induction gives a diffeomorphism of \(G\) with Euclidean space. Lemma PM1 excludes asymptotic dimension strictly below \(\dim G\), since a bounded cover by fewer than \(\dim G+1\) separated families could be thickened to a bounded open cover of multiplicity at most \(\dim G\).

The homomorphism \(p\) is Lipschitz by left invariance of its differential. For a fixed target radius \(r\), all inverse images of radius-\(r\) intervals are isometric by translation. The one centered at zero is at bounded Hausdorff distance from \(H\) by the splitting. The induced metric on \(H\) and an intrinsic left-invariant Riemannian distance are coarsely equivalent, since both are proper compatible left-invariant metrics and hence bounded sets for either are bounded for the other with uniform bounds after translation. Thus these inverse images have asymptotic dimension \(\dim H\) by induction, uniformly at each radius. [Bell and Dranishnikov, Theorem 1](https://arxiv.org/pdf/math/0407431#page=8) gives \(\operatorname{asdim}G\le1+\dim H=\dim G\). Consequently the two solvable models in this corollary have the same manifold dimension, and PM applies. \(\square\)

For the geometric placement question, a connected graph modeled on a connected Lie group with asymptotic dimension \(m\) therefore has a separated bounded-jump placement in exactly \(m\) coordinates if and only if it is quasi-isometric to \(\mathbb Z^m\), for \(m\ge1\). In fact placement is equivalent to a regular map into that lattice by rounding and finite residue coding. A graph of superpolynomial uniform growth cannot fit in any finite number of coordinates. For nilpotent lattices [PT](placement_transitive.md) gives the complete integer answer.
