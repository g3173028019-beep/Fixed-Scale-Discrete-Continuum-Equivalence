# Positive length forces interleaving at a positive fraction of scales

Use the fixed-parameter setting and estimates of [the component theorem](interior.md). Assume \(\rho_L<\rho<\rho_U\). The issue is particularly sharp when \(\rho_P<\rho<\rho_U\), where [the overlap theorem](overlap-law.md) gives positive length for almost every parameter despite persistent holes. We show that one cannot extract even a positive-length piece by ordering the codes, and that an interval, if present, cannot be obtained by recursively covering intervals by their two child intervals.

Let \(\pi\) send a binary past, newest sign first, to its next-plus probability. For **any** set of pasts \(A\), let \(J_w\) be the closed hull of \(\pi(A\cap[w])\), with empty hull allowed. Keep \(I_w,W_w\) for the unrestricted hull and its length. Call a prefix \(w\) of a selected past a crossing if
\[
                         |J_{w-}\cap J_{w+}|>\zeta W_w .          \tag{1}
\]
This concerns the convex hulls after selection. It does not imply that the given forecast has two addresses.

**Theorem.** There are \(\zeta,c>0\), depending on the fixed parameters and independent of \(A\), such that the forecasts of pasts in \(A\) for which the lower frequency of crossings is less than \(c\) form a set of Hausdorff dimension at most \(1-c\). One may take both constants at least \(c_0\epsilon^4\) on fixed closed parameter ranges bounded away from the upper geometric threshold, with \(c_0>0\) depending on that distance.

Here are three consequences at fixed parameters.

1. If the two selected child hulls have disjoint interiors at every vertex, then \(\dim_H\pi(A)\le1-c\). This includes any subset on which projection is monotone in lexicographic order, even allowing a different order at each vertex. The same upper bound applies to a countable union of such images. Away from the upper threshold the order of the dimension loss is sharp. The bounded-run set of [the component theorem](interior.md) gives a lexicographically increasing image of dimension at least \(1-C\epsilon^4\).
2. For any choice of **one** address per point of a positive-length part of \(Y\), almost every such point in length has crossing frequency bounded below as in the theorem. The selection itself may be arbitrary. An injective selection cannot remove these overlaps of its hulls. The dimension exceptional set can depend on the selection.
3. There is no positive-length interval certified by a recursive family of closed intervals \(B_w\subset I_w\) with \(B_w\subset B_{w-}\cup B_{w+}\) and \(|B_\varnothing|>0\), allowing empty children. Indeed one could successively trim the two child intervals to partition the parent's remaining interval in order, splitting an overlap at any suitable point. If one child covers the parent, keep only that child. Following the selected branches for each point gives an address since hull diameters tend to zero. The selected child hulls have disjoint interiors, contradicting part 1. This obstruction applies below any initial prefix as well.

Thus the regime of positive length has a fixed-parameter distinction from a recursively covered interval even after discarding sets of length zero. Whether arbitrary interleaving can produce an actual interval component remains open.

## 1. Consecutive splittings force a gap in the selected hulls

Write \(g_w=G_w/W_w\) for the unrestricted relative gap, and \(k(w)\) for the length of the final run, zero at the root. The estimates (1)–(2) in [the component theorem](interior.md) give
\[
   \alpha\le W_{ws}/W_w\le\beta,\quad
   \alpha+\beta=1,\quad
   (-g_w)_+\le C\epsilon^4 b^{k(w)},\qquad
   b=\tfrac18+O(\epsilon^2)<\alpha^2 .
\]
Here \(\alpha,\beta=1/2+O(\epsilon^2)\), so \(2\beta^2<1\). There exist \(L\ge1\) and \(d>0\) such that \(g_w\ge d\) whenever \(k(w)\ge L\). Indeed the corresponding roots are within \(C b^{k(w)}\) of \(\rho_U\), and (T6)–(T7) of [the transition calculation](transition.md) give a uniform positive gap once this distance is less than \((\rho_U-\rho)/2\). We can take \(d=c_1\epsilon^4(\rho_U-\rho)\) for an absolute \(c_1>0\).

Call a vertex active if its cylinder meets \(A\), and splitting if both children are active. For a splitting vertex let
\[
       h_w=\inf J_{w+}-\sup J_{w-}.
\]
We will force a positive \(h_w\) even though the selection is arbitrary. Choose
\[
           \eta=\tfrac12\min(d,\alpha^{2L+7}),\qquad M=6(L+1).
\]
For a splitting vertex \(w\) either \(h_w\ge\eta W_w\), or \(k=k(w)<L\) and for **each** sign \(s\) there is a selected continuation beginning with
\[
                            w s\,\bar s^{\,2k+6}.                 \tag{2}
\]
Here \(\bar s\) is the opposite sign. In fact, if this continuation is missing, all selected points in child \(s\) stay at least \(\alpha^{2k+7}W_w\) away from its inner endpoint. This follows by taking the first failure to follow that endpoint, as in the protected-route estimate of [the component theorem](interior.md). Therefore
\[
         h_w\ge(\alpha^{2k+7}-C\epsilon^4 b^k)W_w
               \ge\tfrac12\alpha^{2k+7}W_w,
\]
using \(b<\alpha^2\) and small strength. If \(k\ge L\), the unrestricted gap already suffices.

