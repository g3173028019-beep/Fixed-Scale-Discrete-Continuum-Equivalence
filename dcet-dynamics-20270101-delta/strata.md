# Which entropy strata can local expansion tests recover?

Even all local expansion tests in both time directions can miss the entropy coefficients hidden below the upper envelope of the constant-cap experiment. The ambiguity is sharp. Given any two finite spectra with the same envelope, there are homeomorphisms on **the same compact space**, indistinguishable by every such test, that realize the two spectra. In fact one space works for the whole class of spectra at fixed dimension and entropy. This includes independent bounds on all signed iterates and costs depending continuously on entire trajectories.

We first establish a two-sided metric formula. The proof uses the [finite-array estimates of Theorem C](caps.md), the [deletion theorem](review-caps.md) and the [truncated chain construction for positive jumps](review-pressure.md). The new issue is that a least-cost path may reverse its direction and leave the observation window.

## 1. Two-sided caps and signed paths

Let \(T\) be a homeomorphism of a nonempty compact metrizable space \(X\). For each \(0<|j|\le K\) prescribe a continuous \(v_j:X\to(0,\infty)\). Require the local two-point Lipschitz bound
\[
 \limsup_{y,z\to x,\ y\ne z}
 \frac{\rho(T^jy,T^jz)}{\rho(y,z)}\le e^{v_j(x)}                    \tag{S1}
\]
with zero on isolated points. Write \(W_t(x)\) for the minimum cost of a path on the integers from 0 to \(t\) with these signed jumps. A jump \(j\) starting at \(l\) costs \(v_j(T^l x)\). Set \(W_0=0\),
\[
 m=\min_{0<|j|\le K}\min_X v_j/|j|,\quad
 M=\max(\|v_1\|_\infty,\|v_{-1}\|_\infty),\qquad C=2KM.
\]
Then \(m|t|\le W_t\le M|t|\). The minimum is over finitely many relevant paths, since an optimizer uses at most \(M|t|/m\) jumps. In particular \(W_t\) is continuous. For \(n,r\) of the same sign,
\[
 W_n(x)+W_r(T^nx)-C\le W_{n+r}(x)
                    \le W_n(x)+W_r(T^nx).                         \tag{S2}
\]
Split an optimal path at its first vertex reaching or crossing \(n\) in that direction and insert two unit-step corrections of total cost at most \(2KM\). Concatenation gives the other inequality. Also \(|W_t(Tx)-W_t(x)|\le2M\) by joining the initial and final endpoints with unit steps.

For positive integers \(p,q\) let \(I_{p,q}=\{1-q,\ldots,p-1\}\) and
\[
 R(V,p,q)=\inf_{x\in V}\min(W_p(x),W_{-q}(x)).
\]
Define \(b_W(E)\) by the variable-cover critical exponent with open covering sets \(V\) of arbitrarily small orbit diameter on their windows \(I_{p,q}\), both lengths arbitrarily large, and arbitrarily small total cost \(\sum_V e^{-sR(V,p,q)}\). Use \(-\infty\) for the empty set. This definition is independent of the compatible metric by uniform continuity. It is countably stable by splitting a cost budget. It is unchanged by \(T\) and \(T^{-1}\) since they carry open sets to open sets, preserve small orbit diameters up to a uniform modulus, and change the endpoint costs by at most \(2M\). For finite entropy \(h\) it is at most \(2h/m\) on \(X\) by ordinary covers of length \(2n-1\) translated to the centered window.

For a nonnegative integer \(k\) set
\[
                 G_k(W)=\min_{\dim(X\setminus E)<k} b_W(E),
                 \qquad\dim\varnothing=-\infty.
\]
The static proof in [RC, §§1.1–1.2](review-caps.md) applies verbatim to this countably stable covering quantity. In particular the minimum is attained, and it equals the supremum over open balls of \(k\)-tuples of continuous real functions of the infimum of \(b_W\) of their joint zero sets. For any signed schedule the independent components compose with homeomorphisms of \(X\), isometries on the space of observables, so give exactly the same number.

