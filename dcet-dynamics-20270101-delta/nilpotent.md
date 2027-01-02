# Graded nilmanifolds, homological deformations and the optimal cap

The [Heisenberg result](profile.md) extends to the Engel group. For two independent logarithmic expansion rates \(b,c>0\), the complete list of robust entropy coefficients on the four-dimensional Engel quotient is
\[
 \boxed{\quad
 (H_0,H_1,H_2,H_3,H_4)=
 (4b+3c,\ 4b+3c-\min(b,c),\ \max(3b+c,b+2c),\ \max(b,c),\ 0).
 \quad}                                                     \tag{N1}
\]
No rational alignment of the local test surfaces with the lattice is needed. For the ordinary dilation \(b=c=L\) this becomes \((7,6,4,1,0)L\). In particular
\[
                     Q_T(a)=\max(7L,\ 6L+a,\ 4a)
\]
reaches the topological floor at \(a=2L\), while the Riemannian discounted metric needs \(3L\). Here \(Q_T(a)\) is the least \(a\dim_H\) at Lipschitz cap \(e^a\) and \(H_k\) is the robust entropy of simultaneous zeros in [C1](caps.md). All statements about the minimum use [Theorem C](caps.md). The geometric calculations use only the zero-set description and its local version for local homeomorphisms.

The new step is two-dimensional. In Engel coordinates, simply filling a loop by arbitrary smooth triangles can see the two largest logarithmic rates, with sum \(3b+2c\). Instead we move the whole cycle to selected affine faces with admissible tangent directions. This costs at most \(\max(3b+c,b+2c)\). The same method gives exact results of orders one, two and the penultimate order on longer chains, and estimates at every intermediate order.

## 1. A deformation lemma for the zero-set problem

In a smooth \(d\)-manifold with affine transition charts consider \(2\le k<d\), \(r=d-k\). Work with a compact chart box, and measure the entropy of its subsets for a fixed ambient dynamics. The following local criterion suffices for \(H_k\le h\), if available on boxes covering the space.

* Every finite union of compact affine simplices of dimension at most \(r-1\) in the chart costs at most \(h\) in Bowen entropy.
* On a slightly larger chart, the inclusion of every finite \(r\)-dimensional polyhedron can be approximated uniformly by a piecewise linear map whose image costs at most \(h\). It suffices to require this for small pieces of the polyhedron, leaving the rest unrestricted, as specified below.

Indeed this allows arbitrarily small uniform perturbations of every map of the box into \(\mathbb R^k\) with common zeros of cost at most \(h\). Here is a chain-level proof, including the issue of higher obstructions.

Enlarge the box in its coordinate space and work on a closed triangulated oriented \(d\)-sphere containing it. For example use the double of a much larger cube, with the original box in the interior of its first copy. Extend the given test continuously, then approximate it by a piecewise affine \(F\) with generic vertex values. On every simplex the zero set is empty or a transverse affine slice of codimension \(k\), avoiding all simplices of dimension below \(k\). These assertions follow by excluding finitely many degeneracies in the vertex values. The slices give a closed integral \(r\)-cycle \(Z\) with the orientation induced by the target orientation and ambient orientation. Along internal facets the induced boundary terms cancel. Refine so that the slices are subcomplexes.

Suppose \(Z\) is replaced by a polyhedral cycle \(Z'\) homologous to it in an arbitrarily small neighborhood of \(|Z|\), with \(|Z'|\) of Bowen entropy at most \(h\) **inside the test box**. This is enough. In particular we may work only near that box. To implement the hypothesis, take a finite subpolyhedron of \(|Z|\) containing a collar about its portion in the test box and contained in the larger chart. Approximate the inclusion there. Extend the small displacement on the adjacent simplices by affine interpolation after compatible subdivision, leaving distant simplices fixed. Near the test box the image remains entirely in the controlled part if the movement is sufficiently small. Straight interpolation, or a triangulated prism between the two maps, gives the required chain homology near \(|Z|\).

