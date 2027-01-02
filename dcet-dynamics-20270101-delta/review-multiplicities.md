# Symmetric rank counts and the whole geodesic frequency sumset

Use the mixed-time concentration assumptions and notation of [cyclic cuts](multiplicities.md). At arbitrary multiplicity a symmetric count of transition ranks costs only \(m+1\) jumps for \(m\) marks. For a separating band on a closed connected Riemannian manifold, this bounds the **entire \(m\)-fold additive sumset** of the frequencies heard on any one geodesic, jointly across all measured functions. The constant is the actual jump-ball bound, with no unspecified factor from the geometry.

## 1. Check of the cyclic estimates

I checked (M2), (M4) and (M7).

* In (M3) the contraction pairing the odd and even Hilbert–Schmidt tensors uses only a permutation and a single projection, even when the odd or even operators are skew. Squaring the real scalar traces gives the ordinary tensor power formula without a transpose on the second copy. An eigenvector of either extreme sign works after taking the even power. The first-cut mass estimate only requires the common stationary probability, since each expansion consists of genuine forward lists. Thus \(2k-1\) cuts and \(2k-2\) intervening costs give \(V(m+1)\).
* In (M6) vectorize the \(A_i\) in the real output tensor input. The tested operator applies by left multiplication in the output and acts separately on each input matrix block. The resulting quadratic form is \(\sum_{\alpha,i,j}|\operatorname{tr}(A_i^* B_\alpha A_j)|^2\), as required by Parseval in the adjoint-closed product span. This gives the slightly stronger \(V(2m+1)\) version.
* For (M7), the maximum-volume entry basis gives \(\|C_l\|\le1\) by replacement of a single determinant row. The column with components \(X_l,Y_l\) has squared norm \(2t\), and the symmetric reconstruction has the factor \(1/2\). The reversed array admits the same compression by swapping \(X_l,Y_l\) because real transposition exchanges their scalar Gram entries. The resulting two bounds are both \(t\), which is what alternating cuts require.

I also checked the hybrid-space step of [descent](descent.md). The pulled-back \(L^2(X)\) reduces both operator families. Compression to the hybrid space preserves its action, including its products on the unit. Finite neighbors of finitely many original low labels ensure that the lower energy of any low-to-high coupling escapes every fixed bound. In the frame case the blank on the high labels has the extra Gram projection, commuting with the heat diagonal. The low kernel and quadrature live downstairs, so discarding the other low eigenspaces does not remove terms from that kernel. This check uses the stated positive implementation from the earlier construction. I have not independently recomputed the examples involving non-product metrics.

## 2. A symmetric rank matrix

Let \(b_\lambda=\dim H_\lambda\), and use the real short spectral word spaces \(\mathcal W_m\). Define
\[
 r_{\mu\lambda}(m)=\max_{A\in\mathcal W_m}
                       \operatorname{rank}(P_\mu A P_\lambda),
 \qquad
 R_m(\mu,\lambda)=\frac{r_{\mu\lambda}(m)}
                            {\sqrt{b_\mu b_\lambda}} .
\]
The same maximum holds after complexification. Any minor nonzero at complex coefficients in a finite generating list is a nonzero polynomial, so is also nonzero at some real coefficients.

**Theorem RM.** On the counting space of energies,
\[
                         \|R_m\|\le V(m+1).                       \tag{RM1}
\]
In particular for every finite energy window \(J\),
\[
          \sum_{\lambda,\mu\in J} r_{\mu\lambda}(m)
                       \le V(m+1)\sum_{\lambda\in J} b_\lambda .   \tag{RM2}
\]
The averaging in (RM2) is over both endpoints. The proof adapts the [small-power gauge argument](sumrank.md) to nonsquare transitions, using minors in the two directions at once.

### 2.1. Exact lists on a finite set of energies

Every single mark acts with finite spectral support from each fixed energy. Otherwise arbitrarily many independent maps \(P_\mu M_a P_\lambda\) with a common input violate (M4). Thus for finitely many starting energies every bounded-depth list has only finitely many intermediate energies. On a finite energy set any spectral projection can be implemented exactly by a signed sum of individual measured positive steps, since the functions \(s\mapsto e^{-s\lambda}\) on the measured interval are linearly independent. The interpolation acts diagonally and never enlarges support.

Every vector in each energy is exactly preparable by a finite signed combination of measured words on \(1\). Indeed algebraic words from \(1\) have finite spectral support. Projection of their dense span onto a given energy spans that whole finite-dimensional space, and interpolation implements the projection separately on each word. A terminal step on the right fixes \(1\), and the projection step on the left provides positive padding.

