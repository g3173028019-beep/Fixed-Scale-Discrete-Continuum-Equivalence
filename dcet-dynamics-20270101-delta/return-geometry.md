# Curvature from a return, and what the return cannot determine

Use [HD](heat-return.md), with at least one singleton observation fiber. Write \(V=\operatorname{vol}(M)\), determined by HD, and
\[
               A=\{x\in M:\delta_x\in\mathcal C_F\}.
\]
This compact set contains every singleton-fiber point and may also contain points approached from other fibers.

**Unlabelled scalar return.** The single supremum curve in HD recovers an exact curvature statistic:
\[
  \boxed{\displaystyle
   \lim_{t\downarrow0}\frac6t
    \left[\frac{(4\pi t)^{d/2}}V B_F(t)-1\right]
               =\max_{x\in A}\operatorname{Scal}(x).}            \tag{RG1}
\]
No location or labels are needed. The scalar curvature on the right can also be a unique fixed value when only one point is accessible.

Indeed use the normalized kernel \(R_t\) of HD. The [local diagonal expansion](https://idv.sinica.edu.tw/ftliang/diff_geom/%2Adiff_geometry%28II%29/5.06/heat_kernel_3.pdf#page=5) gives \(R_t(x,x)=1+t\operatorname{Scal}(x)/6+O(t^2)\) uniformly. Dirac tests give the lower bound. For maximizing measures \(\sigma_t\in\mathcal C_F\), every weak limit along \(t\downarrow0\) is a Dirac mass by the diagonal concentration argument of HD and the known leading value one. Half-step Cauchy–Schwarz and the arithmetic-geometric mean inequality give
\[
          \iint R_t\,d\sigma_t\,d\sigma_t
                         \le\int R_t(x,x)\,d\sigma_t(x).
\]
Subtract one, divide by \(t\), and pass to a subsequence attaining the upper limit. The uniform expansion and weak convergence prove (RG1). This proof permits the maximizer to depend on time.

**Fixed return curves.** For a known singleton observation value \(y\) with preimage \(x\), use normalized shrinking bumps about \(y\) at each end. They converge weakly to \(\delta_x\), recovering \(K_t(x,x)\) at every positive time. With several successive gaps and the same bump at every observation the limit is exactly \(\prod_i K_{t_i}(x,x)\) by continuity of the kernels. Hence all local diagonal heat coefficients at \(x\) are determined by successive subtraction, starting with \(\operatorname{Scal}(x)/6\).

If the curves are retained without location labels, take the pointwise closure over the normalized tests in HD. Compactness of \(\mathcal C_F\) and continuity at each \(t>0\) identify this set with the curves of its measures. Exactly the curves with normalized leading coefficient one come from points of \(A\), by HD for a fixed measure. Thus their entire local coefficient lists are determined as a set, without multiplicities. This uses more information than \(B_F\) alone. If cross-returns between point tests are kept, [Varadhan's formula](https://www.math.uni-bielefeld.de/~grigor/slides2.pdf#page=3) recovers their squared distances as \(\lim_{t\downarrow0}-4t\log K_t(x,x')\). On an open neighborhood of such points this determines the local metric.

**A singleton alone misses even the curvature tensor.** For \(d\ge4\) take a unit round sphere with north pole \(p\), radius \(r\) from \(p\), and measure just \(F=\cos r\). Use round normal coordinates \(x\) in a small polar cap. For any algebraic Weyl tensor \(W\) on \(T_pM\), set
\[
 B_{ij}(x)=-\tfrac13\chi(r^2)W_{ikjl}x^kx^l,\qquad
 g=\left(\frac{\sin r}r\right)^2 e^B+
              \left(1-\left(\frac{\sin r}r\right)^2\right)
                                    \frac{xx^\top}{r^2},
\]
where \(\chi\) is smooth, one near zero and zero outside a smaller cap. Use the round metric elsewhere. The matrix exponential is positive, \(B x=0\), and \(\operatorname{tr} B=0\). Thus the formula extends smoothly, preserves the radial unit direction, its angular orthogonality and the exact volume density. The radial coordinate remains distance, by radial length comparison. In the normal-coordinate convention of the displayed minus sign the quadratic metric term adds \(W\) to the curvature tensor at \(p\). In particular the Weyl curvature can be nonzero with arbitrarily large norm.

The Laplacian on radial functions is unchanged because the radial block and volume density are unchanged. Radial functions are preserved by the heat flow by uniqueness, and multiplication by the observed mark preserves them too. It follows that **every stationary measured word** agrees with the round law, even with labelled waits, and \(p\) remains the unique maximum. Thus the failure of full local recovery holds even for that stronger data set. This example uses the smooth observation class of HD, without an extra complete-band or full-gradient-rank hypothesis.
