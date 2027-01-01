# Interval review and sharp Lipschitz costs on products

I found no gap in [Theorems I, IA and IF](interval.md). The product formula there admits a stronger interpretation. Its dimension is optimal **among all compatible metrics at the given Lipschitz cap**. In particular a product of nondegenerate finite connected graph maps with both positive and zero entropy factors has the correct HausLip infimum but never attains it.

## 1. Checks of the single-system argument

1. **Admissible cuts and name counting.** In (I3) the open arcs can be chosen in the product before imposing the countably many avoidance conditions. A relation between two different chosen coordinates is nowhere dense even if an iterate has a constant interval, since the target coordinate can be moved independently. The first ambiguous time in a short Bowen block controls all later ambiguous times. A return to the same cut is a local identity, and all other finitely many images have positive distance from the cut set. This justifies the subexponential ambiguity in (I4). In (I5) an earlier visit to a larger neighborhood has no effect. The prefix is counted only until the first hit of the final, shrunken neighborhoods.
2. **Order of the choices.** The coarse name constant is fixed before choosing the horizon \(N\). The neighborhoods shrink only after \(N\), so no uniform estimate in the near-cut radii is assumed. Strict flattening of the finitely many fixed trimmed sets is open. Cutting each edge also handles loops and stars, since the two outer pieces of a loop lie near their common vertex in graph distance. A simultaneous Baire construction gives the same horizons at all discounts. Only lower box dimension follows from that subsequence, which is enough because Hausdorff dimension is bounded above by lower box dimension.
3. **Length.** The finite-length implication in I5 uses that the one-dimensional Hausdorff measure of each singleton vanishes while every nondegenerate connected subarc has measure at least its positive diameter. This makes the distribution coordinate a homeomorphism. The argument does not assert finite length merely from dimension one.
4. **Periodic core at zero entropy.** Equicontinuity gives a compatible undiscounted supremum metric. On the surjective core, a uniformly Cauchy subsequence of iterates implies uniform returns of the differences of the indices, by surjectivity. A nonexpanding map with these returns is an isometry. A compact connected subset of a finite graph has finite boundary. Any two omitted interior points of one edge would isolate the portion between them, unless the entire subset lay in that arc. In the noncircular case the finite collection of sides at vertices of valency other than two is permuted. After an iterate an increasing recurrent interval homeomorphism must be the identity.
5. **Infinite names in IA.** Exterior neighborhoods of the cuts are avoided after a uniform time. For interior neighborhoods, (I7) puts the earlier phase representative inside the periodic core whenever a later hit occurs. Such a hit therefore repeats identically. For a phase with no late visit, the trimmed components are a fixed finite collection of pairwise disjoint compact sets. Their minimum separation and uniformity in the number of periods in (I7) make the component eventually constant with a uniform starting time. This is why the number of infinite coarse names is finite, even though the entrance time into the core itself need not be bounded. This finite bound precedes the scale \(r\).
6. **Irrational circle core.** Equicontinuity on the core gives an invariant full-support nonatomic probability by averaging images under isometries. Uniform upper estimates for masses of small balls pass to the weak limit using open balls, and lower estimates at fixed radius using smaller closed balls. The invariant length coordinate then makes the core dynamics a rotation or reflection. For an irrational rotation the finite boundary cannot contain an entire orbit. Compactness of the core and forward invariance thus give a neighborhood mapped into the core in bounded time. Only finitely many pre-entry iterates need to be controlled. The intrinsic length metric on the circle bounds ambient distance above, even if shorter paths exist outside it.
7. **Finite separators.** In IF the finitely many relatively open pieces off the cut set are also relatively closed there. The interpolation is continuous at each cut, and its range locally lies on finitely many segments independent of the eventual neighborhood radii. This makes the coefficient in the bin count available before choosing the horizon. In the graph-like example the shrinking of all but finitely many edges is used for the grouping argument supplied there.

The zero-entropy criterion in IA concerns nondegenerate finite connected graphs. It should not be extrapolated to all zero-dimensional systems. In [T1](topological.md) a zero-dimensional, zero-entropy system has an attaining metric of Hausdorff dimension zero even when the iterates are not equicontinuous.

## 2. A fiber bound that does not assume a product metric

