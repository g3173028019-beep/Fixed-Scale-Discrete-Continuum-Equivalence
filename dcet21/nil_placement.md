# NY+. Growth, Euclidean placement and exact visible rank vary independently

## 1. The simultaneous classification

Take infinite connected graphs of bounded degree with uniform two-sided ball counts
\[
            c R^Q\le |B(y,R)|\le C R^Q,\qquad R\ge1 ,
\]
where \(Q\ge2\) is an integer. Let \(e(Y)\) be the least separated Euclidean placement dimension with bounded jumps. Let \(k(Y)\) be the largest positive flat visible rank admissible over \(Y\), or zero for none, in the common infinite-time question of [NY](nil_spectrum.md). The word “over” asks for a regular map of the actual union support into \(Y\), with the usual exact band and word requirements. We obtain the same classification when actual support quasi-isometric to \(Y\) is required.

**Theorem NY+.** At every such \(Q\), the possible pairs are precisely
\[
              (e(Y),k(Y))\in\{Q,Q+1\}\times\{0,\ldots,Q-1\}.
                                                               \tag{NY2}
\]
Every pair occurs on a one-ended graph. For each of our examples both meanings of the maximum \(k\) give the same answer. Whenever \(1\le d\le k\), all flat quotient bands of visible rank \(d\) admit realizations on a finite blow-up of a graph power of the example, on every compact positive time interval with commuting positive semidefinite steps, full cutoffs, a positive probability floor and any fixed positive spacing. When \(d>k\) even a regular map of the support to this graph is impossible in the specified time regime. The excluded ranks with \(Q<d+2\) fail already at one step.

In particular for the all-order first square four-torus band, there are two one-ended, uniformly fifth-power-growth realizations whose intrinsic placement minima are five and six. Both work already on any compact positive time interval with a common model. The second support class has no need for extra volume growth at the critical power five. This concerns one-ended supports without transitivity. The case of a **nonabelian transitive** representative at that power remains separate.

Necessity of the alternatives for \(e\) follows by [P](../dcet2/placement.md) and packing. The range for \(k\), and the examples with \(e=Q\), follow from NY. The new point is to force \(e=Q+1\) without changing the two-sided counts or disrupting the spatial organization required by the realizations. A tree with branches dense on every arc supplies this obstruction.

**Single-step update.** The later [local boundary theorem NB](nil_single.md) proves the exact thresholds on the NY and NY+ examples already at any one positive time, for arbitrary complete flat quotient bands and every \(Q\). Its proof bypasses the global volume hypothesis of NQ. The examples consequently have the same thresholds at every nonempty list of times contained in a compact positive interval.

## 2. Finite trees approximating a continuum of length dimension one

Construct a compact metric tree \(T\) as follows. Start with a closed interval of length one, called the first segment. In succession attach one new segment by one endpoint at a dyadic interior point of a previously introduced segment, never repeating an attachment point. Require that these points be dense in every segment. This can be done by visiting, in a fair order, all pairs consisting of an already introduced segment and an open subinterval of it with dyadic endpoints, choosing a fresh dyadic point there. At each stage subdivide the old tree at the attaching point. Choose the length \(\ell_i\) of the appended segment to be an integral power of two, less than a quarter of the preceding length, less than either piece of the split edge, and small enough that the attaching distance from the initial endpoint of its parent segment is a multiple of \(\ell_i\). Use the intrinsic path metric and take the metric completion.

The partial trees are isometric subtrees and retract onto earlier ones by collapsing new segments. The total length of the tail after stage \(i\) is \(O(\ell_{i+1})\). Thus the completion is compact. It is a real tree. For instance the finite trees satisfy the four-point inequality for tree metrics, so the same is true on the completion. Geodesic intervals exist there by taking limits of the constant-speed geodesics between approximating endpoints, using compactness and the uniform speed bound. Uniqueness follows from the four-point inequality applied to the endpoints and two proposed points at the same distance from the first one. The original countable list of attachment points is dense in \(T\) and consists of trivalent points. Their three incident arms persist on every sufficiently small ball about them, since every attachment introduced only a single new direction at a fresh point. Later attachments cannot create another direction at any old branch point. A sufficiently small neighborhood of such a point therefore contains three disjoint open arms, each approaching that point.