Fix \(J\). Choose a maximizing real block \(T_{\mu\lambda}:H_\lambda\to H_\mu\) for each pair in \(J\), taking the adjoint on the reversed pair and the identity on the diagonal. Implement each block by signed lists of length at most \(m+1\), beginning and ending in a step. The initial and final energy projections are already present in each spectral summand after restriction to the two energies. Interpolate so that the action is exact on \(\bigoplus_{\lambda\in J}H_\lambda\), including zero on all wrong inputs there. Consequently the outputs stay in this finite space under arbitrarily long concatenations. No claim of exact interpolation on the full infinite space is required.

### 2.2. Counting significant products

For a string \(\omega=(\lambda_0,\ldots,\lambda_k)\) in \(J\), let
\[
          T_\omega=T_{\lambda_k\lambda_{k-1}}\cdots
                                      T_{\lambda_1\lambda_0}.
\]
For each fixed \(a>0\),
\[
   \#\{\omega:\|T_\omega\|\ge e^{-ak}\}
               \le \exp(o(k))V(m+1)^k .                           \tag{RM3}
\]
Indeed fix a pair of orthonormal basis labels at the two endpoints and prepare the corresponding vectors depending on the endpoint energies, assigning zero to a missing label. Form a matrix indexed by two strings of energies. For odd transition positions take the entire block, with both energy labels, from the row string. For even positions take it from the column string. At either end take the prepared vector from the string opposite the adjacent transition. Every mismatch of any vertex label gives zero on the continuum by exact interpolation. The matrix is diagonal with the corresponding matrix entry of \(T_\omega\) on its diagonal.

Cut every seam between blocks and both endpoint preparations in the hidden expansion. Fixed cut sites separate row and column factors, with at most \(m+1\) jumps between consecutive cuts. Keeping the first cut in a set of mass \(1-e^{-Ak}\) gives rank at most \(\exp(o(k))V(m+1)^k\) and error at most \(C^k e^{-Ak}\) in operator norm by stationarity. The finite lists and \(J\) are fixed before choosing \(A\). Some matrix entry has size at least \(\|T_\omega\|/\max_{\lambda\in J}b_\lambda\). Choose \(A\) large and sum the singular-value counts over the fixed finite set of endpoint label pairs. This proves (RM3).

### 2.3. Pairing reciprocal minors

For \(q>0\) let
\[
         \rho_q=\limsup_{k\to\infty}
               \left(\sum_{\omega\in J^{k+1}}\|T_\omega\|^q\right)^{1/k}.
\]
By (RM3) and the complementary trivial bound,
\(\rho_q\le\max\{V(m+1) C^q,|J|e^{-aq}\}\) with \(C\ge1\) bounding the individual norms. Taking \(a\) sufficiently large for each fixed \(q\) gives \(\limsup_{q\downarrow0}\rho_q\le V(m+1)\).

Choose \(t>\rho_q\) and on each \(H_\lambda\) put
\[
  g_\lambda(x)=\sum_{k\ge0} t^{-k}
                 \sum_{\omega:\lambda_0=\lambda,\ |\omega|=k}
                              \|T_\omega x\|^q ,
\]
where length counts edges and the empty product is the identity. These continuous homogeneous functions of degree \(q\) dominate \(\|x\|^q\) and satisfy
\[
            \sum_\mu g_\mu(T_{\mu\lambda}x)\le t g_\lambda(x).
\]
Choose a basis \(x_{\lambda j}\) of maximal absolute determinant inside \(g_\lambda\le1\), with column matrix \(S_\lambda\) in orthonormal coordinates. Replacing a column proves \(g_\lambda(y)\ge\|S_\lambda^{-1}y\|_\infty^q\). Set \(d_{\mu\lambda}=\sum_j g_\mu(T_{\mu\lambda}x_{\lambda j})\), so \(\sum_\mu d_{\mu\lambda}\le t b_\lambda\).

For an edge of rank \(r>0\) put \(A=S_\mu^{-1}T_{\mu\lambda}S_\lambda\) and \(B=S_\lambda^{-1}T_{\mu\lambda}^* S_\mu\). The trace of the \(r\)-th exterior power of \(BA\) equals the product of the \(r\) positive squared singular values of \(T_{\mu\lambda}\), independent of the bases. By Cauchy–Binet some pair of reciprocal \(r\)-minors of \(A,B\) has product of absolute values at least a fixed \(c_{\mu\lambda}>0\). Each minor is bounded by \(r!\) times the product of its column sup norms. The arithmetic–geometric mean inequality over the selected columns therefore gives
\[
       d_{\mu\lambda}d_{\lambda\mu}
               \ge r^2\big(c_{\mu\lambda}/(r!)^2\big)^{q/r}.
\]
For the diagonal, \(d_{\lambda\lambda}=b_\lambda\). For nonnegative numbers \(w_\lambda\), pair opposite terms to obtain
\[
  t\sum_\lambda b_\lambda w_\lambda^2
     \ge\sum_{\lambda,\mu}w_\lambda^2 d_{\mu\lambda}
     \ge\sum_{\lambda,\mu}w_\lambda w_\mu
                               \sqrt{d_{\mu\lambda}d_{\lambda\mu}} .
\]
Let \(t=\rho_q+q\) and \(q\downarrow0\). The finite window was arbitrary, and an entrywise nonnegative symmetric matrix bounds its absolute quadratic forms by those on absolute values. This proves (RM1). Taking all \(w_\lambda=1\) gives (RM2).

