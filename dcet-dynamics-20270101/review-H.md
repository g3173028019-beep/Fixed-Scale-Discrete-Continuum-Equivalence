# Review of hidden entropy and a direct return-time bound

I checked [Theorem H](hidden.md) through (H17) under its stated assumptions. I find the argument valid with “spans” in part 1 understood as **closed linear span**. The distinction matters. The image of the whole compact history space is compact by the variation estimate. Its algebraic span is a countable union of compact sets by bounding the number and size of coefficients, and cannot equal the infinite-dimensional Hilbert space by Baire's theorem. The estimate below replaces the truncation and deterministic-time union bound in §§5.1–5.2. It also isolates the one-site return law that controls conditional information.

## 1. A shorter proof of the entropy cost

Use the notation of H, on one irreducible stationary class. Let \(q_k\) be the posterior probability of the **realized** hidden state at time \(k\), conditional on the whole output. Write \(r_k^+\) for the conditional probability of the realized next hidden state given the present state and whole output, and \(r_{k+1}^-\) for the reverse quantity. Bayes' rule on the posterior pair gives, simultaneously at every integer time,
\[
                q_k r_k^+ = q_{k+1} r_{k+1}^-.
\]
All four factors are strictly positive on the realized trajectory almost surely. Both transition surprises have mean \(h=h_{\rm hid}\) by §4 of H. If the mean is infinite the lower bound is immediate. Otherwise, at returns to a site of mass \(p\), telescoping and Kac's occupation formula give
\[
    \mathbb E_* |L_j-L_0|
        \le \mathbb E_*\sum_{k=0}^{\tau_j-1}
                    (-\log r_k^+-\log r_{k+1}^-)
        =\frac{2jh}{p}.                                           \tag{RH1}
\]
Here \(L_j=\log q_{\tau_j}\). The Kac identity concerns the full stationary joint path and works for arbitrary nonnegative trajectory functions. For one return, the translates of \(\{H_0=o,\tau_1>k\}\) by \(k\) steps partition the joint space according to the last visit at or before zero. For \(j\) returns use stationarity under the induced return shift. No entropy of the initial state is required.

The following formulation of the separated-cycle argument is useful. For each visit \(j\), set \(Z_j=\operatorname{proj}_{\mathcal W_j}L_j\) with the \(b\) preceding and \(b\) following cycles as in (H15). We have
\[
       \|Z_j\|_2\ge\sigma,\qquad
       \|Z_j\|_\infty\le 4\|\log L\|_\infty=:M .
\]
For the second estimate, (H14) leaves only the past–future kernel after projection. In the product of the independent blocks the projection is conditional expectation on both blocks minus the two separate expectations plus the mean. All the one-sided terms vanish. The bounded kernel \(\log L(s,z)\) is distinct from the potentially unbounded random variables \(L_j\).

The unit vectors \(Z_{2bi}/\|Z_{2bi}\|_2\), \(i=1,\ldots,N\), are orthonormal. Put \(N=\lfloor4\|L_0\|_2^2/\sigma^2\rfloor+1\). By Bessel, at some \(j=2bi\) the inner product of \(L_0\) with the corresponding unit vector has modulus below \(\sigma/2\). Thus
\[
   M\mathbb E_*|L_j-L_0|\ge
       |\mathbb E_*[(L_j-L_0)Z_j]|\ge \tfrac12\sigma^2.
\]
Combining with (RH1) proves the explicit estimate
\[
      h\ge\frac{p\,\sigma^2}
           {8 M b(1+4\|L_0\|_2^2/\sigma^2)}.                     \tag{RH2}
\]
The nonzero lower bound (H15) ensures \(M>0\). Substituting \(b=O(s^2)\), \(\|L_0\|_2=O(s)\) and \(\sigma=e^{-C s^2}\), \(s=\log(2/p)\), proves (H3).

## 2. Checks on the other steps

1. **Frequency concentration.** In (H5) the normalization is \(Q^{-2}\) in the negative exponential integrals, from \(e^{tE}=1/Q\) and the squared \(1/\sqrt Q\) in \(w\). The fourth moment estimate in the immersed case uses two derivatives of \(w\), controlled by the integrated Bochner identity. Interpolating moments one and four gives the power \(2/3\) of \(1+E\), strictly below one. Immersion of the product likelihood follows by summing out all but one factor.
2. **Fourier cancellation.** Sampling at \(|w_k|^2\) only drops nonnegative terms where \(w_k=0\). The summable weights in (H6) then give a simultaneous polynomial bound on all ratios. The subgroup of bounded shifts is free abelian with a basis linearly independent in its real span, so the finite limit of \(B(k,\cdot)\) there grows at most linearly. This justifies the Gaussian decay of \(c_\ell\). Smooth likelihoods suffice for the convolution limit and continuity of the strict half-space projection.
3. **Small values.** The weak compactness argument on \(Q(v)\ge q_0\) uses compactness of heat and injectivity of the history pairing. The trial estimate is uniform because \(Q^{-\alpha}\ge1\) and each specified success cylinder has conditional probability at least \(p_*^b\). In the product determinant, each factor \(X_i\) has dense range on the reducing cyclic subspace, so the multilinear tensor can be tested on arbitrarily good preimages of an orthonormal frame. Padding each factor independently by summing terminal symbols gives the full tensor cyclic space.
4. **Posterior and path entropy.** For (H12) the two halves are the past through zero and the future beginning at one. The product grid uses independent draws from their common marginal, then the upper density bound for the true adjacent pair. In (H13) the initial log posterior is almost surely finite regardless of its mean. Stationarity makes the final-to-initial difference of the log densities divided by block length tend to zero in probability. This suffices for the ergodic argument, including infinite mean. The finite-partition upper bound charges only a finite initial alphabet plus the exceptional mass times the maximal finite-symbol entropy. Reversal therefore gives the same \(h\) even if \(H(\pi)=\infty\).
5. **Geometry.** The clipped position variance is bounded by the sum of the coordinate Dirichlet energies divided by the gap. The two-independent-draw formula and Fatou justify removing the clipping. The separated digit construction has strictly positive gaps between sibling cylinders and kills no conditional entropy. Its dimension is that of the Stieltjes measure in the chosen metric. On a stationary mixture all infinite-support statements survive, while exact local dimensions must be read class by class as specified in H.