The natural length on the segments is Ahlfors one-regular. To see the upper bound for a radius \(r<1\), take the last finite tree with appended lengths \(>r\), including the initial segment. Every edge in its subdivision has length greater than \(r\) by construction. A radius-\(r\) ball on that tree meets a bounded number of edge pieces of length at most \(2r\), since it can contain at most two distinct vertices of the subdivision by the tree distance and all degrees are at most three. Projection of a ball onto the earlier tree is contained in a ball of the same radius there. The remaining segments have total length at most \(4r/3\), proving the upper bound. A ball of radius at most \(1/2\) centered in a partial tree contains a segment of length that radius, by the original diameter bound. Approximating any center gives a lower bound by a fixed multiple. The residual set outside the countable union of segments has zero \(\mathcal H^1\) measure, since it can be covered by the descendant trees at the first omitted attachments, whose diameters sum to at most the length of the omitted tail. More explicitly group all later segments into subtrees according to the first omitted segment along their path from the original interval. Their closures cover the residual points, as any point at positive distance from the partial tree is reached through one of the finitely many subtrees with diameter at least half that distance. The same cover proves the zero-measure assertion. Length and \(\mathcal H^1\) consequently agree.

For dyadic \(s\ge1\) keep the initial segment and all appended segments with \(\ell_i\ge 1/s\), rescale distances by \(s\), and subdivide every edge into unit edges. All lengths are integral by the dyadic choices. Denote the resulting finite tree by \(T_s\). It has between \(s\) and \(4s/3\) edges and degree at most three. Its balls have
\[
                  |B_{T_s}(y,r)|\asymp 1+\min(r,s)               \tag{NY3}
\]
uniformly over \(y\). For the upper bound use the length estimate for the continuous tree, assigning to each vertex a segment of length \(1/3\) into a neighboring edge. Such segments have disjoint interiors. The lower bound uses a path to a far endpoint, or the same estimate stopped at radius \(s/2\). The rescaled vertex sets \(T_s/s\) converge in Hausdorff distance to \(T\) in the common space \(T\).

There is a surjective path \(b_s:\{0,\ldots,4s\}\to T_s\) with consecutive distances at most one, bounded point multiplicities, and \(b_s(0)\) a fixed end of the original segment. Traverse every edge in both directions by the depth-first tour. Its length is between \(2s\) and \(8s/3\), and each vertex occurs at most four times by the degree bound. Repeat individual visits at most twice each to achieve the exact desired list size.



## 3. A codimension-zero nonplacement lemma

**Lemma NY3.** There is no regular map of the boxes \(T_s\times\{0,\ldots,s\}^{Q-1}\) into \(\mathbb Z^Q\) with common bounds on jumps and point fibers along an unbounded sequence of dyadic \(s\)'s. The same is true for uniform upper occupancy on unit balls of \(\mathbb R^Q\).

Suppose such maps exist. Rescale distances by \(s^{-1}\) on both sides and translate the images of one basepoint to zero. The domains converge as subsets in
\[
                  Z=T\times[0,1]^{Q-1}
\]
with the sum metric, which we fix. Taking a subsequence on a countable dense set gives a Lipschitz limiting map \(F:Z\to\mathbb R^Q\). The finite maps converge uniformly along corresponding domain points, by a finite net at each accuracy. The measure \(\mu\) given by length times Lebesgue measure is Ahlfors \(Q\)-regular on \(Z\).

The limit has an integer bound \(M\) on all its point fiber sizes. Indeed, if distinct preimages of a point form a finite list of pairwise distances \(>3r>0\), for sufficiently large \(s\) the corresponding disjoint graph balls of radius \(rs\) contain at least \(c(rs)^Q\) vertices each by (NY3) and the ordinary box count. Their images are all inside one radius-\(Crs\) Euclidean ball, with common unit occupancy bound. Packing bounds the length of the list by a constant independent of \(r\) (use \(r\le 1/10\)). Also
\[
                 \mu\big(F^{-1}(B(y,r))\big)\le C_1 r^Q .        \tag{NY4}
\]
For example use the same disjoint-ball estimate on an \(r\)-separated subset of the preimage in this formula. The resulting bounded number of balls of radius \(r\) cover it, proving (NY4).

