# Sparse graph checks and the two-sided obstruction to single-state recovery

## RT1. Audit of [T1 and T2](traces.md)

I find no blocking issue in the sparse graph or the zero-entropy cases.

* In T1 the unique integer lag for each offset uses irrationality. Anchor plus offset lies inside the chart, so blanks arise only from negative absolute times. The bounded-gap argument uses the last sampled time **before** a time to be estimated, followed by uniform continuity of finitely many forward iterates. There is no invertibility assumption. Finite initial anchors and the fixed ignored initial segment contribute zero exponential rate even at zero entropy.
* In T2, if two inputs agree to length \(m\), either the first illegality within those \(m\) letters is common or both retain all \(m\). Thus the prefix retraction has the claimed continuity. If \(X\) is finite, a length distinguishing its members also makes the retraction constant on all cylinders of that length, including those with an illegal prefix. The Cantor chart is then piecewise linear with finitely many pieces.
* For infinite \(X\), branching at **each** depth follows from forward invariance. Otherwise the current length-\(m\) word fixes the entire remaining future, so \(X\) is finite. No lower bound on the frequency of branching words is needed. Just one supplies \(p^{N-\lfloor\sqrt N\rfloor}\) disjoint horizontal intervals with a vertical oscillation of order \(b^{-\lfloor\sqrt N\rfloor}\) or larger. The width \(L_N\) gives the lower box exponent two, even for the countable compact subshift consisting of the all-zero state and the sequences with exactly one 1. That example has entropy zero and Hausdorff graph dimension one by countable stability over the horizontal levels and linear gaps.
* The fiber mass estimate uses an interval of **length** less than \(g_N\). For a ball of radius \(r\) use its projected length \(2r\), changing only the Frostman constant. At zero entropy the lower bound comes from projection alone. For the germ, the maximal horizontal intervals on the lower ray and the unique upper-ray contact of each excursion fix the linear normalization. The frame retains labels. T2 is not an invariant of arbitrary topological conjugacy.

## RT2. Same dimension tests at every scale, different topological dynamics

Let \(X=\{0,1\}^{\mathbb Z}\), \(T\) the left shift, and \(d(x,y)=2^{-\min\{|i|:x_i\ne y_i\}}\) off the diagonal. The leading functional \(\mathcal R\) in [O1](single-state.md) uses arbitrary strictly positive continuous **single-state** costs. On a zero-dimensional compact space the meeting bound is zero, so [P6](pressure.md) gives
\[
 \mathcal R_T(u)=\sup_{\nu\in\mathcal M_T}\frac{h_\nu(T)}{\int u\,d\nu},
 \qquad \dim_{\mathrm{opt},T}(cu)=\mathcal R_T(u)/c
\]
for every \(c>0\), where the second quantity is the attained optimum for the local Lipschitz cap \(\exp(cu)\).

**Theorem RT.** There is a bi-Lipschitz homeomorphism \(S\) of this very shift space such that

1. \(Sx=T^{k(x)}x\) with \(k(x)\in\{-3,1,3\}\), and \(k\) can be chosen continuous everywhere except at the all-zero fixed point.
2. The two maps have exactly the same invariant Borel probabilities, with identical entropies measure by measure. They also have the same individual finite periodic orbits as sets.
3. \(S\) is not expansive. In particular it is conjugate neither to \(T\) nor to its inverse.

Thus the single-state experiment can fail even **up to conjugacy**, with positive entropy, full recurrence of the observed core, and a bi-Lipschitz competitor. All single-state costs at every scale agree. There is one common measurable conjugacy on a Borel set of full measure for **every** invariant probability.

### Construction on individual orbits

