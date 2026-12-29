# Independent audit of the local conditioning obstruction

**Verdict.** [AC](lead_condition.md) follows from [OS](general_operator_stable.md) in the stated reached-space setting. The fixed-root qualification on the common-floor consequence is essential to the given proof. The exponent endpoint \(\alpha=d/(d+2)\) also works. I obtain a defect-weighted version on any locally finite graph below, and a logarithmic strengthening of the volume range when the positive singular values are uniformly controlled. These statements do not exclude arbitrary subexponential support growth.

## 1. Inputs, constants and ranks

The hypotheses needed from [OC](general_operator_cut.md) and OS are consistent with AC. In particular the band is immersive everywhere, the comparison is fixed, its atomic multipliers are bounded, and the smooth space is generated from the unit. For an arbitrary reducing subspace the last property and inclusion of the joint coordinate polynomials would need separate justification. Connectedness and local finiteness give dense union of the row spans around any fixed site. The starting threshold for (C4) can depend on that choice of site.

For the rank bound, a regular value of \(d\) independent coordinates can indeed be chosen inside the joint image. The independent chart supplies an open subset, and the critical values are null. Properness excludes additional sheets after shrinking the box about the regular value. Both the density bounds and the uniform upper bound for the differential of the coordinate map are then available. A fixed scaled bump in each of the disjoint boxes has Rayleigh quotient \(O(s^2/C_\alpha^2)\), with the same estimate for the span because of disjoint supports. These pullbacks belong to the form domain of the restricted Laplacian by smoothness and reduction. This proves the claimed \(s^d\) lower bound for the rank. The same open joint image gives the algebraic independence needed for [CG](../dimensions_20261227/curvature_growth.md).

Write \(p=1+2/d\), and write \(c_0,\delta_0\) for the constants of (S1) and (S3). For \(s\ge72\) one has \(l=\lfloor s/8\rfloor\ge s/9\). Thus \(c\le c_0/9^p\) works at both centers. The separation of the subballs is at least \(\lfloor s/2\rfloor-2l>s/8\) for large \(s\). The difference of the two lifts has image norm at most
\[
  2e^{-\delta_0 l^3}\|v\|\le e^{-c_2s^3}\|v\|,
             \qquad c_2=\delta_0/(2\cdot 9^3)
\]
eventually. The common spectral rank \(r_s=\operatorname{rank}D_l\) is at least \(2b s^d\) for a fixed \(b>0\).

For the partition argument the contraction restricting to the union of whole pieces that meet the first subball, followed by \(D_l U^*\), kills \(Z\) and sends \(Wv\) to \(v\). Thus the right scale of the distance estimate really is \(\|v\|\). After imposing the positive small-singular-vector constraints, the orthogonal projection to \(\ker T_B\) changes \(Wv\) by at most \(e^{-(c_2-\delta)s^3}\|v\|\). This remains true with an arbitrarily large exact kernel or arbitrarily large lift norms. The projected map is injective modulo \(Z\), even when \(Z\) is not contained in \(L^2(B,\pi)\), because both are viewed in \(L^2(S,\pi)\). In particular the gain is at least
\[
             q_s(x)=\big(r_s-N_{B_s(x)}(e^{-\delta s^3})\big)_+ .
             \tag{RC1}
\]
The estimates count the singular values of \(T_B\). A test on eigenvalues of its Gram matrix squares the threshold.

Each scale class in AC has a valid size separation. Input diameter at most \(s/8\) gives output diameter at most \(2s+2s/8\), and the next scale is \(2^{10}s\). Distinct chosen balls cannot touch the same input piece. The defects therefore telescope with no multiplicity loss inside a class. The use of \(|B_{2R}(o)|/|B_R(o)|=O(1)\) is justified by (AC1) and CG, uniformly in \(o\). For a transition floor \(\eta>0\) the mass test holds when
\[
        c s^p\ge \log(1/\pi_o)+2R\log(1/\eta).
\]
For fixed \(o\), taking \(s\ge A R^{1/p}\) with a sufficiently large constant \(A\) suffices eventually. Omitting the bounded number of smaller dyadic scales between \(R^{1/p}\) and \(A R^{1/p}\) changes the exceptional fraction by \(O(1/\log R)\). The same conclusion holds for moving roots with \(\log(1/\pi_o)=O(R)\).

## 2. An interior estimate without an upper volume hypothesis

