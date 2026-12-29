# A spatial obstruction from shared subspaces, with no spectral width assumption

27 December 2026. A local realization on a graph of the matching growth exponent would have to hide even the constant vector from most local spans, out to nearly the graph radius itself. This restriction applies to arbitrary smooth targets, including varying curvature. It yields a strict dimension bound under an extra local accessibility condition or in a finite mixed-time protocol.

## 1. Definitions and conclusions

Use the unital countably atomic reversible positive-gap comparison of [CG](curvature_growth.md), with one fixed positive heat time \(K=e^{-\tau\Delta}\). For a nonempty finite band \(V\) of probes containing the unit, suppose \(r\ge1\) members are algebraically independent. In particular one may take \(r=d\) for probes of differential rank \(d\) somewhere on a \(d\)-manifold. The observations use a single identification and all strictly positive waits and lengths. On the reached smooth space the resulting isometry is \(U\). Write
\[
       h_x=U^*(\mathbf 1_x/w_x),\qquad
       E_S=\operatorname{span}\{h_x:x\in S\}.
\]
Here \(w_x>0\) are the stationary masses. Distances and balls \(B_t(x)\) count edges in the support graph, or in any common undirected graph containing all permitted jumps as single edges. We allow infinite degree initially. Under a finite volume envelope the balls are finite.

For any nonzero reached vector \(v\), define its local accessibility radius
\[
          t_v(x)=\inf\{t\in\mathbb N_0:v\in E_{B_t(x)}\},
                   \qquad \inf\varnothing=\infty.
\]
The case \(v=1\) asks whether the continuum mean can be recovered as a finite signed combination of the nearby row functionals on the entire reached space. This is stronger than being able to evaluate the constant probe at each site.

