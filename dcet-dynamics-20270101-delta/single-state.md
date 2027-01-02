# Recovering expanding maps from single-state dimension tests

The pair experiment [Q](pressure.md) permits a cost for seeing two successive states. For an important class of irreversible maps this can be removed completely.

**Theorem O.** Let \(X\) be a nonempty finite-dimensional compact metrizable space. Let \(T\) be a topologically exact expanding covering of constant degree \(q\ge2\). Supply only the unital real function algebra \(C(X)\) and the scalar functional
\[
 \mathcal R_T(u)=
   \lim_{c\downarrow0}c
   \min_{\rho:\ \operatorname{Lip}_{\rm loc,\rho} T(x)
                               \le\exp(cu(x))\ \forall x}
                    \dim_H(X,\rho),\qquad u\in C(X),\ u>0.           \tag{O1}
\]
The local constant uses **two** approaching arguments as in (P1). These data determine the system up to topological conjugacy in this class. More precisely, every isomorphism of these data induces a conjugacy. The implication still holds against any continuous rival with the same constant finite number of preimages, finite entropy, finite meeting bound and every invariant measure in the closed convex hull of its ergodic positive-entropy measures. No simultaneous smooth structure, common metric, branch coordinates, trajectory, generating partition or observation of a transition is needed.

An expanding covering here means there is some compatible metric with constants \(\delta>0,\ \Lambda>1\) such that the inverse sheets on every \(\delta\)-ball are defined and contract by at least a factor \(\Lambda^{-1}\). We also take distinct preimages uniformly separated, automatic on a compact space for a local homeomorphism. Exactness means every nonempty open set maps onto \(X\) under some iterate. This includes full one-sided shifts on a finite alphabet and uniformly expanding maps of closed connected Riemannian manifolds. In the latter case a small ball expands to contain a ball of fixed radius. For the subsequent growth, lift shortest paths from its iterated center. Once \(\Lambda^n\) times that radius exceeds the diameter, all targets are reached.

It suffices in (O1) to use a countable dense family of \(u\)'s, or even their **weak ordering** if the degree is known, by scaling \(u\) and testing against positive rational constants. When the rival is also in the expanding class the constant \(u=1\) gives the log degree. There is no claim of numerical stability.

## 1. How to recover the invariant simplex

The data give \(\mathcal K_T\) from (P7). Normalize each of its order-minimal elements by mass. These are invariant probabilities and include every positive-entropy ergodic probability by (P9) and its proof. Thus their closed convex hull is the invariant simplex whenever the stated density property holds. This reasoning is invariant under the homeomorphism inferred from the unital function algebra. In the proof below transport two maps to the same \(X\) by this homeomorphism and call the rival \(S\).

For exact expanding coverings the density follows by a direct construction. First the entropy is \(\log q\) by separation of the \(q^n\) preimages of a point and by covering with inverse branches over a fixed finite cover of small balls. The existence of uniform sheet neighborhoods and the contractions give both statements at every sufficiently small fixed scale. Also the preimages of each point are dense by exactness. No point is isolated, since the image of a singleton cannot be the whole infinite space.

Let \(\nu\) be ergodic and fix a finite list of continuous observables and a desired error. Take a generic point \(x\) for their empirical averages. Choose a positive radius \(r<\delta/4\) such that the oscillation of every test at distance \(2r\) is small. Write \(B=\overline B(x,r)\). By compactness and exactness there is a common \(l\) such that \(T^{l-1}\) takes every open ball of radius \(r/2\) onto \(X\). Indeed choose finitely many smaller balls one of which is contained in any such ball. Thus \(x\) has at least two different \(l\)-preimages inside \(B(T^n x,r/2)\) for each \(n\), using two different immediate predecessors. The corresponding two inverse branches on \(B\) take values within \(2r\) of \(T^nx\). Follow each by the same inverse branch of \(T^n\) along the orbit of \(x\). This produces two inverse branches of \(T^{n+l}\) taking \(B\) into itself for all large \(n\). Their images are disjoint by the distinct sheets in the first inverse step and injectivity thereafter. Each image shadows \(x\) for the first \(n\) iterates within \(2r\).

