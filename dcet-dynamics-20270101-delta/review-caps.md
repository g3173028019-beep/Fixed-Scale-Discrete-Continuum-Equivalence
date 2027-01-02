# Removing the scalar tests from the entropy spectrum

This note checks [Theorem C](caps.md) and combines it with the dimension recursion of [Theorem M](meetings.md). The result describes every coefficient of the Lipschitz budget by covering dimension, Bowen entropy of subsets, and the fibers of one forward step. No metric optimization, chosen observable or perturbation radius occurs in the new formula.

## 1. The formula

Let \(T:X\to X\) be continuous on a nonempty compact metric space. Use \(-\infty\) as both dimension and entropy of the empty set in this note. For a sigma-compact \(A\subset X\) and \(j\ge0\) put
\[
 \Gamma_j(A)=\min\{h_B(B):B\subset A,\ \dim(A\setminus B)<j\},
 \qquad E_r(A)=\{y:\dim(A\cap T^{-1}y)\ge r\}.                     \tag{RC1}
\]
The minimum exists and admits a sigma-compact minimizer, although the complement can be noncompact. Here \(\Gamma_0(A)=h_B(A)\), and \(E_0(A)=T(A)\). All entropy refers to the original forward dynamics.

Let \(H_{m,k}(A)\) be the coefficient (C1) with schedules restricted to times \(0,\ldots,m\), taking the entropy of the zero set **inside** \(A\). Use \(H_{m,0}(A)=h_B(A)\).

**Theorem RC.** For all such sources, horizons and orders,
\[
 \boxed{\quad H_{0,k}(A)=\Gamma_k(A),\qquad
 H_{m+1,k}(A)=\max_{0\le r\le k} H_{m,k-r}(E_r(A)).\quad}          \tag{RC2}
\]
Equivalently, start at \(A_0=X\), spend nonnegative integers \(r_i\) at successive steps and set \(A_{i+1}=E_{r_i}(A_i)\). Then the unrestricted coefficient in (C1) is
\[
 H_k=\sup_{m,\,\sum_{i<m}r_i\le k}
             \Gamma_{k-\sum_{i<m}r_i}(A_m).                         \tag{RC3}
\]
The empty chain is allowed. Thus Theorem C becomes
\[
 Q_T(a)=\sup_{m,\,(r_i)_{i<m},\,j\ge0}
       \left[a\left(j+\sum_{i<m}r_i\right)+\Gamma_j(A_m)\right].     \tag{RC4}
\]
All identities allow infinite entropy and dimension. Only the terminal operation in (RC3) asks for dimension after deletion of an exceptional set. Every preceding fiber uses ordinary covering dimension. A single fiber can have zero entropy and still contribute to the coefficient over a high-entropy set of its values.

### 1.1. A fact about generic tests

For a **fixed** schedule and sigma-compact source \(A\), write \(b\) for the supremum over open balls of the infimum of the zero-set entropy in each ball. For a residual set of tuples the zero-set entropy is at most \(b\). Indeed for a compact source, require the finite open covers of [§2 of the cap argument](caps.md) at every rational exponent above \(b\), every minimum length and inverse integer tolerances in radius and total cost. These requirements are open by compactness and dense by the definition of \(b\). At \(-\infty\) use emptiness, and at \(+\infty\) there is nothing to require. The same argument on countably many compact pieces and countable stability of Bowen entropy prove the assertion on their union. More generally, for each schedule the coefficient on a countable union of sigma-compact sets is the supremum over the pieces. One inequality is monotonicity, the other follows by intersecting their residual sets. Taking suprema over schedules preserves this countable stability.

We will also use \(h_B(TF)=h_B(F)\) for any subset \(F\). One inequality comes from dropping the first tick in a variable-length cover, losing at most a constant factor in the cost. For the other, pull a cover of \(TF\) back one step and split each pullback by a fixed finite cover of \(X\) at the desired initial diameter. Open enlargements at the relevant finite Bowen length allow for images that are not open.

### 1.2. The terminal operation

Fix \(k\ge1\) and write \(b=H_{0,k}(A)\). Select a sequence of continuous real functions \((f_i)\) on \(X\) such that every tail is dense in the uniform topology, and for every \(k\) distinct indices the corresponding simultaneous zero set in \(A\) has entropy at most \(b\). These are countably many residual requirements in the complete metrizable space of sequences, by Section 1.1 and the openness of finite coordinate projections. Remove the union \(B\) of all these intersections from \(A\). It is sigma-compact and has Bowen entropy at most \(b\).

