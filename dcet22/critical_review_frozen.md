# KRF. Independent review of the frozen coordinate theorem

**Verdict.** [RFQ](route_frozen.md) passes, including the transition between the two Fourier stages, the first-adjoint exception, and the arithmetic extension for a real positive definite quadratic form possessing the specified rational direction. For the single-step first square four-torus band the 15-coordinate model gives \(s_j\le C j^{-1/4}/\log(2+j)\), simultaneously in the Lorentz classes \(S_{4,q}\) for all \(q>1\). This is an approximation-ideal result at the current upper dimension. The obstruction at \(q=1\) concerns the family of coordinate errors together. It gives no exclusion of a smaller placement dimension for mere compactness or a lower bound on each individual singular value.

## 1. Growth of the state graph

The layer variable \(l\) in the Hermitian solver differs from the update count \(b\) of an underlying history. For every positive depth one takes the signed copies of the reachable states with \(b\le l\), including the origins required by the first reversal. The shift on states is injective for a fixed input letter since the preceding velocity is the output velocity minus that letter and \(b\) decreases by one on inversion. Thus the number of neighbors in either direction is uniformly bounded. The first adjoint can be handled as a bounded list of exceptions, with each endpoint a bounded distance from the origin of its own offset graph.

For a path \(g_0,\ldots,g_h\) in one offset graph write \(c_1(b)=\min(b,L_1)\), \(c_j(b)=b\) for \(j=2,3,4\). The increment of \(T_j\) along edge \(i\) is the product of \(\Delta c_j\) and the \(j\)-th velocity at the lower endpoint in \(b\). The latter velocity differs from that at \(g_0\) by \(O(1+i)\) on forward and reverse edges. After subtracting \(v_j(g_0)(c_j(b_h)-c_j(b_0))\) the remaining sum is \(O(h^2)\), uniformly even for paths crossing the freeze position many times. At a specified final \(b,v\) the four central coordinates thus have \(O((1+h)^8)\) choices. The remaining labels give exponent \(13\) on the whole ball and \(9\) on a fixed-velocity fiber. Globally the first central width is \(O(L_1^2)\) because ordinary forward histories visit each value \(0,\ldots,L_1-1\) at most once. The other widths are \(O(L^2)\), so each velocity occurs at most \(C L^7 L_1^2\) times in the sector. There is no need to bound the number of histories producing one state.

Apply [EF](placement_fibers.md) to this **single** finite graph for all solver depths. Its constants only use the common polynomial growth bounds. The choice \(\gamma=0.901>9/10\) gives both the uniform edge bound and the stronger early-stage position bound by the distance from the origin. The radius exponent is
\[
              \eta=(7\cdot2.30+2\cdot1.15)/10=1.84.
\]
The EF map for each offset can be translated by its value at that origin. Distinct offset copies of a state may then share an address. There are only finitely many offsets, and every first-adjoint exception still joins positions at bounded distance.

## 2. Two Fourier stages

The first ten-dimensional rectangular grid has side \(O(R^{1.025/10})\). Its mesh starts at \(D_1\asymp R^{1.15\cdot0.901}\). Thus its routing time, even with the logarithm in [RM](route_mesh.md), has exponent \(1.13865<1.15\). All first-coordinate transforms are parallel. The first stage need not resolve the coordinates of the outer three-dimensional frequency cube. Conversely the factorization convention \(F_l=U_l F_{l+1}\) requires that the part of the Fourier transform still to be applied at the end of the first stage is the identity in \(q_1\) tensored with the outer transform. The tensor product ordering gives precisely this identity, including the endpoint returned slot order.

For the expansion, the first offsets are \(D_1 z_i\) up to the outer translation, with \(0\le(z_i)_j<N_1\). At elapsed expansion time \(u\), rounding down the product of \(z_i\) with \(D_1+u/N_1\) gives coordinate jumps of at most one. Two distinct inner slots differ in one coordinate by at least the current mesh minus one. Since \(N_1D_1=o(L_1)\), its slope \(1/N_1\) dominates any fixed multiple of \(L_1^{\gamma-1}\) at large \(R\). This and the initial large fixed prefactor of \(D_1\) dominate the state scatter by
\[
          (1+L_1+u)^\gamma\le (1+L_1)^\gamma(1+u/(1+L_1)).
\]
The expansion finishes at exponent at most \(\eta+1.025/10=1.9425<2.30\). The outer operations have total routing exponent \(\eta+4\cdot1.025/10=2.25<2.30\). Meeting operations move whole inner boxes with identical internal slot order. Disjoint unit lattice edges with integer endpoints and disjoint endpoint sets have sup distance at least one. Thus the moving outer boxes, including scatter, can overlap only within a single matched pair. At fixed physical location and fixed offset, the remaining velocity coordinate and the EF label together distinguish the state. At most two slot choices remain. During the first stage the same argument uses inner pairs instead. At the terminal layer all slots are separated even before specifying the velocity, so the raw \(q\) decoding by \(z\) is valid.

## 3. Heat and normalization on the unresolved slots

