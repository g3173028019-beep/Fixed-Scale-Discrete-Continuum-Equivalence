# A single deletion for all schedules

The dimension and entropy arguments of [RC](review-caps.md) hold for the stated arbitrary deletions. The subspace cohomology check is below. The coefficients have a further description by a **single** exceptional set for all schedules, yielding an exact product law for interval towers.

## 1. Checking the passage to arbitrary subspaces

For (RC5), restriction to \(G\) takes the full inverse image, so the map remains closed with compact fibers. In fact the image of a relatively closed set cut out by an ambient closed \(F\subset Z\) is \(G\cap f(F)\). All subspaces in question are separable metrizable. No descriptive-set hypothesis on \(G\) is needed.

For the preliminary finite-dimensionality step one can even avoid the full closed-map Hurewicz theorem. If the proposed bound is \(b<\infty\), both base and fibers have dimension at most \(b\). Given an open cover of the restricted source, cover each compact fiber by a finite relative refinement of multiplicity at most \(b+1\). Shrink it on that fiber and extend the shrunk members to open sets subordinate to the original cover whose closures on the fiber stay inside their assigned relative refinements, using normality. Their union covers the fiber and the finitely many forbidden intersections of \(b+2\) closures miss it. Closedness of the map thus gives a base neighborhood on whose preimage that family covers with multiplicity at most \(b+1\). Refine the resulting base cover to multiplicity \(b+1\) and restrict the chosen families to the corresponding inverse images. This gives a refinement of multiplicity at most \((b+1)^2\), enough for Alexandroff.

