# A Euclidean counting exponent of fourteen on the four-torus

For the construction in [TUE](focus_torus_upper_euclidean.md) the upper growth estimate can be imposed on all sites in **ambient Euclidean balls**, with a logarithmic loss. Graph balls can simultaneously retain their arbitrarily slow loss. The distinction matters because a Euclidean ball can meet many tracks whose graph distances from each other are very large.

**Theorem TUV.** Keep the hypotheses of [TU](focus_torus_upper.md), write \(Q=3d+2\), and fix any \(\delta>0\). One \(a\)-separated comparison in \(\mathbb R^{3d+3}\) with bounded jumps, the prescribed full cutoff and strict-gap words, and compact errors satisfies both
\[
 \begin{split}
   |B_{\rm graph}(x,r)|&\le C r^Q h(r),\\
   |X_{\rm phys}\cap B_{\rm Eucl}(z,ar)|
     &\le C r^Q(\log(2+r))^{2d}
               (\log\log(16+r))^{2d+\delta}
 \end{split}                                                     \tag{V1}
\]
for every site \(x\), every ambient center \(z\), and all \(r\ge1\). Here \(X_{\rm phys}\) is the final set of atoms. Both uniform polynomial counting exponents are \(Q\). The graph estimate may include the extra truncation of \(h\) in TU. In dimension four the ambient estimate is \(O(r^{14}(\log r)^8(\log\log r)^{8+\delta})\) at large radii, in fifteen integer coordinates after scaling.

This conclusion concerns a single fixed geometry, including all auxiliary and stationary channels. No change to the time or the spacing is involved. The Euclidean **placement dimension** of this particular graph is still fifteen for \(d=4\).

## 1. Summable scale weights

Fix \(0<\theta<\delta/(2d+1)\) and put
\[
 A(t)=\log(2+t)\,(\log\log(16+t))^{1+\theta}
                \quad(t\ge1).
\]
Take the scale base \(B\), scales \(L_k=B^k\), frames, marks \(c_k\) and constants of [CI](compact_immersion.md) and TUE. For a sufficiently large fixed \(K\), use
\[
  w_k=\frac{K(\log K)^{1+\theta}}
             {(K+k)(\log(K+k))^{1+\theta}},\qquad
  H_k=L_k w_k .
 \tag{V2}
\]
Then \(w_0=1,\ \sum_k w_k<\infty\), and
\[
       1\le w_k/w_{k+1}\le e^{1/100}.
\]
The last conclusion follows by bounding the logarithmic derivative in the denominator of (V2) by \(1/100\) for all arguments at least \(K\). For fixed \(B,K\), \(w_k\asymp A(L_k)^{-1}\).

Replace every amplitude \(L_k^\gamma\) in CI §5 and TUE (E3) by \(H_k\), leaving the orthogonal frames and \(c_k\) untouched. The changes along generators of the \(k\)-th unmarked summand are bounded by \(C_B w_k\), a summable series. A mark on track \(i\) with index \(j=k_i\) also has changes bounded by \(C_B w_j\), since the prescribed switch distance \(D_i\) is still \(L_j\) and \(\lambda_i\) has Lipschitz constant \(1/L_j\). At the switches the two marks vanish. Thus the full maps still have uniformly bounded jumps.

We verify the separation after this change. For \(k\ge0\) the estimates
\[
   H_{k-t}/H_k\le (e^{1/100}/B)^t\quad(0\le t\le k),\qquad
   H_{k+t}/H_k\le B^t\quad(t\ge0)
 \tag{V3}
\]
hold. In the proof of CI §5 with \(D=\|\Delta T\|_\infty\ge1\), take the same least admissible \(k\) and write \(x=D/L_k^2\in(\delta_0/B^2,9/20]\). Here \(\delta_0\) is the small central threshold denoted by \(\delta\) in CI. Use units \(c_k H_k\). Coarser terms now cost \(O(x/B)\) by their central Lipschitz estimates and the second bound in (V3). Finer terms use precisely the previous upper ratios, since \(B^{-\gamma}=e^{1/100}/B\) for the old exponent. In particular the twice-finer term costs the same upper bound \(e^{1/50} B^{-2}\) times its \(c_{k-2}/c_k\) factor and the component difference. The projected comparisons \(4.7r_p<6r_p\) in the ordinary case and \(c_1/4<c_1\) in the exceptional case from CI remain valid. The adjacent projection still vanishes in its own direction at each point. All other remainders are absorbed as before for sufficiently large \(B\). The unmarked difference is bounded above by \(C H_k\), and is bounded below by \(c H_k\) on the large-difference range or by \(c x H_k\) in the projected small-difference range, uniformly in large \(B\).

The mark comparison of TUE §3 needs the same two ratios only. A common coarser mark changes by at most \(C\epsilon x H_k/B\). Two different static marks, the larger at \(j>k\), have difference at least
\[
             \epsilon H_j(e^{-2A_0}-e^{1/100}/B).
\]
This dominates the unmarked change for \(B\) sufficiently large, after fixing the small \(\epsilon\). Marks at \(k,k-1\) have the same projection cancellation in the small-difference range, and any lower marks have total norm at most \(2\epsilon H_k e^{1/50}/B^2\). These are exactly the comparisons needed there. The same estimates also apply at \(D=0\) for different static marks by omitting the unmarked terms.

