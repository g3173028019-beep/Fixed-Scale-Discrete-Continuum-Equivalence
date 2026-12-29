# Independent review of Theorem XB

[XB](extended_boundary.md) passes review with the profile assumptions in §1, including the strictly positive lower slope. The possible attainment sets are exactly the relatively \(F_\sigma\) subsets of \([0,1]\) containing zero. The countable construction works for arbitrary such sets, including a dense set with dense complement. I found no blocking defect in the spectral choices or the loss-free terminal mass estimate.

## 1. Necessity and the covering tests

Fix a finite spectral unit vector and a finite set of sites. Each coordinate of its image at \(S(x)\) is continuous in \(x\). The local norm is also continuous up to \(x=1\), where the positive finitely many site masses ensure convergence to the maximum. Indeed the maximum coordinate times the smallest mass to power \(1/p(x)\) is a lower bound approaching the maximum, and the maximum itself bounds the local norm above. The full operator norm is the supremum over these continuous tests. A uniform bound on the tests first gives the corresponding bound on finite spectral vectors by exhaustion of sites, then on all inputs by density. The extended images agree with the Hilbert-space images since \(L^{p(x)}(\pi)\) embeds contractively into \(L^2(\pi)\). Thus the norm sublevels are closed, including when the norm is allowed to be infinite. Taking the union of positive integer sublevels gives the necessity, and \(x=0\) belongs by isometry.

Given \(E=\bigcup_k F_k\), replacing \(F_k\) by \(\{0\}\cup\bigcup_{j\le k}F_j\) makes the family increasing and closed. The distance to each \(F_k\) is continuous and takes values in \([0,1]\). Every positive distance belongs to at least one proposed closed layer, whose open enlargement has closure a positive distance from \(F_k\). If \(x\in F_{k_0}\), no positive-height test of height \(k\ge k_0\) can have \(x\in O\). If \(x\notin E\), every \(k\) supplies a nonempty layer with \(x\in A\). The zero-height tests supply infinitely many further contacts at each \(x>0\). These facts do not require any uniform distance from the entire complement or any effectiveness of the enumeration.

For a given test, \(A\) is compact, lies away from zero, and is contained in \(O\). The graph of all pairs \((y,b)\) with \(y\in A,\ b\in[c,B]\) satisfying the supporting inequalities is compact, as each inequality is closed. Strict convexity implies that the line touches the graph only at \(y\). In particular its vertical gap at zero is strictly positive, as is its gap at every \(x\notin O\). Minimizing over those compact sets gives both parts of (XB1), with no continuity assumption on the selected slope. At \(y=1\) the finite left derivative gives a valid supporting line.

For \(x,y\in A\), the two supporting inequalities yield
\[
           0\le G(x,y)\le (x-y)(b(x)-b(y)).
\]
The two differences have the same sign. Thus in one bin of width \(T^{-1/2}\) for \(y+b(y)\), each absolute difference is at most \(T^{-1/2}\). The range lies in \([c,1+B]\), giving \(O_B(\sqrt T)\) contacts with (XB2). This argument also covers jumps of the slope function at nondifferentiable points. It is the reason that the contact count fits the available geometry.

## 2. The energy intervals and quantifiers

The real vectors from [EM (EM4)](end_metric.md) are individually active by the two angular signs in [RX §3](focus_rank_metric_example.md), also in every larger indicated band. Their cumulative count is \(d_0E+O(1+\sqrt E)\). In \([T,2T]\) there are at least \(d_0T/2\) of them for sufficiently large \(T\). Fix the cutoff \(R\), the cross-list bound \(q\), \(K\), \(N\), and \(C_N>8N/d_0\) as in XB. To make the last-bin convention explicit, partition \([T,2T]\) into \(J=\lceil T/C_N\rceil\) equal bins with disjoint endpoint conventions. For a bin with left end \(s\), take \(L=\min(s,2T-C_N)\). Then the bin is contained in \([L,L+C_N]\subset[T,2T]\) for \(T>C_N\). Grouping the vectors in each bin into disjoint \(N\)-tuples gives at least
\[
               \frac{d_0T}{2N}-J
                       \ge\frac{3d_0T}{8N}-1
\]
groups. This dominates the contact count. Overlap of the containing intervals does not matter since the vectors are selected from disjoint bins or disjoint tuples within a bin. The argument uses no lower bound on the number of modes in any prescribed short interval.

For each test choose \(T\) after the preceding first-coordinate strip depth \(D_0\), its own height \(h\), and the two positive gap bounds of (XB1) are known. All the lower bounds required of \(T\), including the geometric estimates below and \(T\ge j(1+h)\), then hold for every sufficiently large \(T\). The contacts can be chosen **afterwards**, since the gap bounds hold on all of \(A\) and the slopes have common bounds \(c,B\). This avoids any dependence of the initial lower bounds for \(T\) on a contact list that itself depends on \(T\). Increasing the next range beyond twice the previous \(T\) gives disjoint spectral groups across tests.

## 3. Packing and the terminal logarithmic cost