Think of \(T^i x\) as rooted at position \(i\) of the bi-infinite word \(x\). Every 1 is a marker. Between successive markers with \(m\) intervening zeros, number the zeros \(1,\ldots,m\) from the left marker. Put \(r=\lfloor m/6\rfloor\). Keep the markers and all positions \(j>3r\) in their ordinary order. Rearrange the first \(3r\) positions in triples
\[
          A_t=3t+1,\quad B_t=3t+2,\quad C_t=3t+3,\qquad 0\le t<r.
\]
The visiting order in this segment is
\[
 A_0,A_1,\ldots,A_{r-1},\
 B_{r-1},B_{r-2},\ldots,B_0,\
 C_0,C_1,\ldots,C_{r-1}.
\]
For \(r=0\) simply skip this segment. The map goes from a root to its successor in the new order. Thus every marker has displacement \(+1\). For an infinite zero tail after a last marker use every triple, with
\[
 A_t\mapsto A_{t+1},\quad
 B_t\mapsto B_{t-1}\ (t\ge1),\quad
 B_0\mapsto C_0,\quad C_t\mapsto C_{t+1}.
\]
The marker goes to \(A_0\). A left-infinite zero tail before a first marker keeps ordinary order, and the all-zero point is fixed with displacement chosen as \(+1\).

These rules define a permutation of integer positions on each word. In particular the semi-infinite final segment has an incoming path through the \(A\)'s and a separate bi-infinite path through the \(B\)'s and \(C\)'s. The rule is translation covariant, and on a periodic word it gives a cyclic permutation modulo its primitive period. Thus \(S\) is a bijection on states, even on those orbits where its own visits split the original orbit.

**Regularity.** At a root let \(D\) be the distance to the nearest marker, or infinity. For finite \(D\) the displacement is determined by the window of radius \(D+12\). Indeed a zero with the right marker strictly nearer cannot be in the rearranged first half. Otherwise the left marker is known at distance \(j=D\). Membership of its triple \(t=\lfloor(j-1)/3\rfloor\) and the following triple requires only the tests \(m\ge6(t+1)\), \(m\ge6(t+2)\). The farthest test needs to see through position \(6(t+2)\) from the marker, at most \(j+10\) places to the right of the root. The same test works if no right marker is seen. If two states agree to radius \(N\), then either their displacements agree by this rule or both are zero throughout radius \(N-12\). In both cases their images agree to radius \(N-15\) for \(N\ge15\). This proves Lipschitz regularity. For the inverse, a proposed incoming position lies within three places. Compute the three possible successor tests at those positions, using radius at most \(D+18\) about the original root. The identical argument gives a Lipschitz inverse. Displacement cannot extend continuously at the all-zero state, as arbitrary deep \(A\) and \(B\) roots in nonperiodic words force distinct displacements.

**Measures and entropy.** Let \(E\) consist of the all-zero point and the states with infinitely many markers in both directions. This set is invariant for both maps. A nonzero word with a last marker has forward \(S\)-iterates tending to the all-zero state, by the displayed paths. One with a first marker and infinitely many later markers has backward \(S\)-iterates tending there. Recurrence for \(S,S^{-1}\) shows \(E\) has full measure for every \(S\)-invariant probability, and the same holds for \(T\). On \(E\) the two maps have the same orbits. Any Borel bijection on \(E\) moving each point within its orbit preserves every invariant probability, by partitioning according to its integer displacement, breaking ties on periodic points. Apply this in both directions to see the invariant simplexes agree.

There is even a canonical measurable permutation \(H\) of \(E\). In each finite gap send its \(i\)-th **visited** zero to the zero with ordinary index \(i\), and fix all markers and the all-zero point. It acts on rooted states by the resulting position change. It preserves every common probability and satisfies \(HS=TH\). This gives equality of all the measure entropies. All periodic orbits are in \(E\) and agree as sets, directly from the order within every gap.

**Failure of expansivity.** Root an infinite final zero tail at \(B_0\). For any prescribed \(R\) choose two distinct words identical from \(R+3\) places before their last marker onward, differing farther in the past. Both complete \(S\)-orbits remain on the \(B,C\) path in that tail, at matching positions at every time, and so are \(2^{-R}\)-close for all integer times. This precludes expansivity. By contrast the full shift is expansive. This proves RT.

## RT3. The residual rigidity and its exact regularity boundary

Here is a converse for the same two-sided setting. The only regularity required of the competitor in its first conclusion is Lipschitz regularity of the map, in addition to being a homeomorphism. The shift metric is as in RT2.

**Theorem RS.** Let \(T\) be the shift on an infinite transitive two-sided subshift of finite type, and \(S\) a Lipschitz homeomorphism of that space. Assume every \(S\)-invariant probability belongs to the closed convex hull of its positive-entropy ergodic probabilities. If \(\mathcal R_T=\mathcal R_S\), then for one choice \(V=T\) or \(T^{-1}\),

