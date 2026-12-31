# One stationary output process tests the exact placement dimension

A single stationary finite-alphabet law suffices for a necessary-and-sufficient test at every proposed integer \(n\). The test uses one reversible transition matrix on each finite candidate. It needs no tests of waiting rank, spectral values, hidden phase assignments, or identified letter vectors. The alphabet records two sorts of event, a band observation or a time label. Both occur with positive stationary probability, and **every finite word on the combined alphabet has positive probability**.

The target is the free high-time-rank question of [F](../dcet2/lead_frame.md) at positive spacing \(a\), for any nonconstant complete smooth heat band on a closed connected manifold. Times may change in reconstruction. No multiplicity or gradient-rank condition is used. This complements [the single-time test](finite-test.md), which uses just one physical sampling time and an extra local rank condition.

## 1. Defining the scalar data

For a proposed dimension \(n\), let \(l=n+1\), \(\omega_i=1/l\), and choose \(t_i=s\sqrt{p_i}\) for the first \(l\) primes and a positive integer \(s\). Their rational independence follows from the distinct square classes and independent sign automorphisms of the multiquadratic field. Put \(K_i=e^{-t_i L}\). Choose the readout \(a_{j,\pm}=(1\pm f_j/B)/(2b)\) for a positive integer \(B>\max\|f_j\|_\infty\). Fix \(\beta=1/3\).

The following auxiliary process specifies probabilities by a finite formula. Introduce one central copy of the smooth space and \(l\) peripheral copies, with masses \(1/2,\omega_i/2\) and the original normalized volume on each. The reversible transition \(T\) goes from the center to copy \(i\) by \(\omega_i K_i\) and from copy \(i\) to the center by \(K_i\). Observe the chain with one effective step
\[
                          P_0=(1-\beta)T+\beta T^2 .              \tag{49}
\]
At the center emit one of the \(2b\) observation symbols with likelihoods \(a_{j,\pm}\). On peripheral copy \(i\) emit the time label \(i\). All step sequences between copies have positive probabilities under (49). Every output word therefore has strictly positive probability. The outputs are stationary and reversible.

This is a way to **compute the target scalars**. Expand each effective step into one or two ordinary steps and sum over the finite lists of copies. Between two actual observations there is always a strictly positive total heat time. Every term uses only the given mixed words with their allowed gaps. An unknown microscopic model will be tested solely on its ordinary consecutive output probabilities.

## 2. The finite criterion

**Theorem 22.** The following are equivalent for each \(n\).

1. A complete all-order DCET comparison exists at spacing \(a\) in \(n\) coordinates for some list of rational rank greater than \(n\).
2. For some common positive integers \(s,B,C\), \(C\ge2\), at each stage \(j\ge1\) there is a finite stationary reversible hidden Markov model on a subset of \(a\mathbb Z^n\cap[-aCj,aCj]^n\), jump cap \(Ca\), arbitrary state-dependent emission probabilities on the combined alphabet, and
   \[
      \pi(N_{Ca}(U)\setminus U)\ge C^{-1}\pi(U)
                       \quad (0<\pi(U)\le1/2).
   \]
   Its probabilities of consecutive output words through length \(\lfloor\log_{2b+l}(j+1)\rfloor\) agree with those of (49) within \(2^{-j}\) individually.
3. The same approximation is possible with a uniform positive centered upper spectral gap for the candidate matrix itself in place of the spatial expansion, with a possible change of \(C\).

It suffices that the stages be unbounded with the same outer integers. One may instead test all words through length \(j\) with the same accuracy. For the shorter horizon, the test uses \(O(j)\) scalar input probabilities of (49) and polynomially many real variables and constraints at fixed outer integers. It is an infinite hierarchy of finite tests. The least passing integer is the exact free placement minimum.

For the size statement, use version 3, permit zero masses on unused lattice points, impose detailed balance, and express the centered upper gap \(1/C\) by factoring
\[
  (1-1/C)\operatorname{diag}(\pi)+C^{-1}\pi\pi^\top
           -\operatorname{diag}(\pi)P=V V^\top .
\]
Use intermediate vector variables to compute word probabilities by matrix multiplication. Unused sites may be filled with holding. The polynomial claim is about size in real arithmetic. The number of ordinary original mixed words used in expanding the \(O(j)\) combined probabilities is also polynomial at fixed alphabet and time list because each expansion has at most exponential size in the word length.

