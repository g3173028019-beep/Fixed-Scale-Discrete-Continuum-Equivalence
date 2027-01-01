# When a countable graph of dimensions determines the dynamics

The unlabelled graph in [the full-algebra theorem](common.md) uses uncountably many measurable events. There is a countable version with a sharp distinction between dynamics and mass. For a zero-dimensional compact system the clopen sets supply the vertices intrinsically.

* The **raw positive-dimension graph** of clopen histories determines the topological system on the closure of the positive-entropy supports. No subevent test needs to be built into the arcs.
* For a specified ergodic full-support law of positive entropy, the raw graph of its clopen experiments determines the topological map. One extra bit per vertex determines the measure as well. In the uniquely ergodic case the raw graph already suffices.
* A countable dense family without closure under pullback can fail even if its Boolean operations and masses are known. And there are mixing binary processes where no procedure that always stops after finitely many adaptive, exact, finite-window dimension queries can determine the measured system, even given the entire raw graph in advance.

All observations use integer ticks with one fixed positive duration. The ternary carrier below is a convention. Its role is only to turn entropy into dimension. No zero-entropy factor, generating partition or spatial coordinate is supplied to the graph decoder.

## 1. Two graphs and a common reconstruction theorem

For a clopen event \(D\) of a continuous map \(T:X\to X\) on a compact metrizable zero-dimensional space, write
\[
     \phi_D(x)=\sum_{j\ge0}2\,3^{-j-1}1_D(T^jx),\qquad F D=T^{-1}D.
\]
The vertices are the clopens. There are countably many by compactness and a countable clopen base. Use either of the following raw directed graphs, allowing loops:
\[
\begin{aligned}
 A\longrightarrow B \quad &\Longleftrightarrow\quad
       \dim_H\phi_{A\cap FB}(X)>0
                 &&\text{(topological graph)},\\
 A\longrightarrow B \quad &\Longleftrightarrow\quad
       \dim_H(\phi_{A\cap FB})_*\mu>0
                 &&\text{(measured graph)} .
\end{aligned}                                                     \tag{C1}
\]
The second dimension belongs to the Stieltjes measure of the associated distribution function. Here \(\mu\) is invariant and ergodic. In each graph the only input after formation is the directed incidence relation.