**Lemma IP.** Let \(\pi:(Z,T)\to(Y,S)\) be a continuous factor between compact metrizable systems. Suppose \(d\) is any compatible metric on \(Z\) with \(\operatorname{Lip}_d(T)\le e^a\), \(a>0\). For every ergodic \(S\)-invariant probability \(\nu\),
\[
 \dim_H(Z,d)\ \ge\
 \frac{h_\nu(S)}{a}
   +\operatorname*{ess\,sup}_{y\sim\nu}
                      \dim_H\big(\pi^{-1}(y),d\big).                \tag{IP1}
\]
Continuity of the projection suffices. There is no assumption that its modulus of continuity has a power bound.

**Proof.** The case of zero base entropy is immediate. Choose \(0<s<h_\nu(S)\). If the essential supremum is positive, choose \(q>0\) strictly below it. On a positive-measure set the fibers have \(q\)-dimensional Hausdorff content at least some \(c>0\). Indeed, content is positive below the dimension. One may compute it by finite open covers of the compact fiber, enlarging arbitrary covering sets by summably small diameter errors. The event that this infimum is below a threshold is open, since each finite open cover of a fiber covers all nearby fibers by compactness. This also gives measurability of the fiber dimension by using rational powers. When the essential supremum is zero take \(q=0\) and content one.

