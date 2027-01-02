# Reading entropy on a patch and drawing it without a clock

## 1. Audit of chapter 52

The classification TrA and the recovery theorem TrB in [chapter 52](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/review-trace.md) hold as stated, for the [single-center protocol](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/trace.md). Three points matter in extending them. The second harmonic is strictly positive since the first state coordinate is strictly positive. In the necessity proof through order \(k+1\), the vertical Taylor error is quadratic because the derivative vanishes **on the whole graph**, including the points where we replace its value by its polynomial jet. In the lag cancellation proof the common right factor is onto \(Y\), even if the competing map has additional states. Thus neither invertibility of the data dynamics nor equality of the two entire ambient state sets was used. The joint density assumption in TrB concerns recovery of the map. It can be dropped entirely for a quantitative entropy invariant.

## 2. A local entropy formula without joint recurrence

Let \(y_n=S^n y_0\) be the recorded embedded states and \(Y=\overline{\{y_n:n\ge0\}}\). Use the original trace, at any irrational auxiliary angle \(\alpha\) in turns, with discount \(e^{-a}\). The orbit may even have isolated transient states. Let \(h=h_{\rm top}(S|_Y)\), with infinity allowed.

**Theorem T1.** Every nonempty open arc, considered up to ambient \(C^k\) diffeomorphism, determines \(h/a\). For \(C^{k+1}\) equivalence it determines \(h\) too. The latter holds already at \(C^k\) outside the countable exceptional angle set of TrA. There exist \(C^{k,1}\)-equivalent arcs of positive finite entropy with unequal entropies.

**Intrinsic formula.** Pass to a small open subarc. Recover an affine angular coordinate using the harmonic phase ratio and arclength as in TrB. Write \(E\) for the distinguished points in this coordinate, \(v(s)\) for their recovered state vectors and \(A(s)>0\) for the intrinsic first-harmonic amplitudes. Pick a nonempty open interval \(J\) and \(\eta>0\) so that \(\overline J+[-\eta,\eta]\) lies inside the chart. For each \(0<|d|<\eta\) occurring as an offset between some \(s\in E\cap J\) and \(s+d\in E\), put
\[
 R(d)=\sup_{s\in E\cap J,\ s+d\in E} A(s+d)/A(s).
\]
For \(L>0\), give each such anchor \(s\) a word indexed by those offsets satisfying \(e^{-L}\le R(d)\le1\). Its entry at \(d\) is \(v(s+d)\) if available and a separate blank otherwise. Let \(P(L,\epsilon)\) count a maximal-cardinality \(\epsilon\)-separated set of words for the supremum distance with the blank isolated at a fixed distance larger than the state diameter. Then
\[
 \boxed{\displaystyle
 \lim_{\epsilon\downarrow0}\limsup_{L\to\infty}
 L^{-1}\log P(L,\epsilon)=h/a.}
\]
No selection of rotation number, return labels, orientation, discount or phase origin is required.

**Proof.** Rescale the chart to the original turns, rescaling \(J,\eta\) along with it. Each offset is \(l\alpha-j\) for unique integers \(l,j\), and all such nonzero offsets in range occur by arbitrarily late returns to \(J\). On the larger compact interval \(A(s_n)=B(s_n)e^{-an}\) with \(B\) bounded above and away from zero, hence
\[
             |\log R(d)+al|\le C.
\]
All tested lags lie in \([-C/a,(L+C)/a]\). All lags with \(C/a<l<(L-C)/a\) and \(\|l\alpha\|_{\mathbb T}<\eta\) are tested. There are finitely many offsets at each depth. Negative lags concern only a bounded initial history. For the upper estimate shift all anchor indices back by a fixed integer \(b>C/a\), discarding at most \(b\) early anchors. A separated set then gives a separated set for the ordinary Bowen metric of length \(L/a+O(1)\), proving the upper bound.

