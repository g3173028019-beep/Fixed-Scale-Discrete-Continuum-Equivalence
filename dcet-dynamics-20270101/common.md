# Recovering a dynamical system from positive-dimensional binary histories

## 1. An unlabelled graph of fractal functions

Let \(T\) be a probability-preserving endomorphism of a standard probability space. Events are taken modulo null sets. For each ordered pair of events form the binary process and its Cantor distribution function
\[
 Y_j^{A,B}(x)=1_A(T^jx)\,1_B(T^{j+1}x),\qquad
 F_{A,B}(u)=\Pr\left\{\sum_{j\ge0}2\,3^{-j-1}Y_j^{A,B}\le u\right\}.
\]
Use the dimension of the Stieltjes measure \(dF_{A,B}\), throughout distinct from the dimension of the graph of \(F_{A,B}\). Write \(h_T(E)\) for the entropy rate of the indicator of \(E\), in nats. For ergodic \(T\),
\[
 \dim dF_{A,B}=\frac{h_T(A\cap T^{-1}B)}{\log 3}.                     \tag{1}
\]
Indeed, first disagreement at position \(j\) gives Euclidean distance between \(3^{-j-1}\) and \(3^{-j}\). Shannon–McMillan–Breiman applied to cylinders gives exact dimensionality. Positive dimension makes \(F\) continuous and singular, with positive local dimension almost everywhere for its own measure. Zero dimension permits continuous functions as well. Replacing the ternary coding by any fixed separated equal-ratio binary coding changes only the denominator.

**Theorem A.** Construct a directed graph \(G_T\) whose vertices are all events and whose arcs, including possible loops, are
\[
                 A\longrightarrow B
       \quad\Longleftrightarrow\quad \dim dF_{A,B}>0.
\]
For ergodic positive-entropy endomorphisms, **every isomorphism of these abstract directed graphs is induced by a measure-theoretic conjugacy**. The graph carries no Boolean operations, measure, names of special vertices, or numerical dimensions. The conclusion includes infinite entropy, noninvertible maps and arbitrary zero-entropy factors. All ergodic zero-entropy endomorphisms instead give edgeless graphs.

The experiment uses all two-time conjunctions, with one fixed positive time step. The system supplies the entire family equivariantly. There is no preferred event or generating partition. The Cantor carrier and the convention for drawing it are inputs. The incidence pattern of positive-dimensional functions is the invariant.

### 1.1. A positive set cannot be determined by the zero-entropy factor

Let \(\Pi=\{E:h_T(E)=0\}\) be the Pinsker algebra. Finite joins preserve zero entropy by subadditivity. Approximation in measure preserves it since
\[
 |h_T(E)-h_T(E')|\le H_2(\mu(E\mathbin{\triangle}E')),
\]
where \(H_2\) is binary entropy. Thus \(\Pi\) is a sigma algebra. Moreover \(T^{-1}\Pi=\Pi\) even for endomorphisms. In fact \(h_T(E)=H(1_E\mid 1_E\circ T,1_E\circ T^2,\ldots)\) by stationarity and the entropy chain rule. When this is zero, \(E\) is measurable with respect to its strict future, contained in \(T^{-1}\Pi\).

We use the following elementary bound for every finite partition \(\alpha\) and \(n\ge1\), with \(\alpha^n=\bigvee_{j=0}^{n-1} T^{-j}\alpha\):
\[
                  n h(T,\alpha)\le H(\alpha^n\mid\Pi).             \tag{2}
\]
For any finite \(\beta\subset\Pi\), bound the entropy rate of \(\alpha^n\) under \(T^n\) by the rate of \(\beta\) under \(T^n\) plus \(H(\alpha^n\mid\beta)\). The first term is zero. Approximate \(\Pi\) by finite partitions.

**Lemma.** If \(T\) is ergodic and \(h(T)>0\), no positive event \(D\) has the property that every subevent of \(D\) equals \(D\cap P\) for some \(P\in\Pi\).

Indeed, let \(\tau\) be the first nonnegative hitting time of \(D\), finite almost surely by ergodicity. Conditional on \(\Pi\) and \(\tau=j\), every symbol of \(\alpha\) from time \(j\) onwards is determined. For an atom \(A\) and \(k\ge j\), pull back the representation \(D\cap T^{-(k-j)}A=D\cap P\) by \(T^j\). Consequently
\[
 H(\alpha^n\mid\Pi)\le \log(n+1)+
            \mathbb E[\min(\tau,n)]\log|\alpha|=o(n).
\]
This contradicts (2) for a partition of positive entropy. In particular every positive event contains a subevent with positive indicator entropy.

### 1.2. Recovering the Boolean order from the raw graph

Let \(N(B)\) be the set of incoming neighbors of \(B\). Define the relation \(B\preceq C\) by \(N(B)\subseteq N(C)\). For the proof only, let \(I_C\) be the largest Pinsker event contained in \(C\), equivalently the region where \(\Pr(C\mid\Pi)=1\). We claim
\[
 B\preceq C\quad\Longleftrightarrow\quad
 B\subseteq C\quad\text{and}\quad B\cap I_C\in\Pi .               \tag{3}
\]
If \(B\setminus C\) is positive, a positive-entropy subevent of \(T^{-1}(B\setminus C)\) distinguishes the two columns. Testing the vertex \(T^{-1}I_C\) gives the second requirement. Conversely if \(A\cap T^{-1}C\in\Pi\), write it as \(T^{-1}P\) with \(P\in\Pi\) using \(T^{-1}\Pi=\Pi\). Preservation of measure implies \(P\subseteq C\), so \(P\subseteq I_C\). Then \(A\cap T^{-1}B=T^{-1}(P\cap B\cap I_C)\in\Pi\). This proves (3). In particular the columns are all distinct.

