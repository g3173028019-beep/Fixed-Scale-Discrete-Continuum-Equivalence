# Critical torus placement forces arbitrarily many independent cancellations at the same leading labels

Fix \(d\ge1\) and \(m=3d+1\). In the first square four-torus problem \(m=13\). Consider a putative critical placement, with uniformly bounded jumps and uniformly bounded occupancy of unit Euclidean balls. Work in any local Laurent presentation of the exact positive words. No bound on coefficients, chart condition numbers, support widths or the number of monomials per site will be used.

**Theorem TC.** For every fixed integer \(k\ge2\), every sufficiently large physical cube of side \(R\) centered at a nonzero row contains \(k\) mutually separated physical regions \(B_1,\ldots,B_k\), at distances at least \(c_k R\) from one another, and at least \(c_kR^m\) distinct group labels \(g\) with the following property. In each region there is a linear combination \(u_{jg}\) of its rows with greatest monomial \(g\) and leading coefficient one. **All** the \(u_{jg}\), including the \(k\) using each common label, are linearly independent together. The regions may be taken to be Euclidean balls, and their radii can be required to be at least \(c_kR\).

Thus the \(k-1\) differences \(u_{jg}-u_{1g}\) for each label lose their leading monomial but remain jointly independent over all the labels and all \(2\le j\le k\). The statement applies to every choice of the monomial order allowed below. The regions and selected lists can depend on the choice. In particular the conclusions do not follow by interpreting a pivot label as the value of an individual row.

The constants can depend on the fixed packing and jump bounds, on \(d\) and on \(k\). The proof also gives two tests on the large-scale arrangement of labels.

* On a subball of radius comparable to \(R\), at least \(cR^m\) pivots cannot be produced within **any** subset of that subball of diameter \(cR\) or less. These pivots can all be chosen among translates of a single locally witnessed pivot.
* For any fixed \(k\), almost every pivot incidence in a sufficiently fine spatial grid has \(k\) separated witnesses, counted with spatial multiplicity as specified in Section 6. This does not require that most labels of the whole cube have even one small witness.

For the critical torus these are necessary conditions. The argument leaves open a realization with arbitrarily many such cancellations.

## 1. From exact propagation to finite sets