Consequently, before floors, for equal \(b,v,l\) and a common track, or equal \(b,v,l\) and two distinct static tracks, the separation for \(D\ge1\) is at least
\[
                   c_B H_k\ \gtrsim\ \sqrt D/A(\sqrt D).
 \tag{V4}
\]
The comparison on the right uses \(\delta_0/B^2<D/L_k^2\le9/20\) with \(B\) fixed. For two distinct static tracks one additionally has separation at least \(c_B H_j\) for the larger positive index \(j\), including when \(D=0\). Indeed \(j>k\) was proved by domination, and for \(j\le k\) this follows from (V4) and monotonicity of the \(H_k\). The same floor and rescaling procedure as TUE §3 gives (E4) with fibers of size at most three. The lower bounds just proved are preserved up to fixed constants and an additive constant in the integer coordinates.

## 2. Counting in Euclidean balls

Choose the positive track indices \(k_i\) sparsely enough for all the requirements of TUE §1, imposing also
\[
               i+1\le(\log\log(16+\sqrt{D_i}))^\theta .
\]
The mesh can still tend to infinity, since each prescribed finite number of tracks has finite maximum \(D_i\). Thus no later part of TUE §4 changes. Define \(N_H(s)=\#\{i\ge1:H_{k_i}\le s\}\). For every fixed \(C_0\) one has
\[
       1+N_H(C_0r)\le C(\log\log(16+r))^\theta .
 \tag{V5}
\]
Indeed \(H_k/\sqrt{L_k}\to\infty\) by (V2). For all sufficiently large \(k_i\), \(H_{k_i}\le C_0r\) implies \(\sqrt{D_i}\le r\), and the other indices cost only a constant.

Work first with (E4) in a Euclidean ball of radius \(r\ge1\) in integer units. The possible coordinates \(b,v,l\) number \(O(r^{d+2})\). Fix them. On any one track, (V4) bounds the central differences between points in the ball by
\[
                 D\le C r^2 A(r)^2 .
 \tag{V6}
\]
To invert (V4), \(s/A(s)\) is increasing for large \(s\) and \(A(C r A(r))/A(r)\to1\) for every fixed \(C>0\), by the explicit logarithms. This proves (V6) on taking \(C\) sufficiently large. Thus each track contributes at most \(C r^{2d} A(r)^{2d}\) central lattice points. At most two moving tracks are possible. If at least two static ones occur, comparison with the larger-index track in any pair gives \(H_j\le C_0 r\) for that index, so there are at most \(1+N_H(C_0r)\) static tracks. A single static track satisfies the same count, however large its index.

Multiplying the estimates gives the upper bound
\[
              C r^Q A(r)^{2d}(1+N_H(C_0r)).
\]
The fixed final fiber splitting and spacing in TUE §4 only enlarge the radius by a fixed factor in these estimates and multiply by the uniform conditional count. By (V5) the exponent of the iterated logarithm is at most \(2d+(2d+1)\theta<2d+\delta\), proving (V1). The graph growth estimates in TUE are unchanged by the new coordinates. Their lower bound \(c r^Q\) and the bounded Euclidean jumps also give the lower bound on the ambient counting exponent.

## 3. The size of the loss for these coordinates

In fact at the origin the order of the preceding Euclidean bound, with the actual track count retained, is attained. For central changes at fixed \(b,v,l\) and a fixed track, the change before flooring is at most
\[
           C\sum_{k\ge0} H_k\min(1,D/L_k^2)
                \le C_B\sqrt D/A(\sqrt D)\qquad(D\ge1).
 \tag{V7}
\]
For the sum, split at \(L_k\asymp\sqrt D\) and apply (V3) on the two sides. A single mark satisfies the same upper bound because its normal has the central Lipschitz estimate of TUE §2. The horizontal coordinates \(b,v,l\) of size at most \(c r\) can first be reached from the origin on track zero with \(T=0\), by changing \(b\) before \(v\). The edge Lipschitz estimate bounds the image displacement by \(O(cr)\). For these same coordinates allow all \(\|T\|_\infty\le c^2 r^2 A(r)^2\), at cost \(O(cr)\) by (V7) for large \(r\) and fixed \(c\). Finally, at fixed coordinates, changing to a track with \(H_{k_i}\le cr\) adds at most \(\epsilon cr\) before rescaling, even if that track is moving. These are estimates of Euclidean distances, independent of the length needed to switch tracks in the graph.

Taking \(c\) sufficiently small and including one atom for each location gives a lower bound
\[
            c' r^Q A(r)^{2d}(1+N_H(cr))
\]
in Euclidean balls of radius \(ar\) about a chosen origin atom for all large \(r\). Since successive positive marked amplitudes have ratio at least \(B e^{-1/100}>2\), changing \(cr\) to \(C_0r\) in the track count adds at most a fixed constant. This establishes the claimed order for the coordinates constructed here. It makes no assertion that a logarithmic loss of this order is necessary for other placements. \(\square\)

The proof separates two questions. An ambient counting exponent of 14 can be realized on the first four-torus band. Reducing the **number of Euclidean coordinates** to 14 remains open in this argument. The switch graph still violates the exact \(O(r^{14})\) growth bound, and its fixed tracks still contain the nilpotent geometry isolated in [RCT](review_compact.md).