## 3. The additive frequency set of every geodesic

Suppose \(L\) is the nonnegative Laplace–Beltrami operator on a closed connected smooth manifold of dimension \(d\), and the reached space is the full \(L^2\), as for a separating band. For a complete affinely parametrized geodesic \(\gamma\), let \(S_\gamma\) be the union of the real frequencies in the restrictions of the measured marks, including zero from the blank. Let \(mS\) denote sums of \(m\) elements of \(S\), with repetitions allowed.

**Theorem RG.** The restrictions are finite trigonometric sums, and simultaneously for every geodesic and every positive integer \(m\),
\[
                         |m S_\gamma|\le V(m+1).                   \tag{RG1}
\]
In particular the rational rank of \(S_\gamma\) is at most the placement dimension \(n\). Taking \(r\) rationally independent frequencies gives at least \(\binom{m+r}{r}\) sums using the blank. The estimate counts distinct frequencies including both signs. It detects sums even if their coefficients cancel in a particular pointwise product.

### 3.1. Filtered blocks and arbitrary translates

Use the argument of [SV, §§2–5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/lead_spanning.md) with a cutoff on **both** sides. Let \(G^t\) be the kinetic geodesic flow and \(F_i(x,\xi)=f_i(x)\). Take any finite complex linear combination \(g\) of products of at most \(m\) functions \(F_i\circ G^u\), with arbitrary real \(u\) independently in each factor. Its operator \(A_h\) replaces each factor by
\[
          B_{i,u}(h)=e^{iu h L/2}M_{f_i}e^{-iu h L/2}
\]
in the indicated order. Write \(A_h(t)=e^{it h L/2} A_h e^{-it h L/2}\). These conjugations are a proof device on the continuum. No extra measured time is required.

Set \(J_h=\{\lambda:\lambda\le h^{-2}\}\), \(E_h=\sum_{\lambda\in J_h}P_\lambda\). For an arbitrary finite real time list \(t_1,\ldots,t_N\) let
\[
       Q_h=\big(E_h A_h(t_i+t_j) E_h\big)_{i,j=1}^N .
\]
For each pair \((\mu,\lambda)\), its block is a rank-one numerical time matrix tensored with \(P_\mu A_h P_\lambda\). The latter belongs to the complexified spectral word space of depth \(m\) by insertion of spectral projections, a finite expansion on each input by §2.1. Therefore
\[
 \operatorname{rank} Q_h
    \le\sum_{\mu,\lambda\in J_h} r_{\mu\lambda}(m)
    \le V(m+1)\operatorname{rank} E_h .                           \tag{RG2}
\]
This bound has no multiplicity factor or dependence on \(N\).

### 3.2. Keeping the phase-volume constant

Write \(\mathcal B=\{(x,\xi):|\xi|_{x}<1\}\) for the unit cotangent ball bundle with canonical phase volume \(dz\). The needed packet bound is
\[
   \int_{\mathcal B}\operatorname{rank}
         [\,g(G^{t_i+t_j}z)\,]_{ij}\,dz
        \le\liminf_{h\downarrow0}(2\pi h)^d\operatorname{rank}Q_h
        \le V(m+1)|\mathcal B| .                                 \tag{RG3}
\]
The last step is the ordinary Weyl law. Here are details of the first inequality to keep the exact constant.

Cover all but arbitrarily small base volume by finitely many disjoint coordinate boxes with compact closures in charts. This is possible by assigning the base measurably to finitely many charts, keeping disjoint compact subsets of the pieces with small total loss, and using fine grids in disjoint neighborhoods. On each box conjugate the density to Lebesgue measure by its square root. Use spatial cubes \(x_\nu+[0,b]^d\) with \(b=\sqrt h\) and frequencies \(\xi_l=2\pi b l\) for \(l\in\mathbb Z^d\), keeping centers with \(|\xi_l|_{x_\nu}<1-\eta\). Use packets
\[
  w_{\nu l}(x)=b^{-d/2}\psi((x-x_\nu)/b)
                            e^{i\xi_l\cdot(x-x_\nu)/h},
\]
with smooth compactly supported \(\psi\) in the open unit cube, \(0\le\psi\le1\), \(\|\psi\|_2^2>1-\eta\). Their Bessel bound is one by Fourier orthogonality before multiplication by the cutoff and disjointness between cubes.