On \(G=A\setminus B\), at most \(k-1\) of the \(f_i\) vanish at a point. The sets \(\{f_i>0\}\) give a basis, even after finitely many indices are discarded. For any point and relative neighborhood choose a continuous function positive there at the point and negative with a fixed margin outside an ambient open neighborhood inducing the chosen one. Approximate from the dense tail. On the common zero set in \(G\) of any \(j<k\) distinct indices the remaining positive sets still give a relative basis, with boundaries inside the corresponding \((j+1)\)-fold zero sets. Descending induction from the empty \(k\)-fold intersections gives small inductive dimension at most \(k-1-j\) there. Its equality with covering dimension for separable metric spaces yields \(\dim G<k\).

Conversely, take **any** \(B\subset A\) with \(\dim G<k\) for \(G=A\setminus B\). For an arbitrary continuous \(f:X\to\mathbb R^k\) and \(\epsilon>0\) we construct a perturbation of size below \(\epsilon\) without zeros on \(G\). On the relatively closed part \(G\cap\{|f|\ge\epsilon/4\}\) take the direction \(f/|f|\). It extends over \(G\) as a map to \(S^{k-1}\) by the [sphere extension characterization of dimension](https://arxiv.org/pdf/1112.1974#page=7). Extend the resulting direction to
\[
             W=G\cup\{|f|\ge\epsilon/2\}
\]
by the original direction on the added points. There is no discontinuity at the join because of the two different cutoffs.

For any \(\alpha>0\) this direction can be approximated within \(\alpha\) on \(W\) by a sphere-valued map \(v\) on some open \(O\supset W\). Indeed cover \(W\) by ambient open sets on whose traces the direction oscillates by less than \(\min(1/4,\alpha/4)\). On their open union, interpolate sample directions with a subordinate partition of unity. The interpolation is that close on \(W\), so restrict to its open nonzero locus and normalize. For a continuous \(0\le u\le1\) positive precisely on \(O\), set
\[
  g=\left((|f|-\epsilon/2)_++(\epsilon/8)u\right)v
            \quad\text{on }O,\qquad g=0\quad\text{elsewhere}.
\]
The magnitude vanishes continuously at the excluded points. On \(|f|<\epsilon/2\) the error is below \(5\epsilon/8\), and elsewhere it is at most \(\epsilon/2+\alpha\|f\|_\infty\). Choose \(\alpha\) small. This gives \(H_{0,k}(A)\le h_B(B)\), proving (RC1)'s minimum and the initial identity of (RC2). This argument does not apply Tietze extension to a nonclosed residual space. Order zero is immediate.

### 1.3. Dimension lowering after a deletion

We need the following form of (M2). If \(f:Z\to Y\) is a map of compacta and \(G\subset f(Z)\) is arbitrary, then
\[
 \dim f^{-1}G\le
     \sup_{q\ge0}\{q+\dim(G\cap E_q^f(Z))\}.                      \tag{RC5}
\]
In particular \(G\) need not be sigma-compact. Here are details of the extension. The restriction to \(G\) is perfect, since it is a base change of a map of compacta. If the right side is finite, both base and fibers are finite-dimensional with a common bound. The usual Hurewicz dimension-lowering theorem for closed maps of separable metric spaces gives finite dimension of the source. This last preliminary step is unnecessary if \(Z\) itself is finite-dimensional.

The sheaf proof in [§1.2 of the meeting calculation](meetings.md) now works with locally finite covers. In detail, [proper base change](https://stacks.math.columbia.edu/tag/09V4) applies to a closed map with compact fibers between metric spaces. Thus the \(q\)-th higher direct image of any abelian sheaf has nonzero stalks only in \(G\cap E_q^f(Z)\). For any sheaf whose nonzero stalks lie in \(E\subset G\), its cohomology in degree \(p>\dim E\) vanishes. Indeed represent a class by an alternating Čech cocycle on a locally finite open cover and pass to an open shrinking with closures in the original members. This uses [Čech comparison on paracompact spaces](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/greuel.pdf#page=405). The union of the supports of the component sections on intersections of the shrunken closures is **closed** in \(G\) by local finiteness, and lies in \(E\). Refine on this closed union to multiplicity at most \(p\), extend the relative opens to ambient opens subordinate to their assigned shrunken sets, and cover the complement by the shrunken sets minus the union. The restricted cocycle vanishes on this refinement. For an empty union the claim is immediate.

Consequently Leray kills every cohomology group of the source above the right side of (RC5) for arbitrary abelian sheaves. In particular it kills relative integral Čech cohomology for closed pairs by using the kernel of restriction to the closed part. Apply [Alexandroff's theorem for finite-dimensional separable metric spaces, Theorem 2.1](https://arxiv.org/pdf/1112.1974#page=4). This proves (RC5). Using a closed sum theorem on differences of fiber strata would not suffice here.

### 1.4. The induction in (RC2)

By Section 1.1 and the countable closed sum theorem on individual fibers, we may work with compact \(A\). As in [§1.1 of the meeting calculation](meetings.md), each \(E_r(A)\) is covered by countably many compact pieces on each of which one fixed open ball of \(r\) initial tests has a common zero on every corresponding fiber in \(A\). For \(r=0\) use \(T(A)\) and the empty test. On any piece choose a tail schedule of order \(k-r\) with times bounded by \(m\). For all perturbations in the product of the initial ball and a tail ball, the image under \(T\) of the full solution set in \(A\) contains the tail solution set on the piece. Entropy is unchanged by one forward step. Taking suprema and using countable stability gives the lower bound.

For the upper bound let \(b\) be the maximum on the right of (RC2). If \(b=+\infty\) there is nothing to show. Consider any schedule with \(l\) initial tests and \(k-l\) later tests. Move the latter back one step to form the tail schedule. For every \(r\le l\), augment this tail by \(l-r\) new tests at its time zero on \(E_r(A)\). The augmented schedule has order \(k-r\), so for a residual set of its tuples the entropy is at most \(b\). The residual-section theorem permits a single choice of the tail tuple in any prescribed open ball, such that all these sections in the added tests are residual. Denote the tail's compact solution set on \(X\) by \(C\), taking \(C=X\) for an empty tail.

The added tests are exactly static tests on \(C\cap E_r(A)\). Their density at entropy at most \(b\) and the terminal identity imply that for each \(0\le r\le l\) there is a sigma-compact \(B_r\subset C\cap E_r(A)\) with
\[
       h_B(B_r)\le b,\qquad
       \dim((C\cap E_r(A))\setminus B_r)<l-r.
\]
For \(r=l\) the entire intersection is deleted. Put \(B=\bigcup_{r\le l}B_r\), \(G=(C\cap T(A))\setminus B\). Applying (RC5) to \(T|_A\) shows \(\dim(A\cap T^{-1}G)<l\), since strata of order \(l\) or greater are absent. The perturbation construction in Section 1.2 now lets us choose the original \(l\) tests inside their prescribed ball missing every common zero on \(A\cap T^{-1}G\). If \(l=0\), that set is already empty. The full solution set in \(A\) thus maps into \(B\), giving entropy at most \(b\). Balls for the original full tuple contain such products of balls, proving the upper bound. Iteration yields (RC3) and (RC4).

## 2. When delaying a test helps

**Light maps.** For every map with zero-dimensional fibers, all orders satisfy
\[
                       H_k=\Gamma_k(X).
\]
Indeed only chains of zero costs survive before the terminal step. They reach subsets of \(X\), and the empty chain attains the upper bound. This removes even the countable injectivity assumption from the local test of Theorem C in the light case.

**All maps at orders one and two.** Put \(Y=\{y:\dim T^{-1}y\ge1\}\). For any \(j\ge1\) one has \(\Gamma_j(A)\ge h_B(E_j(A))\). Indeed a deletion leaving dimension below \(j\) has to hit every fiber of dimension at least \(j\). The image of the deletion covers the indicated set and has exactly the same entropy. Consequently an expenditure using the entire remaining order can always be replaced by stopping at that source with the whole remaining order as terminal operation. Likewise any initial zero-cost steps starting from \(X\) may be discarded by monotonicity. This gives
\[
  H_1=\Gamma_1(X),\qquad
  H_2=\max\left\{\Gamma_2(X),\sup_{m\ge0}\Gamma_1(T^mY)\right\}.     \tag{RC6}
\]
Indeed, for order two the only other possibility is one unit spent at the first step and any number of free images before testing the last unit.

By Theorem C, for \(0<h=h_{\rm top}(T)<\infty\) and \(D_*<\infty\), **the entropy cost is attained if and only if a set of Bowen entropy strictly below \(h\) can be deleted leaving a zero-dimensional space**. For example, in a positive-entropy shift times the identity of an interval, every such deletion would have to intersect each interval fiber. Its projection would cover the whole shift, so attainment is impossible.

For order two the second term in (RC6) is essential. For instance a two-layer collapsing tower as in [§2.3 of the product calculation](meetings.md), using interval layers, has dimension one and \(D_*=2\). Thus \(\Gamma_2(X)=-\infty\) but \(H_2=0\). Taking its product with a positive-entropy finite shift keeps the phase dimension one and gives \(H_2=h_{\rm top}\) by the same fiber chain and projection. More generally if \(h_B(Y)\le0\), then every positive expenditure in (RC3) leaves a subset of an iterate of \(Y\). At orders \(k\le D_*\) one therefore has \(H_k=\max(0,\Gamma_k(X))\).

## 3. Independent check of Theorem C

I found no substantive gap in the proof of (C2). The following are the checks that bear on the new variable-length argument.

1. **Lower bound and residual sections.** Closure of finite open covers preserves their diameters. Summing the integrated fiber costs over a sequence with summable total cost gives almost-everywhere vanishing along that sequence, enough for the shift in (C4). For reused coordinates the compact patches only separate the time images of a *single reused component*. Images of distinct components may coincide. Tietze extension applies independently, and the residual conditions are countable, including all rational levels.
2. **Template counting.** Equal names in a weak order may be represented by their first index. This removes any ambiguity of names for the forced numerical values zero and one. At fixed second-bit pattern and order, if the first answer varies at a position with positive maximum then all realizations are within the first inequality of (C7) by the oscillation estimate, and each has a positive contributing second bit. The latter supplies the second inequality even when the contributing time is beyond the covered prefix. Any one realization then bounds the total number of variable first answers. Truncation of length-\(L\) intervals to the output range leaves the complement in each block an interval because the only truncations are at its ends. The additive residue and incomplete-block constants therefore depend only on the stage choices.
3. **Repeated visits and exceptional sets.** The ordinary list is the full countable-time contact list of a non-eventually-periodic orbit and is finite by distinctness. A compact member obtained by shrinking an ordinary cover element can contain other trajectories, but the finitely many strict exclusions (C9) still give it the same parameter bound. An orbit entering a cycle after \(l\) steps has later pairs of states determined by the first \(l+p\) when compared inside its fixed compact piece. Finite covers at that fixed horizon can be used for arbitrary larger lengths, with open enlargements at each finite length. This gives Bowen entropy zero and permits charge \(D\), even if \(H_D=0\).
4. **Delayed weights.** The set of periods up to \(2K\) contains any state repeated in the gate or relevant outer tests. Distinct color witnesses using a common coordinate give different rational levels, including comparisons across the two separated clusters. The offset \(p<M\) followed by the inner window of length \(2M\) and an orbit offset \(t<K\) stays below \(3M+K\). Thus the compactness count covers all windows. At a discontinuity of an indicator its weight is zero in every summand defining that color. Freezing the weights changes any bit by at most \(2K/M\), preserving the forced values because all contributing indicators then agree. Repeated inner coordinates enter only by color. An outer coordinate in a blend with gate one needs no parameter. This validates the joint parameter count.
5. **Order of scales.** The coarse template constant includes finitely many choices of list sizes, weak orders and color subsets, independent of later lengths, widths and the number of members. The large \(N\) enters after the finite subcover and gives a freezing error at most \(e^{-sN}\) for every shorter length, hence no larger than its required \(e^{-a n_U}\) at \(s>a\). In §6 read the minimum length as \(n_0=\max(s,1+N_{s-1})\) after the first stage, as specified by the additional monotonicity requirement there. Only \(n_0\ge s\) is used. The perturbation tolerances for later stages sum to at most \(e^{-sN_s}\) on each current coordinate. The strict exponent margin in (C14) is uniform across the finitely many orders and absorbs both entropy slacks. This yields Hausdorff bounds at all fixed positive caps using the same limiting coordinates, without a claim of fixed-scale box estimates.
