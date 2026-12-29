# What a positive enlargement of the four-observation construction can change

Let two stationary reversible comparisons match the same smooth band through four insertions with positive mixed gaps and the same identification. Use their pair isometries \(U_i:\mathcal H\to L^2(\pi_i)\) on the active pair space of [RD](focus_rank_dilation.md). Let \(g_i=U_if\) for a centered band letter \(f\), with bounded representatives. Their fifth insertions are the compressed operators \(B_i=U_i^*M_{g_i}U_i\). All statements apply one letter at a time. A stochastic transfer means conditional expectation under a coupling of the stationary laws, in the indicated direction.

## 1. Exact and approximate transfer

**Proposition RD2.** If a stochastic transfer \(J:L^2(\pi_0)\to L^2(\pi_1)\) sends \(U_0\) to \(U_1\) then \(B_1=B_0\). The same conclusion holds if \(J\) merely sends the observed letters to their counterparts and intertwines the motions on every forward translate of every observed pair, including on the original pair. The direction of transfer may be reversed.

Indeed let \(\gamma\) be the coupling. The equal second moments and \(Jg_0=g_1\) imply
\[
                  \|g_0(x_0)-g_1(x_1)\|_{L^2(\gamma)}^2=0 .
\]
Thus the letters agree on the coupling and \(J\) sends each observed pair to its counterpart. The stated intertwining gives \(J U_0=U_1\) on the dense span of transported pairs, hence on \(\mathcal H\). More generally, if the latter equality is assumed, the equal norms of \(U_i v\) give \(U_0v(x_0)=U_1v(x_1)\) on the coupling for each \(v\). Computing the central multiplication pairing on the coupling proves the assertion.

The same proof works if \(J\) is a unital positive contraction on \(L^2\). For a countable space, monotone partial sums of point indicators converge to one in \(L^2\), so the matrix of \(J\) is stochastic. The identity \(J^*1=1\) follows by contraction and equality on the unit, giving the required second marginal. If the transfer preserves the observed labels and intertwines the full transitions, the weaker assumptions above follow.

There is a quantitative form which also covers failure on the hidden part. Let \(V_i:\mathcal H\to L^2(\gamma)\) be the pullbacks of \(U_i\), and \(D=JU_0-U_1\). Suppose the coupling preserves just \(g\), and put \(M=\|g_i\|_\infty\), common by the coupling. Then
\[
 \begin{split}
       (V_0-V_1)^*(V_0-V_1)&=-U_1^*D-D^*U_1,\\
       \|B_0-B_1\|_{\mathrm{ess}}
          &\le 2M\,\|V_0-V_1\|_{\mathrm{ess}}
           \le 2M\sqrt{2\|D\|_{\mathrm{ess}}}.                  \tag{RD9}
 \end{split}
\]
The first identity follows from \(V_1^*V_0=U_1^*JU_0\). For the second, telescope \(V_i^*M_gV_i\) and use the \(C^*\) norm identity modulo compact operators on the spaces in question. It also holds with ordinary norms. In particular a compact error in transfer on the reached pairs gives at most a compact discrepancy in fifth insertion. If only \(\|g_0-g_1\|_{L^\infty(\gamma)}\le h\) is available, the same argument adds \(h\) on the right with \(M=\max_i\|g_i\|_\infty\).

## 2. Application to the original FS model

For the particular order-four model constructed in [FS, Section 8](four_sharp.md), every \(B_0\) for a centered band letter is finite rank. On each secondary cell its active high row labels are symmetric signs \(C_a\). The conditional expectation of \(Y_p C_a C_b\) under the unperturbed law vanishes by centering of \(Y_p\). In the tilt every added term has exactly three sign factors, hence again mean zero even at repeated indices. Therefore the entire high-high compression of \(Y_p\) vanishes. The remaining low space is finite dimensional. This is an assertion about that choice of conditional law, without excluding other laws on those arrays.

If the smooth pair space is \(L^2(Y)\) and the full fifth record is required, then \(B_1=M_f\) has essential norm \(M=\|f\|_\infty\). For every \(\eta>0\) any positive-volume open subset of \(\{|f|>M-\eta\}\) supports infinitely many orthonormal vectors since smooth probability volume is nonatomic. Every compact operator sends that sequence to zero in norm. This gives the lower norm bound, and the upper bound is immediate. For a letter-preserving coupling the common label sup norm \(M_\gamma\) may exceed \(M\), so (RD9) implies
\[
            \|JU_0-U_1\|_{\mathrm{ess}}\ge
                                M^2/(8M_\gamma^2) .              \tag{RD10}
\]
Consequently even a lifting with compact errors on the active pair isometry is impossible for this law. A stochastic enlargement preserving the old chain and labels cannot repair its fifth insertions in any placement dimension. A direct construction such as RD changes conditional equations before forming the final Markov model.

## 3. A restriction on arbitrary linear transfers

For the cyclic examples of [TE](mixed_two_escape.md) with two independent times, suppose the order-five comparison has \(O(D^3)\) growth at a fixed root. Consider any bounded linear operator \(T:L^2(\pi_0)\to L^2(\pi_1)\) with \(TU_0=U_1\). No positivity or transfer of labels as multipliers is imposed. One such operator is always \(U_1 U_0^*\).

There are \(a,c,c'>0\) and unbounded \(X\) such that, with the order-four shell model as source,
\[
 \begin{split}
       &s_{\lfloor c' X^2\rfloor}\big(
              \mathbf1_{B_{\lfloor a X^2\rfloor}(o)^c}
                     T\,\mathbf1_{\{\|x\|\le C(1+X)\}}\big)
                                   \ \ge\ e^{-c X^{1/4}}.       \tag{RD11}
 \end{split}
\]
Here \(x\) denotes the cell coordinate of the source model, the ball is in the union support graph of the target, and the singular values refer to the stationary \(L^2\) norms. Indeed [TE, Section 3](mixed_two_escape.md) shows that on a positive fraction of the dimension of the smooth spectral subspace \(0<\lambda<X\) the map
\(\mathbf1_{B_{\lfloor aX^2\rfloor}^c}M_{g_1}U_1\)
has lower norm bound \(e^{-c X^{1/4}}\). The dimension is comparable to \(X^2\), and \(g_1\) is bounded. Intersect the good subspace with the perpendicular to the finitely many low modes of the source shell model. On the remaining space the full \(U_0\) image is supported in the indicated radius by FS, since every contributing shell has \(E_j=O(1+X)\). Apply \(TU_0=U_1\), use the isometry of \(U_0\), and invoke the singular value variational bound. The harmless constant \(1/\|g_1\|_\infty\) is absorbed by increasing \(c\).

In particular no bounded displacement change of coordinates measured from source radius to target graph radius, or a change with displacement \(o(X^2)\) at source radius \(X\), can suffice. A target with a full nearest-neighbor lattice and bounded jumps may equivalently use its Euclidean norm, since the two radii are comparable there. Without a lower control on connectivity, (RD11) uses the actual graph radius. Also no such \(T\) is bounded from \(L^p(\pi_0)\) to \(L^p(\pi_1)\) for a fixed \(2<p\le\infty\), by (T2) of TE and the linear upper bound on the logarithm of source eigenfunction suprema.

The restrictions concern ways of extending or changing an FS model. They give no unrestricted lower bound of four.
