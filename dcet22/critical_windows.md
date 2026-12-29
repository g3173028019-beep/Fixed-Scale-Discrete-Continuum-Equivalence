# KW. Macroscopic central windows and a square-root obstruction with no packet assumptions

## 1. Results for arbitrary finite Laurent charts

Let \(m=3d+1\), \(d\ge1\). Use the local torus Laurent system in [KR](critical_rational.md), initially with **finite** polynomials in the full labels \((b,v,w)\). The formal group law, ignoring nonzero scalar weights, is
\[
           (b,v,w)(a,p,q)=(b+a,v+p,w+q+a v),
                        \qquad s_\nu=(1,\nu,\nu).
\]
Assume the letters act on the rows by bounded-jump scalar matrices, with bounded occupancy of physical unit balls in \(\mathbb R^n\). At \(n=m+1\) require a real reversible idle letter with strictly positive reversing masses. At \(n\le m\) the directed equations alone suffice. The fields, including complex ultrapowers, and the uniformity over local systems are as in KR. A fixed ground-space component nonzero at the seed suffices. There is no bound on the number of exponents in a row, the number of terms in a selected window or the coefficient magnitudes.

Let \(\ell\) be any real linear form on \(\mathbb R^d\) with \(\max_i|\ell(e_i)|=1\). Set
\[
                    u=\ell(v),\qquad z=\ell(w)-b\ell(v).
\]
Thus \(u,z\) are the two visible coordinates after identifying labels that differ by an arbitrary right time power and projecting onto one angular line. Left letters act by the exact permutations
\[
                         (u,z)\mapsto (u+\ell(\nu),z-u).           \tag{KW1}
\]
Fix \(K<\infty\). All constants in this chapter can depend on \(K,d\) and the geometric bounds. They are uniform in \(\ell\), including when the projection changes with the physical system and the radius.

**Theorem KW.** Let \(n\le m+1\) with the above hypotheses. There exist \(\epsilon>0,\ R_0<\infty\) such that in every tested physical radius-\(R\) ball about a nonzero seed with \(R\ge R_0\), some site has \(K+1\) occupied marks whose every pair satisfies
\[
               |u-u'|>\epsilon\sqrt R
                          \quad\text{or}\quad
               |z-z'|>\epsilon R .                               \tag{KW2}
\]
One may count only sites reached from the seed by the physical equations and their undirected reversals within the ball. The equations are required only on the interior. Already in dimension 14 the first four-torus problem forces this spread of **two scalar coordinates**, despite forgetting every time and the six transverse coordinates. The square-root scale here ensures that the integer lift of Section 6 is unambiguous.

**Theorem KW-A.** Suppose a separate upper bound on the number of distinct \(b\)'s per site holds at \(n=m+1\). This extra bound is unnecessary at \(n\le m\). Then some site in every such radius-\(R\) ball has \(K+1\) marks
\[
                     (b,\ell(v),\ell(w))
\]
pairwise at Carnot distance greater than \(\epsilon R\) in the real Heisenberg group \(G_1\) with the same law and right-invariant metric. The distance is comparable to
\[
              |b'-b|+|u'-u|
                        +\sqrt{|\ell(w')-\ell(w)-b(u'-u)|}.
\]
In particular if the number of pairs \((b,\ell v)\) at a site is uniformly bounded, for every prescribed \(K\) one can find at one site a **single** such pair at which \(K+1\) projected central entries are mutually more than \(\epsilon R^2\) apart. This follows by increasing the requested count by the bound on pairs and applying the pigeonhole principle.

These are necessary conditions on every Laurent presentation. The one-time torus comparison with compact multiplication errors gives such systems on arbitrarily large balls by [KF](../dimensions_20261227/kernel_freedom.md), [PV](../equivalence_20261227b/focus_pivots.md) and common right clearing. Neither result forces a prescribed identification at microscopic sites. These conditions strengthen the former bounded-count obstructions. They do not exclude an unrestricted broad-support system.

## 2. An argument with moving partitions

