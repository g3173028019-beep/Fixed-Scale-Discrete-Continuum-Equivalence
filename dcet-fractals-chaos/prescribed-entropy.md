# Prescribing the hidden entropy exactly

**Theorem 18.** Fix any finite Laplace cutoff \(\Lambda\ge1\). There exists a fixed flat metric on \(\mathbb T^4\) with the following property. For every \(h\in[0,\infty)\) and every \(C^0\) neighborhood of that metric there is a real analytic metric in the neighborhood with unit geodesic entropy **exactly \(h\)** and the same complete observation record through \(\Lambda\), at every order and every positive gap. For each prescribed compact positive time interval these records admit a common comparison with minimum discrete dimension four. The comparison may depend on the interval. For \(h>0\), observing through the first energy with nonconstant fiber dependence prevents *any* finite-dimensional realization in the high-time-rank regime. This yields a finite observation cutoff at which a previously exact correspondence must fail.

We use [the invisible-circle construction](hidden-geodesics.md) with \(0<\eta<\Lambda^{-1/2}\). The new point is an exact entropy formula. It also avoids needing continuity of geodesic entropy in general high dimensions.

## 1. A variational formula for the full geodesic flow

For a smooth one-form \(A\) on the flat two-torus let \(b_A(\tau)\) denote the entropy of the reduced equation
\[
              X'=u,\qquad
              u'_i=\tau\sum_j(\partial_i A_j-\partial_j A_i)u_j,
                          \quad |u|=1 .
\]
It is nonnegative and finite at each \(\tau\in\mathbb R\). For the full metric (31) with connection \(aA\), \(a>0\), write \(H_A(a)\) for the entropy per unit time. Then
\[
              H_A(a)=\sup_{\tau\in\mathbb R}
                 \frac{\eta a}{\sqrt{\tau^2+\eta^2 a^2}}\,
                                      b_A(\tau).                 \tag{45}
\]
Indeed the fiber momentum \(q\) and the third-coordinate velocity \(w=\dot z\) are conserved. Each ergodic measure of the time-one map lies on a single pair of values. Equivalently apply the entropy inequality for the factor map to the identity on the compact set of possible pairs. At fixed \(q,w\) let \(s=(1-w^2-q^2/\eta^2)^{1/2}\). For \(s=0\) the motion on this set has zero entropy. For \(s>0\) change the time parameter to \(s\) times the original time. Then \(u=v/s\) solves the displayed equation with \(\tau=aq/s\). The remaining two coordinates are a torus extension by translations. It preserves distances within each fiber and adds zero entropy. The entropy on this set is therefore \(s b_A(\tau)\). For fixed \(\tau\) the largest allowed \(s\) occurs at \(w=0\) and is precisely the factor in (45). This proves the formula using [Bowen's zero-fiber-entropy inequality](https://www.fing.edu.uy/~ures/publicaciones/preprints/phdynamics.pdf#page=69) and the [entropy scaling rule for flows](https://users.math.msu.edu/users/newhous7/Papers/PDF/Newhouse-Pignataro-1993.pdf#page=3).

For \(0<a\le a'\), the ratio of the displayed factors lies between one and \(a'/a\), uniformly in \(\tau\). Thus
\[
                   H_A(a)\le H_A(a')\le (a'/a)H_A(a).
\]
This proves continuity for \(a>0\), even with no continuity hypothesis on \(b_A\). At zero, identify all unit bundles smoothly using the orthonormal frames of (31). For any fixed integer \(J\), the time-\(J\) maps converge in \(C^1\) to flat motion as \(a\to0\). Flat motion has Lipschitz constant \(O(1+J)\). Covering a compact seven-manifold by balls gives \(h_{\rm top}(F)\le7\log^+\operatorname{Lip}(F)\) for a Lipschitz self-map \(F\). Apply this to the time-\(J\) map and divide by \(J\). Taking \(J\) arbitrarily large gives continuity at zero.

## 2. Scaling the frequency while fixing every visible observation

For the coefficientwise pullback \(A_N(X)=A(NX)\) used in Theorem 14, \(b_{A_N}(\tau)=N b_A(\tau)\). The map \((X,u)\mapsto(NX,u)\) has finite fibers and intertwines the respective flows with this time change, so equality follows by the same entropy inequality. Hence \(H_{A_N}(a)=N H_A(a)\).

Choose \(A\) giving a hyperbolic horseshoe at a fixed nonzero reduced parameter, as in Theorem 14. A sufficiently close trigonometric polynomial approximation retains a horseshoe by persistence. For clarity, choose the two returning strips of a transverse horseshoe with strict interior margins and invariant cone inequalities. The finitely many return branches and their derivatives vary continuously for small \(C^1\) changes of the vector field by transversality of the disks, so the strips and inequalities persist after a slight enlargement. A \(C^2\) approximation of \(A\) suffices. This gives a real analytic \(A\) with \(H_A(a)>0\) for every \(a>0\) by (45).

Choose \(a_0>0\) arbitrarily small so every \(g_{aA_N}\) for \(a\le a_0\) is in the requested \(C^0\) neighborhood. This is uniform in \(N\) since the sup norms of the coefficients are unchanged. Choose an integer \(N\) with \(N H_A(a_0)>h\). Continuity gives the desired parameter. The zero target uses the flat metric. All examples retain the heat record and dimension established in Theorem 14. This argument concerns \(C^0\) neighborhoods. Higher derivatives of the coefficients can grow with \(N\).

## 3. A spectral boundary for observing chaos

For each fixed resulting metric with \(h>0\), let \(\lambda_{\rm v}\) be the first eigenvalue in a nonzero vertical Fourier sector. It exists by compact elliptic spectral theory and satisfies \(\lambda_{\rm v}\ge\eta^{-2}>\Lambda\). Below this value all bands through energy at least one have the square three-torus observation problem. At \(\lambda_{\rm v}\) the complete band acquires the real and imaginary parts of a function \(u(X,z)e^{ik\theta}\), \(k\ne0\). At every point where \(u\ne0\) at least one part has nonzero vertical derivative. The original three phase pairs already give independent horizontal covectors. The full differential rank is now four somewhere, and remains so at every larger cutoff.

By [the geodesic obstruction](hidden-geodesics.md), positive entropy excludes every exact all-order high-rank comparison at and above this threshold. It also excludes the fixed-cap approximation in [Theorem 13](word-closure.md) at each proposed dimension below the rational time rank. Below the threshold every nonconstant complete band has minimum four by [H2A](../dcet22/hom_a2.md). Thus for these examples the free high-rank minimum as a function of cutoff jumps directly from four to infinity. The construction does not treat an arbitrary low-rank prescribed list on the excluded side.