Let \(h_\nu(D)\) denote the entropy rate of the indicator of \(D\). For ergodic \(\mu\) the second dimension equals \(h_\mu(D)/\log3\) with \(D=A\cap FB\), by Shannon–McMillan–Breiman and separation of the two digits. The first equals \(\max_{\nu\ {\rm ergodic}} h_\nu(D)/\log3\). Indeed write \(W_n\) for the number of realized length-\(n\) words. Submultiplicativity gives a growth rate \(h_*\), and cylinder covers give the dimension upper bound \(h_*/\log3\). For a direct [variational argument](https://www.cambridge.org/core/books/abs/foundations-of-ergodic-theory/variational-principle/B529A8C14D263DC4FAD5654783DCF8C6), put equal mass on one representative of each word, then average the first \(n\) forward images of this measure to form \(\nu_n\). For fixed \(q\), split words into \(q\)-blocks at each of the \(q\) offsets. Subadditivity and concavity give
\[
 q\log W_n\le nH_{\nu_n}(D^q)+2q^2\log2,
\]
where \(D^q\) denotes the length-\(q\) name partition. Any weak limit is invariant, and the block probabilities pass to the limit by clopenness. Thus its indicator entropy rate is \(h_*\). Ergodic decomposition gives an ergodic maximizer, proving the reverse dimension bound.

**Theorem C1.** If
\[
       X=\overline{\bigcup_{\nu\ {\rm ergodic},\ h_\nu(T)>0}
                         \operatorname{supp}\nu},                  \tag{C2}
\]
every isomorphism between topological graphs in this class comes from a topological conjugacy. Conversely every such conjugacy induces a graph isomorphism. If (C2) fails, identify vertices with equal incoming neighborhoods. Unless the graph is edgeless, this quotient recovers exactly the restriction to the closed set on the right of (C2).

**Theorem C2.** For measured graphs with \(\mu\) ergodic of positive entropy and full support, every graph isomorphism induces a topological conjugacy. More generally, let \(T\) be a positive-entropy ergodic endomorphism of a standard probability space. Let \(\mathcal A\) be any countable Boolean algebra of events modulo null sets, dense in measure, with \(F\mathcal A\subseteq\mathcal A\). Its raw measured graph recovers both the Boolean order on \(\mathcal A\) and \(F\) on \(\mathcal A\). This does not require \(F\) onto, nor density of the zero-entropy events of \(\mathcal A\) in the Pinsker algebra.

For clopens, order recovers the compact space by Stone duality. Each point is its ultrafilter of clopen neighborhoods, and compactness and separation give exactly one point for every ultrafilter. Pullback determines the point map. The measured version of C2 can lose the probability, as Section 5 shows.

## 2. Proof of C1 and C2

In C1 first suppose (C2) holds. Use \(\mathcal A=\operatorname{Clop}(X)\) and take the family \(\mathcal M\) of all positive-entropy ergodic invariant measures. In C2 take \(\mathcal M=\{\mu\}\). Both settings have the same three properties:

1. Every nonzero event of \(\mathcal A\) has positive mass under some \(\nu\in\mathcal M\), and \(\mathcal A\) is dense in measure for every such \(\nu\). In particular \(F\) is injective.
2. The family \(\mathcal P=\{D\in\mathcal A:h_\nu(D)=0\text{ for all }\nu\in\mathcal M\}\) is a Boolean subalgebra, since taking finite joins is subadditive in entropy. By stationarity \(D\in\mathcal P\) exactly when \(FD\in\mathcal P\).
3. An arc \(A\to B\) means \(A\cap FB\notin\mathcal P\).

**Local test.** Every nonzero \(D\in\mathcal A\) has a witness \(C\in\mathcal A\) with \(D\cap FC\notin\mathcal P\).

Choose \(\nu\in\mathcal M\) giving \(D\) positive mass. If there were no witness, all \(D\cap FC\) would belong to its Pinsker algebra \(\Pi_\nu\) for every \(C\in\mathcal A\), and by approximation for every measurable \(C\). Here \(|h_\nu(C)-h_\nu(C')|\le H_2(\nu(C\triangle C'))\) by the entropy chain rule, with \(H_2\) binary entropy. On an orbit let \(\tau\) be the first hitting time of \(D\). Given \(\tau=j\) and \(\Pi_\nu\), every symbol of any finite partition \(\alpha\) after time \(j\) is determined. For the symbol at time \(k>j\) use \(F^j(D\cap F(F^{k-j-1}A))\) for each atom \(A\). Thus
\[
 n h_\nu(T,\alpha)
 \le H_\nu(\alpha^n\mid\Pi_\nu)
 \le \log(n+1)+\mathbb E_\nu[\min(\tau+1,n)]\log|\alpha|=o(n).
\]
The first inequality follows by adjoining a finite zero-entropy partition under \(T^n\) and approximating \(\Pi_\nu\) as in [equation (2)](common.md). The last uses ergodicity. This contradicts positive entropy. In particular every nonzero event of the test algebra contains a subevent outside \(\mathcal P\).

### 2.1. Recovering the full event and the zero-entropy tests

For a vertex \(B\), let \(N(B)\) and \(O(B)\) denote the incoming and outgoing neighborhoods. Write \(B\preceq C\) when \(N(B)\subseteq N(C)\). Directly from the local test,
\[
 \begin{aligned}
 B\preceq C\quad\Longleftrightarrow\quad&
       B\subseteq C\ \text{ and}\\
     & (FB)\cap P\in\mathcal P
            \quad\text{for every }P\in\mathcal P,\ P\subseteq FC .
 \end{aligned}                                                      \tag{C3}
\]
Indeed a nonempty \(F(B\setminus C)\) contains a witness distinguishing the columns. For the second condition test the vertex \(P\). Conversely, whenever \(A\cap FC\in\mathcal P\), use \(P=A\cap FC\). Thus the columns are distinct and \(\preceq\) is a partial order.

