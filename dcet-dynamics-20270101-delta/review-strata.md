# What the complete family of local caps identifies

The countable-iterate proofs in [R and I](review-pressure.md) and [S–V](strata.md) hold. There is also a reduction of their experimental input. For a finite-dimensional compact homeomorphism of finite entropy, **all** those optima with arbitrary trajectory-dependent costs contain exactly the information in the simultaneous first-step state optima and one nonnegative rectangle perturbation at a time. The resulting graph can be strictly larger than the positive-entropy core and strictly smaller than the support of all invariant probabilities. Both strict inclusions occur in the same example. An independent full shift then identifies the whole latter graph.

## 1. Proof checks

* In (R1) a convex combination of positive-entropy measures divided by their respective entropies has total mass \(b\), and after division by \(b\) its entropy is \(1/b\) by affinity. In the closure argument the invariant remainder need only have nonnegative entropy. It need not be ergodic. The invariant-simplex qualification in the reverse direction matters.
* In the discontinuity example, fixed block length gives unique parsing at the declared origin, so distinct ordered pairs of permutations really do supply \((N_j!)^2\) words. Every pair of consecutive blocks is admitted somewhere, including doubles. Odd length switches the parity of the starting position on each subblock. Consequently the internal occurrences at a fixed parity in the first \(2N_j\) subblocks sum to one full set of ordinary internal counts. The crossing and endpoint errors divided by length vanish in the stated order. This proves uniqueness for the square as well as the shift. On each finite layer the edges with unchanged second coordinate form a spanning chain for both phase advances, so the common invariant probabilities do have the asserted form. Their maximal entropies \(\log 8\) dominate both limiting entropies strictly. This gives the claimed failure of upper semicontinuity with identical one-coordinate data.
* In (R5) the truncation for a large jump is applied **before** any still earlier attenuation. All these operations decrease the current value. Thus one large letter kills the entire edge contribution at the selected resolution, independently of its position. Each letter receives only finitely many requirements when the selected prefixes grow strictly. For a fixed letter the prepending inequality gives the cap on small edges, and every edge of a near-minimal chain is small when the endpoints approach one another. This argument would not give a single prescribed neighborhood for all iterates.
* For signed paths, a first crossing in (S2) may overshoot. Unit corrections from the overshoot back to the cut and from the cut back to the overshoot cost at most \(2KM\). In the lower bound of S, positivity bounds every prefix of the chosen path even if some intermediate times leave the target window. In (S4), shortening to \(\lceil R/m\rceil\) preserves the lower bound on the endpoint costs, because the shortened endpoint has cost at least its length times \(m\). The array length is then bounded by \(4R/m\). Translating each member to its left endpoint changes neither the globally chosen comparisons nor their periodic smoothing.
* In U the use of two independent labels even at \(t=0\) is necessary for the stated two-block matching. Partial final groups have negligible relative size. The backward frozen tail of each fixed tag permits arbitrary long negative windows with only a bounded extra label cost, so it cannot add a second entropy term. The signed endpoint lower estimate on the base uses the same cylinder law on \(E_h\), since an orbit window always includes its positive part. In (S8) the [interval product formula, Theorem 6](https://arxiv.org/pdf/math/0703766#page=5) applies to arbitrary metric remainders. Measurability of the successful-label set is unnecessary. The integrated lower bound uses a measurable superlevel set containing it, and countable stability only after the compact tags are fixed. In (S9) the leftover intermediate index is between the endpoints of the exposed face and costs at most \(h\).

## 2. Longer jumps have an additive approximation

In this section let \(T:X\to X\) be a homeomorphism of a nonempty finite-dimensional compact metrizable space, \(h=h_{\rm top}(T)<\infty\). Denote the optimal dimension for the two simultaneous local bounds on \(T,T^{-1}\) by \(D_T(u,v)\), with both positive continuous functions evaluated at the starting point of the jump. Use \(D_T^+(u)\) for the forward bound alone.

**Proposition J1.** For a fixed finite signed prefix as in Theorem S and its least costs \(W_n\),
\[
      \mathcal D_T(\mathbf v)=\lim_{l\to\infty}
                     D_T(W_l/l,W_{-l}/l).                         \tag{J1}
\]
Likewise a finite positive prefix has optimum \(\lim_l D_T^+(W_l/l)\), also for a continuous endomorphism with finite entropy and finite meeting bound. In the invertible case
\[
       D_T^+(u)\le D_T(u,a)\le D_T^+(u)+h/a                       \tag{J2}
\]
for constant \(a>0\), with the analogous backward statement.

Indeed (S2), and its positive counterpart by cutting the crossing jump, give uniformly in \(x\) for each sign,
\[
 \left|W_{\pm n}(x)-\frac{1}{l}
          \sum_{j=0}^{n-1} W_{\pm l}(T^{\pm j}x)\right|
            \le Cn/l+O(Ml+C)\qquad(n\ge l).
\]
Average the length-\(l\) block decompositions over the \(l\) starting residues, with the two possible end fragments. The lower bound \(mn\) shows that at sufficiently long lengths the relative errors go uniformly to zero as \(l\) grows. This passes unchanged through infima over covering members and through the minimum of the two endpoint costs. Thus the critical exponents are within factors tending to one, uniformly in the tested sets. Empty sets retain the empty convention. Passing to the coefficients of P or S proves (J1), with no ergodic theorem on the particular subsets being tested.

For (J2), refine a forward member of length \(n\) and cost exponent \(R=\inf_V\sum_{j<n}u(T^jx)\) by a backward orbit cover of length \(q=\lceil R/a\rceil\) at the required fixed resolution. The signed cost exponent is at least \(R\), and at most \(e^{(h+\epsilon)q}\) copies suffice for large lengths. Thus the signed critical exponent of every nonempty subset is at most its forward value plus \(h/a\). Apply the same static deletions in both experiments and use S and P. The other inequality follows by relaxing the constraints.

Countably many jumps now use only the supremum of these finite-prefix answers, by I and S. The approximation in (J1) is for each fixed prefix. No uniform defect as its length increases is needed.

## 3. A canonical domain of determination

Call an open set inactive if changing either or both state costs there, with no change outside it, never changes \(D_T\). Write \(A_T\) for the complement of the union of inactive opens. Write \(C_T\) for the closure of the union of the supports of **all** invariant probabilities, and \(X_+\) for the corresponding union closure for positive-entropy ergodic probabilities.

**Theorem J2.** The set \(A_T\) is the least closed set on which the restrictions of the two costs determine \(D_T\). It is invariant in both directions and
\[
                         X_+\subseteq A_T\subseteq C_T.            \tag{J3}
\]
After identifying the state spaces, the following three data are equivalent.

1. All optimal dimensions of S and I for arbitrary positive, negative or simultaneous finite or countable prefixes, with each penalty any positive continuous function of the complete trajectory.
2. The two-cost state functional \(D_T\) and the restriction \(T|_{A_T}\).
3. The state functional \(D_T\) together with its values when **one** cost at a time is increased by \(f(x)g(Tx)\), for arbitrary nonnegative continuous \(f,g\).

The active set and graph are determined from these data. In particular when \(A_T=X\) every identifying homeomorphism is a conjugacy. The forward-only analogue, with penalties depending on forward trajectories, holds even for continuous endomorphisms of finite entropy and finite meeting bound.

**Proof.** The functional is monotone decreasing in the costs. It is continuous in the uniform norm locally on the positive cone, since multiplicative errors at most \(1\pm\epsilon\) give inverse multiplicative bounds on the nonnegative coefficients in S. A change supported in a compact part of the union of inactive opens decomposes into finitely many changes there by a partition of unity. Intermediate pairs are pointwise convex combinations of the initial and final pairs. General differences vanishing on \(A_T\) are uniformly approximable by such changes by cutting them off near \(A_T\). Minimality follows from the definition. Pulling the admissible metrics back by \(T^{\pm1}\) shows invariance of the functional under simultaneous translates and hence invariance of \(A_T\).

If two pairs coincide on \(C_T\), their differences have absolute values with uniformly vanishing forward and backward empirical means. Otherwise a subsequential limit of empirical probabilities would be invariant with positive integral of a function vanishing on every invariant support. Since each endpoint cost grows at least linearly, the covering exponents are unchanged. This proves the second inclusion. The first follows from (J2) and the rectangle detection theorem [Q](pressure.md). Indeed if all state costs on an open set are inactive for the pair, then forward state changes there are inactive in the limit. Theorem Q detects a rectangle based in each open set meeting \(X_+\).

For nonempty opens \(U,V\) the graph over \(A_T\) meets \(U\times V\) exactly when one of the experiments in part 3 with supports in \(U,V\) changes its answer. Necessity of an intersection for a change follows by the restriction property. Conversely choose an active point in \(U\cap T^{-1}V\) and a relatively compact neighborhood there. A change inside that neighborhood must affect some answer. By comparison with the componentwise maximum of the original and changed pairs, and changing the two components successively, a single nonnegative increase suffices. Cut it down to compact support inside the neighborhood by continuity of the functional. Use this increase as \(f\), and take \(g=1\) on the image of its support, supported in \(V\). This proves rectangle detection.

Finally assume the data in part 2 agree. The entire trajectories of active points agree by invariance and invertibility. For a finite prefix, the least path costs from active points agree, since every vertex of every candidate path stays active. Thus the state pairs in (J1) agree on the active set. Use (J1), (J2) and the countable supremum to obtain part 1. Part 1 supplies part 3 directly, completing the equivalence. For a possibly noninvertible forward map the active set \(A^+\) still satisfies \(T(A^+)=A^+\). Indeed \(D_T^+(u\circ T)=D_T^+(u)\) by bounded difference of orbit sums, so \(T(A^+)\) is determining and contains \(A^+\). If \(V\) is inactive and a nonnegative increase is compactly supported in \(T^{-1}V\), dominate it by \(g\circ T\) for a nonnegative \(g\) supported in \(V\). The optimum for \(u+g\circ T\) equals that for \(u+g\) by bounded difference, hence equals that for \(u\). Monotonicity proves inactivity of the preimage. This gives the other inclusion and (J1) gives the forward-only result.

## 4. Two directions together see more than either alone

Already on a **zero-dimensional** space there are examples where, denoting the separate directional active sets by \(A_T^+,A_T^-\),
\[
       X_+=A_T^+=A_T^-\ \subsetneq\ A_T\ \subsetneq\ C_T
                      \ \subsetneq\ X .                           \tag{J4}
\]
Two nonconjugate maps on the same space have identical separate-direction responses even for arbitrary trajectory penalties, distinguishable by a simultaneous first-step test. There are also maps with the same joint active graph and all the same constant caps whose nonconstant simultaneous optima differ. Since the dimension of the space is zero, these distinctions occur at leading order.

### Labels and the common space

Take disjoint binary alphabets \(B_+,B_-\), a further alphabet \(P\) of four symbols and any permutation \(\pi\) of \(P\). In their two-sided shift let \(Y_\pi\) consist of sequences with at most one change of alphabet and with \(P\)-runs following \(\pi\). Allow changes only between \(P\) and one of the binary alphabets. This is a closed invariant zero-dimensional space. Its invariant probabilities live on the two binary full shifts \(Y_+,Y_-\) and the finite permutation system \(Y_P\). The event of a change at a given site has disjoint translates. Put \(h=\log 2\), let \(\mu_\pm\) be the fair binary laws and let \(\nu\) be the uniform probability on the four permutation phases, including all cycles. Add a separate isolated fixed point \(o\).

Choose a real parameter \(5h/8<t\le3h/4\). Construct a compact set of labels \(e\) in the ambient shift, using independent choices for the two halves. Starting at zero forwards and at minus one backwards, partition each half outwards into groups indexed by \(k=2,3,\ldots\), group \(k\) consisting of \(4k\) successive blocks each of length \(4k\). Each block in outward order consists of \(3k\) symbols in \(B_+\) on the positive half, or \(B_-\) on the negative half, followed by \(k\) symbols of \(P\). Internal word rules refer to ordinary increasing time on either side.

In each binary part use the same list of \(M_k\ge 2^{3k-1}\) binary words whose internal frequencies of every fixed word tend uniformly to the fair frequencies. These exist by the variance and diagonal argument in [U, §2.1](strata.md), with arbitrary choices for finitely many short blocks. In each group take
\[
                 r_k=\left\lfloor\frac{16kt}{3h}\right\rfloor
\]
independent binary word labels and cycle through them to fill all \(4k\) blocks. Independently, bundle successive blocks four at a time. Choose the initial symbols at the **leftmost** positions of their four permutation parts to form any permutation of \(P\), and continue each part by \(\pi\).

Empirical probabilities in the two directions converge uniformly on the label set to
\[
                        \xi_\pm=3\mu_\pm/4+\nu/4.
\]
Indeed the incomplete final group costs \(O(k^2)\) against previous length of order \(k^3\). Boundary positions have zero density. At any common offset within the four permutation parts of a bundle the symbols comprise \(P\), giving the required frequency for each fixed finite permutation word up to a negligible end loss, regardless of cycle structure. The free blocks give the binary part. This proves the assertion by cylinder approximation. Also each half has initial word count at most \(e^{nt+o(n)}\) and maximum word probability at most \(e^{-nt+o(n)}\) under independent uniform choices of all the free variables. Indeed group \(k\) has \(16k^2\) sites and log count \(r_k\log M_k+k\log(4!)=16k^2t+O(k)\), with all variables readable on complete groups. The estimates persist under a fixed shift of the observation window.

Attach one copy of this compact label set at each integer tag \(j\), with shift coordinate \(S^j e\) for the ambient shift \(S\). Use the ambient product with the one-point compactification of the integers and place \(Y_\pi\) over the added point. Adjoin the isolated point \(o\). The space is compact because arbitrarily late fixed windows in either direction encounter at most one alphabet change. It is zero-dimensional. The homeomorphism \(T_{\pi,t}\) advances tags keeping labels fixed, and shifts the base. All invariant laws live on the base and the isolated point. On a fixed tag the two empirical laws just computed still hold in the compact space, since the tags approach the base in either direction.

These spaces identify homeomorphically, preserving each binary shift, \(o\), and the current symbol at every other state. On the base keep every binary symbol and the location of every alphabet change. For a permutation run keep the symbol nearest index zero and continue by the new permutation in both applicable directions. This is continuous across limits since the anchoring position of a visible run is locally fixed as soon as the window sees that run. On a tag match a window centered at zero in the shifted label, using radii tending to infinity with \(|j|\) slowly enough that the window meets at most one permutation part and one binary part. At finitely many early tags take radius zero. Preserve the visible binary symbols and, for any visible permutation part, match its symbol nearest the center. This gives a bijection of the finitely many nonempty word classes, since the two choices are independent and a single binary part has the same possibilities for every \(t\). Each class is a Cantor space, so choose a homeomorphism on it. At base limits the growing-window condition gives continuity in both directions. We transport all maps to this common space.

### Computing the active domains

In either direction the one-sided optimum is the maximum of the directional weighted entropies of the two full shifts, by the variational formula and dimension zero. It is independent of \(\pi,t\) and depends only on the costs on \(Y_+\cup Y_-\). Thus both separate active sets equal \(Y_+\cup Y_-=X_+\) by (J3) and its directional version. By J2 all separate-direction experiments agree.

On nonisolated components prescribe forward and backward costs by the current alphabet,
\[
          (u,v)=(1,4)\text{ on }B_+,\qquad
          (4,1)\text{ on }B_-,\qquad (1,1)\text{ on }P.
\]
Use \((1,1)\) on the isolated point. Increase only \(u\) by a nonnegative continuous function \(f\) vanishing on the binary full shifts. Then
\[
                 D_T(u+f,v)=
                  \max\left\{\frac54 h,\
                       t\left(1+\frac1{1+(\int f\,d\nu)/4}\right)
                       \right\}.                                \tag{J6}
\]
Indeed on either full shift the endpoint costs are constant per step. Their weighted two-sided dimension is \(h(1+1/4)\) by counting binary words and using the fair law on windows to match the upper bound. Each base subset with one prescribed change location and direction has entropy at most \(h\) for this experiment, by counting in the one free half at unit or larger costs. Their countable union, the finite orbit set and the isolated point do not raise the base answer.

On each fixed tag the two endpoint slopes converge uniformly to \(a=1+(\int f\,d\nu)/4\) and one. For the upper bound choose lengths \(p\) and \(q=\lceil ap\rceil\). The counts multiply and the lesser cost is \(ap+o(p)\). At any fixed resolution only a bounded extra number of symbols is required. For the reverse, on a sufficiently fine cover member meeting the tag, the projected outer probability is at most \(\exp(-(t-o(1))(p+q))\) and the endpoint cost is at most \(\min((a+o(1))p,q)\). Since \(p+q\ge(1+1/a)\min(ap,q)\), these bounds give the matching critical exponent. Countable stability now proves (J6).

At zero perturbation \(2t>5h/4\), so the optimum decreases strictly whenever \(f\) is nonzero at some permutation phase. Localizing \(f\) proves \(Y_P\subset A_T\). The isolated point never affects any response, since it is an invariant clopen singleton. Thus \(A_T=Y_+\cup Y_-\cup Y_P\), whereas \(C_T=A_T\cup\{o\}\). The tags are wandering, giving (J4).

Take one permutation to be a four-cycle and the other two disjoint transpositions, at the same \(t\). The counts of points fixed by the square differ, so the homeomorphisms are not conjugate. A simultaneous experiment distinguishes them. Choose a source phase and its first successor for one permutation that is not its successor for the other. Use a rectangle supported on neighborhoods isolating these phases within \(C_T\), positive on the chosen pair. Formula (J6) drops for the first map and stays unchanged for the second.

Alternatively fix \(\pi\) and vary \(t\). The entire active graph is then fixed. All constant first-step signed optima at costs \(a,b>0\) equal \(h(1/a+1/b)\), since the full shifts attain this and the tags contribute only \(t(1/a+1/b)\). Constant iterate lists reduce to such constants by (J1). Nevertheless (J6) at \(f=0\) distinguishes every \(t\). The state functional in J2 cannot in general be dropped.

## 5. One independent companion

Use a full two-sided binary shift \(R\) on \(Z\) as an independent companion, allowing arbitrary joint penalties on the product space. Then
\[
               (X\times Z)_+=A_{T\times R}=C_{T\times R}
                                    =C_T\times Z .
\]
The upper inclusion follows by projection of invariant probabilities. For the lower inclusion multiply any invariant probability on \(X\) by the fair Bernoulli law. Almost every ergodic component projects onto that same Bernoulli law by extremality, hence has entropy at least \(\log 2\). The product support is therefore contained in the product positive-entropy core. Take the closure over all original invariant probabilities and use (J3). Thus one such companion and leading two-time responses already determine the graph on the entire original measure center by projection. This differs from adjoining independent factors and retaining only the constant-cost optimum.

The conclusion cannot in general extend to conjugacy on all of \(X\), even if **every** independent finite-dimensional finite-entropy compact homeomorphism is allowed with the full family of joint experiments. Here is an elementary example. In a convergent sequence with its limit point, let one homeomorphism have one bi-infinite orbit on the isolated points and the other have two. Both fix the limit. Optionally adjoin the same binary full shift as an invariant clopen component to both systems for positive entropy. The number of isolated orbits prevents conjugacy. In a product with a companion, each isolated slice is compact and the two tails of its first coordinate approach the same fixed limit. For a fixed positive or signed finite prefix the least costs per length on that slice differ by \(o(|n|)\), uniformly over the companion, from those over the limit slice. Indeed each penalty discrepancy at vertex \(j\) tends uniformly to zero as \(|j|\to\infty\), including for continuous whole-trajectory penalties by uniform continuity on the compact product trajectory space. Positive costs make optimizing paths simple and confined to an interval of length \(O(|n|)\). Summing the discrepancies on the distinct vertices proves the estimate in both directions.

Inside a fixed slice, orbit diameters of subsets are exactly the corresponding companion diameters in a maximum product metric. Covers can be restricted to the slice and relatively open members enlarged at each finite length with arbitrarily small losses. Thus all static deletion coefficients on each isolated slice equal those on the limit slice. Countable closed stability of the coefficients follows by the same residual zero-set argument as in RC, or directly by taking the union of per-slice deletions and using the countable closed sum theorem on the remainder. Consequently all product answers agree, including countable prefixes by I and S. This example bounds graph recovery. More complicated wandering parts can still affect the numerical optima, as §4 and U demonstrate.