**Theorem S.** For a finite prefix of penalties, the minimum dimension in (S1) is
\[
                 \mathcal D_T(v)=\sup_{k\ge0}\{k+G_k(W)\}.         \tag{S3}
\]
For an arbitrary list of positive continuous penalties on all nonzero integer iterates, the minimum is the supremum of the finite-prefix answers. The local condition is imposed separately at each iterate. At finite entropy and finite covering dimension, a single background metric suffices for all lists. At \(K=1\), the two endpoint costs are just the forward and backward orbit sums with their respective weights.

### 1.1. Lower bound

Every admissible metric satisfies \(b_W(E)\le\dim_H(E,\rho)\). Fix \(\epsilon>0\) and choose \(\delta>0\) so that for every set of diameter below \(\delta\) containing \(y\), application of \(T^j\) multiplies the diameter by at most \(e^{v_j(y)+\epsilon}\) for all permitted jumps. This follows from compactness, continuity, and (S1). For an open member \(V\) of a fine Hausdorff cover with positive diameter \(r\), write \(L=\log(\delta/r)\), \(\eta=\epsilon M/m\). In each direction take the first positive distance \(p\) or \(q\) at which
\[
                  \inf_V W_{\pm n}+\eta n\ge L .
\]
Both indices tend to infinity as \(r\to0\) and are at most \(L/m+1\). For each nonzero \(t\in I_{p,q}\) choose a point of \(V\) and an optimal path from it with cost plus \(\eta|t|\) strictly below \(L\). Along this path **every prefix** has cost, including the \(\epsilon\)-slack per jump, below \(L\), by positivity and the bound on the number of jumps. Applying the local diameter estimate along the path gives orbit diameter below \(\delta\) at \(t\). This works even if a prefix visits a time outside the window. Moreover \(R(V,p,q)\ge(1-\eta/m)L-\eta\). Zero-diameter open members can have arbitrarily long labels. The Hausdorff cover comparison, with \(\epsilon\) then tending to zero, proves the claim.

Lipschitz approximation and almost-everywhere slicing of static tuples as in [C, §1](caps.md) give (S3)'s lower bound. Infinite dimension is immediate when covering dimension is infinite. Infinite entropy forces infinite dimension already under the one-step local cap, which implies a finite global Lipschitz bound.

### 1.2. The simultaneous upper bound