We first prove a common geometric statement. Suppose growing systems have physical and group coordinates recentered at an occupied pair, with a scale \(l\to\infty\) and available margins tending to infinity after scaling. Scale the physical coordinates by \(1/l\) and the Heisenberg marks by \(\delta_{1/l}\), using exponents one on \(b,u\) and two on the center. The following are the conditions on bounded scaled windows.

1. Every full monomial present in a window has a mark in \(G_1\), and applying a weighted letter gives exactly its projected left shift by \((1,\ell\nu,\ell\nu)\). Projection to a moving target set commutes with applying that letter and projecting to its inverse image. This local mark rule is required also for inverse images, with a slightly larger window. It is enough that a monomial have a unique **local lift** on the tested windows, as detailed in Section 6. No bound on the number of full monomials at one mark is used.
2. Above each site in every fixed bounded scaled window, the marks are covered by at most \(K\) balls of radius \(\epsilon_l\to0\) in the scaled group. At \(n=m+1\) the number of distinct **unscaled integer** \(b\)-coordinates in those windows is bounded by a fixed \(K_0\). The bounds \(K,K_0\) are independent of the window, and the convergence can depend on the window. In this dimension we also require the idle law to be reversible. No \(b\)-count is used at \(n=m\).

These conditions are impossible for a family of such systems. The contradiction uses linear independence of full monomial translates, even though the visibility assumption concerns only one projection. If necessary pass to a subsequence with \(\ell\) converging and choose a fixed signed axis \(e\) such that \(\ell(e)=1\).

For each bounded window, with a fixed enlargement, choose a mesh parameter \(\delta_l\downarrow0\) sufficiently slowly. The windows may increase along a diagonal subsequence. At \(n=m\), choose cells of a nearest-point partition on a maximal \(\delta_l\)-separated net of \(G_1\) in scaled coordinates. Each has diameter \(\le 2\delta_l\), and any ball of radius \(\delta_l\) meets at most a bounded number by doubling. We may transport this partition by any common left shift of bounded scaled length. In a right-invariant Carnot metric, left multiplication by any fixed bounded element or its inverse has modulus \(C(t+\sqrt t)\) at distance \(t\) by conjugation in the two-step group. Choosing \(\delta_l\) much larger than \(\sqrt{\epsilon_l}\) keeps the number of moving cells at each site uniformly bounded. The moved cells have diameter \(o(1)\). The incidence constants are uniform over any fixed bounded set of shifts. For transport over one scaled unit the shift set is uniformly bounded.

At \(n=m+1\) first separate the exact integer \(b\)-coordinates. At each \(b\) use a rectangular grid on the remaining two coordinates in the scaled chart, with both sides \(\delta_l\) and any offsets depending on \(b\). Points in a small group ball within a fixed bounded window have ordinary coordinate spread \(O(\epsilon_l)\) there. Choosing \(\delta_l\) sufficiently large makes their intersections with the grid bounded per exact \(b\). Use the total bound \(K_0\) as well. A common left shift changes \(b\) by the same amount and translates the two-coordinate grid by an amount depending only on the old \(b\), so the moved partitions are of the same form. Their cell diameters in the group are \(o(1)\) on every bounded scaled window. The constants in the number of incident cells are independent of the window after taking \(l\) sufficiently large for that window.

A piece at a site is the full Laurent row restricted to one of these cells. Select only cells meeting a specified bounded window. The pieces include all their monomials, even if part of the cell lies outside this window. All such cells and all their bounded translates lie in a fixed larger window. Linear independence is over the scalar field in the full Laurent coefficient space. In particular pieces supported in different cells are automatically separated algebraically. At each tick a letter takes an independent list to an independent list. Its action on a piece is a scalar combination of neighbor pieces in the corresponding moved cell by condition 1. Expanding the nonzero exterior product gives one successor per entry, retaining independence and the tracked cell. This works over the full number of successive ticks under consideration. There is **no** degree loss at bin boundaries. Indeed the objects projected here are the actual Laurent vectors, and the transported partition is exact for the operation at that tick.

## 3. Upper rank and escape using the idle

