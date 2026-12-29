# RV. Arbitrary time separations and simultaneous vertical sheets

## 1. Main result

Use the local reversible Laurent equations (RT1) of [RT](route.md), with \(m=3d+1\) and physical dimension \(n=m+1\) (or less, by adding zero coordinates). At most \(K\) pairs \(h=(b,\ell v)\) occur at a site. **No bound on their time range is imposed.** The functional \(\ell\) is fixed within each system and has maximum coordinate modulus one. The packet of all exponents at one pair may be an arbitrary Laurent polynomial. Denote \(v_h=\ell v\).

**Theorem RV.** Assume marks \(g_{y,h}=(b,v_h,w_{y,h})\in G_1\) with the covering hypothesis in RT. It is impossible to have, on arbitrarily large physical balls centered at an occupied site, both

* a bounded central error (RT2) on the nonzero directed packet incidences for all letters,
* a bounded difference of \(w\)'s on any two packets with the same \(h\) at sites within \(2J\), where \(J\) is the physical jump bound.

All constants must be uniform. The conclusion holds with no condition on the central mark differences of different horizontal positions at the same site. The second condition can be tested just on the two-edge turns arising in the idle current.

For the marks of the greatest monomials in any common bi-order, the cover is automatic. Therefore any proposed realization in \(3d+2\) dimensions with bounded pair count must exhibit unbounded relative shifts of leading central powers, either on the directed incidences or in the two-step idle turns. The theorem permits choosing the order and projection separately on each large test ball.

## 2. Rank and the two trajectories over a vertical path

Use the notation of RT §2. Above a physical ball of radius \(R\ge1\), every independent list of packets has size \(O(R^m)\) when the required equations hold on a sufficiently large enlargement. Indeed run the idle current to layer \(N=\lceil R\rceil\), now declaring all nonzero terminal charges sinks, along with all exterior vertices. Every source-to-sink path has at least \(R\) edges since the layer changes by one per edge and the exterior is sufficiently far. Edge multiplicity at most \(K^2\) per ordered physical edge and bounded degree give the same rank estimate as in RT. This uses no mark assumption. The argument of RT §3 therefore supplies the cover for greatest monomials. In this cover argument the group separation is that of **true** shifts of the original leading labels, independent of the shifts of the marking function along actual physical edges.

Truncate each path after \(N\) edges. Write \(y_i\) for the physical site at tick \(i\) and \(j_i\) for its layer, so \(j_0=0\) and \(|j_{i+1}-j_i|=1\). A used edge joins a site at layer \(j\) having the packet \(h-j\) and one at \(j+1\) having the packet \(h+j+1\). This holds in either traversal direction. Thus the plus mark \(g^+_i\) of the packet \(h+j_i\) exists at least whenever one adjacent tick has smaller layer. The minus mark \(g^-_i\) at \(h-j_i\) exists at least whenever one adjacent tick has larger layer. Both marks exist at the start, where they agree.

Each sign separately occurs at least every second tick. On consecutive ticks where a plus mark exists on both, its central difference is bounded by the idle incidence condition since the two actual pairs differ by one time unit and reversing masses are positive. The same holds for minus marks, using the opposite orientation. If a plus mark is absent, its two neighbors have equal larger layer and their plus packets have identical horizontal pair. Their central difference is bounded by the second hypothesis. The same argument for a missing minus mark uses the two lower neighbors. At an absent final tick simply use the preceding mark for that sign.

Consequently, translating the starting group mark to the identity on the right, we have two marked trajectories over the physical path. Each is available at a physical point within \(J\) of the current site, and its coordinates are
\[
                 (\pm j_i+O(1),\ 0,\ O(1+i)).
                                                               \tag{RV1}
\]
In particular there is no need to compare two central marks of widely separated times in one vertical path. This property is stronger than the one-mark observation at each edge.

## 3. Ahlfors bounds and the initial list

Recenter and dilate by \(1/R\) as in RT. The available margins divided by \(R\) tend to infinity. Denote any closed local limit of all marked pairs by \(S\). It has a uniform cover by at most \(M\) mark balls of radius \(Cr\) above any physical \(r\)-ball. The upper Hausdorff estimate (RT3) follows.

