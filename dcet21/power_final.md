# Power obstructions for signed lifts in the critical Heisenberg class

## 1. Scope and checks on NY+ and NI

In [NY+](nil_placement.md) the negative placement test is stable under taking any fixed graph power, finite positive duplication with a common upper bound, or quasi-isometry of connected bounded-degree graphs. Indeed uniform ball counts transfer through fixed-radius changes and the diameter control of fibers. In particular, if an unbounded family of the product boxes in Lemma NY3 maps regularly into a carrier \(Y\), and \(Y\) maps regularly into \(\mathbb Z^Q\), then the composite on these same boxes has common finite multiplicity and jump bounds. The multiplicities multiply. A bounded-displacement choice of different representatives of each target fiber changes these constants only by the uniform volume of a fixed ball. Thus one cannot hide the obstruction by cutting or duplicating edges within a fixed power when retaining the coarse support.

I checked the mechanism in NY3. The discrete tree length upper bound uses the *last* surviving partial tree, including the initial segment, with all edge lengths greater than the test scale. The subsequent total length is bounded by a geometric series. Every finite sublist in a common limiting point fiber of the product map has uniformly bounded size, by packing disjoint domain balls down to a common small radius. Applying the same estimate to a maximal separated sublist above a target ball proves (NY4), which in turn forces a nonsingular Euclidean derivative almost everywhere on segment rectangles. A common projection direction exists by Fubini and countability. The extra simultaneous height assertion in the proof is valid. After removing the null exceptional pieces the map \((t,x)\mapsto(t,H(t,x))\) on each rectangle has nonsingular derivative at every retained point. Split into countably many injectivity pieces using lower secant bounds at the centers and a common neighborhood size. At each good projected value \(z\), every fixed \(t\) therefore has a countable set of retained preimages. The removed part has one-dimensional measure zero in the fiber at this same \(z\) by the covering integral estimate. Thus **all** tree parameters at this \(z\) have zero-length height sets. This is what permits a locally constant cumulative-degree test along the entire arc between chosen trivalent points. The third arm supplies a strict multiplicity drop. On the positive side the traversal map is used before the support power is taken. Only its forward bounded-jump and finite-multiplicity estimates enter the trajectory test. The arbitrary right inverse acts just on the starting point. Consequently neither a hidden section nor a Lipschitz inverse to the tree traversal is used. These checks support NY+.

For [NI](nil_incidence.md) the bounded overlap for individual frequencies follows from the bounded occupied energy sets at one row and in a fixed neighboring ball. The values of the quadratic form at \(p\) and \(p+e_i\) determine \(p\). The adjoint Gram identity is the relevant row identity. The sandwich \(P M_{g_i}P\) and its adjoint then give the two orientations of the signed transport with the same positive margins. I checked the subsequent uses of fixed powers. In (NI5) each term is dominated by a bounded multiple of at most \(2d\) factors of \(B^D\), up to the explicit growing scalar factor. Intermediate restrictions are removed only after taking absolute values. If all diagonal entries of \(B\) are at least \(b\), \(B^N\ge b^{N-l}B^l\) entrywise for each \(l\le N\). The real change from the counting slots back to probability coordinates is diagonal and separate from the conditional law. Equation (NI7) then follows by making the profile speed small before fixing the core. The tail norm and entrywise estimates give the full cutoff and positivity, respectively. Conditional cubature can indeed be made uniform over the frequency indices by the bounded covariance samples, since the number of simultaneous test characters is bounded. After splitting, adding the missing edges to the powered carrier by an extra lazy reversible law as in NI3 preserves (NI2) with a fixed constant. These steps do not transfer a lower bound on actual nonzero transition probabilities under an arbitrary regular map. That additional assertion needs the quasi-isometry and mass control in the floor argument.

For visible rank four the transitive carrier \(\mathbb H_3(\mathbb Z)\times\mathbb Z^2\) of degree six already admits the full records by [NA](nil_positive.md), including one common family on each compact positive interval. The threshold case treated next is
\[
                     Y=\mathbb H_3(\mathbb Z)\times\mathbb Z
\]
of growth degree five and Hirsch length four. The new obstruction concerns **every** incidence system over this carrier, with no positivity requirement on the flows, no norm bound on them, and no uniform bound on components over unit cubes. It forces polynomially many *spatially separated returns over an entire label cube* and rules out sparse configurations even if the selected sparse labels vary arbitrarily from cell to cell. Sections 5–8 exclude all normal label coverings, bounded orbit complexity with comparable relative stabilizer indices, and transitive incidence geometries. These restrictions concern the graph of Fourier incidences. The original support can be transitive without satisfying any of these extra restrictions.

## 2. A finite-box bound with no bound on transport magnitudes

We use dimension \(d\ge3\) and \(Y=\mathbb H_3(\mathbb Z)\times\mathbb Z^{d-3}\), so \(Q=d+1\). Use a fixed word metric and a fixed finite triangulation of the compact nilmanifold lifted to its simply connected cover \(Z\). Its vertex and dual graphs are quasi-isometric to \(Y\), with volume comparable to \(R^Q\). Maps to \(Y\) can be sent to this lifted triangulation with uniformly changed constants, and conversely. The same conclusions hold for a bounded-degree graph quasi-isometric to \(Y\).

Take a finite nonempty set of states, each with a label in the integer box \(K=[-l,l]^d\) and location in \(Y\). Impose:

* at most \(m\) states at each location, at most \(D\) states over each label, and at least one state over each label,
* positive weights \(w_a\) at the states, with the same total over each label,
* for every oriented unit edge \(p\to q\) of the box a real signed transport with row and column sums the prescribed weights at these two labels, reverse transport given by transpose, and every used location jump at most \(J\ge1\).

Fix \(m\) and the target. There is no normalization of the individual signs. Write \(P=Q(2d+2)\).

**Theorem PF1.** The half-side length satisfies
\[
                 l\le C D^Q(1+D J)^{P Q}.                       \tag{PF1}
\]
For \(d=4\) the bound is \(C D^5(1+DJ)^{250}\). Consequently label-level multiplicity in a finite balanced lift of an entire four-box with fixed jumps must grow at least as a positive power of its side. This applies to finite components of signed transports, even if they are part of an infinite comparison with arbitrarily small local weights.

**Proof.** Normalize by the total per label. Over any face of any unit cube, join the states by the actual nonzero coupling edges inside the face. Every component has at most \(2^dD\) states, hence has location diameter at most \(2^dDJ\). As in [RU](regular_tubes.md) build an augmented chain map \(\Psi\) from the cubical box to chains on the states. Vertices go to their weighted sums and oriented edges to their signed sums. Over each higher face the image of its boundary splits into cycles supported on separate components, since every lower simplex stays inside one component of the larger face. Fill each cycle by coning to a vertex of that same component in the complete simplex on the component. Thus all occurring simplices have labels over individual faces and location diameter \(O_d(DJ)\). No coefficient bound is used.

For clarity, take the auxiliary graph \(A^+\) on states joining pairs of label distance at most \(d\) and location distance at most \(2^d DJ\), so every such simplex lies in its clique complex. We work only through dimension \(d\). The regular location map after passing to \(Z\) has multiplicity bounded in terms of \(m,Z\), and this map's jumps on \(A^+\) are \(O(1+DJ)\).

### The transfer scale

The control radius \(R_0\) for filling the images of all clique simplices in the target can be taken at most \(C(1+DJ)\). To see the linear control explicitly, left-translate a target ball into a fixed neighborhood of the identity in the real group. A ball of word radius \(r\ge1\), including the geometric realizations of simplices meeting it, has horizontal coordinates of size \(O(r)\) and central coordinate of size \(O(r^2)\) in exponential coordinates, by multiplying the fixed list of generators. Every point of this coordinate box is at ambient distance \(O(r)\) from the identity. Indeed the horizontal motion costs \(O(r)\) and the remaining central displacement is obtained by a commutator of a rectangle of side \(O(r)\) in the Heisenberg plane. The ordinary Euclidean radial contraction stays in the same box. The finite closed subcomplex of lifted simplices meeting that box therefore contains a contraction of the original ball and has vertex radius \(O(r)\). Simplicial homology agrees with singular homology there. This gives linear-radius fillings in every needed degree, with zero-chains understood in reduced homology. Induct over the fixed number \(d\) of dimensions to obtain \(R_0\). This also sharpens the crude polynomial radius estimate in [RQ1](regular_quantitative.md) for this group.

Let \(R\ge4(R_0+3)\) be a larger integer. Use the tagged target chains of [RG §2](regular.md) and [RU §3](regular_tubes.md). A tag at a target simplex is a connected component of the induced graph of states of \(A^+\) mapping within \(R\) of every vertex of that simplex. Its size is at most \(B_R=C_0(1+R)^Q\), by the uniform location bound. Its label diameter is at most \(d B_R\). The chain map \(P_R\) from the clique chains tags every simplex of the filled target image with the component containing all the states in the input simplex. This makes sense since the control radii were measured from every input vertex, and \(A^+\) connects them. Boundaries retain the containing tags over faces, so the map commutes with boundaries. Changing the tag scale from \(R_0\) to \(R\) simply merges tags.

The reverse map \(Q_R\) takes each tagged vertex to the label of one of its states, then fills boundaries in the cubical box \(K\), in their smallest coordinate subbox. Each resulting cube lies within \(C_dB_R\) of all labels in its tag. Indeed the tags over the facets contain that simplex's tag, and the label diameter bound costs at most \(d B_R\) per dimension. Filling in coordinate boxes preserves linear control by induction over fixed dimensions. Consequently \(Q_RP_R\Psi\) and the identity on \(K\) admit an augmented chain homotopy within \(C'_d B_R\) of each original face, by the same successive coordinate-box fillings applied to their difference. The top-degree assertion follows since there are no finite top cycles in the cubical box. This argument does not involve the diameter of the full preimage of any label.

Assume \(l>C_1 B_R\) with \(C_1\) sufficiently large. On the oriented top chain of \(K\), the homotopy shows a nonzero coefficient at a central cube after transfer and return. The boundary cannot reach this cube. Thus some target top simplex \(\sigma_0\) with tag \(C_*\) has nonzero coefficient and its entire tag has labels in the interior at distance greater than \(d\) from the boundary of \(K\). On the dual ball of radius \(\lfloor R/2\rfloor\) about \(\sigma_0\), keep the small tags at scale \(R_0\) with nonzero coefficients that lie in \(C_*\). Each small facet tag there meeting \(C_*\) is wholly contained in \(C_*\) by the radius choice and connectivity, since even its vertices are within \(R\) of every vertex of \(\sigma_0\). No boundary contribution can meet such a tag. Coherent orientations of the lifted triangulation therefore make signed coefficient sums agree on the two sides of each such facet tag. At the center the total equals the nonzero coefficient chosen at radius \(R\). Hence the same nonzero total occurs throughout the dual ball.