In dimension \(n=m\), arbitrary independent lists of pieces inside a physical radius \(r l\) ball in a fixed bounded window have size at most \(C(1+r l)^m\) by bounded piece counts and spatial packing. Here and below \(r>0\) is fixed while \(l\) tends to infinity. This is also true for the partition by exact \(b\) with grids as above in dimension \(n=m+1\). In the latter case the idle supplies the missing power, and more precisely the following escape assertion holds.

Consider a list of independent pieces at clock \(b_0\) and an initial rectangle \(I\) in the scaled \((u,w)\) coordinates, where \(w\) denotes the last lifted coordinate. For each layer \(i\) use this **same** rectangle with the clock \(b_0+i\) for the plus vector, \(b_0-i\) for the minus vector. Use the inverse or direct idle powers to bring the two coefficient vectors back to the initial monomial space, as in [VC §2](../equivalence_20261227b/focus_torus_currents.md). In counting coordinates these vectors satisfy \(P V_{i+1}=V_i,\ P W_i=W_{i+1}\) by the exact shift rule. The matrix on an edge between consecutive layers is
\[
                         P(y,z)W_i(y)^* V_{i+1}(z).
\]
It has rank at most one, and the initial vertex charges \(V_0(y)^*V_0(y)\) are positive and sum to full rank on any selected independent sublist. As in [KR §2](critical_rational.md), the cut inequality and integral flow give edge-disjoint undirected paths from each selected start to layer \(\lceil r l\rceil\) or an exterior boundary at physical distance at least \(J\lceil r l\rceil\) from the initial region. Take the first \(\lceil r l\rceil\) edges per path.

The initial rectangles may use **different offsets at different initial clocks**. The grid at an intermediate clock for a particular current is the grid of its initial clock and may differ from that used by a different current. Nevertheless the aggregate congestion bound holds. On an oriented physical edge from the earlier to the later layer, the two marked clock positions differ by \(2i+1\) and hence determine \(i\) and then \(b_0\). There are boundedly many choices from the endpoints. For each such choice use just the one grid corresponding to this \(b_0\). The number of bins at either endpoint in this grid is bounded, independently of the grid's offset. Path visits, counting every path at every layer, are therefore bounded in aggregate at each physical site. If a visited site has no plus representative at its current clock, both adjacent layers are higher and we may use the plus representative at one adjacent tick. This is [RV §2](../dcet21/route_vertical.md), with the same rectangle \(I\) throughout.

Packing the enlarged spatial ball gives the asserted \(O((r l)^m)\) upper rank, since every path costs \(\gtrsim r l\) visits. Along a path the physical coordinate is Lipschitz after interpolation, and the scaled layer function \(i/l\) is Lipschitz. Up to \(o(1)\) the scaled group mark is the starting mark advanced by the current layer on the pure time subgroup. This follows since all the plus representatives use the same \(I\), of group diameter \(o(1)\) at any fixed scaled clock, and the single-tick adjustment has scaled size \(O(1/l)\). A list of mass \(l^{-m}\) per entry thus has a limiting path law with occupation measure dominated by a fixed multiple of physical Lebesgue measure after projection. All estimates apply also to separate subsequences along which the initial lists and locations converge.

## 4. A joint marked limit with finite cover

We need many independent pieces together for a **single** common starting partition, rather than for different partitions chosen for each word. Here is the buffer argument. About any occupied mark within a fixed scaled window choose a radius between \(r\) and \(2r\) with an empty annulus of width \(c_K r\) on both sides on that row. This is possible because only \(K\) shrinking mark balls meet the relevant bounded region, by considering the list of their distances to the chosen mark. Keep the nonzero initial subrow inside this radius. Every word of length at most \(c'_K r l\), with \(c'_K\) sufficiently small, takes every retained mark inside the same ball with positive room to spare. No other initial mark can enter the ball. These facts use the bounded lengths of projected letters and their inverses. Projecting the full output onto the **fixed union of cells** meeting the inner ball then gives exactly the translate of the retained subrow. This works for all those words simultaneously with the same partition, since diameters of the cells in the bounded region tend to zero. Discarding marks outside all the fixed windows causes no problem, by the local inverse image requirement of condition 1.

