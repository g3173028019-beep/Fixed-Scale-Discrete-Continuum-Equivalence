# Recovering smooth realizations by positive word tests

This chapter strengthens [HS](volume.md) and [HVR](volume-ratios.md). Both observations are continuous tuples on closed connected unweighted Riemannian manifolds, with their probability volumes and stationary heat word laws at one fixed positive tick. All sampling units agree. In the following theorem the second manifold may have **any** dimension.

**Theorem HP.** On the first manifold \(M\) form a closed set \(A\) by the following rules.

1. Include all points distinguished by an attainable atomic intensity as in HVR. In particular include every singleton point.
2. Whenever \(z\) belongs to the set and \(x\) is the unique closest point to \(z\) on its own fiber \(F^{-1}(F(x))\), include \(x\).

Take the least closed set with these properties. If \(A=M\), then equality of the word laws holds precisely for a unique Riemannian submersion from the second realization onto the first with minimal fibers and the given observations pulled back. In particular dense distinguished points alone suffice in arbitrary dimension. A second sufficient condition is a connected dense open patch of local injectivity containing just one point supplied by rule 1.

## 1. The isometry and generalized point tests

By taking linear combinations, continuing positive gaps and coalescing adjacent observations, the data determine all inner products of words applied to the unit, allowing continuous multipliers in the tuple and any positive heat steps. For integer waits only, first take the signed spectral moments separately in each gap as in [HD](heat-return.md). Uniform polynomial approximation gives the continuous multipliers on the common image. The inner products are computed by reversal on one side followed by concatenation. This gives a unital isometry \(J\) between the closed word spans, intertwining heat and the measured multiplications.

Write \(K^M_t(x,\cdot)\) for the probability-volume heat kernel section. Call \(x\) accessible if these sections belong to the first word span and for some probability \(\eta_x\) on the second manifold
\[
                       J K^M_t(x,\cdot)=P^N_t\eta_x
                              \qquad (t>0).
\]
The heat of a measure here is its continuous density after the indicated time. This property is closed by weak compactness and continuity of the fixed-time heat kernels. If all points are accessible, the kernel-section proof of HS gives the conclusion. It remains to prove the two rules.

## 2. Selecting a mass by a square in an unknown dimension

Suppose \(w_n\) are normalized nonnegative continuous weights on the observed image with \(w_n(F)\mu_M\to\sigma\) weakly. Pass to a subsequence so that \(w_n(G)\mu_N\to\tau\) as well. Select a distinguished \(x\) with \(a=\operatorname{vol}(M)\sigma\{x\}>0\). Set \(d=\dim M,\ D=\dim N,\ c_\delta=(4\pi\delta)^{d/2}\). For each fixed real polynomial \(p\) use on both sides the vector
\[
             \sqrt{w_n}\ p(T)^2\sqrt{w_n}\,1,
       \qquad T=c_\delta M_{\sqrt{w_n}}P_\delta M_{\sqrt{w_n}} .
\]
Here the exterior functions are multiplication operators. This is an ordinary signed linear combination of words. Interpret the vectors as densities. First take \(n\) to infinity at fixed \(\delta>0\). The limits are finite signed measures. Indeed the contribution of \(T^j\), tested against \(u\), is on the \(N\) side
\[
       \int u(y_0)
          \prod_{i=1}^j c_\delta K^N_\delta(y_{i-1},y_i)
                       \,d\tau(y_0)\cdots d\tau(y_j).
\]
There is an identical formula on \(M\). The untested masses of each monomial agree. They are uniformly bounded as \(\delta\downarrow0\) on \(M\) by the kernel bound of HD, and hence also on \(N\). Thus the total variations for fixed \(p\) are uniformly bounded. On \(M\) the limit as \(\delta\downarrow0\) is
\[
                 p\big(\operatorname{vol}(M)\sigma\{z\}\big)^2
                               \,d\sigma(z).
\]

On \(N\) take a weak limit along any sequence tending to zero for which it exists. This limit is positive. To prove it, take any continuous \(u\ge0\) and replace \(u(y_0)\) in each monomial by \(\sqrt{u(y_0)}\sqrt{u(y_j)}\). For \(j=0\) they coincide. When all consecutive distances are below a fixed small \(\eta\), the error is bounded by the modulus of continuity of the square root at \(j\eta\), times the uniform mass bound and a constant.

