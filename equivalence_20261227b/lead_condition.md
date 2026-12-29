# Near-null directions at the critical spatial dimension

## 1. Why approximate accessibility is different

Take the hypotheses of [OC and OS](general_operator_stable.md) on a closed connected smooth \(d\)-manifold. The nonconstant finite band gives an immersion, one heat time is fixed, and all positive-gap words agree under a reversible comparison with positive stationary masses and bounded representatives. Write \(U\) for the reached-space isometry and \(P\) for the stochastic step. Suppose the support graph is connected and satisfies the uniform bound
\[
                    |B_s(x)|\le C(1+s)^d\quad(s\ge1).             \tag{AC1}
\]
For a finite set \(B\), let \(T_B=U^*|_{L^2(B,\pi)}\), with domain embedded by zero extension. Let \(N_B(\epsilon)\) count the **strictly positive** singular values of \(T_B\) at most \(\epsilon\), with multiplicity. The Gram matrix is the compression of \(UU^*\) to \(B\). Its zero eigenvalues alone are not counted.

**Theorem AC.** There are constants \(b,c,\delta>0\) and a fixed integer \(s_*\ge1\), independent of the center, such that for every sufficiently large integer \(R\) and root \(o\), summing over the dyadic integers \(s\in[s_*,R]\),
\[
  \sum_s
    \frac{\#\{x\in B_R(o):\
       \max_{y\in B_s(x)}\log(1/\pi_y)\le c s^{1+2/d},\
       N_{B_s(x)}(e^{-\delta s^3})< b s^d\}}
               {|B_R(o)|}
                    \le C_1 .                                  \tag{AC2}
\]
In particular if the positive transition probabilities have a common floor, fix any \(\alpha>d/(d+2)\) less than one. Fix the root and average over sites in \(B_R(o)\) and dyadic \(s\in[R^\alpha,R]\). Except for a fraction \(O(1/\log R)\) of these site-scale pairs,
\[
                     N_{B_s(x)}(e^{-\delta s^3})\ge b s^d .       \tag{AC3}
\]
This is an extensive loss of conditioning on the nonzero part of the local observation map. The statement allows any number of exact null vectors. A dimension count on approximately common subspaces alone would be invalid, since arbitrarily close finite-dimensional subspaces can have zero intersection.


## 2. A local estimate modulo a partition

The rank of \(\mathbf1_{[0,\alpha s^2]}(L)|_{\mathcal H}\) is at least \(c_\alpha s^d\) for every fixed \(\alpha>0\) and large \(s\). Choose \(d\) observed coordinates independent at a point, and a regular value in the interior of their joint image by Sard's theorem. Around it take a small box whose preimage consists of finitely many disjoint diffeomorphic sheets by compactness and local inversion. The joint law has a smooth density bounded above and below on a smaller box. The reached space contains every square-integrable function of these coordinates by polynomial density. Place disjoint smooth bumps of radius \(C_\alpha/s\) in the smaller box. The energy of every linear combination is bounded by a constant times \(s^2/C_\alpha^2\) times its squared norm by the chain rule, the density comparison and disjointness. Choose \(C_\alpha\) large, then apply min–max on the reducing space. This does not require global injectivity.

Define the defect \(d(S)=\dim\ker T_S\) for any finite set of sites \(S\). It is superadditive on disjoint sets. Let \(B=B_s(x)\) pass the mass and singular-value tests in (AC2). Let \(S\supset B\) be a finite set with any partition into sets \(S_i\) of diameter at most \(s/8\). We claim
\[
                         d(S)\ge\sum_i d(S_i)+b s^d .           \tag{AC4}
\]
Take two subballs of radius \(l=\lfloor s/8\rfloor\) centered at \(x\) and at distance \(\lfloor s/2\rfloor\) along a shortest ray from \(x\). Such a ray exists by connectedness and local finiteness, since the reached space is infinite dimensional. Both balls lie in \(B\). No \(S_i\) meets both. For sufficiently small \(c>0\) the two centers satisfy (S1) at radius \(l\). Let \(D\) be the common low projection of OS at that radius, of rank at least \(2b s^d\) by the preceding paragraph for sufficiently small \(b>0\).