* \(Sx=V^{k(x)}x\) with a bounded integer displacement, locally constant away from finitely many periodic points.
* On a common invariant Borel set of full measure for **every** invariant probability, \(S\) is conjugate to \(V\) by a Borel orbit permutation. This permutation preserves every common invariant probability.
* If a continuous integer displacement exists, the conjugacy can be chosen on the whole space as a continuous orbit permutation with **continuous integer displacement**. In particular this holds automatically if the least period of \(T\) is greater than \(2\lfloor\log_2\operatorname{Lip} S\rfloor\).

Conversely such a full-measure orbit conjugacy on a set carrying all invariant measures of both maps gives equal data, provided the invariant simplexes agree. In particular this applies to any conjugation by a homeomorphic orbit permutation of \(T\) or its inverse. RT2 satisfies the invariant-measure hypothesis, so ordinary Lipschitz regularity cannot replace the continuity of the displacement in the last assertion.

### Proof

**Periodic constraints.** By the order-minimal argument following [P9](pressure.md), the closed convex hull of the normalized minimal elements of the recovered cone is the entire invariant simplex for each map. For \(T\), positive-entropy ergodic probabilities approximate every ergodic probability. In a one-step irreducible presentation, take a long word with the desired empirical averages of finitely many cylinder tests. Append a bounded connector back to its first symbol. At that symbol there are two distinct closed paths of equal length, by irreducibility and branching, repeating paths to equalize lengths. Append either path independently with fair probabilities and average over all phases of the resulting equal-length blocks. This is ergodic, has positive entropy and approximates the prescribed averages, since only bounded end pieces are lost. There are finitely many possible starting symbols. Recoding a higher-step presentation by blocks gives the same density. Thus the two invariant simplexes coincide. On every finite \(T\)-orbit its uniform probability is extremal, hence \(S\) permutes that orbit in a single cycle.

**A bounded displacement from Lipschitz regularity.** Here are symbolic details of the second-excursion method of [A1](anosov.md). Fix a periodic orbit \(P\). Points \(z\) agreeing in both remote tails with phases of \(P\) and not themselves on \(P\) are dense, by joining words with admissible connectors. The closure of the orbit of any such \(z\) is its orbit together with \(P\). Periodically repeat a long central segment, using the periodic tails to join the two ends by an appropriate extra phase segment. Every fixed-width window of this periodic word occurs in \(z\) or \(P\) for sufficiently large segment length. By periodic containment \(Sz\) lies in that closure. The points with \(Sz\notin P\) are dense among these tests since \(S\) is a homeomorphism preserving \(P\).

Write \(Sz=T^jz\). Choose another doubly asymptotic word \(w\) not on the orbit of \(z\), possible by density and the fact that the countable closed orbit closure has empty interior. For \(j\ge0\) insert the excursion of \(w\) far to the right of the excursion of \(z\), matching phases of \(P\) in the intervening gap. The resulting \(z_l\) agrees with \(z\) up to arbitrarily far positive indices and is different from \(z\). In the union of the two orbit closures \(T^jz\) is isolated. Choose a finite central window uniquely singling it out there. In \(z_l\) this window occurs only at \(j\) for large \(l\), because any such window sees at most one excursion and the remaining windows are periodic. By continuity \(Sz_l=T^jz_l\). The nearest differing place of \(z_l,z\) is then closer by exactly \(j\) under \(S\). For \(j<0\) insert \(w\) far to the left instead. Thus
\[
                 2^{|j|}\le\operatorname{Lip} S .
\]
Density and closedness give \(Sx=T^{l(x)}x\) everywhere with \(|l|\le B=\lfloor\log_2\operatorname{Lip} S\rfloor\). Choose any allowed value at the finitely many ambiguous points of period at most \(2B\). Off them the choice is unique and locally constant.