Write \(Z=\overline{\{y_n:s_n\in J\}}\), using only visits to \(J\). Its upper exponential Bowen separation rate as resolution tends to zero equals \(h\). Indeed the gaps between visits are bounded by compactness and minimality of the rotation. A finite union of \(S^jZ\) and finitely many initial points covers \(Y\). Each image has separation numbers bounded by those for \(Z\) after adding \(j\) steps to the Bowen length. Finite unions take the maximum rate. The actual anchor states are dense in \(Z\), which preserves these rates by approximating each finite separated set at half resolution.

The positive lags with \(\|l\alpha\|_{\mathbb T}<\eta\) have bounded gaps as well. Starting at a fixed first tested positive lag, every time up to \(\lfloor L/a\rfloor\) lies within a bounded forward delay of some tested lag, with the bound independent of \(L\). Uniform continuity of the finitely many intervening powers of \(S\) makes closeness of the words at a sufficiently fine resolution imply Bowen closeness at any prescribed resolution throughout this range. A finite cover for the missing fixed initial segment costs a constant independent of \(L\). Thus the word separation rate bounds the full rate on \(Z\) from below in units of \(L/a\). This proves the formula. The ambiguity in \(a\) at the two differentiability levels is exactly as specified by TrA.

**Sharpness with entropy.** Use the TrA example \(c=e^{2\pi},\ \alpha=1-1/c,\ \alpha'=\{c\},\ I=(0,1/c),\ I'=(0,1)\). The matching is \(n_m=\lfloor cm\rfloor\leftrightarrow m\) for \(m\ge1\), with \(a'=ca\). Let \(r_m=n_{m+1}-n_m\) for \(m\ge0\). Choose any one-sided sequence \(z\) containing every finite word on \(p\ge2\) symbols. Let \(B\) be the one-sided shift orbit closure of \((r,z)\) and \(U\) its shift. Its entropy is \(\log p\), since projection onto the second factor is full and the first has at most \(O(N)\) length-\(N\) words by the floor formula, partitioning the fractional starting offset at its \(N+1\) breakpoints.

The target is \(U\) on \(B\). The source is the finite-height tower over \(U\) with roof the current gap symbol. It advances one level per step and returns from the top to level zero over the next base point. Start at level zero over \((r,z)\). The level-zero return times are exactly the \(n_m\), and both recorded orbits are dense by construction and continuity of the integer roof. Embed the common base identically and the other levels disjointly in a positive cube, possible by finite-alphabet digit coding. TrA gives \(C^{k,1}\) equivalence of the patches. By T1 the source has entropy \((\log p)/c\). Thus the loss of absolute entropy is genuine even for dense positive-entropy orbits.

## 3. A clock-free graph with an exact inverse and an entropy dimension

Let \(p\ge2\) be the declared alphabet size and fix \(b>p\). For any nonempty closed one-sided subshift \(X\subset\{0,\ldots,p-1\}^{\mathbb N}\), counting places from one, write \(h=h_{\rm top}(\sigma|_X)\). Forward invariance suffices. The alphabet is ordered. No invariant measure, auxiliary orbit or recurrence is required.

**Theorem T2.** There is one assignment \(X\mapsto G_X\) of continuous real graphs on a compact interval, specified below, with the following properties.

* The germ at one endpoint, with both axes, the origin and the parameter forgotten up to a local ambient \(C^1\) diffeomorphism, determines the exact labelled subshift. The whole unmarked arc does so as well.
* On every such endpoint neighborhood
\[
 \dim_H G_X=1+\frac{h}{\log b},\qquad
 \underline{\dim}_B G_X=\overline{\dim}_B G_X=
 \begin{cases}
 1& X\text{ finite},\\
 2& X\text{ infinite}.
 \end{cases}
\]
The dimension statements persist in every ambient representative of the germ after restriction to a sufficiently small compact neighborhood.
* The graph can be specified from the finite words of a single dense orbit, whenever one exists. More generally it uses just the prefix tree of the subshift.

The contrast between the two dimensions is essential. The protocol supplies arbitrarily fine horizontal repetitions and the continuity requirement fills vertical gaps. Even a zero-entropy infinite language forces maximal box dimension in this design. The **Hausdorff excess**, on the other hand, is exactly the entropy in units of \(\log b\).

### The chart

In \([0,1]\) place a Cantor set \(C\) with \(p\) children per interval. Each level-\(N\) interval has length
\[
             L_N=p^{-N}/(N+1),
\]
and the children start and end flush with the parent, separated by equal gaps. The gap introduced at level \(N\) has width
\[
             g_N=\frac{p^{1-N}}{(p-1)N(N+1)} .
\]
Let \(u(z)\) be the point with address \(z\) and let \(D(z)_j=z_{j^2}\). This sparse extraction is independent of \(X\). For a sequence \(s\), set \(P_X(s)=s\) on \(X\). Otherwise keep its longest legal prefix and complete that prefix by the lexicographically least legal continuation. This retraction preserves agreement through any given prefix length. Define
\[
 V(s)=\sum_{j\ge1}s_j b^{-j},\qquad
 F_X(u(z))=V(P_X(D(z))).
\]
The map \(V\) is injective, since the tail after a first difference at \(j\) has variation at most \((p-1)b^{-j}/(b-1)\). It takes values in \([0,1]\). Extend \(F_X\) linearly on the complementary intervals of \(C\). This gives a continuous function by uniform continuity on \(C\). Its restriction to \(C\) has image exactly \(V(X)\). In a known chart, this already gives an exact inverse.

One can obtain the same function as a uniform limit of finite word computations. At depth \(m\), decide legality and use least extensions only through \(m\), then truncate \(V\). The error is at most \(b^{-m}\), including in the gaps. The required words are precisely the finite prefixes of points of \(X\), equivalently the finite blocks seen along any single dense orbit. No numerical stopping test for completeness of a language is implicit here.

### Hausdorff dimension

First \(K=V(X)\) has Hausdorff and box dimensions \(h/\log b\). For clarity, let \(W_m\) be the number of legal length-\(m\) words. The ordinary symbolic metric gives \(h=\lim m^{-1}\log W_m\) by the cylinder covers, and \(V\) is bi-Lipschitz for the metric \(b^{-j}\) at first difference \(j\). Cylinder counts give the upper bound. For the lower bound, a Hausdorff dimension smaller than \(t<h/\log b\) would give a finite cylinder cover with lengths \(m_i\ge1\) and \(\sum b^{-tm_i}<1\), by replacing sufficiently small covering sets by comparable cylinders and compactness. Greedily cover successive tails of every sequence until the accumulated length first reaches \(N\). The resulting words have lengths at most \(N+\max m_i\) and the sum of their weights is at most one by the tree rule. They cover all length-\(N\) prefixes, forcing \(W_N\le b^{t(N+\max m_i)}\), impossible.

The part of the graph over \(C\) lies in \([0,1]\times K\). Its Hausdorff dimension is at most \(1+h/\log b\) by product covers. The rest is a countable union of segments. To see the matching lower bound, fix \(s\in X\) and take all addresses with \(D(z)=s\). This whole fiber lies horizontally at height \(V(s)\). Give its free letters independent uniform weights. A level-\(N\) cylinder has mass at most
\[
                     p^{-N+\lfloor\sqrt N\rfloor}.
\]
For \(g_{N+1}\le r<g_N\), an interval of length \(r\) meets at most one such level-\(N\) cylinder, so its mass is at most \(C_t r^t\) for every \(0<t<1\), uniformly in \(s\). For any ball cover of the graph by radii \(r_i\), it follows that for each height \(v\in K\) the sum of \(r_i^t\) over balls whose vertical projections contain \(v\) is bounded below by a positive constant. If \(0<d<h/\log b\), integrate against a Frostman probability on \(K\) with interval masses \(O(r^d)\). Then \(\sum_i r_i^{t+d}\) is bounded below. Such a probability also follows directly from the tree argument. Put capacities \(b^{-dm}\) at depth \(m\). On the legal tree truncated at any depth, the least total capacity of a cut meeting every root-to-leaf path is one, since each cut is a cylinder cover and the preceding entropy argument excludes cost below one. Recursively taking the minimum of a node capacity and the sum of its child values shows that a unit mass can be split down the tree respecting the capacities. A diagonal subsequence gives consistent infinite cylinder masses, and first-difference separation gives the interval bound after applying \(V\). Let \(t\uparrow1\), \(d\uparrow h/\log b\). The zero-entropy case already follows from horizontal projection.

### Box dimension and the cost of continuity

If \(X\) is finite, some finite length distinguishes every pair of elements, making \(P_X\) constant on cylinders of that length. The whole graph is piecewise linear with finitely many pieces. If \(X\) is infinite, for each \(m\ge1\) there exists a legal length-\(m\) word with two legal next symbols. Otherwise each length-\(m\) block would determine the next symbol uniquely, giving at most \(p^m\) infinite sequences by forward invariance.

Take \(m=\lfloor\sqrt N\rfloor\) and fix this branching word at the square places through \(N\). There are \(p^{N-m}\) free choices of the other initial letters. In **each** of the corresponding level-\(N\) horizontal intervals there are two points of the graph whose heights differ by at least
\[
             \left(1-\frac{p-1}{b-1}\right)b^{-m-1}.
\]
Indeed complete the sparse letters using the two legal continuations. Continuity gives the entire intervening vertical range within each interval. A grid square of side \(L_N\) can intersect at most three of these equal-length disjoint intervals in projection. Hence the covering count is at least a constant times \(p^{N-m}b^{-m}/L_N\). Since \(-\log L_N=N\log p+O(\log N)\) and consecutive logarithmic scales have ratio tending to one, the lower box dimension is two.

### Forgetting the axes

Use one piece on \([1,8]\). Join \((1,0)\) to \((2,1)\), then to the left end of the graph
\[
           (3+u,\ 1/4+F_X(u)/4),\qquad 0\le u\le1.
\]
Join its right end to \((5,0)\), then to \((8,0)\), using straight segments for the joins. Take the union of the piece scaled about zero by \(8^{-n}\) for \(n\ge0\), with the origin. This is the graph \(G_X\). The dimension statements are unchanged on any endpoint neighborhood. For the Hausdorff claim use countable stability. For the box claim the infinite case already contains a whole chart, and in the finite case geometric summation gives finite length.

At the origin the arc has no unique tangent line, whereas at the other endpoint it is straight. Thus any ambient equivalence of the whole arcs matches the origins. Let \(A\) be the derivative of a germ equivalence there. Dilating by \(8^n\) gives in the limit the repeated graph \(H_X\) consisting of the same pieces at **all** integer powers of eight and zero. Then \(A H_X=H_{X'}\). Indeed for each fixed point of \(H_X\), scale it down by \(8^{-n}\), apply the equivalence and scale back. Differentiability and closedness give inclusion, and the inverse gives equality.

The cone generated by \(H_X\) has lower boundary the positive horizontal ray and upper boundary the ray through \((2,1)\). Only the former contains nontrivial intervals of \(H_X\), and the latter meets it away from zero exactly at \(8^j(2,1)\), \(j\in\mathbb Z\). Thus \(A\) preserves both rays. The maximal positive horizontal intervals on the lower ray are the scales of \([5,8]\). After composing with a scalar power of eight we have \(A(1,0)=(1,0)\). The connected excursion off that ray between \((1,0)\) and \((5,0)\) must map to its counterpart. Its only upper-ray contact is \((2,1)\), which must therefore be fixed. Consequently the adjusted derivative is the identity. This forces equality of the charts and hence \(X=X'\) by evaluating on the fixed Cantor set. Conversely equal subshifts have identical graphs.

The endpoint normalization is a designed geometric frame. In particular T2 is a faithful representation of **labelled** dynamics, with no implication that arbitrary conjugate presentations have equivalent curves. The rule does not feed entropy into the construction. Its sparse sampling and geometric repetition are explicit choices that make the fractal geometry and inverse accessible. A finite subshift supplies no such entropy, and an infinite zero-entropy one supplies only the box phenomenon.
