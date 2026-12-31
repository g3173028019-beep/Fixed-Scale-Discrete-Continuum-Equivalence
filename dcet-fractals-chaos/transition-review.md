# The dimension deficit across the first transition

Use the notation of [Two thresholds and a Cantor set of transitions](transition.md). This supplement estimates the actual scalar support \(Y\), including parameters with overlapping forecasts. Write \(D=\dim_H Y\), \(A_0=1/30-2\rho\), and \(d_+=(\rho-\rho_L(\epsilon))_+\). For \(|\rho|\le1\) and sufficiently small \(\epsilon>0\), there is a uniform constant \(K\) such that
\[
  1-\frac{A_0}{\log 2}\epsilon^4-K(\epsilon^6+\epsilon^4d_+)
     \ \le D\le\
  \min\left\{1,\,1-\frac{A_0}{\log 2}\epsilon^4+K\epsilon^6\right\}.
                                                               \tag{1}
\]
In particular the quartic coefficient is exact throughout the injective region, including at \(\rho_L(\epsilon)\). For **every fixed \(\rho<1/60\)** the deficit is \(\Theta(\epsilon^4)\), even on the ambiguous Cantor supports. Uniformly over the whole window it is \(O(\epsilon^4)\). These bounds leave open the existence of interior in the disconnected upper regime.

## Correcting the widths by the reversed signs

Write \(I_w\) for the closed prefix hull in the scaled forecast coordinate, \(W_w=|I_w|\), \(g_w=G_w/W_w\) and \(\tau=\operatorname{rev}w\). By (T2) and the relative-width estimate from (T6),
\[
 \frac{W_{ws}}{W_w}=\frac12+O(\epsilon^2),\qquad
 \sum_s\frac{W_{ws}}{W_w}=1-g_w
   =1-\epsilon^4(A_0+C S(\tau))+O(\epsilon^6)
\]
uniformly over every prefix. Appending an older sign \(s\) prepends it to \(\tau\), giving exactly
\[
               S(s\tau)=b S(\tau)+s\sum_{j<|\tau|}a^{j+1}\tau_j .
\]
Both sums are bounded independently of word length. Define positive weights
\[
     H(w)=1-\frac{C\epsilon^4}{1-b}S(\operatorname{rev} w),
       \qquad V_w=W_w H(w).
\]
Then
\[
        Q_w:=\frac{\sum_s V_{ws}}{V_w}
              =1-A_0\epsilon^4+O(\epsilon^6).                    \tag{2}
\]
Indeed \(\sum_s (W_{ws}/W_w)S(s\tau)=b S(\tau)+O(\epsilon^2)\), canceling the nonconstant term on division by \(H(w)\). This is a pointwise estimate at every node. It avoids interchanging a Taylor expansion and a limit in depth.

Choose \(Q_\pm=1-A_0\epsilon^4\pm K_0\epsilon^6\) bracketing (2). Define probabilities \(p_{w,s}=V_{ws}/(Q_w V_w)\). For a fixed sufficiently large \(K_1\) both the original relative widths and these probabilities are between
\[
                  \alpha=\tfrac12-K_1\epsilon^2,\qquad
                  \beta=\tfrac12+K_1\epsilon^2 .
\]
The total length at level \(j\), with multiplicity, is bounded by a constant times \(Q_+^j\). For \(Q_+<1\) the power-mean bound of [§4](transition.md) gives \(D\le \log 2/(\log 2-\log Q_+)\). For \(Q_+\ge1\) use \(D\le1\), giving the upper side of (1).

## A separated subset at a controlled cost

Let \(\Gamma=\sup_w(-g_w)_+\) be the largest relative overlap. The exact sign test (T6)–(T7), bounded normalizer ratios, and \(\partial_\rho g_\tau(\rho)=-2+O(\epsilon^2)\) there give
\[
                    \Gamma\le K_2\epsilon^4 d_+.                 \tag{3}
\]
Indeed (T6) gives \(g_w=\epsilon^4 g_\tau(\rho)(1+O(\epsilon^2))\) with a positive factor. Every finite root is above \(\rho_L\). This use of the exact root avoids an additive error when the overlap is extremely small.

