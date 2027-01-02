# Finite placement on \(SU(N)\) with torus symmetry

For left-invariant metrics also invariant under right translations by a maximal torus, finite placement is decided by triples and quadruples of coordinate axes. The answer is equivalent to a rooted tree of subgroup Casimirs. It permits nonmonotone tree coefficients, including negative differences between levels. In rank two the dimension is sharp.

## 1. Classification

Use \(G=SU(N)\), \(N\ge2\), with \(\mathfrak g=\mathfrak{su}(N)\) identified with its dual by \(\langle X,Y\rangle=-\tfrac12\operatorname{tr}(XY)\). Let \(A\) be the positive symmetric operator of a left-invariant cometric in this identification. Assume \(A\) commutes with the adjoint action of the diagonal maximal torus. Equivalently it is arbitrary positive symmetric on the traceless diagonal subspace and is a positive scalar \(a_{ij}=a_{ji}\) on each real root plane in positions \(ij,ji\). Indeed the root planes are inequivalent nontrivial real rotation representations and the Cartan subalgebra is the fixed space.

Take a finite complete band of the resulting Laplacian, on \(G\) or on any finite free isometric quotient. Require that its gradient algebra have full differential rank somewhere, for example that the band separate points. Use the common fixed positive mixed gaps of [realization](realization.md), bounded marks, a common finite jump cap and the concentration condition (AC2) in the stationary-word version. The stronger version requires all of (C12).

**Theorem LT.** The following are equivalent.

1. A finite-dimensional concentrated directed realization of all stationary mixed words exists.
2. A finite-dimensional directed realization with the full norm cutoff (C12) exists.
3. Every matrix coefficient of every geodesic on \(G\) is a finite trigonometric sum in affine time.
4. Color each edge \(ij\) of the complete graph by \(a_{ij}\). There is no triangle with three different colors and no four vertices with one color on the three edges of a path and a different single color on all three complementary edges.
5. There is a rooted tree on the \(N\) leaves with real labels \(c_S\) at its internal nodes such that \(a_{ij}\) is the label of the smallest cluster \(S\) containing \(i,j\). There is no numerical ordering condition on these labels.

For such a tree, partition its internal nodes into descending chains by choosing one continuing internal child at each node that has one. Write \(s_1=N,s_2,\ldots,s_t\) for the leaf counts at the heads of the chains. For both minimum dimensions one has
\[
   N^2-1\ \le\ n_{\min}\ \le\
   N^2-1+\sum_{j=2}^t s_j(s_j-1).                                \tag{LT1}
\]
In particular, the minimum equals the manifold dimension for a single chain. On \(SU(3)\), the complete answer is **eight** if two of \(a_{12},a_{13},a_{23}\) coincide and **infinite** otherwise. On \(SU(4)\) the only shape potentially requiring extra coordinates is two disjoint pairs below the root, and the upper bound there is seventeen. The proof does not claim that seventeen is minimal.

The implication \(2\Rightarrow1\) follows from the centered norm contraction. The implication \(1\Rightarrow3\) is [SR](sumrank.md) followed by [the Fourier lifting theorem FL](review-triaxial.md). The covering group can be used in (3) even when the measured functions on the quotient do not separate its points. We prove \(3\Rightarrow4\Rightarrow5\Rightarrow2\) below. The upper construction for (5) applies to every complete finite band, with no rank hypothesis.

## 2. Two obstructions in the real skew-symmetric subalgebra

For any geodesic \(g(t)\), body momentum \(p(t)\) satisfies
\[
             \dot p=[p,Ap],\qquad
             p(t)=\operatorname{Ad}_{g(t)^{-1}}p_{\rm spatial}
\]
with constant spatial momentum, as in [CG](review-triaxial.md). Thus (3) forces every entry of every solution \(p(t)\) to be a finite trigonometric sum, by the adjoint representation. The real skew matrices \(F_{ij}=E_{ij}-E_{ji}\), \(i<j\), are orthonormal. The skew subalgebra on any subset of indices is \(A\)-invariant, with eigenvalues \(a_{ij}\) on these generators. This is why the arbitrary Cartan block cannot remove the obstructions.

