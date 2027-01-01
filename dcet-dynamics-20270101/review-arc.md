# Proof checks for the distribution curves and the angular set

I found no blocking error in [G](curve.md), [GL](arc.md) or [AS](angular-set.md) under their stated hypotheses. The checks below concern the mathematical arguments. They do not assess priority. A separate [extension](germ.md) gives a direct proof below \(C^1\) for heat curves, and identifies cases of both rigidity and nontrivial symmetry for subarcs of one curve.

## 1. Distribution graphs

[Hochman, Theorem 1.1, pp. 3–4](https://arxiv.org/pdf/1008.3548) supplies precisely the uniform integer used in G. For an ergodic base-two measure of intermediate dimension the integer depends on the source measure. In self-equivalence the slope set is \(\{\pm 2^{j/N}:j\in\mathbb Z\}\). For a second ergodic measure the statement introduces one multiplicative factor for the given comparison. The paper explicitly permits local maps. The distinction matters when applying the result separately on compact sets of differentiability.

The dimension argument in G is valid even for arbitrarily uneven neighboring weights. Summing the three-cell masses over all cells counts total mass at most three times, giving the displayed exponential exceptional-set estimate. Full symbolic support and a uniform conditional bound away from zero and one exclude dyadic atoms. Outside the fair law the Stieltjes and length increments are mutually singular, both supported on the whole interval. The two-column argument uses positivity after orienting the target, so opposite signed increments cannot cancel across the two source measures.

In (G1), continuity at a nondyadic point means continuity of the conditional probability after coding by binary digits. On a compact set missing the dyadics, for any fixed prefix length the minimum distance from the finitely many relevant dyadic boundaries is positive. This yields the uniform secant estimate for Whitney extension. On an interpolation gap of length \(l\) with endpoint derivatives \(a,b\), chord slope \(s\), and linear ramps of length \(\tau l\) at each end, the plateau derivative is
\[
                    \frac{s-\tau(a+b)/2}{1-\tau}.
\]
A sufficiently small common \(\tau>0\) works from the uniform upper and lower derivative and chord bounds. Coalescence as gaps shrink gives a continuous derivative also at accumulation points. The uniform lattice conclusion now extends to all symbolic tails, retaining both expansions at each dyadic. The positive recursion giving finite memory is valid because each prepended continuation uses identical weights for tails sharing the initial determining prefix.

## 2. Arc localization

The translated-restriction argument in GL works on the circle, including when translations cross zero. If \(T(x)=2x\bmod1\), then \(T_*^j(f\mu)\to\mu\) weakly for every probability density \(f\) by mixing, first for simple \(f\), then in \(L^1\). On a sufficiently short real interval dyadic translations use only finitely many prefix replacements. Both slope and reciprocal thus have denominators a power of two in reduced form. The final use of trivial rotations yields one common limit of the doubled intercepts, necessarily zero, hence a dyadic intercept.

For the anti-diagonal case the derivative ratio is correct, including the factor \(g_w(iz)/g_w(z)\). The continuous transfer in GL can fail to descend to the interval, so only finite memory is deduced locally. That is sufficient. Infinite rank of the central-blank matrix follows since propagating a half-word includes an exterior heat factor and those half-words span a reducing space for the injective heat operator. Canceling that factor by reduction and density yields multiplier invariance, hence every polynomial in the nonconstant sensor. Markov order \(l\) would instead give rank at most \(2^l\).

For the rotation test each product of length \(j\) with \(k\) changes admits at least \(k/2\) disjoint adjacent switches by taking alternate edges on each maximal switching run. The strict norm loss for such a pair uses compact norm attainment and simplicity of the distinct top lines. Every bounded number of neighbors of the dyadic cell at a fixed nondyadic point shares an arbitrarily long prefix with that point for sufficiently large \(j\). Hence the mass comparison also works at points with arbitrarily long terminal runs. Once a dyadic symmetry yields the half-turn, changing only the first bit preserves the law, forcing its conditional distribution given the tail to be fair.

The phrase about preserving orientation at the end of GL concerns the **ambient plane map**. A positive determinant rules out the axis interchange. It still allows simultaneous reversal of both axes.

## 3. Angular sets

The image lemma in AS survives loss of bounded invertibility. If \(Bx=sAy\), the stated lower bound on \(R(y)\) divided by \(R(x)\) is
\[
        \frac{\langle Ax,x\rangle\langle Ay,y\rangle}
             {\langle Ax,y\rangle^2}.
\]
It exceeds one unless the two unit vectors coincide, since a negative multiple is excluded by the pairing. On the compact sphere subset, both limiting quotients along a moving orbit are attained at fixed points and are distinct. Distinct fixed-point values force zero cross pairing by self-adjointness. This proves the lemma without passing to an unbounded inverse. Dense span follows as in [M, §2](multiplicity.md), using positivity of a point's constant component, reduction by the heat step, and cancellation on the dense square-root range.

Normalizing by the constant component in (AS3) is legitimate because the midpoint states are uniformly positive. In the centered ball of radius \(C\sqrt r\), the variation of the numerator is \(O(r)\) times the input variation. The denominator varies by \(O(\sqrt r)\) times that variation and stays bounded below. The numerator itself is \(O(\sqrt r)\), so the quotient is \(O(r)\)-Lipschitz there. This gives the asserted \(O(r^{3/2})\) diameters. Uniform conversion between normalized chord and angle near the unit gives the stated across-piece asymptotics. In particular the finite-chain partition really is intrinsic. For unknown alphabet size the additional half-threshold condition is needed for the asserted rule.

I checked the uncalibrated argument against (M6)–(M8). The polar factor is onto by injectivity of both factors and their adjoints. For the phase-conjugated generators, strong resolvent convergence on either presentation uses its own dense spectral core. A common smooth core is unnecessary. At common continuity points the crossed low/high projection estimate and its reverse identify the two gradient multipliers, since the strictly positive bounded scale commutes with each. This justifies using gradient Gram determinants after the rational sensor change.

The common compact coordinate image gives a homeomorphism. At regular points the inverse function theorem and the matched gradient Gram matrices give local isometries. Bypassing finitely many exceptional points by short spherical arcs, or matching the complementary intervals in dimension one, gives equality of global distances. One detail for smoothness at an exceptional point can be made explicit. Take \(d\) nearby points a normal-coordinate distance \(\rho\) away in orthogonal directions. On either side, after division by \(\rho\), the corresponding normal-coordinate vectors have unit lengths and mutual distances tending to \(\sqrt2\), by smoothness of the metric and preservation of the ambient distances. Their Gram matrix tends to the identity. Thus squared distances to the chosen points are independent smooth coordinates on both sides.

Finally the second constant vector has absolute value one by equality of the two volume distributions on the point-separating tuple. Positivity makes its sign constant. The equations \(Tc=c^{-1}\), \(\int c=\int c^{-1}\), and \((\int c)^2\le1\) force equality in Cauchy–Schwarz, hence \(c=1\). The immersion count uses one free symmetric derivative in each successively higher jet, including the case where the tested unit tangent is orthogonal to the sensor gradient. The nonzero symmetric evaluation is witnessed by a covector nonzero on both. The dimension count therefore applies away from critical points without an extra transversality assumption.