Use \(n,w,n_2\) of XB §4. The two-dimensional offsets are constants on each entire group. They preserve every local displacement in [XPF](extended_floor.md). Within a group the multiplicity estimate of [the XPF review](extended_review_floor.md) still gives at most 28 slots per cell. Indeed \(H\le 2BT/\gamma\), so
\[
 w(1+\max(M,\lfloor H/n\rfloor))
       \le (1+M)T^{1/3}+(B/\gamma)T^{2/3}< n_2 .
\]
After subtracting the group's offsets, its last coordinate therefore confines \(u\) to an interval shorter than \(n_2\). The second coordinate selects at most two \(u\)'s, one per residue class modulo \(2n_2\). For each of these, the first coordinate and the recovered \(Y\) give at most three \((k,v)\) in the frozen part and four in the rotation blocks, with at most two orientations. The change of \(n,w,n_2\) does not change the coincidence of rotating rows at the middle of their block.

The unshifted last two coordinates are bounded by \(n_2\) and \(l/w+\max(M,H/n)\), both \(O(T^{2/3})\), since \(l=O(T)\) and \(w\ge T^{1/3}/2\) for large \(T\). The \(O_B(\sqrt T)\) integer squares thus fit, with separating gaps, inside a square of side \(O(T^{11/12})\). The exponent is \(2/3+1/4<1\). In different tests the strict first-coordinate strip separation suffices. Consequently added outputs of distinct groups are disjoint as sets of cells. This disjointness is needed for the direct-sum estimate at the threshold.

Since \(b(y)L\ge cT\), the quantity \(H=\lfloor b(y)L/\gamma\rfloor-D_0-Nn\) is positive eventually, uniformly over the test. For the last row and \(0\le v\le H\), the absolute first coordinate is exactly
\[
                        \lfloor b(y)L/\gamma\rfloor-v .
\]
At \(v=0\) this has cost between \(b(y)L-\gamma\) and \(b(y)L\). Everywhere else the other coordinates, including their offsets, cost \(O(T^{11/12})\), and the near first coordinates cost at most \(\gamma(D_0+(N+1)n)\). With \(\alpha=\inf_{y\in A}a(y)>0\) fixed for this test, these latter costs can be bounded simultaneously by \(cT\) and \(\alpha T/2-h\) by choosing \(T\) sufficiently large. The sup norm of the cell takes the **maximum** of the coordinate costs, so the offsets impose no additive logarithmic loss at the far terminal. This proves (XB5) with the specified \(O(1)\) loss independent of the test.

For near slots the product of the inverse mass factor and \(\delta_y\) is bounded by a fixed constant times \(\epsilon e^{-\alpha T/2}\). On the remote row (XF3) leaves, in addition to \(\delta_y\le\epsilon\), the factor \(e^{-(K\tau_*/4-B)L}\). These estimates are uniform in the sense needed for (FE14), since the normalized bound is multiplied by the rapid norm of the prescribed vector. The number of groups does not enter the bound at any cell. The triangular recurrence, terminal factors and delayed rotations have uniform estimates because \(l/L\le B/\gamma+2\) and \(K,N\) are common. Thus the stochastic completion and probability floor from XPF apply for one fixed auxiliary cutoff.

## 4. Threshold membership and strict exclusion

On an added group the norm to \(L^2\) is \(\delta_y\), and the norm to \(L^\infty\) is bounded by \(C_{\rm mod}\delta_y e^{b(y)L}\) using the bounded number of slots per cell and the group isometry. Interpolate on each unit input and use the Hilbert norm bound \(e^{-sL}\) for heat restricted to the group. At \(s=S(x)\) this yields (XB6). For \(x\in E\) the exponent is uniformly bounded above over all groups by the height argument in §1 and the choice of \(T\) when \(x\notin O\). For \(s>S(x)\) there is an additional negative term \(-(s-S(x))L\), dominating \(h\) since \(h/T\to0\). The input projections onto the groups are orthogonal and the added outputs have disjoint supports. Hence for \(p\ge2\) their joint bound is the supremum of the group bounds by \(\ell^2\subseteq\ell^p\), also at infinity. No uniform summability in the number of contacts is needed. The main component is bounded at each positive \(x\) by its estimate \(e^{c\lambda/2}\) in supremum norm, interpolation with its Hilbert norm and \(S(x)\ge cx\). The origin is covered by isometry.

For the converse, the last row provides one unit column with normalized terminal coefficient of modulus at least \(\delta_y/(2\sqrt N)\). Conditional orthogonality controls the full vector on this cell. Hölder there gives a factor \(\pi_{\rm cell}^{-x/2}\ge e^{x(b(y)L-\gamma)}\). With \(0\le s\le S(x)\) the energy error is at most \(S(1)C_N\), independent of the contact and test. Thus
\[
    \log\|Ue^{-s L_{\rm op}}e_i\|_{p(x)}
            \ge h-LG(x,y)+(S(x)-s)L-O(1).
\]
When \(x\in A\), (XB2) costs at most \(LG(x,y)\le2\). For \(x\notin E\) the unbounded heights prove failure exactly at \(S(x)\). For every \(x>0\) the infinitely many zero-height tests force failure at each \(s<S(x)\). This verifies both \(S_U=S\) and the full prescribed \(E_U\), including the endpoint \(p=\infty\). The assertion is separate boundedness at each successful exponent and permits the bounds to diverge along sequences within \(E\).