### Counting endpoints with label multiplicity

Choose one state for each selected small tag. The number of states chosen over each dual vertex is at most \(H=C_0(1+R_0)^Q\). For a dual path of length \(k\le R/2\) from the center, retain all occurrences of the chosen states, joining all pairs of occurrences in the two consecutive layers of each common small facet tag, including same-side pairs. At each such tag the sums on the two layers agree. Thus every connected component of this finite layered system has a constant total coefficient on the layers, and some component has nonzero total. This avoids an isolation issue when the total on one side is zero but there are nonzero terms with cancelling signs on the other. Adjacent occurrences in this system have labels at distance at most \(d H\). A component has at most \((k+1)H\) occurrences. Thus the terminal dual vertex has a representative with label at distance \(O(RH^2)\) from one of the at most \(H\) center labels.

Counting all \(\gtrsim R^Q\) terminal vertices now gives
\[
               R^Q\lesssim (1+R_0)^Q\, D\,H\,(R H^2)^d .
\]
Indeed a single state can represent at most \(C(1+R_0)^Q\) target simplices, and at most \(D\) states have any specified label. Rearranging with \(Q-d=1\) gives \(R\le C D(1+R_0)^P\). Choose \(R\) just above this last bound with a sufficiently large constant. Then \(l\le C_1 B_R\) and (PF1) follows. \(\square\)


## 3. Nonsparse labels in physical balls

Now take **any** connected graph \(A\) of nonzero signed coupling incidences, with regular location map \(f:A\to Y\) of bound \(m\) on point multiplicities and jumps bounded by \(J\ge1\). The label map \(\pi:A\to\mathbb Z^d\) lifts each coordinate step in either direction by such an edge, with finite positive prescribed weight \(w_a\) at every state \(a\), independent of the direction. Row and column sums over edges between every neighboring pair give the respective weights. Total mass per label can be infinite. The estimates below work separately in each component, with uniform constants, without (NI2). The orthant version follows by reflecting as in RU. Distances in \(A\) count coupling edges. Each vertex has finite degree, so all sums for fixed paths ending at a single vertex are finite.

**Theorem PF2.** Put \(E=Q(1+P)\), \(P=Q(2d+2)\) as in PF1. Let \(\alpha,\beta,\gamma>0\) satisfy
\[
          E\beta+F\alpha<\gamma,\qquad
          \alpha+d\gamma+\beta<1,\qquad
          F=d+(2d+1)dQ+PQ .
\]
For all sufficiently large \(R\), at every incidence \(o\) there is a label \(q\) with
\[
 \|q-\pi(o)\|_\infty\le R^\gamma,\qquad
          \#\{b\in B_A(o,R):\pi(b)=p\}\ge R^\beta
              \quad\text{for all }\|p-q\|_\infty\le R^\alpha .  \tag{PF2}
\]
For example take \(\gamma=1/(2d)\), \(\beta=1/(10dE)\), and \(\alpha=\beta/(2d)\), since \(F\le 2E\) for \(d\ge3\). At \(d=4\) these are \(\gamma=1/8,\ \beta=1/10200,\ \alpha=1/81600\).

**Proof.** Set \(l=\lfloor R^\gamma\rfloor\), \(K=\pi(o)+[-l,l]^d\), \(T=\lfloor R^\alpha\rfloor\), \(D=\lceil R^\beta\rceil\). Suppose that in a ball \(B_A(o,R)\), every point of \(K\) is within label distance \(T\) in maximum norm of some label occurring there at most \(D\) times. We will show that this is impossible.

For each \(q\in K\) choose such a sparse label \(p(q)\) and make a separate copy of all its global states over \(q\). A given original state occurs in at most \((2T+1)^d\) copies. To connect neighboring \(q,q'\), fix any shortest label path from \(p(q)\) to \(p(q')\) of length at most \(2dT+1\). Compose the signed transports along the path, dividing at each intermediate state by its positive prescribed weight. Concretely \(T_2 T_1\) across two edges with column-vector convention is replaced by \(T_2\operatorname{diag}(1/w)T_1\). This composition has the original endpoint margins in either orientation, by finite summation at each fixed endpoint. An empty path uses the diagonal of the common weights. Take the transpose in the reverse orientation. Edges at nonzero composed entries join original states of \(A\)-distance at most \(2dT+1\).

Take a copied state at the central \(q=\pi(o)\) obtained by following a path of length \(\le dT\) from \(o\). The component over \(K\) through this copied state stays inside the original ball \(B_A(o,R)\). Indeed a simple path up to its first exit has at most \((2l+1)^dD\) pre-exit vertices there, and
\[
               dT+(2dT+1)(2l+1)^dD<R
\]
for sufficiently large \(R\) since \(\alpha+d\gamma+\beta<1\). Thus this component is finite. It has nonzero weight over every \(q\) by path lifting, and restrictions of all the new transports to it retain their margins since there are no crossing edges. Its multiplicity over each label is at most \(D\).