If \(\Gamma>0\), choose the largest integer \(k\) with \(2\alpha^{k+1}>\Gamma\). Retain only sign sequences with no run of \(k\) identical signs. For two retained codes differing immediately after \(w\), their forecasts are separated by at least
\[
                    (2\alpha^{k+1}-\Gamma)W_w .                 \tag{4}
\]
In fact, within the minus child, the right endpoint is preserved by every successive plus. Among the next \(k\) signs at least one is minus. Its child hull ends at least \((1-\beta)\alpha^k W_w=\alpha^{k+1}W_w\) left of the right endpoint of \(I_{w-}\), by the relative width bounds and the order of the exterior endpoints. The plus child has the reflected estimate. This proves (4) even if overlaps occur at later levels.

To put mass on these retained codes, let \(\ell(w)\) be the length of the final run. Put
\[
       h(\varnothing)=1,\qquad h(w)=1-\beta^{k-\ell(w)}
            \quad(1\le\ell(w)\le k).
\]
For each allowed prefix,
\[
           \sum_s p_{w,s} h(ws)\ge (1-\beta^{k-1})h(w).          \tag{5}
\]
At the root this is equality. Otherwise the probability of extending the run is at most \(\beta\), so the left side is at least \(h(w)-(1-\beta)\beta^{k-1}\), and \(h(w)\ge1-\beta\). Choose transitions proportional to \(p_{w,s} h(ws)\), giving zero probability to a forbidden extension. The factors in (2) and (5) telescope to give a probability measure with
\[
             \nu[w]\le\frac{V_w}{V_\varnothing}
                       [Q_-(1-\beta^{k-1})]^{-|w|}.              \tag{6}
\]
No independence of the signs under the width weights is assumed.

Set \(q_*=\min(1,Q_-(1-\beta^{k-1}))\). Since \(W_w/W_\varnothing\le\beta^{|w|}\), (6) bounds the mass by a constant times \((W_w/W_\varnothing)^s\), with
\[
                  s=1+\frac{\log q_*}{|\log\beta|}.
\]
An interval containing at least two retained forecasts has diameter at least the quantity in (4) for their longest common prefix taken over all retained points in the interval. Its mass is bounded by the mass of that prefix. Singletons have zero mass by (6) and the width decay. The mass bound therefore gives \(D\ge s\). The constant from (4) need only be positive at each fixed parameter.

If \(\Gamma=0\), use the probabilities \(p_{w,s}\) without the run restriction, setting \(\beta^{k-1}=0\) in the dimension formula. The prefix hulls at the first crossing \(W_w\le t<W_{\mathrm{parent}(w)}\) have disjoint interiors and lengths in \((\alpha t,t]\). An interval of length \(t\) meets at most a fixed number of these hulls, giving the same mass estimate even when relative gaps tend to zero.

Finally, for \(\Gamma>0\), maximality of \(k\) yields \(2\alpha^{k+2}\le\Gamma\), hence
\[
 \beta^{k-1}\le\beta^{-3}(\Gamma/2)^\theta,\qquad
             \theta=\frac{|\log\beta|}{|\log\alpha|}=1-O(\epsilon^2).
\]
By (3) this is \(O(\epsilon^4 d_++\epsilon^6)\). Indeed \(\epsilon^{4\theta}/\epsilon^4\) stays bounded and \(x^\theta\le x+O(\epsilon^2)\) uniformly on \([0,2]\), by bounding \(x^\theta|\log x|\). Expanding \(s\) now gives the lower side of (1). The cap \(q_*\le1\) costs at most the stated error because \((-A_0)_+\le2d_+\) at small strength by (T1).
