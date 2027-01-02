# The first branching separator and its forecast geometry

A branch starts from a common unobserved stationary point. Conditional on it, run independent copies of the heat and emission experiment. A branch of gap \(s\) begins with a heat wait \(s\), then one or more ordinary observations. All times and the binary convention are common to the two [projective duals SD](small-dual.md). The two signs refer to their metrics \(g_\pm\).

**Main conclusions.** Two branches of arbitrary lengths, including full forecast coordinates, have identical laws. Three actual bits, one from each of three branches, can distinguish the geometries. Their first discrepancy at short gaps has an explicit cubic coefficient. A single calibrated analytic likelihood also permits a different protocol, retaining only the three ordinary scalar forecasts. The joint forecast laws separate even at an exact equality of the entropy and the leading filter contraction rate. Yet all finite-branch laws with a positive initial wait have bounded density ratios to the product of the same single-forecast law. Consequently dimensions and normalized mass pressures can completely conceal a distinction present in the probability distributions.

**Sharp transition.** For almost every multiplier on a short calibrated critical curve the scalar has interval-union support, singular law of exact dimension one and an almost sure inverse (DI). Nearby lower-entropy laws have dimension \(h/\chi\) and are invertible. On the higher-entropy side the law is absolutely continuous and the exact posterior loses \(h-\chi\) nats per sign (DT). All three regimes retain the three-forecast separator. Even the constant term of collision pressure distinguishes the alternatives (§9). In contrast the joint critical fixed-fraction prefix success law is a product of arcsine tails for either geometry (§11). The separate example DH in §10 transfers an unbounded hierarchy of necessary branch counts to scalar forecasts in dimension five.

## 1. An exact three-bit test

Write \(K_s^\pm=e^{s\Delta_\pm}\), with product probability volume, and let \(A_h(x)=\sum_i(X_i h)(x)S_i\) for a smooth basic scalar on the SD base. The harmonic unitary \(U\) of [T](transplant.md) commutes with all basic multipliers, fixes \(1\), and intertwines \(K_s^+\) with \(K_s^-\). One branch therefore gives identical probabilities. For two branches the probability is the inner product of their two conditional word functions on the root, again identical by unitarity. Equivalently the second program can be concatenated after reversal of the first. The equality extends to arbitrary measurable functions of both infinite records.

For three single readings of basic likelihoods \(h_1,h_2,h_3\) at gaps \(s_1,s_2,s_3\), the probability that all three designated letters occur is \(\int\prod_i K_{s_i}^\pm h_i\). Put
\[
   \mathfrak C(v_1,v_2,v_3)=
      \int v_1v_2v_3-\int(Uv_1)(Uv_2)(Uv_3)
\]
on smooth functions in the plus realization. This trilinear form vanishes whenever **one** input is basic, by commutation with basic multiplication and orthogonality. Thus one can subtract the fiber means of all three inputs before calculating it. By (SD2) the centered part of \(K_s^\pm h\) is
\[
                \mp 3\epsilon s\,q_{A_h}+O(s^2),
                \qquad q_A(z)=z^\top A z ,
\]
uniformly in position. The normalized sphere identity
\(\int q_A q_B q_C=8\operatorname{tr}(ABC)/105\)
for trace-free symmetric three-by-three matrices follows by pairing the six coordinates of a standard Gaussian, then dividing by its sixth radial moment \(3\cdot5\cdot7\). Consequently the difference, plus probability minus minus probability, is
\[
   -\frac{144}{35}\epsilon^3 s_1s_2s_3
       \int_X \operatorname{tr}(A_{h_1}A_{h_2}A_{h_3})\,d\mu_X
                  + O\big(s_1s_2s_3(s_1+s_2+s_3)\big).         \tag{DR1}
\]

This is already nonzero for \(h_1=h_2=h_3=h\) with a suitable binary probability. Indeed, writing \(a_i=X_i h\), the SD matrices give
\[
      \operatorname{tr}A_h^3
       =-\frac{a_3}{\sqrt3}\left(2a_3^2+
                                   \tfrac94(a_1^2+a_2^2)\right).
\]
At the flat base, \(h=\sin x_3+b\sin(2x_3)\) with \(b\ne0\) gives mean cubed coordinate derivative \(3b/2\). This persists under small metric changes. An affine scaling gives a valid probability. The nonvanishing condition is open and holds off a proper polynomial zero set in any trigonometric coefficient family containing this function. It can therefore be combined with the base-separating scalar condition in SD §2 and the full two-model classification. Three is simultaneously the least number of branches and the least total number of ordinary observed bits for this separation protocol.

The result is not confined to a new short clock. For a fixed such likelihood set \(s_1=s_2=s_3=s\). The difference \(D_3(s)\) is real analytic on \(s>0\), nonzero near zero and of one nonzero sign for sufficiently large \(s\). To prove the last assertion expand the three heat functions spectrally. The resulting series of exponentials is absolutely convergent away from zero by smoothness and heat estimates, with locally finite exponents. The first nonzero combined coefficient dominates at infinity. Such a coefficient exists since the series is not identically zero. There are therefore only finitely many exceptional positive gaps. Choose an integer \(k\) larger than the ratio of the largest to smallest exceptional gaps, or take \(k=1\) if there are none. For **every** fixed positive tick \(t\), at least one of the two three-bit comparisons at gaps \(t\) and \(kt\) distinguishes the models. Only the second comparison uses extra blanks.

Each alternative includes all its minimal-fiber submersions. Conditional word functions are pulled back along such a submersion and normalized volume projects to the base measure. Hence even higher-dimensional smooth competitors obey the branch probabilities of their selected sign.

## 2. What pressure cannot see

Let \(\nu\) be the common stationary law of one observed history at a fixed gap. Form \(k\) branches with a fixed strictly positive wait before the first reading on each, and let \(\nu_\pm^{[k]}\) be the joint record law. The heat kernels at these initial waits on the closed connected models are bounded above and bounded below by positive constants. Comparing the joint conditional law of the first hidden positions with the stationary product gives
\[
                        c_k\nu^{\otimes k}
                   \le \nu_\pm^{[k]}
                   \le C_k\nu^{\otimes k}.                       \tag{DR2}
\]
The constants may depend on the initial waits and \(k\), but not on record length. Every coordinatewise application of a common measurable statistic, in particular the actual forecast, preserves this comparison with the product of its ordinary law.

Thus for any fixed number of branches the supports, null sets, ball exponents and local dimensions agree wherever defined. On corresponding product cylinders of length \(n\), the logarithmic masses differ from the sums of single-branch logarithmic masses by \(O(1)\), uniformly in all records. For example for each real \(q\) the normalized log partition sum over these cylinders converges to \(k\) times the one-branch value whenever that value exists. The same assertion holds for common positive cylinder weights multiplied into the summands on both sides, with product additivity when those weights factor. Products of ball masses in the maximum metric give the analogous local statement after scalar forecasting. None of these conclusions requires separation of the forecast cylinders.

In particular any single-branch limit law for centered logarithmic masses at diverging fluctuation scale is insensitive to replacing the mass function by one of the boundedly comparable ones, at each fixed center. A distributional statement under a change in the law of the **center** needs its own argument. The pointwise ratio of a joint ball mass to the product of its marginal ball masses retains information that all these normalized logarithms discard.

## 3. A separator using three forecasts and no observed prefixes

Use the binary probability \(p+\theta q\), where \(q\) is smooth, basic and of mean zero, \(0<p<1\), and \(\theta>0\) is small. Both symbols have strictly interior probabilities. Let a branch have constant tick \(s>0\), with the same wait before its first observation. List its bits \(z_1,z_2,\ldots\) outward from the root. Use the **ordinary** forecast \(Y(z)\) of a plus at the root given that branch, computed ignoring the other branches. By reversibility this is the usual next-plus forecast from a past written newest first. The function and its stationary unbranched law are identical for both geometries.