To prove the lower estimate, start at a packet approximating the chosen point. Use all the letters with the directed jump bounds to produce \(c(rR)^m\) independent packets at physical and group distances at most \(rR/4\). Indeed follow nonzero projected incidences in (RT1) for a sufficiently small fixed multiple of \(rR\) steps. Both group and physical jumps are bounded, and the independent translates by all distinct products in this length range are in the span of these packets. Use the first \(c' rR\) steps of their paths with bounded congestion. The group distances of visits from the initial packets are \(O(c'rR+\sqrt{1+c'rR})\) by (RV1), so \(c'>0\) small suffices. Normalized counting and packing now give (RT3) throughout \(S\), by exactly the argument in RT §3.


## 4. Eliminating macroscopic layer excursions by remote sheets

The paths above may run to time \(N\), unlike those in RT. In a suitable limit their scaled layer excursions nevertheless vanish. Here is the choice of limit.

For \(k\ge1\), take the class \(\mathscr S_k\) of all limits from Section 3 for which a realizing sequence can be chosen with the following additional property. For each fixed \(\epsilon>0,A<\infty\), for all sufficiently large indices, above the physical \(\epsilon\)-neighborhood of **every** point of the scaled physical ball of radius \(A\) there are \(k-1\) marked packets with mutual group distances greater than \(A\) and group distances greater than \(A\) from the marked origin. All distances in this condition are scaled. The condition for \(k=1\) is empty. The places of these packets are unrestricted in the group. The class is closed under recentering at a member's points, fixed dilations and subsequent such limits. This follows by the same diagonal approximation as for RT, now including the remote condition to accuracy \(\epsilon=1/j,A=j\) in the \(j\)-th choice of an original approximant. For any fixed translation and dilation its new physical test region lies in a bounded old region and the required separation follows from a sufficiently large old separation. Approximating translations change these estimates only by bounded amounts.

There is a largest \(k\) with nonempty class, since the \(k-1\) remote packets over a unit neighborhood of the origin together with the origin itself require at least \(k\) balls of any fixed group radius for sufficiently large \(A\). Thus \(k\le M\) by the uniform cover.

For this \(k\), every \(S\in\mathscr S_k\) projects into physical space with almost everywhere at most one point in the fiber, relative to physical Lebesgue measure. Suppose instead that the fiber has size at least two on a set of positive measure. Choose two bounded closed group balls a positive distance apart so that both contain a member of the fiber over a compact physical set \(B\) of positive measure. A countable collection of such pairs suffices and the relevant projections on bounded closed sets are compact. Take a density point of \(B\) and recenter there on a member of the first ball. Upon further blowup by \(1/t\) as \(t\downarrow0\), the physical projection of the part marked in the second ball becomes dense on bounded sets. Indeed a missing physical ball of radius \(\epsilon t\) within a fixed multiple of \(t\) would contradict density. Its marks have scaled distance at least \(c/t\) from the new origin, where \(c>0\) is the original separation of the balls. These additional witnesses can be taken for all points at a prescribed accuracy using a finite net.

Choose the approximating index before each such blowup sufficiently large that the original \(k-1\) remote marks exist above the same physical neighborhoods at that accuracy and have group distances larger than twice the fixed diameters and origin distances of both balls plus the required scaled separations. Also require the finite-net witnesses for the second ball and take the effective original scaling denominator \(tR\) to infinity. These \(k\) remote witnesses satisfy the defining condition of \(\mathscr S_{k+1}\) on any bounded test region in a diagonal limit. The recentered first mark ensures a nonempty limit. This contradicts maximality and proves the assertion. The proof did not require full physical projection of \(S\).

## 5. Completion of the proof

Within this largest class choose a member maximizing the dimension of its pure physical translation space. The argument of RT §4 applies once the vertical paths have constant group mark in the limit. To verify that, take any sequence of independent lists in bounded scaled product balls with normalized initial measures converging to a finite measure \(\mu\). Each selected start has a length-\(R\) path of the idle current, taking integer \(R\). Scale space and layer index by \(1/R\), keeping also the initial group point \(g\). The physical paths and layer functions are uniformly Lipschitz and range in compact sets. Their laws with individual masses \(R^{-m}\) have convergent subsequences. Write \(x(t),j(t),g\) for a limiting path and its initial group point. By (RV1), both
\[
              (x(t),\exp(j(t)X_0)g),\qquad
              (x(t),\exp(-j(t)X_0)g)
\]
belong to \(S\) at every \(t\). The use of a nearby physical site for a missing sign changes the scaled coordinate by at most \(J/R\). The physical occupation measure is bounded by a constant times Lebesgue measure by the same congestion count as in RT. The almost everywhere singleton assertion therefore makes \(j(t)=0\) for almost every path-time pair. Continuity yields \(j\equiv0\) almost surely.

This proves the vertical assertion of RT §4 for every independent list. All blowups and maximal-translation arguments there remain within \(\mathscr S_k\). The horizontal motions from directed incidences remain exact in the limit by the bounded errors and the common mark cover. Equations (RT3) and (RT4), followed by the short commutator argument, now give the same contradiction. This proves RV. \(\square\)

**Scope.** Bounded relative central shifts can be required in the two-edge turn condition only when that turn can actually be used in the current. The proof makes no comparison of different times at one site, and no bound on the number of raw central monomials in a packet. For a recoding using \(B\) and \(V\) as literal positions, these arguments exclude all central gauges with bounded projected mark jumps on the specified incidences. A construction in \(m+1\) would have to allow genuinely discontinuous central recoding, unboundedly many horizontal pairs per row, or both.