Here are intrinsic reconstruction steps using only \(\preceq\).

1. **Find the full event.** It is the unique maximal element. If \(B\ne X\), apply the lemma to \(D=X\setminus B\). Some \(E\subseteq D\) is not a restriction of a Pinsker event. Thus the region \(W\in\Pi\) on which both \(E\) and \(D\setminus E\) have positive conditional probability is positive. Otherwise \(E=D\cap\{\Pr(E\mid\Pi)>0\}\). The strict enlargement \(C=B\cup(E\cap W)\) satisfies \(I_C=I_B\), so \(B\prec C\).
2. **Find the zero-entropy algebra.** By (3), \(\Pi=\{P:P\preceq X\}\), with ordinary inclusion on this subposet. The largest such \(P\preceq B\) is \(I_B\). Boolean operations within \(\Pi\) are thereby known.
3. **Find conditional support.** For \(P\in\Pi\), a common upper bound of \(B,P\) in \(\preceq\) exists exactly when \(B\cap P\in\Pi\). Necessity follows from (3) since any such upper bound \(C\) has \(P\subseteq I_C\). For sufficiency use \(C=B\cup P\), whose Pinsker interior is \(I_B\cup P\). The largest such \(P\) is the region where \(\Pr(B\mid\Pi)\) is zero or one. Its complement joined with \(I_B\) gives \(S_B=\{\Pr(B\mid\Pi)>0\}\).
4. **Restrict and compare.** For \(P\in\Pi\), the largest \(D\preceq B\) with \(S_D\cap P=\varnothing\) is \(B\setminus P\). Indeed this candidate qualifies by (3), and any other candidate lies below it by (3) since \(I_{B\setminus P}=I_B\setminus P\). Hence the graph recovers the ordinary Boolean order through
\[
                  B\subseteq C\quad\Longleftrightarrow\quad
                      B\setminus I_C\preceq C.                     \tag{4}
\]

### 1.3. Recovering time and measure

Once the ordinary order is available, the lemma gives
\[
      A\cap T^{-1}B=\varnothing
      \quad\Longleftrightarrow\quad
      \text{no } C\subseteq A\text{ has }C\longrightarrow B.       \tag{5}
\]
The largest such \(A\) is \((T^{-1}B)^c\). This recovers the oriented pullback on the entire Boolean algebra, including \(\Pi\). The zero-entropy factor becomes visible by multiplying its events with sufficiently informative subevents.

Any graph isomorphism now preserves the order, hence arbitrary existing joins, complements and the dynamics. Transport of either probability gives an invariant probability absolutely continuous with respect to the other. Ergodicity makes these probabilities equal by the pointwise ergodic theorem applied to indicators. The standard-space measure-algebra isomorphism theorem gives a conjugacy modulo null sets. Conversely conjugacies preserve (1). This proves Theorem A.

If the order is given in advance, (5) and the lemma suffice. In particular a Boolean embedding of a proposed factor into the measured algebra intertwines the maps exactly when its proposed pullbacks obey (5) against **all ambient subevents**. Testing only events in the embedded subalgebra would lose any zero-entropy factor.

The orientation matters. For an invertible \(T\), replacing \(T\) by \(T^{-1}\) transposes this graph. Thus reversal is equivalent to isomorphism with the transpose. By contrast the dimensions for individual unpaired events are identical under time reversal.

## 2. A topological version, including the invisible region

Let \(X\) be compact metrizable, \(T:X\to X\) continuous, and let
\[
 Z_T=\overline{\bigcup_{\nu\ {\rm ergodic},\ h_\nu(T)>0}
                                      {\rm supp}\,\nu}.
\]
For open \(U,V\) retain one bit \(b(U,V)\) saying whether the conjunction has positive dimension under **some** ergodic invariant probability. No choice of a preferred probability is needed.

**Theorem B.** For any countable open base \(\mathcal U\),
\[
 \operatorname{graph}(T|_{Z_T})\cap (U\times V)\ne\varnothing
 \quad\Longleftrightarrow\quad
     \exists W\in\mathcal U,\ W\subseteq U,\ b(W,V)=1.             \tag{6}
\]
Thus the open-set data determine precisely the restriction to the closed positive-entropy support. Conversely that restricted map determines all the bits.

Indeed \(U\cap T^{-1}V\) is open. If it meets \(Z_T\), it has positive mass under some ergodic positive-entropy \(\nu\). If every basic open set inside it had zero indicator entropy under this \(\nu\), every Borel subset there would belong to the Pinsker algebra, contradicting the lemma. The converse follows directly from (1). Basic rectangle hits identify the closed graph. Every measure contributing a positive bit is supported on \(Z_T\), which proves the reverse assertion. A disjoint zero-entropy component may be changed arbitrarily without detection.

For zero-dimensional compact metrizable \(X\) with \(Z_T=X\), obtain an **abstract countable graph** by using all clopens and putting an arc \(U\to V\) when some clopen \(W\subseteq U\) has \(b(W,V)=1\). By (6) this is equivalent to \(U\cap T^{-1}V\ne\varnothing\). The map is onto since \(T(X)\) is closed and carries every invariant probability. Inclusion of incoming neighborhoods now recovers ordinary inclusion of clopens. The largest non-neighbor is the complement of \(T^{-1}V\). Stone duality recovers the space and map up to topological conjugacy. Unlike Theorem A this countable graph uses subevents before forgetting the labels.

## 3. Scope and obstructions

An equivariantly selected event \(E_T\) on an ergodic automorphism would have to be fixed by every automorphism commuting with \(T\), in particular by \(T\) itself. Thus it is null or conull. The same argument forces a naturally selected real observable with trivial target action to be constant almost everywhere. An invariant family of tests avoids this obstruction.