The comparison used in RC is exactly [Theorem A.9.4, p. 395](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/greuel.pdf#page=405), for abelian sheaves on paracompact spaces. [Proper base change, Lemma 20.18.1](https://stacks.math.columbia.edu/tag/09V4) requires closedness, separatedness and a quasi-compact fiber, all satisfied. Local finiteness ensures that the restricted supports in the cocycle argument have closed union. Refining on that closed union need only give the order bound there. The augmented refinement off it can have arbitrary order, since each component already vanishes wherever used there.

For clarity, the relative cohomology comparison in [the compact review](review-meetings.md) also works here. For the kernel of the restriction of the integer sheaf to a closed subset, compare relative nerve cochains with sections on intersections that are locally constant and vanish on that subset. Start with a locally finite cover and shrink with closures inside parents. Near any point only finitely many shrunk closures meet a sufficiently small neighborhood. Discard those not containing the point by shrinking that neighborhood further. Every relevant old component is now defined at the point and can be made constant throughout the neighborhood, since there are finitely many. Refine the shrunk cover jointly with these neighborhoods. Any nonempty new intersection lies in one of the neighborhoods, with its assigned shrunk parents meeting that neighborhood, so the pulled-back section is constant there. This converts both cocycles and primitives after refinement, establishing the claimed relative comparison. [Dranishnikov and Levin, Theorem 2.1 and §3](https://arxiv.org/pdf/1112.1974#page=4) use separable metrizable spaces for Alexandroff and the sphere-extension criterion. The latter also validates the direction-extension step in (RC1), where the high-norm subset is closed **relative to the residual space**.

## 2. The deletion identity

For an arbitrary subset \(W\subset X\) let \(R(W)\) be the supremum of the chain totals in (M1), using the same dimension strata on arbitrary subspaces, with \(R(\varnothing)=-\infty\). For compact sources the identification with stable slots follows from [M](meetings.md). On general subsets only the chain definition is used.

Call a set saturated if membership of \(x\) and \(Tx\) is equivalent. The saturation of \(B\) is
\[
          [B]=\bigcup_{i,j\ge0}T^{-i}(T^jB).
\]
It preserves sigma-compactness and Bowen entropy, the latter by countable stability, monotonicity and \(h_B(TF)=h_B(F)\) for all subsets.

**Theorem RD.** For every \(k\ge0\),
\[
        H_k=\min_{B\subset X}\{h_B(B):R(X\setminus B)<k\}.
\]
There is a saturated sigma-compact minimizer. These can be chosen simultaneously decreasing in \(k\).

For saturated \(G\), one has \(E_r(A\cap G)=E_r(A)\cap G\), since whole fibers are kept or lost. Thus every chain source in the residual space is the original chain source intersected with \(G\). If deletion of \(B\) lowers the rank below \(k\), its saturation does so too. For any prefix spending at most \(k\) with terminal cost still needed \(j\), the resulting terminal source \(A\) satisfies \(\dim(A\setminus[B])<j\). This bounds \(\Gamma_j(A)\) by \(h_B(B)\), so (RC3) gives the lower bound on the deletion cost.

Conversely, for every such prefix choose a sigma-compact minimizer in (RC1). Saturate their countable union. The entropy is at most \(H_k\), and the residual space fails every chain of total exactly \(k\). A chain of larger total could be reduced to total \(k\) by decreasing its entries, which only enlarges later sources. Hence the residual rank is below \(k\). Finally replace each minimizer by the union of the minimizers at all higher or equal orders, using monotonicity of \(H_k\). This preserves equality at every order.

In particular the metric budget is the optimal simultaneous bound on \(ak+h_B(B_k)\) over decreasing saturated exceptions satisfying \(R(X\setminus B_k)<k\). The same exceptions work for all \(a>0\).

## 3. A product with a zero-entropy interval tower

Let \(U\) be a finite tower of \(d\) interval layers as in [MP, §2.3](meetings.md). Each nonterminal layer is a Cantor set times an interval and maps onto the next layer by its Cantor coordinate alone. The terminal singleton is fixed. For **every** compact system \((X,T)\),
\[
 H_k(U\times T)= H_{\max(0,k-d)}(T),\qquad
 Q_{U\times T}(a)=ad+Q_T(a).
\]

For the upper bound, take a saturated minimizer for order \(j=k-d\ge0\) in \(X\), with complement \(G\). Cross the deletion with the entire tower. Its entropy is unchanged, since a cover at any fixed resolution of the tower through its bounded termination time suffices for all lengths. The residual product has rank at most \(d+R(G)\). To see this directly, split by the finitely many starting layers. Throughout any fixed layer path the source at each step is contained in that layer times the corresponding base source obtained by replacing a charge \(r\) by \((r-1)_+\) on a nonterminal layer and leaving it unchanged on the terminal layer. On fibers this follows from the product upper bound. At the final step use the same bound for a compact layer times the possibly noncompact terminal base source, by ordinary closed-map Hurewicz applied to projection. The split is legitimate because all resulting base sources are sigma-compact sets intersected with \(G\), hence countable unions of relatively closed sets in \(G\). The countable closed sum theorem therefore commutes with the finite unions at every step. At most \(d\) units were discarded. This proves the upper bound by RD, with orders below \(d\) bounded by full entropy.

For the converse project any product deletion to the base and saturate the projection there. This cannot increase Bowen entropy. Call the complement \(G\). The residual product contains the whole tower times \(G\). Any base chain on \(G\) can be extended to a horizon of at least \(d\) without losing total cost. Indeed its terminal source is a countable union of \(K\cap G\) with \(K\) compact. A piece realizes the required finite terminal charge by the countable closed sum theorem. On that piece apply (RC5) to \(T|_K\) over \(G\cap T(K)\). Saturation identifies the full restricted inverse image with \(K\cap G\). The resulting two-step dimension bound allows splitting the terminal charge between the current and next times. Repeat as needed.

Synchronize this chain with a start at the first tower layer. At the first \(d\) transitions add one to the charge. Each relevant fiber in the tower contains an interval, and the corresponding base fiber is sigma-compact because the entire fiber lies in \(G\) and the uncut source was sigma-compact. Product with an interval adds one to its dimension by compact pieces. Thus the product chain retains the entire next layer times the next base source. Its terminal test uses only the base dimension. This yields rank at least \(d+R(G)\) when \(G\ne\varnothing\), with infinity allowed. If the original product deletion lowered rank below \(k\), RD now gives the lower bound at base order \(k-d\) when \(k\ge d\). When \(k<d\), it forces \(G=\varnothing\), giving full base entropy. The budget identity follows by (C2).

In this proof (RC5) is doing more than removing exceptional entropy sets. It ensures that a terminal dimension test can always be spread over a longer chain on a saturated remainder, even though that remainder might contain no compact subset of the required dimension.
