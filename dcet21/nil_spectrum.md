# NY. Identical volume and intrinsic dimension with every possible flat-band threshold

## 1. Statement

Fix an integer \(Q\ge2\). Among bounded-degree support classes satisfying
\[
               |B_Y(y,R)|\asymp (1+R)^Q
               \quad\text{uniformly in } y,R,\qquad e(Y)=Q,
\]
what can the maximum visible rank of an exactly comparable flat band be? Here \(e(Y)\) is the least positive separated Euclidean placement dimension with bounded jumps. The prescribed comparisons are the all-order positive-gap records on any fixed infinite subset of a compact interval of strictly positive times, with one common jump cap. The hypotheses on the cutoff and visible rank \(d\) are those of [NQ](nil_quotient.md).

**Theorem NY.** Every integer \(k=0,1,\ldots,Q-1\) occurs as this threshold. There is a one-ended graph \(Y_{Q,k}\) with the above properties such that:

* For every visible rank \(1\le d\le k\) every such flat band is realized on a fixed finite blow-up of a graph power of \(Y_{Q,k}\). The comparison works on the full prescribed interval, with a positive probability floor on its support and commuting positive semidefinite reversible steps.
* For \(d>k\) no realization exists even with the weaker requirement of a regular map of its union support into \(Y_{Q,k}\). Thus one cannot evade the upper threshold by using only part of the carrier.

The same result holds for finite positive lists of rational rank greater than \(Q\). In the excluded ranks \(d\) with \(Q<d+2\), the negative conclusion applies already at any single positive step. In particular the test distinguishing the two largest thresholds \(Q-2,Q-1\) at \(d=Q-1\) is single-time. The original positive spacing can be prescribed in dimension \(Q\), the optimal dimension of the resulting support geometry. No transitivity is imposed.

The range is exhaustive. Indeed the lower volume obstruction of [Q](../dimensions_20261227/duality_max_quotients.md) excludes \(d\ge Q\) for any regular map to such a support, and NQ implies downward closure. The threshold zero denotes absence of all nonconstant flat visible bands. At \(Q=5\) there are therefore one-ended supports with the same two-sided volume bounds and exactly five intrinsic coordinates for which the allowed positive visible ranks are, respectively, none, only one, one through two, one through three, or one through four.

**Single-step update.** The later [local boundary theorem NB](nil_single.md) proves the exact thresholds on the NY and NY+ examples already at any one positive time, for arbitrary complete flat quotient bands and every \(Q\). Its proof bypasses the global volume hypothesis of NQ. The examples consequently have the same thresholds at every nonempty list of times contained in a compact positive interval.

## 2. The positive thresholds

Fix \(1\le k\le Q-1\). For every dyadic integer \(s\ge1\) make a separate integer \(Q\)-cube \(C_s=[0,4s]^Q\) with ordinary coordinate edges. Write its coordinates as
\[
                 (a,b,\xi,z),\quad \xi\in\mathbb Z^{Q-k-1},
                                            \quad z\in\mathbb Z^{k-1}.
\]
Zero-dimensional lists are allowed. Between \(C_s\) and \(C_{2s}\) add exactly the edges
\[
                    (4s,0,0,z)\sim(0,0,0,z)
                             \qquad(z\in[0,4s]^{k-1}).           \tag{NY1}
\]
This connected graph has bounded degree and one end. Placing the cubes consecutively along the first axis with one unit gap is injective into \(\mathbb Z^Q\), with every edge of length one. Thus all balls have the desired upper bound.

For the lower bound, in a cube of side \(4s\) one can move independently from each point by up to \(2s\) in one sign in every coordinate. Therefore balls of radius \(R\le 20Q s\) starting in this cube have size at least \(c_Q(1+R)^Q\), by taking a subcube of side \(\min(2s,\lfloor R/Q\rfloor)\). For a larger radius one can reach a cube of scale comparable to \(R\) with half the radius left. Here are explicit constants. The left origin of any later cube \(C_t\) is within \(4Qs+1+\sum_{2s\le u<t}(4u+1)\le 4Qs+5t\), where the sum runs through dyadic scales. When \(20Qs<R<100Qs\) the starting cube alone suffices by adjusting the constant. For \(R\ge100Qs\), take a dyadic \(t\in[R/40,R/20]\). This leaves at least \(R/2\), so the internal subcube bound applies. This verifies uniform growth and forces \(e=Q\) by packing.

