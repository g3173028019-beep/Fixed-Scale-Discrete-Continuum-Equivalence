# NO. Persistent obstructions from neighboring face maps

## 1. A necessary twisted cohomology class

Consider the critical placement problem of [NI](nil_incidence.md), [NC](nil_collapse.md) and [RU](regular_tubes.md). The geometric hypothesis here is the one in RU. The target \(Y\) is a torsion-free nonabelian nilpotent lattice of Hirsch length \(d\) and growth degree \(d+1\), or a bounded-degree graph quasi-isometric to it. The graph \(A\) of label-location incidences has a regular location map \(f:A\to Y\) and lifts steps of the label lattice \(\pi:A\to\mathbb Z^d\) along coupling edges. We use real signed edge transports with equal positive margins at every incident state. No uniform norm estimate on these coefficients is needed. Work with a connected component.

Let \(K\) be any finite cubical box of labels and \(U\) a **finite connected component** of the graph of coupling edges over \(K\). Denote by \(U(F)\) all states of \(U\) over the vertices of a face \(F\) of the cubulation. This includes faces of every dimension. We use the whole cloud \(U(F)\), without splitting it by its original edges. At scale \(D\), let \(R_D(F)\) be its location Rips complex. The simplices are finite sets of states whose location images have diameter at most \(D\). The inclusions \(F\subset F'\) give maps of complexes, so for \(j\ge0\) we have an explicit coefficient system
\[
       \mathcal H_j^D(F)=H_j(R_D(F);\mathbb R),\qquad
       \mathcal H_j^D(F\subset F'):\mathcal H_j^D(F)\to\mathcal H_j^D(F').
\]
For any such system \(\mathcal V\), define a cochain complex on the base by
\[
   C^i(K;\mathcal V)=
                  \bigoplus_{\dim F=i}\mathcal V(F),\qquad
   (\delta c)_{F'}=\sum_{F\prec F'}[F':F]\,\mathcal V(F\subset F')c_F .
                                                               \tag{NO1}
\]
The brackets denote ordinary cubical incidence signs and \(F\prec F'\) denotes a facet. Identities for nested inclusions imply \(\delta^2=0\). All quantities are finite-dimensional and calculated by boundary matrices using only the marked incidence locations. Increases of \(D\) induce homomorphisms of these cohomology groups.

**Theorem NO.** If an incidence system of the indicated kind exists, there must be \(1\le j\le d-1\) and a fixed integer \(D\ge1\) such that for arbitrarily large \(D'\ge D\), on arbitrarily large boxes \(K\) with a finite component \(U\), the map
\[
 H^{j+1}(K;\mathcal H_j^D)
               \ \longrightarrow\ H^{j+1}(K;\mathcal H_j^{D'})
                                                               \tag{NO2}
\]
is nonzero. One may restrict \(D\) to be at least the location jump bound of the coupling edges. In particular long-lived homology of the individual faces does not suffice. Its incidence across faces must carry a class at a specified transverse degree which persists after arbitrary fixed changes of location scale.

More precisely, at some degree \(j\) one can insist on a persistent obstruction represented by the failure of an actual partial chain transfer to close at degree \(j+1\), with vertex weights and edge transports supplied initially by the incidence system. Earlier stages may change those edge transports by cycles, retaining the vertex weights. This version depends on the coefficients. The test (NO2) is independent of their magnitudes.

## 2. Correcting the partial transfer

We prove the contrapositive. If the displayed conclusion fails, then for every \(j\) and every starting scale \(D\) at least the jump bound, there is a larger scale \(D'\) for which (NO2) vanishes on **every** sufficiently large box and every indicated finite component. In fact persistence maps compose, so a failure at one terminal scale on all sufficiently large boxes persists at every greater terminal scale on the same boxes. Choose these increases successively for \(j=1,\ldots,d-1\), starting at the jump bound, giving \(D_1,\ldots,D_d\). A single lower bound on box size suffices for this finite list of choices.

Fix such a box with a finite component. The signed margins ensure a common strictly positive total \(w_U\) of state weights above each vertex in \(K\). Over any lattice edge the sums agree by finiteness of the component and absence of crossing edges. Let \(c_0\) assign the state weights divided by \(w_U\) at each vertex, and \(c_1\) the corresponding normalized sum of signed oriented edges, so \(\partial c_1=\delta c_0\). Here \(\partial\) is the boundary in the location complex and \(\delta\) operates on the assignment to label faces. Thus \(c_j\) in general is a \(j\)-cochain on \(K\) with values in the \(j\)-chains of the face complexes. The differentials commute because all coefficient maps are induced by inclusions.

Suppose \(c_0,\ldots,c_j\) have been defined at scale \(D_j\) with \(\partial c_i=\delta c_{i-1}\) in all positive degrees through \(j\). Then \(\delta c_j\) is a family of Rips \(j\)-cycles over the \((j+1)\)-faces, since
\[
              \partial\delta c_j=\delta\partial c_j=\delta^2c_{j-1}=0 .
\]
Its classes define a cocycle in \(C^{j+1}(K;\mathcal H_j^{D_j})\). Its image at scale \(D_{j+1}\) is a coboundary. Select a \(j\)-cochain of homology classes having this image as coboundary, and choose arbitrary cycle representatives \(z_j\) face by face. Replace \(c_j\) by \(c_j-z_j\) at the enlarged scale. Its boundary remains \(\delta c_{j-1}\). The new \(\delta c_j\) bounds on every \((j+1)\)-face, so finite fillings, without any bound on their coefficient sizes, give \(c_{j+1}\). This argument only requires the projected obstruction of the particular choices to die, giving the strengthened statement by the same contrapositive with arbitrary available choices.

At the final scale there is an augmented chain map from the cubical chains of \(K\) into the clique chains on \(U\), using only simplices of location diameter at most \(D_d\) over the corresponding input face. This is exactly the conclusion needed in [RU Sections 2–3](regular_tubes.md). Its proof after the chain-map step uses only this augmented map, the single-face label bound and the uniform diameter of individual location simplices. The coefficient norm, number of terms, and whether any two vertices are connected by a path staying over a particular chosen face are irrelevant. More explicitly, enlarge the incidence graph by all jumps of location length at most \(D_d\) and label length at most \(d\) and apply NC. This supplies the finite box transfers needed at each large scale, near every state. The tagged top-dimensional chain and reverse chain homotopy of RU then imply a pointed limit admitting a Lipschitz quotient of the nilpotent cone onto \(\mathbb R^d\). The horizontal rank of that cone is \(d-1\), a contradiction by the argument of [RL](regular_lifts.md). This proves NO. \(\square\)



## 3. A quantitative test by successive coordinate restrictions

Write \(\mathcal I_l\) for the face poset of the \(l\)-th coordinate interval of the cubical box, including vertices and unit edges. A coefficient system on \(K=\prod_{l=1}^d\mathcal I_l\) is **constant in a direction** if it is a pullback from the box with that coordinate omitted, up to natural isomorphism. Equivalently, all inclusion maps parallel to that coordinate in the face poset are isomorphisms. Indeed these may be inverted to identify all objects with the ones on a fixed endpoint slice, using the unique simple path in the subdivision of the interval. Commutativity of squares makes this identification natural across all other coordinates.

**Lemma NO3.** If a coefficient system \(\mathcal V\) has a finite filtration by subsystems with each successive quotient constant in at least \(d-j\) coordinate directions, then \(H^{j+1}(K;\mathcal V)=0\). The sets of constant directions may vary among the quotients, and no bound on the number of filtration steps is needed.

For a single quotient remove one constant direction at a time. Its cochain complex is the tensor product of the system on the remaining box and the ordinary interval cochains over the reals. The latter retracts onto degree zero. Explicitly the degree-one to degree-zero homotopy puts zero at the first vertex, then successive partial sums of edge values at subsequent vertices, orienting edges from left to right. This has coboundary equal to the identity on the edges, and applied to a vertex coboundary gives the original vertex values minus their value at the first vertex. It induces the same retraction on the product with the usual degree sign. The reduced complex is supported in degrees at most \(j\). For the filtration use the exact cochain sequence of a subsystem and its quotient. Directly, a cocycle descends to a coboundary in the quotient. Lift a primitive and subtract its coboundary, obtaining a cocycle in the subsystem. Induction finishes the proof. \(\square\)

Apply the lemma to the image coefficient system
\[
    \mathcal V(F)=\operatorname{im}\big(
          \mathcal H_j^D(F)\longrightarrow\mathcal H_j^{D'}(F)\big).
\]
The map (NO2) factors through \(H^{j+1}(K;\mathcal V)\). Consequently some \(j,D\) have arbitrarily long persistence on arbitrarily large boxes for which even this **image** admits no filtration of the indicated kind. For instance, if in every degree the surviving Rips homology has a basis of components transported unchanged over all but at most \(j\) parameter directions per component, it cannot arise from the signed incidence lifts. This permits nontrivial, arbitrarily large and even expanding spaces of homology. It is their variation in transverse directions that matters here.

For checking constancy one can use a purely numerical scale test. Put \(J=\max(1,\operatorname{Lip} f)\), with the nonzero coupling edges taken as the graph steps. Suppose \(F\prec F'\) and every one of the following spaces is computed inside the same finite box component \(U\). Every state over \(F'\) lies within location distance \(J\) of a state over \(F\) inside \(U\), by lifting the appropriate coordinate edge towards \(F\). Choosing these states and fixing the states over \(F\) gives
\[
      R_a(F')\longrightarrow R_{a+2J}(F).
\]
Its compositions with the inclusions in either order induce the original scale maps on homology. For the composition on \(F'\) this follows by contiguity, since the union of the selected and original vertices of a simplex has diameter at most \(a+2J\).

For \(D'-D\ge 2J\), write
\[
             b_j(F;a,b)=\operatorname{rank}_{\mathbb R}
                \big(\mathcal H_j^a(F)\to\mathcal H_j^b(F)\big).
\]
If
\[
 \begin{split}
 b_j(F;D,D')&=b_j(F;D,D'+2J),\\
 b_j(F;D,D')&=b_j(F;D+2J,D'),
 \end{split}                                                     \tag{NO3}
\]
the map \(\mathcal V(F)\to\mathcal V(F')\) is an isomorphism. The first equality gives injectivity by applying the selection at scale \(D'\). For surjectivity, select at scale \(D\) on \(F'\). The resulting class in \(\mathcal H_j^{D+2J}(F)\), after passing to \(D'\), is in \(\mathcal V(F)\) by the second equality. Its inclusion gives the requested old class on \(F'\).

It follows that at some \(j,D\), for arbitrarily large \(D'\) and \(K,U\), there are at least \(j+1\) distinct coordinate directions each having a facet inclusion in that direction at which one of these two rank equalities on the **smaller face** fails. Increasing the scale by just \(2J\) at one end of the interval must therefore change ranks that last through a very long range. The same conclusion holds for any coordinate ordering. The argument has no claim that the failing facets are all incident at a common vertex.