These contractions code a full two-shift for \(T^{n+l}\) on their compact limit set. Take its fair Bernoulli law and average its \(n+l\) successive translates. The average is ergodic for \(T\), since a \(T\)-invariant event is invariant for the power and has the same mass under every translate. For invariance modulo null sets use that each translate is absolutely continuous with respect to the average. The entropy is positive by affinity for the power, whose first component has entropy \(\log 2\). The approximation to \(\nu\) follows by shadowing the first \(n\) steps, with \(l/(n+l)\to0\). This gives density at ergodic measures and hence the convex hull assertion by ergodic decomposition. In particular both maps in the indicated comparison have precisely the same invariant simplex. Even without the competitor density hypothesis so far, every \(T\)-invariant probability is \(S\)-invariant.

## 2. Two backward approaches and a forward constraint

There exists a periodic orbit \(P\) by the two-branch argument. Write \(L_j\) for the set of points first entering \(P\) at time \(j\). Then
\[
 |L_0|=|P|,\quad |L_1|=(q-1)|P|,\quad
 |L_j|=q|L_{j-1}|\quad(j\ge2).
\]
The union of \(L_j,\ j\ge2\), is dense. One can take any one point of \(L_2\) and all its preimages.

**Claim.** If \(z\in L_j\), \(j>0\), then \(Sz\in\{T^i z:i\ge0\}\).

Choose two different predecessors \(w_1,w_2\) of \(z\). From each continue backwards for finitely many steps to land arbitrarily close to a fixed point of \(T^p\) in \(P\), \(p=|P|\), by exactness. Continue using the local contracting branch of \(T^{-p}\) fixing that point, filling in the intermediate times. The two negative half-orbits converge in distance to \(P\) and are disjoint. Indeed depth in the preimage tree is strict and points at the same depth would have to pass through the same immediate predecessor. Neither meets the nonnegative orbit of \(z\).

For either choice the resulting two-sided trajectory has compact closure \(K\) equal to its listed points. Periodic orbits through points approaching \(z\) can be found with every point at distance tending to zero from \(K\). For clarity, close a segment beginning far in the negative tail at one chosen phase of \(P\) and ending at the corresponding point of \(P\) in the positive tail. The discrepancy \(\epsilon\) tends to zero. The inverse branch along the whole segment maps the closed \(2\epsilon\)-ball about the last point into itself for long enough segments, since it sends the center to the first point and contracts by at least a factor \(1/2\). Its fixed point gives the required periodic orbit by the contraction theorem. Intermediate lifts have errors at most \(2\epsilon\).

The uniform law of each approximating periodic orbit is invariant under \(S\). In particular \(S\) maps that finite orbit to itself. By continuity \(Sz\in K\). The two choices of \(K\) intersect precisely in the forward orbit, proving the claim.

## 3. Counting incoming edges

If the two invariant simplexes coincide, the uniform measure on \(P\) is extremal for both maps. In particular \(S\) acts on \(P\) by a single permutation cycle. A point of \(L_j,\ j>0\), cannot be fixed by \(S\) because its Dirac mass is not \(T\)-invariant. Thus it moves strictly forward along its \(T\)-orbit. The \(S\)-preimages of \(P\) already include \(P\cup L_1\) by the claim, and this exhausts the \(q|P|\) preimage slots. Inductively, if no point deeper than level \(j-1\) can map below level \(j-1\), each point of \(L_j\) for \(j\ge2\) must map to its unique immediate parent. This fills all \(q|L_{j-1}|\) slots of the level \(j-1\). Consequently \(S=T\) on the dense union of levels at depth at least two, hence everywhere. This proves Theorem O.

The proof needs less on the rival than a priori equality of invariant simplexes. It suffices to rule out \(S\)-fixed points off \(P\) on the backward tree, since invariance already gives a permutation of \(P\). In particular a rival with only finitely many fixed points works after choosing \(P\) to avoid their limiting orbits. There are infinitely many periodic orbits by the full two-shift construction. Thus **any** continuous finite-entropy rival with \(q\) preimages at every point, finite \(D\), and only finitely many fixed points must coincide with the original map. No expanding or mixing assumption on that rival is needed.

## 4. Precise limits of the conclusion

The state penalty in (O1) is the experimental input. The time step of the map stays fixed. In a uniformly expanding class, (O1) contains strictly more than the entropy. The proof reads the entire invariant simplex, then uses the branching of the incoming tree. This reconstruction applies also to topologically conjugate presentations with no preferred smooth coordinates. It does not assert that no single unindexed scalar could ever work by another protocol. Invertible maps and zero-entropy maps already exhibit limitations of the functional, as in [Q](pressure.md). A genuine expansion hypothesis on the source is important in this argument.