The key to avoiding any completeness hypothesis on \(\mathcal P\) is
\[
                      N(D)=O(D)\quad\Longleftrightarrow\quad
                                      F^2D=D.                      \tag{C4}
\]
If the neighborhoods agree, take \(A=C\setminus FD\) for arbitrary \(C\in\mathcal A\). There is no arc \(A\to D\), hence none \(D\to A\). This says \((D\setminus F^2D)\cap FC\in\mathcal P\) for every \(C\). The local test gives \(D\subseteq F^2D\). Equality follows by preservation of each measure in \(\mathcal M\) and property 1. Conversely if \(F^2D=D\), then \(D\cap FA=F(FD\cap A)\), proving (C4).

Every vertex in (C4) is periodic and has zero entropy. The full event \(X\) is the greatest among these vertices in \(\preceq\), by (C3). Consequently the graph identifies \(X\) and then \(\mathcal P=\{P:P\preceq X\}\). Within \(\mathcal P\) this order is inclusion, so its Boolean operations are known. In fact \(P\preceq B\) is equivalent to \(P\subseteq B\) for any \(P\in\mathcal P\) and any \(B\).

### 2.2. Recovering all inclusions without a largest zero-entropy subevent

For \(P\in\mathcal P\), the relation \(A\cap P\in\mathcal P\) holds exactly when \(A,P\) have a common upper bound in \(\preceq\). For necessity take \(U=A\cup P\). If \(R\in\mathcal P\) lies in \(FU\), then
\[
        R\cap FA=(R\setminus FP)\cup(R\cap F(A\cap P))
                        \in\mathcal P.
\]
So \(A\preceq U\) by (C3), and \(P\preceq U\). Conversely, given such an upper bound \(U\), use \(FP\subseteq FU\) in (C3) to get \(F(A\cap P)\in\mathcal P\).

It follows that disjointness of \(A\) and \(P\) is intrinsic. Require the common upper bound just found and the absence of any nonempty \(R\in\mathcal P\) below both \(A\) and \(P\). This also identifies \(A\subseteq P\) using \(P^c\). In particular the graph now knows the following two tests for every \(P\in\mathcal P\):
\[
 \begin{aligned}
 P\subseteq FB
   &\ \Longleftrightarrow\quad
       \text{every }A\subseteq P,\ A\notin\mathcal P,\text{ has }A\to B,\\
 P\cap FB=\varnothing
   &\ \Longleftrightarrow\quad
       \text{no }A\subseteq P\text{ has }A\to B.
 \end{aligned}                                                     \tag{C5}
\]
A failure of either set condition gives a nonempty difference or intersection containing a witness. Crucially (C5) is valid even when a zero-entropy test contained in \(FB\) has no preimage in the test algebra.

Ordinary inclusion \(B\subseteq C\) is now equivalent to both requirements below:

1. Every \(P\in\mathcal P\) contained in \(FB\) is contained in \(FC\).
2. Whenever \(D\preceq B\) and \(FD\) is disjoint from every \(P\in\mathcal P\) contained in \(FC\), then \(D\preceq C\).

Both conditions use only (C3)–(C5) as graph tests. Necessity follows from (C3). If the first holds but \(B\not\subseteq C\), take \(D=B\setminus C\). Then \(FD\) is disjoint from every \(P\in\mathcal P\) contained in \(FB\), so \(D\preceq B\). It is also disjoint from every such \(P\) contained in \(FC\). Yet \(D\not\preceq C\), contradicting the second condition.

Finally \((FB)^c\) is the largest \(A\) in ordinary inclusion such that no subevent of \(A\) has an arc to \(B\). This follows from the local test and \(FB\in\mathcal A\). All Boolean operations and the oriented dynamics are recovered.