Write \(D=\dim X<\infty\), the meeting number of a homeomorphism, and assume \(h<\infty\). Extend (R7) of [the positive iterate proof](review-pressure.md) to signed words. For each finite word start with the background distance \(d_0\le1\) at its final vertex and propagate backwards along its jumps. At a jump \(j\) starting at \(l\) replace the current number \(s'\) by
\[
       \min\{\delta_j,e^{-\max(v_j(T^ly),v_j(T^lz))}s'\}.
\]
Take the supremum over words, including the empty word, and then the infimum of sums over chains of such edges. Use \(\delta_j=1\) in a finite prefix and \(\delta_j\to0\) as \(|j|\to\infty\) in an infinite list. The edge cost is continuous. Words with large jumps contribute at most the corresponding truncation, and inside a fixed prefix words with many jumps decay uniformly even if they return to the origin. The chain metric dominates \(d_0\), is compatible, and satisfies (S1) by prepending a jump and using short near-minimizing chains contained in a shrinking neighborhood.

Here are the details needed to implement the covers of [C, §§2–6](caps.md) with these windows. Repeat a uniformly dense countable family of every finite signed prefix infinitely often. At stage \(s\) use that stage's \(W,m,M,C\). The residual tuple conditions of (C5) hold for all integer times with the upper bounds \(G_k(W)\). Indeed cheap finite covers of compact zero sets give the same open conditions on every separated patch, and independent signed compositions give density as above. A nonperiodic orbit now has a finite list of exact contacts over **all integer times** at the two comparison levels, with at most \(D\) items. Periodic points are a countable union of compact fixed sets with \(b_W=0\) whenever nonempty, since finite phases suffice and both endpoint costs grow. On the corresponding charged sets of [C, §4](caps.md), take covers with
\[
   \sum_V e^{-(G_{k_V}(W)+1/s) R(V,p,q)}
                         <e^{-s(C+1)}/\max(1,C_0).                \tag{S4}
\]
Here the template count tolerance is \(m/(4s)\) and \(C_0\) is the prefactor of (C8), fixed before any lengths. Start with both lengths arbitrarily large so \(R\ge C+s\). Shorten either length exceeding \(\lceil R/m\rceil\) to that ceiling. This preserves the lower bound on costs in the exponent, the diameter bound and the chosen minimum length, as \(R\ge m\min(p,q)\). With \(R\) recomputed we have
\[
                   n_V=p+q-1\le 4 R/m.
\]
Consequently the template count overhead on this member is at most \(C_0 e^{R/s}\).

The ordinary noncontact exclusions (C9) are imposed from \(1-q\) through \(p-1+J\). Shrink a finite subcover as there. Apply the finite-array construction to the starting point \(T^{1-q}x\) and length \(n_V\) on each member. It uses one common set of continuous coordinates, since the bits in (C11)–(C12) are defined on all of \(X\), independently of the member. The periodic smoothing, including its inspection horizon \(3M_{\rm delay}+K_{\rm array}\), needs only the largest length \(N_s=\max n_V\) and the forward filter extension \(J\). All earlier and later stage errors are handled as in [the positive iterate construction](review-pressure.md) with increasing lengths and exponent \(s+\max_{i\le s} M_i\). In particular \(r_V=e^{-R}\ge e^{-M N_s}\) dominates the errors. We obtain a cover on each member by at most
\[
                C_0 e^{R/s}(2/r_V)^{k_V}
\]
pieces of \(d_0\)-diameter at most \(C'_D r_V\) at every time in its window.

For a specified true list, choose a subsequence of approximating prefixes with componentwise bounds \((1-\epsilon_s)v_j\le\tilde v_j\le v_j\), \(\epsilon_s\to0\), of the requested length or strictly increasing lengths in the infinite case. The stage's \(G_k\) is bounded by the true finite-prefix value divided by \(1-\epsilon_s\) for \(k\le D\), by comparison on each path. In an infinite list impose \(\sup_{|j|>K_s}\delta_j\le e^{-M N_s}\) at the selected stages, feasible because each index receives finitely many requirements. Such larger jumps give edge costs at most \(r_V\). Words inside the prefix ending within the window are controlled by the \(d_0\) bound. If they end outside, (S2) gives cost in the exponent at least \(R-C\) already for the approximating prefix. Thus the chain metric diameter of each piece is at most \(C''_D e^C r_V\).

If the desired supremum is finite and \(b\) strictly exceeds it, eventually \(b-k>G_k(W)+2/s\) at the selected stages for every \(k\le D\). The total \(b\)-cost is bounded by \((C''_D)^b2^D e^{bC-s(C+1)}\) by (S4), tending to zero. The mesh tends to zero since \(R\ge C+s\). This proves Theorem S, including attainment. If the target is infinite the same chain construction with arbitrary background gives admissible metrics, all of infinite dimension.

## 2. A sharp indistinguishability theorem

Fix \(h>0\) and an integer \(D\ge1\). For a nonincreasing list \(\mathbf t=(h,t_1,\ldots,t_D)\) of nonnegative reals put
\[
 F_{\mathbf t}(a)=\max\{h,\max_{1\le i\le D}(ia+t_i)\}.
\]

**Theorem U.** On one compact metrizable space \(X\) there are homeomorphisms \(T_{\mathbf t}\) for all these lists, with entropy \(h\), covering dimension \(D\) and robust entropy coefficients
\[
          (H_0,H_1,\ldots,H_D)=(h,t_1,\ldots,t_D).
\]
All maps have identical dynamics on their common nonwandering set. The following are equivalent for any two lists.

1. Their functions \(F_{\mathbf t}\) agree on \((0,\infty)\).
2. Their minimum Hausdorff dimensions agree for every positive continuous one-step local penalty.
3. Their minimum Hausdorff dimensions agree in **all** of the following experiments, on the identical input algebra. Use local caps on any finite or infinite prefix of positive iterates, on negative iterates alone, or simultaneously on both in (S1). For each jump the prescribed positive continuous function may be evaluated on the entire two-sided trajectory in \(X^{\mathbb Z}\), with the same function used for both systems.

Thus no improvement on the ordinary upper concave envelope is guaranteed by the complete family of such experiments, including the two-time penalties that recover the map on its positive-entropy support core. This statement is sharp over general systems. It does not state that weights are uninformative on a given pair. The equality of functions in part 1 is necessary by taking constant forward caps alone.

### 2.1. Compact sets of common generic trajectories with arbitrary entropy

Use the two-sided subshift \((Y,S)\) from [§1 of the fixed-horizon construction](box.md). Choose an integer \(b\ge2\) with \(\log b\ge h\) and put \(\alpha=h/\log b\). Use the fixed mask
\[
                 d_i=\lfloor(i+1)\alpha\rfloor-\lfloor i\alpha\rfloor,
                       \qquad i\in\mathbb Z .
\]
Entries at mask zeros must be zero, and entries at ones may be any of \(b\) symbols. The shift closure includes all fillings of this mask. As shown there, word counts give entropy \(h\) for \(Y\).

We construct compact Cantor subsets \(E_t\subset Y\), \(0\le t\le h\), with the following four properties.

* All entries at negative indices vanish.
* The number of initial length-\(n\) words is at most \(\exp(tn+o(n))\). A probability on \(E_t\) gives each such cylinder mass at most \(\exp(-tn+o(n))\). The errors are uniform over words.
* Forward empirical averages of every continuous function converge uniformly on each \(E_t\) to integration against the **same** probability \(\mu\) on \(Y\).
* In windows of radii \(l_j\to\infty\) around \(j\to+\infty\), the sets of possible words are identical for all \(t\).

To verify the construction, every finite mask pattern has a limiting frequency, uniformly over the starting index of a long interval. For rational \(\alpha\) this follows by periodicity. For irrational \(\alpha\) the pattern is selected by a finite union of intervals in the starting phase. For each nonconstant Fourier character of the phase the mean tends uniformly to zero by the geometric sum. Approximation from above and below by continuous functions, and trigonometric approximation, prove the assertion for intervals. Now fill the free positions independently and uniformly. The expected frequency of each fixed symbol word in a length-\(k\) block tends uniformly in location to a common number, by the finite mask frequencies. The variance is \(O(1/k)\) for that word since disjoint occurrences are independent. Thus by Chebyshev and a diagonal choice, in **every** block of length \(k\) there is a set of at least half the possible fillings with all frequencies up to a slowly increasing word length within a tolerance tending to zero of their respective common numbers. Ignore finitely many small lengths. Frequencies can be computed using only occurrences wholly inside the block. The common limits define the same invariant probability \(\mu\), for example by taking any subsequential limit of the empirical measures of concatenated good blocks as below.

Partition the nonnegative positions into consecutive groups indexed by \(k=2,3,\ldots\), group \(k\) consisting of \(k\) blocks each of length \(k\). Every such block has at least \(\lfloor k\alpha\rfloor\) free positions. In each block retain the same number \(M_k\) of good words with \(\log M_k=hk+O(1)\), labeling them by \(1,\ldots,M_k\). One can take \(\max(1,\lfloor b^{\lfloor k\alpha\rfloor}/2\rfloor)\) for large \(k\), and use a single word for ignored lengths. Retained words and labeling may depend on the block, but do not depend on \(t\).

In group \(k\) choose
\[
                  r_k(t)=\max(2,\lfloor kt/h\rfloor)
\]
independent labels and cycle through them in order to fill all \(k\) blocks. The resulting set is compact and homeomorphic to the product of the label spaces since the first \(r_k(t)\) blocks reveal the choices. It is a Cantor space even for \(t=0\). The logarithm of the number of choices in a group is \(r_k(t)\log M_k=tk^2+O(k)\). A partial final group costs \(O(k^2)\) against total previous length of order \(k^3\). This proves both assertions on words and probabilities by choosing the independent labels uniformly. The uniform genericity follows from the block frequencies, negligible boundary crossings for each fixed test word and the same negligible final group. Continuous functions follow by cylinder approximation. Two successive blocks always use distinct independent label variables, even across group boundaries. Hence the set of words on **any two successive blocks** is independent of \(t\). Around each sufficiently large positive site choose a radius tending slowly to infinity so the window meets at most two blocks, proving the last assertion.

### 2.2. One space and a common action on its recurrent part

With the tag space of (B2), form the compact subspace of \(Y\times W\)
\[
 X_{\mathbf t}=(Y\times\{o\})\ \cup    \bigcup_{1\le i\le D,\ j\in\mathbb Z}
    \{(S^j e,(i,j,z)):e\in E_{t_i},\ z\in[0,1]^i\}.
\]
Every tag advances by one, retaining \(e,z\), and the base map is \(S\). This is a homeomorphism by restriction of the ambient product homeomorphism. Each tag is wandering. The space has covering dimension \(D\) by the countable closed sum theorem, since each tag is a Cantor set times a cube. All invariant probabilities live on the base. Alternatively one can read off entropy \(h\) directly from the word estimates, the base, and countable stability of Bowen entropy. Indeed each fixed tag has forward entropy \(t_i\), since its cube coordinates require a single finite cover at each fixed tolerance for all times.

All these spaces are homeomorphic **relative to the base**. Use one reference list, say \((h,0,\ldots,0)\). For each fixed tag \((i,j)\), choose a homeomorphism between the two sets of Cantor labels, preserving the window around \(j\) of §2.1 for large positive \(j\). Such a homeomorphism exists by matching the finitely many nonempty clopen word classes, each a Cantor space. At large negative \(j\) a window of radius \(\lfloor |j|/2\rfloor\) consists entirely of zeros. Keep the cube coordinate and tag. The maps on these clopen pieces, together with the identity on the base, are continuous across the base since their shift coordinates agree on windows about zero with radii tending to infinity. The same holds for their inverses. Transfer each map to the reference space by this homeomorphism. The homeomorphisms of label spaces used at different tags need not commute with the shift. The resulting dynamics agree on the base. The nonwandering set is the nonwandering set of the base map. Indeed the base projection intertwines in every realization and pulls a wandering neighborhood back to a wandering neighborhood.

For any \(k\ge1\), a deletion leaving dimension below \(k\) must meet every cube of every tag of dimension \(i\ge k\). Projecting the tag-zero part gives entropy at least \(t_i\) by the cylinder probability bound. Conversely delete the full union of the tags with \(i\ge k\). The remaining space has covering dimension below \(k\) by the countable closed sum theorem. The light-map formula of [RC](review-caps.md) proves \(H_k=t_k\) for \(1\le k\le D\). For \(k>D\) the coefficient is \(-\infty\).

### 2.3. Costs of the transient strata

Fix any test, including penalties depending continuously on the whole trajectory. In each realization pull the resulting functions back to \(X_{\mathbf t}\). Their restrictions to the base agree for all lists. Work first with a finite signed prefix and write \(b_0=b_W(Y)\) for the common base answer. Paths starting on the base never leave it.

There is a number \(\lambda\in[m,M]\), independent of the list, such that
\[
                         W_n(x)/n\longrightarrow\lambda            \tag{S5}
\]
uniformly on each fixed tag and on each base set \(E_t\). To see this, every continuous test has forward empirical means on a tag converging uniformly to its integral over \(\mu\) on the base. In fact the tags approach the base uniformly, and shifting a starting label by fixed \(j\) does not affect its limiting means. For fixed \(l\), decompose a path length \(n\) into blocks of length \(l\) with each possible starting offset \(0,\ldots,l-1\), leaving the short initial and final portions. By (S2), averaging these decompositions gives
\[
 \left|\frac{W_n(x)}n-\frac1{ln}\sum_{j=0}^{n-l} W_l(T^jx)\right|
               \le C/l+O((M l+C)/n).
\]
For every fixed \(l\) the second expression tends uniformly to \(l^{-1}\int W_l\,d\mu\), the same number in all realizations. Letting \(l\to\infty\) proves (S5). This argument handles paths with reversals and uses genericity only for ordinary continuous tests.

At any fixed tag of dimension \(i\), the entire tag has \(b_W\)-value \(t_i/\lambda\). Moreover every subset meeting the cube above each of its labels has that same value. For the upper bound fix an orbit-diameter tolerance, take the positive endpoint \(p=n\), and take \(q\ge Mn/m\). At a fixed tag the negative tail of all labels is frozen. At the chosen resolution it suffices to specify the first \(n+O(1)\) symbols of the label and use a fixed finite cover of the cube. This follows by uniform continuity in the ambient product, where all tag metrics shrink uniformly toward either end. The count is at most \(\exp(nt_i+o(n))\) and the endpoint cost at least \(n(\lambda-o(1))\) on these pieces by (S5). They can be taken compact, then enlarged to open sets with arbitrarily small losses in cost and diameter by continuity at the two finite lengths.

For the lower bound choose a sufficiently small fixed orbit diameter to distinguish the symbol at zero via projection onto the base shift. Every member meeting the tested tag has \(R(V,p,q)\le(\lambda+o(1))p\) by evaluating at a point of that tag. Its projection to the labels specifies the word at positions \([j,j+p)\) for the fixed tag index \(j\). The cylinder probability bound gives outer probability at most \(\exp(-pt_i+o(p))\), since omitting a bounded number of initial symbols costs only a constant factor. These projections cover all labels. For any \(s<t_i/\lambda\) the total cost at exponent \(s\) therefore cannot go to zero. If \(t_i=0\), nonemptiness suffices. Applying this same lower bound on the base to \(E_h\) gives \(b_0\ge h/\lambda\).

The deletion argument of §2.2 now gives \(G_k(W)=t_k/\lambda\) for \(1\le k\le D\), and \(G_0(W)=b_0\). Thus
\[
         \boxed{\quad \mathcal D_{T_{\mathbf t}}(v)
                 =\max\{b_0,F_{\mathbf t}(\lambda)/\lambda\}.\quad} \tag{S6}
\]
In particular all dependence on the transient dynamics passes through the ordinary envelope, although the input functions can distinguish arbitrary points in the wandering tags.

For a finite positive-only prefix, the [iterate formula (R5)](review-pressure.md) applies. The bounded-defect estimate (S2) follows by splitting the one jump crossing \(n\) and completing each side by unit steps. The same argument uses only the positive endpoint, giving (S6) again. For a finite negative-only prefix the tags have zero backward capacity entropy because of the frozen past. More explicitly only finitely many nonnegative coordinates of a label, independent of the length, affect backward names at a fixed tolerance on a fixed tag. Thus the answer is \(\max(b_0,D)\) with the backward base value. For both one-sided applications the identification of the coefficient with static deletion follows immediately by independent composition with the iterates, since these are homeomorphisms. Infinite prefixes follow by the supremum formulas. This completes Theorem U.

For example, given \(D\ge2\) and \(t_D=0\), every nonincreasing choice with \(0\le t_i\le h(1-i/D)\) has the same response as \((h,0,\ldots,0)\). Distinct choices are nonconjugate because their \(H_i\) differ. Yet the entire family has identical invariant probabilities, measure entropies, and nonwandering dynamics on the common space.

## 3. Arbitrary independent companions and the large-power limit

One can also try to reveal a hidden coefficient by adjoining a second system before taking the constant-cap optimum. For the family above this never helps, even if the companion has its own dimension-losing fibers.

**Theorem V.** Let \(R:Z\to Z\) be any continuous map of a nonempty compact metric space. Then
\[
 \begin{split}
 H_k(T_{\mathbf t}\times R)
      &=\max_{0\le i\le\min(D,k)}\{t_i+H_{k-i}(R)\},\\
 Q_{T_{\mathbf t}\times R}(a)
      &=F_{\mathbf t}(a)+Q_R(a),\qquad t_0=h .
 \end{split}                                                       \tag{S7}
\]
Use \(t_i+(-\infty)=-\infty\). The product metric is not prescribed.

**Static calculation.** Partition \(X_{\mathbf t}\) into the base and the countably many compact tags. Each piece \(L\) is \(P\times[0,1]^i\) with \(P\) zero-dimensional. Use \(i=0\) on the base. At each fixed resolution its length-\(n\) orbit covering count is at most \(\exp(t_i n+o(n))\), by the word counts and the fixed finite cube cover. There is a probability on \(P\) for which the label projection of every sufficiently small orbit-diameter set of length \(n\) has outer mass at most \(\exp(-t_i n+o(n))\), uniformly in the set. Use the label law above, taking its version on \(E_h\subset Y\) for the base.

For any sigma-compact \(A\subset Z\), with the ambient dynamics understood on each side, we claim
\[
       \Gamma_k(L\times A)=t_i+\Gamma_{(k-i)_+}(A).               \tag{S8}
\]
For the upper bound take a deletion \(B\subset A\) at order \((k-i)_+\), deleting \(L\times B\). The remaining covering dimension is below \(k\) by the metric product inequality, or the remainder is empty. Combining each member of a variable cover of \(B\) with the fixed-length covers of \(L\) for that member's length gives the entropy upper bound with arbitrarily small exponent slack. Relative open covers can be enlarged at each finite length. Empty deletions require no estimate.

For the reverse let \(B'\subset L\times A\) be any deletion leaving dimension below \(k\). Above each label \(e\in P\) project its deleted part to a set \(B'_e\subset A\). The remainder contains
\[
               \{e\}\times[0,1]^i\times(A\setminus B'_e).
\]
By the [product theorem with an interval, Theorem 6](https://arxiv.org/pdf/math/0703766#page=5) applied successively to these metric spaces, \(\dim(A\setminus B'_e)<(k-i)_+\), including the forced empty remainder when \(i\ge k\). Thus every \(B'_e\) has entropy at least \(g=\Gamma_{(k-i)_+}(A)\). If \(g=-\infty\) there is nothing to prove. For \(g=0\) all projected sets are nonempty and the label probability gives the lower bound \(t_i\).

For \(0<s<g\), on a subset of labels of positive **outer** probability there are a common orbit diameter bound, minimum length and \(c>0\) for which every variable cover of \(B'_e\) costs at least \(c\) at exponent \(s\). This follows by countable subadditivity after ranging over rational tolerances, lengths and positive rational lower bounds. Shrink the diameter bound for the label estimate if necessary. Given an ambient open cover by members \(U_l\) of lengths \(n_l\), let \(P_l\) be the label projection of \(U_l\cap(L\times A)\), open in \(P\). For each of the indicated labels the sum \(\sum_l e^{-s n_l}1_{P_l}(e)\) is at least \(c\), since the corresponding projections to the \(Z\) coordinate cover \(B'_e\). Its integral therefore has a fixed positive lower bound, even without measurability of the indicated label subset. By the uniform cylinder estimate the integral is at most \(\sum_l e^{-(s+t_i-\epsilon)n_l}\) for sufficiently large minimum length. Let \(\epsilon\downarrow0\) and \(s\uparrow g\). This proves (S8).

Taking the supremum over pieces by countable stability gives the static formula on \(X_{\mathbf t}\times A\). Terms with \(i>k\) are dominated by \(i=k\) when present. For the dynamic step,
\[
 E_r^{T_{\mathbf t}\times R}(X_{\mathbf t}\times A)
                =X_{\mathbf t}\times E_r^R(A)
\]
by invertibility of the first map. Substitute (S8) into (RC3). A chain spending total \(l\le k\) permits terminal indices \(i\le\min(D,k-l)\), so exchanging the two suprema gives exactly (S7). The second line follows by taking the cap envelope.

**Product powers.** For \(N\) copies, \(H_k\) is the maximum of \(\sum_{b=1}^N t_{i_b}\) subject to \(\sum i_b=k\), \(0\le i_b\le D\). Let \(\widehat t\) be the least concave majorant of the finite list, linearly interpolated on its exposed faces. Then
\[
  0\le \widehat t(k/N)-\frac{H_k(T_{\mathbf t}^{\times N})}{N}
                     \le \frac{h}{N}\qquad (0\le k\le ND).        \tag{S9}
\]
Concavity proves the upper bound for the normalized coefficient. For the reverse use the two endpoints of the face containing \(k/N\). Round the number of copies of the larger index down, and if necessary replace one remaining lower endpoint by the intermediate integer restoring total \(k\). At most one interpolated contribution of size at most \(h\) is lost. Thus the normalized high-power spectrum retains precisely the envelope in this family, though the one-copy coefficients distinguish all lists.