For a triangle with three distinct colors we obtain a triaxial Euler equation on \(\mathfrak{so}(3)\). In any orthonormal oriented basis with bracket \(\kappa\) times the cross product and eigenvalues \(a<b<c\), there is a solution with middle coordinate
\[
                  -\tanh(\kappa\sqrt{(b-a)(c-b)}\,t).
\]
See the direct substitution in (CG3). It has a limit at \(+\infty\) but is nonconstant, which contradicts finite Fourier support.

For the four-vertex pattern relabel so that \(12,23,34\) have color \(a\), and \(13,14,24\) have color \(b\ne a\). On this \(\mathfrak{so}(4)\) take the commuting simple ideals with bases
\[
  \frac{F_{12}\pm F_{34}}{\sqrt2},\qquad
  \frac{F_{13}\mp F_{24}}{\sqrt2},\qquad
  \frac{F_{14}\pm F_{23}}{\sqrt2}.
\]
These assertions follow by expanding the brackets of the \(F_{ij}\), or from the two Hodge-star eigenspaces. Choose initial momentum in the plus ideal. The component of \(Ap\) in the minus ideal then commutes with \(p\), so the momentum stays in the plus ideal even though \(A\) can mix the ideals. Its differential equation uses the orthogonal compression of \(A\), with diagonal entries
\[
                       a,\qquad b,\qquad (a+b)/2 .
\]
These are all distinct. The same triaxial trajectory contradicts (3). This compression step is essential: invariance under the full cometric is not required for either individual ideal.

## 3. Reconstruction of the tree

