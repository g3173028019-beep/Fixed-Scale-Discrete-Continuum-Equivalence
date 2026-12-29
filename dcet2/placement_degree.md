# Rigidity of regular maps at equal Hirsch length

## 1. The result and its implication for placement

A regular map of finitely generated groups here means a Lipschitz map for word metrics with uniformly bounded cardinalities of point fibers. No increasing lower control function is required. For the Hirsch length \(h\) of a finitely generated virtually nilpotent group, take a finite-index nilpotent subgroup and sum the free ranks of its lower central factors. The growth degree instead weights the factors by their lower-central indices.

**Theorem PD.** Let \(\Gamma,\Delta\) be finitely generated virtually nilpotent groups with \(h(\Gamma)=h(\Delta)\). A regular map \(\Gamma\to\Delta\) exists if and only if the groups are quasi-isometric.

The conclusion is existence of a quasi-isometry. A particular regular map need not be a quasi-isometry, as \(k\mapsto |k|\) on \(\mathbb Z\) shows. The theorem implies that no regular map
\[
        \mathbb Z^m\longrightarrow
        \mathbb H_3(\mathbb Z)\times\mathbb Z^{m-3},\qquad m\ge3
\]
exists, despite the increase of growth degree from \(m\) to \(m+1\). For comparison, [Cohen and Pengitore, Theorem 1.2](https://arxiv.org/pdf/1704.06999#page=3) use equal *growth degree* and a Lipschitz injection, concluding isomorphism of the Carnot completions. We use topological degree and an extraction of a section on large balls from signed finite sets.

One application is to [the cell maps (PT2)](placement_transitive.md). For a nonabelian nilpotent geometry the growth bound of the explicit construction there is optimal among such systems of maps. This does not rule out a different stochastic construction on the same support geometry.

## 2. Passing to continuous groups

A quasi-isometry on bounded-degree connected graphs is regular, since inverse images of points have bounded diameter. Regular maps also compose. We may thus pass in either group to a nilpotent finite-index subgroup and then quotient out its finite torsion subgroup, as in [PT, Section 1](placement_transitive.md). These reductions preserve Hirsch length. If the common length is zero the groups are finite, and if it is one they are virtually infinite cyclic. Write \(m\ge2\) for the common length from now on.

Let \(M,N\) be the simply connected nilpotent Lie groups containing the reduced groups \(\Gamma,\Delta\) as cocompact lattices. In both cases the manifold dimension is \(m\), by [Mal'cev's theorem and the rank identity, recalled in Cohen and Pengitore, Section 2.1](https://arxiv.org/pdf/1704.06999#page=4). Give the groups proper left-invariant Riemannian distances. The lattice word metrics are quasi-isometric to these distances by cocompactness. For example, sample a geodesic at unit intervals and replace each sample by a lattice point at bounded distance. Consecutive lattice points differ by one of a fixed finite set, proving the required word length bound. Both manifolds are diffeomorphic to \(\mathbb R^m\) through exponential coordinates.

In each Lie algebra choose a basis ordered by layers of the lower central filtration, with a complement to each successive layer placed before the deeper layers. In these exponential coordinates the group law is triangular,
\[
       (xy)_i=x_i+y_i+P_i(x_{<i},y_{<i}).
       \tag{PD1}
\]
This follows from the finite Baker–Campbell–Hausdorff formula, since a bracket containing an input in a given layer belongs to a strictly deeper layer.

Let \(f:\Gamma\to\Delta\) be regular. We use a smooth proper map \(F:M\to N\) at bounded distance from the lattice assignment. Choose a smooth partition of unity \(w_\gamma(x)\), \(\gamma\in\Gamma\), subordinate to fixed-radius balls about \(\gamma\). One can normalize left translates of a single nonnegative bump positive on a ball covering a compact fundamental domain. Define \(F(x)\) by the equation
\[
             \sum_{\gamma} w_\gamma(x)
                   \log(F(x)^{-1}f(\gamma))=0
             \quad\text{in the Lie algebra of }N.
             \tag{PD2}
\]
The sum is locally finite. By (PD1) the \(i\)-th equation has coefficient \(-1\) on the \(i\)-th unknown and its other unknowns have index below \(i\). This proves unique smooth solvability. Left translating all \(f(\gamma)\)'s left translates the solution. The active \(\gamma\)'s lie in one bounded ball about \(x\), so their images are uniformly close to one another. Left translate one active image to the identity. Now all active image coordinates are bounded, hence so are the coordinates of the solution by (PD1) and (PD2). Undo the translation.

We obtain constants \(A,C\) such that every \(x\in M\) can be assigned a lattice point \(\gamma(x)\) with
\[
          d_M(x,\gamma(x))\le A,\qquad
          d_N(F(x),f(\gamma(x)))\le C .
          \tag{PD3}
\]
Make one such assignment, without a continuity requirement. For every fixed \(s\), the preimage under \(F\) of a set of diameter at most \(s\) is covered by at most \(M_s\) balls of radius \(A\) in \(M\), uniformly over the set. Indeed the possible images in (PD3) lie among a bounded number of lattice points, and \(f\) has bounded fibers. In particular \(F\) is proper. Every connected subset of such a preimage has diameter at most \(2 A M_s\) by chaining intersecting closed balls.

## 3. A nonzero degree component over a large cell

We use the ordinary integer degree of proper maps between connected oriented manifolds of equal dimension. It is the signed count of preimages of a regular value, independent of that value. When \(U\subset N\) is connected and open, each component \(W\) of \(F^{-1}(U)\) is open in \(M\) and closed in \(F^{-1}(U)\), so \(F|_W:W\to U\) is proper. The same applies on passing to a smaller connected open target. These are the degree maps used below.

**Lemma PD1.** For every \(R>0\) there is a bounded open cell \(U\subset N\), homeomorphic to \(\mathbb R^m\) and containing a metric ball of radius \(R\), with a component \(W\subset F^{-1}(U)\) for which the proper map \(F|_W\) has nonzero degree into \(U\).

**Proof.** In the coordinates of \(N\) take a box \([-L,L]^m\) whose interior contains the closed radius-\(R\) ball about the identity. Its left translates by the elements with coordinate vectors in \(2L\mathbb Z^m\) tile \(N\) with disjoint interiors. To see this, solve \(x=ay\) with \(y\in[-L,L)^m\) by choosing \(a_i\in 2L\mathbb Z\) and then \(y_i\) in order using (PD1). There is a unique choice at each stage. This tiling is locally finite because a compact set meets translates with \(a\) in a compact set. All cells have a common finite diameter \(D\). A cell boundary cannot meet another cell's interior by density of the first cell's interior in its closure. No matching of the faces of adjacent cells is needed.

Suppose every component over every cell interior had degree zero. In each interior \(U\) choose a regular value \(p_U\) of \(F\) by Sard's theorem. Properness gives finitely many preimages. In each component \(W\) meeting these preimages, enclose all those in \(W\) in the interior of a smoothly embedded closed \(m\)-ball in \(W\). This elementary fact uses \(m\ge2\). A finite set can be carried into a prescribed small ball by moving its points one at a time along paths in the connected open manifold avoiding the other points, using compactly supported coordinate isotopies along the paths. Apply the inverse diffeomorphism to the small ball.

On the boundary of the embedded ball the map into \(U\setminus\{p_U\}\simeq S^{m-1}\) has degree zero, the signed sum just enclosed. Thus it extends over the ball missing \(p_U\), by the degree classification of sphere maps. Replace the map on that ball by this extension. These changes are locally finite: only finitely many target cells meet the original image of any compact source set, and only finitely many balls were used per cell. Each change stays in the same cell. We can now retract each punctured closed cell radially onto its boundary in the coordinates of the original box, fixing the boundary. The retractions agree on intersections. We obtain a continuous map \(F_0\) into the union of the boundaries with \(d_N(F_0,F)\le D\).

For every compact coordinate box \(K\subset M\), the compact image \(F_0(K)\) lies in a finite union of smooth faces of positive codimension. It has a relatively open cover of multiplicity at most \(m\) by sets of \(N\)-diameter at most four. Here is a construction independent of any regularity of \(F_0\). Triangulate the exponential coordinate space of \(N\) with Euclidean mesh so fine that all simplices meeting \(F_0(K)\) have \(N\)-diameter at most one. This is possible on a compact coordinate neighborhood. In each such top simplex choose an interior point outside the image, which has empty interior. Retract the part of the image in that simplex radially from the point onto the simplex boundary. These maps agree on faces. On the resulting \((m-1)\)-skeleton take the open stars of the vertices and pull them back to the image. Their multiplicity is at most \(m\). Any original image point in the pulled-back star is within two of the corresponding vertex by the two simplex diameter bounds, taking only the finite subcomplex of the meeting simplices and their faces.

Pull this cover back by \(F_0|_K\) and split its members into connected components. They are relatively open by local connectedness of the box, and multiplicity is still at most \(m\). Each component has \(F\)-image of diameter at most \(4+2D\). By (PD3) and the connected-set bound, each component has diameter at most \(D'=2 A M_{4+2D}\), independent of \(K\).

Choose the coordinate box \(K\) in \(M\) to have all pairs of opposite faces at distance greater than \(D'\). Indeed, for \(d_M(x,y)\le D'\), all coordinates of \(z=x^{-1}y\) are bounded by a fixed constant. After the first \(i-1\) side lengths of a box centered at zero are fixed, (PD1) for \(y=xz\) bounds \(|y_i-x_i|\) independently of the remaining side lengths. Choose the \(i\)-th side length larger, successively.

The cover just obtained contradicts the Lebesgue covering lemma for an \(m\)-box. For detail, take a finite subcover. No member meets opposite faces. Assign to each member a vertex of the unit cube lying on every face it meets, after identifying the box with that cube. A subordinate partition of unity averages these vertices to a map of the cube preserving each face. It is surjective by degree, using the straight homotopy to the identity on the boundary. Yet every image point lies in the convex hull of at most \(m\) assigned vertices, a finite union of sets of dimension at most \(m-1\). This contradiction proves the lemma. \(\square\)

## 4. Signed lifts on arbitrarily large lattice balls

The conclusion of Lemma PD1 supplies, for arbitrarily large word balls \(B\subset\Delta\), the following finite data over every \(y\in B\).

* There is a set \(S_y\subset\Gamma\) of at most \(M_0\) points with integer weights \(\omega_y(x)\), with the same nonzero total \(d\) for all \(y\) in the ball. Individual weights may vanish.
* Every \(x\in S_y\) has \(d_\Delta(f(x),y)\le C_0\).
* For adjacent \(y,z\in B\), form the graph on the two tagged sets \(S_y\sqcup S_z\) by joining any points within word distance \(K_0\) in \(\Gamma\), including pairs with the same tag. In every connected component the sum of the \(y\)-weights equals the sum of the \(z\)-weights.

The constants \(M_0,C_0,K_0\) are uniform. The total \(d\) and the individual signed weights can change with the ball.

To construct the sets, take \(B\) so far inside the metric ball of Lemma PD1 that every fixed-radius neighborhood used below lies in \(U\). Arbitrarily large such word balls exist by cocompactness and the Lipschitz bound from the word metric to the Lie group distance. For each \(y\) choose a regular value \(p_y\) at \(N\)-distance less than one from the lattice point \(y\). For every \(x'\in W\) with \(F(x')=p_y\), take the point \(\gamma(x')\) of (PD3) and give it the local degree sign. Aggregate at repeated points, retaining even a point of total weight zero. The common total is \(d=\deg(F|_W)\). The bound and the projection property follow from (PD3).

For neighbors \(y,z\), take a connected open ball \(V\subset U\) of uniformly bounded diameter containing \(p_y,p_z\), for instance centered at \(y\) and large enough to accommodate every generator. In each component of \(F^{-1}(V)\) inside \(W\), the two signed counts coincide by proper degree. Each component has bounded diameter by (PD3), so all its assigned points lie within a common word distance \(K_0\). Thus a component of the tagged graph is a union of whole groups of contributions with equal totals, even when points from different groups have been aggregated. This proves the balance condition.

## 5. Extracting a section from local balance

**Lemma PD2.** The existence of such data on arbitrarily large balls implies a quasi-isometric embedding \(\Delta\to\Gamma\).

**Proof.** With \(f,C_0,K_0\) fixed, take the least integer \(M\le M_0\) which admits such data with \(|S_y|\le M\) on arbitrarily large balls. These data need only satisfy the three listed conditions. For \(T\ge K_0\) join the points of a single \(S_y\) at distances at most \(T\). Call a component essential if its total weight is nonzero. There is always at least one.

We claim that for some fixed \(T\), arbitrarily large balls have data with cap \(M\) and exactly one essential component over every vertex. Otherwise for each \(T\) all sufficiently large such balls contain a vertex with at least two essential components. We may require this vertex \(y_0\) to be arbitrarily far from the outer boundary by applying the assertion to a concentric subball.

Fix an arbitrary desired radius \(l\). Take \(T\) so large that
\[
             T/3 > 2(K_0+1) M |B_\Delta(1,l)|.
\]
Take the bad vertex just described with \(B_\Delta(y_0,l)\) inside the data ball. At \(y_0\), one essential component \(A\) has total \(d'\) with \(d'\ne 0,d\). Indeed two or more nonzero totals all equal to \(d\ne0\) could not sum to \(d\). Every point of \(S_{y_0}\setminus A\) is at distance greater than \(T\) from \(A\). Choose \(t\in[T/3,2T/3]\) so that no point in any \(S_y\) over \(B_\Delta(y_0,l)\) has distance from \(A\) within \(K_0\) of \(t\). The displayed inequality bounds the total length of all forbidden intervals.

Restrict at all these vertices to the points at distance less than \(t\) from \(A\). For every neighboring pair, no edge in its tagged graph crosses this cut. The restricted data therefore still satisfy the component balance, and by connectedness their common total is \(d'\). The complementary total is \(d-d'\ne0\) at every vertex. Thus at least one point has been removed at each vertex. This contradicts the minimality of \(M\), since \(l\) was arbitrary. The claim follows.

On the balls of the claim choose one point \(s(y)\) in the unique essential component at \(y\). For adjacent \(y,z\), increase the threshold of the tagged graph from \(K_0\) to \(T\). Its components still balance, being unions of balanced components. Each is now a union of single-fiber \(T\)-components. The component containing \(s(y)\) must contain \(s(z)\), since otherwise its two totals would be \(d\) and zero. Consequently
\[
 d_\Gamma(s(y),s(z))\le (2M-1)T.
\]
The lower bound on any pair follows from
\[
 d_\Delta(y,z)\le 2C_0+\operatorname{Lip}(f)d_\Gamma(s(y),s(z)).
\]

Translate each ball center and its chosen image to the respective identities. The uniform edge bound gives a finite choice for every fixed vertex's translated image. Diagonal extraction produces a map on all of \(\Delta\) satisfying the two bounds. The resulting map need not be a global section of the original \(f\), since the finite sections were recentered. \(\square\)

## 6. Obtaining a quasi-isometry

Let \(s:\Delta\to\Gamma\) be the resulting quasi-isometric embedding. It is itself regular. Apply Sections 2–3 to \(s\) with the roles reversed. A nonzero-degree proper map onto a connected open cell is surjective, since an omitted point would have degree zero. By (PD3) the fixed \(C_1\)-neighborhood of \(s(\Delta)\) in \(\Gamma\) therefore contains arbitrarily large word balls. The passage to word balls again uses cocompactness and the comparison of lattice distances. Their centers may be taken in \(s(\Delta)\) at the cost of decreasing the radii by at most \(C_1\).

Take balls of radii tending to infinity centered at \(s(y_j)\), and translate the maps to \(s_j(u)=s(y_j)^{-1}s(y_j u)\). They satisfy uniform quasi-isometric embedding bounds and fix the identity. A diagonal subsequence stabilizes on each finite ball of \(\Delta\), giving a quasi-isometric embedding \(s'\). For any fixed \(g\in\Gamma\), each sufficiently late map has an image point within \(C_1\) of \(g\). The lower distance inequality confines all corresponding preimages to one finite ball depending on \(g\), so \(s'\) also comes within \(C_1\) of \(g\). Hence \(s'\) is a quasi-isometry. This proves PD. \(\square\)

The Lie groups here carry a fixed lattice and supply topological degree. Both extractions of maps use only stabilization on finite balls of the original discrete groups.

## 7. Consequences for the torus cell maps

The dimension comparison in the proof also rules out a regular map from higher to lower Hirsch length. Indeed Section 2 works without equality of dimensions. If \(\dim N<\dim M\), every compact subset of \(N\) has a relatively open cover of multiplicity at most \(\dim N+1\) and diameter at most one by taking open stars in a sufficiently fine coordinate triangulation. Pulling back directly by \(F\) and splitting into components gives the forbidden cover of a large box in \(M\), exactly as in Lemma PD1.

**Corollary PD3.** Suppose a connected locally finite vertex-transitive graph \(Y\) of polynomial growth supports the maps (PT2) of [PT](placement_transitive.md) with \(d\) type coordinates. If \(Y\) is not quasi-isometric to a Euclidean lattice, its growth degree \(Q\) is at least \(d+2\). For \(d\ge2\) this bound is sharp among such graphs.

**Proof.** Fix \(y\in Y\). The map \(v\mapsto F_{(|v_1|,\ldots,|v_d|)}(y)\) from \(\mathbb Z^d\) is Lipschitz and has point multiplicities at most \(2^dJ\) by (PT2). Compose with the quasi-isometry from \(Y\) to a torsion-free nilpotent lattice given in PT. Its Hirsch length cannot be less than \(d\), and equality would force it to be quasi-isometric to \(\mathbb Z^d\) by PD. Thus it is at least \(d+1\). A nonabelian torsion-free nilpotent lattice has growth degree at least its Hirsch length plus one by the lower-central formula. The construction of PT2 attains \(d+2\). \(\square\)

This obstruction assumes the common local cell maps, or at least the bounded-fiber Lipschitz map of the type lattice deduced from them. Exact observed words alone have not been shown to give such a map. In particular the nonabelian transitive case at degree five for the first four-torus band remains open outside this construction.