Use the integer group \(\Gamma\) in [CE](../equivalence_20261227b/compact_equality.md), with real completion \(G\),
\[
 (b,v,w)(b',v',w')=(b+b',v+v',w+w'+b'v),\qquad
 s_\nu=(1,\nu,\nu),\qquad \nu\in\{0,\pm e_1,\ldots,\pm e_d\}.
\]
Its right-invariant Carnot distance \(\rho\) has norm comparable to \(|b|+|v|+\sqrt{|w|}\), and its dilations \(\delta_a\) multiply \(b,v\) by \(a\) and \(w\) by \(a^2\). Lebesgue measure is Haar measure, with ball volumes proportional to the \(m\)-th power of the radius. We use three elementary properties from CE.

1. The word metric of the symmetric generators \(s_\nu^{\pm1}\), with increments on the left, is comparable to \(\rho\) on the lattice. Indeed \(s_\nu s_0^{-1}\) gives the angular generator, and rectangles with one angular and one time side supply the central displacements with cost \(O(\sqrt{|w|}+1)\). Each generator has bounded Carnot norm.
2. For sufficiently small fixed \(\kappa>0\), every integer element in the open cone
\[
 \mathcal C=\{(b,v,w):b>0,\ |v|_1<\kappa b,\ |w|_\infty<\kappa b^2\}
\]
of sufficiently large time \(b\) is a forward product of precisely \(b\) letters, by [CE5](../equivalence_20261227b/compact_equality.md). Put \(g\prec h\) if \(hg^{-1}\in\mathcal C\).
3. Every two points of \(G\) at distance \(r>0\) have a common future containing a ball of radius \(c r\) within distance \(C r\) of both. Normalize one point to the identity by right translation and the distance to one by dilation. A sufficiently long positive pure time element and a small neighborhood of it work uniformly by compactness.

At each physical site \(y\) let \(a_y\) be a finite formal vector over any field, indexed by \(\Gamma\). Left multiplication by a letter sends a monomial \(g\) to a nonzero scalar multiple of \(s_\nu g\). Use any total order preserved by these left translations, for instance the lexicographic order of \(b,v,w\). Assume each translated row belongs to the span of rows at physical distance at most \(J\) from the original site. Only equations away from the outer face of the tested cube are needed. Increase \(J\) to at least one. Write
\[
 V(A)=\operatorname{span}\{a_y:y\in A\},\qquad
 L(A)=\{\operatorname{lead}(u):0\ne u\in V(A)\},\qquad r(A)=|L(A)|.
\]
Here a physical region denotes the sites in it. For its closed \(t\)-neighborhood use \(A^{+t}\). Echelon reduction on the finite union of monomial supports gives
\[
 r(A)=\dim V(A)\le \#A,\quad
 A\subset B\ \Longrightarrow\ L(A)\subset L(B),\quad
 s_\nu L(A)\subset L(A^{+J}).                                      \tag{TC1}
\]
Products of letters obey the same rule with the sum of their distances. In particular a nonzero row a fixed fraction of \(R\) inside a region containing a ball of radius comparable to \(R\) about it yields \(r\gtrsim R^m\) there. Just take its leading label and all sufficiently short distinct forward increments in the cone.

Every compact-error comparison at the critical dimension supplies these systems. [KF](../dimensions_20261227/kernel_freedom.md) yields a pointed enlargement with a surviving row at the origin. Localization and a scalar functional as in [PV](../equivalence_20261227b/focus_pivots.md), followed by clearing a common right denominator on a finite region, supply such formal vectors. The single faithful presentations of [FD](../equivalence_20261227b/focus_torus_algebra_denominator.md) also work. The proof applies directly over the resulting scalar field. Thus taking a pointed enlargement does not require any passage to a standard part of the coefficients. For any fixed finite test the resulting independences also certify independences before localization. The order and leading labels themselves refer to the chart.

## 2. Compactness of the actual pivot sets

Let \(R_i\to\infty\) and rescale the physical cube to \(Q=(-1,1)^m\), absorbing a fixed factor two in the radius. For any fixed Euclidean ball \(B\) with rational center and radius and closure in \(Q\), let
\[
                 P_i(B)=L(R_i B)\,q_i^{-1}
\]
where \(q_i\) are arbitrary lattice elements common to all the tests at index \(i\). Physical origins are suppressed. The translation on the right is just a relabeling after taking leading exponents. The inclusion (TC1) persists. For every lattice element \(s\),
\[
 |sP_i(B)\mathbin{\triangle} P_i(B)|
                  \le C_B R_i^{m-1}\rho(s,1).                      \tag{TC2}
\]
For one forward letter, only the sites in an outer physical shell of bounded thickness can increase the pivot cardinality, by (TC1) and the dimension increment bound. Packing gives \(O_B(R_i^{m-1})\) such sites. The two sets before taking the difference have equal size. Inverse letters have the same symmetric difference size, and telescoping along a symmetric word proves the estimate for general \(s\). This use of inverse translations needs no physical inverse operator.

Replace the points of \(\delta_{1/R_i}P_i(B)\) by their half-open lattice cells of volume \(R_i^{-m}\) in the displayed Euclidean group coordinates. The mesh lengths are \(R_i^{-1}\) on \(b,v\) and \(R_i^{-2}\) on \(w\). After taking a single subsequence, the indicators converge locally in \(L^1(G)\) and almost everywhere for all these rational balls. Denote the resulting measurable sets by \(F_B\).

Here are details of the compactness assertion. Use the atomic measures with weight \(R_i^{-m}\) at each scaled point, and take local vague limits on an exhaustion by compact sets. The full lattice measures converge to Haar measure by elementary Riemann sums, so the limits have densities between zero and one. For \(\delta>0\) take a nonnegative continuous kernel \(\psi_\delta\) of integral one supported in the Carnot ball of radius \(\delta\). At a lattice label \(g\) smooth its indicator by
\[
 b_i(g)=R_i^{-m}\sum_\ell \psi_\delta(\delta_{1/R_i}(g\ell^{-1}))
                                       \mathbf1_{P_i(B)}(\ell).
\]
Substitution \(s=g\ell^{-1}\), (TC2), and the Riemann sum for \(\psi_\delta\) give
\[
 R_i^{-m}\sum_g|b_i(g)-\mathbf1_{P_i(B)}(g)|\le C_B\delta+o_\delta(1),
\]
where the last term tends to zero for fixed \(\delta\). The total scaled mass is bounded by physical packing. On compacts the smoothed functions, extended by their cell values, converge uniformly to the convolution of the limiting measure with this kernel. Indeed the kernel sections have a common compact support on a compact set of arguments and a finite uniform approximation net there. Cell diameters on compacts tend to zero. Taking \(\delta\) small proves the \(L^1_{\rm loc}\) Cauchy condition. Countable extraction gives the claimed almost everywhere convergence on a single conull set \(G_*\).

Consequently for points of \(G_*\) we have the following simultaneous, pointwise implications.
\[
 \begin{split}
  B\subset B',\quad g\in F_B&\ \Longrightarrow\ g\in F_{B'},\\
  g\prec h,\quad g\in F_B,\quad
  \overline B^{+J b(hg^{-1})}\subset B'&\ \Longrightarrow\ h\in F_{B'} .
 \end{split}                                                       \tag{TC3}
