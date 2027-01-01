# Positive entropy detected by one real function

Let \(T:M\to M\) be any smooth self-map of a closed Riemannian \(d\)-manifold, \(d\ge1\). Smooth means \(C^\infty\). We allow critical points, wandering open sets and non-surjectivity. Write \(\rho\) for distance and \(h=h_{\rm top}(T)\). Normalize the diameter to at most one. The time step is held fixed throughout. For \(a>0\) put
\[
 D_a(x,y)=\sup_{n\ge0}e^{-an}\rho(T^nx,T^ny),\qquad
 s_a=\dim_H(M,D_a),\qquad b_a=\overline{\dim}_B(M,D_a).
\]
The discount \(e^{-a}\) affects how much of the future is seen at each resolution. It has no effect on the map. Each \(D_a\) is compatible by uniform decay of the tail. The bi-Lipschitz class is independent of the Riemannian metric and natural under smooth conjugacy. For any smooth embedding \(\iota:M\to\mathbb R^q\), the graph of \(x\mapsto(e^{-an}\iota(T^nx))_{n\ge0}\) with values in \(c_0\) is bi-Lipschitz to this metric.

## D1. The full path

One has
\[
 \max\{d,h/a\}\le s_a\le b_a\le d+h/a .
 \tag{D1}
\]
In particular \(h=\lim_{a\downarrow0}a s_a=\lim_{a\downarrow0}a b_a\), and \(h>0\) if and only if some fixed discount gives \(s_a>d\). Both endpoints of the zero-entropy case equal \(d\), even if exceptional orbits have large derivative growth.

The map has Lipschitz constant at most \(e^a\) for \(D_a\). If \(s>s_a\), take a finite open cover by sets of positive diameters \(r_i\) so small that \(n_i=\lfloor a^{-1}\log(\delta/r_i)\rfloor\ge1\) and \(\sum_i e^{-as n_i}<1\). This follows by enlarging a Hausdorff cover and using compactness. Code each successive block of length \(n_i\) by membership at its start in the corresponding set. Until it ends the diameter in the original metric is at most \(\delta\). The tree stopped at total length at least \(N\) has at most \(e^{as(N+\max n_i)}\) leaves by multiplying weights and summing. These leaves cover all orbits in the length \(N\) Bowen metric at diameter \(\delta\). Take \(N\to\infty\), \(\delta\downarrow0\), then \(s\downarrow s_a\). The other lower bound follows from \(D_a\ge\rho\).

