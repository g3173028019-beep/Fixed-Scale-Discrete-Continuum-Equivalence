# Singleton components and large sets of ambiguous forecasts

Work at a **fixed** parameter of the [torus cosine transition](transition.md), with
\[
          r=\tfrac12+\tfrac12\epsilon^2+\rho\epsilon^4,\qquad
          |\rho|\le1,\qquad 0<\epsilon\ll1 .
\]
Let \(Y_w\) be the image of all pasts starting with \(w\), \(I_w\) its closed hull, and \(W_w=|I_w|\). Write \(Y=Y_\varnothing\). The results use only lengths and ratios, so they hold on the actual probability line as well as the \(A\) line.

**Fixed-parameter theorem.** For every \(\rho_L<\rho<\rho_U\) there are two disjoint large subsets of the scalar support.

1. A compact set of uniquely coded **singleton connected components** has dimension at least \(1-O(\epsilon^4)\). Every one of its points has genuine holes of \(Y\) approaching from both sides. The set is an \(O(\epsilon^4)W_\varnothing\)-net in \(Y\), so every nondegenerate interval contained in \(Y\), if any, has length \(O(\epsilon^4)W_\varnothing\).
2. In **every** nonempty relatively open part of \(Y\), the forecasts compatible with at least two different pasts have Hausdorff dimension at least
   \[
                           1-C\epsilon^4(\rho_U-\rho).
   \]
   One may require that the two pasts give distinct updated probabilities after either next sign.

The component bound holds also for each \(Y_w\), measured against \(W_w\), with uniqueness relative to that cylinder. These assertions require no exclusion of exceptional parameters. They leave open whether any small interval components exist in the disconnected upper regime. At \(\rho_U\) itself, every \(Y_w\) is an interval by the signed gap test. Thus the largest connected component jumps from a relative length bounded by \(C\epsilon^4\) on the left to one at the transition.

## 1. Estimates inherited from the transition

Write \(g_w=G_w/W_w\) for the relative gap, positive for separation. Put
\[
       \delta=\sup_w(g_w)_+,\qquad \Gamma=\sup_w(-g_w)_+ .
\]
The sign formula (T6)–(T7), its uniform derivative in \(\rho\), and the extreme roots in [the transition proof](transition.md) give
\[
        \delta\le C\epsilon^4(\rho_U-\rho),\qquad
        \Gamma\le C\epsilon^4(\rho-\rho_L) .                        \tag{1}
\]
Both are positive in the open mixed regime. Child-to-parent width ratios and the normalized probabilities \(p_{w,s}=W_{ws}/(W_{w-}+W_{w+})\) lie in
\[
                [\alpha,\beta]=[1/2-C_1\epsilon^2,1/2+C_1\epsilon^2].
\]
The exterior endpoints of a parent are preserved by the corresponding children. If the last \(k\ge1\) symbols of \(w\) are identical, its root differs from \(\rho_U\) by at most \(C b^k\), with \(b=1/8+O(\epsilon^2)<\alpha\), by (T8) applied in reverse order and reflection. In particular
\[
                 (-g_w)_+\le C\epsilon^4 b^k .                    \tag{2}
\]
This holds with \(k=0\) for every word by (1). Also \(g_w>0\) if its final run is sufficiently long, uniformly in the preceding symbols for each fixed \(\rho<\rho_U\).

## 2. A protected route to a genuine hole

At the split after \(u\), suppose a continuation begins with \(s\), then \(R\) copies of the opposite sign \(\bar s\), then \(s\) again. Its entire resulting hull stays at distance at least \(\alpha^{R+2}W_u\) from the inner endpoint of \(I_{us}\). Indeed that endpoint is retained along the \(R\) opposite steps. The last step toward \(s\) leaves at least the fraction \(1-\beta=\alpha\) of the remaining width between the new hull and the endpoint. The same bound holds for a positive central gap at \(us\bar s^R\) in place of the last step, since each child has width at least \(\alpha\) times its parent's. Thus if
\[
                        (-g_u)_+<\alpha^{R+2},                   \tag{3}
\]
the indicated hull or gap is entirely beyond reach of the other child of \(u\).

Let \(K\) be the largest integer such that \(\alpha^{K+2}>2\Gamma\). A code whose run lengths are all \(<K\) is unique even among unrestricted pasts, by applying (3) at every split. To find a hole on its right, copy any long initial segment ending just **before** a minus sign and replace that sign by plus. The copied runs, including the possibly extended final run, have lengths at most \(K\). If the current last run has length \(k\), add a run of the opposite sign of length \(k+1\), then one of length \(k+2\), and so forth. Stop at a newly completed run long enough that the resulting word \(v\) has \(g_v>0\).

The central gap of \(I_v\) is missed by every ancestor's other child. For runs up to \(K\) this follows from (3) and the choice of \(K\). Inside a constant run use \(R=0\). At the last symbol of a run of length \(k\) followed by one of length \(k+1\), its parent ends in at least \(k-1\) identical symbols. By (2) the overlap there is at most
\[
                         C\epsilon^4 b^{k-1}<\alpha^{k+3},
\]
uniformly since \(b<\alpha\). This proves (3) also at these switches, including the final run ending at the gap. Therefore the gap is a genuine hole of \(Y\). At the first modified sign the original bounded-run code itself satisfied (3), so this hole is strictly to its right. Changing plus to minus gives holes on the left. Both signs occur arbitrarily far out, and the copied hull widths tend to zero. Each such forecast is consequently a singleton component.