\]
In the second line take the lattice cells containing the fixed \(g,h\). Their relative displacement after scaling tends to \(hg^{-1}\), hence lies in the strict forward cone. Its unscaled time tends to infinity and its physical reach fits in the specified open ball by the strict margin. Apply (TC1) to that product. Also
\[
                              |F_B|\le C\,(\operatorname{rad} B)^m   \tag{TC4}
\]
by packing, first on bounded label sets and then by exhaustion.

The following tightness observation is useful when the chart has no support bound. For any fixed inner cube \(Q'\Subset Q\), all the labels in \(L(R_i Q')\) lie in at most \(M\) right-metric balls of radius \(C R_i\). For mutually separated labels take all forward increments of length at most \(c R_i\), where \(c\) fits the available physical margin. They have mutually disjoint translate lists if the original separation is larger than twice the maximal increment norm. Each list has at least \(c'R_i^m\) entries. Their union is contained in \(L(R_i Q)\) by (TC1), so packing bounds the number of lists. This is the covering argument of PV. We can therefore center any one such patch in a fixed compact label region by choosing \(q_i\) at its center.

## 3. A finite number of disjoint witnesses occurs on a null set

For \(g\in G_*\), call a rational ball \(B\) as above a witness if \(g\in F_B\). Define its local witness set
\[
 X(g)=\bigcap_{n\ge1}
     \overline{\ \bigcup\{B:g\in F_B,\ \operatorname{rad}B<1/n\}\ }
                                                    \ \subset\overline Q.
\]
This set may be empty. All intersection tests with open and closed balls are measurable in \(g\), directly from the countable definition and compactness. For example, to test intersection with a closed set use distances tending to zero for balls of radii tending to zero. For an open set use a countable exhaustion by compact subsets.

**Lemma TC-A.** The set of labels \(g\) such that \(X(g)\) meets \(Q\) and the family of witnesses contains only a bounded number of pairwise positively separated balls has Haar measure zero. The bound may depend on \(g\).

Indeed a bound of \(k\) on the size of any such disjoint family implies \(\#X(g)\le k\), by choosing small balls near distinct points. Moreover, every sufficiently small witness has closure meeting \(X(g)\). Otherwise choose such counterexamples with radii tending to zero and centers converging to \(x\in X(g)\). Each closed ball avoids \(x\), so after discarding terms one obtains an infinite pairwise positively separated family. For the selection one uses only that a finite union of the earlier closed balls is at positive distance from \(x\).

If the exceptional set had positive measure, select a positive finite measure subset \(A\) with the following common data.

* Every witness of radius below a fixed \(r_*>0\) has closure meeting \(X(g)\).
* The points of \(X(g)\) lie one each in a fixed finite list of pairwise separated small closed balls. The first ball is strictly inside \(Q\).

The selection uses countably many choices, the measurability above and the countable test for a finite separated family of witnesses. Write \(f(g)\) for the unique point in the first ball. For \(g,h\in A\) with \(g\prec h\) and \(r=\rho(g,h)\) small, take a rational witness at \(g\) of radius \(<r\) lying within distance \(2r\) of \(f(g)\). By (TC3) a rational ball about that neighborhood of radius at most \(C_Jr\) is a witness at \(h\). Here \(b(hg^{-1})\le C r\). For sufficiently small \(r\) this ball has radius below \(r_*\) and its closure misses every other chosen ball. It must meet \(X(h)\) at \(f(h)\), proving
\[
                     |f(g)-f(h)|\le C' r .                         \tag{TC5}
\]
Choose a positive measure subset \(A'\subset A\) with a uniform density threshold at all sufficiently small ball radii. The common future ball in Section 1 then meets \(A\) for any nearby pair \(g,h\in A'\), by taking the permissible complement density less than the fixed volume ratio of that ball. Applying (TC5) twice proves that \(f|_{A'}\) is Lipschitz. Boundedness deals with larger distances.

By the Carnot differentiability argument in [CE, Section 4](../equivalence_20261227b/compact_equality.md), the Euclidean \(m\)-volume of \(f(A')\) is zero. More explicitly one extends the coordinates by the real Lipschitz extension formula. Almost every derivative is a homogeneous group homomorphism into \(\mathbb R^m\), killing the \(d\)-dimensional commutator layer and having image dimension at most \(d+1<m\). On a ball shrinking to a differentiability point the image lies within \(o(r)\) of a lower-dimensional plane in a ball of radius \(O(r)\). The disjoint-ball covering argument in CE gives the asserted zero volume. On the other hand, if \(f(g)\) lies in a small physical ball of radius \(t\), then \(g\in F_{B'}\) for a rational ball \(B'\) of radius at most \(3t\) about it, by (TC3) and the local witness definition. The first chosen ball is strictly interior, so such \(B'\) fit for small \(t\). Covering \(f(A')\) by balls with arbitrarily small sum of \(m\)-th powers of radii and applying (TC4) gives \(|A'|=0\), a contradiction. This proves the lemma.

## 4. Arbitrarily high overlap on separated balls

First we show that the \(k\) regions in TC can be obtained with \(c_kR^m\) common pivots, without the last assertion of joint independence. If no constants worked, there would be a sequence of rescaled systems in which the common count divided by \(R_i^m\) tends to zero for **every fixed** \(k\)-tuple of pairwise positively separated rational balls with closures in \(Q\). Indeed one can require a vanishing lower bound simultaneously on the radii, separation and normalized count along a contrary sequence.

Apply Section 2 to all the boundedly many patches covering the pivots of \(Q'=(-3/4,3/4)^m\), passing to a common subsequence. A fixed tuple has limiting intersection of measure zero in every patch, by local \(L^1\) convergence. Outside one null set, no label in any patch has \(k\) pairwise positively separated witnesses.

Cover \([-1/2,1/2]^m\) by rational balls of radii at most \(1/n\) with closures in \(Q'\), in a fixed bounded number of classes, in each of which the balls are pairwise positively separated. Regular meshes with side a sufficiently small fixed multiple of \(1/n\) and colors given by residues of the mesh indices suffice. For each fixed \(n\), (TC1) gives
\[
            \sum_{B\ \mathrm{in\ cover}} |L(R_iB)|
                 \ \ge\ r(R_i[-1/2,1/2]^m)\ \ge\ cR_i^m .
\]
Every counted label belongs after one of the chosen recentrings to a common compact set. Pass to the limit there and sum over patches. By the color classes the multiplicity at each limiting label in each patch is at most a fixed constant times \(k-1\), independent of \(n\). Thus the measure of the union in the finite disjoint sum of patches is bounded below independently of \(n\). Its limsup has positive measure. Every label of this limsup has a local witness in \(\overline{Q'}\), contradicting Lemma TC-A. This proves the claimed uniform overlap.

## 5. Simultaneous independence despite the overlaps

We pass from this assertion about sets to an assertion about ranks. Work in a physical cube \(H\) of side \(R\) centered at a nonzero row. Its inner part contains at least \(aR^m\) nonzero rows for some \(a>0\) by the forward products. Subdivide \(H\) repeatedly into \(N^m\) equal half-open children per parent. Call a parent of side \(l\) occupied if it has a nonzero site at distance at least \(\delta l\) from its faces. Fix \(\delta>0\) sufficiently small, then \(N\) sufficiently large as specified below. At each of any fixed finite number of generations, the sum of \(l^m\) over occupied parents is at least \(a'R^m\) for large \(R\). Indeed the total site count near those faces is \(O((\delta+1/l)R^m)\) by packing, and a parent contains \(O(l^m)\) sites.

In each occupied parent use the overlap result on a subcube of side \(\delta l\) centered at such a site. This gives balls separated by \(c_k\delta l\) with \(q\ge c_k(\delta l)^m\) common pivots, changing constants if necessary. Choose \(N\) so the diameter of a child is smaller than that separation. The balls meet disjoint families of children. The rank excess
\[
                    E(H')=\sum_{D\text{ child of }H'} r(D)-r(H')
\]
is nonnegative. It is the dimension of the kernel of the summation map on the external direct sum of the child spans. It bounds the kernel dimension of summation on the external direct sum of the \(k\) ball spans. To see this, lift each ball span linearly into its own family of children using any right inverse on its image. These lifts inject the external direct sum and preserve sums.

Summing \(E\) over any finite number of generations telescopes to at most the number \(O(R^m)\) of sites in \(H\). Therefore for some occupied parent in a fixed finite number of generations, \(E<q/2\), since otherwise each generation costs at least a fixed positive multiple of \(R^m\). The side of this parent remains at least a fixed positive multiple of \(R\). In each ball take \(q\) vectors with the specified leading labels, normalized to leading coefficient one. They are independent inside that ball, and the combined list of \(kq\) has rank at least \(kq-E\). Extract a basis and discard every label for which any vector was omitted. At most \(E\) labels are lost. This gives TC. The same argument can replace \(q/2\) by any prescribed positive fraction of \(q\), with adjusted constants.

## 6. Incidences counted with multiplicity

Here is a uniform variant. Partition a fixed inner physical cube \(R Q''\), \(Q''\Subset Q\), into regular grid cells of side \(\tau R\), permitting partial edge cells. Consider incidences \((D,g)\) with \(g\in L(D)\). Call one bad when \(g\) fails to occur in \(k\) balls inside \(RQ\) of radii at least \(\tau R\), pairwise at distance at least \(\tau R\). For fixed \(k\), the number of bad incidences is \(o(R^m)\) as \(\tau\downarrow0\), \(R\to\infty\) and \(\tau R\to\infty\), jointly.

In fact a bad label occurs in at most \(C_m(k-1)\) cells, by enclosing the cells in balls of radii \(C_m'\tau R\) in boundedly many separated color classes. A failure would give a positive normalized number of **distinct** bad labels in some bounded patch of Section 2. The limsup of their cell indicators in that patch has positive Haar measure. Almost every point \(g\) of this limsup has a local witness in \(\overline{Q''}\). Indeed along its successful indices choose cells witnessing those labels, and take a subsequence along which their physical centers converge. Each rational ball about the limit then eventually contains the cells along that subsequence, so \(g\in F_B\). On the other hand, \(k\) positively separated rational witnesses at \(g\) would eventually contradict badness, by almost everywhere convergence of their indicators. This contradicts Lemma TC-A.

## 7. Pivots needing a macroscopic physical support

There is a constant \(\epsilon>0\) such that in every sufficiently large cube centered at a nonzero row some interior ball \(B\) has at least \(\epsilon R^m\) labels in \(L(B)\) absent from the pivot sets of **all** subsets of \(B\) of diameter at most \(\epsilon R\). The labels can be taken among forward translates of one pivot witnessed in a set of diameter at most \(\epsilon R\), with translating words of length \(O(R)\) having the whole required physical propagation neighborhood inside \(B\).

Suppose this fails along scales \(R_i\to\infty\) with \(\epsilon_i\downarrow0\). Thus for any one such small seed and any ball \(B\), fewer than \(\epsilon_iR_i^m\) of the reachable labels meeting the stated neighborhood condition lack a small witness inside \(B\). Recenter the label of the central nonzero row to the identity. Form the compact sets of pairs of a rescaled label and a rescaled physical point in one of its witnessing subsets of diameter at most \(\epsilon_i R_i\). Retain pairs inside a sufficiently large fixed closed group ball and the central closed physical cube of half the side. Pass to a Hausdorff limit \(E\). The origin pair belongs to \(E\).

On a smaller inner region, \(E\) has the forward continuation property
\[
 (g,x)\in E,\quad g\prec h
 \quad\Longrightarrow\quad
 (h,y)\in E\ \text{for some } |y-x|\le J b(hg^{-1})                 \tag{TC6}
\]
for sufficiently small displacements uniformly there. Indeed take approximating small seeds and a physical ball about \(x\) of radius \(Jb(hg^{-1})+\eta\) inside the retained region. In a sufficiently small fixed neighborhood of \(h\) all lattice targets are reached from each such seed, by the strict cone and the margin \(\eta>0\). This gives \(\gtrsim_\eta R_i^m\) targets by lattice counting, so one has a small witness since \(\epsilon_i\to0\). Restrict the neighborhood further and then let \(\eta\downarrow0\), using compactness. Applying this at the origin gives nonempty fibers throughout a fixed small open label cone.

For a small physical ball of radius \(r\) in rescaled coordinates, the labels paired to it in \(E\) are covered by at most \(M\) group balls of radius \(C r\), with uniform constants. Approximate any finite list simultaneously and use (TC1) on a physical ball of radius \(2rR_i\), since each witness has diameter \(o(R_i)\). The covering argument at the end of Section 2 at that radius proves the assertion, staying inside the original cube. Consequently the set of labels paired to a physical ball has Haar measure \(O(r^m)\). Covering the physical region by \(O(r^{-m})\) such balls, integrating the number met by a fiber, and using Fatou's lemma shows that almost every label has a finite fiber. All these tests are measurable by compactness.

Now select a positive-measure family of labels having a branch strictly in the inner region, with the finitely many points of the full fiber separated into fixed small closed balls as in Section 3. For close pairs in the forward cone, (TC6) forces continuation on that branch. The common-future and zero-volume argument of Section 3 gives a contradiction using the physical-ball Haar bound just proved. This proves the assertion, including the common seed condition. The volume upper bound from packing also forces the radius of \(B\) to be at least a fixed positive multiple of \(R\).

The two phenomena proved here can coexist. Many pivots of separate physical regions coincide, and cancellations on their union can generate new pivots. The examples in [EP](../equivalence_20261227b/end_pivots.md) exhibited such behavior under global and surface rank assumptions. In the critical geometry TC and Section 7 force it under the actual local letter equations, even with no control on the size of a coefficient.
