# The largest conditional heat return as a smooth dimension test

There is a dimension certificate that does not require a regular observation quotient, spectral finiteness of marks, directed placement, or a complete band. It distinguishes the least possible smooth dimension of some laws from their ordinary gradient rank. Throughout the comparison class is closed connected smooth Riemannian manifolds, with probability volume and the ordinary heat semigroup.

## 1. An observable norm of a two-time table

Let \(F:M\to\mathbb R^l\) be any finite tuple of smooth measured functions and write \(\mu\) for probability volume. Assume the mixed word data of [SR](sumrank.md) with a positive accumulation point in the allowed gaps. Only the continuum side is needed. The joint laws of \(F(X_0),F(X_t)\) for every \(t>0\) are intrinsic. Indeed words are separately analytic in positive gaps by the heat spectral theorem. Continue one gap at a time, then send all but the gap between two prescribed blocks to zero. This yields the mixed moments of the two vectors by strong continuity and bounded multiplication. Compact support determines the joint law. This continuation is exact and has no finite-precision claim. One fixed heat step with all integer waits also suffices, since correlations of a pair of word vectors at integer waits determine a finite signed spectral measure on \([0,1]\) by the moment theorem. The zeroth moment can be recovered from positive moments alone since the heat operator has zero kernel. Thus the same replacement works independently at every gap.

For a nonnegative continuous function \(f\) on the measured image with \(\int f(F)\,d\mu=1\), put \(\sigma_f=f(F)\mu\). Define
\[
             B_F(t)=\sup_f\langle f(F),e^{-tL} f(F)\rangle_\mu,
       \qquad
             D_F=\limsup_{t\downarrow0}
                     \frac{2\log B_F(t)}{\log(1/t)} .              \tag{HD1}
\]
The measurement data give both the normalization and the objective. In particular this operation is valid even when a reached-space isometry has no known multiplicative extension. One can also use the essential supremum of the two-time joint density relative to the product of its marginals. The density exists and is bounded at fixed time by the ambient heat bound. Cauchy–Schwarz for the positive heat operator bounds every separately normalized pair by \(B_F(t)\). Approximate rectangle indicators by continuous functions and use shrinking partitions of the compact image to prove equality.

## 2. An exact concentration formula

**Theorem HD.** Write \(d=\dim M\). Let \(\mathcal C_F\) be the weak closure of the measures \(\sigma_f\) on \(M\). Then
\[
 \lim_{t\downarrow0}(4\pi t)^{d/2} B_F(t)
     =\operatorname{vol}(M)
        \max_{\sigma\in\mathcal C_F}
                         \sum_{x\in M}\sigma\{x\}^2 .             \tag{HD2}
\]
In particular \(D_F\le d\) in every smooth realization. If even one observational fiber is countable and nonempty, \(D_F=d\) and the least smooth dimension of this law is exactly \(d\). An isolated unique maximum of just one observed scalar suffices. A singleton fiber also determines the volume within realizations with a singleton fiber in the same units.

**Proof.** For the heat kernel \(K_t\) relative to \(\mu\), put
\[
                 R_t=(4\pi t)^{d/2} K_t/\operatorname{vol}(M).
\]
The [local heat parametrix on a closed manifold](https://canzani.web.unc.edu/wp-content/uploads/sites/12623/2016/08/Laplacian.pdf#page=78) gives \(R_t(x,x)\to1\) uniformly, and \(R_t\to0\) uniformly away from the diagonal. Equivalently the latter follows by truncating the parametrix in a smaller normal neighborhood. Cauchy–Schwarz at the half step gives \(0\le R_t\le 1+o(1)\) uniformly.

At each fixed time continuity of the kernel on the compact space permits maximizing over \(\mathcal C_F\). For one fixed \(\sigma\), dominated convergence gives limit \((\sigma\otimes\sigma)(\mathrm{diag})\). Conversely choose a maximizing sequence of measures along times tending to zero attaining the upper limit. Pass to a weak limit \(\sigma\). For any fixed \(\delta>0\), use the uniform estimate off the closed \(\delta\)-neighborhood of the diagonal and the upper bound for weak convergence on closed sets. The upper limit is at most the product mass of that neighborhood for \(\sigma\). Let \(\delta\) decrease to zero. This gives exactly the diagonal mass, which equals the sum of squares in (HD2). The maximum exists also by upper semicontinuity of that mass.

If \(F^{-1}(y)\) is countable, normalize continuous bumps shrinking to \(y\). Full support permits the normalization. Any weak limit is supported on that fiber and has an atom. If the fiber is a singleton the maximum in (HD2) is exactly one. Comparing the intrinsic exponent with the upper bound for every competitor proves the conclusions. \(\square\)

This argument proves much more than the presence of one singular value. If a finite group of order \(b\) acts freely by isometries and \(F\) identifies exactly its orbits, the coefficient is \(\operatorname{vol}(M)/b\). Every limit is invariant, so any atom has mass at most \(1/b\), and shrinking onto one fiber attains that bound for the sum of squares. With finite nonfree groups the denominator is the least orbit size, by the same argument. The observation can therefore give strictly different leading coefficients at the same dimension and ambient volume.

## 3. How rank one can see any smooth dimension

For any \(d\ge1\), one smooth scalar with a unique maximum forces smooth dimension \(d\) from its complete binary law. This includes a single height on a round sphere and any single positive linear combination of the heights and one cosine from each circle of [DR](dimension-rectangle.md), after a small affine rescaling to a probability. The common top point is unique in the twisted quotient. This gives a proof of the smooth lower bound without reconstructing the gradient coordinates, including when energies coincide. The proof does not assert that four measurements suffice for such a scalar.

The hypothesis also cannot simply be removed. Projecting \(M=B\times Z\) to a tuple separating the compact smooth base \(B\) yields exactly the law of the base. If \(Z\) has positive dimension, (HD2) has zero leading coefficient in dimension \(d\). Reapplying the theorem on \(B\) gives \(D_F=\dim B\). More generally the sharp conclusion from positivity in (HD2) is a sufficient test for minimality. Vanishing of that coefficient is not a construction of a smaller manifold. The limit in (HD2) is a computation with the already fixed continuum law. No spacing of the discrete placement occurs in it.