On the complement at least one transition is off the diagonal by \(\eta\). Its kernel decays faster than every power of \(\delta\), while all others are \(O(\delta^{-D/2})\), by the [heat parametrix](https://canzani.web.unc.edu/wp-content/uploads/sites/12623/2016/08/Laplacian.pdf#page=78). The integral is against a product probability. Thus the replacement costs \(o(1)\) by taking \(\delta\downarrow0\) and then \(\eta\downarrow0\). The replaced sum for the polynomial square was nonnegative before taking the weak limit in \(n\), being
\[
                         \|p(T)\sqrt{w_n u}\|_2^2 .
\]
It remains nonnegative in the limit. This proves the assertion without any estimate on the dimension difference.

At each of these limits, applying an additional fixed heat time \(t>0\) gives uniform convergence of functions by continuity of the kernel on a compact space. The isometry therefore still intertwines the smoothed measures for every positive time. Finally choose polynomials approximating a continuous function supported in a small interval around \(a\), taking value \(\sigma\{x\}^{-1/2}\) at \(a\), and vanishing at every other intensity and at zero. On \(M\) the last measures tend to \(\delta_x\). On \(N\) they are positive with matching mass tending to one, so take a convergent subsequence. The smoothed identities prove accessibility of \(x\). Neither the dimension nor any atomic part on \(N\) was used.

## 3. Advancing the recovered set

Suppose \(z\) is accessible and \(x\) satisfies rule 2. For each fixed neighborhood \(U\) of \(x\), compactness and strict nearest distance give a neighborhood of \(F(x)\) whose preimage outside \(U\) is farther from \(z\) than a small closed ball about \(x\), by a positive gap. Choose a nonnegative observed cutoff supported there and equal to one near \(F(x)\), shrinking the small ball if necessary. Multiply the accessible section at time \(\delta\) by this cutoff and normalize the integral. The result is in the word span and its image is a nonnegative probability density, since \(J\) intertwines measured multiplication and preserves integrals.

By the uniform short-time distance asymptotic on a closed manifold, the mass outside \(U\) tends to zero as \(\delta\downarrow0\). One can also deduce the uniform comparison from the pointwise [Varadhan formula](https://www.math.uni-bielefeld.de/~grigor/cornell-lect.pdf#page=6) by parabolic Harnack on compact coordinate balls. For the lower bound use a smaller ball of positive volume where the cutoff is one. A diagonal choice over shrinking \(U\) now tends to \(\delta_x\) on \(M\). On \(N\) extract a weak limit. Applying heat at fixed positive times gives accessibility as before.

On a connected open locally injective patch, the accessible set is relatively open as well as relatively closed. Indeed if \(F\) is injective on \(B(z,3r)\), any \(x\in B(z,r)\) is the unique closest point of its fiber to \(z\). This proves HP. \(\square\)

## 4. Two elementary tests

In the [double-angle example](volume-ratios.md), all but finitely many points are distinguished by mass. The minimal-fiber conclusion therefore holds against competitors in every dimension, despite the absence of singleton fibers.

For an example using rule 2 alone on regular fibers, give a circle of length \(2\pi\) its usual arclength \(x\), and set
\[
       x(u)=u+\epsilon\sin^2 u,\qquad
       F(x(u))=\cos u,\qquad 0<\epsilon<1 .
\]
The parametrization is strictly increasing since \(x'(u)=1+\epsilon\sin(2u)>0\). Only the maximum and minimum have singleton fibers. The two points over \(\cos u,\ 0<u<\pi\), have distances \(u\pm\epsilon\sin^2u\) to the maximum, and the ordering is reversed for the distances to the minimum. Both can be selected, so HS holds.

The location of a starting singleton matters. The smooth degree-two map on the Riemann sphere given in complex coordinates by \(z\mapsto z^2\), followed by an embedding of the target, has singleton poles. Away from the poles it is locally injective on a connected dense set. Yet the half-turn \(z\mapsto-z\) preserves both the round metric and all measured weights, so no nonpolar point is accessible. Indeed a heat section centered there is not invariant under the half-turn. The criterion does not assert that failure of accessibility alone produces another realization.