For a history of length \(b\), direct expansion of \(Q(q+v_i)\) gives (RFQ5), with the omitted part in the first coordinate equal to \(2c_1q_1\sum_{i=L_1}^{b-1}(v_i)_1\). The sign in (RFQ7) is negative since this omitted contribution has not entered \(T'_1\). With the maximum in the definition of \(B_g(q_1)\) taken over histories of that same state and origin, the normalized raw amplitude is
\[
       w_\omega(q+\zeta)\,
           \exp\big(-\min_{w\to g}D_w(q)+d_R(b)\big)
\]
before masking. The individual histories satisfy [RL6](route_long.md), so taking this maximum does not lose suppression. The maximizing history can depend on \(q_1\), since all the unaccounted history cost is a function of \(q_1\) alone. Its existence is enough separately on each slice. Appending a letter gives the upper bound on the direct coefficient since \(d_R(b+1)-d_R(b)\ge\rho_R\), with the stronger \(c_0R^2+\rho_R\) at zero. A fixed state appearing after the first reversal keeps exactly the same raw function at every later admitted depth.

The last layer acting nontrivially on the first frequency is below \(L_1\). For any direct transition at that layer, \(b+1\le L_1\) and both \(B_g\) and \(B_{g'}\) are independent of the raw first frequency. Thus the corresponding adjoint term also crosses the change of basis as a scalar. At and after \(L_1\), the diagonal functions of \(q_1\) commute with every remaining slot matrix. The calculation giving the orthogonal projection in (RL9) applies on each slice and the norm bound is uniform there. No norm of the unnormalized maxima by themselves is used. In particular an \(X\) connecting to an origin incurs only the fixed polynomial cost of the first two layers and the strong Gaussian factor from its degree-zero endpoint. Later reversals keep the same two states and their masks. This verifies the input assumptions of the terminal and low-frequency estimates (RL10).

For the internal mask correction, a fixed shift, frequency \(p'\) and state leave one raw slot \(q_0=p'-v-s'\). Before synthesis the additional diagonal factor is its scalar value at \((q_0)_1\), preserving the single-slot form of (RL13). Equation (RL14) uses the same state at two depths with the same normalization and holds also as the first synthesis finishes. The adjoint corrections therefore telescope to the one terminal raw slot. The displacement check at each such correction uses only consecutive slot positions with identical state. The weighted simplex estimates and carrier of [RL §§4–7](route_long.md) apply by the bounds
\[
             A=2.4<\beta=2.5,\qquad
             1.025(\beta-1)=1.5375<2.
\]
One may take \(\lambda=1.75\) in the plateau comparison since \(1.5<1.75<2/1.025\). The Gram sums over positive depths are unchanged because still \(F_l^*F_l=I\) and each raw slot sees only one input. This justifies using the earlier [review of RM and RL](critical_review_route.md).

At a fixed positive half-time, square the completed stochastic half-step. Its complementary norm is strictly below the required half threshold, so even negative hidden eigenvalues cannot create a full-step spectral endpoint. This leaves all original mixed observations at positive integer waits and the entire prescribed cutoff intact. The principal labels use the unchanged wide windows, for which the profile tail is \(O(1/(N\log N))\) outside frequency radius \(N\). Removing \(O(N^4)\) input directions yields (RFQ1). The corresponding Lorentz sum at \(q>1\) is bounded by a constant times \(\sum_{j\ge2}1/(j\log^q j)\).

## 4. Arithmetic condition and dimensions beyond four

The arithmetic extension in RFQ §6 can be checked directly. Let \(C\) be an integral unimodular matrix with first column \(w\), and \(B\) integral unimodular with first row the transpose of a primitive integral vector proportional to \(Aw\). Treat the integral coordinates of the velocity for updating \(T\) as \(C^{-1}v\), and those of the raw Fourier slots as \(Bq\). Then the omitted tail of \(2q^\top A C T\) is a constant times \((Bq)_1\sum_{i\ge L_1}(C^{-1}v_i)_1\). It is a scalar on the prescribed slice. All other terms are evaluated by retaining the corresponding \(T\)'s. The two integer changes need not agree. Each changes bounded increments by fixed factors, and the moving raw origin in the cyclic root reversal is the original shift expressed in the \(B\)-coordinates. Thus the actual Schur compression, heat walk bounds and conditional angular products are unaffected.

The same calculation works in dimension \(d\) on a lattice of dimension \(3d+3\) with one rational direction as above and \(k=2d+2\) auxiliary axes whenever \(d<7\). Here the generic state-fiber exponent is \(2d+1\), and after one freeze the final sector size above a velocity is \(O(L^{2d-1}L_1^2)\). For \(2\le d\le6\) take \(a>1\) sufficiently close to one, \(t_1>a\) sufficiently close to one, and
\[
      \frac{2d+1}{2d+2}<\gamma<1,\qquad
      \gamma t_1+\frac a{2d+2}<t_1,\qquad
              \frac{2t_1+ad}{3}<t<3 .
\]
Choose \(\gamma\) just above its lower endpoint. The final inequality is possible since \(2+d<9\), and it is equivalent to \(((2d-1)t+2t_1+ad)/(2d+2)<t\). This is the exact second-stage routing condition. Choosing \(a\) close enough to one also ensures \(a(t-1)<2\), so the remaining exponents \(A,\beta,\lambda\) exist as in RL. The spatial powers, numerator \(1/(N\log N)\) and rank \(O(N^d)\) now give singular values \(O(j^{-1/d}/\log(2+j))\) on this same dimension-\(3d+3\) lattice. At \(d=1\) the conclusion already follows from RL. The stricter inequality \(d<7\) is only a limit of this single-freeze parameter choice. It is not a dimensional impossibility result.
