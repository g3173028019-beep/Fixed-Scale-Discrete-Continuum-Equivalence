# CW. Simultaneous width of the entire horizontal hull

## 1. Statement

Use the critical reversible torus system (CZ1) of [CZ](critical_centers.md), \(m=3d+1\), with nonzero finite scalar Laurent rows \(u_y\). Work in an intrinsic support-graph ball of radius \(4R\), with edges of bounded physical length and bounded unit-ball occupancy in \(\mathbb R^m\). Discard zero rows and use the graph on nonzero rows, retaining the undirected nonloop edges of the kernel. The restricted kernel still has symmetric support, positive reversing masses and the same linear equations. Its row sums can decrease. None of the current and rank tests used below needs their original values. Assume all equations on the interior of the enlarged ball.

For a row \(y\) let \(N_y\) be the ordinary Euclidean convex hull of the horizontal exponents \((b,v)\) in its support, and write
\[
           W_y(\alpha)=\max_{h\in N_y}\alpha\cdot h-
                           \min_{h\in N_y}\alpha\cdot h ,
            \qquad \alpha\in\mathbb R^{d+1}.
\]
Assume a uniform left-ratio bound on the edges. Thus for each neighboring pair \(y,z\) there are nonzero Laurent polynomials \(p,q\) supported in the group ball of fixed radius \(D\) such that
\[
                                   p u_y=q u_z .                  \tag{CW1}
\]
This is the extra hypothesis in [NT](../equivalence_20261227b/next_transport.md). The same result holds when (CW1) is verified first in a common right-fraction presentation and the rows are then made polynomial by one common right denominator over the tested region.

**Theorem CW.** There are \(C,\gamma>0\) depending only on the geometric bounds, \(D\), and \(d\), such that for every \(0<\epsilon\le1\)
\[
 \#\big\{y\in B_R(o):
              \min_{\|\alpha\|_\infty=1} W_y(\alpha)\le\epsilon R\big\}
                  \le C\,(\epsilon+R^{-1})^\gamma R^m.             \tag{CW2}
\]
In particular at all but a vanishing fraction of sites of the tested graph ball the horizontal convex hull has inradius larger than \(s_R\), for every \(s_R=o(R)\). The result works simultaneously for all horizontal projections. The direction of a proposed thin slab can depend on the individual row and on the ball, with no measurability or regularity condition on that assignment. The left-ratio assumption is substantive. The method does not rule out all critical comparisons.

For reference, in fixed dimension a convex body of minimum width \(w\) contains a ball of radius at least \(w/(d+2)\) in \(\mathbb R^{d+1}\) when width is measured with Euclidean unit covectors. Indeed at an inball center the outer unit normals of supporting planes touching the inball positively balance. If zero were outside their convex hull, a separating vector would let one move the center and increase the radius, using compactness of the sphere. Use at most \(d+2\) contact normals with convex coefficients summing to one, and take a normal of largest coefficient. The opposite support along that normal is bounded by the weighted sum of the other supporting inequalities divided by that coefficient. This gives width at most \(d+2\) times the inradius. The degenerate case has zero minimum width by a containing hyperplane. Norm equivalence and (CW2) prove the inradius assertion.

## 2. Two uniform facts

First, at any center \(x\) in the twice-enlarged test ball and scale \(l_0\le l\le R/2\), for any fixed \(\|\alpha\|_\infty=1\), there is a point \(z\in B_l(x)\) with
\[
                               W_z(\alpha)\ge c_0 l.              \tag{CW3}
\]
The constants are uniform also in \(\alpha\). Write \(\alpha=(a,\ell)\). If \(\|\ell\|_\infty=1\), this is the width alternative of [CA](critical_affine.md). Indeed (CW1) gives bounded jumps of the greatest monomials for every bi-order by the leading-product rule. The jump term of CA1 is then \(O(l^m)\), smaller than the required lower order \(l^{m+1}\). The argument of CA applies to intrinsic graph balls: restrict all paths to graph distance at most a fixed small fraction of \(l\), choose the initial nested balls of Section 3 in graph distance, and use the mark cover over physical subballs intersected with that graph region. The cover proof still applies since the word translates through length \(r\le c l\) remain in the larger graph ball and inside the physical \(Jr\)-enlargement. The only upper counting estimate is physical packing. Alternatively bounded jumps of greatest labels give (CA5) directly along paths.

