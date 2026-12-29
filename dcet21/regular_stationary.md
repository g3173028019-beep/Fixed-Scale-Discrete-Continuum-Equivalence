# RT. Stationary transport, horizontal drift and a strict volume loss

## 1. A growth test on positive lifts

Consider a bounded-degree graph of states \(A\), with labels \(\pi:A\to\mathbb Z^d\) and a regular location map \(f:A\to Y\) into a lattice of a step-two Carnot group \(G\). In exponential coordinates write
\[
 (x,z)(x',z')=(x+x',z+z'+\tfrac12[x,x']),\qquad
 \delta_t(x,z)=(tx,t^2z).
\]
Here \(x\in V\), \(z\in W=[V,V]\), \(\dim V=h\), \(\dim W=b\), and \(Q=h+2b\). The metric size is comparable on the lattice to \(|x|+\sqrt{|z|}\) up to bounded additive errors. Use an integer word metric on \(Y\) or the restricted Carnot metric. The volume upper bound is \(C(1+R)^Q\). The comparison for cocompact lattices follows by approximating subdivisions of geodesics by lattice points and bounding the finite list of possible jumps. In particular we include \(Y=\mathbb H_3(\mathbb Z)\times\mathbb Z^{d-3}\), \(Q=d+1\), \(h=d-1\), \(b=1\). These coordinates use the usual quadratic correction of the central integer coordinate.

Every state has a probability transition \(K_i\) to neighboring states of label \(\pi(a)+i\), for each \(i=\pm e_j\). Assume \(\pi\) is Lipschitz also on any other edges retained. Use a probability law \(\mu\) on rooted configurations, stationary for each of the \(2d\) transitions, with opposite transitions time reversals in the following sense. The law of the marked edge followed by the root with \(K_i\) equals the reversal of that for \(K_{-i}\), recentered at its other endpoint. Rooting remembers all relative labels and relative group locations, left-translating the root location to the identity. Additional marks used to distinguish the edges may be retained.

Such laws exist as pointed limits of normalized positive transport couplings as in [RL](regular_lifts.md) with total mass one at each label. Choose labels uniformly in larger and larger integer cubes and choose a state of that label by its weight. Keep the connected rooted graph, with edge increments and transition probabilities. The former take values in fixed finite sets and the latter in a compact interval. Bounded degree gives subsequential weak convergence of the laws by diagonal compactness. Fixed path identities, the regular map bound, and the stochastic row sums persist. Detailed balance between opposite label fibers gives the stated reversal condition in the limit since the proportion of boundary labels tends to zero. This applies to the orthant by using cubes deep in its interior. A positive marginal with only signed edge flows is insufficient for this step.

Let \(\mathscr I\) be the sigma field of events which are preserved \(\mu\)-almost surely by each of the moves of positive transition probability. Write \(X_i\) for the horizontal displacement of move \(i\). The conditional means of \(X_{-e_j}\) and \(X_{e_j}\) are opposite by reversal. Define the random \(\mathscr I\)-measurable linear map
\[
                       B e_j=\mathbb E_\mu[X_{e_j}\mid\mathscr I].
\]
All its entries have a uniform bound.

**Theorem RT.** In these hypotheses the following statements hold.

1. With \(l=\dim[\operatorname{im}B,\operatorname{im}B]\), meaning the dimension of the linear span of these brackets,
\[
                              d+2l\le Q                              \tag{RT1}
\]
almost surely. In particular at growth \(Q=d+1\) the horizontal drift has abelian image, with a gain of an entire dimension over the naive bound on the number of labels.
2. If \(\ker B\ne0\) almost surely, then
\[
                         \mathbb E_\mu |B_A(o,R)|=o(R^Q).          \tag{RT2}
\]
If \(Q=d+1\), this hypothesis is automatic when \(h<d\). In that case for each fixed \(T\), almost surely the component through the root in \(\pi^{-1}B(\pi(o),T)\) is finite. In a stationary law supported on connected graphs using only the positive transition edges, every such component is finite almost surely, without any uniform diameter assertion.
3. There is a uniform consequence for the original positive couplings. With \(Q=d+1\) and \(h<d\), fix a label radius \(T\). The upper density, averaged with the state masses over large label cubes, of states in components of diameter at least \(L\) over their label-\(T\) ball tends to zero as \(L\to\infty\). This holds uniformly over the positions of the cubes, taking the upper limit in the side length first.

By [RL2](regular_lifts.md), for the Heisenberg product the one-cube component diameters cannot stay uniformly bounded. RT requires the anomalies to become negligible in this weighted sense. The result is conditional on positive transports throughout. No consequence for signed transports is inferred by decomposing them into positive and negative parts.

## 2. Straight segments with prescribed small velocity

For \(\|v\|_\infty\le1/(2d)\), set
\[
 K_v=\sum_{j=1}^d \left[
       (\tfrac1{2d}+\tfrac12 v_j)K_{e_j}
      +(\tfrac1{2d}-\tfrac12 v_j)K_{-e_j}\right].
\]
We also allow \(v\) to be \(\mathscr I\)-measurable. Every coefficient is positive and constant along the moves almost surely. Thus \(K_v\) preserves \(\mu\), and conditioning the law on any positive-probability event in \(\mathscr I\) preserves this fact with the same \(B\) on that event.

Along this stationary chain the mean displacements per step in the label lattice and horizontal group coordinates converge almost surely to \(v\) and \(Bv\), respectively. Here is a justification which does not require individual coordinate moves to be ergodic. For a bounded edge increment subtract its conditional expectation given the rooted state. The partial sums of differences are martingales with uniformly bounded differences, hence their averages tend to zero by the second-moment bound on square-numbered lengths and interpolation. For a state function, Birkhoff's theorem gives a shift-invariant limiting average. Each invariant event on the one-sided Markov path has conditional probability \(u\) given its initial rooted state, and \(K_vu=u\). Stationarity and equality in the conditional second-moment inequality imply that \(u\) is unchanged under every positive move, hence belongs to \(\mathscr I\). Conditioning the same path event on longer prefixes gives \(u\) at the current state, still equal to its initial value by this invariance. Conditional expectations converge to the event indicator. Thus the invariant sigma field of the path is exactly the pullback of \(\mathscr I\). This identifies the averages and proves the claim by the drift definition and time reversal. Extra finite labels on transitions can be sampled conditionally in this argument.

Let \(x_j,z_j\) be the successive relative location coordinates after \(j\) steps. The convergence implies
\[
  \max_{j\le R}|x_j-jBv|=o(R),\qquad
  \max_{j\le R}|z_j|=o(R^2).
\]
For the second assertion expand the central coordinate by the group law. The central increments of individual moves sum to \(O(R)\). In the sum of brackets, write \(x_j=jBv+e_j\). Terms from \(e_j\) are \(o(R^2)\) by boundedness of one-step increments. The remaining terms are proportional to \(\sum_j j[Bv,e_{j+1}-e_j]\), bounded by \(O(R)\max |e_j|\) by telescoping. The same estimate holds for every prefix.

It follows that any fixed finite concatenation of these velocity moves with segment lengths proportional to \(R\), up to integer rounding, has its relative endpoint after scaling by \(1/R\) in labels and \(\delta_{1/R}\) in \(G\) converging in probability to the corresponding product of \((v,(Bv,0))\) with the prescribed time factors. For each segment the initial law is stationary and the matrix \(B\) persists along the previous paths. A union bound and continuity of multiplication give the result. No convergence rate is assumed.

## 3. Information carried by an endpoint

Suppose (RT1) fails. Restrict to a positive-probability invariant event on which \(l\) independent brackets \([Be_i,Be_j]\) of basis columns are fixed in their index pairs, and their coefficient map has least singular value at least \(\eta>0\). This is possible by a finite choice of index pairs and a countable choice of \(\eta\). All subsequent laws can be taken on this event.

For a large integer \(a\) build a finite list of instructions, each executed in \(O(R)\) steps with constants independent of \(a\). First prescribe a small final label velocity using a grid of mesh \(1/a\) in a fixed small box. Then for each chosen bracket append a rectangular loop in the corresponding two label directions, one side fixed and the other on a grid of mesh \(1/a^2\) in a fixed small interval. Each side is realized by a velocity move of Section 2 for exactly \(R\) steps, choosing fixed small grid ranges inside the allowed velocities. There are \(N\ge c a^{d+2l}\) instructions and each takes \(kR\) steps for fixed \(k=1+4l\). The scaled limit endpoints, using labels and the group together, are at pairwise distance at least \(c_1/a\), uniformly on the chosen event. Indeed distinct label velocities give this by themselves. For equal final labels the group difference is central with size at least \(c_2/a^2\), by the rectangle commutator and bracket independence. The constants are independent of \(a\).

Use an integer \(H=\lceil C_1a\rceil\), where \(C_1\) is fixed and so large that all subsequent instructions at lengths \(R/H,R/H^2,\ldots\) move the endpoint by at most \(c_1R/(5a)\) in the product metric. This follows from the edge jump bounds and the geometric series. By Section 2 there is an integer \(R_*\) so that at each integer length \(R\ge R_*\) one uniform random instruction has scaled error probability at most \(\epsilon\) at tolerance \(c_1/(5a)\). Here \(\epsilon>0\) is arbitrary and \(R_*\) may depend on \(a,\epsilon\).

Starting at a root of the stationary law, successively execute \(m\) independent uniform instructions at lengths \(R_j=R_* H^{m-j}\), \(1\le j\le m\), each realized by the stochastic steps. Denote these finite-valued instructions by \(I_j\) and their actual paths by \(P_j\), using independent fresh randomness at each stage. The graph and root determine the initial configuration \(\mathcal E\). The ending state \(Z\) is recorded as a vertex of this rooted graph. One can order finite balls measurably by auxiliary distinct vertex marks, or simply use the finite array of relative endpoint label and location as \(Z\), which needs no ordering. The latter is sufficient below.

Given \(\mathcal E\), all earlier instructions and paths, and the final \(Z\), the \(j\)-th instruction is decoded by its nearest predicted endpoint at its actual start. The preceding-stage paths identify its starting location and label. The finite support of the edge increments suffices to record them. The stage starts retain the original stationary law, so the probability of a decoding error is at most \(\epsilon\) on average, uniformly in \(j,m\). No joint success event is needed.

For clarity write \(\mathsf H\) for Shannon entropy with natural logarithms. Let \(U_j=(I_j,P_j)\). Conditioning on the initial graph and preceding stages leaves \(I_j\) uniform. Once the estimator and its error bit have been given, only on the error event can there be up to \(N\) possibilities. Thus by the entropy chain rule and the fact that conditioning cannot increase entropy,
\[
\begin{split}
 \mathsf H(Z\mid\mathcal E)
 &\ge\sum_{j=1}^m
       \big[\mathsf H(I_j\mid\mathcal E,U_{<j})
           -\mathsf H(I_j\mid Z,\mathcal E,U_{<j})\big]\\
 &\ge m\big((1-\epsilon)\log N-\log 2\big).
\end{split}                                                       \tag{RT3}
\]
For the first inequality, telescope the differences of the conditional entropy of \(Z\) on revealing each \(U_j\), retaining just the information from \(I_j\) in that pair. This is why access to the actual previous paths in the decoder causes no loss in the lower bound.

On the other hand all endpoints lie in a radius-\(O(R_1)\) group ball and have at most a fixed number of possible labels at each location by regularity. Thus \(\mathsf H(Z\mid\mathcal E)\le Q\log R_1+O(1)\). Divide by \(m\) and let \(m\to\infty\) first, with \(a,\epsilon\) fixed. The result is
\[
            (1-\epsilon)\log N-\log 2\le Q\log H.
\]
Letting \(a\) grow and \(\epsilon\) decrease proves (RT1).


## 4. Vanishing density of the state graph in its ambient growth degree

Assume \(\ker B\ne0\) almost surely. Select an \(\mathscr I\)-measurable \(v\in\ker B\) with \(\|v\|_2=1/(3d)\), for instance using the first nonzero projected coordinate vector and normalizing it. Denote this norm by \(u\). Run the stationary move \(K_v\) for \(mL\) steps, where \(m\) is any fixed integer. At instants \(jL\), \(1\le j\le m\), the relative location is at distance \(o(L)\) from the initial location and the label is \(jLv+o(L)\) relative to its initial value, almost surely as \(L\to\infty\). Hence outside events with probability tending to zero the \(A\)-balls of radius
\[
                 r=\left\lfloor u L/(5\max(1,\operatorname{Lip}\pi))\right\rfloor
\]
about those states are disjoint. Their images are all contained in one ball of \(Y\) of radius \(C L\), with \(C\) independent of \(m\), since each central image is within \(L\) of the initial image for sufficiently large \(L\). By regularity the sum of the sizes is at most \(C' L^Q\). On the error event the crude bound \(m C' L^Q\) holds. Stationarity makes the expected sum \(m\mathbb E_\mu|B_A(o,r)|\). Divide by \(mL^Q\), let \(L\to\infty\) and then \(m\to\infty\). This proves (RT2), since the chosen integer radii exhaust the positive integers up to repetition.

Now suppose \(Q=d+1\). Fix \(T\) and let \(E_T\) be the event that the component through the root over the lattice \(T\)-ball about its label is infinite. For each of at least \(c_T R^d\) labels in the lattice \(R\)-ball with mutual distances greater than \(2T\), follow a fixed shortest lattice path from the root using the corresponding kernels. The resulting states have the stationary law individually. Whenever one belongs to \(E_T\), its component supplies at least \(R\) states within distance \(R\) of it. Indeed connectedness and infinitude in a locally finite graph supply paths of arbitrarily large length without repeated vertices. Distinct selected labels contribute disjoint sets. Therefore
\[
             \mathbb E_\mu |B_A(o,2R)|\ge c_T R^{d+1}\mu(E_T).
\]
Equation (RT2) forces \(\mu(E_T)=0\). The countable union over \(T\) remains null. If the limit graph uses only edges with positive transitions, every vertex can be reached with positive probability by some finite word in the kernels. The countable union over these words and the stationarity of each kernel give the assertion at all vertices of almost every rooted configuration.

Finally the event that the label-\(T\) component through the root reaches \(A\)-distance at least \(l\) is determined by the labeled ball of radius \(l\). In particular this event is closed in the compact space retaining the underlying graph, including any edges whose probability becomes zero in a limit. As \(l\to\infty\) these events decrease to \(E_T\). If the asserted uniform upper-density statement failed, take cubes tending to infinity and \(l\to\infty\) with a fixed positive lower fraction of such roots (use half the tested component diameter to obtain \(l\)). A stationary subsequential limit gives at least this probability to every fixed threshold, hence to \(E_T\), a contradiction. This proves RT. \(\square\)

## 5. Scope of the obstruction

For an original assignment with bounded overlap, positive balanced transport and a uniform bound on the actual degrees, the test of the last paragraph can be applied to all transport edges together, keeping their support even if a sequence of edge weights tends to zero. It is a statement about the fraction of weight concentrated on roots in long components, averaged over labels. It does not give a uniform bound for every component in every cube. Conversely [RL2](regular_lifts.md) uses no lower bound on the probability of an individual path. A gap between these two kinds of boundedness remains. The signed transports in [NI](nil_incidence.md) give the hypotheses of RL2 but do not automatically give a stationary probability law of the kind needed here.


## 6. Signed transports of bounded mean absolute mass

Here is an extension that does not require positivity of the original coupling edges. We retain the locations, labels and uniform bounds on degree, jump and overlap. Use labels on \(\mathbb Z^d\) or on its nonnegative orthant, with nonempty positive state weights \(w_a\) summing to one at each label, and absolutely summable real signed transports \(T(a,b)\) along edges at coordinate neighbors. Use the same number for either orientation. Their margins at each pair of neighboring fibers are the weights \(w_a\). Suppose for a sequence of integer cubes \(U_j\) of side tending to infinity,
\[
 \sum_{p\in U_j}\sum_{\pi(a)=p}D(a)\ \le\ C|U_j|,\qquad
                    D(a)=w_a+\sum_b |T(a,b)|.                     \tag{RT4}
\]
Only the bounded sums along this sequence are assumed. In the orthant take cubes with a one-layer interior margin, by first shrinking if needed. Terms of zero transport may be kept as edges.

**Theorem RT4.** Under (RT4), \(Q=d+1\), and \(h<d\), for every fixed \(T\), the \(w_a\)-weighted proportion in \(U_j\) of states in components of diameter at least \(L\) over the label \(T\)-ball about their own label tends to zero as \(L\to\infty\), taking \(\limsup_j\) first. The conclusion extends to the full sequence of cubes over which the same mean bound holds. In particular any forced positive fraction of long components along a subsequence with the thresholds tending to infinity requires divergence of the mean total variation along that subsequence.

**Proof.** Orient one antisymmetric flow \(J_i\) per positive coordinate. On an edge from label \(p\) to \(p+e_i\) use \(T(a,b)\) in that direction and its negative in the opposite direction, setting other entries to zero. Each row sum vanishes at interior labels by equality of the two margins. Define
\[
   P_v(a,b)=\frac{|T(a,b)|+\sum_i v_i J_i(a,b)}{D(a)}
         \quad(a\ne b),\qquad
   P_v(a,a)=\frac{w_a}{D(a)},\qquad |v_i|\le\tfrac12 .
\]
Here only edges between neighboring label fibers are used in \(T\). The other edges of \(A\) have zero transition. These are probability kernels at interior labels with common invariant density \(D(a)\) there, since the columns of the antisymmetric flows also sum to zero. The reversal of \(P_v\) is \(P_{-v}\). Write \(s(a)=w_a/D(a)\), the holding probability. For the expected label displacement, subtracting the \(P_0\) expectation gives **exactly** \(2s(a)v\), as the signed transports sum to \(w_a\) on both coordinate directions. There is no assumption that the mean under \(P_0\) vanishes at each state.

To avoid large boundary costs, use a cutoff of the label cubes. On a subsequence with some positive lower bound \(\delta\) on the alleged bad fraction, choose a fixed sufficiently small relative width \(\eta\) so the outermost \(2\eta\) proportion of thickness has fewer than \(\delta |U_j|/3\) labels. Use functions \(\theta_j(p)\in[0,1]\), vanishing outside \(U_j\) and on its boundary layer, one on the inner cube of relative inset \(2\eta\), and with lattice Lipschitz bound \(O_\eta(1/{\rm side}(U_j))\). Root with probability proportional to \(\theta_j(\pi(a))D(a)\). The normalizing mass is between \(c_\eta|U_j|\) and \(C|U_j|\). For every fixed \(v\) the marked-edge reversal identity has error at most the sum of the absolute masses times the maximum change in cutoff, divided by this normalizing mass, hence \(o(1)\). All edges with nonzero contribution have endpoints in \(U_j\). Keep \(s\), the entries \(|T(a,b)|/D(a)\) and \(J_i(a,b)/D(a)\) as marks in the pointed convergence. The limiting law therefore has exact reversal identities simultaneously for all constant \(v\), by linearity. Again retain all edges in the pointed graph.

Use the invariant sigma field of \(P_0\), which coincides with those of the \(P_v\) because their entries are between one half and twice its entries. The conditional horizontal and label drifts have the form
\[
             Bv,\qquad \alpha v,\qquad
             \alpha=2\mathbb E[s\mid\mathscr I],
\]
by reversibility of \(P_0\) on every invariant part and the displayed difference formula above. Condition on any positive-probability invariant event \(\alpha\ge t>0\). Choosing velocities \(v=u/\alpha\) with \(\|u\|_\infty\le t/2\) gives the stationary motions of Section 2 with horizontal matrix \(B/\alpha\) and prescribed label drift \(u\). The ballistic and entropy arguments of Sections 2–3 apply. In particular rectangular loops give (RT1), and a kernel direction exists since \(h<d\). 
Thus the proof of (RT2) applies on every restricted law \(\alpha\ge t>0\). Since \(\mathbb E[s\mathbf1_{\{\alpha=0\}}]=0\) and \(|B_A(o,r)|/(1+r)^Q\) is uniformly bounded, we conclude
\[
                \mathbb E_\mu[s\,|B_A(o,r)|]=o(r^Q).              \tag{RT5}
\]
Here \(\mu\) denotes the limiting law rooted by the cutoff times \(D\).

It remains to see why a large weighted fraction of bad states contradicts (RT5), as the signed construction does not give stationary moves that reach prescribed individual adjacent labels. Use positive **paths** instead. Between any two neighboring labels \(p,q\), orient positive entries of the signed transport from \(p\) to \(q\), and orient negative entries backwards with positive magnitude. Supply each state at \(p\) with inflow \(w_a\) from a source and each state at \(q\) with an outflow \(w_b\) to a sink. This is a nonnegative conserved flow. Send a unit random path from the source by choosing outgoing edges in proportion to their flow. Its expected traversal count of each edge is at most the given flow, by induction on truncated cumulative counts, since each intermediate vertex has equal incoming and outgoing totals. The total expected number of nonsource, nonsink edges used is therefore at most \(\sum_{a,b}|T(a,b)|\) on this pair of fibers. The path terminates almost surely. Because the sink edges of total flow one have traversal expectations at most their flows, equality holds on each. This gives a coupling of the two probability weights by actual paths in \(A\), possibly much longer than one.

Start with the uniform choice of an interior label of \(U_j\), then the state weights \(w_a\). For a displacement \(v\) of norm at most \(R\), concatenate these path couplings along a prescribed shortest coordinate path to the label translated by \(v\). Use only initial labels in the relative inset \(2\eta\) where \(\theta_j=1\), and take \(j\) large relative to fixed \(R\). At every intermediate label the state distribution remains exactly its own \(w\)-law, conditional on the original label. The initial labels have positive fixed density and intermediate displacements are fixed translations, so (RT4) gives expected total path length at most \(C_\eta R\). The terminal label box still contains all but at most \(\delta |U_j|/2\) of the original labels, for large \(j\). Consequently the probability of reaching a state in a component of diameter at least \(2R\) stays at least \(\delta/2\), if the alleged bad threshold tends to infinity along the subsequence. Choosing a sufficiently large fixed \(C'\), the probability that both this event holds and the path length is at most \(C'R\) is at least \(\delta/4\), uniformly over \(v\).

Choose \(\gtrsim_T R^d\) such displacements with mutual distances greater than \(2T\), following separate random paths from the same root. Each successful endpoint supplies \(R\) states of \(B_A(o,(C'+1)R)\) by connectedness of its long component. Their label sets are disjoint. Taking expectations first and then passing to the limit in \(j\) yields
\[
                 \mathbb E_\mu[s\,|B_A(o,(C'+1)R)|]
                                 \ \gtrsim_{\delta,\eta,T,C}\ R^{d+1}.
\]
Indeed the cutoff times \(D\), multiplied by \(s\), equals the cutoff times \(w\), and the mass of the inset is bounded below relative to the normalization. Ball size at a fixed radius and \(s\) are continuous bounded tests on the retained graph. This contradicts (RT5), proving the theorem. \(\square\)

The path replacement is exact on each neighboring pair without any average assumption, provided its total absolute mass is finite. What can fail without (RT4) is the common control on path lengths when labels range over large boxes. In particular it would be unjustified to replace the signed matrices of NI by positive matrices of the same propagation merely by decomposing the signs.