Write \(K=K_s^+\) and
\[
      c_k=\langle q,K^k q\rangle,\qquad
      R_s(q)=\sum_{k\ge1} c_k K^k q,\qquad
      A_s(q)=\mathfrak C(R_s(q),R_s(q),R_s(q)).
\]
For three conditionally independent branches let
\[
                J_\pm=\mathbb E_\pm\prod_{i=1}^3(Y(z_i)-p).
\]
Here \(z_i\) denotes the full record on branch \(i\). Then
\[
           J_+-J_-=\frac{\theta^9}{[p(1-p)]^3}A_s(q)
                                                   +o(\theta^9). \tag{DR3}
\]
The error is uniform for \(p\) in compact subintervals of \((0,1)\), at each fixed \(s\).

**Proof.** Put \(\alpha_+=1/p,\ \alpha_-=-1/(1-p)\). On the centered real \(L^2\) space the conditional root density is \(1+\theta v_\theta(z)\). The one-symbol recursion \(v_\theta(az)=F_a(v_\theta(z))\) is
\[
 F_a(v)=\frac{K\big[v+\alpha_a q+
                    \theta\alpha_a(qv-\langle q,v\rangle 1)\big]}
                   {1+\theta^2\alpha_a\langle q,v\rangle}.
                                                                    \tag{DR4}
\]
Indeed Bayes multiplication is followed by one heat step. At zero strength the centered linear part \(K\) has norm strictly below one. On a sufficiently large fixed ball the maps are strict contractions mapping the ball into itself for small strength, by the displayed formula, uniformly for the indicated biases. All finite history iterates from zero are actual normalized densities in these coordinates, so the limit is the conditional density by martingale convergence. Heat smoothing in the last step gives uniform bounds in every fixed smooth norm. In particular
\[
     v_\theta(z)=\sum_{k\ge1}\alpha_{z_k}K^k q+O(\theta),\qquad
     Y(z)=p+\theta^2\langle q,v_\theta(z)\rangle .
\]
The first estimate follows by contraction comparison, then one smoothing step.

Let \(\nu_\theta\) denote the one-branch stationary law. Bayes reversal says that the record conditional on a root \(x\) has density \(1+\theta v_\theta(z)(x)\) relative to \(\nu_\theta\). Since \(\mathbb E Y=p\), the conditional mean of \(Y-p\) is therefore
\[
       \theta^3\int \langle q,v_\theta(z)\rangle
                               v_\theta(z)(x)\,d\nu_\theta(z).
\]
At zero strength the signs are independent, with \(\mathbb E\alpha=0,\ \mathbb E\alpha^2=1/[p(1-p)]\). Finite-block probabilities vary continuously with parameters and the tails of the expansion are uniformly geometric. Thus the integral converges uniformly in \(x\) to \(R_s(q)/[p(1-p)]\). On the other model the corresponding limit is \(UR_s(q)/[p(1-p)]\). Taking cubes and integrating proves (DR3). \(\square\)

### 3.1. Nonvanishing without a generic spectral assumption

Given a base scalar \(f\) as in §1, subtract its mean and fix any \(s_*>0\) for which \(\mathfrak C(K_{s_*}^+ f,K_{s_*}^+ f,K_{s_*}^+ f)\ne0\). We claim that \(A_{s_*}\) is a nonzero degree-nine polynomial functional on the smooth centered basic functions. For each \(N\) choose a nonzero real trigonometric basic function \(b_N\) orthogonal to every plus eigenfunction of energy at most \(N\). These are finitely many linear restrictions on an infinite-dimensional space. Rescale it so
\[
                \langle b_N,K_{s_*}^+ b_N\rangle=e^{s_*N/4}.
\]
Then \(K_{s_*}^+ b_N\to0\) smoothly, by splitting the time into \(1/2,1/4,1/4\) fractions for the given norm, high-frequency decay and smoothing. For \(q_N=f+b_N\), the first coefficient \(c_1(q_N)\) tends to infinity, since the cross term tends to zero. The coefficients for \(k\ge2\) are bounded by a summable geometric sequence independent of \(N\), using the norm of \(K_{s_*}^+q_N\) and the positive spectral gap. Thus
\[
                        R_{s_*}(q_N)/c_1(q_N)\longrightarrow K_{s_*}^+ f
\]
smoothly, proving the claim. The rescaled \(b_N\) need not themselves be likelihoods.

Take a finite-dimensional real trigonometric family containing a witness to this nonvanishing, the direct cubic example of §1 and the polynomial background needed in SD §2. Almost every member satisfies both nonvanishing tests and gradient separation, with centering after selection. One may impose any additional nonzero linear overlap condition on this space after enlarging it. For the resulting fixed \(q\), both \(A_s(q)\) and the direct three-bit defect are analytic in \(s>0\), by heat smoothing and local uniform convergence. Their zeros are isolated. Thus both protocols work at the same freely chosen gaps off a discrete set, for small positive strength. This proof of forecast separation has not used any decoding of histories.

## 4. A simple dominant mode in the five-dimensional examples

For the forecast geometry we want the first nonconstant heat eigenvalue simple and a basic \(q\) with nonzero overlap. Both are compatible with the asymmetric construction SD. This section verifies it directly, avoiding a generic simplicity assumption on constrained metrics.

Take rectangular inverse squared lengths \(1,\nu,\mu\) with \(\nu,\mu>1\) distinct. Use the divergence-free diagonal frame of SD §3 with exponents \(\tau H_i\), but replace the three functions there by
\[
    f_1=\rho w(x_2),\qquad f_2=\rho w(x_3),\qquad
    f_3=\cos x_1\cos x_2+\rho w(x_1),
    \qquad w(u)=\cos u+\cos(2u+\pi/4).
\]
Each is independent of its own coordinate. At \(\rho=0\) the two lowest positive modes of the unperturbed flat base are \(\exp(\pm i x_1)\) at energy one. For the perturbation in \(\tau\), write \(g=\cos x_1\cos x_2\). On functions independent of \(x_3\) the energy and mass forms, omitting a common constant, are
\[
       a_\tau(u,u)=\int e^{-\tau g/2}
                            (|u_{x_1}|^2+\nu |u_{x_2}|^2),
         \qquad m_\tau(u,u)=\int e^{\tau g/2}|u|^2 .
\]
They preserve that subspace. Let \(B_j\) be the coefficients of \(\tau^j\) in \(a_\tau-m_\tau\). The first-order block on the pair vanishes. The off-diagonal second-order splitting coefficient is
\[
       \left(B_2-B_1 B_{0,\perp}^{-1} B_1\right)_{+,-}
                     =-\frac1{32}-\frac1{32(\nu-1)}\ne0 .       \tag{DR5}
\]
Indeed the direct contribution uses \(\widehat{g^2}(2,0)=1/8\) and the factor \((-1-1)/8\). The intermediate modes common to both endpoints are \((0,\pm1)\), each with matrix elements \(-1/8\) to the two endpoints and denominator \(\nu-1\). The formula follows by eliminating the complement in the generalized eigenvalue equation near one. More explicitly its block is invertible there from \(H^1_\perp\) to \(H^{-1}_\perp\) by the initial spectral gap and the small form perturbation. Expanding the Schur complement gives the indicated second-order matrix and the shift term \(-(\lambda-1)I\), with higher-order errors after the vanishing first-order block. A Hermitian two-by-two matrix with this off-diagonal entry has distinct eigenvalues.

For small fixed nonzero \(\rho\) the splitting persists for sufficiently small positive \(\tau\). The first-order block remains zero. Indeed its diagonal entries are spatial means of mean-zero perturbations. The only pure frequency-two input in \(x_1\) comes from \(f_3\), for which the first-order off-diagonal kinetic and mass terms cancel exactly. The second-order coefficient varies continuously in \(\rho\). Also the base isometry exclusion of SD works, since averaging its linearized Ricci tensor down to each single angle removes the mixed cosine product, retaining the three asymmetric harmonics. At zero projective mixing the first positive energy of the product is then simple and basic, below the first vertical energy six. It remains simple for sufficiently small nonzero mixing \(\epsilon\), with a nonzero basic projection by continuity of the isolated spectral projection. The nonisometry proof of SD applies since the base Ricci norm is small. Full vertical bracket span holds for small \(\epsilon\) outside finitely many exceptions, by the nonzero leading bracket determinant argument of [PC §4.2](place-dual.md).

