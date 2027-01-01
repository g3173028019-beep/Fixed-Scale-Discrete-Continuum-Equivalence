# Local jump data and the stationary law

The positions of jumps can carry much more information than their count. This note proves three local inverse theorems for ordered binary histories.

* A common scale at each generation, even if only a fixed pattern of jumps is visible, forces equality of the observed laws from one open interval. No near-fairness or smoothness of the stationary law is needed.
* A discounted sum of **actual conditional forecasts** has this property for every isolated heat experiment of the weak family at suitable discounts. The corresponding sum of **one-step prediction errors** works for every strictly positive exponentially continuous stationary binary law. This second observable accommodates cases where the conditional forecast itself is constant or continuous.
* For the **original, undiscounted** forecast, a uniform visibility condition and sufficiently near-dyadic rank subdivisions suffice even when the scale varies with the entire word. This extends the global rank inverse R11 of [the previous note](regularity.md) to a local inverse with both axes distorted. There is no need to identify the underlying eigenletter first.

Throughout, no cutpoint, depth, symbol prefix or onset of a cylinder is given in the jump data. The extra choice in the discounted results is the response being measured. No discount is introduced in the last theorem.

## 1. Ordered data and equivalence

Use a nonatomic, ergodic, full-support stationary probability \(\nu\) on \(\Sigma=\{-,+\}^{\mathbb N}\), with the newest symbol first. For the rank \(X(z)=\nu\{z'<z\}\) the cylinder \([w]\) has interval \(I_w\) of length \(L_w=\nu[w]\). Let \(c_w=X(w-+^\infty)=X(w+-^\infty)\), the boundary between its two children. A continuous symbolic observable \(V\) in the rank coordinate is taken right continuous, with the natural outer endpoints. Its only possible jumps have signed sizes
\[
             J_w=V(w+-^\infty)-V(w-+^\infty).
\]

Call two local jump records equivalent when an increasing bi-Lipschitz homeomorphism \(h\) between nonempty open rank intervals sends the nonzero jump locations of one bijectively onto those of the other, and their absolute sizes at corresponding locations differ by factors bounded above and away from zero. Equivalently the sizes can be compared up to one constant multiplier and a finite distortion \(K\ge1\). Allowing a decreasing homeomorphism instead introduces simultaneous interchange of the symbols in the recovered law. Orientations below are increasing. Adding an arbitrary continuous function, or applying a jointly continuous vertical change uniformly bi-Lipschitz in the value, respects this equivalence.

We repeatedly use the following observation. If, inside the observed intervals, entire cylinders \(I_u,I'_v\) align with all their descendant labels,
\[
                     h(I_{uw})=I'_{vw}\qquad\text{for every }w, \tag{L1}
\]
then the laws are equal. Indeed the conditional tail measures on these two cylinders are comparable on every cylinder by the horizontal bi-Lipschitz bound, hence comparable as measures. Under each conditional law the frequencies of all finite blocks in a typical tail equal those of the respective stationary law, by ergodicity. The two full-measure sets must intersect.

There is a simple sufficient condition for (L1) at arbitrary bias. If in **each** of the compared records the jump at every vertex is nonzero and strictly larger than every proper descendant jump in absolute value, and the correspondence preserves this ordering on both trees, then any cylinder strictly inside the observed interval can be recognized by its two bounding jumps being larger than every interior jump. Conversely, if this inequality holds, take the largest interior jump \(c_w\). Each endpoint must be outside the interior of \(I_w\), since all jumps there except \(c_w\) are smaller. Any extension past either endpoint of \(I_w\) would contain a larger ancestral jump. Thus the interval is exactly \(I_w\), and the largest jump recursively identifies both children. Here one may choose a cylinder with both endpoints strictly inside the observed piece. For example, a uniform descendant-to-parent ratio below \(1/K^2\) suffices to preserve the required comparisons under the bounded distortion. The next theorem dispenses with all ordering of jump magnitudes.

## 2. Uniform exponential scales with missing jumps

**Theorem L1.** In each model suppose there is a number \(\lambda\in(0,1)\), a finite word \(v\) possibly empty, and constants \(c,C>0\), such that
\[
          |J_w|\le C\lambda^{|w|},\qquad
          |J_{wv}|\ge c\lambda^{|w|}\quad\text{for every }w.    \tag{L2}
\]
The second model can have different constants, word and scale. Equivalence of local jump records forces equal scales and equal stationary laws. In fact (L1) holds on a subinterval. There is no smallness assumption on the distortion, and many jump sites may be missing.

**Proof.** The number of jumps above size \(\delta\) on any open interval is comparable to \(\delta^{-\log 2/|\log\lambda|}\). The upper bound sums all possible depths. For the lower bound, use all words at a suitable depth beginning with one fixed cylinder inside that interval, then append \(v\). This identifies \(\lambda\).

Pass for the proof to the auxiliary fair binary coordinate \(Y(z)=\sum_{i\ge0}2^{-i-1}{\bf1}_{z_i=+}\). The same adjacent pairs collapse as in the stationary rank, so the order maps between \(Y\) and the ranks are homeomorphisms. They need not be absolutely continuous. Write \(H\) for the local increasing homeomorphism induced by \(h\) in the fair coordinates. Child boundaries of depth \(n\) now have reduced denominator \(2^{n+1}\).

First, \(H\) and its inverse are Lipschitz locally. A closed fair dyadic interval of depth \(n\) inside the domain contains only jumps of size at most \(C\lambda^n\) in its interior. If its image has length \(d\), the image interior contains a full fair dyadic interval of length at least \(d/8\). The second marker in that interval gives a jump of size at least \(c' (d/8)^{|\log\lambda|/\log 2}\). Therefore \(d\le C'2^{-n}\). Covering an arbitrary compact subinterval by fine dyadic intervals and taking a limit proves the Lipschitz bound. Reverse the roles for the other bound.

Now put \(\theta=Y(v+-^\infty)\in(0,1)\), a dyadic rational. For every integer \(i\) with the indicated point inside the domain, the marker at
\[
                           y_{n,i}=2^{-n}(i+\theta)
\]
has image in \(2^{-n-B}\mathbb Z\) for one fixed integer \(B\). Indeed the image jump is at least a constant times \(\lambda^n\), and the upper bound in (L2) limits its possible depth to \(n+B-1\). Consequently the slopes between consecutive \(y_{n,i}\) are in a fixed finite set of positive dyadic rationals by the Lipschitz bounds. At a differentiability point the slopes of the consecutive pair bracketing that point converge to \(H'\). Thus \(H'\) almost everywhere has values in this finite set.

Choose a compact interior interval and let \(a\) be the essential maximum derivative there. At an interior point of differentiability with derivative \(a\), sufficiently fine bracketing slopes equal \(a\) exactly. By absolute continuity and the maximal derivative bound, \(H\) is affine of slope \(a\) on one such nondegenerate interval. Applying the reverse marker argument there shows \(1/a\) is also dyadic, so \(a\) is an integral power of two. The intercept is dyadic because a marker and its image are both dyadic. Some sufficiently fine dyadic cylinder inside this affine piece is therefore mapped onto a single dyadic cylinder with every descendant matched. Returning to rank coordinates gives (L1), proving the theorem.

The affine interval is obtained in the two auxiliary fair coordinates. It need not be affine in either of the measured rank axes.

## 3. An eigenfunction of the deletion dynamics for arbitrary positive laws

Let the continuous conditional chance of the newest plus given the older past be \(q(z)\), with
\[
               \eta\le q\le1-\eta,\qquad
               \operatorname{var}_n(q)\le C\rho^n,\quad \rho<1 .
\]
Here \(\operatorname{var}_n\) means oscillation on histories sharing at least \(n\) initial symbols. No closeness to \(1/2\) is assumed. These hypotheses include strictly positive analytic probabilities with exponentially contracting memory. The law is the full-shift Gibbs law of
\[
 \psi(sz)=\log p_s(z),\qquad p_+=q,\quad p_-=1-q .
\]
Indeed its remote conditional cylinder probabilities are products of the corresponding \(p_s\). The sum of the variations of their logarithms is finite, giving the uniform Gibbs comparison. Write \(h_\nu=-\int\psi\,d\nu>0\).

The transfer operator of deletion is
\[
              {\cal L}V(z)=\sum_{s=\pm}p_s(z)V(sz).
\]
For \(0<\lambda<1\) there is a distinguished bounded eigenfunction \(R_\lambda\), specified by
\[
       {\cal L}R_\lambda=\lambda R_\lambda,\qquad
       R_\lambda(+z)-R_\lambda(-z)=1-\lambda .                 \tag{L3}
\]
The second condition chooses a constant contrast between the two symbol branches. Solving these two equations gives
\[
 \begin{split}
 U(sz)&={\bf1}_{s=+}-q(z),\\
 R_\lambda(z)&=(1-\lambda)\sum_{j\ge0}\lambda^j U(\sigma^j z).
 \end{split}                                                    \tag{L4}
\]
Thus \(U\) is the one-step prediction error. Iteration proves existence and uniqueness among bounded functions. The observable is defined by the probability law, branch convention and choice of eigenvalue. The constant contrast is a chosen normalization and additional constraint within the eigenspace. It should not be inferred from entropy alone.

**Theorem L2.** For every law above and for \(\lambda\) sufficiently close to one, the following hold.

1. Every rank cylinder has a full interval of \(R_\lambda\) values on its coded compact graph. Its vertical diameter is comparable to \(\lambda^{|w|}\), and all jumps are negative with absolute magnitudes comparable to \(\lambda^{|w|}\).
2. Any open interval of its distorted jump data as in §1 determines \(\lambda\) and the entire stationary law, hence the canonical response and deletion operator. This inverse continues to hold on \((\rho,1)\) outside a discrete set of possible cancellations, among responses satisfying the marker conclusion of (L2).
3. The ordinary rank graph \(\Gamma_\lambda\) has exact box dimension
   \[
            \dim_B\Gamma_\lambda=1+u,\qquad
                     P(u\psi)=-\log\lambda,\qquad 0<u<1 .       \tag{L5}
   \]
   At Lebesgue-almost every rank its pointwise exponent is \(|\log\lambda|/h_\nu<1\). For almost every such eigenvalue the graph has Hausdorff dimension strictly larger than one, even for the probability measure obtained by sampling a uniform rank. A quantitative lower bound is proved in §4.

In contrast the normalized two-point correlation of the mode always equals \(\lambda^n\), since \({\cal L}\) is adjoint to shift composition in the stationary pairing. Its variance is \((1-\lambda)/(1+\lambda)\int q(1-q)\,d\nu\) by orthogonality of the innovations. The local graph carries information lost by the normalized correlation sequence.

### 3.1. The jump calculation

For any continuous observable \(V\) with \(\operatorname{var}_n V\le C\rho^n\), denote its discounted sum as in (L4) by \(R_\lambda[V]\). Put \(D_V=V(+^\infty)-V(-^\infty)\). At the cut of a length-\(n\) word \(w\), let \(v_k\) be its suffix of length \(k\), including the empty suffix. Comparison before and after deleting the first differing sign gives
\[
 \frac{J_w(R_\lambda[V])}{(1-\lambda)\lambda^n}
     =\sum_{k=0}^n \lambda^{-k}J_{v_k}(V)
                  -\frac{\lambda}{1-\lambda}D_V .               \tag{L6}
\]
The sum is bounded uniformly in \(n\) when \(\lambda>\rho\), and uniformly as \(\lambda\uparrow1\). Hence if \(D_V>0\), all jumps are negative and comparable to \(\lambda^n\) for \(\lambda\) sufficiently close to one. For the innovation \(D_U=1-q(+^\infty)+q(-^\infty)\ge2\eta\).

More generally, fix an infinite reverse word and let \(v_k\) be its first \(k\) symbols reversed. The infinite version of the right side of (L6) is analytic for \(\rho<\lambda<1\). If \(D_V\ne0\) it is nonzero near one. If \(D_V=0\) but \(V\) has a jump, choose the reverse word including that jump as a suffix. The resulting power series in \(1/\lambda\) has a nonzero coefficient, so it is not identically zero. Outside the discrete zero set of this one analytic function, a fixed sufficiently long reverse prefix makes the absolute right side of (L6) uniformly positive for every continuation including termination. This is (L2) with a fixed suffix marker. Theorem L1 proves the inverse. The same jump inverse therefore applies when the discounted observable is **the original forecast \(V=q\)** whenever its extreme values differ or it has some genuine jump. The [weak isolated heat experiments](regularity.md) have unequal extreme forecasts.

For the innovation, comparisons of the two outer tails give
\[
 R_\lambda(w+^\infty)-R_\lambda(w-^\infty)
  =\lambda^n\left[D_U+
      (1-\lambda)\sum_{k=1}^n\lambda^{-k}
                    (U(v_k+^\infty)-U(v_k-^\infty))\right].
\]
This is positive and comparable to \(\lambda^n\) near one. Replacing the extreme tails by arbitrary tails gives an upper bound \(C_\lambda\lambda^n\). Every sibling pair of hulls overlaps since the outer values are in increasing order, the inner ones in reversed order and the children themselves have increasing outer values. Recursively covering the hull and using shrinking diameters proves interval filling inside every cylinder.

### 3.2. Dimension and variation

Stop the rank partition at lengths first below \(\delta\). Successive length ratios are bounded away from zero and one by the Gibbs bounds, so \(L_w\asymp\delta\) on this stopping antichain. There are order \(1/\delta\) intervals, a bounded number intersecting any horizontal mesh cell. By the Gibbs bounds for \(u\psi+\log\lambda\) at zero pressure,
\[
                 \sum_{w\ {\rm stopping}}\lambda^{|w|}
                                         \asymp \delta^{-u}.
\]
Indeed the positive root \(u\) lies in \((0,1)\) for \(1/2<\lambda<1\), by \(P(0)=\log2,\ P(\psi)=0\). A rank interval contributes order \(1+\lambda^{|w|}/\delta\) squares by its vertical interval projection. The upper estimate is a rectangle cover, and the lower estimate uses the bounded multiplicity of stopping intervals per column. The compact coded graph is the closure of the ordinary graph, with the same box dimensions. This proves (L5).

At a typical address the rank cylinder length is \(e^{-nh_\nu+o(n)}\), and the distance to either edge is at least \(e^{-nh_\nu-o(n)}\) by the sublinear constant runs of an ergodic full-support sample. The oscillation on the cylinder is comparable to \(\lambda^n\). These two bounds give the stated pointwise exponent as in [R3 and §7](regularity.md), with \(|\log\lambda|<h_\nu\) near one. The \(p\)-variation is finite exactly for \(p>\log2/|\log\lambda|\), by charging partition increments to their first separating ancestor and testing on finite sets of jumps for the converse.

### 3.3. What has to be measured

For an iid process of any bias \(p\in(0,1)\), the ordinary forecast is constant. The mode at \(\lambda=1/2\) is simply \(Y(z)-p\) in the notation of §2 and has no jumps either. Thus this exceptional eigenvalue really can destroy the jump inverse. There are nonconstant, positive, real analytic rank forecasts with empty jump data too. For instance take \(q_{\rm rank}(x)=1/2+\alpha\cos(2\pi x)\) with \(0<\alpha<1/2\) and apply [R1](regularity.md) to construct the interval dynamics by integrating the two probabilities. The symbolic conditional function is exponentially continuous because the inverse branches contract uniformly. Distinct \(\alpha\)'s give different stationary laws. Analyticity and positivity alone cannot identify a raw forecast from its jumps. The innovation mode adds a specified operation on the process, without introducing any matching of different hidden realizations.

## 4. Why the mode has Hausdorff dimension greater than one

The interval projection alone does not give a Hausdorff lower bound above one. A special feature of the innovation is that a Laurent coefficient of each normalized difference has a **fixed strict sign**, uniformly over the histories and common prefixes.

Take a compact interval \(I\subset(\rho,1)\) sufficiently near one for §3, and require \(-\log\min I<h_\nu\). There is a number \(s=1/k>0\), \(k\) a finite integer depending on the process and this interval, such that for almost every \(\lambda\in I\), with \(a=-\log\lambda\),
\[
 \begin{split}
 \underline{\dim}_{\rm loc}(X,R_\lambda)_*\nu
      &\ge 1+s(1-a/h_\nu)>1\quad\text{almost surely},\\
 \dim_H\Gamma_\lambda&\ge s+t,\qquad P(t\psi)=s a .             \tag{L7}
 \end{split}
\]
The second lower bound is at least the first by the variational principle. A first-order strip estimate, when available, takes \(s=1\) and matches (L5).

**Uniform sublevel estimate.** Let \(x,y\) have opposite initial signs, plus first. If \(w\) has length \(n\) and suffixes \(v_i\), the difference for histories \(wx,wy\), divided by \((1-\lambda)\lambda^n\), is
\[
 F(\lambda)=\sum_{i=1}^n \lambda^{-i}(U(v_i x)-U(v_i y))
     +\sum_{i=0}^\infty\lambda^i
                       (U(\sigma^i x)-U(\sigma^i y)).
\]
This family has compact closure for uniform convergence with all derivatives on smaller compact subsets of the complex annulus \(\rho<|\lambda|<1\). Indeed its negative coefficients are \(O(\rho^i)\), its nonnegative coefficients are bounded, and one may take diagonal subsequences of coefficients. The constant Laurent coefficient is
\[
                   U(x)-U(y)=1-q(\sigma x)+q(\sigma y)\ge2\eta.
\]
No limit function can vanish identically. Compactness of the family times \(I\) and analytic uniqueness give finitely many product neighborhoods on each of which one particular derivative of order at most \(k\) has absolute value bounded below by a common \(c>0\), including order zero. Take \(k\ge1\). Consequently
\[
                 |\{\lambda\in I:|F(\lambda)|\le b\}|
                                        \le C_I b^{1/k}.        \tag{L8}
\]
For a real interval on which the \(l\)-th derivative is bounded away from zero, \(l\ge1\), a sublevel set of length \(d>0\) contains \(l+1\) points separated by at least \(d/(3l)\), obtained successively by discarding neighborhoods. Their divided difference is \(O_l(bd^{-l})\) and equals a value of the derivative divided by \(l!\). This proves the estimate on that interval. An order-zero bound contributes nothing at small \(b\).

**From pairs to graph measure.** First use a fixed compact subinterval \(I_0\subset I\) and \(a_0=-\log\min I_0\). Let \(\xi\) be any fixed ergodic Gibbs law on the histories with entropy \(H\) and rank cost \(\Lambda=-\int\psi\,d\xi\) such that \(H>s a_0\). Rank always refers to the original law. At \(\xi\)-almost every \(z\) and for all large \(m\),
\[
  \xi[z|m]\le e^{-(H-\delta)m},\qquad
  |X(z)-X(z')|\ge e^{-(\Lambda+\delta)m}
      \quad\text{when }|z\wedge z'|=m
\]
for each \(\delta>0\). The second inequality uses the distance to the first separating boundary and sublinear runs. Finitely many smaller split depths are excluded eventually from a ball shrinking to a nonboundary rank. Thus at radius \(e^{-j}\), integrating the graph ball mass of \((X,R_\lambda)_*\xi\) around the point with address \(z\) over \(I_0\), the estimate (L8) gives at most
\[
 C e^{-sj}\sum_{m\ge j/(\Lambda+\delta)}
                        e^{-(H-\delta-s a_0)m}
 \le C_\delta\exp\left[-j\left(s+
                  \frac{H-\delta-s a_0}{\Lambda+\delta}\right)\right].
\]
For each such \(z\), Markov's inequality and Borel–Cantelli in \(\lambda\) give lower local dimension at least \(s+(H-s a_0)/\Lambda\) for almost every \(\lambda\in I_0\), sending the tolerances to zero. Fubini interchanges the conclusions. Apply this first to \(\xi=\nu\) and then to the equilibrium law for \(t_0\psi\), \(P(t_0\psi)=s a_0\). For the latter \(H=t_0\Lambda+s a_0\), so the graph set has dimension at least \(s+t_0\) by the mass distribution principle. Use countably many subintervals shrinking to almost every parameter and continuity of the pressure root to obtain (L7). A countable exhaustion proves the near-one assertion of L2.

## 5. Variable contraction rates and an unknown horizontal calibration

We now return to a single undiscounted observable. The aim is to remove both the depth labels and the original rank calibration in [R11](regularity.md). The main obstruction is that a jump at a fixed depth need not have one common order of magnitude. The proof compares a few jumps at a time in two overlapping intervals, then uses typical frequencies to identify the laws.

**Theorem L3.** Fix \(0<\alpha\le\kappa<1\), \(0<a\le1\), an integer \(M\ge0\), and \(K\ge1\). In each model suppose that there are positive weights \(W_w\), a normalization \(A>0\) and a word \(v\) of length at most \(M\) such that
\[
 \begin{split}
 \alpha W_w\le W_{ws}\le\kappa W_w,\qquad
 |J_w|\le A W_w,\qquad |J_{wv}|\ge a A W_w,\\
                 |L_{ws}/L_w-1/2|\le\eta .                     \tag{L9}
 \end{split}
\]
The two models need not have the same \(W,A,v\). For sufficiently small \(\eta>0\) depending only on the five fixed bounds, if their jump records agree on open subintervals under a horizontal bi-Lipschitz change and absolute-size distortion at most \(K\) up to common scaling, their full stationary laws coincide. The horizontal distortion constant is unrestricted.

Here the assumptions on weights are local to each tree. In particular \(\lambda^n\)-comparability across all words of depth \(n\) is not required. Absorb the unknown common multiplier of the second jump record into its normalization \(A'\). Write \(b=1/3\) and take \(\eta\le1/6\), so every child rank length ratio lies between \(b\) and \(1-b\).

### 5.1. Two anchors in a child

In the following elementary comparisons \(d>0\) is a horizontal reference slope. For intervals \(I_w=[l,l+L]\), \(I'_u=[l',l'+L']\), say that their endpoints agree within tolerance \(\zeta\) if
\[
        |h(l)-l'|,\ |h(l+L)-(l'+L')|\le\zeta dL .
\]
Say that the local affine error is at most \(\delta\) if
\[
              \sup_{0\le t\le1}
              \left|\frac{h(l+tL)-h(l)}{dL}-t\right|\le\delta .
\]
All intervals used are interior to the data domains.

We can fix a small tolerance \(\zeta>0\) and then choose \(\eta,\delta\) sufficiently small, all depending only on (L9) and \(K\), with the following consequence. If the endpoints agree to tolerance \(\zeta\) and the local affine error is at most \(\delta\), then
\[
      h(c_{w f v})=c'_{u f v}\qquad (|f|\le2),                   \tag{L10}
\]
and each of the two corresponding child pairs again has endpoints agreeing within \(\zeta\), at the smaller scale. In (L10) the *first* marker \(v\) is used on both sides.

To prove this, first take all three small numbers below a constant multiple of \(b^{M+3}\). Markers of either root are then strictly inside the image overlap, as are all first-model markers at relative depths through \(M+2\). The two root markers give
\[
        a A W_w\le K A' W'_u,\qquad a A' W'_u\le K A W_w .
\]
For a first-model marker \(c_{wfv}\), \(|f|\le2\), its image jump is at least \(a^2\alpha^2 A' W'_u/K^2\). Its second label has the form \(u g\) with \(|g|\le R\), where \(R\ge M+2\) is fixed since \(\kappa^{|g|}\ge a^2\alpha^2/K^2\). Relative through-depth-\(R\) boundaries of the second model have mutual separations at least \(b^{R+1}\). On the other hand every boundary of a fixed relative label through depth \(R\) has relative position within \(C_R\eta\) of the corresponding ordinary dyadic position by (L9). The relative locations of \(h(c_{wfv})\) and \(c'_{ufv}\) in \(I'_u\) differ by at most \(C_R'(\zeta+\eta+\delta)\). Choose \(\zeta\) and then the other two errors small enough to make this less than \(b^{R+1}\). This forces (L10).

In each child use the two exact matches with \(f=s-\) and \(f=s+\). Relative to the child they are at \(\theta/2+O_M(\eta)\) and \((1+\theta)/2+O_M(\eta)\), where \(\theta=Y(v+-^\infty)\), on both sides. The separation stays bounded below. Subtract the two affine coordinate comparisons to see that the second child length differs from \(d\) times the first by \(O_M(\eta+\delta)dL\). Substitution at either point gives the same bound for the child endpoints. The previous error \(\zeta\) does not enter these refined estimates because the two matches are exact. Taking \(\eta,\delta\) sufficiently small gives the required tolerance relative to the child length, at least \(bL\).

### 5.2. Producing a first aligned pair

Fix an integer \(B\) to be chosen below. A tail is called good if for each \(i\ge0\) the constant run starting at \(i\) has length at most \(B+i\). The set of good tails is compact. In particular no limit of good tails is eventually constant.

Consider two cylinders \(I_w,I'_u\) containing \(x,h(x)\), respectively, with both residual tails good and with
\[
                      b\le L'_u/(dL_w)\le1 .                     \tag{L11}
\]
For sufficiently small \(\eta\) and sufficiently small affine error on \(I_w\), there are descendant intervals containing the respective points, each at relative depth bounded by a fixed \(H\), whose endpoints agree to the tolerance \(\zeta\) of §5.1. The constants may depend on \(B\) and the fixed bounds, and are uniform in the two models, \(x,d\) and the cylinder depths.

Suppose otherwise, taking a sequence of comparisons with \(\eta\) and the affine error tending to zero, permitting descendant depths tending to infinity. In coordinates of the first interval and its image with units \(L_w,dL_w\), the map converges uniformly to the identity on \([0,1]\). Pass to a subsequence so the second interval tends to \([a_0,a_0+s]\) with \(b\le s\le1\), the two markers are fixed and both residual tails converge. All boundaries at any fixed relative depth converge to the corresponding dyadic boundaries in their respective intervals. The two points converge to the same point which is strictly interior and nondyadic in both limiting grids, since both tails are good.

Inside their open overlap choose a fixed-depth marker of each limiting grid. The corresponding actual jumps are inside the overlap for large indices. The two visibility bounds imply that \(A W_w\) and \(A' W'_u\) are comparable along this subsequence, with constants allowed to depend on the two chosen finite depths. Indeed a depth-\(j\) marker in one interval is at least \(a\alpha^j\) times the scale of that interval, and all interior jumps of the other are bounded by its scale. Hence every fixed-depth marker of the first limiting grid inside the overlap is a dyadic boundary of the second grid. Its matched depths remain bounded by the argument of §5.1 with that fixed depth in place of two. Reverse the roles for the other inclusion.

Two consecutive same-generation first markers in the overlap have difference \(2^{-j}\) for some \(j\). In second coordinates this is \(2^{-j}/s\), a dyadic rational, so \(1/s\) is dyadic. The reverse comparison shows \(s\) dyadic. Thus \(s\) is a power of two, and a matched marker also shows \(a_0\) dyadic. The two limiting grids therefore agree at sufficiently fine common scales in the overlap. Choose a common dyadic interval strictly containing the limiting point and lying in the overlap. Its two finite labels eventually give actual descendant intervals containing the respective points and agreeing within any prescribed positive tolerance. This contradiction proves the assertion.

### 5.3. From matching finite strings to the entire law

Choose a rank \(x\) in the observed open interval at which \(h\) is differentiable with \(0<d=h'(x)<\infty\), and such that both \(x,h(x)\) have unique addresses \(z,z'\) typical for their respective stationary laws. These conditions hold almost everywhere by the bi-Lipschitz hypothesis. Include the ergodic frequency statements for the good-tail event and every finite block on both sides.

At depth \(n\) in the first tree, take \(w=z|n\) and use \(u=z'|m(n)\) where \(m(n)\) is the first depth with \(L'_u\le dL_w\). For large \(n\) both intervals are inside the measured domains and (L11) holds. The nondecreasing function \(m(n)\) has bounded multiplicity and satisfies \(m(n)\le C n+O_d(1)\), for an absolute \(C\) that may also bound the multiplicity. Indeed the \(dL_w\) giving one fixed \(m\) are within a factor \(1/b\) of one another, while each next depth reduces them by at least the factor \(1-b\). The linear bound follows from \(L_w\ge b^n\) and \(L'_{z'|j}\le(1-b)^j\).

In either model the probability of failing the good-tail condition is at most \(2\sum_{i\ge0}(1-b)^{B+i}\), by stationarity and the rank length bounds. Choose \(B\) large enough that this bound times \(1+C^2\) is below \(1/2\). Then the set of \(n\) where *both* residual tails are good has lower density at least \(1/2\) by the two ergodic theorems and the multiplicity bound. Fix the smallness constants of §§5.1–5.2 for this choice.

Differentiability at \(x\) bounds the affine error on \(I_w\) by \(o(1)\) as \(n\to\infty\). For every fixed number of descendant generations this holds on **all** those descendants, including ones not containing \(x\). Indeed an error \(o(L_w)\) for the whole parent costs at most a fixed factor \(2b^{-j}/d\) in the definition at a fixed relative depth \(j\). Thus at each sufficiently late good index we can find the first aligned pair at offsets \(k,l\le H\) and propagate the two-anchor comparison through any prescribed finite depth.

For each fixed \(N\) this forces
\[
        (\sigma^{n+k}z)|N=(\sigma^{m(n)+l}z')|N                  \tag{L12}
\]
at all sufficiently late good indices, for some \(0\le k,l\le H\). To verify it, take the child of depth \(N\) in the aligned first cylinder containing \(x\). The relative distance of \(x\) to either endpoint of that child is at least \(b^{B+H+N+1}\), by the run bound in the original good tail. Choose \(j\) with \((1-b)^j<b^{B+H+N+1}\). The markers obtained after appending \(-^j\) and \(+^j\) inside this child bracket \(x\). Both have exact matched labels by propagating (L10) finitely many times. Their images bracket \(h(x)\) in the corresponding second child. This proves (L12) without passing a shrinking affine error through infinitely many generations.

If \(\nu\ne\nu'\), a finite block has different stationary frequencies. For each \(N\) take a set \(E_N\) of length-\(N\) words with empirical frequency of that block close to its first frequency, using a tolerance below half the gap. Then \(\nu(E_N)\to1,\ \nu'(E_N)\to0\). The density of matching indices in (L12) is at most
\[
              (H+1)\bigl[1-\nu(E_N)\bigr]
                           +C^2(H+1)\nu'(E_N).
\]
Indeed the first matched block is either outside \(E_N\), with \(H+1\) possible shifts, or the second is inside \(E_N\) with \(H+1\) shifts and the stated time-change bound. Apply the ergodic frequencies first at fixed \(N\), then let \(N\to\infty\). This contradicts the positive lower density, finishing L3.

### 5.4. Heat application and limits

By [R11, §11.1 of the previous note](regularity.md), any fixed finite collection of spectrally isolated Laplace eigenletters on possibly different manifolds, on compact multiplier ranges, has uniform \(\alpha,\kappa,a,M\) as in (L9) for sufficiently small positive strength. Their rank child probabilities differ from \(1/2\) by \(O(\epsilon^2)\). Thus for each fixed finite vertical distortion bound, the stationary law follows from an arbitrarily short open portion of the *original next-plus forecast* with an unknown horizontal bi-Lipschitz calibration. Neither the heat family index nor a slot correspondence is assumed. Equality of the law reconstructs its ordered deletion map and the canonical forecast by R1. It need not distinguish different hidden realizations producing that law.

The original rank scales and the entropy-based data in [the sparse inverse](entropy2.md) carry different information. The latter recovers finite signed moments and clock placements under its protocol. The local jump theorem directly identifies an entire stationary binary law. If that law comes from an unbiased eigenletter sensor with normalized mark and covariance multiplier \(r>0\), then two positive lags already recover the strength and one-step multiplier from the reconstructed law. With \(Z_j\in\{-1,+1\}\) the recorded signs and \(C_j=\mathbb E[Z_0Z_j]=\epsilon^2r^j\), one has
\[
                       r=C_2/C_1,\qquad
                       \epsilon=C_1/\sqrt{C_2}.
\]
All squarefree mark moments follow by division by the corresponding power of \(\epsilon\). The same recovery applies via L2 to a positive-gap sign process of exponentially continuous conditional probabilities at **any** admissible strength. The operation used in L2 is then a transfer eigenfunction of the measured sign process. Full support, the observation choice and the eigenvalue selection remain explicit inputs. No reciprocal identification of unobserved factors is implied.

## 6. The actual retrospective forecast for heat chains at every positive step

The innovation in L2 was useful to handle arbitrary stationary laws. In the heat setting the **conditional next-plus forecast itself** can be used, at every strictly admissible readout strength. Neither a simple slow mode nor a small contraction ratio is needed.

**Theorem L4.** Take stationary heat on a closed connected Riemannian manifold at a fixed positive step \(K\), with a bounded centered, normalized real mark \(f\), and read signs with probabilities \(p_s(x)=(1+s\epsilon f(x))/2\), \(0<\epsilon\|f\|_\infty<1\). Write \(q(z)\) for the conditional next-plus probability and form the single real function on the stationary rank interval
\[
                 R_\lambda[q] (z)=(1-\lambda)
                           \sum_{j\ge0}\lambda^j q(\sigma^j z).
\]
It is the average of earlier predictions under a geometric choice of deletion depth, with the unreduced prediction at depth zero. For \(\lambda\) sufficiently close to one, the full interval, jump inversion, box dimension and pointwise conclusions of L2 hold for this function. In particular the jump data on any open subinterval, with the two distortions of §1, determine the discount and the entire stationary sign law. If \(Kf=r f\), the Hausdorff lower bounds in (L7) hold for almost every such discount, and the sign law determines \(r,\epsilon\) and every squarefree mark moment as in §5.4.

### 6.1. Exponential continuity and a strictly positive endpoint difference

For normalized volume, let \(0<m\le k(x,y)\le M<\infty\) be bounds on the heat kernel. Every predicted density after observing a sign and applying heat lies in \([m,M]\), since it is a mixture of transition densities. To compare two histories with \(n\) common recent signs, start with their two normalized predictions before that common segment. Propagate these densities by the unnormalized maps \(g\mapsto K(p_s g)\) through the common signs. For a pair \(g_1,g_2\), let \(R=g_1/g_2\). The new ratio at \(y\) is the average of \(R\) with respect to the probability proportional to \(k(x,y)p_s(x)g_2(x)\,dx\). Each of these probabilities dominates the same probability proportional to \(p_sg_2\), multiplied by \(m/M\). Hence
\[
                  \operatorname{osc}R_{\rm new}
                              \le (1-m/M)\operatorname{osc}R .
\]
The ratio stays in its original range \([m/M,M/m]\) throughout. Normalizing once at the end therefore gives exponentially small total variation difference. Applying this to all finite predictors yields uniform convergence and \(\operatorname{var}_n q\le C\rho^n\) for some \(\rho<1\). The lower bound on sign probabilities gives full support and no atoms. Ergodicity follows also directly from the common positive component of the heat transition.

For repeated signs let \(B_s=K^{1/2}M_{p_s}K^{1/2}\), a positive self-adjoint operator with \(M_{p_s}\) multiplication by the likelihood. The probability of \(n\) consecutive signs \(s\) is
\[
                         P_s(n)=\langle1,B_s^n1\rangle .
\]
This is a moment sequence of a positive measure on the nonnegative axis. Cauchy–Schwarz gives \(P_s(n+1)P_s(n-1)\ge P_s(n)^2\). Thus the probability of the same sign after a run increases weakly with the run length. Already
\[
            P_s(2)/P_s(1)=\tfrac12(1+\epsilon^2\langle f,Kf\rangle).
\]
The plus-run limit is \(q(+^\infty)\), and the minus-run limit \(1-q(-^\infty)\). Consequently
\[
          D_q=q(+^\infty)-q(-^\infty)
                      \ge\epsilon^2\langle f,Kf\rangle>0,       \tag{L13}
\]
by injectivity and positivity of the heat step. All arguments of §3.1–3.2 apply to \(V=q\), including genuinely overlapping child intervals at large discount. In the eigenletter case the right side in (L13) is \(\epsilon^2 r\).

### 6.2. Two adjacent forecast values reveal the sign

Suppose \(Kf=r f\). Let \(\mu_z\) be the predicted hidden distribution from \(z\), \(b_z=\int f\,d\mu_z\) and \(v_z=\operatorname{Var}_{\mu_z}(f)\). Bayes normalization and the eigenletter identity give
\[
 \begin{split}
 q(z)&=\tfrac12(1+\epsilon b_z),\\
 q(sz)-\tfrac12-r(q(z)-\tfrac12)
        &=\frac{s\epsilon^2 r\,v_z}{2(1+s\epsilon b_z)}.        \tag{L14}
 \end{split}
\]
Indeed the updated predicted mark mean is \(r(b_z+s\epsilon\int f^2\,d\mu_z)/(1+s\epsilon b_z)\). The variance \(v_z=\inf_b\int(f-b)^2d\mu_z\) is at least \(m\) by the predicted-density lower bound and the normalization in volume. Thus the right side of (L14) has sign \(s\) and a fixed positive lower bound in absolute value. In particular the map
\[
             z\longmapsto(q(z),q(\sigma z),q(\sigma^2 z),\ldots)
\]
is an injective continuous coding with a uniform margin for recovering each sign from a consecutive pair. It intertwines deletion with the left shift of the forecast sequence. This does not require a deterministic update of the first forecast alone.

For two histories \(x,y\) starting with opposite signs, (L14) implies
\[
 |q(x)-q(y)|+r\,|q(\sigma x)-q(\sigma y)|
                         \ge\frac{\epsilon^2 r m}{1+\epsilon\|f\|_\infty}.
\]
In the normalized Laurent family of §4 with \(U\) replaced by \(q\), one of the coefficients at powers zero and one is therefore bounded away from zero. The compactness, finite-order sublevel and graph arguments go through unchanged. This proves (L7) for actual retrospective forecasts at all positive heat steps and all admissible strengths, with the same almost-every-discount qualification.

The choice of a geometric average is explicit. The endpoint separation and the symbol recovery margin are forced by heat and the observed correlations. They do not rely on a latent identification, a prescribed observation-to-state map between realizations, or a vanishing elementary spacing.