**Claim.** Whenever \(w\) and some child \(ws\) are splitting, there is a splitting descendant \(v\) at distance at most \(M\), possibly \(w\) itself, with \(h_v\ge\eta W_v\).

Suppose such a gap has not yet appeared. Write \(R=2k(w)+6\) and \(v_j=ws\bar s^j\). By (2) at \(w\), \(v_R\) is active. The vertices \(v_0,\ldots,v_{R-1}\) are successively splitting. Indeed \(v_0\) is splitting by hypothesis. If \(v_{j-1}\) splits, its required continuation by \(\bar s\) then \(s\) supplies one child of \(v_j\). The other is supplied by \(v_R\) for \(j<R\). At any encountered large gap the claim is already proved.

The last two splitting vertices give a new pair whose parent has final run length \(R-2=2k(w)+4\). Iterate. The successive parent run lengths \(k_i\) obey \(k_{i+1}=2k_i+4\), and the depth increment is \(k_{i+1}+1\). At the first \(k_N\ge L\) one has \(k_N\le2L+2\) if the initial run was shorter than \(L\). The total depth is at most \(2k_N+N\le 5L+4\). There a gap is mandatory. This proves the claim.

## 2. Paying for gaps by counting crossings

Write \(D_w=|J_w|\). Give each active vertex the weight \(a_w=2^{-m_w}\), where \(m_w\) counts the strict ancestors satisfying (1). Thus \(a_{ws}=a_w/2\) after a crossing and \(a_{ws}=a_w\) otherwise. Define
\[
 F_n=\sum_{|w|=n} a_w W_w,\quad
 E_n=\sum_{|w|=n} a_w D_w,\quad
 P_n=\sum_{\substack{|w|=n\\ w\ \text{and some child split}}} a_w W_w ,
\]
always summing over active vertices. In particular \(0\le E_n\le F_n\). At most two grandchildren are active unless \(w\) and one child split. Hence, writing \(u=2\beta^2<1\),
\[
                     F_{n+2}\le u F_n+u P_n.                    \tag{3}
\]
The local loss \(e_w=a_wD_w-\sum_s a_{ws}D_{ws}\) is nonnegative at a crossing because each \(D_{ws}\le D_w\). Elsewhere \(e_w\ge-\zeta a_w W_w\) by (1). At a gap from the claim, \(e_v\ge\eta a_v W_v\). Descendants selected for different parents at depth \(n\) are distinct and satisfy \(a_vW_v\ge(\alpha/2)^M a_w W_w\). Consequently, with \(\lambda=\eta(\alpha/2)^M\),
\[
      \lambda P_n
         \le\sum_{j=n}^{n+M}\sum_{|v|=j}(e_v)_+
         \le E_n-E_{n+M+1}+\zeta\sum_{j=n}^{n+M}F_j.             \tag{4}
\]
For the telescoping bound below it is useful to sum the first inequality of (4) before bounding the positive parts. For \(N\le T\),
\[
 \lambda\sum_{n=N}^{T}P_n
   \le(M+1)\left[F_N+\zeta\sum_{j=N}^{T+M}F_j\right].
\]
Since \(F_{j+1}\le 2\beta F_j\), the last sum is at most \(K\sum_{j=N}^T F_j\) for \(K=\sum_{i=0}^M(2\beta)^i\). Summing (3) now gives
\[
 (1-u)\sum_{j=N}^T F_j
 \le \left[1+2\beta+\frac{u(M+1)}{\lambda}\right]F_N
              +\frac{u(M+1)\zeta K}{\lambda}\sum_{j=N}^T F_j .
\]
Choose \(\zeta=(1-u)\lambda/[2u(M+1)K]\). Absorbing the last term gives
\[
                   \sum_{j\ge N}F_j\le C_2 F_N
\]
for a fixed \(C_2>1\). Hence the tails of this series decrease by a factor at most \(1-1/C_2\) per step. In particular \(F_n\le C_2 F_0 e^{-\theta n}\) with \(\theta=-\log(1-1/C_2)>0\).

## 3. The frequency and dimension conclusion

Choose \(c=\min(1/8,\theta/(4\log2))\). At level \(n\) the unweighted total \(W_w\) over active \(w\) with \(m_w\le cn\) is at most \(2^{cn}F_n\). By the power-mean inequality the sum of the \((1-c)\)-th powers of those widths is bounded by
\[
              2^{cn}\big(C_2F_0 e^{-3\theta n/4}\big)^{1-c}.
\]
This is summable in \(n\). The corresponding hulls cover infinitely often every selected forecast with a code of lower crossing frequency less than \(c\). The Hausdorff bound follows. When \(\rho_U-\rho\) is bounded below, \(L,M,K\) may be fixed uniformly and \(\eta,\lambda\) are bounded below by positive multiples of \(\epsilon^4\). The displayed choices of \(\zeta,C_2,c\) then give the stated orders.