Write \(\Lambda_1<\Lambda_2\) for the first two distinct positive energies, \(\phi\) for a unit first eigenfunction of the plus model and \(\lambda=e^{-s\Lambda_1}\). Choose the centered scalar \(q\) from §3.1 with \(a=\langle q,\phi\rangle>0\), reversing the sign of \(\phi\) as needed. The other model has the identical spectral data and first eigenfunction \(U\phi\).

## 5. Forecast widths without a one-dimensional hidden state

Fix a gap \(s>0\), and allow biases in a compact subinterval of \((0,1)\). Use small positive strength. The affine normalization
\[
        T(z)=(Y(z)-p)/\theta^2=\langle q,v_\theta(z)\rangle
\]
does not affect recovery or logarithmic width rates. For a prefix \(w\) let \(F_w\) denote the composition of its maps in (DR4), first digit outermost, and put \(I_w=\operatorname{conv} T([w])\) in the real line. The scalar map is the actual forecast throughout.

**Width lemma.** There is a positive number
\[
                 d_w=\langle q,DF_w(0)\phi\rangle
\]
for every prefix, with \(|I_w|\asymp d_w\) uniformly in \(w\). On the two-sided shift of symbols there is a Hölder function \(\psi\) with
\[
     \log |I_w|=\sum_{i=1}^{|w|}\psi(\sigma^i z)+O(1),
                      \qquad \psi=\log\lambda+O(\theta),          \tag{DR6}
\]
for every extension \(z\) whose positions \(1,\ldots,|w|\) are \(w\), taking \(\psi\) at position zero before translation. The function varies continuously in the parameters. In particular \(\chi=-\int\psi\,d\nu_\theta\) is the almost sure width exponent of the actual scalar, using the stationary two-sided extension. The following support alternatives hold, for sufficiently small strength depending on the strict gap from \(1/2\).

* If \(\lambda<1/2\), the sibling hulls have a uniform positive relative gap. The support is a Cantor set. The law is exact dimensional of dimension \(h/\chi\), where \(h\) is the single-branch entropy rate. The forecast recovers the whole history.
* If \(\lambda>1/2\), the scalar support is a finite union of nondegenerate closed intervals. This is a support assertion and does not imply absolute continuity.

**Proof.** On the invariant centered ball, \(DF_a(v)=K+O(\theta)\) in operator norm, uniformly, and the derivative is Lipschitz in \(v\). The dual derivative maps on functionals normalized by their value at \(\phi\) are
\[
          u\longmapsto \frac{DF_a(v)^*u}
                                {\langle DF_a(v)^*u,\phi\rangle}.
\]
At zero strength these maps contract the affine plane \(\langle u,\phi\rangle=1\) toward \(\phi\) with factor \(e^{-s(\Lambda_2-\Lambda_1)}<1\). On a fixed sufficiently large ball about \(\phi\) in this plane containing \(q/a\), for small strength they have positive denominators, map the ball into itself and contract by some \(\gamma<1\). This follows by uniform \(C^1\) approximation there. Hence \(DF_w(0)^*q=d_w(\phi+e_w)\) with \(d_w>0\) and \(\|e_w\|\le C(\gamma^{|w|}+\theta)\).

The maps in (DR4) are affine fractional transformations. Their compositions are of the same form, with positive affine denominator on the ball. Dividing that denominator by its value at zero gives \(1+\ell_w(v)\), where \(|\ell_w(v)|\le C\theta^2\) uniformly in the length. Indeed its logarithmic ratio is a sum of logarithmic one-step denominator differences, at pairs of inputs contracted geometrically by the intervening suffix, and each log denominator is \(O(\theta^2)\)-Lipschitz. Consequently
\[
  T(wz)=\langle q,F_w(0)\rangle+
           d_w\,\frac{\langle\phi+e_w,v_\theta(z)\rangle}
                             {1+\ell_w(v_\theta(z))}.             \tag{DR7}
\]
Uniformly for all sufficiently long \(w\) the last quotient differs from
\[
                        a\sum_{k\ge1}\alpha_{z_k}\lambda^k
\]
by \(O(\gamma^{|w|}+\theta)\). This proves the width comparison for long words. The remaining finitely many widths are positive at zero strength since the normalized scalar there is \(\sum_k c_k\alpha_{z_k}\) with \(c_k>0\), and persist by continuity.

To obtain (DR6), use the stationary input \(v_\theta(z_{i+1}z_{i+2}\cdots)\) in the derivative at position \(i\). Transport a normalized dual direction from the infinite left through the positions preceding \(i\), using these inputs, and let \(\psi\) at position \(i\) be the log denominator for position \(i\) of this transport. The two contractions give a Hölder function. Explicitly, agreement on \(2n+1\) central symbols makes the most recent \(n\) derivative inputs differ by at most a geometric bound determined by the right tail. Errors further to the left are suppressed by \(\gamma^n\). The resulting finite-window approximants converge uniformly also in the allowed parameters. In the finite product starting from \(q/a\), the left boundary changes the sum of log denominators by \(O(\sum_j\gamma^j)\). Replacing the infinite right input by zero at the terminal boundary changes derivative inputs by a sequence with uniformly bounded geometric sum. The contraction recurrence for the normalized dual directions multiplies this sum by at most a fixed constant. The chain rule and the fixed factor \(a\) now give (DR6). Ergodicity follows from ordinary heat mixing. The rate is intrinsic since the cylinder hulls are read from the single-history forecast law with its symbolic prefixes.

The two first-symbol hulls of the limiting series in (DR7) have relative gap \(1-2\lambda\), counting overlap as a negative gap. Thus the asserted strict gap or strict overlap persists after every sufficiently long prefix, uniformly for small strength. In the gap case the finitely many shorter prefixes also have positive gap at zero strength since \(c_{k+1}\le\lambda c_k\). This gives uniform relative separation. All cylinders shrink geometrically by the initial contraction. Distances between coded points with common prefix \(w\) and differing next signs are then comparable to \(|I_w|\). The almost sure mass exponent \(-h\) per symbol and (DR6) give exact dimension \(h/\chi\) by comparison with nested cylinders. In the overlap case the two child hulls fill every sufficiently deep parent hull. Continuing through nested children realizes each point in that parent, by geometric shrinking. There are only finitely many such parents at the first required depth. \(\square\)

## 6. Exact critical balance with a singular forecast law

**Theorem DC.** There are five-dimensional analytic duals with a common analytic binary readout and a positive tick for which \(h=\chi\) exactly, the scalar forecast has finite-interval support and singular law, and the mixed third moment (DR3) distinguishes the duals. Biases on the two sides of a small calibration interval give both signs of \(h-\chi\) while retaining the branch separator and the interval support. Another choice of tick gives genuine Cantor support and an invertible scalar. In all cases the two-branch law is identical across the alternatives. Here criticality refers to equality of entropy and the actual forecast width exponent. No critical decoding criterion is assumed.

Choose \(s\) in \(0<s<(\log2)/\Lambda_1\) avoiding the discrete zeros in §3.1. There is a unique \(p_0\in(0,1/2)\) with
\[
             H(p_0)=-p_0\log p_0-(1-p_0)\log(1-p_0)
                     =s\Lambda_1 .
\]
For small positive \(\theta\) the stationary entropy satisfies \(h=\int H(Y(z))\,d\nu_\theta(z)=H(p)+O(\theta^2)\). It varies continuously by the uniform contractions and continuity of the finite-block laws. Likewise \(\chi=s\Lambda_1+O(\theta)\) by (DR6), continuously. Thus a bias near \(p_0\) gives equality, by the intermediate value theorem, and biases arbitrarily close to the reference \(p_0\) on either side give the two strict inequalities for sufficiently small strength. All choices in this neighborhood have the three-forecast and three-bit separators at small strength. The direct three-bit difference for \(p+\theta q\) is exactly \(\theta^3\) times that for \(q\). The alternative Cantor case uses \(s>(\log2)/\Lambda_1\) off the same discrete zero set, then small strength.

It remains to show critical singularity. Let \(g(z)\) be the log of the probability of the sign at zero given the signs strictly to its right in the stationary extension. This is a Hölder function, by (DR4) and the probabilities being bounded away from zero. The chain rule and summable variations imply
\[
       \log\nu_\theta[z_1\ldots z_n]
            =\sum_{i=1}^n g(\sigma^i z)+O(1)
\]
uniformly, by comparing finite conditioning with any infinite extension. They also show that the two-sided measure is boundedly comparable with the product of the two half-record measures across a cut. Indeed conditioning a left block on any right continuation changes its log probability by a uniformly bounded amount. The measure has full support. Put \(F=g-\psi\). At the critical bias \(F\) has zero mean and its value on the constant minus sequence is positive. In fact as \(\theta\to0,\ p\to p_0\) that value tends to \(\log(1-p_0)+H(p_0)>0\).