Retain all copies at their original locations, using the multiplicity dependence explicitly. In PF1 the numbers \(B_R,H\) may be multiplied by \(m'\) for a new location multiplicity \(m'\), and the transfer radius \(R_0\) is independent of this number. Consequently the conclusion there in this generality is
\[
         l\le C m'\big(D(m')^{2d+1}(1+DJ')^P\big)^Q ,            \tag{PF3}
\]
where \(J'\) denotes the new location jump bound, and \(C\) depends only on the model lattice and \(d\). This follows directly by retaining \(m'\) in the endpoint count, including the \(m'\) in the large-scale tag size. Take \(m'=m(2T+1)^d\), \(J'=J(2dT+1)\). The bound becomes
\[
               l\le C_{m,J}D^E T^F,\qquad
                F=d+(2d+1)dQ+PQ .
\]
Since \(E\beta+F\alpha<\gamma\), this contradicts \(l=\lfloor R^\gamma\rfloor\). Consequently the sparse labels cannot be \(T\)-dense in \(K\). Some \(q\in K\) has every label in its \(T\)-neighborhood occurring more than \(D\) times in the tested ball, exactly as required. \(\square\)

## 4. Consequences for whole neighborhoods of labels

The counting argument in PF2 can be repeated over disjoint label boxes inside a bigger ball. With the constants of PF2, for each large \(R\), every state \(o\) and each label cube \(K\) of side \(s\) in the label ball of radius \(R\) about \(\pi(o)\), with \(s\ge 10 R^\gamma\), there are at least
\[
                  c s^d R^{-d(\gamma-\alpha)}                 \tag{PF4}
\]
distinct labels \(p\in K\) for which \(B_A(o,2R)\) has at least \(R^\beta\) states over \(p\). Indeed select at least \(c s^d R^{-d\gamma}\) centers in \(K\) padded from its boundary by \(2 R^\gamma\) and separated by \(5 R^\gamma\) in maximum norm. Lift a path to each of them at cost at most \(R\), then apply PF2 from the lifted state with radius \(R\). The resulting \(R^\alpha\) label cubes are disjoint and contained in \(K\). This proves (PF4).

The returns can be made spatially separated on the same polynomial scales. For each of these labels a greedy packing gives at least \(c' R^{\beta/2}\) states in the ball whose locations are mutually at distance at least \(R^{\beta/(2Q)}\), since each ball of this location radius sees at most \(C m R^{\beta/2}\) states. This holds on every fixed power and finite blow-up of the carrier, with changed constants. The exponents of (PF4) alone do not make the total volume supercritical.

Here is an additional conclusion on systems with pathwise congestion control. Suppose for some \(B\ge1\), along every specified label path of length \(l\), any finite family of starting states at its initial label can be lifted by paths of at most \(B l\) steps per state, so that at most \(B\) have the same ending state. It suffices to have this with \(B\) fixed along one shortest path between any two labels, allowing the assignment to depend on the starting family. A covering of the **edges** admits such lifts with \(B=1\), without a section of the grid. Applying this property to the \(R^\beta\) states of PF2 over one label and lifting them to all labels at distance at most \(R\) from it gives
\[
                      |B_A(o,(1+B)R)|\ge c_B R^{d+\beta} .      \tag{PF5}
\]
This is a strict power lower bound for that class even in the absence of weight comparability. It concerns the actual graph of incidences, rather than the carrier, whose exponent is already \(d+1\).

## 5. A general obstruction from deck groups

Consider the following more general setting. Let \(A\) be any incidence system of Section 3. Let a group \(G\) act freely on its vertices by label-preserving graph automorphisms. The automorphisms need not preserve the locations, the weights or the transports themselves. Require that the number of \(G\)-orbits within each label fiber be at most \(b<\infty\), uniform in the label. We retain the bounded degree, the regular map to \(Y\) and the signed margins.

**Theorem PF3.** If such a system exists, then \(G\) must be an **infinite locally finite group**. Moreover for every sufficiently large integer \(l\) and every incidence, within uniformly bounded distance of that incidence (depending on \(l\)) there is a finite component \(U\) over a cubical label box of half-side \(l\), whose setwise stabilizer \(G_U\) satisfies
\[
                         \#G_U\ge c\, l^{1/E}/b .               \tag{PF6}
\]
In particular no finitely generated deck group, no torsion-free deck group, and no deck group with an element of infinite order is possible. The conclusions do not assume finite or uniformly bounded monodromy over faces in advance.

**Proof.** Fix a state \(a\), and use a displacement length \(|g|_a=d_A(a,ga)\) on \(G\). The action is free, so this is a proper symmetric length, subadditive since the action is isometric. For \(r\ge1\), lift one state \(a_p\) over every label in the radius-\(r\) ball about \(\pi(a)\), at distance at most \(r\) from \(a\). All states \(g a_p\), with \(|g|_a\le r\), lie in \(B_A(a,2r)\). They are distinct by the free action and the label. Consequently
\[
           \#\{g: |g|_a\le r\}\le C r                           \tag{PF7}
\]
uniformly over \(a\), by the growth \(d+1\) of \(Y\) and the regular location map. This estimate is unchanged by replacing the location graph by a fixed power or a bounded blow-up.

Apply [NC](nil_collapse.md) at fixed label radius \(T=dl+d\). It gives a state \(a'\) within a uniform distance of any prescribed state for which the component above its label \(T\)-ball is finite. The coupling component \(U\) through \(a'\) over the concentric cubical box of half-side \(l\) is therefore finite. Its restrictions of the signed weights and transports satisfy PF1, since all used nonzero edges over that box remain in the component. Thus for some label at least \(c l^{1/E}\) states belong to \(U\), with \(J\) fixed. If any two of these states \(u,u'\) are in the same global \(G\)-orbit, then \(g u=u'\) implies \(gU=U\), since \(G\) preserves the label, adjacency and connected components over the box. The action on this finite component is free, so \(G_U\) is finite and has cardinality at least the number of those states in a largest common orbit. This proves (PF6). In particular finite subgroups of arbitrarily large order are necessary.

Suppose \(G\) has an element \(g_0\) of infinite order. If there are \(q\) distinct cosets \(h_i\langle g_0\rangle\), put \(R=\max_i |h_i|_a\), \(L=|g_0|_a>0\). For \(r>2R\) the ball in (PF7) contains the distinct \(h_i g_0^j\) with \(0\le j\le r/(2L)\). It follows that \(q\le 2CL\), so \(G\) is virtually cyclic. A finite subgroup intersects the infinite cyclic subgroup trivially and therefore has order at most its index. This contradicts (PF6), proving that \(G\) is a torsion group.

For each finite generating set of a subgroup of \(G\), the word balls embed in the length balls of (PF7) with radius multiplied by the maximum generator length. The subgroup has linear growth and is finite. Indeed by [Gromov's polynomial growth theorem](https://www.numdam.org/item/PMIHES_1981__53__53_0/) it has a finite-index nilpotent subgroup, finitely generated by the finite-index coset algorithm. A finitely generated nilpotent torsion group is finite, since its lower-central quotients are finitely generated abelian torsion groups, generated by the corresponding finite lists of simple commutators. This proves local finiteness and completes PF3. \(\square\)



## 6. Exclusion of every normal covering, including locally finite monodromy

The locally finite alternative in PF3 can be eliminated by passing to a pointed limit at a large unit-cube component. This step uses only finite-component balance and the combinatorics of a uniformly finite orbit quotient. It gives an impossibility theorem also for incident states whose transition coefficients are asymmetric or arbitrarily small.

**Theorem PF4.** No system as in PF3 exists. More generally, it suffices that over each label there are at most \(b\) orbits of a common group of label-preserving graph automorphisms, and all state stabilizers in that action have cardinality at most \(b'\), uniformly. The latter assumption includes free actions by taking \(b'=1\). In particular no normal covering of the label one-skeleton can give such a system, regardless of its deck group.

### First proof for free actions

By [RL2](regular_lifts.md), the sizes of components over unit label cubes are unbounded. Choose such components \(C_i\) with sizes tending to infinity, allowing infinite ones. Root at \(o_i\in C_i\). The graph of incidences uses only the nonzero signed coupling edges, with their positive endpoint margins. Passing to connected components as necessary is harmless when a common action as in PF3 is given on the connected graph. Recenter labels and locations by translations at the roots. Choose a subsequence with a fixed relative cube \(K\). The local marked graphs have bounded degree and finite vertex or edge marks for the increments of both maps. A diagonal pointed limit \(A'\) retains the regular location and label-lifting hypotheses, with one infinite component through its root over this same fixed cube. Indeed every fixed radius of its induced cube graph contains a simple path from the root of that length for all sufficiently large \(i\), by bounded degree and unbounded size.

Here are two points on passage to the limit.

* We do not pass the coefficients to the limit. Every finite component of \(A'\) over any finite label box occurs exactly in the original graph, including all of its one-step incidences within that box. This follows by looking at a ball containing the full component and all its neighbors. Hence every such finite component admits the positive weight and signed margin data needed by PF1. No common bound on the weights or ratios is necessary. The proof of PF3 uses balance only on finite components and therefore holds with this property in place of the signed data themselves.
* There is a group acting freely on \(A'\) with at most \(b\) orbits over each label. To see this, for each approximating root enumerate its orbit points in order of nondecreasing graph distance, using an arbitrary tie ordering. Mark the unique group element per point, including its action and inverse on every fixed ball whenever the displacement of the root is bounded. A displacement bound \(r\) sends the radius-\(s\) ball into the radius-\((r+s)\) ball, also for the inverse. These are finite choices under fixed identifications of the stabilized balls. By a diagonal subsequence every bounded-displacement index gives a limiting automorphism preserving the labels, and every index has either bounded displacement or displacement tending to infinity. Use the group generated by the limiting automorphisms. Each finite word in them has a sequence of approximating group elements with bounded root displacement. If that word fixes any vertex, its approximants fix the corresponding vertex eventually, so are the identity by freeness. Thus the limiting action is free. For any \(b+1\) points of the same label in the limit, some pair are in one orbit in infinitely many approximants. The automorphism sending one to the other moves the root by at most the sum of their distances to the root. Its index is therefore bounded, so after a subsequence a fixed limiting automorphism does the same. This proves the orbit claim.

By PF3 the limiting group \(G'\) is locally finite. The infinite component \(C\) of the root above \(K\) has at most \(b\,2^d\) orbits under its setwise stabilizer \(G'_C\). Indeed two of its vertices lying in the same global orbit are already equivalent by an automorphism of \(C\) because they lie in the same component over \(K\). A locally finite group cannot act with finitely many orbits on a connected infinite locally finite graph. Choose one representative per orbit and, for each neighbor of each representative, a group element taking the representative of the neighbor's orbit to that neighbor. These finitely many elements generate a finite subgroup. Its translates of the representatives are a finite nonempty set closed under taking neighbors, by automorphism invariance. This contradicts connectedness and infinitude of \(C\), proving the free-action case.



### Uniformly bounded stabilizers

If the individual stabilizers have cardinality at most \(b'\), the same proof works. In (PF7) the multiplicity cost for \((g,p)\mapsto g a_p\) is at most \(b'\), so the linear upper bound is multiplied by \(b'\). The length on \(G\) is now a proper symmetric subadditive function which can vanish on a finite subgroup. Even in this case all group elements of infinite order have strictly positive length. The argument yielding a finite-index cyclic subgroup if one such element exists is unchanged. The component stabilizer \(G_U\) is finite by the finite orbit of a state in \(U\) and the upper bound on its point stabilizer. Its lower bound in (PF6) still follows from counting the orbit. Hence local finiteness follows as before.

For passage to the limit enumerate one element taking the root to each orbit point. Limit the resulting automorphisms exactly as above. To ensure the finite-orbit-count property in the absence of freeness, instead enumerate **all** the elements taking the root to each such point, of which there are at most \(b'\). Bounded displacements therefore still give bounded indices. In the resulting group of limiting automorphisms, any \(b'+1\) distinct maps fixing a vertex would be witnessed as distinct on some finite list of test vertices. Approximating their words then gives \(b'+1\) distinct stabilizing elements in the original graph, a contradiction. Thus the action again has stabilizers bounded by \(b'\). The last argument with the infinite component uses only finitely many vertex orbits and not free actions. This proves PF4. \(\square\)

### Why this concerns even local data, without a chosen abstract group

Suppose that in the rooted graph of incidences we keep only the edge directions in the label lattice, forgetting all weights and all location data. A rooted isomorphism between any two vertices of one fiber that preserves the directions is a global label-preserving automorphism. Indeed the label at any vertex is determined by the label at a root and the sum of directions along a path from that root. In a deterministic covering the directed edge to any neighboring label is unique, so a root stabilizer is trivial. For such coverings PF4 therefore requires **unboundedly many distinct rooted marked isomorphism types in individual label fibers**, even after forgetting the locations and the weights. A fixed uniform bound on the number of these rooted types is impossible.

In fact fix an integer \(b\) and work in deterministic coverings having at most one neighbor of each direction, with fixed location multiplicity and jump bounds. There is a finite \(T=T(b)\), common to all such signed incidence coverings of the specified geometry, such that within \(T\) of **every** state there are \(b+1\) states over one label with pairwise nonisomorphic pointed radius-\(T\) balls marked only by label increments. The signed weights and location data are still not included in the test. Otherwise, take bad roots and radii tending to infinity and pass to a pointed limit retaining relative locations as auxiliary marks and the directed graph edges. Every finite component above a finite label box in the limit retains signed finite-component balance by exact pattern stabilization, as in the free-action proof. This finite-component condition suffices for RL2, since its construction uses coefficients only in finite box components selected by NC and their subfaces. In the limit any \(b+1\) states in one label fiber must have two with isomorphic rooted directed balls of every radius, by the bad-root property and the finite choice of pairs. Local finiteness and diagonal extraction of isomorphisms give an actual rooted isomorphism. Hence the group of label-preserving marked automorphisms has at most \(b\) orbits per fiber and acts freely, violating PF4. Equivalently one can choose the test radius and allowed search distance uniformly for this fixed class. This assertion gives no estimate for the size of \(T(b)\).

### Separation of conclusions

The exponents in PF1 and PF2 were chosen for transparent counting. No optimality is asserted. PF2 holds for all signed systems of NI on this geometry, including non-transitive supports merely mapping regularly into \(Y\). PF4 makes a further assumption on symmetries of the incidence graph. A transitive physical support need not act equivariantly on the recovered incidence graph. Thus these results rule out broad lift classes and constrain every putative solution. The unrestricted rank-four threshold over \(\mathbb H_3(\mathbb Z)\times\mathbb Z\) is not settled here.



## 7. Dropping finite stabilizers

There is a stronger exclusion. For a label-preserving group \(G\) acting on the incidence graph write \(G_x\) for a vertex stabilizer. For any vertices \(x,y\) in the connected graph both \(G_x y\) and \(G_y x\) are finite by local finiteness. Say the relative indices are uniformly comparable if for one \(B\) one has
\[
                   |G_x y|\le B |G_y x|\qquad(x,y\in A).       \tag{PF8}
\]
This condition imposes no upper bound on individual suborbit sizes or stabilizer orders. If stabilizers have uniformly bounded finite orders it holds automatically.

**Theorem PF5.** Over the critical \(Y\) of Section 2 there is no signed incidence system admitting a label-preserving group of graph automorphisms with (PF8) and at most a common finite number \(b\) of orbits over every label. This remains true if \(G\) is allowed to vary over the original components, retaining the same bounds.

### Passing relative indices to the limit

Apply RL2 and root at unbounded-size components over unit label cubes as in Section 6. The pointed limit again has the required regular map, path lifts and finite-component balances, and an infinite component over one fixed cube. The extra task is to retain the orbit and relative-index conditions. We give the compactness details since passing to the full automorphism group of the limit without preserving the specified subgroups could change both suborbit counts.

For each integer \(r\), retain the list of restrictions of **all** group elements moving the root by at most \(r\) to the ball of radius \(r\), recording also their inverses on the same ball. The images lie in the radius-\(2r\) ball. There are finitely many possible lists, with no multiplicity attached to a repeated restriction. Stabilize all lists on the same subsequence as the marked graph. Let \(G'\) consist of all automorphisms of the limit approximable by group elements on these balls, in the sense that at every sufficiently large \(r\) their restrictions and inverse restrictions occur on the stabilized list. The definition is equivalent to local convergence of a sequence of approximants, by taking the indices at which the first \(r\) balls stabilize. Products and inverses are approximated by products and inverses, so \(G'\) is a group. Every sequence of elements moving their roots a bounded amount has a subsequence converging locally along with its inverses, and its limit belongs to \(G'\) by list stabilization.

This proves the bound on orbits by the argument for PF4. For any fixed \(x,y\) the suborbit \(G'_x y\) is exactly the stabilized suborbit \(G_x y\) in the approximating balls. In fact every map fixing \(x\) moves the root by at most twice its distance to \(x\), and all possible images of \(y\) lie in the fixed ball of radius \(d(x,y)\) about \(x\). Subsequence compactness therefore proves both containments. The reversed statement gives (PF8) in the limit. We now suppress the prime.

### A length bound for groups with comparable stabilizer indices

Keep a base state \(a\). For an intersection \(K\) of a nonempty finite family of vertex stabilizers, set
\[
                 \mu(K)=\frac{[K:K\cap G_a]}{[G_a:K\cap G_a]} .
\]
All indices are finite by the finite suborbit observation. Passing to a common intersection shows that if \(K_1\subset K_2\) are such groups, then \(\mu(K_2)=[K_2:K_1]\mu(K_1)\). Therefore finite unions of left cosets of these subgroups have a well-defined finitely additive left-invariant size. Refine to disjoint cosets of the common intersection and sum the sizes there. This needs no compact-group measure theorem. In particular \(\mu(G_x)=|G_xa|/|G_ax|\) lies in \([1/B,B]\).

Set \(L(g)=d_A(a,ga)\). The ball \(F_r=\{g:L(g)\le r\}\) is a finite union of \(G_a\)-cosets. For any state \(v\), its image set \(F_r v\) has cardinality at least \(\mu(F_r)/B\), by covering \(F_r\) with one coset of \(G_v\) for each such image and using (PF8). Choose \(v\) over each of \(\gtrsim r^d\) distinct labels within distance \(r\) of \(a\), using path lifts. Then \(F_r v\subset B_A(a,2r)\) and the sets for distinct labels are disjoint. Regularity and \(Q=d+1\) give
\[
                            \mu(F_r)\le C r \qquad(r\ge1).      \tag{PF9}
\]
In particular the orbit of \(a\) has at most linear growth in the incidence distance. At any other vertex \(x\), the same argument with root \(x\) gives the analogous statement, with constants uniform by (PF8).

On the other hand the finite components \(U\) over large boxes given by NC and PF1 have stabilizers \(G_U\) satisfying
\[
                       \mu(G_U)\ge c\, l^{1/E}/(bB) .
\]
Indeed choose the largest same-orbit list over an appropriate label in \(U\). If \(x\) is its first state, \(G_U\) is the union of the corresponding cosets of \(G_x\), since a label-preserving automorphism taking \(x\) anywhere into \(U\) preserves \(U\). These cosets have size at least \(1/B\) and their number is bounded below exactly as in PF3. The stabilizer \(G_U\) has bounded displacement of \(a\), with the bound allowed to depend on this finite set.

### Why an infinite component over a cube contradicts the length bound

Let \(C\) be the infinite component above a unit cube in the pointed limit, and take the basepoint \(a\) in \(C\). The group \(G_C\) preserving \(C\) has at most \(2^d b\) orbits on \(C\). In particular its orbit \(O=G_C a\) is a net in \(C\) for the **intrinsic** graph metric, by taking paths from a finite list of representative states to \(a\). If the net radius is \(L_0\), join points of \(O\) at intrinsic \(C\)-distance at most \(2L_0+1\). This is a connected infinite locally finite vertex-transitive graph with transitive action of the group induced by \(G_C\). Its ball counts are \(O(r)\), since its radius-\(r\) ball about \(a\) lies in \(G a\cap B_A(a,(2L_0+1)r)\), of size \(O(r)\) by (PF9).

By [Trofimov's theorem in Tessera–Tointon, Theorem 2.1](https://arxiv.org/pdf/1908.06044#page=5), the induced transitive group has a quotient which is finitely generated virtually nilpotent and acts on an infinite quotient graph with finite vertex stabilizers. The quotient group is infinite, so has an infinite-order element by the finite nilpotent torsion argument in PF3. Lift this element to \(g\in G_C\). No nonzero power fixes the quotient basepoint, hence the sequence of points \(g^i a\) is injective for all integer \(i\). It escapes every finite ball in either direction.

For any \(U\) as above write \(R_U=\sup_{h\in G_U} L(h)<\infty\). The cosets \(g^iG_U\) are pairwise disjoint, since any nonzero power in that subgroup would have all its powers of \(L\)-length at most \(R_U\). For \(0\le i\le t\) they lie in \(F_{t L(g)+R_U}\). By finite additivity and (PF9),
\[
                (t+1)\mu(G_U)\le C(t L(g)+R_U).
\]
Letting \(t\to\infty\) gives \(\mu(G_U)\le C L(g)\) independently of \(U\). This contradicts the unbounded lower bound above. The proof of PF5 is complete. \(\square\)

The same exclusion holds when the group is only known to exist in pointed limits of states rooted on large unit-cube components, with the stated orbit and relative-index bounds in just one such limit. In particular a possible signed lift must exhibit either unbounded label-fiber type complexity or unbounded variation of relative stabilizer indices. The proof has no assumption that the number of global incidences over a label is finite.



## 8. No transitive model for the unweighted incidence graph

In the distinction between incidence and physical support, transitivity of the former has an unconditional exclusion. More generally, **no** incidence graph in the hypotheses of Section 3 can be quasi-isometric to a vertex-transitive graph. This result even dispenses with all the weights and transports, assuming only a Lipschitz quotient onto \(\mathbb Z^d\) and a regular location map into \(Y\).

Indeed its growth is at most \(R^{d+1}\) by regular mapping. A vertex-transitive model would be quasi-isometric to a torsion-free finitely generated nilpotent group by [PT](../dcet2/placement_transitive.md), with growth degree at most \(d+1\). The original quotient transfers to a large-scale Lipschitz quotient on that group by choosing quasi-isometries and coarse inverses as in [RL](regular_lifts.md). The induced map of Carnot cones is a Lipschitz quotient, hence by the differentiation argument of RL §5 the first layer has dimension at least \(d\). A nonabelian group would already have degree at least \(d+2\). Thus the group is free abelian of rank \(d\) or \(d+1\). In either case restriction to the first \(d\) coordinates would give a regular map \(\mathbb Z^d\to Y\), contradicting [PD](../dcet2/placement_degree.md) since the Hirsch lengths agree and the growth degrees differ. This proof also rules out any pointed limit of such incidences that is quasi-isometric to a vertex-transitive graph, since both maps and their uniform bounds pass to the limit by recentering in \(\mathbb Z^d,Y\). For instance the incidences cannot contain arbitrarily large rooted balls isomorphic to expanding balls of a fixed transitive graph. The marks on those balls need not be equivariant.

This gives a second obstruction to simple incidence models at the first nonabelian critical degree. The first-band four-torus admits full words over the degree-six Heisenberg product via NA, and over one-ended degree-five examples via NY+. At degree five the Heisenberg product cannot support a quasi-transitive **incidence graph**, or even a normal covering of its label lattice one-skeleton by such incidences. Restricting only the physical support to be transitive leaves the distinction explained in Section 6.



## 9. What a failure of relative-index comparability must look like

Retain a pointed limit from Section 7 with at most \(b\) label-preserving orbits per label and one infinite unit-cube component. Omit (PF8). Give the automorphism group the additive coset size \(\mu\) of Section 7 normalized at \(a\) inside this component. Then either of the following alternatives is necessary.

1. For each sufficiently large \(l\), the states with \(\mu(G_x)\le C l^{-1/E}\) are coarsely dense, with covering radius allowed to depend on \(l\).
2. For every choice of a state \(v_p\) over each \(p\in B(\pi(a),r)\) reachable from \(a\) in at most \(r\) steps,
\[
           r^{-d}\sum_{p\in B(\pi(a),r)}
                              \frac{1}{\mu(G_{v_p})}\longrightarrow 0
\]
as \(r\to\infty\), uniformly over such choices. In particular, for any fixed \(D\), the fraction of labels in this ball having even one such representative with \(\mu(G_{v_p})\le D\) tends to zero.

**Proof.** The orbit graph constructed inside the infinite unit-cube component has polynomial growth even without (PF8), since its radius-\(r\) ball maps into an incidence ball of radius \((2L_0+1)r\). Thus the same application of Trofimov yields an element \(g\) escaping under both signs of its powers. If \(\mu(G_U)\) is bounded above uniformly over finite box components, use PF1 inside the finite components supplied near every state by NC. The largest single orbit over a label in such a component has size \(\ge c l^{1/E}/b\). For any \(x\) in that orbit,
\(\mu(G_U)\ge c l^{1/E}\mu(G_x)/b\). Every vertex of this finite component is within uniformly bounded incidence distance of the original state for fixed \(l\), by the bounded-diameter conclusion of NC. This proves the first alternative.

Otherwise the disjoint-coset argument of Section 7 gives
\[
              \liminf_{r\to\infty}\frac{\mu(F_r)}r
                    \ge\frac{\mu(G_U)}{L(g)}
\]
for every such finite component, hence the left side is infinite. Since \(F_r v_p\) has cardinality at least \(\mu(F_r)/\mu(G_{v_p})\), counting the disjoint sets \(F_r v_p\subset B_A(a,2r)\) gives
\[
         \sum_{p\in B(\pi(a),r)} \mu(G_{v_p})^{-1}
                              \le C r^{d+1}/\mu(F_r)=o(r^d).
\]
This proves the second alternative and the conclusion. \(\square\)



## 10. A short placement clarification

In [the local ball criterion PLVX](power_local.md), the lower bound used in proving (PL6) includes the one possible loss in axial length noted in the paragraph following the displayed bound. For a single formula valid at every radius the lower bound on original vertices should read
\[
          c(1+\min\{h,P\})(1+\min\{P,u(t)\})^n .
\]
Indeed select \(p=\min\{\lfloor h/4\rfloor,\lfloor P/(10(n+1)K_1)\rfloor\}\) throughout. When \(t\ge p\) the interval to the left works. When \(t<p\) take \([0,p]\), with width at least a fixed fraction of \(h\) and coordinate loss at most \(p+1\). This gives exactly the stated axial ratio loss \(O(1+P/h)\) relative to the upper count with \(hB\), and the exponent \(n+1\) in (PL6) is unchanged.