Choose a common fine subdivision containing these chains, and write \(Z'-Z=\partial B\) there with \(B\) supported where \(|F|\) is arbitrarily small. Piecewise linear pushforwards can be taken as simplicial chains by common subdivision of the finitely many affine pieces, canceling opposite multiplicities. In the barycentric dual cell structure the normalized phase \(F/|F|\) is defined on the dual \((k-1)\)-skeleton. On the oriented boundary of the dual \(k\)-cell to an \(r\)-simplex its degree equals the coefficient of \(Z\) there. This is zero away from the slices. At a slice the cell meets its interior once transversely with local degree the orientation sign, as seen in the original affine simplex. Use the corresponding dual orientation convention.

Modify the phase on the dual \((k-1)\)-cells to the \((r+1)\)-simplices of \(B\), relative to their boundaries, by the indicated integer degrees. To insert a degree, make a small interior subdisc constant by radial compression and insert a map of the disc modulo its boundary to \(S^{k-1}\) of that degree. In the case \(k=2\) this inserts a winding on an interval. Degree additivity changes the degrees on dual \(k\)-cell boundaries by the signed incidence sum, exactly the coefficients of \(\partial B\). Indeed a shared dual facet contributes with its boundary orientation to each incident cell, which is the primal boundary incidence up to the common dimensional sign, absorbed in the chosen degrees. Thus the new phase extends over every dual \(k\)-cell except those of \(|Z'|\), since maps \(S^{k-1}\to S^{k-1}\) of degree zero are nullhomotopic. Use the original phase wherever a change is unnecessary.

Delete \(|Z'|\) and the entire primal \((r-1)\)-skeleton. Their complement retracts onto precisely the retained dual complex of dimension at most \(k\). In each barycentric simplex drop the coordinates of the barycenters belonging to the deleted subcomplex and renormalize. This explicit retraction is why no higher obstruction groups are needed. To keep the prescribed map away from \(|Z|\), use the retraction fully near \(|Z|\), partially in a narrow outer collar and not at all farther away. More explicitly let \(R\) be the retraction and use its straight-line homotopy on each barycentric simplex. On a small inner neighborhood evaluate the extended dual phase at \(R(x)\). Across the collar evaluate the original phase at the partial retraction of \(x\), interpolating from \(R(x)\) to \(x\). With mesh sufficiently small the entire collar homotopy stays off \(|Z|\) and outside the changed dual cells. Both definitions coincide on the inner interface. Choose these neighborhoods inside \(\{|F|<\epsilon\}\) with all changes strictly inside the inner one.

Finally damp the modulus near the deleted set in this region. For example inside the inner neighborhood take \(\min(|F|+\epsilon,\ C\,\mathrm{dist}(x,\text{deleted set}))\), then interpolate to \(|F|\) in the collar, retaining the distance factor until the retraction has become the identity on a smaller outer subcollar. There the unmodified phase is defined even at deleted points, so one can then remove the factor continuously. Declare the product zero wherever the distance factor forces it to zero. This gives a continuous test within \(O(\epsilon)\) of \(F\), with zeros only in the deleted set. On the original box its cost is at most \(h\). This proves the criterion.

All the dual cells with degree \(\pm1\) meet the interior of an original top-dimensional affine piece: more precisely their central \(r\)-simplex has interior there, since its intersection with the original lower skeleton has dimension below \(r\). Only this local transverse intersection is used. One may refine the original cube by affine subdivisions throughout.


## 2. The group and the lower bounds

Fix \(m\ge2\), \(d=m+1\). Use \(V=\mathbb R^m\) with basis \(Y_0,\ldots,Y_{m-1}\) and \(NY_i=Y_{i+1}\) up to the last vector, which goes to zero. On \(G=\mathbb R\ltimes V\) put
\[
                (x,v)(t,w)=(x+t,\ v+e^{xN}w).
\]
The left invariant frame consists of \(X=\partial_x\) and \(Y_i(x)=e^{xN}Y_i\). Its nonzero brackets on this basis are \([X,Y_i]=Y_{i+1}\). On the left quotient by any cocompact lattice preserved by the following automorphism consider the map
\[
        (x,\textstyle\sum v_iY_i)\longmapsto
        (e^b x,\textstyle\sum e^{w_i}v_iY_i),\qquad
          w_i=c+ib,\qquad b,c>0.
\]
The relation for \(w_i\) proves multiplicativity. For example take \(e^b,e^c\) integers at least two and lattice \(x\in m!\,\mathbb Z,\ v\in\mathbb Z^m\). Indeed \(e^{xN}\) and its inverse preserve the integer lattice at those \(x\), and a bounded fundamental domain is obtained by reducing the first coordinate and then the others. The induced map is a local diffeomorphism. Put
\[
                 V_*=\sum_{i=0}^{m-1} w_i,\qquad h=b+V_* .
\]
All calculations use real local coordinates. The lattice determines whether the map descends but plays no part in the values once it does.

**Theorem N.** The following coefficients are exact:
\[
 \begin{aligned}
 H_0&=h,\qquad H_1=h-\min(b,c),\\
 H_2&=\max\{V_*-w_{m-1},\, V_*-2c\},\\
 H_m&=\max(b,c),\qquad H_{m+1}=0.
 \end{aligned}                                                  \tag{N2}
\]
For every \(1\le r\le m-1\), with \(k=d-r\), define
\[
 A_r=b+\sum_{i=m-r+1}^{m-1} w_i,\qquad
 B_r=\sum_{i=m-r-1}^{m-2}w_i .
\]
Then
\[
 \max\left(A_r,\ \sum_{i=0}^{r-1}w_i\right)
       \le H_k\le \max(A_r,B_r).                               \tag{N3}
\]
Empty sums are zero. For \(r=m-1\) the bounds agree and give (N2). For \(r=1\) the separate formula in (N2) sharpens the general estimate. Higher \(k>d\) give the empty zero set generically.

A length-\(n\) Bowen ball at sufficiently small fixed radius is comparable to a left translate of a coordinate box with widths \(e^{-bn},e^{-w_i n}\), with constants depending on that radius. Indeed the displacement in the group law evolves by the displayed diagonal map when lifted locally at each step, with no wrapping by the one-step argument of [P1](profile.md). Its volume is comparable to \(e^{-hn}\), giving \(H_0=h\) by covering and packing. All lower projections below control variable-length covers.

For a Lie subalgebra \(S\) spanned by \(k\) of the eigenvectors, let \(F\) be the remaining span. In local coordinates \(\exp u\exp z\), \(u\in F,z\in S\), force the \(k\) components of \(z\) to vanish. All small perturbations still project onto the whole \(u\)-box by the opposite-face test. Projection of any sufficiently small length-\(n\) Bowen ball intersected with this chart box has \(F\)-volume \(O(\exp(-n\,\mathrm{wt}(F)))\), where \(\mathrm{wt}\) denotes the sum of the indicated logarithmic rates. This is exactly the local subgroup projection estimate of [P1](profile.md), since the product displacement coordinates also evolve diagonally. Summation gives \(H_k\ge\mathrm{wt}(F)\). Take \(S\) to be the cheapest axis for \(k=1\). For (N3) use respectively the first \(k\) vectors of \(V\), and \(X\) together with \(Y_r,\ldots,Y_{m-1}\). Both are subalgebras. With \(r=1\) these already give \(\max(b,c)\). A full coordinate box forces the nonempty zero of order \(d\). The reverse bound there follows from a generic piecewise affine approximation with finitely many zeros. The use of compact boxes and Tietze extension here gives actual global lower tests.

The order-one upper bound follows from smooth hypersurface packing. In the chart approximate a scalar test by a generic piecewise affine one. The radius-\(\epsilon/2\) Bowen balls about an \(\epsilon\)-separated subset of its zero set lie in an ordinary \(O(e^{-n\min(b,c)})\)-tube about finitely many flat facets. Comparing ordinary volumes with \(e^{-hn}\) gives the upper bound. More generally any fixed finite union of compact \(j\)-simplices costs at most the sum of the largest \(j\) rates. To see this last assertion, intersect the displacement box at each center with the affine simplex plane through that center. For the linear normalization carrying the box to a fixed unit cube, its restriction to the plane has \(j\)-Jacobian at most a constant divided by the product of the \(j\) shortest widths, by the exterior power norm. The normalized section through the center contains a unit \(j\)-ball, giving the required lower volume bound on the original section. Here the displacement chart at \((x,v)\) is affine, with uniformly bounded linear maps and inverses. For disjoint packing in the affine plane extend the compact simplex slightly in that plane so that full small sections about its boundary points are counted as well. This proves the claim. In particular \((r-1)\)-simplices cost at most \(A_r\) since \(w_{m-1}\ge b\) and the largest \(r-1\le m-2\) rates are among the \(w_i\) for \(i\ge1\).

For the penultimate order, approximate every finite graph in a chart by polygonal paths in the directions \(X,Y_0(x)\). Indeed select \(m\) distinct levels \(t\) in any small interval near the current \(x\); the vectors \(e^{tN}Y_0\) span \(V\) by the Vandermonde determinant. Small displacements in \(V\) can be made with arbitrarily small intermediate motion, using these directions at their own heights and \(X\) between them. For uniform control one first fixes a small height tolerance, then subdivides the graph edges sufficiently finely to absorb the condition numbers. Vertices can stay fixed. Each chosen segment has entropy at most \(\max(b,c)\) since its iterated length grows at most at that exponential rate. Section 1 with \(r=1\) gives \(H_m\le\max(b,c)\).


## 3. Deforming arbitrary skeleta through nearby levels

Fix an \(r\) with \(1\le r\le m-1\). A useful family of affine hyperplanes in \(V\) has normals
\[
                       n(t)=Y_{m-1}^*e^{-tN}.
\]
The kernel \(U_t\) of \(n(t)\) is the span of \(Y_0(t),\ldots,Y_{m-2}(t)\). Any \(m\) distinct parameters give independent normals, again by Vandermonde. In particular we can form a full parallelepiped grid using parameters in **any** prescribed open interval.

Here are two types of pieces with controlled entropy.

1. An \(r\)-simplex at a constant height \(x=t\), projecting into an affine translate of \(U_t\), costs at most \(B_r\). Restricted to that plane, the \(r\) fastest permitted directions have precisely that total rate, so use the section packing from §2.
2. A bounded piece of \(\mathbb R\times F\), with \(F\) an affine \((r-1)\)-plane of \(V\), costs at most \(A_r\). The displacement split in our coordinates is the direct product of an \(X\)-interval and the linear \(V\)-displacement at the center height. Intersecting with the plane thus retains the whole \(X\)-width and at least the product of the \(r-1\) shortest vertical widths. Disjoint packing gives the claim. The same argument covers lower-dimensional projected planes by enlargement.

We now approximate every finite \(r\)-polyhedron in a chart by a PL map with image in a finite union of such pieces. No smoothness of the approximating map across adjacent pieces is required.

**Projected skeleton construction.** Fix a small height tolerance \(\eta\), then triangulate the polyhedron so that each simplex has diameter at most a small \(\delta<\eta\). Keep the projected vertices in \(V\) fixed. Regard each projected vertex as the intersection of \(m\) hyperplanes through it with distinct parameters within \(\eta\) of its actual height. Work up the skeleta. For each domain \(j\)-simplex we construct a piecewise affine projection to \(V\) whose image lies in the \(j\)-skeleton of a finite affine hyperplane arrangement. Its parameters are within \(\eta\) of heights occurring on that simplex. Boundary maps previously prescribed are preserved.

For the induction, include all the boundary arrangements and add a sufficiently fine parallelepiped grid with directions supplied by \(m\) parameters near one of the simplex heights. Subdivision by extra planes preserves the old skeleta as subsets of the corresponding new ones. The boundary image therefore lies in the \((j-1)\)-skeleton. Cone the boundary map to a point near that simplex in \(V\) by a PL map on the simplex. Its image is within a controlled small neighborhood since the boundary was already close and \(V\) is affine. Take the finite union of closed grid cells meeting the cone, subdivided by the boundary arrangements. Grid cell diameters can be made \(<\delta\) irrespective of angles. In this finite complex deform the cone relative to its boundary into the \(j\)-skeleton.

For detail, in each highest-dimensional cell of dimension greater than \(j\) choose an interior point missed by the current \(j\)-dimensional image. Radial projection from it to the boundary is continuous there and fixes the boundary. Repeat downward. At each step the images are finite unions of Lipschitz images of \(j\)-simplices since they are compact and avoid the chosen centers. They cannot fill an open subset of any higher-dimensional cell. On reaching the \(j\)-skeleton take a relative PL approximation into that finite polyhedron, leaving the prescribed PL boundary unchanged. One may also keep the maps PL directly: truncate the cell to a thin polyhedral shell containing the current image and use a triangulated prism retraction to its outer boundary, preserving the outer faces. This gives the same downward induction. All motions stay within the original union of the selected grid cells. If the old boundary error was at most \(C\delta\) the new error is at most \((C+3)\delta\), by the diameter of the initial simplex, coning in a convex ball and the mesh of the grid. Only finitely many skeleton dimensions occur. This completes the induction.

Subdivide further so that each projected \(r\)-simplex maps into one arrangement face. Each such face of dimension at most \(r<m\) lies in at least one hyperplane with normal \(n(t)\) and \(t\) within \(\eta+\delta\) of the heights on that simplex. If a projected piece already has rank at most \(r-1\), keep the original height function there. Its whole image is of type 2. For a piece of rank \(r\), place a smaller homothetic simplex in its interior. Map that smaller simplex onto the prescribed projected simplex at the single height \(t\). Across the intervening collar, keep the original height on the outer boundary and the common height \(t\) on the inner boundary. Triangulate the collar by prisms over the facets. At corresponding inner and outer vertices use the same projected value, extending affinely on the prism triangulations. Thus each lateral prism projects into its prescribed facet and is of type 2. The inner simplex is of type 1. The construction is continuous on all shared faces, and further subdivision allows each original projected simplex to be as small as desired before this collar step. The total vertical and height errors tend to zero with \(\delta,\eta\).

This proves the upper bound in (N3) by §1. The finite number, length, angles and condition numbers of all these pieces are fixed before taking Bowen lengths to infinity. In particular the maps do not have to be uniform in the accuracy of the perturbation.


## 4. Exact profiles in dimensions four and five

For the Engel group \(m=3\) there is no unresolved order. Equations (N2) give (N1) and show
\[
 Q_T(a)=
 \begin{cases}
 \max\{4b+3c,\ (3b+3c)+a,\ 4a\}, & c\ge b,\\
 \max\{4b+3c,\ (4b+2c)+a,\ (3b+c)+2a,\ 4a\},& c\le b.
 \end{cases}                                               \tag{N4}
\]
Indeed for \(c\ge b\) the order-two intercept is at most \(2H_1/3\) and the order-three intercept is below \(H_1/3\). For \(c\le b\) the order-three intercept is below \(H_2/2\). The breakpoints for \(c>b\) are \(b,b+c\), and for \(c<b\) they are \(c,b+c,(3b+c)/2\). In both cases the Riemannian discounted cost is the larger spectral expression
\[
          \max(a,b)+\max(a,c)+\max(a,b+c)+\max(a,2b+c).
\]
The strict discrepancy interval is \(\max(b,c)<a<2b+c\). This follows by comparing with (N4) up to \(a=b+c\) and then on \(b+c\le a<2b+c\). The half-sum breakpoint in the second case is intrinsic despite not being a logarithmic eigenvalue.

For \(m=4\), hence in dimension five, every cap is also exact:
\[
 \boxed{\quad Q_T(a)=\max\{h,\ h-\min(b,c)+a,\
                 \max(3c+3b,2c+6b)+2a,\ c+4b+3a,\ 5a\},
              \quad h=7b+4c. \quad}                             \tag{N5}
\]
Indeed at order three the only potentially extra intercept from (N3) is \(B_2=2c+3b\). When \(c\le b\) it is at most \(A_2=c+4b\), and when \(c\ge b\) it equals \(H_1/2\), on the chord between orders one and five. The term of order four never contributes since \(H_4=\max(b,c)\le H_1/4\). Thus knowledge of the exact profile here does not require deciding the precise value of \(H_3\) for \(c>b\). In the equal-rate case the list of coefficients is exactly \((11,10,8,5,1,0)L\).

For arbitrary \(m\), the two finite maxima obtained by substituting (N2) and the two sides of (N3) in Theorem C bound \(Q_T(a)\). Equality follows at every cap where these maxima agree. In particular there is strict improvement over the smooth discounted metric throughout the open interval between the second-largest and largest rates if \(m\ge3\). To check it, the discounted maximum in this interval has the unique active order \(k=m\). All other intercepts are bounded by the sum of the largest \(d-k\) rates via the affine simplex estimate, and \(H_m=\max(b,c)<w_{m-1}\). More generally the precise strict interval in (N4) follows because the two fastest rates cannot be attained simultaneously by an order-two forced intersection.

These are exact state-space metric minima at a fixed discrete map. They do not require taking a small-spacing limit, choosing a rational coordinate grid for the test surfaces, or assuming that the minimizing metric is homogeneous.


## 5. Real spectral ranks and several chains

The two-slot formula has a simple generalization. Let \(G=\mathbb R\ltimes V\) as before, with any nilpotent \(N\) and \(m=\dim V\ge2\). Assume a real grading by positive weights, \(X\) of weight \(b\) and \(V=\bigoplus V_w\), with \(N V_w\subseteq V_{w+b}\). Let a lattice-preserving Lie automorphism preserve each full weight space \(\mathfrak g_w\) and have all its eigenvalues on that space of modulus \(e^w\). We permit rotations, repeated moduli and Jordan blocks, and the weight-\(b\) block can include both \(X\) and vectors in \(V\). The automorphism need not preserve the individual coordinate axes. Write
\[
 u_1\le\cdots\le u_m,\qquad
 V_*=\sum_j u_j,\quad h=b+V_*,
\]
for the vertical weights with real multiplicity, and define
\[
 \tau=\min\{w: V_w\cap\ker N\ne0\},\qquad
 \sigma=\max\{w: V_w\not\subseteq NV\}.
\]
Thus \(\tau\) is the least weight of a chain end, and \(\sigma\) the greatest weight of a chain start. These are rank tests on \(N\) over the reals.

**Theorem NR.** For every such quotient one has
\[
 \boxed{
 \begin{aligned}
 H_0&=h,\qquad H_1=h-\min(b,u_1),\\
 H_2&=\max(V_*-\tau,\ h-u_1-u_2),\\
 H_m&=\max(b,\sigma),\qquad H_{m+1}=0.
 \end{aligned}}                                             \tag{N6}
\]
In particular this decides every intercept on any such four-manifold. No rational invariant subspace is assumed, even for a one-dimensional test direction. A complex pair of a given modulus contributes two real directions to the list. No conclusion about the *existence* of a compatible lattice follows from the rank data alone.

**Metric estimates.** Each weight block of the derivative and of its inverse has powers bounded by a fixed polynomial times \(e^{wn}\) and \(e^{-wn}\), respectively. In local displacement logarithms the Bowen balls are consequently trapped between the same anisotropic boxes as before up to polynomial factors. Indeed use the endpoint inverse bound for containment and the forward estimates at all intermediate times for the reverse bound. The semidirect chart \((x,v)\) and exponential coordinates are related by
\[
        \exp(xX+v)=\left(x,\sum_{j\ge0}
                         \frac{x^jN^jv}{(j+1)!}\right).
\]
This finite polynomial and its polynomial inverse respect weights. Thus on boxes of widths \(e^{-wn}\) times polynomial factors the same upper bounds hold in either chart, and shrinking widths by a sufficiently high reciprocal polynomial gives inscribed boxes in either chart. In particular all section packing arguments are unchanged at the exponential scale.

For lower projections it suffices that the chosen \(S\) be a **graded Lie subalgebra** with a graded vector-space complement \(F\). Indeed writing a small displacement as \(\exp v\exp z\), \(v\in F,z\in S\), is a local smooth change of coordinates commuting with the grading dilations. Explicitly solve for each weight in increasing order using the finite Baker–Campbell–Hausdorff formula. All nonlinear terms at weight \(w\) involve strictly lower weights summing to \(w\). Hence \(v\) still ranges in the corresponding projected box up to polynomial factors. The same right-subgroup projection argument gives at most \(C(1+n)^C e^{-n\mathrm{wt}(F)}\) for its projected volume. Taking any slightly smaller exponent absorbs the polynomial also for variable lengths. This verifies the lower test even when \(S\) is not invariant under the sampled automorphism.

Take \(S\) the cheapest axis for \(H_1\), and for \(H_2\) take either \(X\) together with a weight-\(\tau\) vector of \(\ker N\), or the two cheapest vertical axes. For \(H_m\), use \(S=V\), or \(X\) plus a vertical graded hyperplane containing \(NV\) and missing one weight-\(\sigma\) direction. This proves all lower bounds.

**Vertical normal rank.** Choose all graded covectors \(\ell\) of weight at least \(\tau\), and use hyperplane normals
\[
                              \ell e^{-tN}.
\]
On *every* nonempty open interval of \(t\) these span \(V^*\). If \(v\) were in their common kernel then every \(N^jv\) would have only components of weight below \(\tau\), by polynomial coefficient comparison. The last nonzero \(N^jv\) would contradict the definition of \(\tau\), since \(\ker N\) is graded. Conversely for a higher weight threshold a central vector at weight \(\tau\) is invisible. This precisely identifies the greatest threshold permitting a full grid.

Apply §3 for \(r=m-1\) with this family. Each projected facet lifted to its matching height lies in a vertical hyperplane omitting one weight of size at least \(\tau\). It costs at most \(V_*-\tau\) by the section estimate. A lateral prism costs at most \(b+V_*-u_1-u_2\), since its vertical projection has dimension at most \(m-2\). An arbitrary \((m-2)\)-simplex costs no more than the maximum of these two numbers. Indeed if its largest possible total omits \(X\), the total is at most \(V_*-u_1-u_2\). If it includes \(X\), omit at least three vertical weights. Section 1 now gives the upper bound for \(H_2\).

For \(H_m\), take a graded complement of \(NV\) in \(V\). Its vectors translated by \(e^{tN}\) span \(V\) as \(t\) varies in any open interval. The linear span contains their \(N\)-iterates by polynomial interpolation, and these generate all \(V\) by iterating \(V=U+NV\) until the nilpotence order, where \(U\) denotes the chosen complement. Select a finite spanning set of translates of homogeneous basis vectors. Exactly as in the graph approximation of §2, use \(X\)-segments and these translated directions to join nearby points. Their entropy is at most \(\max(b,\sigma)\), with at worst polynomial losses. The other upper bounds are unchanged. This proves (N6).

The obstruction in order two is therefore controlled by two different real ranks. A central direction of low weight allows a cheap two-dimensional integral subgroup containing \(X\), whereas the two lowest vertical directions always commute. Whichever of these two subgroups has smaller weight leaves a larger transverse entropy. The local deformation attains that obstruction without a globally defined quotient by either subgroup.
