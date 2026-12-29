# A constructive mixed-time theorem allowing growing eigenspaces

The scalar criterion [DT](degree_times.md) applies to arbitrary reached representations. Here is a geometric sufficient condition, and an equivalence in a class with no bound on the sizes of individual eigenspaces. The argument adapts the [sparse propagation lemma](degree_sparse.md) so that the matrix support is fixed even for a continuum of prescribed times. This is stronger than separate constructions at each time.

## 1. Labels and statement

Let \(\mathcal H\) be the reached space of a nonconstant complete finite spectral band on a closed connected smooth manifold. Use probability volume. Take any orthogonal decomposition
\[
                  \mathcal H=\mathbb R e\oplus
                           \bigoplus_{\alpha\in\Gamma}V_\alpha
\]
where \(e=1\) and each nonzero finite-dimensional \(V_\alpha\) consists of eigenvectors of a single positive energy \(\lambda_\alpha\). Distinct labels may have equal energy. Dimensions can grow without bound. Join different labels whenever \(\Pi_\alpha A_p\Pi_{\alpha'}\ne0\) for an observed multiplication \(A_p\). Use a real observed eigenbasis \(f_1,\ldots,f_m\), omitting the unit. The edge set is independent of its choice. The one-dimensional unit summand can be treated separately since it interacts with finitely many labels.

Assume the label graph has valence at most \(D<\infty\). For one version we use the following additional hypothesis.

**Local profiles.** For every \(\epsilon>0\) there are unit vectors \(w(\alpha)\) with nonnegative coordinates in a common countable coordinate space such that
\[
    \langle w(\alpha),w(\alpha')\rangle\ge1-\epsilon
                                        \quad(\alpha\sim\alpha').
                                                        \tag{DB1}
\]
Each vector uses at most \(C_\epsilon\) coordinates and each coordinate occurs in at most \(C_\epsilon\) vectors. No embedding into a prescribed Euclidean space is assumed. The condition holds, for example, on a graph of uniform subexponential growth. In that case normalize \(\zeta\mapsto\exp(-a\,d(\alpha,\zeta))\) in \(\ell^2\), taking the kernel zero on other components. At adjacent vertices ratios on the common component lie between \(e^{-a}\) and \(e^a\) before normalization and between \(e^{-2a}\) and \(e^{2a}\) afterwards. Take \(a\) small, then truncate at a uniform radius and renormalize. The tail is uniformly small by the subexponential bound, and both cardinality conditions follow by bounded degree. Rooted trees of bounded degree also admit these profiles. Use the normalized indicator of a length-\(l\) ancestor list at each vertex, continuing through a fixed extra ray attached at its component root when needed. The inner product on an edge is at least \(1-1/l\), and the descendant bounds through depth \(l\) are finite.

**Theorem DB.** Fix any positive elementary spacing. For the above orthogonal labels of bounded valence:

1. There is \(t_*>0\) such that every finite interval \([t_0,t_1]\) with \(t_1\ge t_0\ge t_*\) admits one common bounded-degree graph and isometry realizing all the positive-gap words for all steps in this interval, including arbitrary mixed compositions. Each step is reversible and positive semidefinite, has the prescribed complete cutoff, and the steps have a common support with a common positive floor on its entries. No local profiles are needed in this assertion.
2. The same conclusion holds for **every** interval \(0<t_0\le t_1<\infty\) if (DB1) holds and the heat density of the reached projection has a strictly positive lower bound on \([t_0/2,t_1/2]\). The latter holds in particular if \(\mathcal H=L^2\), or if \(\mathcal H\) is closed under taking absolute values.

The time threshold of part 1 depends on the target and the valence, and is independent of the upper endpoint \(t_1\). The graph may depend on both endpoints. The proof gives jointly valid identities on the one reached space and does not require the unobserved steps to commute.

**Geometric equivalence.** Use the whole reached eigenspaces as labels. Suppose either they have uniformly bounded multiplicity, or the following condition holds for some fixed \(l\). For every adjacent pair \(\lambda,\mu\), every nonzero \(v\in H_\lambda\) has a nonzero output at \(\mu\) after at most \(l\) successive operations \(\Pi_{\lambda'} A_p\). Then the following are equivalent.

* Some infinite set of distinct positive times has a common bounded-degree realization.
* The graph of reached energies has bounded valence.
* Every compact interval of sufficiently large positive times has such a realization.

This equivalence permits unbounded eigenspaces under the second alternative. If the hypotheses of part 2 also hold once the graph has bounded valence, a prescribed infinite time set is feasible exactly when the graph has bounded valence and the time set is contained in a compact positive interval.

For necessity, apply [DT, Section 2](degree_times.md) to a common comparison. In the first alternative span each eigenspace by at most its multiplicity many of the projected rows \(v_{x,\lambda}\). Each detects at most \(D_0^2\) immediate energies if \(D_0\) bounds the union neighborhood size. In the second alternative any one nonzero projected row at \(\lambda\) detects every neighbor within its \(l\)-step projected orbit. The possible energies there are bounded by \(D_0\sum_{j=0}^l D_0^j\), independently of multiplicities. The endpoint obstruction is DT0. Sufficiency follows from DB below.

As an example for the second alternative, take the whole first nonconstant band on a unit sphere of dimension at least two. The coordinate functions separate points, so the reached space is full by polynomial density. For a homogeneous harmonic polynomial \(H_j\) of degree \(j\), multiplication by \(x_i\) splits into a degree-\(j+1\) harmonic term and \(|x|^2\partial_iH_j/(2j+d-1)\) in \(\mathbb R^{d+1}\). This follows by applying the ordinary Euclidean Laplacian. At \(j>0\) some derivative is nonzero. Not all the upper components can vanish either, since summing the alleged identities after multiplication by \(x_i\) would give \(H_j=jH_j/(2j+d-1)\) on the sphere. Thus the graph is a ray with the one-step detection property, although multiplicities are unbounded. The preexisting sphere construction also gives finer Euclidean information. DB is a criterion for bounded degree.

## 2. A filtration that preserves all heat multipliers

Use the notation of [the single-time proof](degree.md), with \(\phi_i\) a real orthonormal eigenbasis of \(\mathcal H\) respecting the orthogonal labels. Denote by \(I\) the nonconstant modes below energy \(R\), by \(H\) their high complement in \(\mathcal H\) after removing the unit, and now by \(A_p\) the compression of multiplication to \(H\). Put \(h_{pi}=\Pi_H(f_p\phi_i)\) for \(i\in I\). The largest observed energy is fixed and \(R\) is large.

Let \(F_0\subset H\) be the span of all high modes of energy \(<2R\) and all \(\Pi_\alpha h_{pi}\). Define \(F_{k+1}\) by adjoining to \(F_k\) all high modes of energy \(<2^{k+2}R\) and the spaces
\[
             \Pi_{\alpha'} A_p (F_k\cap V_\alpha)
                           \qquad(\alpha',\alpha\in\Gamma,\ 1\le p\le m).
\]
All spaces reduce the label projections. Write
\[
      H_k=F_k\ominus F_{k-1},\quad F_{-1}=0,\qquad
      H_{k,\alpha}=H_k\cap V_\alpha .
\]
Each nonempty \(H_{k,\alpha}\) is an eigenspace portion. The initial dimension is polynomial in \(R\) by Weyl counting and bounded valence. At each stage
\[
   \dim F_{k+1}\le(1+m(D+1))\dim F_k+C(2^{k+2}R)^{d/2}.
\]
In particular \(\dim H_k\le\exp(C L_k)\) with \(L_k=1+\lceil\log R\rceil+k\), and the layers exhaust \(H\). It would not suffice here simply to add the entire eigenspace at every newly encountered energy. That could add a large multiplicity at a very distant energy. Only the projected images are adjoined. Self-adjointness shows that \(A_p\) changes the layer by at most one. Its nonzero blocks join equal or adjacent energy labels. Thus every block \((k,\alpha)\) meets at most \(D'=3(D+1)\) blocks including itself. Every heat half step acts as the scalar \(e^{-t\lambda_\alpha/2}\) on this block with
\[
                    \lambda_\alpha\ge R 2^k .
                                                        \tag{DB2}
\]
These are simultaneous statements for the entire time interval.

## 3. An initial frame with bounded block supports

We keep the head block (D4) of the [sparse lemma](degree_sparse.md), with \(H_0\) as just constructed. Put \(E:H_0\to H\) for the inclusion. To avoid confusing the layer-wise sine multiplier with a label space, denote it by \(V_s\) in this proof. The angle \(\theta_k\) increases from \(\vartheta>0\) to \(\pi/2\) in \(W\) steps. The ordinary rows before applying \(V_s\) must have Gram \(I\) and compressed products
\[
       B^p_{k\alpha,l\beta}
          =\frac{1-\cos\theta_k\cos\theta_l}{\sin\theta_k\sin\theta_l}
                                                   (A_p)_{k\alpha,l\beta}.
                                                        \tag{DB3}
\]
The factor on every nonzero block is in \([1,1+\epsilon]\) for any given small \(\epsilon>0\) by taking \(W\) large after \(\vartheta\). The main new requirement is that every ordinary row use at most a fixed number of blocks \(H_{k,\alpha}\).

For part 2 of DB choose the radius \(c>0\) of a ball inside \(\mathcal C=\operatorname{conv} f(M)\), and use \(\delta\) from (D18) in the single-time proof. Combine (DB1) with the unit vectors \(w_0(k)\) on consecutive layers from Section 2 of the sparse lemma, making adjacent inner products at least \(1-\epsilon\). Use the product vectors
\[
                            v(k,\alpha)=w_0(k)\otimes w(\alpha).
\]
Each coordinate is present on a bounded number of blocks spanning a bounded interval of layers. For each such coordinate use a finite cubature on their direct sum as in (D2). Scale its rows on block \((k,\alpha)\) by \(\sqrt{1-\delta}\) times that coordinate of \(v(k,\alpha)\), assigning the tuple \(f(y)/(1-\delta)\) at each cubature point \(y\). The ordinary Gram cost is \((1-\delta)I\). The weighted Gram is \(A_p\) blockwise multiplied by the inner products of the corresponding \(v\)'s. On the diagonal blocks it is exact. On each adjacent off-diagonal block the norm of the discrepancy from (DB3) is at most \(3\epsilon\|f_p\|_\infty\).

For every pair and probe diagonalize its symmetric discrepancy on the union of the two blocks, as in the sparse lemma. Give each orthonormal eigenvector squared weight \(\delta/(4mD')\), using diagonal tuple equal to the eigenvalue divided by this weight on the indicated axis. Taking \(\epsilon\) sufficiently small puts all these values in the ball of radius \(c\). The total additional ordinary Gram is scalar on each block and costs at most \(\delta/4\). All tuples are in \((1+2\delta)\mathcal C\) for \(0<\delta<1/8\).

For part 1 no approximation is required. Fix the angle width so the factor in (DB3) is at most two. For each unordered pair of interacting blocks, including a single block on its own, diagonalize the entire corresponding symmetric contribution of \(B^p\). For a distinct pair use zero diagonal blocks. Give the eigenvectors squared weight \(1/(4mD')\). The weighted Gram is exactly (DB3) and the ordinary Gram costs at most \(1/4\) per block. Every assigned tuple has norm at most
\[
                  C_*=8mD'\max_p\|f_p\|_\infty .
                                                        \tag{DB4}
\]
This bound is independent of the small head angle and the time interval. The larger range of admissible conditional labels needed here will be supplied in Section 5 below.

In both cases the remaining ordinary Gram has a fixed positive scalar margin on each block. The initial rows have bounded block supports and bounded layer spans. The number at first layer \(k\) is at most \(\exp(C L_k)\) by the layer dimension bound, bounded incidence and the quadratic cubature count. A bounded number of very large multiplicities in one row is harmless in this estimate. None of the diagonalizations here requires an inverse of a nearly dependent label family.

## 4. A single sparse solver for the interval

In Sections 3–7 of the [sparse lemma](degree_sparse.md), use each nonempty \(H_{k,\alpha}\) as a separate block for the dictionary and for the raw coordinate decomposition. Keep \(k\) as the numerical layer for all counting and attenuation estimates. Normalize components of every initial row on each of its finitely many blocks and include the raw and two-coordinate seeds **within each block**. The letters from \((k,\alpha)\) to \((l,\beta)\) are now just the identity where applicable and the contractions
\[
           C_0^{-1}\Pi_{l,\beta} A_p|_{H_{k,\alpha}},\qquad
                     0\le p\le m,\quad A_0=I
\]
with \(C_0\ge1+\max_p\|f_p\|_\infty\). There are at most \((m+1)D'+1\) choices per block. The heat action on the input block is scalar, so the required letters for \(A_p K_{t/2}\) are these **same** matrices times the scalars \(C_0e^{-t\lambda_\alpha/2}\). Each scalar is bounded by \(C_0e^{-t_0R2^k/2}\). The continuum of times adds no letters.

The two successive word blocks in (D6) range over a bounded number of choices at each step, with layer changes at most one. The total number of possible starts in the range of allowed layers is at most exponential in \(L_k\), by the bound on the dimension and hence the count of nonempty blocks in each layer. The raw partition trees can use the same depth \(a_k\) and branching constant as in that proof because each individual block has dimension at most \(\dim H_k\). Appending identity letters for two blocks reduces each dictionary vector to raw vectors **inside its own block**. The ordinary Gram fill of Section 4 there is performed separately within each block after adding the dictionary rows with total norm cost smaller than the available scalar margin divided by \(2(1+\dim H_k)\). In particular the two-coordinate fill rows are among the possible seeds already listed.

Use all the resulting directed expressions (D8) as formal terms, retaining their slots even if their scalar coefficients happen to cancel at some times. The counts, occurrences, source and target copies in (D10)–(D11) are independent of time. The two alternating decomposition trees for each transpose error are likewise fixed. All final terminal raw requests can keep zero totals as well as nonzero totals on the same lists. Thus the final paths, stars and diagonal sites in Section 7 of the sparse lemma can be fixed once and for all. Its Hermitian balance identity holds for each time by the Gram identities. The entries are finite linear combinations of the scalar heat factors at each row. The size estimate (D12) uses (DB2) with \(s=t_0/2\), uniformly over \(t\). We obtain common \(Q,D_p,J\) and signed symmetric operators \(S_t\) with
\[
 \begin{split}
    S_t Q&=Q K_{t/2}|_H,\qquad
    S_t D_p Q=Q K_{t/2}|_H A_p,\qquad S_t J=Q K_{t/2}|_H E,\\
    \sup_t\|S_t\|&\le e^{-t_0 R/4}.
 \end{split}
\]
Their **union** support has row counts polynomial in \(R\), including at the head. These statements follow from the copied-row construction with the one fixed collection of paths. A separate sparse solution for each \(t\) would not imply the union bound.

## 5. Conditional laws and the common stochastic step

For part 2 use Sections 2–5 of [the single-time theorem](degree.md) directly with the new frame and the minimum smooth projected heat density on the given interval of half times. The absolute convergence of the reached heat expansion at positive time follows from the polynomial count and eigenfunction estimates inherited from the full manifold. If the reached space is closed under absolute values, its orthogonal projection \(\Pi\) is positive. Indeed for \(u\ge0\), pairing \(\Pi u\) with its negative part, a member of the space, shows that this negative part vanishes. Since \(\Pi e=e\), the full heat lower bound implies \(K_s\Pi u\ge c_*\int u\) throughout the specified interval of half times. The projected kernel is continuous by uniform summability, giving the claimed kernel lower bound. This is also the positivity condition used in [SG](../dimensions_20261227/spectral_graph.md).

For part 1 choose \(r>4\) large enough that \(r\mathcal C\) contains the closed ball of radius \(C_*+1\) and \(4\mathcal C\) in its interior. Replace the two-point variable \(\alpha\) of (D16)–(D22) by the following law independent of all other variables:
\[
     \mathbb P(\alpha=r)=\frac{7/8}{r^3-1/8},\qquad
     \mathbb P(\alpha=1/2)=1-\mathbb P(\alpha=r).
\]
It satisfies \(\mathbb E\alpha^3=1\), \(1/4<t'=\mathbb E\alpha^2<1\) by the strict power-mean inequality. Use \(\sigma^2=1-t'\) and \(Y_i=\alpha\phi_i+\sigma V_i\), with the same independent noise variables \(V_i\) as in (D16). The event defining the nonnegative weights \(W_l\) in (D20) now uses \(\alpha=r\) and the vanishing of the observed \(V_p\). Its probability is strictly positive and independent of \(R\). Choose the finite averaged evaluations \(a_l\) as there with convex hull containing the ball of radius \(C_*\), the set \((t')^{-1}\mathcal C\) and a ball about zero. This is possible by the strict inclusion in \(r\mathcal C\).

The head construction (D19)–(D22) uses only centering of the low eigenfunctions, the second and third moments of \(\alpha\), and that enlarged conditional convex hull. In particular the truncated high functions are orthogonal to the low functions, the correction \(F\) uses the same \(\sigma^{-3}\) factor and \(t'B\) in the covariance restoration is split using \(f(y)/t'\). Hence all moment identities and polynomial bounds for the extra labels remain valid. The low labels now have \(|Y_i|\le(r+2)\|\phi_i\|_\infty\). Choose \(t_*\) large enough that
\[
      (r+2)^2\sum_{i\ge1}e^{-t_*\lambda_i/2}
                                  \|\phi_i\|_\infty^2<1/2 .
\]
The low sum with the constant in (D23) is then uniformly above \(1/2\) for every such \(t_0\) and every finite upper endpoint. This choice is independent of the auxiliary spectral cutoff and the small angle and head-mass choices still to be made. The bound (DB4) used to choose \(r\) requires only that the angle width eventually be sufficiently large.

For both parts choose the common quotient motion of [the single-time proof](degree.md) on the **union** support of Section 4 above. Use \(9\xi<e^{-t_1\Lambda/2}\) in the complementary norm estimate. Conditional probabilities, head fractions and the analysis isometry are independent of time. The extra contribution in (D23) is at most \(R^C e^{-t_0R/4}\), uniformly in the interval. Choose a single large finite \(R\) to obtain strict positivity, a common probability floor on all allowed pairs and the complementary spectral estimates. As in that proof the half steps satisfy the full propagated multiplication identity on the reached space because every \(h_{pi}\) belongs to \(H_0\). Squaring the half steps gives all the required positive semidefinite transitions with the same support. Iteration using their common isometry proves the mixed records. This proves DB. \(\square\)

The argument does not turn an arbitrary algebraically sparse family with nonorthogonal rows into bounded-valence orthogonal label spaces. In the full generality of growing multiplicities it is the joint scalar compatibility test of [DT](degree_times.md) that gives necessity and sufficiency. The block theorem supplies an explicit route needing neither hidden spectral tests nor a prior assignment of any graph of microscopic sites.