The two synthesizers \(J_1,J_2\) of OS are supported on those subballs, with \(DU^*J_j=I\) on \(D\mathcal H\). Extend by zero and put \(Wv=(J_1-J_2)v\) there. By (S3), for some constant \(c_2>0\) independent of \(s\),
\[
                            \|T_B Wv\|\le e^{-c_2 s^3}\|v\| .
\]
More importantly, for \(Z=\bigoplus_i\ker T_{S_i}\),
\[
                        \operatorname{dist}(Wv,Z)\ge\|v\| .       \tag{AC5}
\]
Indeed restrict to the union of the pieces meeting the first ball and apply \(DU^*\). This contraction sends \(Wv\) to \(v\) and kills each piece of \(Z\), since the partition pieces were included in their entirety.

Choose \(0<\delta<c_2\). Impose orthogonality of \(Wv\) to every positive right singular direction of \(T_B\) with singular value at most \(e^{-\delta s^3}\). This costs fewer than \(b s^d\) linear conditions. On the surviving subspace the projection of \(Wv\) onto \((\ker T_B)^\perp\) has norm at most \(e^{-(c_2-\delta)s^3}\|v\|\). Projecting \(Wv\) to \(\ker T_B\) therefore leaves an injective map modulo \(Z\), by (AC5). Since \(\ker T_B\subset\ker T_S\), this proves (AC4). The error comparison here is in units of \(\|v\|\) throughout. Replacing it by a bound relative to the possibly much larger \(\|Wv\|\) would not suffice.


## 3. Multiscale defect counting

Split the dyadic scales into ten residue classes of their exponents, so successive scales within one class differ by a factor \(2^{10}\). Fix one class and put \(V=B_{2R}(o)\). At the start partition \(V\) into singletons. At scale \(s\), call the numerator set in (AC2) \(G_s\), and take a maximal \(8s\)-separated subset \(A_s\) of it. Then \(|G_s|\le C'(s^d)|A_s|\) by (AC1). For each \(x\in A_s\) merge exactly the existing pieces that meet \(B_s(x)\) into a single new piece. These balls lie in \(V\). Before the first merger all pieces have diameter zero. By induction every input piece has diameter at most \(s/8\), since each output piece has diameter at most \(2s+2s/8<3s\) and untouched pieces are smaller. No piece meets two different selected balls. This construction does not require that \(G_s\) be nested as \(s\) increases.

By (AC4) the sum of defects grows by at least \(b s^d |A_s|\ge c'|G_s|\) at each scale. It cannot exceed \(|V|\). By [CG](../dimensions_20261227/curvature_growth.md) at full differential rank, \(|B_R(o)|\ge {R+d\choose d}\), while \(|V|\le C(1+2R)^d\). Summing the ten classes proves (AC2). Under a positive probability floor \(\eta>0\), every \(y\in V\) has \(\pi_y\ge\pi_o\eta^{2R}\) by stationarity on a path. For a fixed root this makes the mass test automatic on the asserted scales for all sufficiently large \(R\). Their number is comparable to \(\log R\). This proves (AC3). \(\square\)

## 4. A necessary condition without a probability floor

In (AC2) one may replace the mass test by the existence of two disjoint radius-\(l\) subballs in \(B_s(x)\) at distance more than \(s/8\) from one another, whose centers alone satisfy (S1). More intrinsically, it suffices that on both subballs every vector of the common smooth spectral cut admit approximation with error at most \(e^{-c_2s^3}\) in operator norm, with linear lifts and exact projection to that cut. Neither a norm bound on the lift nor a lower bound on any positive transition probability is used in (AC4).

By [OC](general_operator_cut.md), at a single fixed center the lift condition on one growing ball is automatic eventually, by orthogonally projecting the spectral subspace to the row span and inverting its low compression. The starting radius may depend on the center. This distinction prevents a general no-go deduction by simply applying OC at the moving centers in a multiscale argument. Likewise a large dimension of the exact kernel alone does not supply the small **positive** singular values in (AC3). The conclusion restricts all candidate critical models rather than ruling them all out.