We give an upper estimate also for smooth initial maps. If \(g:M\to P\) and \(S:P\to P\) are smooth on closed manifolds, equip \(M\) with
\[
 D_{a,g}(x,y)=\max\{\rho(x,y),\ \sup_{n\ge0}e^{-an}\rho_P(S^ng(x),S^ng(y))\}.
\]
Then
\[
 \overline{\dim}_B(M,D_{a,g})\le d+h_{\rm top}(S)/a.
 \tag{D2}
\]
For comparison, [Dong and Qiao, Theorem 2.2](https://arxiv.org/pdf/2610.34209#page=17) obtain a related neutralized covering bound for diffeomorphisms. We include the argument for arbitrary smooth maps and the dimension of the source, which can be smaller than that of \(P\).

Fix an integer \(r\ge2\) and block length \(p\ge1\). In normal coordinates at successive centers of an \(S^p\)-orbit, with both coordinates divided by \(\delta\), write \(F_j\) for the block maps. Choose \(\delta=\delta(p,r)\) sufficiently small. On the box of radius 4 in the maximum norm all maps are defined, derivatives of orders 2 through \(r\) have norm \(\le1\) by scaling, and the first derivative is bounded by \(C A\) with \(A=\max(1,\|DS^p\|_\infty)\). The output coordinate domain is chosen before scaling, so the range of that whole box need not lie in the next box.

Cover \(P\) at length \(N\) by Bowen balls of radius \(\delta/2\) with centers following actual orbits. The count for large \(N\) is at most \(\exp(N(h_{\rm top}(S)+\eta))\) for each \(\eta>0\). For each ball cover its preimage by parameter cubes of dimension \(d\) controlling all sampled iterates through \(\lfloor(N-1)/p\rfloor\). Only points of the preimage need be covered. On the entire parameter cube require the original source map in a fixed atlas and all previous normalized sampled images to have derivatives of orders 1 through \(r\) bounded by one, and sampled values of norm at most 3. Initialization uses sufficiently small source patches meeting the preimage. Compactness, smoothness of \(g\) and fixed \(\delta\) give a uniform number independent of the orbit and \(N\).

If \(u\) is the last normalized image on a cube, \(F_j\circ u\) has \(r\)-th derivative bounded by \(C_r A\). Here constants with index \(r\) can depend on both dimensions. Subdivide into at most \(C_r A^{d/r}\) overlapping cubes and rescale to unit size. On each the Taylor polynomial \(Q\) of degree \(r-1\) of the rescaled composition has error \(\le1/4\) in \(C^r\), by choosing the mesh constant small. Keep its graph where \(|Q|_\infty\le2\). All required parameters are covered. The [Yomdin--Gromov algebraic lemma, Binyamini and Novikov, Theorem 1](https://arxiv.org/pdf/2009.02082#page=1) covers this bounded graph by \(C_r\) parametrizations of dimension at most \(d\) with both components bounded in \(C^r\) by \(C_r\). Complexity is bounded independently of coefficients. Dummy variables fill any missing dimensions. Compose the old maps and Taylor error with the parameter component and add the value component to the error. All resulting derivatives are bounded by a new \(C_r\). One constant subdivision restores the bound one. Open cubes can overlap across all subdivision faces. This proves the induction with cost \(C_r A^{d/r}\) per block.

Intervening iterates are uniformly Lipschitz in the final parameters with constant independent of \(N\). A parameter mesh of size proportional to \(e^{-aN}\) controls all the first \(N\) times and the source. Remaining discounted diameters are \(O(e^{-aN})\). Taking upper logarithmic growth at these radii, which have fixed successive ratio, gives
\[
 a\overline{\dim}_B(M,D_{a,g})
 \le ad+h_{\rm top}(S)+\eta+\frac{\log C_r}{p}
      +\frac{d}{r}\log\max(1,\|DS\|_\infty).
\]
Let \(p\) grow at fixed \(r\), then \(r\) grow and \(\eta\) decrease. This proves (D2) and hence (D1).

## D2. Several readings of a single real function

Choose independent standard Gaussian vectors \(\xi_n\) in \(\mathbb R^q\) once. Form the scalar continuous function
\[
 W_a(x)=\sum_{n\ge0} e^{-an}\langle \xi_n,\iota(T^n x)\rangle.
\]
Write \(G_{a,k}\) for the graph over \(M\) of the \(k\) consecutive readings \(W_a(x),\ldots,W_a(T^{k-1}x)\). For any fixed \(a>0\), almost surely simultaneously for all integers \(k\ge1\),
\[
 \min(k,s_a)\le \dim_H G_{a,k}\le s_a .
 \tag{D3}
\]
Moreover \(\dim_H G_{a,k}>k\) whenever \(s_a>k\). In particular **\(d\) readings suffice** to detect the strict inequality \(s_a>d\). The same sample works for any prescribed countable set of discounts. The parameters never perturb the dynamics.

For the upper bound almost surely \(|\xi_n|\le C(n+1)\) for all \(n\). For any \(0<\theta<1\), \(\rho(T^nx,T^ny)\le\min(1,e^{an}D_a(x,y))\) gives a uniform \(\theta\)-Hölder bound from \(D_a\) to the graph, since the discounted weights after interpolation are summable. Here \(D_a(T^j x,T^j y)\le e^{aj}D_a(x,y)\). Pass to \(\theta\uparrow1\).

For the lower bound put \(D=D_a(x,y)>0\), \(R=\rho(x,y)\) and
\[
 v_n=e^{-an}(\iota(T^nx)-\iota(T^ny)) \quad(n\ge0),\qquad v_n=0\quad(n<0).
\]
Its supremum norm is comparable with \(D\). The covariance of the \(k\)-vector difference has least eigenvalue at least \(c_\epsilon D^{2+2\epsilon}\) unless \(R\ge c_\epsilon D^{1+\epsilon}\). Constants can depend on \(a,k,T\) and the embedding.

To see this, a unit combination \(c\) of the readings has variance
\[
 \sum_{n\ge0}\left|\sum_{j=0}^{k-1}c_j e^{aj}v_{n+j}\right|^2 .
\]
Include \(n<0\) temporarily. By Parseval the resulting quantity is the squared norm of the Fourier series of \(v\) times the polynomial \(\sum c_j e^{aj}z^{-j}\) on the circle with normalized measure. We have \(\|v\|_1\le C D(1+\log(1/D))\) by summing \(\min(CD,Ce^{-an})\). Delete arcs of total length at most \(C_k t\) around the arguments of all nonzero roots of the corresponding polynomial, with \(t=c_0(1+\log(1/D))^{-2}\). For \(c_0\) small, the retained \(L^2\) mass of the Fourier series is at least \(c D^2\) since its full mass is at least \(\|v\|_\infty^2\). On the remainder the polynomial has modulus at least \(c_k t^{k-1}\). Indeed factor it over the complex numbers. Each distance to a root \(w\) there is at least \(c t(1+|w|)\) and the product of these upper scales times the leading modulus dominates the largest coefficient. The omitted negative indices in the variance cost \(O(R^2)\) since only the first \(k\) iterates occur. This proves the covariance claim, absorbing logarithms in \(D^{-\epsilon}\).

For completeness, integrate the resulting small-ball bound. Let \(Z\) be distance in the graph with the maximum product metric. In the exceptional case of large \(R\) one simply uses \(Z\ge R\). Otherwise
\[
 \Pr(Z\le t)\le\min(1,C_\epsilon(t/D^{1+\epsilon})^k)\,\mathbf 1_{t\ge R}.
\]
Consequently \(\mathbb E Z^{-s}\le C D^{-(1+\epsilon)s}\) for \(0<s<k\). If \(s>k\), use \(D\le C R^{1/L}\) for any \(L>\max(1,\log^+\operatorname{Lip}(T)/a)\), obtained by interpolating the Lipschitz and diameter bounds. Integration from \(R\) gives
\[
 \mathbb E Z^{-s}\le C D^{-k(1+\epsilon)-L(s-k)}
\]
when \(L>1+\epsilon\), valid also in the exceptional case. For every exponent on the right strictly below \(s_a\), take a probability on \(M\) with finite energy of that exponent for \(D_a\) by Frostman's lemma. Tonelli gives finite \(s\)-energy on the graph almost surely. Countably many choices approaching the bounds suffice. In particular
\[
 \dim_H G_{a,k}\ge k+(s_a-k)/L\quad(s_a>k).
\]
For \(k\ge s_a\) the graph has dimension exactly \(s_a\). All arguments for (D3) use only Lipschitz dynamics and a bi-Lipschitz embedding of the compact state space.

## D3. A test that does not know the map

For a continuous scalar \(W\) on a smooth closed \(d\)-manifold define
\[
 \mathcal J_k(W)=
 \sup_{g_1,\ldots,g_k\in C^\infty(M,M)}
 \dim_H\{(x,W(g_1x),\ldots,W(g_kx)): x\in M\}.
\]
It uses only the smooth domain and the scalar. It is unchanged by smooth domain diffeomorphisms, smooth bi-Lipschitz recalibration of the range and addition of a smooth function. These statements follow by reindexing the tests or by Lipschitz shears on compact ranges. We may require \(g_1\) to be the identity throughout. For every fixed smooth \(T\), with probability one in the single sequence of coefficients,
\[
 h_{\rm top}(T)>0
 \quad\Longleftrightarrow\quad
 \mathcal J_d(W_a)>d\ \text{for some }a\in\{1,1/2,1/3,\ldots\}.
 \tag{D4}
\]
If \(h>0\), any fixed \(0<a<h/d\) works almost surely. If \(h=0\), no finite number of readings suffices to raise the dimension, for any \(a>0\), even for deterministic time-dependent smooth probes \(\phi_n\) with subexponential growth of \(\|\phi_n\|_{C^1}\) used in \(\sum_n e^{-an}\phi_n\circ T^n\).

Indeed for \(g=(g_1,\ldots,g_k)\) take \(S=T^{\times k}\). Its entropy is at most \(kh\) by product covers. By (D2) and the same Hölder bound as before, \(\mathcal J_k\le d+kh/a\). This holds simultaneously for all the tests. In the positive case (D1) and (D3) provide witnesses \(g_j=T^{j-1}\).

Equivalently a positive-entropy map admits such a dimension excess at some discount for some uniformly Lipschitz sequence of probes. To see the uniform version, replace \(\xi_n\) by \(\xi_n/(n+1)\). In the covariance proof truncate the variance sum at \(C_a(1+\log(1/D))\), making the lost tail \(O(D^4)\) with an arbitrarily small constant. The retained lower bound loses only a logarithmic factor squared. Almost surely the rescaled coefficients are bounded in every sample.

The suprema are mathematical invariants, with no assertion of finite search. Positive entropy forces the possibility of a rough response and the generic conclusion for the declared coefficient law. It does not select a unique observable or make every scalar rough. Constant probes already exclude such a claim. The calculation distinguishes topological entropy from large derivatives along exceptional periodic orbits.

## D4. Sharpness even with arbitrary smooth tests

For every \(d\ge2\) there is a smooth endomorphism of \(S^d\) of entropy \(\log 2\) for which **every** finite choice of \(k<d\) smooth maps and every scalar series as in D3 with subexponentially bounded \(C^1\) norms has joint graph of Hausdorff dimension exactly \(d\), at **every** positive discount. The same holds for \(k\) different such functions. Thus the number of readings in D3 is sharp among these dimension tests.

Use the chart \(\mathbb R^d\subset S^d\). Take diagonal \(A\) with
\[
 0<\alpha_1^2<\alpha_d<\cdots<\alpha_2<\alpha_1<1/10
\]
and \(v\) of norm \(1/2\) with all components nonzero. Inside the unit ball \(B\) put the two disjoint copies \(f_\pm(B)=\pm v+AB\). On the two copies take \(T=f_\pm^{-1}\). Outside their union extend it smoothly into the exterior of \(B\), taking the constant value \(\infty\) outside the copies of the ball of radius 2. Explicitly in the coordinates \(z=f_\pm^{-1}(x)\) on the outer shells take \(z/\beta(|z|)\), with a smooth cutoff equal to one near and below 1, strictly positive up to 2 and zero beyond. In the inversion chart this is \(\beta(|z|)z/|z|^2\). Set \(T(\infty)=\infty\).

The survivor \(E\) in the closed unit ball is the two-branch Cantor set. The restriction is conjugate to the one-sided full shift. Every point off \(E\) has a neighborhood eventually sent to \(\infty\). Invariant probabilities are supported on \(E\cup\{\infty\}\) by recurrence, so the variational principle gives the claimed entropy. We have \(\dim_H E\le\log2/\log(1/\alpha_1)<1\). Every series in D3 is locally \(C^1\) off \(E\) and globally Hölder with some exponent \(\theta>0\) by Lipschitz interpolation.

For every fixed proper vector subspace \(V\) there are \(c_V,r_V>0\) for which all chords \(w\) of \(E\) of length below \(r_V\) satisfy
\[
 \operatorname{dist}(w,V)\ge c_V |w|^\gamma,\qquad
 \gamma=\log\alpha_d/\log\alpha_1<2.
\]
Indeed if two codes first differ after \(l\) common symbols, the absolute coordinate differences are bounded above and below by positive constants times \(\alpha_i^l\), by geometric summation. Test against any unit normal to \(V\). Its first nonzero coefficient dominates for all large \(l\).

We claim that for any smooth \(g:S^d\to S^d\), the function \(W\circ g\) is Lipschitz on countably many pieces covering the complement of a set of dimension \(<1\). Off \(g^{-1}E\) this is local. Full-rank points over \(E\) are covered by countably many inverse charts, hence give the exceptional set. Handle lower ranks on smooth source patches, allowing submanifolds as sources in an induction on their dimension. At rank \(r<d\) use the \(r\) independent output coordinates and further parameters to write
\[
 g(u,z)=(u,H(u,z)).
\]
At the rank-\(r\) points \(H_z=0\). Points where some derivative of \(H_z\) does not vanish lie on countably many smooth hypersurface patches. Indeed choose the first nonzero derivative by total order and remove its last differentiation, obtaining a function vanishing with nonzero differential there. Apply the induction to the restrictions to the patches, whose dimensions are now below \(d\), so full target rank is impossible. Source dimension zero is immediate.

On the remaining points all derivatives of \(H_z\) vanish. Work on relatively compact coordinate boxes. Put \(p=(u,z)\), \(p'=(u',z')\), \(w=g(p')-g(p)\) with both values in \(E\). Taylor expansion at \(p\) gives for each integer \(N\ge2\)
\[
 c_{V_p}|w|^\gamma\le\operatorname{dist}(w,V_p)
 \le C_N(|u'-u|^2+|p'-p|^N)
 \le C_N(|w|^2+|p'-p|^N),
\]
where \(V_p=\operatorname{im} Dg(p)\). For each fixed \(p\) the first term on the right is absorbed when \(p'\) is sufficiently close. Hence \(|w|\le C_p |p'-p|^{N/\gamma}\). Take \(N\theta>\gamma\), and decompose by integer bounds on these constants and reciprocal radii. This proves the countable Lipschitz claim, including when there are no \(z\)-parameters. The coordinate changes are locally bi-Lipschitz on each patch.

Finally intersect the countable regular covers for the \(k\) readings. Their joint graph there has dimension at most \(d\). The remaining graph lies over the union of \(k\) sets of dimension \(<1\) with values in a bounded \(k\)-cube. Its dimension is less than \(1+k\le d\). Projection onto the domain gives equality. In particular the ambient dimension of the source in the entropy detector cannot be replaced by the dimension of a chaotic invariant set.