There are \(\gtrsim (r l)^m\) distinct full positive word labels through the indicated length, by [CE5](../equivalence_20261227b/compact_equality.md). Their translates of the nonzero retained finite subrow are independent by the leading-product property, regardless of how much of the full label has been forgotten in the projection. They belong to the span of the fixed pieces of neighboring output rows, since the original linear equations iterate before applying the fixed projection. Thus a list of at least \(c(r l)^m\) independent pieces is realized in a product neighborhood of radius \(C r\) of the origin in question, with constants independent of \(r\). An analogous upper bound on the number of well-separated marked origins over a fixed physical \(r\)-ball follows: choose origins at mutual group distances larger than \(10 Cr\), make the fixed ball projections above for each origin, and apply the common-piece upper rank to their union. Their retained target cells are disjoint, so the ranks add. This gives a bound \(M\), independent of \(r\), and therefore a cover by at most \(M\) group balls of radius \(C' r\). The argument only tests group marks in bounded scaled windows, but the constants are independent of these windows. One can therefore approximate any finite list before passing to limits.

Pass to a local Hausdorff limit \(S\) of the rescaled physical and marked sets, containing the origin. The preceding cover passes to \(S\) at every radius \(r>0\). Consequently \(\mathcal H^n|_S\) has the upper ball bound \(C r^n\). For \(n=m+1\), the lower bound \(c r^n\) follows from the \(c(r l)^m\) independent pieces about an approximating center by the vertical escape construction of Section 3 at a sufficiently small fraction of \(r\). Count mass \(l^{-m}\) per path and duration \(1/l\) per edge. This gives occupation of order \(r^n\) in the desired product ball with bounded Lebesgue density after physical projection. Passing to subsequences at each fixed ball is valid since the joint Hausdorff limit is already prescribed. Lipschitz physical projection gives the claimed measure lower bound. At \(n=m\) only the upper bound and direct density for independent lists are needed.

At \(n=m+1\) choose a limit with maximal dimension of horizontal translation symmetry. The class of limits is closed under recentering, further blowups and local limits whenever the hypotheses of Section 2 are stable under inverse-image tests on bounded windows. The applications below verify this explicitly. The horizontal translation space \(W\) is purely physical. Indeed, as in [KR §5](critical_rational.md), two horizontal projected letter arcs are available from each marked point by following nonzero terms in the actual equations. Their horizontal directions are the idle and the letter with projected angular increment one. Left translation of such an arc by a symmetry must have diameter \(O(t)\) on a time segment of duration \(t\), by connectedness and the finite mark cover over a physical ball of radius \(Jt\). A nonzero bracket with the translating direction would instead give a central term of order \(t\), larger than the \(O(t^2)\) allowed in group-relative coordinates. Thus it commutes with both horizontal directions and has zero group projection.

Apply [NTb](../equivalence_20261227b/next_transport.md) to the occupation measures of Section 3. Their velocities belong to \(W\) almost everywhere, by the Ahlfors bounds and maximality. Hence the vertical path laws become constant after projection to \(S'\) in \(S=W\times S'\). Every limiting marginal of an independent list of pieces in a fixed bounded region is consequently dominated, after removing \(W\), by a fixed multiple of \(\mathcal H^{n-\dim W}|_{S'}\), by the product covering estimate [VC6](../equivalence_20261227b/focus_torus_currents.md). The bound applies to every grid choice in Section 2, including each moved grid, since the occupation proof is uniform over those choices. For \(n=m\) set \(W=0\) and use the same conclusion simply by physical packing and boundedly many pieces above each site.

## 5. Contradictory motions

Choose the independent list of Section 4 of size at least \(c l^m\) near the marked origin. With the same starting list, use the two distinct constant letters to move the pieces as in Section 2 by \(\lfloor l\rfloor\) successive ticks. Use one actual mark in the corresponding piece for its position. The marked trajectories converge up to subsequences because they stay uniformly \(o(1)\) from the prescribed motions of their starting cells, by the cell diameters and the continuity modulus of translations. The spatial trajectories have bounded speeds. For each fixed scaled time take the nearest tick. Its independent list has the uniform projected domination proved in Section 4. Thus on \(S'\) these two path laws have common positive starting mass and uniformly dominated time marginals. Their exact projected group motions in logarithmic coordinates are
\[
                 g(t)=\exp(tX)g(0),\qquad
                       X=(1,0,0)\quad\text{or}\quad (1,1,0).
\]
The mark cover persists by using representatives at the same \(W\)-coordinate. This contradicts the short commutator argument of [CF §3](../dcet21/critical_frames.md), just as in [KA §5](critical_axis.md). In particular the two horizontal increments have nonzero bracket and switching the order of the two flows gives arbitrarily many distinct central displacements of order \(t^2\) over a physical ball of arbitrarily small relative radius. This proves the common geometric statement.

## 6. Applications and the lifted clock

For KW-A suppose there were contrary systems on radius-\(R\) balls with covering radii \(\epsilon_R R,\ \epsilon_R\to0\). A maximal separated family gives the required cover by \(K\) balls at each site. Choose \(l\to\infty\) with \(\epsilon_R R=o(l)\), \(l=o(R)\). Translate all marks on the right to put the chosen seed at the identity, and scale at \(l\). Conditions 1 and 2 hold by the group law, using the exact time count when \(n=m+1\). Right recentering does not change the time count or the cover radii. The same conditions hold after any fixed rescaling and translation in the scaled coordinates, hence for further blowups and local limits by diagonal extraction. The contradiction proves KW-A.

For KW suppose instead that the number of separated pairs as in (KW2) is at most \(K\) throughout a sequence with \(\epsilon_R\to0\). Thus at each site all pairs are covered by \(K\) rectangles of half-widths \(\epsilon_R\sqrt R,\epsilon_R R\). First move along one signed observed letter to produce a new center with \(|u_*|\ge cR\), retaining a fixed positive fraction of the available physical margin. This is possible because the normalization gives a unit-size angular increment, either sign is available, and every nonzero monomial has a successor with the prescribed mark, by the exact equations. Write \(z_*\) for its resulting central representative \(z\). Choose
\[
           l\to\infty,\quad l=o(\sqrt R),\qquad
               \epsilon_R\sqrt R=o(l),\quad \epsilon_R R=o(l^2).
\]
For example \(l=\lfloor \sqrt R(\epsilon_R+R^{-1/2})^{1/4}\rfloor\) works. Give each mark its possible lifts
\[
                 (j,u-u_*,z-z_*+j u),\qquad j\in\mathbb Z,
\]
retaining all lifts in every fixed bounded scaled window in \(G_1\). This is the same relative formula as [KC5](critical_clock.md). A lift in such a window is unique for large \(R\), since \(|u|\gtrsim R\) whereas the central coordinate there is \(O(l^2)=o(R)\). A true left letter changes the lift by left multiplication with \((1,\ell(\nu),\ell(\nu))\), by direct substitution of (KW1), also in reverse. Thus condition 1 holds including the required inverse tests.

Within one original rectangle, two retained lifts with clock indices \(j,j'\) satisfy
\[
       |(j-j')u|\le O(l^2)+2\epsilon_R R+
                                          O(l)\,2\epsilon_R\sqrt R=o(R).
\]
Thus \(j=j'\), even when \(\ell\) is irrational. Their scaled group distance tends to zero by the width assumptions. In particular the rectangle count itself gives the extra exact clock bound \(K_0=K\) needed at \(n=m+1\). This is the advantage of using the integer lift at scales smaller than the square root of the available angular displacement. The lifts recenter exactly: subtracting another marked origin by group right translation gives the same formula with the new \(u_*,z_*\) and the clock index shifted by that origin's index. Therefore the fixed-window assumptions and margins persist under the diagonal choices required in Section 4. The common contradiction proves KW. \(\square\)

For an angular axis kept exactly per site and arbitrary real slope \(\alpha\), the same proof permits \(z=\ell(w)-b\ell(v)+\alpha\ell(v)\) with a **fixed bounded** \(\alpha\). In this case the central law for the lift acquires a bounded scalar correction per letter, the idle clock is unchanged, and all cell translations remain exact after accounting for the offset. Equivalently the stated bound follows directly from the original rectangle result by shrinking \(\epsilon\) by a fixed factor. Neither variation bounds the number of central coefficients in a general row from above.