**Theorem CA.** Suppose a common nondecreasing \(L\ge1\) and \(C<\infty\) satisfy
\[
                 |B_t(x)|\le C(1+t)^r L(1+t)
                                \quad\text{for all }x,t.       \tag{1}
\]
There is a constant \(c>0\) depending only on \(r,C\) such that, for every center \(o\), \(R\ge1,\ T\ge0\) and nonzero \(v\),
\[
 \frac{|B_{2R}(o)|}{|B_R(o)|}\ \ge\
     c\frac{\#\{x\in B_R(o):t_v(x)\le T\}}{|B_R(o)|}
          \sum_{\substack{j\ge1\\32(T+1)\le8^j\le R}}
                   \frac{1}{L(1+8^j)} .                        \tag{2}
\]

* If \(L\equiv1\), for any \(0\le\alpha<1\) the fraction of vertices in \(B_R(o)\) with \(t_v(x)\le R^\alpha\) is \(O(1/((1-\alpha)\log R))\) for fixed \(\alpha\) as \(R\) grows, uniformly in \(o,v\). In particular the same estimate holds for rows supported on at most \(R^\alpha\) distinct heat eigenvalues. A putative model at matching polynomial growth would need unbounded spectral complexity throughout large balls.
* If \(\sum_{j\ge1} 1/(jL(j))=\infty\), no single nonzero \(v\) can have uniformly bounded accessibility radius. It even suffices that a positive fraction in each sufficiently large ball about one center admits a common bound. This includes the envelopes \(O(t^r)\) and \(O(t^r\log(2+t))\). No smallness assumption on \(L(t)/t\) is needed.
* For a **single** positive heat step these assertions use no group action, spectral level decomposition or bound on the number of product modes. The last exclusion is conditional on the stated availability of the same \(v\). The mere fact that every row is finitely supported in the spectrum, with no quantitative control as the site varies, does not by itself supply that hypothesis.

## 2. Rank lost on merging local spans

For any finite \(S\) write \(D(S)=|S|-\dim E_S\). For disjoint finite sets \(S_1,\ldots,S_q\), if every \(E_{S_i}\) contains the same \(m\)-dimensional space then
\[
       D\Big(\bigcup_i S_i\Big)\ge\sum_i D(S_i)+(q-1)m.          \tag{3}
\]
This follows by projecting the spaces onto the quotient by their common subspace. In particular \(D\) is superadditive on disjoint sets.

For \(f\in V\) the positive-gap identities give \(M_f K E_S\subseteq E_{B_1(S)}\). Thus if \(t_v(x)\le T\), for every integer \(s\ge T\),
\[
       E_{B_s(x)}\supseteq W_{s-T}(v),\qquad
       W_k(v)=\operatorname{span}\{M_{f_k}K\cdots M_{f_1}K v:
                                  f_i\in V\}.
\]
By CG the common space \(W_k(v)\) has dimension at least \({k+r\choose r}\). This bound holds even when \(v\) was obtained from completely different linear combinations at different centers. CG also gives \(|B_R(o)|\ge {R+r\choose r}\) unconditionally.

Fix \(G=\{x\in B_R(o):t_v(x)\le T\}\), assumed nonempty. Use the consecutive scales \(s_j=8^j\) in the sum of (2), with first and last indices \(j_0,J\). The assertion is immediate if there are none. Choose a maximal subset \(A_{j_0}\subseteq G\) with pairwise distances at least \(s_{j_0}/2\), then a maximal subset \(A_j\subseteq A_{j-1}\) with pairwise distances at least \(s_j/2\) at each larger scale. By maximality every member of a finer net is within \(s_j/2\) of some next center. Summing the successive covering radii gives at most \(4s_j/7<s_j\), so the balls of radius \(s_j\) about \(A_j\) cover \(G\).

Map the points of \(B_{2R}(o)\) to nearest centers in \(A_{j_0}\), and then each center to a nearest next center. Resolve ties arbitrarily. This gives a nested partition, one cell for each center at each scale. Each cell at \(z\in A_j\) contains \(B_{s_j/16}(z)\). Indeed such a \(y\) belongs to \(B_{2R}(o)\). Its first assigned center is at most \(2\operatorname{dist}(y,z)\) from \(z\), since \(z\) was also available. The additional drift before the last assignment to \(A_j\) is at most \(\sum_{i<j}s_i/2\le s_j/14\). Thus the preceding center is within \(s_j/8+s_j/14<s_j/4\) of \(z\), making \(z\) strictly nearest at level \(j\). For \(j=j_0\) nearest assignment works directly.

Since \(s_j\ge32(T+1)\), each cell contains in its row span the common space \(W_{s_j/16-\lfloor T\rfloor}(v)\) of dimension at least \(c_r s_j^r\). At each merger from level \(j\) to \(j+1\), (3) charges at least \(c_r s_j^r(|A_j|-|A_{j+1}|)\) to the increase in total defect. At the final merger into \(B_{2R}(o)\) take \(|A_{J+1}|=1\). Summing and telescoping gives
\[
 \begin{split}
       |B_{2R}(o)|&\ge c_r\sum_j s_j^r (|A_j|-|A_{j+1}|)\\
       &\ge c_r(1-8^{-r})\sum_j s_j^r|A_j|-c_r R^r .
 \end{split}
\]
The cover and (1) bound \(|A_j|\ge |G|/[C(1+s_j)^rL(1+s_j)]\). The term \(R^r\) is controlled by \(r!|B_{2R}(o)|\) using CG. This proves (2).

For \(v=1\), each \(h_x\) has constant coefficient one. If its spectral support is finite of size \(b\), a degree-\((b-1)\) polynomial in \(K\) retains the constant and annihilates the other supported eigenvalues. It follows that \(t_1(x)\le b-1\), whether or not different eigenfunctions share an eigenvalue. This proves the first stated consequence using (1) and CG.

For the second, monotonicity and the geometric grouping of the series give divergence of the sum in (2) at fixed \(T\). Indeed on \(8^j+1\le l\le8^{j+1}\) the sum of \(1/(lL(l))\) is at most \(7/L(1+8^j)\). The hypothesized positive fraction would force the doubling ratio to tend to infinity. Iteration would make \(|B_R(o)|\) eventually larger than any fixed polynomial in \(R\), contradicting (1) since divergence assures arbitrarily large \(l\) with \(L(l)\le l\). This proves CA. \(\square\)

## 3. A strict mixed-time dimension theorem on arbitrary smooth targets

**Corollary CA-T.** Suppose the selected probes have rank \(r\) somewhere. Prescribe \(r+1\) positive times linearly independent over \(\mathbb Q\). Require one common reversible microscopic system with these step operators, stationary masses and observed functions, realizing all positive-gap words of every length with mixed steps. Every transition has bounded jumps on the same separated Euclidean set. Then \(n\ge r+1\). In particular five independent positive times suffice for a four-dimensional immersed band. No continuously varying time parameter, infinitesimal time, or assumption of a microscopic continuous semigroup is involved.

In more detail, the same exclusion holds for the envelopes in the second part of CA. Also one may replace the finite list by infinitely many distinct prescribed times with a common finite propagation bound.

**Proof.** Use the reached-space isometry for one base step. It intertwines the other steps on the same space. For two base half words the matrix element with one extra step between them is a mixed observation, and the squared norm after that step uses two copies by reversibility. The matrix elements identify the projection of the image as the transported smooth heat vector. Equality of the norms leaves no component perpendicular to the range. This works first on the spanning half words and then by continuity. The smooth reached space reduces every heat step by spectral calculus of the injective base step. Thus, without requiring the microscopic operators to commute on any hidden space, all vectors
\[
             e^{-(\sum_i k_i\tau_i)\Delta} h_x,\qquad
             k_i\in\mathbb N_0,\quad \sum_i k_i\le k
\]
belong to \(E_{B_k(x)}\), using the union support graph. With \(r+1\) independent times these have \({k+r+1\choose r+1}\) distinct time parameters. Their span has dimension the minimum of this number and the number of distinct eigenvalues in \(h_x\). Indeed the matrix of exponentials at any equally numerous distinct times and eigenvalues has full rank by dividing a linear combination by its lowest exponential and applying Rolle's theorem inductively.

Choose one \(k\) with \({k+r+1\choose r+1}>C(1+k)^rL(1+k)\). Such a \(k\) exists by divergence of the series since otherwise \(L(j)\ge c j\) eventually. This gives a common finite bound on all spectral support counts. For infinitely many distinct single steps, the finite ball of radius one gives the same conclusion directly. In either case CA rules out (1). A separated Euclidean placement with a common jump bound would give (1) with \(L=1\) whenever \(n\le r\). \(\square\)

For any target satisfying [Theorem D](duality_max.md) with \(r=d\) and an immersed observed band, \(n\ge d+1\) is therefore both necessary and sufficient in the finite mixed-time protocol just specified. Its upper construction already works simultaneously on every compact interval of positive times. No upper assertion for a family approaching zero time is made. The single-step test of CA remains distinct.

## 4. Fewer times when products have limited spectral spread

On the reached space form a graph whose vertices are the distinct Laplace energies, joining two energies when multiplication by some observed probe has a nonzero block between their eigenspaces. This is intrinsic because the smooth transition is injective and the multipliers are recovered on the reached space. Let \(S(k)\) be the supremum over vertices of the number of distinct energies in the spectral graph ball of radius \(k\). Multiplicities do not enter this definition.

**Corollary CA-W.** If \(S(k)\le C_s(1+k)^\sigma\), then any integer \(m>\sigma\) of rationally independent positive times in the protocol of CA-T suffices for exactly the same strict obstruction. Thus two incommensurate times suffice whenever one can order the distinct energies so that multiplication by every observed function has a uniformly bounded change of index. The energies need not follow a quadratic law, and the multiplicity spaces need not have any preferred basis.

**Proof.** For a large integer \(k\) let
\[
                      J_k=\left\lfloor
                    \frac{{k+m\choose m}}{C_s(1+2k)^\sigma}
                              \right\rfloor .
\]
Suppose some row has \(J_k\) nonzero spectral projections at pairwise spectral graph distances above \(4k\). The union of spectral windows of radius \(2k\) about them has cardinality at most \({k+m\choose m}\). By the exponential interpolation in CA-T, the span of the reachable time translates at cost at most \(k\) contains, for each selected energy, a vector with the original component there and vanishing projections on all the other energies in the union. Apply the length-\(k\) words of a fixed base step, then test their projections to the windows of radius \(k\). All uncontrolled components stay outside those windows by the definition of the spectral graph. The resulting \(J_k\) ranks add and each is at least \({k+r\choose r}\) by CG. Thus the spatial ball of radius \(2k\) has at least \(J_k{k+r\choose r}\) sites. This contradicts (1) for some fixed sufficiently large \(k\) when the series in CA diverges, since \(J_k\) grows at least as a positive multiple of \(k^{m-\sigma}\). Otherwise monotonicity would give \(L(j)\ge c_0 j^{m-\sigma}\) eventually. Maximal separation at that one \(k\) covers every row support by at most \(J_k-1\) spectral balls of radius \(4k\), each of uniformly bounded cardinality. Apply CA. \(\square\)

This proof only uses the dimension of interpolation in a finite spectral window and the spatial cost of the operators producing it. In the single-time result [CQ](curvature_general_eigenmap.md) the additional interpolation variables come from actual two-insertion return operators of that one step.