If (C2) fails, write \(Z\) for its right side. Every clopen of \(Z\) extends to one of \(X\) by clopen separation of disjoint compact sets. The graph factors through this restriction by the dimension formula in Section 1. If \(Z\ne\varnothing\), the restricted system satisfies (C2), and its incoming neighborhoods are distinct by (C3). Hence equal columns mean exactly equal restrictions, giving the quotient claim. If \(Z=\varnothing\), the graph is edgeless. This completes both theorems.

## 3. Recovering the probability with one extra bit per vertex

**Theorem C3.** Under the hypotheses of C2, color an event \(D\) if
\[
                     h_\mu(D)>\tfrac12\sup_{A\in\mathcal A}h_\mu(A).
                                                                    \tag{C6}
\]
The colored graph determines the probability on the recovered algebra, and thus the measured endomorphism up to isomorphism. For clopens it is a complete invariant of measure-preserving **topological** conjugacy in the stated class. Any fixed fraction strictly between zero and one works.

The threshold is positive by the local test, and some vertex \(H\) is colored. Once the Boolean algebra and \(F\) have been decoded, the events
\[
           U_{n,t}(D)=
            \left\{n^{-1}\sum_{j=0}^{n-1}1_{F^jD}>t\right\}
\]
are given by finite Boolean operations. For rational \(0\le t\le1\), the event \(H\cap U_{n,t}(D)\) converges in measure to \(H\) if \(t<\mu(D)\), and to the empty event if \(t>\mu(D)\), by ergodicity. Entropy continuity gives the intrinsic formula
\[
  \mu(D)=\sup\big(\{0\}\cup
   \{t\in[0,1]\cap\mathbb Q:
         H\cap U_{n,t}(D)\text{ is eventually colored}\}\big).       \tag{C7}
\]
No decision at equality matters. Completion in symmetric-difference distance now gives the whole probability algebra and its endomorphism. In the clopen setting the conjugacy from C2 preserves the recovered Borel measure. Every numerical measured graph also supplies (C6) by taking dimensions against the full vertex.