The entire argument restarts below any prefix with bounds unchanged, since an already present run can only increase the length available for (2). Every past can be matched for \(K-1\) additional signs by a restricted continuation. Hence the restricted set is a \(\beta^{K-1}W_w\)-net in \(Y_w\). Any interval in \(Y_w\) of length greater than twice this radius would contain a singleton component in its interior. Finally
\[
                 \beta^{K-1}\le\beta^{-4}(2\Gamma)^\theta,\qquad
            \theta=\frac{|\log\beta|}{|\log\alpha|}=1-O(\epsilon^2),
\]
by maximality of \(K\). This is uniformly \(O(\epsilon^4)\) by (1).

### Dimension of the singleton components

Use the run restriction estimate of [the dimension supplement](transition-review.md) with the present \(K\) and probabilities \(p_{w,s}\). For completeness set \(h(w)=1-\beta^{K-\ell(w)}\) at final-run length \(1\le\ell(w)\le K\), with \(h(\varnothing)=1\). Then
\[
              \sum_s p_{w,s}h(ws)\ge(1-\beta^{K-1})h(w)
\]
at every allowed prefix, since the probability of extending the run is at most \(\beta\). Choose transition probabilities proportional to \(p_{w,s}h(ws)\). Telescoping and \(W_{w-}+W_{w+}\ge(1-\delta)W_w\) give
\[
      \nu[w]\le \frac{W_w}{W_\varnothing}
                [(1-\delta)(1-\beta^{K-1})]^{-|w|}.
\]
As \(W_w/W_\varnothing\le\beta^{|w|}\), this is at most \((W_w/W_\varnothing)^s\) with
\[
            s=1+\frac{\log[(1-\delta)(1-\beta^{K-1})]}{|\log\beta|}
              =1-O(\epsilon^4).
\]
Two restricted forecasts first differing after \(w\) are separated by at least \((2\alpha^{K+2}-\Gamma)W_w\), by the same endpoint estimate on both sides. Applying the mass estimate to the longest common prefix of the restricted forecasts in any test interval proves the dimension lower bound.

## 3. Intersecting two thick cylinder images

Here we quantify the overlap without any assumption of interior. Fix \(Y_w\). For every descendant hull \(I_v\) any hole of \(Y_w\) contained in that hull has length at most \(\delta W_v\). In fact follow a point of the hole through child hulls until it first misses both children, as it must by compactness and shrinking widths. The two endpoints of the missed central gap belong to \(Y_w\), so the entire hole is contained in that gap.

It follows that holes of length at least \(t>0\) have pairwise distances at least \(t/(3\delta)\) and are at least that far from the exterior endpoints. For two such holes take a point of \(Y_w\) between them and follow a coding down to the first width strictly smaller than \(t/\delta\). This hull has width at least \(t/(3\delta)\), since child ratios exceed \(1/3\). It cannot enter either hole, since its endpoints belong to \(Y_w\) and it cannot contain that whole hole by the previous bound. The same proof with an exterior endpoint gives the other assertion.

Suppose now \(g_w<0\), and write \(J=I_{w-}\cap I_{w+}\), \(L=|J|>0\). Each of the two cylinder images has an exterior endpoint at one end of \(J\). Thus every hole of either image meeting \(J\) has length at most \(3\delta L\). We prove
\[
                \dim_H(Y_{w-}\cap Y_{w+})\ge1-C\delta .            \tag{4}
\]
The constant is independent of \(L\), even when the actual overlap is extremely small.

Subdivide \(J\) dyadically. In each level-\(n\) interval list the holes meeting it whose lengths are in
\[
                  (3\delta L\,2^{-n-1},\,3\delta L\,2^{-n}].
\]
Within each family the separation exceeds half the interval length, so at most three holes per family occur. Put \(k=\lfloor\log_2(1/(3\delta))\rfloor\). Mark the descendants \(k\) levels below that meet any listed hole. Each listed hole has length at most one descendant length, hence at most \(M=18\) descendants are marked per starting interval. An infinite path avoiding every mark represents a point in both images.

The following elementary tree bound accounts for the delay of \(k\) levels. Let \(\lambda=2-4M\,2^{-k}\), with \(k\) large enough that \(2-\lambda\ge M\lambda^{1-k}\). At a node \(v\) put
\[
 V(v)=1-\sum_{a}\lambda^{-(|a|-|v|)} ,
\]
where the sum counts marked descendants \(a\) of \(v\), including \(v\) itself, imposed by **strict ancestors** of \(v\). The root has weight one. A positive-weight node is unmarked and its two child weights sum to at least
\[
                    2-\lambda(1-V(v))-M\lambda^{1-k}
                    \ \ge\ \lambda V(v).
\]
Indeed each prior mark moves one level closer, and the new marks imposed at \(v\) are \(k-1\) levels below a child. Assign probabilities proportional to the positive parts of the child weights. Telescoping bounds every node mass by \(\lambda^{-|v|}\). The resulting dyadic mass bound proves (4), since \(\log_2\lambda=1-O(\delta)\).

Finally, below every prescribed prefix one can force a strict overlap by adding a long minus run followed by one plus. The reversed word then starts with the minimizing pattern \(+---\ldots\), so its root tends uniformly to \(\rho_L<\rho\) by (T8). Given any relatively open piece of \(Y\), start with a cylinder contained in that piece and make this extension. Formula (4) and (1) prove the second claim. The common prefix is nonempty, so the [update separation argument](transition.md) applies to every resulting collision. Thus large sets of forecasts have indistinguishable current probabilities but distinguishable one-sign updates, arbitrarily near the protected singleton components.