## 3. Existence gives finite tests

By F choose an exact model at the \(t_i\) for sufficiently large integer \(s\), with common bounded marks and positive semidefinite steps. Choose \(B\) large so the observation symbols are genuine probabilities there. Form the same auxiliary chain. It matches every output word by expansion. The additional copies have bounded multiplicity and can be placed at bounded offsets after a fixed dilation. The effective jump ratio stays bounded.

There is a centered upper spectral gap. In the direct sum decomposition the off-diagonal part of \(T\) is the map from central functions to the tuple of their heat images, and its adjoint. Its norm on mean-zero central functions is at most \(\max_i e^{-t_i\lambda_1}<1\) by positive semidefiniteness and the complete cutoff, where \(\lambda_1\) is the first positive energy. On copywise constants the phase eigenvalues are \(1,-1,0\). The scalar polynomial \(p(x)=(1-\beta)x+\beta x^2\) is strictly below one on \([-1,1)\). This gives the gap for (49). Clamp to lattice boxes by [CS](closure-review.md), using the same hidden transition as its own gap witness, with a radius factor large enough that the stationary boundary mass times the tested length is at most \(2^{-j}\) by the exponential tail. Compression retains the upper gap by pullback. This proves 3 and then 2 by testing the gap on indicators.

## 4. The observed word law forces the center

For a short proof, code the two kinds of output by a sign. Its conditional mean given the hidden site has norm at most one. The first two lag correlations are \(2\beta-1\) and \((2\beta-1)^2\). Reversibility and equality in Cauchy force the conditional mean to have norm one. This identifies the two sides. See [the three-letter argument](tagged-review.md) for the full reduction and its quantitative version. We give the operator proof as it also explains the role of the kernel of (49).

Assume 2. The packing, tightness and limiting argument of CS gives an exact countable stationary reversible model \(P\) of the combined word law in the proposed dimension, with an auxiliary reversible finite-jump operator \(B_0\) of centered upper gap. This uses only convergence on every fixed word. All its retained sites have positive mass.

Here the continuum effective operator \(P_0\) has a kernel. Let \(\mathcal R\) be the closed span of propagated words on the auxiliary continuum, starting at one and ending with a propagation. Since \(\beta<1/2\), \(\ker P_0=\ker T\). The space \(\mathcal R\subset(\ker P_0)^\perp\) reduces \(P_0\), and \(P_0\) is injective on it. For a target emission multiplier \(D\), \(P_0 D\mathcal R\subset\mathcal R\), so
\[
                    P_0 D|_{\mathcal R}=P_0 \Pi_\mathcal R D|_{\mathcal R}.
\]
Reversing one half of each word pair gives the usual Gram isometry \(J:\mathcal R\to L^2(\pi)\), with \(PJ=JP_0\), \(P\widehat D J=JP_0 D\) on this space and \(J1=1\). Hats refer to raw hidden probabilities. Taking the adjoint of the first identity and cancelling \(P_0\) on \(\mathcal R\) gives
\[
                           J^*\widehat D J=\Pi_\mathcal R D|_\mathcal R .
                                                                    \tag{50}
\]

Let \(H\) be the indicator of the center, the sum of observation likelihoods. Multiplication by \(H\) preserves \((\ker T)^\perp\), since a vector killed by \(T\) has zero central component by heat injectivity. It therefore preserves \(\mathcal R\): for \(v\in\mathcal R\), \(P_0 Hv\in\mathcal R\) and \(Hv\in(\ker P_0)^\perp\), which suffices by reduction. Thus \(H\) acts as an orthogonal projection on \(\mathcal R\). Since \(0\le\widehat H\le1\), (50) forces \(J(H\mathcal R)\) to be supported on sites with \(\widehat H=1\), and \(J((1-H)\mathcal R)\) on sites with \(\widehat H=0\). As \(J1=1\), these sites exhaust the model and \(\widehat H=JH\). The center and its exterior, denoted \(C,D\), each have mass \(1/2\). Applying \(P\) to \(JH\) shows that the probability of changing side equals \(1-\beta\) at **every** site.