The union \(K_s\) of the cubes through \(C_s\) contains a ball of radius \(c s\) about any fixed designated site for all large \(s\), since any exit crosses the full length \(4s\) of \(C_s\). Its connected complement has edge boundary \((4s+1)^{k-1}\). By [NE5](nil_ends.md), any rank \(d\ge2\) admitted over this graph requires \((4s+1)^{k-1}\ge c' s^{d-1}\). Here one uses any location of a state as the fixed center. This gives the negative conclusion for \(d>k\).

## 3. A synchronized system of type maps on the joined cubes

We exhibit (NA1) of [NA](nil_positive.md) for \(k\) type coordinates. For \(u\in\mathbb N_0^k\), put \(j=|u|_1\) and \(u'=(u_1,\ldots,u_{k-1})\). Each starting vertex \(y\in C_s\) follows a path depending on \(j\), with the angular offset \(u'\) inserted in its \(z\)-coordinates. The following formulas define \(F_u(y)\). For \(j=0\) always use \(y\) itself.

**Local merging.** For \(1\le j\le 2s-2\) choose the dyadic \(t\) with \(2t-2\le j<4t-2\), so \(t\le s\). For a starting coordinate \(l\in[0,4s]\cap\mathbb Z\) put
\[
       r(l)=\min(s-1,\lfloor l/4\rfloor),\qquad
       c_t(l)=4t\lfloor r(l)/t\rfloor+2t .
\]
At the beginning of the scale use these centers. Set \(q=j-(2t-2)\), and \(\epsilon_l=\operatorname{sign}(c_{2t}(l)-c_t(l))\) when \(t<s\). Move \(a,\xi,z\) to \(c_t(l)+2\epsilon_l\min(q,t)\) and move \(b\) to \(c_t(l)+2\epsilon_l\max(q-t,0)\). At \(t=s\) use just the final centers \(2s\). These formulas agree with the next centers at the endpoint of the scale, move by bounded increments and start a bounded distance from the initial coordinates at the first clock tick.

For the \(z\)-coordinates add \(u'\) and fold back by reflection from \(4s\). The fold is the function \(\mathcal F_s(x)=\min(x,8s-x)\) on \([0,8s]\). It is 1-Lipschitz with fibers of size at most two. All the arguments used are in \([0,8s]\) because the base positions are in \([0,4s]\) and \(u_i\le j\le2s-2\).

**Travel to the exit.** For \(2s-2\le j\le3s-2\) put \(q=j-(2s-2)\). Use
\[
              a=2s+2q,\qquad b=2s-2q,\qquad
       \xi_l=2s-2q,\qquad z_i=2s-2q+u_i .
\]
The formulas agree at the junction with the local merging. The upper bound \(z_i\le4s\) follows since \(u_i\le2s-2+q\). At \(s=1\) retain the actual starting point at zero time and use this expression only at \(j=1\), a bounded displacement. Every initial vertex of \(C_s\) is now at the same exit point for the given type. At time \(3s-1\) enter \(C_{2s}\) using (NY1), with \(z=u'\) on the new side.

**Transit of earlier starting vertices.** In any cube \(C_t\), \(t\ge2\), those starting in any strictly earlier cube and all clocks
\[
                j_0=3t/2-1\ \le\ j\ \le\ j_1=3t-2
\]
use
\[
        a=\left\lfloor\frac{4t(j-j_0)}{j_1-j_0}\right\rfloor,
                        \qquad b=0,\quad \xi=0,\quad z=u' .
\]
They enter at the claimed time, cross at uniformly bounded speed and leave at exactly the same time and point as those that started in this cube. The first coordinate is strictly increasing. At all times the angular offset fits since \(u_i\le j\le 3t-2\). This gives the entire trajectory.

**Bounded jumps.** For a change of one coordinate of \(u\) by one, \(j\) changes by one and \(u'\) changes by at most one in one coordinate. The preceding bounded increments and the Lipschitz fold give a uniform graph distance bound within a cube. At a crossing use the previous angular value for the crossing edge, then change it by at most one in the new cube. This proves the required bound for coordinate neighbors and hence for unit sup-norm steps by concatenation.

**Bounded occupancy by types.** Fix the output cell \(C_s\) and one output vertex. Transit of earlier vertices allows at most one clock by the first coordinate, and the \(z\)-coordinates give \(u'\) exactly. The same is true for the travel-to-exit phase. In local merging, during the first half of a scale \(b\) is an odd multiple of \(2t\), determining \(t\) by its 2-adic valuation. The value of \(a\) modulo \(8t\) is \(2t+2q\) or \(6t-2q\) in that half, determining \(q\). During the second half the roles reverse with \(a\) an odd multiple of \(4t\) and \(b\) recording \(q-t\). The final center is already included in the exit phase. At a given clock, each folded coordinate has at most two possible preimages, and before the offset the corresponding coordinate has at most two residues modulo \(8t\). The offset lies in \([0,4t)\), hence has at most four possibilities. Thus the clock and \(u'\), and finally \(u_k=j-|u'|_1\), have uniformly bounded total multiplicity. Adding the zero type preserves the bound. This proves (NA1).

The signed-test construction in NA and the flat quotient transfer NQ now apply, also for fewer coordinates by restricting \(u\). The resulting probability floors, complete cutoffs, and support claims are exactly those in the statement.



## 4. A one-ended graph of full polynomial volume forbidding even rank one

Use the integer ray \(\{(l,0,\ldots,0):l\in\mathbb N_0\}\) in \(\mathbb Z^Q\). For each \(l\ge1\) let \(s(l)=2^{\nu_2(l)}\), the largest dyadic factor dividing \(l\). Attach a finite solid cone to the ray by a single edge from address \(l\) to level one of that cone. The points in the cone are
\[
       (l+u_1,t,u_2,\ldots,u_{Q-1}),\qquad
            1\le t\le s(l),\quad |u|_\infty\le\lfloor t/8\rfloor .
\]
Use ordinary coordinate edges inside the cone. The attachment vertex at level one has \(u=0\). No edges are added between different cones, even at ambient distance one. These placements are disjoint, since at any fixed \(t\), all eligible \(l\)'s are distinct multiples of the least power of two no smaller than \(t\), so their spacing is at least \(t\). This is an injective unit-edge map to \(\mathbb Z^Q\), giving the uniform upper bound, and there is just one end.

Here are details of the uniform lower volume bound. A ball of radius \(R\) centered on the ray, for large \(R\), reaches some attachment of height at least \(R/(16Q)\) by traveling at most \(R/(8Q)\) along the ray. Use the next positive multiple of a dyadic \(s\in[R/(16Q),R/(8Q)]\). All cone points through level \(s\) are at graph distance at most \(Qs\) from that attachment by moving vertically first, then horizontally. This contributes at least \(c_Q R^Q\) vertices.

For a center in a cone at height \(t\), if \(t\le R/(2Q)\) the ray is reached within half the radius. Otherwise set \(m=\lfloor R/(1000 Q^2)\rfloor\), treating bounded \(R\) separately. At levels \(t-m\le t'\le t\), the horizontal radius \(\lfloor t'/8\rfloor\) is at least \(4m\). Shift each original horizontal coordinate by at most \(2m+1\) towards the central interval to lie at least \(m\) inside the narrowest section. Move down by at most \(m\) and vary each coordinate by at most \(m\). These paths remain in the cone and inside the radius-\(R\) ball. This again contributes at least \(c_Q R^Q\). Thus \(e=Q\).

Suppose a nonconstant rank is admitted over this carrier. By NI and NQ, restricting to one coordinate of the orthant gives a test with one label variable on some connected graph \(A\) regularly mapping into the carrier. From every site of \(A\) there is a succession of incidence lifts starting at label zero, one jump to each next positive label. Project these trajectories to \(Y=Y_{Q,0}\). Increase an integer \(J\ge1\) to bound their jumps and the support edge jumps of \(A\) into \(Y\). At every vertex of \(Y\) there are at most \(B<\infty\) different visiting integer times over **all** projected trajectories, since each positive time records a distinct label and the location multiplicities and the overlap on \(A\) are bounded.

There is a projected starting point within \(J\) of every sufficiently large spine address. Indeed \(A\) must be infinite by finite overlap of all the labels. Its image is infinite, and each initial finite segment of the ray with all its cones is finite. Hence the image reaches arbitrarily far addresses. The connected graph \(A\) projects by jumps of at most \(J\), and passage across any intermediate address requires a vertex within \(J\) of its ray point by interpolating each jump with a shortest path.

For a large dyadic \(r\), take the centers \(l=(4n+2)r\) for \(n\ge0\) along the ray. Use a projected trajectory starting within \(J\) of each such center. Give every cone vertex the address of its attachment. Until the trajectory exits the interval of addresses \([l-r,l+r]\), it has access to at most \(C_Q r^Q\) vertices. Indeed all addresses there have \(s(l')\le 2r\), and the number with any given dyadic \(s\le2r\) is at most \(2r/s+1\). The cones have size \(O(s^Q)\), and the geometric sum is \(O(r^Q)\) since \(Q\ge2\). Each one vertex can be visited at at most \(B\) different integer times. Thus an exit occurs by time \(C_Q B r^Q+1\).

Interpolate the trajectory jumps to and including first exit. They visit every ray address in one of the two ranges at distances between \(r/2\) and \(3r/4\) from the center, on the selected side of exit. Every such visit supplies a recorded trajectory position within \(J\) of a ray point, at an integer time in
\[
                       [r/(4J),\,C_Q B r^Q+1].
\]
Indeed the address is 1-Lipschitz on the graph and the trajectory starts within \(J\) of the center. An individual recorded vertex can account for at most \(2J+1\) of those addresses. This gives at least \(c_J r\) distinct recorded vertices in the fixed \(J\)-neighborhood of the ray inside the interval, once \(r\) is sufficiently large.

Choose any number \(m\) of dyadic \(r\)'s so widely separated that the indicated time intervals are disjoint. Take a length \(L\) much larger than all chosen scales and the exceptional initial segment, and count the disjoint center intervals inside the first \(L\) addresses at each scale. At least \(c_J' L\) vertices of the \(J\)-neighborhood of that segment are recorded per scale. The neighborhood has size at most \(C_{Q,J} L\) by bounded degree. Since the time windows are disjoint, a vertex can account for at most \(B\) scales. This would give \(m c_J'\le B C_{Q,J}\) for arbitrary \(m\), a contradiction. Thus no positive visible rank is possible. This completes NY. \(\square\)
