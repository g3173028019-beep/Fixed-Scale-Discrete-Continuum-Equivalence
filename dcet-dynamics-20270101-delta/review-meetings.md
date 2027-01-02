# Checking the meeting recursion and classifying powers

The recursion, dimension-lowering lemma and product classification in [the meeting note](meetings.md) hold. The two-factor minimum simplifies, and the minimum for repeated copies of **one** system is different. All spaces below are compact metrizable unless a sigma-compact source is explicitly used. Write \(D(T)=D_*(T)\) and \(T^{\times k}\) for the Cartesian power, distinct from the iterate.

## 1. Cohomology and the recursion

For (M2), the preliminary Hurewicz bound and the final Alexandroff step apply as stated. If the proposed bound is finite, both image and each fiber have finite dimension bounded by it, so the ordinary Hurewicz bound gives finite dimension of the total space. This qualification is essential to passage from integer cohomological dimension to covering dimension. See [Dranishnikov and Levin, Theorems 1.1 and 2.1](https://arxiv.org/pdf/1112.1974).

Here are details of the sheaf argument that also justify using arbitrary compact metric spaces, including those with no connected local base.

* [Stacks, Lemma 20.16.2](https://stacks.math.columbia.edu/tag/09V0) gives the Čech to sheaf comparison required here directly on compact Hausdorff spaces. One can use the alternating complex with indices in increasing order. In the support argument a finite relative open refinement on the compact set of nonzero germs extends by taking ambient open representatives and intersecting each with its assigned shrunken parent. Add the shrunken parents minus that compact set. The order bound is needed only on the compact set. Off it, every component restricts to zero wherever the new intersections occur, since each lies inside the corresponding shrunken intersection. Thus no closure of a nonclosed stratum ever enters the dimension estimate.
* [Stacks, Lemma 20.18.1](https://stacks.math.columbia.edu/tag/09V4) computes the higher direct image stalks on the fibers. A map between these compacta is closed and separated and its fibers are compact. Take the constant integer ring sheaf for the module formulation. Leray is first quadrant here, so vanishing above the total degree bound at its second page implies the claimed abutment vanishing.
* For a closed \(A\subset Z\), write \(\mathcal I\) for the kernel of the constant integer sheaf mapping to the pushforward of that on \(A\). Sections over \(U\) are locally constant integer functions vanishing on \(U\cap A\). The relative nerve cochain complex for a finite open cover and its restriction to \(A\) injects into the Čech complex of \(\mathcal I\), as the componentwise constant sections. Any finite cochain in the latter becomes componentwise constant on refinement. First shrink the cover with closures inside parents. Each original section on an intersection is constant on sufficiently small subsets of the corresponding compact intersection of shrunken closures, by compactness and discreteness. Take a common sufficiently fine mesh refining the shrink. This proves surjectivity after refinement for cocycles, and applying the same argument to primitives proves injectivity in the limit. The complex therefore computes the relative integer Čech groups needed for Alexandroff.

The countable stability argument in (M1) works also when the observables in distinct slots live on different compacta. For each proposed number of new tests, the missing tuples form a dense countable intersection of open sets under the negation in Section 1.3. Project the intersection of each such open dense set with each basic open cylinder of the new tests onto the fixed tail space. These projections are open dense, proving the required residual assertion simultaneously for all the finitely many choices. If there are no new tests the test space is a singleton. The source of the restricted map for (M2) is compact, and its strata are sigma-compact even though the sets of exact fiber dimensions need not be. No interchange between optimizing a total and forcing a prescribed schedule is necessary.

## 2. Two different systems

For \(D,F>0\) finite and positive integer covering dimension caps \(d,e\), put \(a=\min(d,e)\). Then the lower endpoint (M4) equals
\[
        \boxed{\max(D,F)+\left\lceil\frac{\min(D,F)}a\right\rceil.}
\]
Suppose \(D\le F\). At paired entries \(r,s\), the loss from \(r+s\) is at most \(\min((r-1)_+,a-1)\le (1-1/a)r\). Sum and round. For equality, split \(D\) into \(\lceil D/a\rceil\) positive parts in nonincreasing order bounded by \(a\), use them in both lists, and append \(F-D\) ones to the second. The monotone layer construction in Section 2.3 of the meeting note gives exactly the asserted value.

The dimension types used in (M5) and (M6) satisfy the [Bockstein alternatives, realization and product formulas, Theorems 2.2–2.6](https://arxiv.org/pdf/1112.1974#page=4). In particular the minus decoration is used only from value two upwards. For the lower bound, if no field sees the full dimension \(r\), an extremal localized group has mod-prime value \(r-1\) and a plus decoration. A positive-dimensional other factor of mod-prime value one cannot have a minus decoration, since that would give Prüfer dimension zero. In the realization at the varying prime, singular factors with minus decoration produce a minus again, and if both are regular the dimension is two at that prime. The formula therefore includes the cases with a one-dimensional layer. Product layer dimensions remain exactly the costs of their transitions because the extra Cantor coordinates have dimension zero and every nonempty fiber contains a copy of the entire compactum excluding that coordinate. Changing one first-family layer by one step changes each starting-pair sum by at most one, so taking the maximum cannot miss an intermediate integer.

## 3. Cartesian powers of the same map

**Theorem MR.** Fix an integer \(k\ge1\), a finite positive integer \(D\) and an upper bound \(d\ge2\) on state-space dimension. For \(D(T)=D\), the possible values of \(D(T^{\times k})\) are all the integers in
\[
 \boxed{\left[kD-(k-1)\lfloor D/2\rfloor,\ kD\right].}
\]
Every value occurs for an eventually constant system of covering dimension at most two. For cap one, the only value is \(kD\). For \(D=0\) or infinity the elementary product bounds suffice.

**Lower bound.** A nonempty compactum \(K\) of dimension \(r\ge2\) satisfies
\[
                      \dim K^k\ge k(r-1)+1.
\]
Either a field sees dimension \(r\), or there is a prime of type \((r-1)^+\). In the latter case the product has type \((k(r-1))^+\) there. For \(r=1\) every field sees one, and for \(r=0\) the product dimension is zero. This bound extends to sigma-compact sets by taking compact pieces realizing finite dimensions. For the present proof it suffices that the bound for \(r\) holds whenever the dimension is at least \(r\).

Use one optimal chain in (M1) synchronously in all copies. At each step the current source contains the Cartesian power of the corresponding source of that chain. Apply the preceding bound to the power of each fiber and at the final step to the power of the last source. Relative to \(kD\), this loses at most \(k-1\) for each entry of size at least two. There are at most \(\lfloor D/2\rfloor\) such entries. The upper bound follows from subadditivity.

**All values via initial delays.** Write \(t=\lfloor D/2\rfloor\), \(s=D-2t\). Use a compactum \(B\) of dimension two with rational dimension one and type \(1^+\) at every prime. This is the type \(B_2\) of [Dranishnikov and Levin, Section 2](https://arxiv.org/pdf/1112.1974#page=6). The realization theorem gives such a compactum, and
\[
 \dim(B^j\times[0,1]^i)=j+i+\mathbf 1_{j>0}
 \quad(i,j\ge0)
\]
by the same type formulas, with empty powers interpreted as points.

Use the finite tower of Section 2.3 of the meeting note with \(l\) initial layers carrying a point, then \(t\) layers carrying \(B\), then \(s\) layers carrying an interval, followed by the fixed terminal point. As there, **every** nonterminal layer is multiplied by a Cantor set, including the dimension-zero initial layers. Its Cantor coordinate maps onto the whole next layer. This gives \(D(T)=2t+s\).

In a product starting at arbitrary layers, each visit to a \(B\) or interval layer contributes one per visiting copy, plus one additional unit at every instant occupied by at least one \(B\). The former contributions sum to at most \(k(t+s)\). The occupied instants all lie between zero and \(l+t-1\) and number at most \(kt\). These upper bounds apply to the optimum by finite stability over starting layers and the bound at each time from its layer dimension. Each fixed choice of starts realizes the sum of its layer dimensions by (M1), since all successive layer fibers contain the respective product compacta.

If \(t>0\), start the copies at layers giving delays in \([0,l]\) before their first \(B\). The delays \(\min(jt,l)\), \(0\le j<k\), give a union of length \(\min(kt,l+t)\) of occupied integer instants, retaining every positive-dimensional layer in every copy. Thus this one tower has the simultaneous profile
\[
           D(T^{\times k})=k(t+s)+\min(kt,l+t)
                     \quad\text{for every }k\ge1.
\]
The formula also holds for \(t=0\). Varying \(l\) from zero through \((k-1)t\) proves the interval assertion. For example, two systems of equal cost \(D\) with no ambient restrictions can have product cost \(D+1\), whereas the Cartesian square of a single system has cost at least \(\lceil3D/2\rceil\).

## 4. Several independently chosen systems

The argument for (M4) also yields a finite integer optimization for any number of separate factors. Given finite positive costs \(D_i\) and positive integer caps \(d_i\), choose integers \(\lceil D_i/d_i\rceil\le u_i\le D_i\) and a nonincreasing list of nonnegative integers \(H_j\), of length \(\max_i u_i\), bounded by \(\max_i(d_i-1)\). Require
\[
             \sum_{j\le u_i}\min(H_j,d_i-1)\ge D_i-u_i
                  \quad\text{for each }i .
\]
The possible costs fill the integer interval from the minimum of \(\sum_i u_i+\sum_j H_j\) through \(\sum_i D_i\).

Indeed at each time, repeated application of (M5) gives at least the number of positive entries plus the largest excess over one among them, using zero excess at an empty time. Synchronize optimal chains and sort the successive largest excesses in decreasing order. Taking the first \(\max_i u_i\) values gives feasible \(H\), since each factor has only \(u_i\) positive entries, each with excess bounded by its own cap minus one. This proves the lower bound.

For realization put a one in each of the first \(u_i\) positions of row \(i\). Greedily distribute \(D_i-u_i\) extras from left to right with respective capacities \(\min(H_j,d_i-1)\) there. Each resulting list is nonincreasing. Use one private prime per row and the compacta of Section 2.1 of the meeting note, regular of value one elsewhere and minus of the specified size at that prime for dimensions above one. The product dimension equals the number of active layers plus the largest excess, as is seen at a maximizing private prime. Starting all towers at their first layers maximizes the cost by monotonicity. It attains the minimum by the preceding bound.

Finally introduce a new common prime at which each positive layer changes separately from regular one through successive minus values up to its specified size. At every stage each starting tuple's cost can increase by at most one per change. Indeed the additional candidate product dimension at that prime is just the sum of its mod-prime values on active layers, and the changing layer is visited at most once. The maximum thus passes through every integer up to full additivity. All constructions have bounded termination time.