Let \(V\) be any finite set of vertices in a connected locally finite support graph. For each dyadic \(s\ge s_*\), let \(G_s\) consist of any centers with \(B_s(x)\subset V\) possessing the two separated local lifts of AC Section 4, with common rank \(r_s\) and uniform exponential error as above. One may simply use the mass test. Then
\[
 \boxed{\displaystyle
 \sum_s\sum_{x\in G_s}
 \frac{q_s(x)}{|G_s\cap B_{8s}(x)|}
                 \ \le\ 10\dim\ker T_V .}
 \tag{RC2}
\]

To prove this, order \(G_s\) uniformly at random and retain a center exactly when it precedes every other center within \(8s\). The retained set is \(8s\)-separated and the retention probability is the reciprocal of the denominator. Use these sets in the same partition procedure within each residue class. No covering property of the retained sets is needed. For every outcome the sum of (RC1) over retained centers in that class is at most the final sum of defects, hence at most \(\dim\ker T_V\). Expectation and summation over classes prove (RC2). In particular, if there is no finite-support kernel, every eligible ball has at least \(r_s\) small positive singular values, regardless of ball growth.

The estimate also admits a calibration with no atomic mass test. For a ball \(B_r(z)\) put
\[
 \rho(z,r)=\|\operatorname{proj}_{\operatorname{ran}T_{B_r(z)}}1\|.
\]
This is positive and is at least \(\sqrt{\pi(B_r(z))}\) by testing the normalized indicator and using that \(U1=1\). At each of the two centers take \(r=\lfloor l/3\rfloor\). It suffices that \(\log(1/\rho(z,r))\le c' l^p\) for small fixed \(c'>0\). Indeed the projection of the unit divided by \(\rho^2\) is a row combination \(h\) with mean one and norm \(1/\rho\). Apply (S5) to \(h\) in place of \(h_x\), with synthesis radius \(l-r\). The same proof gives the local replacement of the unit after descent with fixed absolute accuracy. All subsequent tests stay in \(B_l(z)\) by propagation. More explicitly, pairing any unit vector orthogonal to the final row span with these tests forces its low projection to have norm at most \(e^{-\delta_0'(l-r)^3}\) by the argument of OS Section 3. This argument needs no norm bound on a preimage of \(h\), since every such pairing is exactly zero. Project the low space onto the final row span and invert its low compression to get linear lifts. Here one uses the common cut \(D_{l-r}\), shrinking the constants in (RC1) if needed. This condition can exploit cancellations among several rows.

## 3. A consequence near the polynomial threshold

Suppose the transition probabilities have a common positive floor. Assume that, uniformly in the center and for all sufficiently large dyadic \(s\), the count of positive singular values at most \(e^{-\delta s^3}\) is less than \(b s^d\). In particular this assumption holds if all positive singular values are bounded below by \(e^{-o(s^3)}\) uniformly. Put \(V_*(t)=\sup_x|B_t(x)|\). The uniform volume estimate
\[
                    V_*(t)=o(t^d\log t)
                    \tag{RC3}
\]
is then impossible.

Indeed choose \(1/p<\beta<1\) and a fixed root \(o\). There are arbitrarily large integer radii \(R\) with
\[
           |B_{R-\lceil R^\beta\rceil}(o)|\ge |B_R(o)|/2 .
\]
Otherwise iterating the contrary doubling inequality from \(R\) down to \(R/2\) would give \(\log |B_R(o)|\gtrsim R^{1-\beta}\), contrary to (RC3). Use \(V=B_R(o)\) in (RC2) and all these interior centers for the dyadic scales \(A R^{1/p}\le s\le R^\beta\). The common floor ensures eligibility there for \(A\) large. As \(q_s(x)\ge b s^d\), division by \(|B_R(o)|\) gives
\[
        \sum_{A R^{1/p}\le s\le R^\beta\atop s\ {\rm dyadic}}
                 \frac{s^d}{V_*(8s)}\le 20/b .
\]
Under (RC3), each summand is at least \(M/\log R\) eventually for any prescribed \(M\), and the number of terms is comparable to \(\log R\). This is a contradiction. The same proof under (RC3), without the uniform singular-value assumption, shows that along these radii the fraction of interior site-scale pairs violating the lower count tends to zero.

For arbitrary rooted subexponential growth, the interior argument still gives a sequence \(R_j\to\infty\) with \(|B_{R_j-j}(o)|/|B_{R_j}(o)|\to1\), by first fixing \(j\) and excluding persistent growth by a factor \(1+1/j\) over \(j\) steps. Formula (RC2) applies up to scale \(j\) with the actual eligible sets. General subexponential growth gives neither a power-sized interior collar at these radii nor a lower bound for the density of calibrated centers. Even with calibration, the series of \(s^d/V_*(8s)\) on dyadic scales can converge. Thus this argument supplies a necessary condition at arbitrary growth and a sharper obstruction near critical growth, with no general rigidity conclusion.