Fix any compatible metric on \(Y\). By the [Brin–Katok local entropy formula, Theorem 3.1](https://mat.univie.ac.at/~bruin/papers/BB.pdf#page=14), one can restrict to a measurable subset \(E\) of positive measure, retaining the content bound, and choose \(\epsilon>0\), \(n_0\) so that
\[
                 \nu(B_n(y,\epsilon))\le e^{-sn}
                      \quad(y\in E,\ n\ge n_0).
\]
Here \(B_n\) is the forward Bowen ball in the base. This follows by taking a countable union over radii decreasing to zero and over initial indices. The theorem applies also to noninvertible continuous maps, and a positive-entropy ergodic probability is nonatomic.

By uniform continuity, \(d\)-distance below \(\delta>0\) projects to base distance below \(\epsilon\). For a compact \(U\subset Z\) of sufficiently small diameter \(r>0\) with \(E\cap\pi U\ne\varnothing\), choose \(y\) in that intersection. Then
\[
          \pi U\subset B_n(y,\epsilon),\qquad
          n=\big\lfloor a^{-1}\log(\delta/r)\big\rfloor ,
\]
because \(e^{aj}r<\delta\) for \(0\le j<n\). Consequently \(\nu(E\cap\pi U)\le C r^{s/a}\), also for \(r=0\) by nonatomicity. Given a fine cover, take closures to obtain compact \(U_l\) without increasing diameters \(r_l\). For each \(y\in E\) the subfamily meeting its fiber must have total \(q\)-cost at least \(c\). Integrating gives
\[
       c\nu(E)\le\sum_l r_l^q \nu(E\cap\pi U_l)
                                     \le C\sum_l r_l^{q+s/a}.
\]
At \(q=0\) each nonempty set costs one. Send the two lower exponents to their targets to obtain (IP1). In particular any uniform lower bound on the Hausdorff dimensions of the fibers adds to \(h_{\rm top}(S)/a\), by the [variational principle](https://www.cambridge.org/core/books/abs/foundations-of-ergodic-theory/variational-principle/B529A8C14D263DC4FAD5654783DCF8C6) and ergodic decomposition.

## 3. Sharp dimension at each Lipschitz cap

**Theorem IP.** Suppose \(T=\prod_{i=1}^m T_i\) on a finite product of nondegenerate finite connected graphs, \(h_i=h_{\rm top}(T_i)<\infty\). More generally each factor may satisfy the finite-separator hypothesis IF. Then for every \(a>0\),
\[
 \boxed{\ \min_{d:\ \operatorname{Lip}_d(T)\le e^a}
           \dim_H(X,d)=\sum_{i=1}^m \max\{1,h_i/a\}.\ }             \tag{IP2}
\]
All compatible metrics are allowed in the minimum.

For the lower bound take an arbitrary subset \(S\subseteq\{1,\ldots,m\}\) of base factors and project onto their product. Each fiber contains a product of \(r=m-|S|\) nondegenerate compact connected spaces, by selecting one nondegenerate component in each remaining factor. Its Hausdorff dimension for the given ambient metric is at least \(r\).

Here is a direct uniform argument for this assertion. In each selected continuum choose two distinct points as negative and positive ends. The two full faces where that coordinate is the chosen negative or positive point are disjoint compacta even with the base coordinates unrestricted. Let \(c>0\) be the minimum of their \(r\) distances in \(d\). On each vertical product the vector of distances to the negative faces, clipped at \(c\), is 1-Lipschitz into \([0,c]^r\) with its maximum metric. It maps the designated faces to the corresponding cube faces. On a cube of arcs it is onto by the multidimensional intermediate value theorem, or by applying Brouwer to the map subtracting the face functions minus an interior target and clamping back to the cube.

The same assertion holds for arbitrary continua. For each small \(\eta>0\), choose in every coordinate a finite \(\eta\)-chain joining the two chosen ends in a fixed initial metric. Such chains exist by connectedness. Evaluate the vector of distances on the product grid of chain indices and extend multilinearly on the abstract grid cube. It has the same face values, so its image is the full cube. On each cell the vertex values differ by \(o(1)\) as \(\eta\to0\), by uniform continuity in the product topology. Every target therefore lies in the compact original image. This proves the dimension bound, in fact a uniform lower \(r\)-content bound \(c^r\). There is no vertical term if \(r=0\).

The product formula for entropy and (IP1) now give
\[
        \dim_H(X,d)\ge m-|S|+\frac1a\sum_{i\in S}h_i .
\]
Maximization over \(S\) yields (IP2)'s lower bound. The upper bound is the common-horizon construction of [I7](interval.md). The simultaneous choice of resolutions is essential there. In general, separate bounds on lower box dimension would not by themselves control the product. Any extra zero-dimensional factors can also be included, replacing their summands by \(h_i/a\). For the upper bound use their [T1 ultrametrics](topological.md), whose upper box estimates hold at every sufficiently fine resolution. For the lower bound keep these factors in every base projection.

## 4. Attainment, including the mixed case

For finite products of **nondegenerate finite connected graph maps** with finite entropies the following is exhaustive.

* **All \(h_i>0\).** Every cap \(0<a\le\min_i h_i\) admits an attaining metric by (IP2). Larger actual log Lipschitz constants cannot attain, since \(\sum_i\max(a,h_i)>\sum_i h_i\).
* **Some \(h_i>0\), some \(h_i=0\).** The infimum is \(\sum_i h_i\), approached as \(a\downarrow0\), and no compatible metric attains it. Indeed finite cost and positive entropy force \(a=\log\operatorname{Lip}_d(T)>0\). Then (IP2) gives cost at least \(\sum_i\max(a,h_i)>\sum_i h_i\).
* **All \(h_i=0\).** Attainment is equivalent to equicontinuity of the product iterates, equivalently equicontinuity in each factor. In this case a compatible nonexpanding metric of dimension \(m\) exists.

For the last assertion necessity follows as in IA because dimension is positive. For sufficiency synchronize the undiscounted Baire choices of IA. In periodic-core factors fix cuts, neighborhoods and the resulting finite bound on infinite names. In irrational-circle-core factors fix the exterior cuts, the finite entry horizon and a combinatorial count independent of the final neighborhood sizes. A pure irrational circle core uses the invariant length metric directly. Thus all constants \(B_i\) in the separate bounds \(B_i/r\) are available **before** choosing \(r\). Choose one \(0<r<1/s\) for which \(\prod_i B_i\le r^{-1/s}\). Shrink the circle-core neighborhoods where needed and perform the strict gap flattenings independently. This gives a dense open union in the finite product of coordinate-change spaces, with a common scale. Intersect over \(s\). The undiscounted maximum metric is compatible and nonexpanding, and has lower box dimension at most \(m\). The vertical product lower bound gives Hausdorff dimension \(m\).

If extra zero-dimensional factors are present, their zero entropies do not obstruct attainment in the positive total entropy case. In the all-zero case with at least one graph factor, equicontinuity is still necessary. For an equicontinuous zero-dimensional factor each clopen partition has only finitely many full forward names, since sufficient initial proximity forces identical names for all time. The associated finite clopen name partitions refine the initial partitions, and \(T\) sends each name class into a single class. Take a nested separating sequence of these partitions and assign decreasing first-disagreement distances so small that the upper box dimension is zero. Explicitly, if the \(j\)-th partition has \(b_j\) atoms, choose the distance \(r_j\) for first differing there with \(r_j<r_{j-1}/2\) and \(\log(1/r_j)\ge j\log(2+b_j)\). At radii in \([r_{j+1},r_j)\), \(b_j\) sets suffice. This gives a nonexpanding ultrametric and preserves the synchronized upper estimate.

The all-zero equicontinuity converse just proved uses the graph structure through IA. The mixed nonattainment and cap lower bounds use only nondegenerate components in the corresponding factors and therefore also apply to the larger finite-separator class.

## 5. Inverting the sharp profile, with no factor labels

For any compact system \(T\) define its intrinsic function of a positive Lipschitz budget by
\[
           Q_T(a)=a\inf_{\operatorname{Lip}_d(T)\le e^a}
                         \dim_H(X,d),\qquad a>0 .
\]
Conjugacies transport compatible metrics isometrically, so this is invariant under arbitrary topological conjugacy. For the products in (IP2), optionally with additional zero-dimensional factors of total entropy \(h_0\),
\[
   Q_T(a)=h_0+\sum_{i=1}^m\max(a,h_i),\qquad
   Q'_{T,+}(a)=\#\{i:h_i\le a\}.                                   \tag{IP3}
\]
Thus \(Q_T\) recovers the entire multiset of the entropies of the nondegenerate factors, including multiplicities and zeros. Its eventual slope gives \(m\), its initial right slope gives the number of zero entropies, and \(\lim_{a\to\infty}(Q_T(a)-ma)=h_0\). A conjugacy need not respect the product coordinates. In particular, if two such product systems are conjugate, their lists of nondegenerate factor entropies coincide up to ordering. Equality of lists is only a necessary condition.

There is also a description through the dimensions of fibers of arbitrary factors. Write \(h_1\ge\cdots\ge h_m\). For \(0\le r\le m\) an integer, take the supremum of entropy over continuous factors \(\pi:(X,T)\to(Y,S)\) for which every fiber has covering dimension at least \(r\). Then
\[
            \max_\pi h_{\rm top}(S)
        =\inf_{a>0}\{Q_T(a)-ar\}
        =h_0+\sum_{i=1}^{m-r}h_i .                                \tag{IP4}
\]
Indeed covering dimension is a lower bound for Hausdorff dimension in every compatible metric. Thus (IP1) gives the upper bound, and minimizing (IP3) gives the displayed value, with endpoint limits allowed. Projecting onto the first \(m-r\) nondegenerate factors and all zero-dimensional factors achieves it.

To check the topological dimension of the omitted product, the argument of Section 3 shows that every continuous map of its selected continua into \([0,1]^r\) with the prescribed opposite face values is onto. If its covering dimension were below \(r\), refine a cover of mesh smaller than the distances between opposite faces to order at most \(r\). Assign to each member a cube vertex respecting every face the member meets. Interpolate by a subordinate partition of unity. The resulting map has the prescribed face values, yet its image lies in a finite union of convex hulls of at most \(r\) vertices, which cannot cover the cube. This proves the required lower dimension. The case \(r=0\) has no restriction.

## 6. The bound holds even on the exceptional set of large fibers

For any continuous factor as above let
\[
             E_r(\pi)=\{y:\dim_{\rm top}\pi^{-1}(y)\ge r\}.
\]
This set need not be invariant. Let \(h^B(S,E)\) denote Bowen's entropy of a subset, defined by covers by variable-length Bowen balls with costs \(e^{-sn}\). For nonempty \(E_r(\pi)\) and any compatible \(d\) with \(\operatorname{Lip}_d(T)\le e^a\),
\[
             h^B(S,E_r(\pi))\le a(\dim_H(X,d)-r).                   \tag{IP5}
\]
For \(r=0\) this follows from the entropy inequality. For \(r>0\), fix \(0<q<r\). The set \(E_r(\pi)\) is contained in a countable union of compact sets \(K_j\) on which the fiber \(q\)-content is at least \(1/j\), by Section 2. If \(0<s<h^B(S,K_j)\), the [compact-set variational principle of Feng and Huang](https://arxiv.org/abs/1012.1103) supplies a probability supported on \(K_j\) whose integrated lower local entropy exceeds \(s\). Invariance is unnecessary. On a positive-measure subset one therefore has the same uniform Bowen-ball upper bound as in Section 2, by choosing a radius and initial index from countable lists. Its small-cover proof gives \(\dim_H(X,d)\ge q+s/a\). Use countable stability of Bowen entropy, immediate from its variable-length covering definition, and let \(q\uparrow r\). This proves (IP5).

In particular, on the products of Section 5 every continuous factor satisfies
\[
            h^B(S,E_r(\pi))\le h_0+\sum_{i=1}^{m-r}h_i
                             \quad(0\le r\le m).                   \tag{IP6}
\]
The bound is attained by the same coordinate projections as in (IP4). Thus allowing even a noninvariant subset of the target carrying large fibers does not increase its maximal Bowen entropy.