We use the following elementary fact. For an ergodic full-support two-sided finite shift measure with the stated bounded comparison across a cut, a centered Hölder function \(F\) positive at a fixed sequence satisfies
\[
                   \limsup_n\sum_{j=0}^{n-1}F(\sigma^j z)
                                             =+\infty
                                     \quad\text{almost surely}.    \tag{DR8}
\]
Otherwise by ergodicity \(B=\sup_{n\ge0}\sum_{j=0}^{n-1}F\circ\sigma^j\) is finite almost surely. Then \(B-B\circ\sigma\ge F\). This difference has mean zero. To justify it truncate both copies of \(B\) at a common level. The negative part of the truncated difference is bounded by \(F^-\), and both positive and negative parts increase with the truncation. Passing to the limit gives the assertion. Hence \(B-B\circ\sigma=F\) almost surely.

For sequences agreeing on their nonnegative coordinates, the two values of \(B\) differ by a bounded amount by summable variations. For sequences coupled with the same negative coordinates and conditionally independent right halves, the backward telescoping of the coboundary gives the same bounded-difference conclusion almost surely. Indeed the differences of the backward sums of \(F\) are uniformly bounded. The differences of \(B\) after shifting back \(n\) tend to zero in probability, since the two marginals stay stationary, the shifted pair agrees on growing central blocks, and \(B\) can be approximated in probability by finite-block functions. These two bounded-difference conclusions imply that \(B\) is essentially bounded. To see it, splice the past of one independent record with the future of another. The split comparison ensures that the shared-past pair has law equivalent to the conditional coupling just used, and the shared-future estimate applies to the other pair. This bounds the difference of two independent copies. But arbitrarily long repetitions at the positive fixed sequence give arbitrarily large finite sums on positive-mass cylinders, a contradiction proving (DR8).

By (DR6) and (DR8), the ratio \(\nu_\theta[w]/|I_w|\) is unbounded along almost every record's prefixes \(w\). The interval centered at the actual forecast and of radius \(\theta^2|I_w|\) contains all forecasts from that cylinder. Thus the upper density relative to length is infinite at forecast-almost every point. By Lebesgue differentiation the law is singular. This proof allows overlaps. The next section identifies the dimension and establishes recovery almost everywhere along a calibrated curve. \(\square\)

## 7. A calibrated critical curve with exact scalar inversion

The preceding critical construction admits a stronger conclusion. A collision estimate across a curve of **exactly critical** models yields both dimension and recoverability. The bias varies with the clock, and the changing history probabilities must be included in that estimate.

**Theorem DI.** Fix the five-dimensional dual pair and one centered analytic basic function \(q\) selected as in §§3–4. There is a nondegenerate compact interval of \(\lambda=e^{-s\Lambda_1}\) strictly above \(1/2\) and, for every sufficiently small fixed \(\theta>0\), a continuously differentiable choice of bias \(p=p_\theta(\lambda)\) on that interval with \(h=\chi\). For Lebesgue almost every parameter on the curve the scalar forecast law is singular of exact dimension one, has finite-interval support, and the exact forecast recovers the complete sampled history almost surely. The three-forecast defect (DR3) and the three-bit defect are both nonzero throughout the curve.

### 7.1. Parameter control

First work on compact parameter boxes with \(\lambda\) near \(1/2\) and \(p\) strictly inside \((0,1)\). The estimates in §§3–5 hold uniformly there. The maps and all normalized derivative maps used there have uniformly bounded derivatives through order two in their variables and parameters on the chosen balls. In fact (DR4) is smooth there in operator norm by the positive heat gap. The two models' first eigenvectors can be fixed as \(\lambda\) varies. All geometric convergence estimates for the stationary inputs, directions and functions \(g,\psi\) hold also in parameter \(C^1\), with a slightly larger contraction constant below one. For detail, if two forward states have difference \(O(\rho^n)\) under common contractions, their parameter derivative difference obeys \(D_{n+1}\le \rho D_n+C\rho^n\), since each derivative is uniformly bounded by a geometric sum. The resulting factor \(n+1\) can be absorbed by increasing \(\rho\). For the dual directions the same estimate includes the differences of the stationary inputs and their derivatives, summed with geometric weights. This proves the assertion by one more such enlargement.

