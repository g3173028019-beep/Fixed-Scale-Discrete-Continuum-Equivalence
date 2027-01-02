# Products of graded nilmanifolds by local chain fillings

For the single chains of [Theorem N](nilpotent.md) the four-dimensional spectrum and five-dimensional cap formula check out. The new results include a product law, [exact spectra for chains with slow generators](#5-exact-spectra-in-every-dimension-when-the-chain-starts-are-slow), and [bounds on arbitrary positively graded nilmanifolds](#6-an-upper-bound-and-two-exact-orders-on-every-positive-graded-nilmanifold). The product law covers all finite products of Engel and Heisenberg factors, and gives exact caps for products also containing the five-dimensional single chains, even when an individual hidden intercept is undetermined. The upper bound requires some care. In a product, a generic lower-dimensional affine skeleton can already cost more than the proposed weighted bound.

## 1. Results

Write \(d=m+1\) for the dimension of a factor as in (N2), and index entropy coefficients by dimension of a zero set,
\[
                 p_j=H_{d-j},\qquad 0\le j\le d .
\]
For a single chain let \(p_j^-\) and \(p_j^+\) be the lower and upper entries of (N3), using the exact values in (N2) whenever available. In particular \(p_0^\pm=0\), \(p_d^\pm=h\). We will also allow the several-chain setting of (N6) when \(m\le3\), taking its exact entries for both lists. Abelian positive real gradings with rotations or Jordan blocks are allowed in every dimension, using the sum of the largest \(j\) rates. The hypotheses on the lattice and the automorphism in each case are as in the cited results. Products below are direct products of these maps.

**Theorem NP.** For any such finite product, put \(d=\sum_i d_i\). For \(0\le j\le d\),
\[
 \boxed{\quad
 \max_{\sum j_i=j}\sum_i p^-_{i,j_i}
       \ \le\ H_{d-j}\ \le\
 \max_{\sum j_i=j}\sum_i p^+_{i,j_i} .\quad}                     \tag{NP1}
\]
Use \(0\le j_i\le d_i\). In particular the entropy coefficients of products of the factors of dimension at most four, and arbitrary abelian factors, are the exact maximum convolution. If the lower and upper cap envelopes coincide for each factor, then
\[
                       Q_{\prod T_i}(a)=\sum_i Q_{T_i}(a).          \tag{NP2}
\]
This includes the five-dimensional single chains at every positive cap. The result admits arbitrary compatible metrics, with no prescribed product structure.

For instance for \(N\) identical ordinary Engel dilations the \(H_k\) are the maxima of the sums of \(N\) entries of \((7,6,4,1,0)L\) with their indices adding to \(k\), counting the first index as zero. At order three for two copies this gives \(10L\), strictly larger than \(H_0+H_3=8L\). For any factor with exact entries the normalized product coefficients differ from their least concave majorant at \(k/N\) by at most \(h/N\), by the elementary rounding argument of [S9](strata.md).

The lower bound in (NP1) follows directly by taking products of the graded subalgebras for the individual lower tests. Their dimensions add, and the determinant exponents of transverse volume multiply as volume factors, hence add as logarithmic rates. The polynomial losses of (N6) are harmless under variable-length covers. Formula (NP2) follows from (NP1) by taking the maximum over the order in [Theorem C](caps.md). It remains to prove the upper estimate.

## 2. A dimension argument that avoids paying for an unrestricted skeleton

We work in an open affine chart in \(\mathbb R^d\). A rational polyhedral chain is an integral sum of oriented affine simplices with rational vertices, modulo subdivision and orientation, with the usual boundary. All chains in the following local hypothesis are finite. We use the zero chain and at degree zero the augmentation, the sum of coefficients. Words such as rational here refer to local coordinates only.

Suppose a chain map from a sufficiently fine triangulation into a countable collection of polyhedral chains can be made close to the identity through degree \(r\) in the following sense.

* There is a countable list \(\mathcal P_j\) of compact polyhedra for every \(j\le r\). Every sufficiently small rational polyhedral complex of dimension at most \(r\) can be moved **on chains** by assigning each oriented simplex \(\sigma\) of dimension \(j\) a finite rational \(j\)-chain \(c(\sigma)\) supported in a finite union of pieces from \(\mathcal P_j\), with \(\partial c(\sigma)=c(\partial\sigma)\), and preserving augmentation. Require the same for locally finite complexes in an open set, with motion as small as a prescribed positive continuous tolerance, allowing preliminary subdivision. The support of the assigned chain must lie within that tolerance of the simplex. Locally finite here and below means relative to the open set in question.

The precise local filling property in §3 will imply this assertion. Put \(B_j=\bigcup_{l\le j}\bigcup\mathcal P_l\), restricting to the chart. Then for \(0\le j\le r\le d-2\),
\[
                       \dim(\mathbb R^d\setminus B_j)<d-j          \tag{NP3}
\]
within the chart. We prove this by induction, thereby avoiding the expense of deleting an uncontrolled \((j-1)\)-skeleton. For the initial step take \(B_{-1}=\varnothing\).

Let \(G\) be the complement at level \(j\), \(k=d-j\ge2\). By the previous step and heredity for metric spaces, \(\dim G\le k\). We will approximate any continuous \(f:G\to\mathbb R^k\) uniformly by a map missing zero. By the sphere extension characterization this gives \(\dim G<k\). In detail, to extend a sphere-valued map on a closed subset of \(G\), extend first into Euclidean space by Tietze and approximate within \(1/2\) by a map missing zero. Its normalization agrees up to a homotopy on the closed subset. One can obtain exact agreement by blending with the original Euclidean extension on a small neighborhood where its norm exceeds \(3/4\), then normalizing.

Fix \(\epsilon>0\). On some ambient open set \(U\) containing \(G\) approximate \(f\) on \(G\) within \(\epsilon\) by a continuous map, using a partition of unity on the union of open sets on whose traces the oscillation is below \(\epsilon\). Take an arbitrarily fine locally finite rational triangulation of \(U\) and a generic rational PL approximation \(F\) within another \(\epsilon\). Fineness may vary with the point. For example subdivide dyadic cubes inside \(U\) until their enlarged cubes stay in \(U\), have small oscillation and meet the local mesh bound. Maximal such cubes with a slightly larger safety margin in the mesh bound are locally finite. Subdivide common faces at all incident grid cuts and triangulate compatibly by coning. Each simplex has only finitely many incident neighbors. Assign rational target values successively at the vertices avoiding affine degeneracies on every simplex of already chosen vertices. The zero set is a locally finite rational oriented \(j\)-cycle \(Z\) with transverse slices, as in [the original cycle lemma](nilpotent.md).

Apply the chain map to a fine subdivision of this cycle to get \(Z'\) supported in \(B_j\), homologous to \(Z\) in \(\{|F|<\epsilon\}\). To see the homology, construct a chain homotopy on faces in increasing dimension. Cone the difference between the new and original image of a simplex minus the already constructed homotopy on its boundary. It is a cycle, augmented to zero at degree zero. Arrange the simplices and motions so small that all such cones stay in arbitrarily small convex neighborhoods within \(\{|F|<\epsilon\}\), locally finitely in \(U\). This gives a locally finite chain \(B\) with \(\partial B=Z'-Z\).

Refine simultaneously in \(U\) to contain these chains. The dual degree modification of [§1 of the original lemma](nilpotent.md) yields a continuous map \(F'\) on \(U\), uniformly \(O(\epsilon)\)-close to \(F\), with zeros contained in \(|Z'|\cup P\), where \(P\) is the entire primal \((j-1)\)-skeleton. For clarity the localized construction works on this open set. Refine with closed stars sufficiently small that every affected dual cell lies in \(\{|F|<2\epsilon\}\). Insert the degrees of \(B\) on the dual \((k-1)\)-cells and extend across dual \(k\)-cells with canceled obstruction. Discard the dual cells corresponding to \(|Z'|\) and lower primal faces. Barycentric renormalization retracts the complement of \(|Z'|\cup P\) to the retained dual complex. Apply it fully near the changes and taper it to the identity away from them, with all motion in the collar outside \(|Z|\) and the changes. For example use successively the regions bounded by \(|F|=3\epsilon,4\epsilon,5\epsilon\), after refining to keep oscillation on every closed star below \(\epsilon/4\). In the first collar interpolate the retraction back to identity using the original phase, and in the second release the vanishing modulus at deleted points. Inside, multiply the phase by \(\min(|F|+\epsilon,\mathrm{dist}(\cdot,|Z'|\cup P))\), taking the first entry when the deleted set is empty. The formulas are local, and locally finite subdivision gives the same continuity and incidence identities as in the finite construction.

Now \(G\) misses \(|Z'|\), a relatively closed subset of \(U\). The extra skeleton \(P\) has dimension at most \(d-k-1\). Since \(\dim G\le k\), move the inclusion of \(G\) in \(U\setminus |Z'|\) by an arbitrarily small pointwise tolerance to miss \(P\) as well, keeping \(F'\) within \(\epsilon\) of its values on \(G\). Indeed take a countable locally finite open refinement on \(G\) of order at most \(k+1\), subordinate to sufficiently small ambient balls with doubled balls disjoint from \(|Z'|\), inside \(U\), and of \(F'\)-oscillation below \(\epsilon\). Use a partition of unity and choose an image point near each member in general position relative to the countably many affine spans of the faces of \(P\). The convex hulls of any at most \(k+1\) chosen points miss every such span by the dimension inequality. The choices can be simultaneous by Baire, since each finite affine degeneracy is nowhere dense. At any point all contributing images can be kept in a common small ball by first using a star refinement and then refining to the indicated order. This proves the required approximation by composing the moved inclusion with \(F'\). The case \(j=0\) uses the empty extra skeleton. This completes (NP3).

It is important that the movement in the last paragraph only avoids the **locally finite** \(Z'\) for this single test. Keeping positive distance from the full countable union \(B_j\) would in general be impossible.


## 3. Small fillings in the factors

Work in the coordinates \((x,v)\) of [N](nilpotent.md). Use a homogeneous Jordan chain basis in which \(NY_i=Y_{i+1}\) along chains, zero at their ends. Such a basis exists in the several-chain case by the usual Jordan construction with homogeneous representatives, since the kernels and images of powers are graded. In these affine coordinates the translations \(e^{tN}\) are rational matrices for rational \(t\). The actual logarithmic expansion rates need not be rational.

Use the following allowed rational simplices. All points are allowed. For an abelian factor allow all simplices in every degree. For a single nontrivial chain use these choices.

* For edges allow segments parallel to \(X=\partial_x\) or parallel, at rational height \(t\), to \(Y_0(t)\).
* In degrees \(2\le j\le m-1\) allow a simplex either at constant rational height \(t\) with projection inside a rational affine translate of \(U_t=\ker(Y_{m-1}^*e^{-tN})\), or with vertical projection of rank at most \(j-1\). Vertical projection here means \((x,v)\mapsto v\).
* In degrees \(m,m+1\) allow all simplices.

For the several-chain case in dimensions at most four, allow horizontal edges at rational \(t\) in any translated chain-start direction. At degree \(j=m-1=2\) use the same two alternatives but for the first allow vertical hyperplanes with normal \(\ell e^{-tN}\), with \(\ell\) any dual coordinate of weight at least \(\tau\), as in (N6). The directions of every chain-start edge lie in some such hyperplane at their own height. Indeed a nontrivial chain has an end different from every start and its dual coordinate has weight at least \(\tau\). The abelian case was handled separately. The eligible normals span on each open interval by the rank argument in (N6), also with rational \(t\) by continuity.

Each allowed \(j\)-simplex in a chart has **upper capacity entropy** at most \(p_j^+\). This is the fixed-length section packing estimate in [N, §§2,3,5](nilpotent.md), which bounds the number of Bowen balls at every sufficiently large length at each fixed small resolution. For degree \(m\) use the ordinary hypersurface tube estimate. Lower-dimensional pieces in admissible planes satisfy the same bound by enlargement. The upper list is nondecreasing. For the single chain this follows from the increasing sums in (N3), the edge bound and the bound by the largest \(m\) rates. In the low-dimensional several-chain case use the exact list of nonincreasing coefficients in their original order.

Let \(A_j\) be the subgroup generated by the allowed \(j\)-simplices, and use the chain complex
\[
         C_j=\{c\in A_j:\partial c\in A_{j-1}\},\qquad C_0=A_0.
\]
A face of an allowed simplex need not itself be allowed. Passing to this complex retains the actual chain boundary, with its cancellations.

**Local filling claim.** In each bounded interior chart region, for every small \(\epsilon>0\) some \(\delta>0\) suffices uniformly in the center \(p\) so that every positive-degree cycle or augmented zero-cycle in \(C_*\) supported in the \(\delta\)-ball about \(p\) bounds in the \(\epsilon\)-ball about \(p\). Chains of degree above the factor dimension are zero.

For zero-cycles use the polygonal construction of (N6). Select nearby rational heights and translated start axes spanning the vertical space. Rational endpoints have rational coefficients in a rational basis of these vectors. Use the \(X\)-direction to connect the heights. For fixed allowed height error, small enough input displacement makes all intermediate displacements small. This is uniform on a compact height interval by choosing finitely many local sets of heights. Arbitrary finite augmented zero-cycles can be filled by sums of paths to a common rational point. To fill in unrestricted degrees use the ordinary affine cone. A compactly supported cycle of top degree vanishes in an affine open ball, also by coning and the polyhedral boundary identity.

It remains to fill a \((j-1)\)-cycle \(Z\) in the restricted degrees \(2\le j\le m-1\). Unlike approximation of a single skeleton, this requires the **exact given boundary**. Refine a representation so its noncanceled pieces are in the small ball. Each is either horizontal inside an eligible affine hyperplane at its rational height, or of vertical projection rank at most \(j-2\). This includes the edge case. Put all the finitely many designated affine hyperplanes into one rational arrangement in \(V\). Add a fine rational parallelepiped grid formed from eligible normals at rational heights near the center height. Work in a finite block of grid cells containing the whole construction with a margin. All heights in this arrangement are close to the center height and the mesh can be arbitrarily small irrespective of the conditioning.

We need two elementary operations on this grid.

1. A finite rational polyhedron \(P\) in \(V\), with finitely many specified rational subpolyhedra, admits a rational PL deformation starting at its inclusion, preserving each closed grid face setwise in the sense that points of that face remain in it, and sending each specified subpolyhedron of dimension \(l\) into the \(l\)-skeleton at the end. To see this, triangulate the domain respecting all subpolyhedra and grid faces. Send each vertex to a vertex of its smallest containing closed grid face. Proceed by induction on simplices. Within each smallest containing face cone the previously defined boundary to a rational point of the face and push the resulting map into the grid skeleton of the simplex dimension relative to its boundary. Use a prism triangulation for the homotopy, preserving the same containing faces. In particular movement is bounded by the grid mesh.
2. The relative push just used can always be made rational PL. In a cell of dimension greater than the domain dimension choose a rational interior point missed by the finite PL image. A sufficiently small rational homothetic inner copy about this point misses the image. The polyhedral shell between these two copies retracts to the outer boundary by a rational triangulation of its face prisms, sending paired vertices to the same outer vertex. The maps agree on the common faces by a common ordered triangulation. This fixes the boundary. Work down from the highest cell dimension. The union of the original closed cells meeting the image contains the whole motion. The same operation works on an already prescribed map from a finite complex whose selected boundary subcomplex is mapped into the required skeleton.

Apply operation 1 to the union of the projected pieces of \(Z\), specifying each projection separately. Lift the homotopy by retaining the original \(x\) coordinate. The resulting prism chain from \(Z\) to a cycle \(Z_1\) is in \(A_j\). On each horizontal piece the deformation remains in its designated hyperplane at its height. On each piece of projection rank at most \(j-2\), the projected homotopy factors through its projection times an interval, hence has PL dimension at most \(j-1\). At the end all of \(Z_1\) projects into the \((j-1)\)-skeleton. The intermediate cycle need not be in \(C_{j-1}\).

Cone \(Z_1\) to a nearby rational point of the group chart and push its projection into the \(j\)-skeleton by operation 2, relative to \(Z_1\). Keep the height function. On every resulting \(j\)-simplex with projection rank \(j\), its projection lies, after subdivision, in a grid hyperplane at a designated rational height \(t\). Use the inner homothetic simplex and face prisms of [N, §3](nilpotent.md) to replace it by a simplex at height \(t\) and side pieces of projection rank at most \(j-1\), with exactly the old outer boundary. Lower-rank pieces already qualify. The resulting filling of \(Z_1\) lies in \(A_j\). Combine with the first prism with the appropriate sign. The sum has boundary \(Z\), hence belongs to \(C_j\). Every projection movement is bounded by the grid mesh or a cone diameter and all height changes are confined to the initially permitted small interval. This proves the claim.

## 4. From factor fillings to the product estimate

Use the tensor product over \(\mathbb Z\) of the complexes just constructed. Map it to ambient polyhedral chains by Cartesian products with the product orientation and the usual boundary signs. Regard the support control of a tensor expression as control of the displayed factors in their respective small balls. Cancellations pose no problem because the construction takes place in the tensor complex **before** mapping to ambient chains.

Here are details that give uniform local fillings in that complex. In each factor take the finite list of chains occurring in a small tensor cycle and their boundaries. They generate a finite subcomplex of finitely generated free abelian groups. Indeed finite sets of rational polyhedral chains have a common subdivision, making their span torsion free. On this subcomplex construct a chain contraction to augmentation at a nearby rational point. Write \(P\) for the chain map sending a zero-chain to its augmentation at that point and all positive degrees to zero. Inductively on a basis in each degree choose \(Kc\) filling
\[
                            c-Pc-K\partial c.
\]
It is a cycle by the previously established identity \(\partial K+K\partial=1-P\), and is augmented to zero at degree zero. Apply the local filling claim with a finite nested sequence of allowable radii. Since there are only finitely many degrees, the initial radius can be taken uniformly small, independently of the number of chains or coefficients. Every basis element retains the original support control. The identities on a tensor cycle are valid in these subcomplexes because inclusions of torsion-free abelian groups remain injective after tensoring with a torsion-free abelian group, by flatness over \(\mathbb Z\). Equivalently, all calculations here involve finitely many chains and can be checked on their common subdivisions.

The telescoping sum of the operators
\[
      P_1\otimes\cdots\otimes P_{i-1}\otimes K_i
                           \otimes1\otimes\cdots\otimes1
\]
with the graded signs contracts the tensor complex on the chosen finite subcomplex to the product augmentation. Thus every small tensor cycle, augmented to zero in degree zero, has a filling with factors still in the prescribed larger balls. We have not assumed that the projection of a general product simplex is already an allowed factor chain.

To construct the chain map of §2, send a vertex to its tuple of rational factor points. For a simplex of positive dimension use the just-proved local filling on the tensor image of its boundary. Induct through the finitely many required dimensions, then apply the Cartesian product map. Take the initial mesh small enough for each preceding step in this finite induction. For variable tolerances on an open chart one may first choose the final radii continuously below the requested tolerance and the distance to the exterior. At each earlier degree choose a continuous positive minorant so that fillings for centers in a neighborhood stay within a quarter of the next radius there, using the uniform local claim on relatively compact neighborhoods. Subdivide with a mesh small compared with all these radii and making each vary by less than a factor two on each simplex. Then boundary chains of a simplex lie in the requisite starting balls, and their fillings remain locally finite. Arbitrarily small further subdivisions are permitted before assigning chains. This supplies exactly the support control needed in (NP3).

For \(\mathcal P_j\) take all products of allowed rational simplices of total dimension \(j\) lying in the coordinate chart. Work on rectangular charts and smaller boxes if needed. There are countably many such products. By fixed-length Bowen covers their upper capacity entropy is at most \(\max_{\sum j_i=j}\sum p^+_{i,j_i}\). The same bound covers all lower total dimensions by monotonicity. Their countable union \(B_j\) therefore has **Bowen entropy** at most that number. For \(j\le d-2\) apply (NP3), covering the manifold by countably many compact test boxes. On each box deleting this union leaves dimension below \(d-j\). The static deletion theorem and the reduction for local homeomorphisms give the upper estimate of (NP1). Alternatively use the static perturbation criterion on the boxes and the countable patch argument of [C, §7](caps.md).

For \(j=d-1\) the ordinary hypersurface upper bound on the product is the total entropy less its smallest rate, which is the right side of (NP1). For \(j=d\) use total entropy. At \(d=1\) these two cases already suffice. This finishes the proof.


## 5. Exact spectra in every dimension when the chain starts are slow

This second construction needs **no restriction on the input cycle**. It improves the upper bound in arbitrary dimension, gives a complete formula for ordinary semidirect Carnot dilations, and determines the cap for single chains through dimension six.

In the notation of (N6), let \(u_1\le\cdots\le u_m\) be the vertical weights, \(V_*=\sum_i u_i\), \(b\) the horizontal weight and \(\sigma\) the greatest weight of a chain start. Put
\[
              s_j=\sum_{l=m-j+1}^{m}u_l,\qquad s_0=0.
\]
Real rotations and Jordan blocks within full weight spaces are allowed as in (N6).

**Theorem NS.** For \(1\le j\le m\),
\[
 b+s_{j-1}\ \le\ H_{m+1-j}\ \le\
                    \max(b,\sigma)+s_{j-1}.                      \tag{NP4}
\]
In particular, **if \(\sigma\le b\), every order is exact**, and
\[
 \boxed{\quad
 Q_T(a)=\max\left\{(m+1)a,\ b+\sum_{l=1}^{m}\max(a,u_l)\right\}.
 \quad}                                                         \tag{NP5}
\]
For the single chain \(u_l=c+(l-1)b\), \(\sigma=c\). At \(b=c=L\) in arbitrary dimension the intercept indexed by \(j\ge1\), the dimension left by the tests, is
\[
                  p_j=\left(1+\frac{(j-1)(2m-j+2)}2\right)L
                         \qquad(1\le j\le m+1).
\]
For example in dimension six the coefficients in the original order are \((16,15,13,10,6,1,0)L\).

**Proof.** The lower bound uses the subalgebra of the \(m+1-j\) cheapest vertical directions. For the upper bound choose a basis
\[
                 p_i=e^{t_i N}Y_{\ell_i}\in V,\quad 1\le i\le m,
\]
where \(Y_{\ell_i}\) runs through chain starts, allowing repetitions, and every \(t_i\) lies in a small interval about the height of interest. Such a basis exists in any interval by polynomial interpolation and the generating property proved in (N6). The heights can be rational. Fix a rational vertical center \(v_0\) close to the data. Use coordinates \(\lambda_i\) defined by \(v-v_0=\sum_i\lambda_i p_i\).

Take any sufficiently small rational \((j-1)\)-cycle in the chart, augmented to zero when \(j=1\). Carry the cycle through the following sequence of PL homotopies, taking the prism chain at each step.

1. Change the height of every point to \(t_1\), keeping the vertical projection. Sweep the first coordinate \(\lambda_1\) to zero at this fixed height.
2. Move the resulting chain to height \(t_2\), keeping the projection, then sweep \(\lambda_2\) to zero. Continue through \(t_m\).

Each individual change means simplicial prism interpolation on a common subdivision between the indicated affine endpoint maps. In a height change the vertical rank is at most \(j-1\). At a fixed height \(t_i\) the sweep of a simplex lies in a translate of the span of its projected directions together with \(p_i\). If it has dimension \(j\), its tangent plane therefore contains the chain-start direction \(p_i\) at **its own height**. All lower-rank pieces make zero contribution as \(j\)-chains. The final cycle maps to one point and vanishes, so the sum of these prism chains up to overall sign fills the original cycle exactly. The computation is performed on the initial finite triangulated chain throughout, hence all shared faces cancel even after intermediate rank drops.

The cost of the height changes is at most \(b+s_{j-1}\) by the split section estimate of (N3). For a full-rank sweep, identify the vertical plane at \(t_i\) by \(e^{-t_i N}\) with the reference frame, and use an orthonormal basis beginning with the normalized chain start. Under the diagonal box normalization its \(j\)-Jacobian is bounded by \(C e^{n(\sigma+s_{j-1})}\), times a fixed polynomial if required. Indeed the first vector costs at most \(e^{n\sigma}\) and the remaining exterior power costs at most \(e^{ns_{j-1}}\). This gives upper capacity entropy at most \(\sigma+s_{j-1}\) by the same disjoint-section packing. For \(j=1\) the two types are just line segments.

For any prescribed final small diameter, first fix the short interval of heights and a spanning basis. Each partial coordinate projection then has a finite norm. An initial ball sufficiently small compared with the reciprocal of the largest such norm ensures that all intermediate chains stay inside the prescribed final ball. Uniformity on compact height intervals follows by using finitely many local choices. These are rational PL chains in the chosen local basis, independent of lattice alignment.

Consequently one may use in §§2–4 a second allowed complex with just these two types of \(j\)-simplices at each positive degree through \(m\) and unrestricted simplices in degree \(m+1\). Alternatively for an individual order one can apply the original deformation lemma after the same small filling operation on all faces. Its unrestricted \((j-1)\)-skeleton costs at most \(\max(b,\sigma)+s_{j-1}\), since any \((j-1)\)-plane costs at most the sum of that many largest rates among \(b,u_1,\ldots,u_m\). This proves (NP4). For \(\sigma\le b\), taking the maximum of \(b+s_{j-1}+(m+1-j)a\) over \(j\ge1\), including \(j=m+1\) for entropy, and adding the remaining term \((m+1)a\), gives (NP5).

**Products and nonsplit lattices.** In particular all the slow-start factors of (NP5) may be included in (NP1)–(NP2) with their exact lists, using the second complex. There is a further extension to quotients of direct sums of the indicated graded Lie algebras. Assume the derivative preserves the **total** weight spaces and has spectrum of modulus \(e^w\) on the full weight-\(w\) space, with the requisite lattice preserved. There is no need for the lattice, or the sampled map, to split into factors. The upper proof uses only local Cartesian coordinates. Bowen boxes in those coordinates remain between product weight boxes with polynomial corrections by the block estimates and homogeneous exponential changes of (N6). Thus products of allowed simplices have the same fixed-length upper estimates by the product section argument. For the lower proof the direct sums of the chosen graded subalgebras are still graded subalgebras, and the projected volumes in the local test have the same polynomial corrections. This proves the convolution formulas in that situation too, interpreting the entries as the stated numerical lists without requiring separate quotient maps.

### An additional exact cap in dimension six

For the single chain with \(m=5\) the case \(c\le b\) is covered by (NP5). Suppose \(c\ge b\). Then \(V_*=5c+10b\), \(h=b+V_*\), \(H_1=V_*\). At \(j=2\) the new sweep bound gives \(p_2\le 2c+4b=2V_*/5\). At \(j=3,4\), the old \(B_j\) of (N3) satisfies \(B_j\le jV_*/5\), since \(B_j/j=c+(2m-j-3)b/2\). The other term \(A_j=b+s_{j-1}\) is already a lower bound. At \(j=1\) the exact answer \(c\) is below \(V_*/5\). Thus terms not accounted for by the lower bounds lie on or below the chord from \(p_0=0\) to \(p_5=V_*\). We obtain
\[
 \boxed{\quad Q_T(a)=
    \max\left\{6a,\ V_*+a,\ b+\sum_{i=0}^4\max(a,c+ib)\right\} .
        \quad}                                                    \tag{NP6}
\]
In fact \(A_3=2c+8b\), which exceeds \(3V_*/5\) when \(b\le c<2b\). The corresponding term cannot simply be discarded on the ground that the chain starts are fast. Formula (NP6) computes the optimum without requiring the hidden order-four coefficient when \(c>b\). It uses the two upper constructions separately at different orders. A product proof combining their best bounds degree by degree would additionally require compatible boundary fillings. No such compatibility is assumed here.


## 6. An upper bound and two exact orders on every positive graded nilmanifold

The idea of sweeping one cheap direction at a time has a version that does not require a codimension-one abelian ideal or a polyhedral horizontal distribution. Work in a simply connected graded nilpotent group with positive grading and a compact left quotient. As above let a lattice-preserving Lie automorphism act on each weight space with spectral moduli \(e^w\), permitting Jordan blocks. Write the rates in decreasing order \(\lambda_1\ge\cdots\ge\lambda_d>0\) and \(s'_j=\sum_{i=1}^j\lambda_i\). Let \(g\) be the greatest weight present in the abelianization. Equivalently it is the least threshold for which directions of at most that weight generate the Lie algebra. Indeed lifts of a basis of the abelianization generate by induction down the lower central series, and any generating set projects onto a spanning set.

**Theorem NG.** For \(1\le j<d\),
\[
              H_{d-j}\le\min\{s'_j,\ g+s'_{j-1}\}.                 \tag{NP7}
\]
The order \(d-1\) has exact value \(g\), and \(H_1=s'_{d-1}\). In particular a strict improvement on a generic smooth \(j\)-dimensional zero set is guaranteed whenever \(\lambda_j>g\). At a cap \(a\) strictly between two distinct consecutive rates \(\lambda_j>a>\lambda_{j+1}\) with \(\lambda_j>g\), the optimal cost is strictly below the smooth discounted cost. In that interval the latter has a unique maximizing order \(d-j\), and (NP7) strictly lowers it.

### Covering a surface without a flatness assumption

A uniformly Lipschitz parametrized compact \(l\)-cube in a chart costs at most \(s'_l\) in upper capacity entropy. This includes families with a common Lipschitz constant, uniformly at each length. For \(l=0\) the statement concerns a point. For \(l\ge1\), first cover the domain by \(O(e^{nl\lambda_l})\) cubes so small that the image of each has ordinary diameter \(O(e^{-n\lambda_l})\). Pack Bowen balls about separated points in one such image. By the block estimate of (N6), in left displacement logarithms at each center these disjoint balls have volume at least \(e^{-ns'_d}\) times a reciprocal polynomial, and are contained in weight boxes of widths \(e^{-n\lambda_i}\) times a polynomial. The same logarithmic estimate follows in any such group by iterating the small displacement logarithm and using the linear block powers.

Measured from one fixed image point, their union lies in a box of widths \(O(e^{-n\lambda_l}+{\rm poly}(n)e^{-n\lambda_i})\). Indeed changing the base point by ordinary distance \(O(e^{-n\lambda_l})\) changes every small logarithm by that order, by smoothness of multiplication on compact chart regions. Haar density is bounded above and below in these coordinates. Division by the small-ball volume therefore bounds the number of separated points per ordinary cube by a polynomial times
\[
             \exp\left(n\sum_{\lambda_i>\lambda_l}
                                     (\lambda_i-\lambda_l)\right).
\]
Multiplying the counts gives the claimed rate. This argument also proves the generic bound \(s'_j\) by the ordinary PL approximation of tests in a chart.

Suppose now an image is swept from such an \((l-1)\)-parameter family by a path consisting of finitely many right multiplications by \(\exp(\theta Y)\), varying the time \(\theta\) in each segment, where \(Y\) is homogeneous of weight at most \(g\). Assume each segment is parametrized on \([0,1]\) with bounded speed in its scalar time and its fixed-parameter slices have uniformly Lipschitz parametrizations. Sample this last parameter to precision \(e^{-ng}\) divided by a sufficiently large polynomial and a fixed resolution constant. Points at the same underlying parameters within a sampling step differ by a pure \(Y\)-displacement, hence have small orbit diameter by the forward block bounds. The slice estimate gives total rate at most \(g+s'_{l-1}\).

### Coning through generators

Choose a finite list of homogeneous generators of weights at most \(g\). In any prescribed small neighborhood of the identity one can find short words \(a_i\) in these directions, with all intermediate points arbitrarily close to the identity, and generator vectors \(Y_i\) such that \(\operatorname{Ad}_{a_i}Y_i\) form a basis. To check spanning, any covector killing all these vectors annihilates all iterated adjoint brackets of generators by taking mixed derivatives at zero in words of exponentials with independent arbitrarily small times. These brackets span the algebra. A finite basis then suffices.

The smooth map
\[
        (t_i)_{i=1}^d\longmapsto
                     \prod_{i=1}^d a_i\exp(t_iY_i)a_i^{-1}
\]
is a local diffeomorphism at the origin by this basis property. Hence any two sufficiently close points can be joined within a prescribed small tolerance by a fixed finite pattern of generator segments, with scalar times depending smoothly on both endpoints. Keep the intermediate excursions of the fixed words small first, then shrink the endpoint neighborhood. When the endpoints agree the path may traverse short loops. This causes no difficulty since only its starting and ending values are needed.

Apply this construction inductively to each face of a fine triangulation of a finite \(j\)-polyhedron. Keep vertices fixed. Extend a prescribed boundary map over a simplex by taking paths from a chosen central point to the image of each boundary point, identifying the initial ends of all paths with the domain cone vertex. Continuity at that vertex follows by uniform continuity of the paths on their compact parameter set. Choose tolerances backwards from the top dimension, then a sufficiently fine mesh so the boundary images are within the allowable endpoint neighborhoods at every step. This gives an arbitrarily close continuous approximation of the inclusion. In each dimension \(l\) the image is a finite union of images parametrized by \(l\) cube parameters, obtained by appending one path parameter to those of the previous faces. Each segment is smooth in the endpoints and its own parameter on a compact neighborhood of the chosen data. The resulting fixed-parameter slices have uniformly Lipschitz parametrizations by induction. The sweep bound gives upper capacity entropy at most \(g+s'_{j-1}\) for the top-dimensional image, including the lower faces at no extra cost.

### Passing a continuous deformation through the phase argument

There is no need to triangulate this swept image or to assume that a PL approximation preserves its entropy. Fix just **one** of the open cheap-cover conditions used in the Baire proof of [C, §2](caps.md), at a positive exponent strictly above \(g+s'_{j-1}\), fixed orbit tolerance, minimum length and positive budget. Start from a generic PL test on the chart and its transverse cycle as in [N, §1](nilpotent.md). Approximate the relevant finite subpolyhedron of that cycle by the preceding continuous map. Its compact image has a finite open Bowen cover costing less than half the budget, since the upper capacity estimate gives such covers at arbitrarily large fixed lengths. Now approximate the map sufficiently closely by a PL map that its image remains in this same open union. Leave the uncontrolled parts distant from the test box by the collar choice in (N, §1). This gives a PL cycle homologous nearby whose controlled portion satisfies the **one** requested cover condition.

Use the dual degree construction of [N, §1](nilpotent.md). Its additional primal \((j-1)\)-skeleton consists of finitely many compact pieces in the test box and costs at most \(s'_{j-1}\) by the ordinary slice estimate, hence admits a cover within the remaining budget. The resulting tuple satisfies the prescribed open condition and is arbitrarily close to the given tuple. Density for every such condition and Baire now give the upper bound in (NP7) on the chart, then globally by the countable patch argument. This proof applies for \(d-j\ge2\). In the hypersurface case \(g\ge\lambda_{d-1}\) whenever at least two generators are necessary. An algebra generated by one vector has dimension one. Hence for \(d\ge2\) the generic upper bound already suffices in that case.

Finally the graded hyperplane containing the commutator ideal and missing one generator of weight \(g\) is a Lie subalgebra. The transverse projection test gives \(H_{d-1}\ge g\). Taking any cheapest line gives \(H_1\ge s'_{d-1}\). These arguments prove all the assertions.

## 7. Audit of the original conclusions

The projection in (N6) only needs invariance of the **grading**, since one normalizes the displacement in each weight space by the common exponential and permits polynomial losses. In local product coordinates for a right subgroup the remaining map on transverse variables has bounded Jacobian, even when the center varies on a compact box. Thus the stated lower bounds apply without rational subspaces. In the upper argument the generic affine slices meet original lower-dimensional faces in strictly lower dimension. This permits the local dual degrees on top-dimensional slice interiors. The phase changes occur in a finite union of arbitrarily small dual stars. Damping near the unwanted primal skeleton is safe because the original test is small in that collar and is recovered before releasing the distance factor. The projected-grid collar in (N3) keeps the boundary prescribed, with lateral prisms of projection rank at most \(j-1\). Choosing the grid mesh after the short height range avoids a uniform angle requirement.

Directly substituting the three Engel weights gives \(H_2=\max(3b+c,b+2c)\). If \(c\ge b\) this is at most \(2H_1/3\), and \(H_3\le H_1/3\). If \(c\le b\), \(H_3\le H_2/2\). These are the two claimed envelopes in (N4). In dimension five \(B_2=2c+3b\) is at most \(A_2=c+4b\) for \(c\le b\), and equals \(H_1/2\) for \(c\ge b\). Also \(H_4\le H_1/4\). Hence (N5) follows without assuming exactness of the remaining hidden order. I found no gap in those calculations or in the individual cycle argument. The results above still leave open some hidden coefficients for fast-start chains and a general equality criterion in (NP7).