On each packet times a unit numerical vector, \(Q_h\) acts to \(o(1)\) in norm as the phase matrix in (RG3) at the center. The fixed-time conjugate calculation of [SV §3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/lead_spanning.md) applies on each chart, with the packet concentrated to \(O(\sqrt h)\) in position and semiclassical momentum. The density conjugation preserves the principal symbol. Products follow by telescoping since each factor has bounded norm and sends the original packet to its scalar multiple up to \(o(1)\). Both endpoint cutoffs retain the packet up to \(o(1)\) by the uniform energy margin and the spectral theorem. Errors are uniform on the compact chart and momentum sets for each fixed test.

For each singular value of the numerical matrix greater than \(\delta>0\), tensor its left singular vector with the packet. This has distance \(o(1)/\delta\) from the range of \(Q_h\), using the corresponding right singular vector. These tests together have Bessel bound one by orthonormality at each packet. The sum of their squared projection norms is at most \(\operatorname{rank} Q_h\). Each center has phase cell volume \((2\pi h)^d\). Lower Riemann approximation of the count above the open threshold gives the first inequality of (RG3) on the chosen boxes and inner energy region with factor \(1-\eta\). Let \(\delta\downarrow0\), remove the volume losses and let \(\eta\downarrow0\). No uniform error bound for growing time lists is used.

### 3.3. Counting the union over products

Take nested finite time lists exhausting the rationals in (RG3). The limiting rank is the dimension of the translates of \(t\mapsto g(G^t z)\), by continuity and finite evaluation tests. When finite, this is exactly the number of distinct frequencies in a finite trigonometric expansion. Indeed on the finite-dimensional translate space the translation group acts continuously by isometries in the supremum norm. Continuity follows by using finitely many evaluations to detect vectors. Averaging an inner product over its compact closure and diagonalizing gives the assertion.

At \(m=1\) the integral estimate makes all measured signals trigonometric almost everywhere. For fixed \(m\), enumerate products of at most \(m\) rational translates of marks. For a finite initial collection a generic linear combination has exactly the union of their frequencies on almost every such trajectory. For each trajectory the bad coefficients lie in finitely many proper hyperplanes. Fubini applies because translate ranks of a single signal and of the joint span are measurable by rational evaluations. Apply (RG3) and monotone convergence in time lists to one good combination, then increase the collection. The resulting union is \(mS_\gamma\). Indeed the rational translates of each measured trigonometric sum span each individual exponential occurring in it by linear independence and continuity. Their products therefore span every exponential of an \(m\)-term sum of measured frequencies. The reverse inclusion follows by expansion. Thus
\[
             \int_{\mathcal B}|mS_{\gamma_z}|\,dz
                           \le V(m+1)|\mathcal B| .                \tag{RG4}
\]

### 3.4. From the average to every geodesic

At \(m=1\), each signal has a finite expansion on almost every geodesic throughout phase space by scaling velocities. The promotion argument of [SV §5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/lead_spanning.md) gives finite expansions on all complete geodesics. The following further step preserves the exact integer from (RG4) for the **joint sumset**.

Take the countable family of all products of at most \(m\) ordinary time derivatives of measured signals, including derivatives of order zero. Along each geodesic their complex linear span equals the span of the individual exponentials of \(mS_\gamma\), since derivatives isolate each original exponential by Vandermonde inversion. For each member of the family take its row of derivatives at zero, of orders \(0,1,\ldots\). The joint matrix has rank precisely \(|mS_\gamma|\), again by Vandermonde. Every entry is polynomial in the initial velocity at a fixed base point since geodesic differentiation preserves fiber-polynomial functions.

Put \(K=V(m+1)\). By (RG4) the set of phase points where this rank is at most \(K\) has positive measure. Fubini and polynomial vanishing of all \((K+1)\)-minors give a positive-volume set of base points where the bound holds for every velocity. Every geodesic meeting that set has the bound, since translation preserves its frequency set. From any base point \(x\), the map \(\exp_x\) is onto by compactness and connectedness. The inverse image of the indicated base set has positive measure because a smooth map between equal dimensions sends null sets to null sets on countably many compact charts. Thus at \(x\) the same polynomial minors vanish for a positive-measure set of velocities and hence identically. This proves (RG1) everywhere.

The semiclassical parameter enters only a rank test on the fixed continuum. The microscopic spacing, measured steps and jump cap are unchanged. A proper reached subspace need not permit the unit Bessel constant and full phase-volume comparison above, so (RG1) is asserted here for full reach.