## 5. Recovering reversible steps, including their row sums

Let \(\widehat D_i\) multiply by the probability of the peripheral symbol \(i\). It vanishes on \(C\). Write \(P_{CD}\) for the block from functions on \(D\) to functions on \(C\) and \(P_{DC}\) for its adjoint in the unnormalized restricted stationary measures. On \(C\) put
\[
              R_i=\frac{P_{CD}\widehat D_i P_{DC}}
                                {(1-\beta)^2\omega_i}.             \tag{51}
\]
These are nonnegative self-adjoint matrices. No determinism of individual peripheral symbols is needed. Indeed \(P_{DC}1=(1-\beta)1_D\). On the continuum \(H P_0 D_i1=(1-\beta)\omega_i H\), since only the single-step term goes from the center to a peripheral copy. By \(P\widehat D_i1=JP_0D_i1\) and the center projection already identified, \(P_{CD}\widehat D_i1_D=(1-\beta)\omega_i1_C\). This proves \(R_i1=1\). They have twice the old jump bound and share the normalized central law.

Now test an ordinary word consisting of observation symbols separated by exactly one peripheral tag each. Its probability is
\[
          \tfrac12\,(1-\beta)^{2k}
                    \prod_{j=1}^k\omega_{i_j}
\]
times the stationary word probability at the center under the successive \(R_{i_j}\), where \(k\) is the number of tags. The continuum factor is the same with \(R_i\) replaced by \(K_i^2\). Division gives exact mixed word agreement at times \(2t_i\), including every composition by summing over unwanted observations. The observation emissions on \(C\) sum to one.

The auxiliary gap survives on the center. Use the full stationary chain \(B_0\), if necessary made lazy to keep a gap and nonnegative spectrum. Send \(x\in C\) to itself and \(x\in D\) to a central site with probabilities \(P_{DC}(x,\cdot)/(1-\beta)\). More precisely let \(L\) be the operator of conditional expectation under this assignment. It sends constants to constants. The output law is \(2\pi|_C\) by detailed balance, so \(L\) is a contraction and \(L^*1=1\). Then \(L^*B_0L\) is a reversible transition on \(C\), of bounded jumps and centered upper norm bound at most \(1-g\) for some \(g>0\). The assignment moves by at most one original jump. The gap estimate uses only the contraction inequality and preservation of the mean.

We now have an atomic model of the mixed output law at \(n+1\) independent times and the auxiliary gap. The proof of [CS](closure-review.md) applies verbatim: recover the reached isometry, bound each row's spectral support by interpolation, correct the unobserved gap with the unit selector and use F. This gives an exact all-order comparison in the same \(n\) dimensions, at freely chosen high-rank times. This completes Theorem 22.

## 6. Consequences for the interpretation of one experiment

The observed marks force the two sides by the equality case of a positive compression. The two transitions through a selected tag then give a genuine stochastic step without requiring a hidden identification of the tags. Even though positivity of every word avoids forbidden short patterns, the entire record still detects a rigid projection. The same proof applies to an exact reversible hidden realization without an auxiliary gap up through (51). In that case the spatial exclusions from [Theorem 13](word-closure.md) and the [geodesic entropy obstruction](hidden-geodesics.md) already hold.

The freedom to design this **single** scalar output process is important. The microscopic transition kernels are unknown, the local assignment of observation and time symbols is unknown, and there is no spectral hypothesis on the named observation transition in version 2. The target scalars combine measurements at multiple times. This is distinct from the genuinely single-heat-time hierarchy [Theorem 16](finite-test.md).

One can also have a purely local spatial test by using the longer, length-\(j\) accuracy condition together with [CE1](closure-extension.md). Its proof needs exponential concentration of empirical word frequencies in the target stream. For (49) the combined state-and-symbol chain has a common one-step minorant: every pair of copies communicates with a smooth kernel of positive minimum by either \(T\) or \(T^2\), and then emits with the target site's symbol law. Apply the conditioning argument of CE to extract an exact countable output model with the auxiliary gap. Sections 4–5 above finish the proof. The polynomial-size version in §2 already follows with the simpler global mass condition.