If the recovered compact model is uniquely ergodic, its measure is already determined by C2. In particular, by the [Jewett–Krieger theorem](https://par.nsf.gov/servlets/purl/10527584) every positive-entropy ergodic automorphism of a standard probability space admits a choice of such a Cantor model. Choosing a model is additional structure. Two models of one measured automorphism need not be topologically conjugate.

A different obstruction prevents a functorial choice of a dense countable family for all measured systems. Take the product of a two-sided fair Bernoulli shift and an irrational circle rotation. It is ergodic, as seen by expanding invariant functions in circle Fourier modes and using mixing of the shift. The commuting circle translations act continuously on events in the metric of symmetric difference, by \(L^1\) translation continuity. An equivariantly assigned countable family would contain the whole orbit of each member. A connected subset of a countable metric space is a singleton, so every chosen event would be fixed by the rotations and would ignore the circle coordinate. Such a family cannot be dense. Clopens are intrinsic when a zero-dimensional topology is part of the system.

## 4. Density alone fails even with the labels retained

**Proposition C4.** Fix any countable dense Boolean algebra in an atomless standard probability space. There exist two invertible ergodic systems of different positive entropies on this very space whose raw measured graphs agree on that algebra, vertex by vertex.

Use two-sided fair Bernoulli shifts on two and three symbols, transported to the same probability space. In each shift every event \(D\) with mass strictly between zero and one has positive indicator entropy. Indeed approximate it by a finite-window event \(C\) with \(H_2(\mu(D\triangle C))<H_2(\mu(C))\). At a stride \(l\) longer than the window, \(C\) has independent samples. Thus \(l h_T(D)\ge h_{T^l}(D)>0\) by the entropy continuity estimate.

For either shift \(T\), simultaneously arrange
\[
                   \mu(UA\cap T^{-1}UB)>0                         \tag{C8}
\]
for every pair \(A,B\) of nonempty members of the given algebra, using an automorphism \(U\) of the probability space. Enumerate the pairs and start with the identity. If (C8) fails at a stage, choose an arbitrarily small positive \(D\subset UA\) with \(D\cap TD=\varnothing\). Such a set exists since the fixed-point set is null and a countable separating family distinguishes a point from its image. The image \(TD\) is disjoint from \(UB\). Swap \(TD\) with a set of equal mass inside \(UB\setminus D\) by a measure-preserving involution and postcompose \(U\) with it. The altered \(UA\) still contains \(D\), and the altered \(UB\) contains \(TD\).

Choose the support budget of successive swaps to decrease at least geometrically by a factor two. After achieving overlap \(d>0\) at any stage, take the next budget below \(d/8\). All later changes to that overlap then total at most \(d/2\). The summable supports imply almost sure eventual constancy of the partial maps at each typical point and likewise of their inverses. Their limits preserve measure and are mutual inverses modulo null sets. This proves (C8).

Conjugate each shift back by its corresponding \(U\). Every pair of nonempty vertices has an arc except \((X,X)\), since the tested intersection has positive probability and can have probability one only when both events are full. The two labelled graphs and the given masses are identical, although the dynamical entropies are \(\log2\) and \(\log3\). The pullback-closure hypothesis of C2 therefore has real content.

## 5. Even adaptive finite numerical tests can fail

**Theorem C5.** There is a compact Hilbert cube of pairwise nonisomorphic mixing, positive-entropy, full-support stationary laws on the **one-sided binary shift**, all giving the same labelled raw clopen graph. Even with this graph supplied, no adaptive procedure can identify every measured endomorphism in the family and terminate on every input after finitely many exact numerical queries of the following kind:

* choose a finite-window, finite-alphabet observation and any fixed positive integer stride,
* obtain the information dimension of its separated equal-ratio history law.

Independent randomness in a fixed memoryless readout of the chosen window is allowed. The obstruction holds more generally for any queries that are continuous real functions on this parameter cube when the query is held fixed. There is no uniform bound on the number of steps assumed, and future query choices need not depend continuously on past answers. A countable collection of numerical clopen dimensions suffices by C2 and C3.

### 5.1. A binary family with an identifiable infinite parameter

Fix pairwise disjoint nondegenerate closed subintervals \(I_j\subset[1/4,1/3]\), \(j\ge0\). For \(q=(q_j)\in\prod_j I_j\), construct a stationary Markov chain on nonnegative integers **in reverse time**, with transitions
\[
       j\longmapsto 0 \text{ with probability }q_j,\qquad
       j\longmapsto j+1 \text{ with probability }1-q_j .
\]
Its invariant weights \(\pi_j\) are proportional to \(\prod_{i<j}(1-q_i)\), including the empty product one. All are positive, with a common geometric tail. The common probability \(1/4\) of a reset gives mixing by coupling. Let \(J_i\) be the two-sided stationary states indexed by forward time and retain only \(X_i=1_{\{J_i=0\}}\) for \(i\ge0\). Mixing passes through reversal and projection.

Almost surely \(J_i\) is the number of zeros starting at \(i\) before the next one, by the allowed transitions. In particular
\[
               \Pr_q(X_0=1\mid X_1,X_2,\ldots)=q_{J_1}.           \tag{C9}
\]
Every finite binary word has conditional probability bounded below by \(4^{-l}\) given its strict future, where \(l\) is its length. Hence every law has full support and positive entropy. Every nonempty proper clopen \(D\) has positive indicator entropy. At a stride \(l\) covering the window, conditioning on the whole future from index \(l\) leaves both outcomes with positive probability by the same bound. This lower-bounds the entropy rate of the stride-\(l\) indicator, which is at most \(l h_\mu(D)\). All arcs in (C1) therefore depend only on the clopen sets and shift, identically across this cube.

Yet the systems are pairwise nonisomorphic as measured endomorphisms. Disintegrate the probability over the image under the shift. A measurable conjugacy must transport the conditional measures on the preimage fibers, by uniqueness of disintegration. The smaller of their two atom masses has distribution \(\sum_j\pi_j\delta_{q_j}\) by (C9). Each interval \(I_j\) contains exactly one atom of this law, recovering \(q_j\). These parameters distinguish the endomorphisms even after forgetting their alphabet and topology.

### 5.2. Continuity of every fixed query

All finite digit probabilities vary continuously in the product topology on the \(q_j\), by the formula for \(\pi_j\), finite transitions and the uniform geometric tail. Thus so do the finite output probabilities of any fixed experiment. For its stationary process \(Y\),
\[
        0\le H(Y^n)-nh(Y)
          = I(Y_{[0,n)}\,;\,Y_{[n,\infty)})\le C                 \tag{C10}
\]
uniformly in \(q,n\). Indeed the equality follows from the reverse entropy chain rule. At the boundary in input time, condition on a fixed-length segment of the Markov states covering the overlap of the last input window on the left with the first on the right, and at least one separating state if there is a gap. This makes the two output strings conditionally independent. The segment has uniformly bounded entropy because each \(J_i\) has a common exponential tail. Independent readout seeds on opposite sides preserve conditional independence. Hence \(h(Y)\) is a uniform limit of continuous functions. The requested dimension divides this rate by the fixed negative log contraction ratio. Mixing also gives exact dimensionality.

### 5.3. An adversarial branch which cannot terminate

Here is the topological argument in full. Call a compact metric space \(K\) strongly infinite dimensional if it has an infinite sequence of pairs of disjoint closed sets \((A_i,B_i)\) such that for every finite subfamily, any continuous functions to \([-1,1]\) taking the values \(-1,+1\) on the respective sides have a common zero. The Hilbert cube has this property by its opposite coordinate faces. For a finite selection freeze the other coordinates and apply Brouwer's fixed point theorem to the map subtracting the vector of functions from the coordinate vector and clamping back into the cube. The prescribed signs rule out all boundary fixed points.

**Fiber lemma.** Every continuous real function \(f\) on such a \(K\) has a strongly infinite-dimensional fiber.

Split the indices of the pairs into two infinite sets, called red and blue. If no fiber has the property, then for each \(t\in f(K)\) and each color there are finitely many pairs of that color and continuous functions on \(f^{-1}(t)\) satisfying the prescribed signs but having no common zero there. Extend each function to \(K\) with the same signs, first adjoining both closed sides with their prescribed values and then using the Tietze extension theorem. By compactness the simultaneous-zero set still misses the preimage of some open interval about \(t\).

Take a finite interval cover of the compact range for each color from these neighborhoods. Subdivide a bounded interval containing \(f(K)\) into sufficiently short closed intervals of alternating colors. By the Lebesgue number property, the intersection of each small interval with the range fits in a cover member of its assigned color. Use the corresponding functions on the preimage of each small interval. A given index is used on only one color, hence on finitely many pairwise disjoint closed sets. Paste its prescriptions there and on its two closed sides, then extend again to \(K\). We now have finitely many signed functions on \(K\) with no common zero anywhere, a contradiction. This proves the fiber lemma.

Start the procedure on the parameter cube. For the chosen first query, answer with a value leaving a strongly infinite-dimensional compact fiber. At each subsequent step the transcript fixes the next query. Apply the lemma on the current fiber. The procedure cannot stop at any finite stage because a strongly infinite-dimensional compactum has more than one point and every two parameters give different measured systems. The nested compact fibers have nonempty intersection, so the infinite transcript is realized by an actual input. This contradicts termination on every input and proves C5.

The countably many queries in C3 thus achieve something that is impossible with adaptively finite data on this same binary family. The claim concerns these dimension observables, with the continuity hypothesis specified above. It does not rule out an unrestricted discontinuous encoding of an entire law into a real number.