The combinatorial equivalence is the symbolic ultrametric characterization, also stated in [Hellmuth and Wieseke](https://arxiv.org/abs/1501.03931). Here is a direct proof to make precise which four-edge test is used.

If a single-color graph has an induced four-vertex path, the other three edges are monochromatic in a common different color by absence of rainbow triangles. Indeed for the path \(12,23,34\) the triangles \(124,134\) force \(24,14,13\) equal. Thus each color graph is induced-path-free on four vertices.

On any subset of at least two leaves some color has a connected spanning graph. Induct by removing a vertex. If the removed vertex has an edge in the connected color on the remaining set, that color works. Otherwise, along every edge in the connected color the two edges to the removed vertex have the same color by the triangle condition. Connectivity makes the whole star monochromatic.

A connected graph on at least two vertices with no induced four-vertex path has disconnected complement. For an elementary induction, remove a vertex \(v\) leaving a connected graph, by choosing a leaf of a spanning tree. The two-vertex assertion is immediate. In larger size the complement on the remaining vertices has at least two components by induction. If the entire complement were connected, \(v\) would have a nonneighbor in the original graph in every such component. It also has a neighbor somewhere. Thus in one component an edge of the complement joins a neighbor \(x\) of \(v\) to a nonneighbor \(y\). Choose a nonneighbor \(z\) in another component. Then \(v,x,z,y\) induce a path in the original graph, a contradiction.

Choose a connected color at the root. The components of the complement of that color give at least two child clusters, and every edge across clusters has the root color. Recurse on the clusters. This gives (5). Conversely a tree cannot have a rainbow triangle. For each fixed color the edge graph is built by disjoint union or complete join at each node. Neither operation can create an induced four-vertex path from path-free child graphs, since such a path and its complement are both connected. This proves the characterization.

## 4. A sparse auxiliary space for a branching tree

Write \(G_S=SU(S)\) for the subgroup on the coordinate subspace indexed by a cluster \(S\). Its nonnegative right-action Casimir \(C_S\) is the negative sum of squares of the left-invariant fields from an orthonormal basis of \(\mathfrak{su}(S)\). Set \(\delta_S=c_S-c_{\mathrm{parent}(S)}\) with the missing parent label taken to be zero. The Laplacian is
\[
                    L=\sum_S\delta_S C_S+Q(D_{\mathfrak t}),      \tag{LT2}
\]
where \(D_{\mathfrak t}\) are the commuting self-adjoint torus generators and \(Q\) is a real quadratic form. Indeed the coefficient on root plane \(ij\) is the telescoping sum of \(\delta_S\) over clusters containing both indices. The remaining symmetric part is supported in the Cartan subalgebra. Unimodularity gives the indicated differential operator without extra first-order terms. The total cometric is positive; the summands in (LT2) need not be.

For each chain let \(S_j\) denote its head, ordered with ancestors before descendants, \(S_1\) the full set. Use the auxiliary product
\[
   \widetilde G=\prod_{j=1}^t G_{S_j},\qquad
   \pi(g_1,\ldots,g_t)=g_1\cdots g_t .
\]
Normalized product Haar measure pushes to Haar by the first factor. Compose \(\pi\) with the finite isometric quotient map if needed, writing \(\pi_0\) for the resulting map to the actual target \(X\).

On each factor choose the [two-sided unitary branching basis of CB](review-triaxial.md). Order its coordinate axes so all clusters on its chain occur as initial segments. Every \(C_S\) on that chain is diagonal when applied to that factor, since on each \(U(j)\) type the \(SU(j)\) Casimir is scalar. Use the ordinary \(U(s_j)\) chain on an extension with highest weight ending in zero, and restrict the representation to \(SU(s_j)\). All torus generators on both sides are diagonal. The weight in coordinate \(k\) of an ordinary unitary chain is the difference of the sums in rows \(k\) and \(k-1\), by subtraction of the two central characters.

The following lifts of (LT2) are diagonal in the product basis and act exactly on pullbacks.

* For \(S\) in chain \(j\), use the Casimir of \(G_S\) acting on factor \(j\) from the right. Every later factor normalizes \(G_S\). Indeed its head is either contained in \(S\) or disjoint from \(S\): a later head strictly containing \(S\) and below \(S_j\) would interrupt the chain of successive chosen children leading to \(S\). Thus the subsequent product conjugates each basis of \(\mathfrak{su}(S)\) to another orthonormal basis of the same space. Differentiation in factor \(j\) leaves that subsequent product fixed, proving the Casimir identity.
* Right translation of \(\pi\) by a torus element \(z\) lifts to \((g_1 z,z^{-1}g_2 z,\ldots,z^{-1}g_t z)\). Each conjugation is by a diagonal unitary on the relevant block. Its scalar part cancels, so both actions involved are diagonal in torus weights. This proves the lift for \(Q\).

Call the resulting diagonal operator \(\widetilde L_0\). For a smooth function on \(G\) it acts on its pullback by \(\pi\) as \(L\) acts before pullback. The same holds for functions pulled up from \(X\) because the finite quotient is locally isometric. The heat argument cannot use \(\widetilde L_0\) on the whole auxiliary space without further work: it may have very negative energies on unused directions.

### 4.1. Correcting unused energies

Let \(C_{\rm prod}\) be the sum of the full factor Casimirs with the inherited trace inner product. Write \(L\ge\eta C_{S_1}\) as quadratic forms for some \(\eta>0\) by positive definiteness. On each product label of formal energy \(u\) and product Casimir \(v\), assign the energy
\[
                             \widetilde E=\max(u,\eta v/t).        \tag{LT3}
\]
This change preserves every pullback eigenfunction. Decompose its lift on the group into top representation blocks, each preserved by \(L\). There are only finitely many by ellipticity. A block of full Casimir \(c_\lambda\) contributing to energy \(E\) satisfies \(E\ge\eta c_\lambda\). Under group multiplication a coefficient of this representation pulls back into a finite sum of products of coefficients from the **same representation** restricted to the respective subgroups. On the restricted representation each subgroup Casimir is bounded by \(c_\lambda I\) by completing its orthonormal Lie algebra basis to a full one. Consequently every product label occurring has \(v\le t c_\lambda\). The intertwining with \(\widetilde L_0\) implies \(u=E\) on all these labels. This proves the claim without spectral noncoincidence assumptions.

The corrected diagonal family has discrete spectrum and summable heat tails at every positive time, also after multiplication of each label by any fixed power of its normalized eigenfunction sup norm. This follows by (LT3) and (RZ4) for the standard product group. No positivity of this auxiliary heat kernel is asserted.

### 4.2. Removing redundant torus indices

For each \(j>1\) let \(p(j)\) be the chain containing the parent cluster of \(S_j\). All factors strictly between \(p(j)\) and \(j\) are disjoint from \(S_j\). For \(z\) in the diagonal torus of \(G_{S_j}\), the transformation
\[
           g_{p(j)}\mapsto g_{p(j)}z,\qquad g_j\mapsto z^{-1}g_j
\]
therefore fixes \(\pi\). Retain only basis labels invariant for each of these transformations. They span a closed space reducing the corrected diagonal heat, all pulled-back multiplications and their adjoints, since the marks are invariant. It contains all pullbacks.

There are \(s_j-1\) independent linear equations per \(j>1\) equating the appropriate right and left torus weights. A factor of size \(s\) has \(s-1\) top labels and \(s(s-1)/2\) lower labels on each of the two sides. On the left side the row sums of the \(s-1\) lower rows have rank \(s-1\) as coordinates. With the top fixed, consecutive differences give all traceless weight components by an invertible linear transformation: zero successive differences modulo a uniform shift force zero variation since the sum of the differences is fixed. Thus the equations for factor \(j\) solve for these \(s_j-1\) left row sums in terms of its own top row and its parent's right labels. These variables do not occur in any other equations. All coordinates are rational linear combinations of the usual row entries.

The remaining rational label space has dimension
\[
       \sum_j (s_j^2-1)-\sum_{j>1}(s_j-1)
                      =N^2-1+\sum_{j>1}s_j(s_j-1).
\]
On the original row coordinates, taking duals and complex conjugates acts by a rational linear involution. For an ordinary unitary row this is negation and reversal; restoring an extension with zero last top entry adds the same determinant shift to every row on that side. The dual row on the opposite side uses the opposite shift. The constraint space is invariant. Choose a rational eigenbasis of the involution on it and clear the fixed coordinate denominators. These integer coordinates still change by bounded amounts whenever multiplication by a fixed pulled-back band function has a nonzero entry. Indeed each such pullback is a finite sum of product matrix coefficients, so the type-displacement argument of CB bounds the change of every original row. Pair conjugate lines into real modes and fold signs. This gives bounded fibers and bounded edge displacements in exactly the number of available coordinates above.

### 4.3. Why positivity downstairs still holds

Use the [hybrid construction of descent](descent.md) with the auxiliary Hilbert space just obtained. The following details specify the extension beyond positive heat on the larger space. The pullback \(H=L^2(X)\) reduces the corrected diagonal heat by (LT3) and self-adjointness. It reduces the pulled-back marks by invariance and reality. Retain all of \(H_{\le T}\) and the full auxiliary space above \(T\), compressing the marks. The constant and every measured word starting from it remain inside \(H\). The low-low entries and the quadrature kernels are exactly those downstairs, so strict positivity of the low heat truncations on the prescribed compact time range follows from the true heat on \(X\). No auxiliary pointwise lower bound is needed.

Every mixed entry uses a high label adjacent to some original low auxiliary label, because the new low vectors are combinations within their finitely supported energy levels. Thus the least energy of participating low vectors tends to infinity as \(T\to\infty\). Group the grid so that all original low labels fit in the origin cell and adjacent labels move at most one cell. Shift the high cells by the vector of ones. The carrier of fixed interaction radius two in descent now works. With sender factors \(e^{-aE_j/2}\), \(a\) half the smallest measured time, both relative perturbation errors of (C16) tend to zero by the upper summability from (LT3) and its downstairs counterpart. This is the only summability needed on the auxiliary side. The exact transfer, both band actions and complementary norm proof are those of [descent §§2–3](descent.md). Fixing a sufficiently large \(T\) gives an actual positive realization at the prescribed spacing. The concentration and chart lower bound follow as in [AC](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md). This finishes LT.

## 5. Orthogonal groups and an explicit geodesic formula

There is a second classification with the identical color tests. On \(SO(N)\) take any left-invariant cometric diagonal in the skew generators \(F_{ij}\), with positive eigenvalues \(a_{ij}\). Under the same full-rank band and quotient hypotheses, conditions 1–5 of LT are again equivalent. The placement bounds now are
\[
                N(N-1)/2\ \le n_{\min}\le \sum_{j=1}^t s_j(s_j-1)/2.
\]
The argument also works on \(\operatorname{Spin}(N)\) for \(N\ge3\), using the connected lifted coordinate subgroups, including their circle at size two.

Indeed the triangle and four-vertex subsystems of §2 were already in the real skew algebra. For sufficiency the subtree Casimirs telescope with no Cartan correction. Apply the auxiliary product proof with orthogonal rather than unitary chains. The branching rule of [CB](review-triaxial.md) diagonalizes every chosen subgroup Casimir, with the same bounded displacement. Use (LT3) exactly as before and omit the torus pruning of §4.2. The unpruned coordinates give the displayed upper bound. The covering homomorphism to \(SO(N)\) preserves the needed Lie algebra identities, and the spin branching labels allow half-integers. On \(SO(4)\) the minimum is six even in the two-pair case. The cometric then consists of the full Casimir and arbitrary corrections on the commuting \(F_{12},F_{34}\) after relabeling. The spin cover \(SU(2)^2\) uses two commuting axial weights, so [CT and descent](review-triaxial.md) give six coordinates.

For both classifications, finite trigonometric geodesics in the tree case can also be seen without placement. Let \(p_S\) be the orthogonal projection of the initial momentum onto the subgroup Lie algebra. Enumerate all internal nodes with ancestors first. Write \(p_{\mathfrak t}\) for its Cartan projection in the unitary case and \(Q_0\) for the symmetric linear map of \(Q\) from (LT2). Then
\[
 g(t)=g(0)\left(\prod_S^{\rm ancestors\ first}
                    \exp(t\,\delta_S p_S)\right)
                  \exp(t Q_0p_{\mathfrak t})                     \tag{LT4}
\]
with the last factor absent in the orthogonal case. To verify the formula, let \(R_S\) be the product of factors after \(S\), and \(P(t)=g(0)^{-1}g(t)\). Set \(p(t)=\operatorname{Ad}_{P(t)^{-1}}p(0)\). Before the \(S\)-factor, earlier exponentials have left the projection to \(S\) unchanged in this successive conjugation. Each earlier ancestor fixes the projection onto its own subalgebra and hence onto \(S\), and each disjoint node acts trivially there. The \(S\)-factor fixes \(p_S\), while all later factors normalize the subalgebra. Thus the projection of \(p(t)\) onto it is \(\operatorname{Ad}_{R_S^{-1}} p_S\). For the Cartan projection the same reasoning applies because each coordinate-subgroup projection contains its internal diagonal part and the complementary diagonal commutes with that subgroup. Therefore \(g^{-1}\dot g=A p(t)\), with constant spatial momentum as required. Finite-dimensional unitary matrix coefficients of (LT4) are finite products and sums of real-frequency exponentials.

The proof of LT separates two roles of the tree. Its ordering supplies (LT4), while the product-label construction supplies a fixed-jump positive realization even at a branching where a direct restriction of a single representation has large multiplicities.