### Directional slices

On every original segment times the open cube, \(F\) is an ordinary Euclidean Lipschitz map of dimension \(Q\). Its derivative exists almost everywhere by [Rademacher's theorem](https://abel.math.harvard.edu/archive/212b_spring_05/handouts/Rademacher.pdf) and has full rank almost everywhere. For the last assertion, at a singular derivative a small Euclidean ball of radius \(r\) in this rectangle would map within \(o(r)\) of the image of the linearization. For any fixed small \(\epsilon>0\), cover that image by \(O(\epsilon^{-(Q-1)})\) balls of radius \(\epsilon r\). By (NY4) the rectangle piece has \(\mu\)-measure \(O(\epsilon r^Q)\), contradicting its Euclidean volume for small \(\epsilon\).

Choose a unit vector \(v\) in the target such that orthogonal projection \(P\) along \(v\) to \(\mathbb R^{Q-1}\) makes the derivative in the cube directions invertible at almost every point of all these rectangles. For each nonsingular derivative the bad \(v\)'s lie in a proper hyperplane. Fubini over the countable rectangles gives the choice. Write \(H=PF\) and \(h=\langle F,v\rangle\).

For almost all \(z\in\mathbb R^{Q-1}\) the following two properties hold.

1. For every original attachment point \(t\), the fiber \(\{x\in[0,1]^{Q-1}:H(t,x)=z\}\) is finite. Use covers of that cube by \(O(\eta^{-(Q-1)})\) balls of radius \(\eta\). Integrate the number of covering balls whose center images lie within \(C\eta\) of \(z\). The uniform integral bound and Fatou's lemma as \(\eta\to0\) give the fiber bound almost everywhere. Take the countable intersection.
2. For **every** \(t\in T\), the height set
\[
                  \{h(t,x):H(t,x)=z\}
\]
has zero one-dimensional Lebesgue measure. To prove the simultaneous assertion, \(H^{-1}(z)\) has finite \(\mathcal H^1\) for almost every \(z\), using the same covering and integration argument on the whole \(Q\)-regular space with the extra factor \(\eta\). Moreover its intersection with any fixed \(\mathcal H^Q\)-null set is \(\mathcal H^1\)-null for almost every \(z\), by covers with \(\sum_i r_i^Q\to0\) and the same estimate. Discard the null set outside the interiors of the countable segment rectangles, and the exceptional derivative sets there. On each remaining rectangle with longitudinal coordinate \(t\), the map
\[
                               (t,x)\longmapsto (t,H(t,x))
\]
has nonsingular derivative everywhere on the retained subset. This subset is a countable union of pieces on each of which that map is injective. Indeed at a point with invertible derivative the local lower difference bound holds from that point with some positive constant and radius. Classify by rational lower bounds for both, then subdivide into small-diameter pieces. Thus above any prescribed pair \((t,z)\) there are at most countably many retained points. The discarded part of \(H^{-1}(z)\) is already \(\mathcal H^1\)-null for the good \(z\)'s. Applying the Lipschitz height function proves property 2. Here the product null sets have zero \(\mathcal H^Q\) by Ahlfors regularity, or by products of the null-set covers with cubes at the corresponding scales.

Take a point on a segment rectangle where \(D_xH\) is invertible. At this fixed tree parameter there is a small open ball \(D\) in the interior of the Euclidean cube such that \(H(t,\cdot)\) has nonzero Brouwer degree on \(D\) at every \(z\) in an open target ball. Indeed on the boundary of \(D\) the map is approximated by the invertible linearization with error smaller than half of its lower expansion times the radius. Straight-line homotopy gives a degree \(+1\) or \(-1\). Choose such a \(z\) also satisfying properties 1–2. Boundary avoidance and the nonzero degree persist on a nonempty open connected neighborhood of the tree parameter, by continuity. Only homotopy invariance, excision, additivity over disjoint preimage neighborhoods and the existence property of ordinary [Brouwer degree](https://encyclopediaofmath.org/wiki/Brouwer_degree) are used below.



### Degree and the height fibers

Fix the chosen \(D,z\). Call an open connected tree patch \(U\) and a bounded open height interval \(I\) usable if \(H(t,\cdot)\) avoids \(z\) on the boundary of \(D\) throughout \(U\), no point of its \(z\)-fiber in \(\overline D\) has height on \(\partial I\), and the total degree of the part of that fiber in \(I\) is nonzero. This last degree means the degree on the open subset of \(D\) of points whose height lies inside \(I\). It is locally constant in \(t\) under the stated avoidance conditions. Indeed at a fixed \(t\), enclose the compact portion of the fiber in a relatively compact open subset of \(D\) with all heights in \(I\), disjoint in closure from the rest of the fiber. The same domain detects precisely the desired part for nearby parameters by compactness and continuity. The degree is unchanged there by homotopy. Thus nonzero at one point suffices on a connected patch. There is at least one usable pair by choosing an interval containing all heights and the patch above.

For each usable pair the multiplicity of the map \((t,x)\mapsto h(t,x)\) on its restricted fiber
\[
       t\in U,\qquad x\in D,\qquad H(t,x)=z,\qquad h(t,x)\in I
\]
is bounded by \(M\), since \(F\) has that bound. Choose a usable pair with the smallest such positive integer cap \(m\).

Fix the lower endpoint \(l\) of \(I\). The cumulative degree at any cut \(h\in I\) avoiding the fiber heights is the total degree on the part of \(D\) with heights in \((l,h)\). As long as both endpoint heights stay avoided, this degree is locally constant in the tree parameter. Along a tree arc, different values of this degree at the two ends force the cut height to be attained on the arc. The same statements hold on a smaller usable pair.

Now choose an original attachment point \(t_*\in U\) and a height \(h_*\in I\) of nonzero summed local degree at \(t_*\). Isolate \(h_*\) by an interval \(I_*\) whose closure lies in \(I\) and contains no other height in the restricted fiber at \(t_*\). Shrink a tree ball about \(t_*\) to have the avoidance conditions at the ends of \(I_*\). Its restricted degree inside \(I_*\) stays nonzero. In each of three different open arms of that ball choose an original attachment point for which the fiber avoids \(h_*\), possible by finite multiplicity. At that point the cumulative degree in \(I_*\) just below and just above \(h_*\) is the same number, while at \(t_*\) these numbers differ. Thus on at least one side the entire sufficiently short one-sided open height interval at \(h_*\) is attained on that arm by the arc argument. Two different arms therefore have a common open interval \(I_0\subset I_*\) of attained heights.

To get a smaller usable pair one needs a **degree contribution**, not merely an attained height. Fix one of these two arms and choose a cut \(h_0\in I_0\). The cumulative degree changes along the arm from \(t_*\) to its chosen attachment point on the selected side. The interval \(I_0\) can be chosen so this holds for **every** cut in \(I_0\), and so both endpoint fibers avoid \(I_0\). Suppose no new usable pair could be found with height interval compactly contained in \(I_0\) and tree patch inside that arm. At any interior point \(t\) of the arc, the degree at cuts avoiding the fiber heights in \(I_0\) is independent of the cut. Otherwise two cuts avoiding the compact fiber would furnish a nonzero degree between them and hence such a usable pair by continuity. There is always an avoiding cut by property 2. The common cumulative value is then locally constant along the arc, by choosing at each parameter any one avoiding cut and using the same cut nearby. At its endpoints the same argument applies since both avoid the whole interval. This contradicts the change along the arc. A new usable pair therefore exists. Its cap is at most \(m-1\) since each attained height there has at least one preimage on the other arm of the original pair. This contradicts minimality, proving Lemma NY3. \(\square\)

The simultaneous avoidance in property 2 is essential to that argument. Finiteness of projected fibers at countably many selected tree points alone would not justify arbitrary cuts along the connecting arcs.

## 4. Replacing one coordinate in the positive examples

For \(1\le k\le Q-1\) take the joined cubes (NY1) of [NY](nil_spectrum.md). In each \(C_s\) replace the coordinate \(b\in[0,4s]\) by \(T_s\), retaining the other interval coordinates as before and using Cartesian product edges. Use \(b_s(0)\) from Section 2 at both portals. The graph is connected, one-ended and of bounded degree. Its lower ball bound is the same as for NY using (NY3) and the other \(Q-1\) dimensions, and the path to a later cube has unchanged linear cost up to a constant depending only on \(Q\).

For the upper bound, a ball of radius \(R\ge1\) meets cubes of side \(\le4R\) in at most \(C_Q R^Q\) vertices by geometric summation. It can meet at most two cubes of scale \(s>R\), since traversing any such cube costs at least \(4s\) in the unchanged longitudinal coordinate \(a\). Inside a cube, intersections with the ball have intrinsic diameter at most \(2R\). Indeed the whole graph retracts onto that cube by sending each earlier cube to its entrance portal and each later cube to its exit portal, retaining and clipping each \(z_i\) into \([0,4s]\). This is 1-Lipschitz on graph edges including joining edges. Estimate (NY3) now gives the upper bound. Each modified cube contains the product in Lemma NY3. Thus \(e>Q\), and [P](../dcet2/placement.md) gives equality \(e=Q+1\).

The map from the original joined cubes to these cubes replacing \(b\) by \(b_s(b)\) in each \(C_s\) is onto, 1-Lipschitz and of uniformly bounded point multiplicity by the bounded traversal counts. Choose an arbitrary right inverse on the new cubes. For a trajectory in (NA1), take the right inverse only at the starting point, then postcompose the original trajectory by the forward map. Its time-zero value is precisely the new starting point. The forward map controls jumps, and its bounded point multiplicity preserves bounded overlap of the images at each location. The right inverse need not itself be Lipschitz. This gives the same positive realizations as in NY. The portals are unchanged, so the negative cut bound is identical as well.



## 5. The zero threshold

For \(k=0\) use the ray with dyadic finite cones in Section 4 of NY. At address \(l\ge1\) of scale \(s=s(l)\), attach in addition a copy of
\[
                         T_s\times[0,s]_{\mathbb Z}^{Q-1}
\]
by a single edge from the same address to a fixed vertex of this product. These blocks are all finite, have diameter \(O_Q(s)\), size \(O_Q(s^Q)\) and the same uniform ball bounds as the modified cubes up to their own scale. They force \(e\ge Q+1\) by Lemma NY3. They do not create another end.

For a ball of radius \(R\) centered on the ray, the total contribution from added blocks of scales \(s\le R\) is at most
\[
                  C_Q\sum_{s\le R,\ s\ {\rm dyadic}}
                               (1+2R/s)s^Q\ \le\ C'_Q R^Q .
\]
Only boundedly many higher blocks can meet this ball since their addresses are multiples of the least dyadic integer greater than \(R\). Their internal bounds suffice. A ball centered off the ray is contained in its own block or cone together with a radius-\(R\) ball about its ray address, giving the same upper estimate. The original lower bound persists off the added blocks, and from a center in an added block use the internal lower estimate for \(R=O_Q(s)\), then reach its ray address with at least half the radius left for larger \(R\). These estimates give \(e=Q+1\) by P.

The zero-rank obstruction of NY is unchanged. Assign the whole new block its attaching address. In each window of addresses of radius \(r\) centered at \((4n+2)r\), the number of accessible vertices remains \(O_Q(r^Q)\) by the same sum, since no scale exceeds \(2r\). Passage along the ray must still go through its actual addresses. The disjoint time-window argument excludes every nonconstant rank. This proves NY+. \(\square\)

## 6. Same volume, same rank, different placement

For the first four-torus band fix \(Q=5\) and \(k=4\). Both the original and the modified joined cubes support the comparison, with all balls of the actual support uniformly of order \(R^5\). Taking fixed graph powers and bounded duplication preserves this comparison and preserves the least separated dimension by quasi-isometry. The original class has that dimension five and the modified one has dimension six. This settles the equal-growth example at the smallest possible **integer** degree for nontransitive supports, including an arbitrary positive separation and the full compact-interval records. The transitive cases of [PT2](../dcet2/placement_transitive.md) and the open nonabelian degree-five transitive question have a different symmetry requirement.