For each finite history \(w\) of length \(n\),
\[
         |\nabla_{\rm par}\log\nu_\theta[w]|
                    +|\nabla_{\rm par}\log d_w|\le C(n+1).       \tag{DR9}
\]
For the first term use the finite conditional probabilities from (DR4) with terminal input zero. For the second use the finite normalized dual product, whose denominators are bounded away from zero. The stationary means of \(g,\psi\) are \(C^1\). Indeed approximate the functions by fixing the exterior of an increasing central block and telescope. At block length \(2n+1\), consecutive function differences and their derivatives have exponentially small sup norm. Differentiating their finite-block expectations costs at most another \(C(n+1)\) by (DR9). Uniform convergence gives the claim including at strength zero. Thus on any compact interval strictly inside \(1/2<\lambda<1\), near the zero-strength solution \(p_0(\lambda)<1/2\) the equation \(h=\chi\) has a \(C^1\) solution for small \(\theta\), by \(H'(p_0)>0\). We take the interval close to \(1/2\) below.

### 7.2. Uniform transversality of all normalized sibling differences

For records \(z,z'\) beginning respectively with plus and minus, normalize the difference after a shared prefix \(w\) of length \(n\) by
\[
       D_w(z,z')=\frac{T(wz)-T(wz')}
                         {d_w\,a\,\lambda(\alpha_+-\alpha_-)} .
\]
At zero strength this equals
\[
       \frac{c_{n+1}+\sum_{j\ge1}\delta_j c_{n+1+j}}
                              {a^2\lambda^{n+1}},\qquad
       \delta_j=\mathbf1_{\{z_{1+j}=+\}}-
                         \mathbf1_{\{z'_{1+j}=+\}} .
\]
It is independent of \(p\). Since \(c_k=\sum_{\ell\ge1}\|P_{\Lambda_\ell}q\|^2\lambda^{k\Lambda_\ell/\Lambda_1}\), where \(P_{\Lambda_\ell}\) are the energy projections, these expressions converge as \(n\to\infty\) in \(C^1\) uniformly on a fixed neighborhood of \(1/2\) to
\[
                       1+\sum_{j\ge1}\delta_j\lambda^j .
\]
The gap \(\Lambda_2>\Lambda_1\) gives the uniform geometric tail also after differentiation. At \(\lambda=1/2\) a zero of the last series requires all \(\delta_j=-1\); its derivative there is \(-4\). By compactness of the digit sequences, on a small interval above \(1/2\) every such series close to zero has derivative bounded strictly below zero. Hence this remains true for all sufficiently long prefixes at zero strength. For the finitely many shorter lengths the zero-strength expressions are strictly positive at \(1/2\), uniformly in all tails. This follows from \(c_{n+1}>\sum_{j\ge1}c_{n+1+j}\) there, since some energy above \(\Lambda_1\) occurs by PD. Shrink the interval once to keep these shorter expressions separated from zero.

Choose a compact subinterval \(I\) of positive length strictly above \(1/2\), avoiding the discrete zero sets in §3.1. On it use the calibrated curve of §7.1. Formula (DR7) shows uniform \(C^1\) convergence of the normalized differences to their zero-strength expressions as \(\theta\downarrow0\), **independent of prefix length**. In fact the normalized direction \(\phi+e_w\) has this convergence by the contraction estimate of §7.1. The denominator error \(\ell_w\) and its parameter derivatives tend uniformly to zero by the same geometric summation of one-step denominator differences and their derivatives used in (DR7). The scalar factors in the normalization stay away from zero. Thus on \(I\) there is a common constant \(\beta>0\) with
\[
         |D_w|<\beta\quad\Longrightarrow\quad
                        \partial_\lambda D_w<-\beta .             \tag{DR10}
\]
In particular a sublevel strip \(|D_w|\le r\) has length at most \(C r\). For small \(r\) it can be crossed at most once by continuity and the derivative sign. For larger \(r\) enlarge the constant. This estimate applies to any fixed tails, including finite records extended by fixed signs.

### 7.3. The moving-measure collision estimate

Use \(r=e^{-m}\) for integer \(m\to\infty\), and choose \(N=\lceil C_0 m\rceil\) so that agreement for \(N\) signs makes the normalized forecasts differ by at most \(r\) uniformly. Write \(\nu_\lambda\) for the stationary law with the calibrated bias and \(\mu_\lambda=T_*\nu_\lambda\). For \(\delta>0,\ C_1\ge1\) consider the set of good records with
\[
                 \nu_\lambda[z|_n]\le C_1 e^{\delta n}d_{z|_n}
                                  \quad(n\ge0).
\]
The increasing union over integer \(C_1\) has full measure for each \(\lambda\), by the entropy and width exponents and \(h=\chi\). Then
\[
 \int_I\int_{\rm good}\mu_\lambda(B(Tz,r))\,d\nu_\lambda(z)d\lambda
                      \le C C_1 (N+1)^2 r\,e^{\delta N}.          \tag{DR11}
\]
Also for each fixed \(k\),
\[
 \int_I \nu_\lambda^{\otimes2}
    \{z|_k\ne z'|_k,\ |Tz-Tz'|\le r\}\,d\lambda
                         \le C_k(N+1)r .                         \tag{DR12}
\]

To prove both bounds, partition \(I\) into \(O(N+1)\) intervals of length at most \(1/N\). In each interval use a fixed reference parameter. By (DR9) all probabilities of words of lengths through \(N\), and all their \(d_w\), are within constant factors of the reference values. Truncate both records at \(N\) with fixed continuations, increasing the radius to \(3r\). For first mismatch after a prefix \(w\) of length \(n<N\), (DR10) bounds the parameter length of a collision of each truncated pair by \(C r/d_w\) in reference values. Summing the reference probabilities of word pairs with this prefix costs at most \(\nu[w]^2\). If a prefix of a good record occurs anywhere in the interval, its reference ratio \(\nu[w]/d_w\) is bounded by \(C C_1 e^{\delta n}\). Hence summing over prefixes at level \(n\) costs at most \(C C_1 r e^{\delta n}\) per parameter interval. At level \(N\), matching prefixes cost at most \(C C_1 r e^{\delta N}\) directly because \(d_w\le C r\) there by the width comparison, increasing \(C_0\) if necessary. This proves (DR11). Without any goodness requirement, restricting to \(n<k\) costs at most \(C_k r\) per parameter interval, proving (DR12).

Choose \(\delta\) small for each target exponent \(s_0<1\). By (DR11), Markov's inequality and Borel–Cantelli, at almost every parameter and almost every good record one eventually has \(\mu_\lambda(B(Tz,e^{-m}))\le e^{-s_0m}\). Exhaust the good sets and take countably many \(s_0\uparrow1\). This proves lower local dimension at least one. The upper local dimension is at most one almost surely for every finite measure on a bounded real interval, by covering with mesh intervals and summing the masses of those below the threshold \(e^{-(1+\delta)m}\). Thus the dimension is exactly one.

### 7.4. The self-mass spikes defeat cross-prefix collisions

For (DR12) to give decoding it suffices to strengthen (DR8) to
\[
                \limsup_n n^{-1/2}\sum_{j=0}^{n-1}
                                F(\sigma^j z)>0
                                   \quad\text{almost surely}.    \tag{DR13}
\]
This strengthening is available uniformly in the small-strength regime of the chosen compact interval. Here is a direct proof. Correlations of bounded functions of symbol blocks separated by \(l\) slots are bounded, after centering, by \(C\rho^l\) times their sup norms for some \(\rho<1\), by conditioning on the bordering hidden states and using the uniform centered heat norm. For the functions \(F\) truncate each at a central window of one third of the separating gap, using the uniform Hölder estimate. Thus scalar covariances decay geometrically, uniformly, and the limiting variance per step is continuous in the parameters by absolute summability and finite-block continuity. At zero strength the increment is an independent centered log-probability increment with strictly positive variance since \(p_0\ne1/2\). Therefore the variance of the sums \(S_n F\) is at least \(c n\) for all large \(n\).

For four ordered indices \(i\le j\le k\le l\), splitting off the first centered factor from the rest gives an absolute expectation bound \(C\rho_1^{j-i}\) with \(\rho_1<1\) by the same window truncation. Splitting off the last gives \(C\rho_1^{l-k}\). Their minimum is summable in the two outer gaps. Summing over ordered quadruples gives \(\mathbb E(S_n F)^4\le C n^2\). Interpolation now gives \(\mathbb E|S_n F|\ge c'\sqrt n\). Its positive part has half this mean since the sum is centered. By Cauchy–Schwarz the probability that \(S_n F\ge c''\sqrt n\) is bounded below by a positive constant. The limsup event has positive probability and is shift invariant in its normalized-limsup form, proving (DR13) by ergodicity.

For a typical parameter and record, (DR12) gives, simultaneously for every fixed \(k\), that the mass within \(e^{-m}\) coming from records with another \(k\)-prefix is eventually bounded by \(m^3 e^{-m}\). This follows by Markov and summability over \(m\). On the other hand, take \(w=z|_n,\ m=\lfloor-\log |I_w|\rfloor\). Then \(m\sim\chi n\) and the ball of radius \(e^{-m}\) contains the entire image of the cylinder. By (DR6) and (DR13) its mass along a subsequence is at least \(e^{-m}\exp(c\sqrt n)\) with some \(c>0\). The fraction from other \(k\)-prefixes tends to zero on this subsequence. Differentiation of the finitely many prefix submeasures with respect to \(\mu_\lambda\) identifies the posterior prefix probabilities along all shrinking centered balls. Consequently the posterior of the actual prefix equals one, for every fixed \(k\) simultaneously. This recovers the full history almost surely, proving DI. \(\square\)

## 8. The sharp transition on either side of the curve

**Theorem DT.** On the same interval \(I\) and for sufficiently small fixed \(\theta>0\), replace the calibrated bias by \(p_\theta(\lambda)+u\), with \(u\) a sufficiently small fixed constant. For each such \(u\), at Lebesgue almost every \(\lambda\in I\) the following dichotomy holds. A countable choice of offsets may use the same full-measure set.
\[
\begin{array}{c|c|c|c}
 \text{offset} & h-\chi &\text{scalar forecast law}
                        &\text{posterior information rate}\\ \hline
 u<0 & <0 &\text{singular, dimension }h/\chi &0\\
 u=0 & =0 &\text{singular, dimension }1 &0\\
 u>0 & >0 &\text{absolutely continuous} & h-\chi
\end{array}
\]
In the first two cases the scalar determines the full history almost surely. In the third case the posterior is nonatomic, and the stated rate means
\[
          -\frac1n\log \mathbb P(z|_n\mid Tz)
                             \longrightarrow h-\chi              \tag{DR14}
\]
almost surely, evaluated at the actual prefix. All three retain interval-union support, identical two-branch laws and different three-forecast moments across the dual pair. Thus the branching separator remains effective even when each branch's forecast loses a positive rate of information.

The sign of the gap follows from \(\partial_p(h-\chi)>0\) near the calibrated curve. The same compactness proof gives (DR10) on all these offset curves by shrinking the permitted offsets. Write \(\nu_\lambda,\mu_\lambda\) for their history and normalized forecast laws.

### 8.1. The lower-entropy side

For \(u<0\), the self-mass to width ratio grows exponentially on typical prefixes, by the two almost sure exponents. Thus the decoding proof using (DR12) applies without (DR13). To get dimension, work on a smaller parameter interval where \(\chi\le\chi_+\) and \(h/\chi\) has positive lower bound \(d_*\). Fix \(0<s_0<d_*<1\) or decrease \(d_*\) slightly if needed. For good records require \(\nu_\lambda[z|_n]\le C_1 d_{z|_n}^{\,d_*}\) for all \(n\), choosing \(d_*<\inf h/\chi\). Their union over \(C_1\) has full measure. In (DR11) use
\[
                  \min(1,Cr/d_w)\le C'(r/d_w)^{d_*}
\]
instead of the linear estimate. Prefix probabilities then sum to at most \(C C_1 r^{d_*}\) at each split, including the matching final level. The same summability argument gives lower dimension at least \(s_0\). Countably many intervals and exponents reach \(h/\chi\). The opposite bound follows from the cylinder contained in the centered ball of its diameter, using \(\log |I_{z|_n}|\sim-\chi n\). This proves exact dimensionality and singularity.

### 8.2. Summable variation of the moving parameter at a collision

For \(u>0\), work on a compact subinterval with \(\inf(h-\chi)>a_0>0\). Use good records
\[
            G_\lambda=\{z:\ \nu_\lambda[z|_n]
                         \le C_1 e^{-a_0 n}d_{z|_n}
                               \text{ for every }n\}.
\]
Their union over positive integer \(C_1\) again has full measure. We need a stronger estimate than (DR11), with no loss depending on the final observation scale. For every integer \(m\ge0\) and \(a_1<a_0\) we claim
\[
 \int_I\!\iint
     {\bf1}_{G_\lambda}(z){\bf1}_{\{z|_m=z'|_m\}}
           {\bf1}_{\{|Tz-Tz'|<r\}}\,
                        d\nu_\lambda(z)d\nu_\lambda(z')d\lambda
                    \le C C_1 r e^{-a_1m}.                       \tag{DR15}
\]
Here and in the proof \(I\) may denote the smaller subinterval.

Split at the first mismatch after \(n\ge m\) matching symbols \(w\). Exact equality of infinite records has probability zero. Partition \(I\) into \(O(n+1)\) intervals \(J\) of length at most \(1/(n+1)\). In one such interval freeze \(\nu[w],d_w\) at a reference parameter, up to uniform factors by (DR9). To account for the remaining infinite tails, normalize the collision threshold to \(\delta=C r/d_w\) in (DR10), covering both orders of the two first signs. We show that for each given \(w,J\) the integrated unconditioned pair mass at this split is at most
\[
                    C(n+2)^C\,\delta\,\nu[w]^2 .                 \tag{DR16}
\]
For \(\delta\) bounded below this is immediate. For small \(\delta\), group tail pairs by their first \(j\) digits after the common \(w\), beginning with the fixed opposite signs. Each node has a set of parameters in \(J\) for which some continuations can collide within normalized threshold \(\delta\). Its diameter is at most \(C(\delta+\rho^j)\), for a constant \(\rho<1\). Indeed any fixed representatives of the two tails at that node change the normalized difference by \(O(\rho^j)\), uniformly in the prefix, by (DR7) and contraction. Apply (DR10) to the representatives. The node sets are nested by extension.

Stop at the first \(j=N\) with \(\rho^N\le\delta\). In each nonempty node choose one parameter from its set, and use as weight the product of the two cylinder probabilities, each including \(w\), at that parameter. By (DR9) the child weights sum to at most the parent weight times
\[
           \exp\left(C(n+j+1)\min\big((n+1)^{-1},\rho^j\big)\right)
\]
before the last level. At a common parameter they would sum to at most the parent weight by consistency, and the parameters at parent and child lie in the same parent set. The product of these losses is bounded by \(C(n+2)^C\). Indeed up to \(j=O(\log(n+2))\) the summands in the exponent are bounded, and afterwards they have bounded sum by geometric decay. At leaves the variation from the chosen parameter to any colliding one has a bounded factor by the same estimate and \(\delta\le C\rho^N\). Each leaf set lies in an interval of length \(C\delta\). Integrating over these intervals and summing proves (DR16).

For each contributing prefix with a good record somewhere in \(J\), the reference values satisfy \(\nu[w]/d_w\le C C_1 e^{-a_0 n}\). Sum (DR16) over prefixes, intervals, and \(n\ge m\). The fixed polynomial loss is absorbed by \(a_1<a_0\). This proves (DR15).

### 8.3. Absolute continuity and exact posterior rate

Let \(\mu_{\lambda,w}^G=T_*(\nu_\lambda|_{G_\lambda\cap[w]})\). Smoothing each of these measures on intervals of radius \(r/2\), its squared \(L^2\) norm is bounded by \(r^{-1}\) times its pair mass within distance \(r\). Summing for \(|w|=m\) and using (DR15) gives, in the limit, densities \(f_{\lambda,w}^G\) with
\[
                  \sum_{|w|=m}\int_I\|f_{\lambda,w}^G\|_2^2\,d\lambda
                                      \le C C_1 e^{-a_1m}.        \tag{DR17}
\]
For instance take weak limits in the joint \(L^2(d\lambda\,dy)\) space on a fixed compact range, and identify them by testing against continuous functions of both variables. The case \(m=0\) and exhaustion by good sets show absolute continuity of the entire projected law for almost every \(\lambda\). Denote its density by \(f_\lambda\), and use \(f_{\lambda,w}\) for the unrestricted prefix subdensities.

For any \(0<a_2<a_1\), (DR17) and summability imply
\[
               f_{\lambda,z|_m}^G(Tz)\le e^{-a_2m}
\]
eventually for almost every parameter and almost every good record. Indeed the integrated bad mass is at most \(e^{a_2m}\) times the left side of (DR17). For a good record the ratio
\(f_{\lambda,z|_m}^G(Tz)/f_{\lambda,z|_m}(Tz)\)
tends to one by martingale convergence of the conditional probability of \(G_\lambda\) given the forecast and the growing prefix. The posterior prefix mass is \(f_{\lambda,z|_m}(Tz)/f_\lambda(Tz)\), and \(f_\lambda(Tz)\) is positive finite almost surely. Exhausting the good sets, subintervals and exponents proves the lower bound \(h-\chi\) in (DR14).

For the reverse bound fix any such parameter and \(\delta>0\). Eventually the typical prefix has probability at least \(e^{-m(h+\delta)}\) and hull length at most \(e^{-m(\chi-\delta)}\). There are at most \(e^{m(h+\delta)}\) prefixes with the probability property. For all prefixes satisfying both properties the sum of the masses where their subdensity is below \(e^{-m(h-\chi+3\delta)}\) is at most \(e^{-m\delta}\), by integration over their hulls. Borel–Cantelli and then \(\delta\downarrow0\) give the reverse bound. Positive rate implies nonatomicity of the conditional history law by disintegration. If desired, the normalized conditional entropies converge to the same rate. Uniform integrability of the normalized posterior information follows from the bound \(2^m e^{-m t}\) on the probability that the unnormalized information exceeds \(mt\), conditional on any forecast. This proves DT. \(\square\)

## 9. The constant term in collision pressure identifies the sign

Even the symbol labels can be discarded in the following comparison. The leading pressure is identical by (DR2). Its next, bounded term can distinguish the geometries at criticality, on both sides of criticality, and in the separated Cantor regime.

For a fixed positive integer \(k\), wait \(k\) ordinary ticks from the common root to the first bit of each branch. Follow with \(N-1\) more bits at the usual tick \(s\). Let \(P_{\pm,k,N}(\mathbf w)\) be the law of these three lists and \(S_N=\sum_{|w|=N}\nu_\theta[w]^2\) the ordinary word collision probability. Consider the scalar
\[
         B_{\pm,k}=\lim_{N\to\infty}
             \frac{\sum_{\mathbf w} P_{\pm,k,N}(\mathbf w)^2}
                                               {S_N^3}.          \tag{DR18}
\]
It uses only equality tests between independent repetitions of the triple program and corresponding single programs. In particular any permutation of word labels leaves it unchanged. For the families above a fixed \(k\) and a smaller nondegenerate parameter interval can be chosen so that both limits exist and \(B_{+,k}\ne B_{-,k}\).

**Proof.** The probability on \(N\)-words proportional to \(\nu_\theta[w]^2\) has limiting prefix marginals. Indeed take the transfer on two independent copies
\[
       L=(K_s^{1/2}\otimes K_s^{1/2})
               M_{\sum_a p_a\otimes p_a}
                         (K_s^{1/2}\otimes K_s^{1/2}),
\]
where \(p_a\) are the two likelihoods. Then \(S_N=\langle1,L^N1\rangle\). Its leading eigenvalue is simple and positive with a strictly positive eigenvector, by strict positivity of the smooth kernel and the compact self-adjoint spectral theorem. Fixing an initial word replaces the first corresponding factors by the specified individual letter transfers. Dividing by \(S_N\) and using the leading eigenprojection gives the limit. Denote the resulting one-sided probability by \(\eta_\theta\). At zero strength it is independent Bernoulli with plus probability \(p^2/(p^2+(1-p)^2)\). The prefix limits are continuous in the parameters by isolation of the simple eigenvalue, uniformly on the compact small-strength windows.

Write \(v_i\) for \(K_s^{k-1}v_\theta(z_i)\) in the plus model, and \(Uv_i\) in the minus model. These are the centered conditional root densities divided by \(\theta\), since the extra waiting precedes the first letter. For finite records use the finite iterates of (DR4), converging uniformly to the infinite ones. The ratio of the triple law to the ordinary product law for finite records is exactly
\[
       1+\theta^2\sum_{i<j}\langle v_i,v_j\rangle
                          +\theta^3\int v_1v_2v_3
\]
on the plus side, with \(U\) applied to the three inputs on the minus side. Consequently (DR18) exists and equals the mean of the squared limiting ratio under \(\eta_\theta^{\otimes3}\). Both limits are finite and strictly positive by (DR2). Their difference is
\[
 B_{+,k}-B_{-,k}
     =2\theta^3\left(\frac{2p-1}{p^2+(1-p)^2}\right)^3
                   \mathfrak C(L_{k,s}q,L_{k,s}q,L_{k,s}q)
                                  +o(\theta^3),                   \tag{DR19}
\]
where \(L_{k,s}=K_s^k(I-K_s)^{-1}\) on the centered space. For this expansion the pair terms cancel exactly. At zero strength the three inputs are independent under the squared-probability weighting and their common mean equals the displayed bias factor times \(L_{k,s}q\), by the convergent expansion in §3.

Finally some positive integer \(k\) makes the coefficient function of \(s\) nonzero analytically. First replace \(K_s^k\) by \(K_t\) with independent \(t>0\). At a gap \(t=t_*\) with nonzero direct defect for \(q\), the new trilinear coefficient tends to that same nonzero defect as \(s\to\infty\). Fix one such large \(s=s_0\) with nonzero value. As a function of \(t\) the coefficient is then nonzero for all sufficiently large \(t\), by the leading nonzero exponential argument in §1. In particular take \(t=k s_0\). With that integer fixed, the function of \(s\) in (DR19) is analytic and not identically zero. We may shrink the interval of DI to avoid its discrete zero set. The calibrated biases and small offsets are bounded away from \(1/2\) there. Thus (DR19) distinguishes the signs, uniformly for sufficiently small strength. For the separated Cantor case choose any fixed bias different from \(1/2\) and a gap off the same discrete zero sets. \(\square\)

In logarithmic form (DR18) gives the constant added to three times the finite-length log collision probability. Dividing by \(N\) erases exactly this information. The common-root moment uses three real forecast values. The collision constant instead uses three branch records and no numerical calibration of their letters. Both separation results concern extra observations beyond the complete stationary one-chain law.

## 10. Arbitrarily high branching orders survive scalar forecasting

The forecast analysis in §§5–8 used the projective matrices only to produce the example and the nonzero third-order defect. Its dimension and inversion assertions apply also with a closed heat-invariant subspace containing the unit and preserved by the likelihood multiplier. It suffices that the first centered heat mode **on that subspace** be simple, that \(q\) overlap it, and that \(q\) also have some higher spectral component. All (DR4) iterates and normalized derivative calculations then take place there. No closure under arbitrary pointwise products is needed. In particular every statement about a one-branch forecast law can be checked on a single reference realization.

Apply this observation to the [four-dimensional hierarchy BH](branches.md). Use its notation \(x,q_{\rm sph},f,w\), writing \(b_0(x)=\cos x+\delta\cos(2x+\pi/4)\) for its centered profile up to scale. Take the product with a circle of sufficiently large radius \(L\), and the single analytic binary likelihood
\[
              p+\theta q,\qquad q=b_0(x)+\eta\cos v ,
                \qquad \eta\ne0,
\]
where \(v\) is the extra angle. Work on the product of the reference heat space with the even functions of the extra angle. Choose \(L^{-2}\) below the first positive energy of the full four-dimensional reference, so that the simple first nonconstant mode here is \(\cos v\). This slow coordinate is an explicit extra part of the experiment. The same five-dimensional product construction is used for every density perturbation in BH.

Every conditional word function is still of the form (BH6), with coefficients now depending on \(x,v\). This follows from invariance of that space under the product heat and the multiplier. Thus all ordinary words are common and the same finite-dimensional spaces \(\mathcal V_K\) in (BH9) suffice for comparisons through order \(K\). Conversely the centered one-bit probes at waits one through nine ticks span the original eight spectral components and the extra cosine separately. This is the invertible positive-power Vandermonde matrix on the nine distinct nonzero multipliers, using BH §3. It supplies every original probe (BH8). Hence the exact branch hierarchy and its reference perturbations are unchanged.

**Theorem DH.** There is one five-dimensional analytic binary reference with a singular critical forecast of exact dimension one and interval-union support, for which no fixed finite number of common-root forecast branches suffices. For every \(K\ge3\), arbitrarily small analytic metric changes preserving the reference law agree on every joint test of at most \(K-1\) scalar forecasts, yet differ at \(K\). One may take just one scalar forecast per branch, with independently selected initial waits among the first nine ticks. The same conclusion is possible in the supercritical regime where every individual forecast loses a positive rate of history information.

**Critical proof.** Use the critical calibration and conclusion DI for this reference, ignoring the unrelated cubic nonvanishing requirements of §§1–4. Every marginal record on a branch, regardless of its initial wait, has the same one-branch law. Its ordinary scalar forecast is computed from that record using the usual one-tick predictor, even when the actual common root is farther away. The almost sure decoder from DI therefore recovers the record simultaneously on every finite family of branches. The nine-wait hierarchy just proved gives the assertion. In particular the exceptional null set for the decoder does not depend on the metric perturbation.

**Positive-loss proof.** Take a compact multiplier interval sufficiently close to and above \(1/2\) for (DR10), and a fixed bias \(p\) with \(H(p)>-\log\lambda\) there. One may use \(p=1/2\). For each sufficiently small positive strength the moving-parameter proof of DT on this interval gives the absolute continuity and positive posterior rate at almost every multiplier. It applies with constant bias because all parameter bounds and transversality still hold.

For one centered forecast conditional on the root and an initial wait of \(\ell\) ticks, (DR3)'s calculation gives the leading term
\[
      \theta^3 [p(1-p)]^{-1} K_s^{\ell-1}R_s(q).
\]
As \(\ell\) runs from one to nine, these leading coefficients again span all nine spectral components. Indeed \(R_s(q)\) multiplies a component of heat multiplier \(d\) by \(\sum_{j\ge1}c_j d^j>0\). For the specific \(K\)-th density direction \(h_K\) of (BH10), some product of \(K\) such leading coefficients therefore has nonzero integral against the signed volume variation. This follows by the same multilinear interpolation as for the original one-bit probes.

These centered-forecast branch moments are real analytic in \(\theta\) near zero. For detail, use (DR4) on the complexified centered space with the linear functional \(\int qv\), shrinking the parameter disk until the contraction is still uniform. The finite-record approximants of the normalized forecast then differ at successive lengths by \(O(\gamma^n)\), \(\gamma<1\), uniformly for all records. Sum them against the conditional branch probabilities given the root. The absolute mass of the complex \(n\)-record coefficients is bounded by \((1+C|\theta|)^n\) using the two likelihoods, positivity of the original heat and contraction in the supremum norm. Consistency of the finite lists and \(\gamma(1+C|\theta|)<1\) give locally uniform convergence to a holomorphic conditional forecast mean. These functions are common in the coordinates of (BH6), and the root density depends linearly on \(w\). Thus each \(K\)-branch moment is linear in the density perturbation and analytic in strength. The nonzero leading coefficient at order \(\theta^{3K}\) shows that at each fixed multiplier the simultaneous failure of all the selected moment tests occurs only at a discrete set of strengths near zero.

Fubini and countable intersection over \(K\) now give a single parameter pair with both positive posterior rate and every required order separation. In this supercritical example the \(K\)-fold centered forecast moments themselves suffice for a separating test. Equality at lower orders follows from (BH9) by passage from finite records to forecasts. This completes DH. \(\square\)

## 11. The joint precision law is blind to the sign

The preceding estimates also give a fixed-fraction decoding law at the calibrated critical parameters. The answer survives a common-root coupling even though the exact three-forecast statistic detects its geometry.

**Theorem DA.** For almost every multiplier on the critical curve of DI, quantize the actual ordinary forecast of each of \(k\) branches at mesh \(e^{-\chi N}\). Fix any \(k\) positive initial waits and use the ordinary calibrated tick thereafter. For prescribed fractions \(0<\alpha_i<1\), the optimal probability of recovering simultaneously all prefixes of lengths \(\lfloor\alpha_i N\rfloor\), given all \(k\) quantized readings, tends to
\[
                 \prod_{i=1}^k
                      \left(1-\frac2\pi\arcsin\sqrt{\alpha_i}\right).
                                                                    \tag{DR20}
\]
In particular even optimal joint use of the readings has this same limit for either sign. This is a leading statistical limit, not an equality of the finite-resolution experiments.

### 11.1. A complete prefix estimate at one scale

Use the normalized scalar \(T\), so the mesh is \(r=\theta^{-2}e^{-\chi N}\). Write \(Q_N\) for the mesh cell of the actual record, allowing a common prescribed translation of the mesh, and
\[
       M_j(z)=\frac{\nu_\lambda[z|_j]}{d_{z|_j}},\qquad
       \tau=\min\{j\ge0:d_{z|_j}\le r\}.
\]
The stopping time satisfies \(\tau\le C N,\ d_{z|_\tau}\asymp r\) for large \(N\), by (DR6), the negative upper bound on \(\psi\) and the uniform error in its sum. Also \(\tau/N\to1\) almost surely by the width exponent. Write \(H_j=\log M_j\). For almost every parameter and record, simultaneously for all \(0\le l\le\tau\), we have eventually
\[
 \log \nu_\lambda([z|_l]\cap T^{-1}Q_N)
             =\log r+\max_{l\le j\le\tau} H_j+O(\log N).         \tag{DR21}
\]
Moreover the mass in the cell from records with a different \(l\)-prefix is bounded above by \(r N^C\exp(\max_{0\le j< l}H_j)\) for \(1\le l\le\tau\).

For the upper bound consider each first mismatch depth \(j\le C N\). Integrating over \(\lambda\) and \(z\), the expected value of
\[
       \frac{\nu_\lambda\{z': z'|_j=z|_j,\ z'_{j+1}\ne z_{j+1},
                                   \ |Tz'-Tz|\le r\}}
                             {r M_j(z)}
\]
is \(O(N+1)\). Indeed partition the parameter interval into \(O(N+1)\) bins of length at most \(1/N\). Within a bin \(r\) varies by bounded factors by the \(C^1\) bound for \(\chi\). Truncate both histories at \(C' N\) with \(C'\) large enough to lose at most \(r\) in the pair difference and include the specified mismatch. All cylinder weights, \(d_w\) and \(M_j\) are within constant factors of their reference values in the bin by (DR9). Equation (DR10) bounds the parameter length per pair by \(C r/d_w\). Summing reference probabilities and dividing by the denominator gives at most
\(\sum_{|w|=j} C \nu[w]^2/(d_w M_j(w))=C\)
per bin. Summing over \(j\le CN\), Markov and Borel–Cantelli give the polynomial upper factor simultaneously for these depths. The remaining terminal cylinder has mass at most \(rM_\tau\).

For the lower bound, a prefix \(w\) with \(d_w\ge c r\) meets at most \(C d_w/r\) mesh cells because \(|I_w|\le C d_w\). Conditionally on that prefix, all cells with conditional mass below \(r/(N^4 d_w)\) together have probability at most \(C/N^4\). Sum over depths through \(C N\) and use Borel–Cantelli. Along a typical record every prefix between \(l\) and \(\tau\) thus contributes at least \(rM_j/N^4\) to the left side before taking logs. This proves (DR21), including its upper complement bound.

### 11.2. The winning location and the posterior

By (DR6), \(H_j=S_jF+O(1)\) with a harmless index shift. The polygonal interpolation of \(H_{\lfloor Nt\rfloor}/\sqrt N\) converges on fixed compact time intervals in distribution to \(\sigma B(t)\) with \(B\) standard Brownian motion and \(\sigma>0\) the limiting standard deviation in §7.4. Here are details of the functional central limit step. The fourth-moment bound for every block in §7.4 gives tightness by the fourth-moment continuity criterion, also across fractional mesh steps by linear interpolation. For finite-dimensional distributions take a linear combination of sums on fixed disjoint macroscopic intervals. Replace \(F\) by its centered approximation on a window of radius \(A\log N\), with \(A\) large enough that the total error after division by \(\sqrt N\) vanishes. Partition the intervals into blocks of length \(\lfloor N^{1/3}\rfloor\) separated by gaps of length \(C\log N\) with \(C>2A\) sufficiently large. Discarded indices contribute \(o(1)\) in normalized \(L^2\) by summable correlations. Iterated splitting of the bounded block characteristic functions using the separated-block estimate of §7.4 costs \(o(1)\) in total. The independent block comparison obeys the elementary triangular-array central limit theorem since individual normalized block sums tend uniformly to zero and the variance sum tends to the sum of squared interval coefficients times interval lengths times \(\sigma^2\). This proves the asserted limit.

For \(l=\lfloor\alpha N\rfloor\), let \(R_N\) be the posterior probability of the actual prefix given its mesh cell. The two maxima in (DR21) on \(j<l\) and \(l\le j\le\tau\), divided by \(\sqrt N\), converge jointly to the corresponding Brownian maxima before and after \(\alpha\), with the same factor \(\sigma\). The random terminal time causes no error since \(\tau/N\to1\) and the limit is continuous. The maxima are almost surely distinct by uniqueness of the time of the Brownian maximum and its continuous distribution. If the earlier maximum is higher by more than the logarithmic error, (DR21) forces \(R_N\) toward zero. If the later maximum is higher, its complement estimate forces \(R_N\) toward one. More precisely take a fixed positive margin times \(\sqrt N\), then let that margin decrease to zero. Thus \(R_N\) converges in distribution to the indicator that the Brownian maximum occurs after \(\alpha\). Its mean is \(1-(2/\pi)\arcsin\sqrt{\alpha}\) by the Brownian arcsine law.

For \(k\) independent histories the same argument gives independent limits. These joint path limits persist under any fixed absolutely continuous change of the product history law. Indeed the normalized-sum process is asymptotically unchanged in uniform norm under a fixed simultaneous shift, since the increments are bounded. In the joint two-sided product extension, average the change-of-law density over finitely many shifted copies before passing to the limit against bounded Lipschitz path tests. This costs \(o(1)\) at fixed averaging length by shift invariance of the reference measure. The product shift is mixing by the block estimate, so the averaged densities tend in \(L^1\) to one by ergodicity, first for bounded densities and then by truncation. This proves the assertion. In particular it applies to either root coupling by (DR2).

At a joint mesh cell, the actual joint posterior is bounded above and below by fixed multiples of the independent product posterior, again by (DR2). The same bound holds for the complementary event. Consequently the probability assigned to the actual prefix tuple converges in distribution to the product of the independent indicator limits. Finally, for a finite posterior vector with largest entry \(m_*\), let \(R\) denote the probability assigned to the actual tuple. Conditionally on the cell, \(\mathbb E R\) is the sum of squared posterior weights and
\[
        0\le m_*-\mathbb E R\le m_*(1-m_*),\qquad
              \mathbb E[R(1-R)]\ge m_*^2(1-m_*).
\]
The unconditional expectation of \(R(1-R)\) tends to zero for the indicator limit. Cauchy–Schwarz therefore makes the mean gap between maximal and actual assigned probability tend to zero. This yields (DR20). \(\square\)
