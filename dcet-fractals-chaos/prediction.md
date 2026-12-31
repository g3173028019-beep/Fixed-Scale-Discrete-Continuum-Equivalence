# A Cantor set in the probability of the next outcome

The [branching theorem](branching.md) concerns paths of a realization. Here the points of the fractal are real numbers computed from the **shared observation record**. Distance is ordinary absolute error in a forecast. The result uses neither a history metric nor a choice of edges in the comparison.

## The experiment and the precise claim

Use a nonconstant normalized real heat eigenletter \(f\) of mean zero at one allowed step \(K=e^{-tL}\), with \(Kf=rf\), \(0<r<1\). Choose a readout strength \(\epsilon>0\) with \(\epsilon\|f\|_\infty<1\). For each binary word define
\[
 p(s_1\ldots s_N)
 =2^{-N}\mathbb E\prod_{i=1}^N(1+\epsilon s_i f(X_i)),
                   \qquad s_i\in\{-1,1\}.                         \tag{1}
\]
Here \(X_i\) is the stationary heat chain. Expansion uses one letter at most at each time. Skipped positions give allowable positive gaps. Thus every exact all-order comparison gives **the very same numbers** on replacing \(f,X\) by \(g\) and its chain. They form a stationary, full-support probability law by the continuum representation. In either model where \(\epsilon\|\text{mark}\|_\infty<1\), one may implement the law by drawing independent signs conditionally on the path with probabilities \((1\pm\epsilon\,\text{mark})/2\). On the microscopic side this implementation can require a smaller strength. The computability of (1) from the record has no such extra requirement.

The binary readout is a choice. Its entire family of word laws is fixed by the equivalence. In particular one may compute the probability of the next plus by taking ratios of finite word probabilities, followed by an infinite-past limit at fixed spacing. The randomness of the readout alone gives the single prediction \(1/2\) at \(\epsilon=0\).

Take the smallest closed subspace containing the constants and invariant under \(K\) and multiplication by \(f\). Split it orthogonally as \(\mathbb R1\oplus\mathbb R f\oplus H\). Assume
\[
                          T=K|_H,\qquad \|T\|<r.                    \tag{2}
\]
This is simplicity of the slowest nonconstant mode **in this experiment**. For a square \(d\)-torus of period \(2\pi\), \(f=\sqrt2\cos x_1\) reaches the cosine series in one coordinate, with \(r=e^{-t}\) and \(\|T\|=r^4\). The ambient first eigenspace has dimension \(2d\). On the square four-torus the [base existence result H9](../dcet22/hom_low.md) supplies realizations in five coordinates at each of the steps considered here.

**Theorem 4.** Under (2), fix a step and take sufficiently small \(\epsilon>0\). The set of one-step forecasts over all infinite pasts, equivalently the support of the stationary forecast law, has the following geometry.

* For \(r\le1/2\) it is a Cantor subset of the real line. A single exact probability determines the entire past. Erasing the most recent sign defines a locally expanding map of this set conjugate to the full one-sided binary shift. Its topological entropy is \(\log 2\). Forward prediction given the next sign has two contracting branches.
* For \(r>1/2\) the forecast set is a nondegenerate closed interval and some forecasts have multiple pasts.
* At \(r=1/2\) the gap between the two first-level forecast sets has width \(\epsilon^4+O(\epsilon^6)\). In a neighborhood of \(1/2\) the gap between their convex hulls changes sign at \(r_*(\epsilon)=1/2+\epsilon^2/2+O(\epsilon^4)\) as time varies. The moving threshold concerns the **first split**. The [cosine analysis](transition.md) distinguishes it from the thresholds for injectivity and interval support.

In the separated case, set \(L_0=|\log r|\) and \(\alpha=\log 2/L_0\). The dimension of the support tends to \(\alpha\) as \(\epsilon\downarrow0\), even though the support shrinks to a point. Both the Cantor construction and expansion hold at each fixed admissible small positive strength. The [dimension analysis](dimensions.md) gives corrections, the stationary dimension, and a strict gap between them.

## Proof by normalized heat evolution

Write a predicted density relative to volume as \(1+\epsilon v\), with \(\int v=0\). Let \(A(v)=\langle f,v\rangle\), \(B(v)=v-A(v)f\), \(m=\int f^3\), \(d=f^2-1-mf\). After observing \(s\), multiply by its likelihood, normalize, and apply \(K\). The next scaled density and the current plus probability are
\[
 F_s(v)=\frac{K[v+s f+s\epsilon(fv-A(v))]}{1+s\epsilon^2 A(v)},
 \qquad p_+(v)=\frac{1+\epsilon^2 A(v)}2.                         \tag{3}
\]
In coordinates \(A,B\), with \(Q\) the projection onto \(H\), the two components of \(F_s\) are
\[
 \frac{r[A+s+s\epsilon(mA+\langle d,B\rangle)]}{1+s\epsilon^2 A},
 \qquad
 \frac{T[B+s\epsilon(dA+Q(fB))]}{1+s\epsilon^2 A}.                 \tag{4}
\]
Take a fixed \(L^2\) ball of radius strictly larger than \(r/(1-r)\) in the centered part of the restricted space (2). At zero strength these are affine contractions with Lipschitz constant \(r\) and strict inward margin. Bounded multiplication and the denominator bound give uniform \(C^1\) perturbations of size \(O(\epsilon)\). For small strength they still act on the ball with common contraction constant \(\kappa<1\). For a past \(z=(s_0,s_1,\ldots)\), newest first, write \(\sigma z=(s_1,s_2,\ldots)\). The uniform limit
\[
              v(z)=\lim_{k\to\infty} F_{s_0}\cdots F_{s_{k-1}}(0)
\]
is continuous, satisfies \(v(z)=F_{s_0}v(\sigma z)\), and gives the limits of the finite ratios from (1). It gives a version of the conditional forecast on every past by uniform convergence of the finite predictors. Every finite cylinder has positive probability, so the image is exactly the support. Uniformly in the past,
\[
          A(v(z))=\sum_{j\ge0}r^{j+1}s_j+O(\epsilon),
                    \qquad B(v(z))=O(\epsilon).                    \tag{5}
\]
For \(B\), the second recurrence in (4) first gives the bound by contraction. The first recurrence then gives the expansion for \(A\).