**Signed crossing count.** The permutation
\[
       \pi_x(i)=i+l(T^i x),\qquad i\in\mathbb Z,
\]
is bijective for aperiodic \(x\) by bijectivity of \(S\) and orbit containment. For a periodic word it is a lift of a permutation modulo its period and commutes with translation by that period, also giving bijectivity. Define the integer
\[
 I(x)=\#\{i<0:\pi_x(i)\ge0\}-\#\{i\ge0:\pi_x(i)<0\}.
\]
Moving the cut one place leaves this unchanged since a permutation has one incoming and one outgoing edge there. Thus \(I\) is \(T\)-invariant. It uses only indices within \(B\) of zero, so is continuous at every aperiodic point. A dense orbit gives a single constant \(I\) at all those points. For any nonatomic invariant probability \(\nu\),
\[
                      \int l\,d\nu=\int I(x)\,d\nu=I .
\]
This follows by summing the crossing indicators, moving each root to zero by invariance and using the tail sums of the positive and negative parts of \(l\).

Take a nonatomic ergodic probability \(\nu\), ergodic for both maps by equality of the simplexes. The successive positions \(b_n=\pi_x^n(0)\) satisfy \(b_n/n\to I\) almost surely by Birkhoff for \(S\). The integer \(I\) cannot vanish. Indeed an aperiodic \(T\)-point cannot be \(S\)-periodic since the uniform law of its finite cycle would be \(T\)-invariant. Thus \(b_0,\ldots,b_n\) are distinct, impossible if their range is \(o(n)\).

For a positive-entropy ergodic \(\nu\), the \(S\)-partition reading the displacement and the whole symbol window of radius \(B\) is finite and measurable. Its first \(n\) names determine the positions and all letters between 0 and \(b_{n-1}\), since no jump exceeds \(B\). With probability tending to one these include the fixed block from zero in the sign direction of \(I\) of length \(\lfloor (|I|-\epsilon)n\rfloor\). Conditional on the names the missed entropy of this fixed block is \(o(n)\), by using the full block alphabet bound on the exceptional names. Consequently
\[
                         h_\nu(S)\ge |I|h_\nu(T).
\]
Take the supremum over the positive-entropy ergodic probabilities of \(T\). The constant test gives equal finite positive topological entropies, forcing \(|I|=1\).

**Sorting the visits.** Reverse the underlying shift coordinates if needed, writing \(V=T^{I}\), \(k=I l\). From now on \(\pi_x\) denotes the corresponding permutation in \(V\)-coordinates. For every nonatomic ergodic probability the forward and backward displacements have slope one, almost surely. Take the Borel set of aperiodic points where this holds also at every \(V^j x\). It has full measure for every nonatomic invariant probability by ergodic decomposition. On such a point the permutation of \(\mathbb Z\) consists of one path. Indeed each forward path visits \(N-o(N)\) positions in \([0,N]\) by its slope and injectivity. Two distinct paths could not do so disjointly.

Let \(A_x=\{\pi_x^{-n}(0):n\ge1\}\) be the strict predecessor positions. It differs from the negative half-line in only finitely many positions by the slopes on the two ends and exhaustion of \(\mathbb Z\). Put
\[
 g(x)=\sum_{i\in\mathbb Z}(1_{A_x}(i)-1_{i<0}),\qquad Hx=V^{g(x)}x.
\]
The relation \(A_{Sx}=(A_x\cup\{0\})-k(x)\) gives
\(g(Sx)=g(x)+1-k(x)\). Thus \(HS=VH\). It is a bijection on each orbit because both enumerations exhaust that orbit once. The inverse is Borel by searching the countable orbit. On periodic orbits conjugate the two single cycles by choosing one starting state on each. This proves the common full-measure assertion.

Finally, for a continuous integer displacement the crossing count is continuous everywhere, so has the same value also on periodic points. The integral identity then holds for every invariant probability. Since all \(S\)-invariant probabilities integrate \(k\) to one, the forward and backward slopes converge to one **uniformly** by compactness of empirical measures. The preceding path proof now applies to every lifted permutation, including periodic words. Only a bounded number of forward and backward iterates can contribute discrepancies in \(g\), uniformly, so \(g\) is continuous. The resulting continuous bijection is a homeomorphism by compactness.

In the converse, a Borel orbit permutation preserves each invariant probability by the countable displacement partition. Conjugacy therefore identifies every measure entropy. For a global homeomorphic orbit permutation \(H\) of \(T\), all \(T\)-invariant probabilities are fixed by \(H\) and \(H^{-1}\), and conjugacy gives equality of the simplexes automatically. This proves RS.