For \(|a|=1\) use [FT](../equivalence_20261227b/focus_torus_lower_time.md) with the linear offset \(\ell(v)/a\). That proof applies on graph balls and uses only finite reversible rank currents. Its time covering number at scale \(s\) would be at most one per site if all widths were at most \(s\). The bound \(c r^{m+1}\le C s |B_{2r}(x)|\), at \(r=\lfloor l/2\rfloor\), forces \(s\ge c' l\) by packing. This proves (CW3) also at the two pure time directions.

Second, partition the covector space into a fixed finite closed fan of convex cones by all hyperplanes comparing the horizontal positions of monomials of radius \(D\). Inside each cone and on its boundary, the maximum and minimum of a linear functional on any such finite support are given by fixed linear expressions. Horizontal support functions add under twisted products by the extremal term argument, since the associated graded algebra for the horizontal order is a domain. For example break ties in the bi-order of TC after comparing the linear functional. Hence
\[
         W_z(\alpha)-W_y(\alpha)=W_p(\alpha)-W_q(\alpha)
\]
on an edge in (CW1). The difference is linear on each cone with coefficients bounded by a fixed constant. By a graph path, for any \(y,z\) at graph distance \(l\) within the test,
\[
 \begin{split}
       |W_z(\alpha)-W_y(\alpha)|&\le C_0 l
                            &&(\|\alpha\|_\infty=1),\\
   |(W_z-W_y)(\alpha)-(W_z-W_y)(\beta)|
                  &\le C_0 l\|\alpha-\beta\|_\infty
                       &&(\alpha,\beta\ \text{in the same cone}).
 \end{split}                                                       \tag{CW4}
\]
There is no estimate on the angular modulus of continuity of a single \(W_y\) relative to the radius \(l\). The estimate on the **difference** avoids that issue even for extremely large denominators.

## 3. A hole simultaneous in all directions

Cover the unit covectors by finitely many subsets \(S_1,\ldots,S_A\), each in one cone of the fan and of diameter \(\le c_0/(16 C_0)\). These sets are fixed independently of \(R\) and all coefficients. For any graph ball \(B_l(x)\), \(l\le R/2\), and a fixed \(S_i\), we can find a subball of radius at least \(\eta l\), with a fixed \(\eta>0\), on which all \(S_i\)-widths exceed \(c_1 l\). Here \(l\) exceeds a fixed threshold, and balls can have real radii.

Indeed if the inner ball \(B_{l/4}(x)\) has no site \(y\) with \(W_y(\alpha)\le c_0 l/16\) for some \(\alpha\in S_i\), we are done. Otherwise choose such \(y,\alpha\). Apply (CW3) in \(B_{l/4}(y)\) to get \(z\) with \(W_z(\alpha)\ge c_0 l/4\). Thus
\[
                (W_z-W_y)(\alpha)\ge 3c_0 l/16 .
\]
By (CW4), \((W_z-W_y)(\beta)\ge c_0 l/8\) throughout \(S_i\). As \(W_y(\beta)\ge0\), we have the desired uniform lower bound at \(z\), hence throughout \(B_{\eta l}(z)\subset B_l(x)\) by (CW4) for small fixed \(\eta\). We may use \(c_1=c_0/32\). This proof needs only one thin witness at the current stage.

Iterate inside the subball for the successive \(S_i\). The earlier lower bounds remain valid on each smaller ball. We obtain constants \(\zeta,c_2>0\) such that every sufficiently large such \(l\)-ball contains a graph ball of radius \(\zeta l\) where the minimum width is at least \(c_2 l\).

## 4. Packing the holes

The graph has volume between \(c l^m\) and \(C l^m\) on all the balls used below, by [CE5](../equivalence_20261227b/compact_equality.md) applied to a nonzero row, and by physical packing. Let \(A_0\) be the set in (CW2), and \(N_t(A_0)\) its closed graph neighborhood. For \(l\) at least a fixed multiple of \(1+\epsilon R\) and at most \(R/2\), take a maximal \(3l\)-separated family in \(A_0\). The \(l\)-balls around its points are disjoint, and their \(4l\)-balls cover \(N_l(A_0)\). Each \(l\)-ball contains a \(\zeta l\)-ball disjoint from \(A_0\), since \(c_2 l>\epsilon R\). Its inner half misses \(N_{\zeta l/4}(A_0)\). The two-sided volume estimates therefore give
\[
            |N_{\zeta l/4}(A_0)|\le(1-\eta')|N_l(A_0)|
\]
with fixed \(\eta'>0\). Geometric iteration starting at \(l=R/2\) and stopping at the indicated lower threshold yields (CW2), increasing \(C\) to cover short ranges. \(\square\)

## 5. Additional consequence for Laurent degrees

If neighboring ratios are bounded as in (CW1), a local coordinate map cannot keep even a positive fraction of individual rows inside slabs of sublinear thickness by rotating those slabs separately at each row. This is true at every large radius despite the arbitrary shape and displacement of all the supporting polynomials. Combined with the diameter-\(O(R)\) polynomial charts of [FD](../equivalence_20261227b/focus_torus_algebra_denominator.md), whenever (CW1) holds in such a chart, it forces the horizontal hull to have volume comparable to the whole horizontal box on all but an arbitrarily small prescribed fraction, with constants allowed to depend on the fraction. An assertion about the number of occupied lattice points in such a hull would require additional input.