### Preserving order at every depth

For any fixed sufficiently large \(C\), and then sufficiently small \(\epsilon\), the differences with
\[
                      \Delta A>0,\qquad
                      \|\Delta B\|\le C\epsilon\,\Delta A           \tag{6}
\]
remain in this cone under either common branch. The new first component is between \((r-C_1\epsilon)\Delta A\) and \((r+C_1\epsilon)\Delta A\). Indeed the derivative blocks in (4) have sizes \(r+O(\epsilon), O(\epsilon), O(\epsilon), T+O(\epsilon)\), respectively, with the first entry a scalar. Apply them along the joining segment and use \(\|T\|<r\). If \(m=0\), the error in the first factor improves to \(O(\epsilon^2)\) inside the cone.

Changing a single sign from minus to plus at a fixed older tail yields a difference in (6), since its initial first component is \(2r+O(\epsilon)\) and the other component is \(O(\epsilon)\). More recent common signs preserve the cone. By changing finitely many signs and taking limits, coordinatewise order always gives the closed cone. In particular each finite prefix has its extreme forecast values on the tails consisting entirely of minuses and entirely of pluses.

Let \(v_+\), \(v_-\) denote the two constant-sign fixed points, \(a_\pm=A(v_\pm)\). The signed first-level separation in the \(A\) coordinate is
\[
   D=A(F_+ v_-)-A(F_- v_+)
     =2r\frac{1-2r}{1-r}+O(\epsilon).
\]
For fixed \(r<1/2\), the vector difference is in (6). Every opposite-sign pair is the sum of this difference and two coordinatewise-ordered differences. Consequently order is lexicographic, and (6) applies at each common prefix. For fixed \(r>1/2\), the **reversed** extreme difference lies in (6). Hence the two child hulls overlap inside every prefix, with exterior endpoints fixed by the constant tails. The hulls shrink uniformly by contraction, so nested selection gives every point of the initial interval. Overlap also gives distinct pasts with the same forecast.

### The borderline case

The fixed point equations give an exact cancellation for opposite signs,
\[
          F_s v_{-s}
              =\frac{[2K-I+s\epsilon^2 a_{-s}I]v_{-s}}
                           {1+s\epsilon^2 a_{-s}} .                \tag{7}
\]
At \(r=1/2\), the two first components are \(s\epsilon^2 a_{-s}^2/(1+s\epsilon^2 a_{-s})\). Since \(a_\pm=\pm1+O(\epsilon)\), their difference is \(2\epsilon^2+O(\epsilon^3)\). The probability difference is \(\epsilon^2 D/2\).

To control deeper gaps one needs the transverse difference as well. For \(R=r/(1-r)\), the two fixed points have
\[
 B(v_s)=\epsilon R(I-T)^{-1}T d+O(\epsilon^2).
\]
In general the difference of these transverse coordinates can be of order \(\epsilon^2\). We therefore use a slightly wider cone in the next paragraph.

At \(r=1/2\) the vector between the two inner endpoints has \(\Delta A\asymp\epsilon^2\), \(\|\Delta B\|=O(\epsilon^2)\) by (7). Choose a **fixed** slope \(C_0\) large enough to include it and the narrow cone (6). The block estimates and \(\|T\|<r\) show that \(\|\Delta B\|\le C_0\Delta A\) is preserved and the first-coordinate factor is \(r+O(\epsilon)\) on it. This proves strict order through all depths. In fact the slope after \(j\) common steps is at most \(C_2(\epsilon+\theta^j)\) with \(\|T\|/r<\theta<1\), by the same block estimates. This decay is used in the dimension calculation.

The constant fixed points depend analytically on \(\epsilon,r\) near the borderline by contraction, with \(K\) varying through positive heat times. Reversing all signs and \(\epsilon\) changes \(v\) to \(-v\), so \(D\) is even in \(\epsilon\). At \((r,\epsilon)=(1/2,0)\) its derivative in \(r\) is \(-4\), and the quadratic coefficient is \(2\). The claimed moving threshold follows by implicit differentiation.

### Reading the past from a probability

In the separated cases opposite first signs give a positive gap, and all common prefixes preserve strict order with first-coordinate factors in \([r-O(\epsilon),r+O(\epsilon)]\subset(0,1)\). The continuous coding is injective from a compact binary space, hence a homeomorphism onto a Cantor set. Deleting a sign expands within each first-level piece by a factor uniformly larger than one. The entropy and the density of periodic points follow from the full shift. Covering by cylinders and assigning equal binary masses squeeze the dimension between \(\log 2/|\log(r-O(\epsilon))|\) and \(\log 2/|\log(r+O(\epsilon))|\), with positive error bounds chosen on each side. The positive Lyapunov expansion here is for the inverse operation of forgetting the latest sign. Updating a forecast with a known sign contracts it.

The calculation is a heat-operator version of the general connection between predictive states and iterated function systems. For background see [Jurgens and Crutchfield](https://arxiv.org/abs/2105.07294) and [Luo and Guo](https://www.eecs.northwestern.edu/~dguo/publications/LuoGuo09IT.pdf). The argument above works directly on a possibly infinite-dimensional heat space.
