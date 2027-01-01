# Independent audit of the support and calibration inverses

I found no unresolved proof error in [R1–R4](rigidity.md) or [A1–A2](affine.md) under their stated hypotheses. The two results use different data. R1 operates on an endpoint germ in the weak one-cosine family. A1 operates on the full support up to affine equivalence in the small-width reversible class, with its probability range in a fixed compact interval above one half.

## The unlabelled tree and torus calculations

1. **Width estimates.** On the shell \(|k|_1=j\), the raising incidence matrix for \(f_d\) has column sum at most \(\sqrt{2d}\) and row sum at most \((j+1)/\sqrt{2d}\). After heat, the shell estimates are summable in operator norm even on a common complex neighborhood with \(|r|<1\). The slopes of the endpoint secants at zero strength vanish, so their common-prefix log scale differences form a normally convergent geometric sum. This gives the uniform analyticity used in (R2). A history first leaving the constant-plus prefix at depth \(N\) has distance from the top comparable to \(W_{+^N}\), regardless of overlap further inside, since the opposite child misses the maximum by \((1-R_{+^N,-})W_{+^N}\). This validates (R3).
2. **Holes.** The strict placement of finite roots below the infinite all-plus root is exactly the ordering established in [the frozen transition proof, §2](../dcet-fractals-chaos/transition.md). The mean-value estimate in (R4) has error proportional to \(r_U-r\). An additive error would fail close to filling. The leading score is \(\gamma/(q+\gamma/2)\), with \(q+\gamma/2=1/2+O(s)\) even when \(r\) is well below \(1/2\). A first minus before the chosen depth loses at least \((1-r-O(s))W_{+^k}\) in position while its width is at most \((r+O(s))W_{+^k}\). This gives the strict score separation at each fixed noninterval parameter. Endpoint differentiability controls the error in a score absolutely, which suffices even when a particular hole is narrow.
3. **Taylor terms and integer separation.** Substitution in the fixed-state and slope equations gives
   \[
   [s]M=(rR E-R^2)/(1-r),\qquad
   [s]q=r\left[-1-2R+2(1-P)R+\frac{P r^3}{2(1-r^3)}\right].
   \]
   In the signed four-input sum the initial transverse difference is \(4RTD\). Its contribution to \([s]H\) is \(2\langle D,T(I-T/r)^{-1}D\rangle\), and the square term subtracts \(4rR\). These simplify to (R6). At order \(s\) in the stationary second moment the degree-three sign polynomial is orthogonal to the degree-one polynomial for fair signs, giving (R7). The degree-\(k\) bound in \(P\) follows from \(P^{j-a}\prod_{i=0}^{a-1}(1-iP)\) for a \(2j\)-letter partition into \(a\) coordinate groups. The derivative bound for a degree-\(k\) polynomial on \([0,1/(16k^3)]\) gives an \(O(k^6)\) Lipschitz bound on the reciprocal integers, so the Taylor comparison remains valid between neighboring arbitrarily large dimensions. The coefficient of \(sP\) after subtracting \(V_0(q)\) simplifies to (R8), with its strict negative sign.
4. **Tree recovery.** In R3 the large-gap decision excludes class 3 when necessary. In the other branch a class-2 competitor satisfies \(|R_{w,\sigma}-1/2|\le(\delta_0+\delta_0/1.6)/2<\delta_0\). For the small-gap search the two previous centers determine the next center and scale with relative errors \(O(\delta_0)\) measured in the local parent width. No iteration of approximate centers is needed, since the winning gap at each stage is read exactly from the set. The direct-child center distance \(0.49^2 l_j\) exceeds the search window, while every deeper gap has length at most \(0.51^2 g l_j\). For R4, the zero-strength ratio is at most \(r\) because it is a weighted average of spectral multipliers in \([0,r]\). The fixed cone in [I4](inverse.md) controls the extra terminal projection onto \(u\). Positivity of the sampled operator is used here.

## The affine calibration argument

1. **Spectral determinant.** For a cubic extremizer \(e\), if \(e^2\) had only energies \(0,a,2a\), the product rule would give \(|\nabla e|^2=a(1+c e/2)\). Its distinct extreme values cannot both be zeros of this affine function. The functional in A2 satisfies
   \[
      (2l+l^2)(x^2-x)-(1+2l)(x^3-x)+(x^4-x)
                           =x(x-1)(x-l)^2.
   \]
   The extra spectral mass thus gives a strict sign. At a fixed tilt the expansion in powers of the stride is absolutely summable at stride one. Every product rate above a fixed positive bound uses only finitely many positive eigenvalues and finitely many exponents of the first centered multiplier. Hence the leading nonzero rate cannot be cancelled for all large strides.
2. **Time reversal.** At the center of a length \(2m+i+j+1\) block the fair test polynomial is antisymmetric under reversal. The chain rule drops all summands starting after index \(m\), and the sum of the finite-conditioning errors for the rest is geometrically small. At degree four in the predictor the three-distinct-sign coefficient consists of the fourfold moment minus all three pairings. In the square of the leading centered predictor, the \(\sigma_0\) factor leaves only the \(k=0\) term in (A5), producing \(2c^2D\) with the sign in (A7).
3. **Large and small calibrations.** At zero strength the pair finite differences of \(B\) in A1 §3 have orders \(v^2 r^5\) and \(v^2 r^4\). The sum from \(A\) is \(O(v^3 r^7)=O(v^2 r^6)\) by the range bound. This excludes all nonzero limiting scales at fixed sufficiently large stride. Near zero the normalized quadratic log term is
   \[
    -t'\big[(1+\theta^2)/4+\theta\sigma_0/2\big]X^2 .
   \]
   Keeping \(\theta\) away from zero and the probability away from both endpoints gives the uniform Lipschitz remainder used in (A10). Independence of \(E,D\) then forces both differences to vanish. The conditioning of this linear system may depend strongly on the chosen stride. The conclusion is exact identifiability.

The audit checks the written arguments, not priority or finite-precision stability. Neither the support theorem nor the calibration theorem alone supplies an absolute Riemannian length unit.