There is a second obstruction even if the output is a function on an external interval. A Borel rule assigning a continuous function to each positive-entropy ergodic automorphism, with equality of functions equivalent to conjugacy, would make conjugacy Borel by pulling back the diagonal in \(C[0,1]^2\). This contradicts [Gerber and Kunde's complete-analyticity theorem for K-automorphisms](https://arxiv.org/abs/2307.13823). The abstract graph above uses graph isomorphism as its comparison relation.

In a DCET experiment with a matched stationary word law these constructions apply directly to the resulting measured shift. Cylinder events generate its probability algebra. The argument recovers that **observed** system and does not identify arbitrary invisible extensions. For a general measured system, accessing all events is a substantive input. The bits retain much less than the collection of pair probabilities, which would reveal the map immediately even at zero entropy. Here zero entropy is exactly the obstruction to the raw graph theorem among ergodic systems.

## 4. How much dimension must a positive set reveal?

For the rest of this note \(T\) is ergodic. For \(E\) of mass \(p\) put
\[
 R_T(E)=\sup_{C\subseteq E}h_T(C).
\]
This is the largest dimension, in units of \(1/\log3\), that an indicator supported on \(E\) can approach. In particular
\[
 \sup_{C\subseteq A}(\log3)\dim dF_{C,B}=R_T(A\cap T^{-1}B).       \tag{7}
\]

**Theorem C.** For endomorphisms as well as automorphisms,
\[
 \min(h(T),p\log2)\ \le\ R_T(E)
 \le\ \min\big\{h(T),\ h_T(E)+p\log2,\ H_2(\min(p,1/2))\big\}.    \tag{8}
\]
The lower bound is exact on every Pinsker event. Every value strictly between zero and \(R_T(E)\) occurs. Attainment of the upper endpoint is not asserted.

The upper bounds follow by conditioning on the indicator of \(E\) and using the one-symbol bound. If \(h(T)>0\) the space is nonatomic. A nested family of subsets of any given \(C\) with all masses from zero to \(\mu(C)\) is continuous in measure, so the entropy-continuity inequality in Section 1 gives the intermediate values. We prove the lower bound below independently of the stronger characterization in Section 5.

**Stable inversion on a fixed probability algebra.** Let \(D\) be the supremum over all \(A,B\) of the absolute difference of the two numerical dimension profiles for \(T,S\), multiplied by \(\log3\). Put \(\delta=\sup_B\mu(T^{-1}B\mathbin{\triangle}S^{-1}B)\). Then
\[
       D\ge\min\big\{\max(h(T),h(S)),\,\tfrac12\delta\log2\big\}.   \tag{9}
\]
Indeed the two one-sided differences at \(B\) have equal mass. Use subevents of the difference belonging to the higher-entropy system, with the same \(B\), in (7). Every corresponding test on the other system vanishes. Numerical profiles on a fixed countable dense set of events suffice by continuity in each event. Zero versus nonzero on that dense set alone need not extend by continuity.

There is no reverse modulus in general. On the same space take height-\(k\) cyclic towers with roof maps of entropies \(k\log2\) and \(\log2\), for instance Bernoulli automorphisms on a common nonatomic probability space. They agree off the roof of mass \(1/k\), but their entropies are \(\log2\) and \((\log2)/k\) by taking the \(k\)-th power. Setting \(B=X\) and using (8) shows \(D\ge(1-1/k)\log2\).

### 4.1. A tower estimate for codes depending on the remaining word

Fix a finite partition \(\beta\) refining \(E,E^c\), with \(a=h(T,\beta)\). A length-\(N\) code \(f\) takes an input \(\beta\)-word \(u\) to a binary word supported at \(E\)-positions. Require digit \(r\) to depend only on \(u_r,\ldots,u_{N-1}\). This permits implementation on endomorphisms, where past input may have been erased. For \(N\ge2\),
\[
 R_T(E)\ \ge\ a-\frac1N H(\beta^N\mid f(\beta^N))-H_2(1/N).       \tag{10}
\]

It suffices to treat \(h(T)>0\), when ergodicity gives aperiodicity. Take a [preimage Rokhlin tower](https://www.dcreutz.com/publications/Ergodic_Theory_of_Group_Actions.pdf) of height \(M\gg N\) covering all but \(\epsilon\). Number the levels \(0,\ldots,M-1\) in forward time, with \(L_j=T^{-(M-1-j)}L_{M-1}\). For each offset \(i\bmod N\) let \(S_i\) be the union of levels indexed by \(j\equiv i\bmod N\), \(0\le j\le M-N\). Apply the code from each selected start and use zero outside the resulting blocks. The digit at any level is a measurable function of that point by the remaining-word requirement. It defines one event \(C_i\subseteq E\).

On a long orbit segment transmit the output digits and the binary start markers. The conditional entropy still needed to specify the input is at most the sum over complete blocks of the conditional entropy of their inputs given their outputs and the start event, plus \(\log|\beta|\) per uncovered symbol. Formally, condition first on the whole marker and output strings, use subadditivity over the indicated blocks, then discard conditioning outside each block except for its start marker. At most \(2N\) boundary positions can be discarded when computing the rate. Stationarity yields
\[
 a\le h_T(C_i)+H_2(1/N)+
       \mu(S_i) H_{\mu(\cdot\mid S_i)}(\beta^N\mid f(\beta^N))
       +(\epsilon+2N/M)\log|\beta|.
\]
Here \(\mu(S_i)\le1/N\). The \(S_i\) for the different offsets are disjoint, so the sum of their weighted conditional entropies is at most \(H(\beta^N\mid f(\beta^N))\) by conditioning on the offset or its absence. Choose the best offset and let \(M\) grow and \(\epsilon\) decrease. This proves (10). In particular, for fixed \(\beta\), any sequence of such codes with output block entropies at least \(Nr-o(N)\) proves \(R_T(E)\ge r\).

### 4.2. A direct code for the universal lower bound

Choose a random table of independent fair bits indexed by position \(r\) and the entire remaining word \(u_r,\ldots,u_{N-1}\). Emit that bit at \(E\)-positions and zero elsewhere. This table is only used to prove existence of a deterministic code.

Fix \(\epsilon>0\). Restrict the input law to the good words for which, simultaneously for \(0\le m\le N\),

* at least \(mp-\epsilon N\) of the first \(m\) positions belong to \(E\),
* the probability of the final \(N-m\) input symbols as a block is at most \(\exp(-(N-m)a+\epsilon N)\).

Their total mass tends to one. For the first assertion use the ergodic theorem. For the second use Shannon–McMillan–Breiman at finitely many suffix lengths on a sufficiently fine proportional grid, stationarity, and monotonicity of suffix probabilities. This grid argument requires no uniform mixing.

For two distinct inputs with last difference at \(m-1\), every table index used before \(m\) is different between the two inputs. Given the first good input, the second has mass at most \(e^{-(N-m)a+\epsilon N}\) for the required shared suffix. The conditional probability over the tables of output agreement is at most \(2^{-mp+\epsilon N}\). For identical inputs use \(m=0\). The expected sum of squared output masses of the restricted law is at most
\[
 (N+1)\exp\{-N\min(a,p\log2)+(1+\log2)\epsilon N\}.
\]
Some table satisfies that bound. Normalize the good part to mass one, use Shannon entropy at least minus log collision probability, then use concavity to restore the discarded input mass. This proves an asymptotic output rate at least \(\min(a,p\log2)-O(\epsilon)\). Applying (10), decreasing \(\epsilon\), and taking \(a\) up to \(h(T)\) proves (8).

Independent fair thinning of the permitted times would have conditional entropy \(p\log2\). It need not be available as an actual independent signal in the system. The deterministic table and the tower show exactly how much of this lower bound survives the entropy budget of the original system. The entropy used in (1) and (8) comes from the original dynamics alone.

## 5. Exact capacity under a support constraint

Write \(\sigma\) for deletion of the first digit. Call a measurable kernel \(x\mapsto K_x\) of probability measures on binary sequences **compatible** when
\[
           \sigma_*K_x=K_{Tx},\qquad
           K_x\{v:v_0\le1_E(x)\}=1                              \tag{11}
\]
almost everywhere. Thus, given the initial point, the conditional law of all output from time \(j\) onward depends only on the surviving state \(T^jx\). The joint law \(\mu(dx)K_x(dv)\) is stationary. Put
\[
                 L_T(E)=\sup_K h\left(\int K_x\,d\mu(x)\right)
\]
over (11), where \(h\) refers to the entropy rate of the binary marginal.

**Theorem D.** For every ergodic probability-preserving endomorphism,
\[
                    R_T(E)=\min\{h(T),L_T(E)\}.                    \tag{12}
\]
For an automorphism, \(L_T(E)\) is simply the maximum entropy rate among all stationary thinnings \(V_j\le Z_j\) of the indicator process \(Z_j=1_E\circ T^j\), allowing arbitrary stationary joinings. For endomorphisms the compatibility condition can be essential.

Any deterministic indicator \(C\subseteq E\) gives a compatible point-mass kernel, proving the upper bound. For an automorphism any stationary joining with the full system automatically satisfies (11) by invertibility. A two-sided stationary joining of \(Z,V\) lifts by conditioning on the whole two-sided \(Z\)-trajectory and projecting \(V\) to its nonnegative times. Compactness of the space of symbolic joinings and upper semicontinuity of entropy rate as an infimum of normalized block entropies give a maximum in this case.

For comparison, [Quas and Soo's monotone Sinai theorem](https://arxiv.org/abs/1311.6070) produces a specified stochastically dominated lower-entropy Bernoulli law from a Bernoulli source. Our statement concerns a supremum of entropy rates over deterministic subevents of an arbitrary ergodic system. It does not assert exact realization of a specified target law.

### 5.1. Coding a finite block channel

Fix \(m\), a partition \(\beta\) as in (10), and blocks \(U_j=\beta^m(T^{jm}x)\). A finite channel independently samples each binary block \(V_j\) given \(U_j\), using seeds \(r_j\). Assume that at each digit within the block the sampled output depends only on the seed and the remaining input symbols, and vanishes off \(E\).

Decompose \(T^m\) into its finitely many ergodic components \(i\), with weights \(w_i\). There are at most \(m\) since the union of the first \(m\) pullbacks of any positive \(T^m\)-invariant set is \(T\)-invariant and conull. On component \(i\), \(U,V\) are jointly ergodic under the block shift by taking the product with independent seeds. The input entropy per block is \(a_m=m h(T,\beta)\) on every component. Indeed the ordinary information density of the length \(mN\) input obeys Shannon–McMillan–Breiman under \(\mu\), hence on each component. Changing to component probabilities changes its expected log by relative entropy at most \(-\log w_i\). Let \(c_i\) be the output entropy per block there. Then
\[
             R_T(E)\ge \frac1m\sum_iw_i\min\{a_m,c_i\}.             \tag{13}
\]

To prove (13), work on component \(i\) with law \(P\) and let \(N\) count blocks. For every \(\epsilon>0\), jointly typical block pairs \(u,v\) of mass tending to one satisfy, simultaneously for \(0\le k\le N\),
\[
 \begin{split}
 P\{V_{[0,(k-1)_+)}=v_{[0,(k-1)_+)},\
                      U_{[k,N)}=u_{[k,N)}\}
 \le \exp\{-k c_i-(N-k)a_m+\epsilon N\}.                         \tag{14}
 \end{split}
\]
Here subscripts in (14) count blocks. To see this, first take \(0\le j\le l\le N\) on a fixed fine proportional grid. The prefix \(V_{[0,j)}\) and suffix \(U_{[l,N)}\) have mutual information \(o(N)\). By the channel construction it is at most the mutual information of \(U_{[0,j)}\) and \(U_{[j,N)}\), bounded uniformly by
\[
                H(U^j)+H(U^{N-j})-H(U^N)=o(N).
\]
For the log likelihood ratio of a joint law to its product, the negative part has expectation at most \(1/e\) by \(s\log(1/s)\le1/e\) on \([0,1]\). Thus the positive part is \(o(N)\) in expectation here. Markov's inequality and the two marginal Shannon–McMillan–Breiman estimates give (14) on the grid with arbitrarily small proportional error. For arbitrary \(k\) shorten the prefix and suffix to their nearest inner grid lengths. Their joint probability can only increase, and the grid size can be chosen to absorb both rounding errors.

Now use independent random seeds in a table indexed by the block number \(j\) and the **strictly subsequent** input blocks \(u_{[j+1,N)}\). Use the selected seed to implement the given channel on the current block. On each fixed input the distribution over tables is exactly the channel distribution. Each table defines a code of the form required by (10), with length \(mN\).

For a fixed good pair \(u,v\), condition on that input having output \(v\). An independent input \(u'\) differing last at block \(k-1\) must agree from block \(k\) onward. On blocks \(0,\ldots,k-2\) its seeds are independent of the entire first evaluation because the strict suffixes differ. Ignore the agreement requirement at block \(k-1\) and afterwards. Integrating in \(u'\), the resulting bound for a collision is precisely the left side of (14). For \(u'=u\) use \(k=0\). Thus the expected square-mass sum of outputs restricted to good pairs is at most
\[
          (N+1)e^{-N\min(a_m,c_i)+\epsilon N}.
\]
The expected discarded mass tends to zero. By Markov's inequality, with probability tending to one the discarded mass is \(o(1)\) and the collision bound holds with an extra factor \(e^{\epsilon N}\). The finitely many components can use the same table. As in Section 4.2 this yields output block entropy at least \(N(\min(a_m,c_i)-2\epsilon)-o(N)\) on each component. Concavity of entropy and (10) prove (13).

### 5.2. Approximating an arbitrary compatible kernel

Return to single digits \(V_j\) with the law of (11). It suffices to consider an ergodic joint law. Indeed for an invariant event \(D\) of the joint system the restricted kernels
\[
             K_x^D(H)=\int 1_D(x,v)1_H(v)\,dK_x(v)
\]
satisfy the same shift identity, with total mass constant by ergodicity of \(T\). Disintegrating over the invariant sigma algebra gives (11) on almost every ergodic component, with base marginal \(\mu\). Explicitly, take a countable generator of the invariant sigma algebra modulo null sets, condition on its increasing finite initial joins and use martingale convergence on the countably many output cylinders. The constant masses ensure the same component distribution over almost every base point. Entropy rate of the projected finite-alphabet process is affine under this decomposition, by the ergodic decomposition formula.

Write \(c=h(V)\),
\[
           q=\inf_{n\ge1} n^{-1}H(V^n\mid x)
            =\lim_{n\to\infty}n^{-1}H(V^n\mid x)
\]
by subadditivity and (11). For any \(\epsilon>0\) choose a finite partition \(\alpha\) refining \(E,E^c\) with
\[
 a=h(T,\alpha)>\min(h(T),c)-\epsilon,\qquad
          \lim_{n\to\infty}n^{-1}H(V^n\mid\alpha^n)\le q+\epsilon.  \tag{15}
\]
For the second property, first take one length with normalized conditional entropy given \(x\) close to \(q\). Approximate that finite conditional law by conditioning on a finite partition of \(x\), then apply subadditivity. Refinement to meet the first property preserves the second.

Take \(m\) large. Given \(x\), independently sample successive \(m\)-blocks from the corresponding conditional laws of \(V^m\) given the state at each block start. This step discards correlations between different blocks given the base. For component \(i\) of \(T^m\), use \(H_i\) for entropies there and \(b_i\) for the new output entropy per block. Conditioning an \(L\)-block output on \(x\) and bounding the remaining uncertainty of the corresponding \(\alpha\)-word by separate block uncertainties gives
\[
 b_i\ \ge\ ma+H_i(V^m\mid x)-H_i(\alpha^m\mid V^m).
\]
In detail use \(H(Y)\ge H(U)+H(Y\mid x)-H(U\mid Y)\) with \(U=\alpha^{mL}\) and the new output \(Y\), then divide by \(L\). Consequently
\[
 \begin{split}
 0\le\sum_i w_i\big(H_i(V^m)-b_i\big)
 &\le H(\alpha^m)-ma+H(V^m\mid\alpha^m)-H(V^m\mid x)\\
 &\le 3\epsilon m
 \end{split}                                                       \tag{16}
\]
for large \(m\). Here the component label is determined by \(x\). Also
\[
                 \sum_iw_i|H_i(V^m)/m-c|\longrightarrow0.
\]
Indeed, with \(P_i,P\) the component and unconditional block laws,
\[
       \left|H_i(V^m)-\mathbb E_i[-\log P(V^m)]\right|
                  =D(P_i\Vert P).
\]
The weighted average of these divergences is the mutual information with the component label, at most \(\log m\). The remaining assertion follows by \(L^1\) Shannon–McMillan–Breiman for the original ergodic output. This controls the loss even when \(T\) fails to be totally ergodic.

For fixed \(m\) approximate this sampler by the finite channel of Section 5.1. Generate each block backwards. At digit \(j\), conditional on the subsequent sampled digits in that block, the probability of a one is a measurable function of \(T^jx\) and the subsequent digits, by (11) and the ratio of cylinder probabilities. Give zero to undefined ratios. Approximate these finitely many functions in \(L^1(\mu)\) by step functions on one finite refinement \(\beta\) of \(\alpha\), preserving the zero requirement outside \(E\). A shared vector of uniform seeds and the first-disagreement bound show that the conditional block laws converge in mean total variation, since \(m\) is fixed. This also holds on every component. These samplers have the required remaining-word property. The finite entropy terms on the right of the bound for \(b_i\) change arbitrarily little by continuity and boundedness. Thus (16) and the concentration around \(c\) imply
\[
             \sum_iw_i(c-c_i/m)_+\le 4\epsilon+o(1)
\]
for suitably accurate finite approximations, with \(c_i\) as in (13). Since \(h(T,\beta)\ge a\), (13) and (15) give \(R_T(E)\ge\min(h(T),c)-5\epsilon-o(1)\). This proves (12).

### 5.3. Forgetting one bit can strictly reduce the capacity

Take independent blocks \((Z_0,Z_1,U)\), where \(U\) is an independent fair bit and
\[
 \Pr(11)=\Pr(10)=1/4,\qquad\Pr(01)=1/2
\]
for the pair. A stationary two-phase endomorphism has the current and future complete blocks at phase zero. The step to phase one keeps only \(Z_1\) from the current block, together with all future blocks. The next step starts the next complete block. Give the phases equal weight. This system is ergodic, and its entropy is \((5/4)\log2\), by the two-step return on phase zero. Let \(E\) indicate the currently displayed \(Z\)-bit.

On the natural extension take \(Y_0=Z_0\), then \(Y_1=Z_1\) if \(Z_0=1\) and \(Y_1=U\) otherwise. Each output pair is uniform on four possibilities independently of other pairs. Hence \(R(E)=\log2\) there, achieved by one deterministic event. The indicator process \(Z\) has the same law on the endomorphism.

On the endomorphism itself, (11) makes \(Y_1\) conditionally independent of the discarded information given the surviving state. Conditional on the starting phase being zero,
\[
      \Pr(Y_0=1\mid Y_1=1)\le\Pr(Z_0=1\mid Z_1=1)=1/3
\]
whenever the conditioning has positive probability. Indeed \(Y_1=1\) requires \(Z_1=1\), and future blocks are independent of the current block. Bounding entropy by the sum of successive pair entropies, with the phase revealed at bounded total cost, gives
\[
 R_T(E)\le L_T(E)\le
 \tfrac12\max_{0\le r\le1}\big[H_2(r)+(1-r)\log2+rH_2(1/3)\big]
 =\tfrac12\log(2+e^{H_2(1/3)})<\log2.
\]
Thus the law of the permission process and the entropy budget alone can fail to predict the accessible dimensions. Which information survives at the instant of the readout matters.

## 6. Exact probabilities from dimension increments at one fixed stride

The next result only needs the finite table argument and the tower estimate. Let \(\mathcal Z\) be a finite partition, \(E\) a union of its atoms, \(z=h(T,\mathcal Z)\) and \(p=\mu(E)\). For \(C\subseteq E\), write \(h(T,\mathcal Z,C)\) for the joint entropy rate.

**Theorem E.** The relative version of (8) has an exact answer for every \(\mathcal Z\):
\[
     \sup_{C\subseteq E}\{h(T,\mathcal Z,C)-z\}
                  =\min\{h(T)-z,\ p\log2\}.                         \tag{17}
\]
The bound by \(p\log2\) comes from conditioning the extra digit on the current partition symbol. The bound by \(h(T)-z\) is immediate.

For the lower bound refine \(\mathcal Z\) to a finite partition \(\beta\) of entropy rate \(a\), and let \(U,Z\) be their respective symbol processes in the order \(\beta,\mathcal Z\). Use the random table of Section 4.2. On a set of \(U\)-words of probability tending to one we have the prefix lower count there and, for every \(0\le k\le N\),
\[
 \Pr\{U_{[k,N)}=u_{[k,N)}\mid Z^N=z^N\}
       \le \exp\{-(N-k)(a-z)+\epsilon N\}.                         \tag{18}
\]
Indeed the numerator of the conditional probability is the probability of the \(Z\)-prefix and \(U\)-suffix, since the latter determines the missing \(Z\)-suffix. Apply the mixed estimate (14) with block length one and deterministic channel \(U\mapsto Z\), retaining the full prefix \([0,k)\) by the same proof. The denominator has log probability \(-Nz+o(N)\) on typical words.

Condition on the same \(Z\)-word for both independent input draws. Now (18) bounds the shared-suffix probability in the collision estimate. If \(q_w\) denotes the sum of squared output masses after discarding bad inputs, under the conditional law \(Z^N=w\), the expected value of \(\sum_w\Pr(w)q_w\) over tables is at most
\[
            (N+1)e^{-N\min(a-z,p\log2)+O(\epsilon N)}.
\]
Fix a table attaining this bound. For good mass \(s_w\) in each conditional law, the entropy of the entire conditional output is at least \(s_w\log(s_w^2/q_w)\), interpreted as zero when \(s_w=0\). With \(s=\sum_w\Pr(w)s_w\to1\), Jensen's inequality bounds the average below by \(s\log(s/\sum_w\Pr(w)q_w)-2/e\), using \(s_w\log s_w\ge-1/e\). This proves a conditional output block entropy at least \(N\min(a-z,p\log2)-O(\epsilon N)-o(N)\).

Repeat (10) transmitting \(Z\) alongside the output. The conditional loss for a complete block is \(H(U^N\mid Z^N,f(U^N))\). Since \(H(U^N)/N\to a\) and \(H(Z^N)/N\to z\), the joint rate less \(z\) can approach the conditional output bound per digit. Let \(\epsilon\) decrease and \(a\) approach \(h(T)\). This proves (17).

### A finite-stride formula for the Koopman pairing

Let \(T\) be ergodic with positive entropy and \(S=T^L\), where \(L\) is any positive integer with \(L h(T)\ge 2\log2\). At each test instant, ask both whether \(E\) occurs and, when it does, whether \(B'\) occurs. This gives a ternary symbol for outside \(E\), unmarked in \(E\), marked in \(E\). Define
\[
             g_S(E,B')=
           \frac{h(S,E,E\cap B')-h_S(E)}{\log2}.
\]
If the binary process is coded with digits \(0,2\) in base three and the ternary process with \(0,2,4\) in base five, then
\[
         g_S(E,B')=
        \frac{(\log5)D_1(dF_{\rm ternary})-
              (\log3)D_1(dF_{\rm binary})}{\log2},                 \tag{19}
\]
where \(D_1\) is information dimension. This version works without ergodicity of \(S\). Indeed the entropy of the aligned base intervals at depth \(n\) is the \(n\)-block entropy up to a bounded endpoint convention, and comparable uniform grids change entropy by a bounded amount.

Each ergodic component of \(T^L\) has entropy \(L h(T)\) by the block argument in Section 5.1, taking suprema over finite partitions. Apply (17) on each of the finitely many components with \(\mathcal Z\) the binary partition of \(E\). The gains add with their component weights, since revealing the component costs bounded total entropy. The event \(B'\) can be chosen separately on each component. Therefore for every pair \(A,B\)
\[
       \boxed{\quad
       \langle 1_A,1_B\circ T\rangle
          =\mu(A\cap T^{-1}B)
          =\sup_{B'}g_{T^L}(A\cap T^{-1}B,B').\quad}                \tag{20}
\]
The tested time difference remains one tick. Only repetition of the same question uses stride \(L\). One can take a supremum over all positive integer strides if \(h(T)>0\) is unknown, since every gain is at most the event probability. On a standard measured space any dense family of marks in the measure algebra suffices by entropy continuity. In particular, for an ergodic positive-entropy stationary finite-alphabet process, all cylinder probabilities are recovered using only finite-window markers and the dimension increments (19). This includes processes with a nontrivial Pinsker factor. A finite stride suffices, while the family of possible windows need not have bounded length.

These formulas use only the dimensions of the curves' Stieltjes measures. If the entire CDF values were supplied, a first-symbol probability could of course be read off directly.

## 7. The exact cost of fixing the same markers for every query

Fix \(m\ge1\) events \(B_1,\ldots,B_m\) once, before the query \(E\). Consider either the best or the average of their gains,
\[
 G_{\max}(E)=\max_i g_S(E,B_i),\qquad
 G_{\rm av}(E)=m^{-1}\sum_i g_S(E,B_i).
\]
Both are lower estimates of \(\mu(E)\). Write \(H_b(p)=H_2(p)/\log2\) in bits.

**Theorem F.** Suppose \(S\) is ergodic of entropy at least \(m\log2\), or \(S=T^L\) for ergodic \(T\) with \(Lh(T)\ge m\log2\). For either estimate \(G\) and every \(0\le p\le1\),
\[
    \inf_{B_1,\ldots,B_m}\ \sup_{\mu(E)=p}
          \big(\mu(E)-G(E)\big)=
           \min\{p,H_b(p)/m\}.                                    \tag{21}
\]
One bank comes arbitrarily close to the upper estimate for **all** \(p\) simultaneously. Hence the infimum of the worst error with no prescribed \(p\) is \(1/m\) for \(m\ge2\). For one marker it equals the unique root in \((1/2,1)\) of \(H_b(p)=p\), about \(0.7729\). This is a minimax assertion for the two estimators displayed here. Other uses of the data are not restricted by (21).

**Achievability.** Choose a joint \(m\)-bit partition \(Q=(1_{B_1},\ldots,1_{B_m})\) with entropy rate at least \((m-\epsilon)\log2\). Apply (17) successively with permitted event \(X\) and side partition the previously chosen bits, separately on each ergodic component when necessary. Given the \(E\)-word, the missing digits of the masked \(Q\)-word cost at most \(m(1-p)\) bits per step. Conditional subadditivity therefore gives
\[
             m-\epsilon\le H_b(p)+\sum_i g_S(E,B_i)+m(1-p).
\]
Both estimates have deficit at most \(\min(p,(H_b(p)+\epsilon)/m)\).

**Converse.** The fixed events \(B_i\) can be arbitrary. Suppose \(0<p<1\) and choose any
\[
                r<\min\{p,H_b(p)/m\},\qquad r>0.
\]
Take \(k/N\to p,\ s/N\to r\) so that \(s\le k\) and \(\binom Nk\ge 2^{ms}\) for large \(N\). Fix an injection of all \(ms\)-bit strings into length-\(N\) binary words of weight \(k\).

Use a preimage tower of height \(M=JN\) for \(S\) with coverage approaching one. Write an \(E\)-word on each of its \(N\)-blocks, working **backwards** from the top. Start with a fixed weight-\(k\) word on the last block. In a block already written, designate its first \(s\) ones as selected positions. Encode the \(m\) marker values at all these \(s\) positions by the chosen injection into the **preceding** block's \(E\)-word. Continue to the bottom. This defines an event on the original space because every bit being written only requires the subsequent block and information even further in the future. Outside the tower take \(E\) empty.

Let \(\eta\) be tower coverage. The resulting mass is \(p'=\eta k/N\). Reveal the binary indicator of the bottom level, costing at most \(H_b(1/M)\) bits per step. On a long segment this determines the positions of all whole towers traversed, up to two boundary fragments. By decoding the preceding \(E\)-block, the receiver knows every marker value on the selected positions of every block except the first in each tower. Their total frequency in expectation is \(\eta (1-1/J)s/N\), since each level has the same mass and the forward map transports the corresponding conditional probabilities to successive levels. Every other marked position costs at most one bit per marker. Therefore, simultaneously for all \(i\),
\[
      g_S(E,B_i)\le p'-\eta(1-1/J)s/N+H_b(1/M).
\]
By nonatomicity adjust \(E\) to exact mass \(p\) with symmetric difference \(|p'-p|\). This changes each gain by \(o(1)\) as \(p'\to p\), since each joint symbol is determined by \(E\) and the fixed marker and only changes on this small set. More explicitly, the conditional entropy of the perturbed ternary symbol given the old one is at most \(H_b(|p'-p|)+|p'-p|\) bits and the binary bound is \(H_b(|p'-p|)\). Let \(N,J\) grow and coverage tend to one. The deficits approach at least \(r\). The arbitrariness of \(r\) proves the converse, with \(p=0,1\) immediate.

Equations (20) and (21) distinguish two experimental resources. Optimizing a single marker separately for each event gives exact recovery. A common set of markers gives uniform simultaneous approximation with a sharp cost, even when the unknown queries may themselves depend on the chosen markers. No physical sampling interval is being sent to zero.

## 8. Nonergodic systems and the exact invisible part

Drop ergodicity and use information dimension as in (19). Let \(Z\) be the largest invariant event on which the restricted system has zero entropy and put \(X_+=X\setminus Z\). Such a largest event exists. An invariant event qualifies exactly when all its subevents have zero indicator entropy, by decomposing the process over that event and its complement. The family is closed under countable unions by the sigma algebra property of \(\Pi\), and a sequence with measures tending to the supremum suffices.

**Theorem G.** Collapse vertices with identical incoming neighborhoods in the directed graph of positive dimensions. If \(X_+\) has positive measure, the resulting graph determines the restricted endomorphism on \(X_+\) up to conjugacy preserving the measure class. If the numerical information dimensions are retained, it determines that restriction up to conjugacy preserving the **unnormalized measure**, including the relative weights of invariant components. Conversely these conjugacies preserve the corresponding quotient graphs. Before taking the quotient the only extra invariant is the cardinality of the event algebra on \(Z\), as the common multiplicity of duplicate vertices. If \(X_+\) is null the graph is edgeless.

For the proof, splitting over the invariant regions costs at most \(\log 2\) in total block entropy. Thus every edge weight equals the corresponding weight on \(X_+\) under normalized restriction, multiplied by \(\mu(X_+)\). On \(X_+\) the lemma of Section 1.1 still holds. Indeed if \(D\) violated it, pass to \(V=\bigcup_{j\ge0}T^{-j}D\), an invariant event modulo null sets by measure preservation. The hitting time of \(D\) is finite on \(V\), and the restrictions of Pinsker events still have zero entropy there. The proof by (2) would give zero entropy on \(V\), contradicting maximality of \(Z\).

Consequently (3)–(5) apply without change on \(X_+\). Its columns are distinct. In the original graph two vertices have the same column exactly when they agree on \(X_+\), and then also have the same row. Their free choices on \(Z\) account for the stated multiplicities. The reconstructed Boolean algebra and pullback give measure-class conjugacy by transporting a faithful probability along the order isomorphism. Conversely zero entropy of any indicator is unchanged by passage between equivalent invariant probabilities. If \(H(U^n)=o(n)\), for every \(\epsilon>0\) at most \(e^{\epsilon n}\) input words carry probability tending to one, by Markov's inequality on the block information. Absolute continuity gives the same high-probability cover for the second probability, so its entropy rate is at most \(\epsilon\).

For numerical weights compare the two equivalent finite invariant measures \(\mu,\nu\) on the reconstructed region. For a finite measure, weight entropy by total mass after normalization, taking zero for the zero measure. In this convention entropy rates add over sums of invariant measures, since revealing a finite mixture label costs bounded total entropy. Numerical weights with second vertex the full event give all such weighted indicator rates. Put \(f=d\nu/d\mu\). Invariance gives \(\mathbb E_\mu(f\mid T^{-1}\mathcal B)=f\circ T\). The two functions \(f\) and \(f\circ T\) have the same distribution, so equality in conditional Jensen for \(s\mapsto e^{-s}\) gives \(f=f\circ T\) almost everywhere. If \(\{f\ge1+\epsilon\}\) is positive for some \(\epsilon>0\), it is invariant and contains a subevent \(C\) of positive indicator entropy. The weighted rate of \(C\) under \(\nu\) is at least \(1+\epsilon\) times its rate under \(\mu\), by splitting off \(1+\epsilon\) times the restriction of \(\mu\) to that invariant set. This contradicts equality. Interchanging the two measures proves \(\mu=\nu\).

In particular, reweighting two inequivalent positive-entropy ergodic components leaves the positive-dimension graph unchanged while changing the measured system. The numerical dimensions distinguish those weights. Within a wholly zero-entropy component, even numerical dimensions vanish.