The proof establishes qualitative and quantitative posterior diffuseness. It does not by itself bound the upper tail of stationary mass. An independent slowly mixing positive recurrent coordinate can change that tail without affecting the observed heat law.

## 3. A mass-free entropy floor at fixed geometry

There is a complementary result when hidden sites have overlapping emission laws. It needs neither a gap nor a visible eigenletter nor the immersion or torus restriction of H. Let the connected compact heat target have a nonconstant bounded likelihood and a finite alphabet. Write \(V(k)\) for a uniform bound on the number of hidden sites reachable in \(k\) steps from any one site. Suppose \(V(1)\le D<\infty,\ \log V(k)=o(k)\), and
\[
                 \tau=\inf_{x,y}\sum_a\sqrt{g_x(a)g_y(a)}>0.
\]
One may restrict this infimum to pairs that can occur at the same internal position of two paths of equal length with identical endpoints. A uniform positive floor for all hidden letters is sufficient. There is a constant \(c_Y>0\) depending only on the output such that for every \(k\ge2\)
\[
      h_{\rm hid}\ \ge\
       \frac{\tau^{2(k-1)}}{k^2\log D}
                   \big(k c_Y-\log V(k)-\log 2\big)_+.             \tag{RH3}
\]
Thus at any fixed jump and placement dimension with fixed positive overlap the hidden entropy has a uniform positive lower bound even if the largest mass vanishes. In particular \(V(k)\le(1+2Ak)^n\) suffices.

**The hidden chain itself must carry information.** A nonconstant \(a\) has strictly positive lag-one covariance \(\langle a-\bar a,K(a-\bar a)\rangle\) since \(K\) is positive and injective. Therefore \(I(Y_0;Y_{-1})>0\). Uniform heat mixing implies \(I(Y_0;Y_{(-\infty,-r]})\to0\). Indeed the predictive distribution from that past converges uniformly to the stationary symbol law by the common heat minorant, and finite-symbol entropy is continuous. By the chain rule, for some finite \(j\ge1\)
\[
       c_Y:=I(Y_0;Y_j\mid Y_{(-\infty,-1]})
             = I(Y_{-j};Y_0\mid Y_{(-\infty,-j-1]})>0 .
\]
By conditional data processing through \(H_0\) and (H2),
\[
 c_Y\le h(Y)-\mathbb E H(g_{H_0})
              \le h_P:=\mathbb E H(P_{H_0,\cdot}).
\]
This also shows \(D\ge2\).

**Bridge entropy.** Given \(H_0,H_k\), let \(\alpha\) be the conditional distribution of the interior hidden path before any output is observed. It has at most \(D^k\) possibilities and
\[
         \mathbb E H(\alpha)
           = k h_P-H(H_k\mid H_0)
           \ge k c_Y-\log V(k).
\]
For \(e=1-\max_i\alpha_i\), one has \(H(\alpha)\le\log 2+e k\log D\) and \(1-\sum_i\alpha_i^2\ge e\). For fixed endpoints let \(L_i\) be the product law of interior emissions given path \(i\), and \(L=\sum_i\alpha_iL_i\). The posterior bridge law given the entire output depends only on these interior observations, by the hidden Markov property. Its mean collision deficit is
\[
 \sum_{i\ne j}\alpha_i\alpha_j
       \sum_{y:L(y)>0}\frac{L_i(y)L_j(y)}{L(y)}
 \ \ge\ \sum_{i\ne j}\alpha_i\alpha_j
            \left(\sum_y \sqrt{L_i(y)L_j(y)}\right)^2
 \ \ge\ \tau^{2(k-1)}\left(1-\sum_i\alpha_i^2\right).
\]
Here Cauchy–Schwarz is applied only to positive-weight paths, and affinity multiplies across the interior ticks. Entropy dominates collision deficit. The conditional entropy of the interior given endpoints and the output is bounded above by \(k h_{\rm hid}\) by (H13). Combining the bounds gives (RH3).

Even with zeros in the original alphabet, any fixed independent refresh by the uniform output law gives an experiment to which (RH3) applies. Its conditional entropy refers to that weakened observation. The bound is not being asserted for the original sensor with disjoint hidden emission supports.
