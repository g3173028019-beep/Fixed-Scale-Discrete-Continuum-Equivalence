# Hidden entropy without spectral gaps

This strengthens [the conditional-fiber theorem](directed.md). A sufficiently weak readout or a separated sequence of heat eigenvalues is no longer needed. The discrete model need not have an analytic continuation, a norm cutoff, a specified band action, geometric locality, or detailed balance.

Let \(K=e^{-t\Delta}\), \(t>0\), on a closed connected Riemannian manifold of positive dimension, with nonnegative Laplacian and normalized volume. The finite output alphabet has smooth strictly positive real likelihoods \(a_i\) summing to one. At each tick they are sampled independently conditional on the heat path. We work in either of these cases.

* The joint likelihood map is an immersion. The map need not be one-to-one.
* The manifold is a flat torus and some likelihood is nonconstant. This includes a single scalar probe used through two complementary likelihoods and arbitrary smooth readouts with invisible torus directions.

Let \(Y\) be the stationary output. A stationary countable Markov chain \(H\) with state likelihoods \(g_x\), transition \(P\) and stationary probability \(\pi\) realizes its full law. Hidden likelihoods may vanish. All entropies use nats. Work first in an irreducible stationary class.

**Theorem H.**

1. Every positive-probability set of half histories spans the whole observable Hilbert space of the heat experiment. For \(k\) prescribed hidden sites \(D\), the two-sided posterior \(\nu_Y\) of \(H_0\) satisfies, with constants independent of the realization and the sites,
   \[
        \Pr\{\nu_Y(D^c)\le\epsilon\}
                 \le C_k\exp[-c_k\sqrt{\log(1/\epsilon)}],
                             \qquad 0<\epsilon<1/2.                 \tag{H1}
   \]
   In particular its support is infinite almost surely.
2. Put
   \[
       h_{\rm hid}=H(H_1\mid H_0,Y_{\mathbb Z})
           =\sum_x\pi_x H(P_{x,\cdot})
              +\sum_x\pi_x H(g_x)-h(Y).                           \tag{H2}
   \]
   This entropy rate, possibly infinite, is strictly positive. More precisely, if a site has stationary mass \(p>0\), then
   \[
             h_{\rm hid}\ge \exp[-C(\log(2/p))^2] .                \tag{H3}
   \]
   The constant depends only on the heat experiment. Sending the hidden entropy cost to zero therefore requires every individual hidden mass to vanish.
3. For almost every entire two-sided output, the conditional law of the future hidden path is exact dimensional in the metric \(e^{-\gamma j}\) at the first differing nonnegative index \(j\), for each \(\gamma>0\). Its dimension is \(h_{\rm hid}/\gamma\), interpreted as infinite if appropriate. Neither finite stationary entropy \(H(\pi)\) nor a finite hidden alphabet is needed. When the out-degree is bounded this gives an explicit family of singular distribution functions of strictly positive dimension using a separated real encoding.

The aperture of the real encoding and the choice of metric are inputs. The positive residual entropy is forced. Its exact value varies between realizations. For example an independent finite refreshing label adds its entropy to (H2) without changing the observations.

## 1. A criterion that replaces a spectral cut

Use
\[
 X_i=K^{1/2}M_{a_i}K^{1/2},\qquad
 \mathcal V=\overline{\operatorname{span}}\{X_w1:w\text{ finite}\}.
\]
All Hilbert spaces in the proof can be real, with complexification for Fourier calculations. Since the \(X_i\) are self-adjoint, \(\mathcal V\) reduces each and hence \(K=\sum_i X_i\). Its projection also commutes with every \(M_{a_i}\) by injectivity and dense range of \(K^{1/2}\). Thus it contains the polynomials in the likelihoods and is infinite dimensional. No simple spectrum is required.

For unit \(v\in\mathcal V\) put \(Q(v)=\langle v,Kv\rangle>0\). We use the condition
\[
    \frac{\sum_i\|X_i v\|^2}{Q(v)^2}\ \longrightarrow\ \infty
                     \quad\text{as }Q(v)\longrightarrow0.         \tag{H4}
\]
It says that a vector concentrated at very small heat multipliers has at least one letter whose image is large relative to its scalar heat expectation. First we prove it in both asserted cases, including for any finite number of independent copies of the experiment.

### 1.1. What failure would imply

Suppose the ratio stays bounded along unit vectors \(v\) with \(Q(v)\to0\). Use
\[
       E=-t^{-1}\log Q(v),\qquad
       w=K^{1/2}v/\sqrt{Q(v)},\qquad \|w\|=1.
\]
Write \(d\mu_z(\lambda)\) for the spectral measure of \(\Delta\) at \(z\). Directly,
\[
 \int e^{t(\lambda-E)}d\mu_w=1,\qquad
 \int e^{-t(\lambda-E)}d\mu_w\le C,\qquad
 \int e^{-t(\lambda-E)}d\mu_{a_iw}\le C.                            \tag{H5}
\]
For the second bound use \(\|Kv\|^2\le(\#i)\sum_i\|X_i v\|^2\). In particular \(w\) has uniformly bounded moments of all orders of \(|\Delta-E|\). Every \(a_iw\) has uniformly bounded moments of the negative part of \(\Delta-E\), while \(E\to\infty\).

### 1.2. Immersed readouts on general manifolds

For \(f=a_i\), integration by parts gives
\[
 \langle fw,(\Delta-E)fw\rangle
    =\operatorname{Re}\langle f^2w,(\Delta-E)w\rangle
                                    +\int |\nabla f|^2|w|^2=O(1).
\]
Together with (H5) this bounds the full first absolute moment of \(\Delta-E\) at \(fw\). Its fourth moment is \(O((1+E)^2)\). Indeed
\[
 (\Delta-E)^2(fw)=f(\Delta-E)^2w
             +2[\Delta,f] (\Delta-E)w+[\Delta,[\Delta,f]]w.
\]
The commutators have orders one and at most two with smooth coefficients. The first-order norm here is \(O(\sqrt{1+E})\) by integration by parts and the spectral moments of \(w\). The second-order norm is \(O(1+E)\) since \(\|\Delta w\|=O(1+E)\) and the integrated Bochner identity bounds the squared Hessian norm by \(\|\Delta w\|^2+C\|\nabla w\|^2\) on a compact manifold.

Interpolating first and fourth absolute moments now gives
\[
         \|(\Delta-E)(a_i w)\|^2=O((1+E)^{2/3}).
\]
Consequently \(\sum_i\|[\Delta,a_i]w\|^2=o(E)\). But
\(
 [\Delta,a_i]w=(\Delta a_i)w-2\,da_i(\nabla w).
\)
The immersion gives \(\sum_i |da_i(\xi)|^2\ge c|\xi|^2\) uniformly in all tangent spaces by compactness. This forces \(\|\nabla w\|^2=o(E)\), contradicting \(\langle w,\Delta w\rangle=E+O(1)\).

For independent copies use product likelihoods on the product manifold. Summing out the other letters gives the original likelihoods on each factor, so the product likelihood map is again an immersion.

### 1.3. Flat tori with any nonconstant smooth readout

First reduce to the lattice generated by all Fourier indices occurring in the likelihoods. With an integral basis of this lattice the corresponding characters have joint Haar law on a torus of its rank. Heat on this factor has the restricted positive definite quadratic form, and smoothness persists by rapid Fourier decay. The observable subspace belongs to this factor since both heat and multiplication preserve it. We can thus assume that the frequencies of the likelihoods span the ambient real vector space. This property persists under products of independent copies by taking marginals of the product alphabet.

Write \(\lambda(k)=B(k,k)\) for the heat energy, with \(B\) positive definite, and \(w_k\) for the Fourier coefficients. The following selection preserves cancellation between nearby modes. Sample \(k\) with law \(|w_k|^2\). Choose \(b_\ell=(1+|\ell|)^{-D}\) with \(D\) larger than the dimension. By (H5) and change of summation index the expectation of
\[
  \sum_{\ell} b_\ell
  \left[
   e^{t|\lambda(k+\ell)-E|}\frac{|w_{k+\ell}|^2}{|w_k|^2}
    +e^{-t(\lambda(k+\ell)-E)}
              \sum_i\frac{|(a_iw)_{k+\ell}|^2}{|w_k|^2}
  \right]                                                        \tag{H6}
\]
is bounded by a common constant. Sites with \(w_k=0\) are never sampled. For every member of the sequence choose one \(k\) where (H6) is at most that bound. The term \(\ell=0\) gives \(\lambda(k)-E=O(1)\), so \(|k|\to\infty\).

Pass to a subsequence with \(k/|k|\to\theta\), \(\lambda(k)-E\to b\), every \(B(k,\ell)\) convergent in the extended real line, and every \(w_{k+\ell}/w_k\to c_\ell\). The ratios have a uniform polynomial bound by (H6), and \(c_0=1\). Nonzero limits require \(B(k,\ell)\) bounded, hence \(B(\theta,\ell)=0\). The indices with bounded \(B(k,\ell)\) form a subgroup. The finite limit on it is an additive function, bounded by \(C|\ell|\) since the subgroup has a lattice basis in its span. Thus (H6) gives
\[
                   |c_\ell|\le C e^{-c|\ell|^2}.
\]
The function \(F(x)=\sum_\ell c_\ell e^{i\ell\cdot x}\) is analytic, nonzero, and supported in frequency on the hyperplane \(B(\theta,\ell)=0\).

For \(B(\theta,\ell)<0\), the second term of (H6) forces \((a_iw)_{k+\ell}/w_k\to0\). This limit is the \(\ell\)-th coefficient of \(a_i F\), by the uniform polynomial bound and rapid decay of the coefficients of \(a_i\). Projection \(P_-\) onto the strict negative half-space commutes with multiplication by \(F\), since its shifts have zero \(B(\theta,\cdot)\). Therefore
\[
                   F(P_-a_i)=P_-(F a_i)=0 .
\]
The nonzero analytic function \(F\) has dense nonzero set, and \(P_-a_i\) is continuous by absolute Fourier summability. Hence \(P_-a_i=0\). Reality excludes the strict positive half-space too. Every likelihood would have all its frequencies orthogonal to the nonzero direction \(\theta\) for \(B\), a contradiction. This proves (H4) without a time restriction, a spanning first band, or a pointwise rank hypothesis.

## 2. Small probabilities for nearly vanishing history tests

Use the half-history law \(m\) and vectors \(u_s\) from [§1 of the earlier theorem](directed.md). The history starts at the cut and goes outward. Recall
\[
    u_{ws}=\frac{X_wu_s}{\langle1,X_wu_s\rangle},\qquad
    \int_{[w]}u_s\,dm(s)=X_w1,\qquad
    L(s,z)=\langle u_s,u_z\rangle .                                \tag{H7}
\]
Here \(L\) is the density of adjacent past and future relative to \(m\otimes m\), bounded above and below by positive constants. The vectors \(u_s\) are bounded between fixed positive constants as functions on the manifold by the half-step kernel. They have uniformly exponentially small variation on cylinders of length \(j\). For clarity, each \(X_i\) has kernel between constants \(0<l<B\). For positive inputs \(f,g\), the ratio \(X_i f/X_i g\) is a weighted average of \(f/g\) against probability rows with common minorant \((l/B)g/\int g\). Its oscillation is at most \(1-l/B\) times the original oscillation. Apply this to unnormalized successive ratios from two bounded half-history densities. The ratios stay bounded above and away from zero, so final normalization gives the asserted variation. In particular \(u_s\) has a continuous version, as does \(L\). Each next output symbol given any finite observed prefix has probability bounded below by \(p_*>0\).

**Lemma.** Under (H4) there are constants \(C,c,\alpha>0\) such that for every unit \(v\in\mathcal V\),
\[
    m\{|\langle v,u_s\rangle|\le\epsilon\}
            \le C Q(v)^{-\alpha}
                   \exp[-c\sqrt{\log(1/\epsilon)}],
                   \qquad 0<\epsilon<1/2.                         \tag{H8}
\]

For \(v'=X_iv/\|X_iv\|\), positivity gives \(\|X_i v\|\ge (\min a_i)Q(v)\). Cauchy–Schwarz using \(K^{1/2}\) and its inverse on the range gives
\[
 Q(v')\ge\frac{\|X_iv\|^2}{\|K^{-1/2}X_iv\|^2}
     \ge\frac{\|X_i v\|^2}{(\max a_i)^2 Q(v)}
     \ge c_0 Q(v).                                                \tag{H9}
\]
For at least one letter the ratio \(Q(v')/Q(v)\) tends uniformly to infinity as \(Q(v)\to0\), by (H4). Follow the successive unit normals to the prefix, namely \(v_j=X_{s_1\cdots s_j}^*v/\|X_{s_1\cdots s_j}^*v\|\). For small \(\alpha>0\) the function \(V=Q^{-\alpha}\) satisfies
\[
    \mathbb E[V(v_{j+1})\mid s_1,\ldots,s_j]\le \rho V(v_j)
                          \quad\text{if } Q(v_j)<q_0,              \tag{H10}
\]
for constants \(0<\rho<1\) and \(q_0>0\). Indeed choose \(\alpha\) so \((1-p_*)c_0^{-\alpha}<1\), then use the improving letter of probability at least \(p_*\).

On unit vectors with \(Q\ge q_0\), the \(L^2(m)\) norm of \(s\mapsto\langle v,u_s\rangle\) has a positive lower bound. Otherwise a weakly convergent subsequence has nonzero weak limit by compactness of \(K\), whereas the bounded map into \(L^2(m)\) is injective on \(\mathcal V\) by (H7). By cylinder variation, there are a fixed length \(b\) and \(\eta>0\) such that for each such unit vector some length-\(b\) cylinder has \(|\langle v,u_s\rangle|\ge\eta\) throughout.

Run the following sequence of trials, using the observed prefixes. If \(Q<q_0\), advance one symbol. Otherwise test the next \(b\) symbols for the indicated cylinder, stopping on success. The time to success in trials has tail at most \(C V(v)e^{-c n}\) after \(n\) trials. Indeed for the weight \(W=V+M\), the conditional expectation of the next weight times the indicator of no success in the trial is bounded by \(\rho' W\) for a fixed \(\rho'<1\). In the small-\(Q\) region use (H10) and \(V\ge1\). In the other region \(V\) after the block is uniformly bounded by (H9), while success has probability at least \(p_*^b\). Choose \(M\) large and iterate.

Success in at most \(n\) trials means a favorable cylinder starting after \(j\le bn\) symbols. By (H9),
\[
       \|X_{s_1\cdots s_j}^*v\|
          \ge (\min_{i,x}a_i(x)\,Q(v))^j c_0^{j(j-1)/2}.
\]
The normalizing denominator in (H7) is at most one by \(0\le X_i f\le Kf\) for \(f\ge0\). Thus success implies
\[
       |\langle v,u_s\rangle|
             \ge \eta\exp[-C(n^2+n\log(1/Q(v)))].
\]
For \(\log(1/Q(v))\le\sqrt{\log(1/\epsilon)}\), take \(n\) a sufficiently small fixed multiple of \(\sqrt{\log(1/\epsilon)}\), rounded down. The trial bound proves (H8). In the complementary range enlarge \(C\) and decrease \(c\) to make the right side at least one. The lemma follows. In particular every nonzero pairing vanishes only on a null set.

## 3. A determinant at any finite size

For independent \(s_1,\ldots,s_r,z_1,\ldots,z_r\) with law \(m\), put \(G_r=(L(s_i,z_j))\). Then
\[
       \Pr\{|\det G_r|\le\epsilon\}
             \le C_r \exp[-c_r\sqrt{\log(1/\epsilon)}].            \tag{H11}
\]
One can avoid a loss of exponent from successive random orthogonalizations by applying (H8) **once on a product experiment**.

Expose one initial symbol in every history, denoted \(a'_i,b'_j\) here as letter indices. The remaining histories are independent, each with a bounded density relative to \(m\) by (H7). Up to denominators at most one, the determinant is
\[
             \det\big(\langle X_{a'_i}u_{s'_i},
                                  X_{b'_j}u_{z'_j}\rangle\big).
\]
As a multilinear function of the \(2r\) tail vectors this is pairing with a fixed Hilbert tensor. Indeed each factor \(X_{a'_i}^*X_{b'_j}\) is Hilbert–Schmidt, and the determinant is the signed sum over permutations of products of their two-factor tensors. The tensor in \(\mathcal V^{\otimes 2r}\) is nonzero. Each \(X_i\) is injective and self-adjoint on \(\mathcal V\), with dense range there. Its arguments can therefore be chosen to approximate the two copies of any orthonormal \(r\)-frame after application of their corresponding operators.

The cyclic space of the product experiment equals \(\mathcal V^{\otimes 2r}\), since product words yield tensors of equal-length words and one may pad shorter factors at the right by summing out symbols. Its history vectors are the tensor products of the individual ones. Section 1 applies to the product experiment. There are only finitely many first-symbol lists, so (H8) gives (H11). By continuity of determinant on bounded matrices the same estimate, with changed constants, holds for the smallest singular value.

For a hidden state \(x\), write \(g_x^-,g_x^+\) for the half-history densities conditioned on \(H_0=x\), with the past through tick zero and the future starting at tick one. They are bounded by \(1/\pi_x\). Conditional independence gives
\[
   L(s,z)=\sum_x \pi_x g_x^-(s)g_x^+(z),\qquad
   \nu_{s,z}(x)=\pi_x g_x^-(s)g_x^+(z)/L(s,z).                    \tag{H12}
\]
If a fixed set of \(k\) states has posterior mass \(\ge1-\epsilon\) on a set of product probability \(p_0\), then all entries in an independent \((k+1)\)-by-\((k+1)\) grid meet that condition with probability at least \(p_0^{(k+1)^2}\), by conditioning first on rows, then columns and applying Jensen twice. The grid is then within \(C_k\epsilon\) in norm of the rank-\(\le k\) partial sum in (H12). The singular-value bound from (H11) and the upper bound on \(L\) prove (H1). Countable union gives infinite support.

## 4. Exact conditional dimensions without finite state entropy

This section applies to **any** stationary ergodic countable hidden Markov chain with a finite output alphabet. Conditioned on the whole output, the hidden chain is Markov with time-dependent transition probabilities. Given \(H_j\), the hidden past and the next hidden state are independent after conditioning on the two output halves, by the ordinary Markov factorization. Write \(r_j\) for the conditional probability of the realized next state given \(H_j,Y_{\mathbb Z}\). For conditional hidden-path probability \(\mathbb P_Y\), almost surely
\[
    -\log \mathbb P_Y[H_0,\ldots,H_n]
          =-\log\nu_Y(H_0)+\sum_{j=0}^{n-1}(-\log r_j).             \tag{H13}
\]
The first term is finite almost surely. The ergodic theorem for the nonnegative summands, using truncation in the infinite-mean case, gives the limit per tick \(h_{\rm hid}=H(H_1\mid H_0,Y_{\mathbb Z})\). Disintegration and the cylinder geometry give the stated exact local dimension.

To obtain (H2), denote by \(p_j\) the conditional probability of the realized symbol \(Y_{j+1}\) given its strict future. Put \(b_j=g^+_{H_j}(Y_{j+1},Y_{j+2},\dots)\), using the conditional densities of (H12). Bayes' rule gives
\[
               r_j=\frac{P_{H_j H_{j+1}}g_{H_{j+1}}(Y_{j+1})b_{j+1}}
                               {p_j b_j}.
\]
Here \(0<b_j<\infty\) almost surely. In the sum of negative logarithms the boundary difference \((\log b_0-\log b_n)/n\) tends to zero in probability by stationarity, even when these logarithms are not integrable. The other terms have the asserted almost sure ergodic averages. The mean of \(-\log p_j\) is \(h(Y)\) by the finite-alphabet chain rule in reverse time. Comparison of the limits in probability proves (H2).

The rate in (H13) equals the supremum of the conditional entropy rates of finite partitions of the states. For a finite partition \(\mathcal A\), the chain rule and extra conditioning on the preceding hidden state give a lower bound \(H(\mathcal A(H_1)\mid H_0,Y_{\mathbb Z})\) on its rate. Increasing finite partitions give \(h_{\rm hid}\). Conversely, for any finite \(F\) of mass at least \(1-\epsilon\), reveal \(H_0\) on \(F\) and a single exceptional symbol otherwise. Then
\[
 H(\mathcal A(H_1),\ldots,\mathcal A(H_n)\mid Y_{\mathbb Z})
       \le \log(|F|+1)+n h_{\rm hid}
                                  +n\epsilon\log|\mathcal A|.
\]
The middle term bounds the contribution from the revealed starting states, by the conditional Markov chain rule. Let \(n\) tend to infinity, then \(\epsilon\) to zero. This characterization also proves equality of the two time orientations of \(h_{\rm hid}\), since finite-block entropy conditioned on the entire output is unchanged by reversing the block order and translating it.

## 5. A lower bound from the mass of a single state

Infinite posterior support and the bridge argument of [the earlier note](directed.md) already imply strict positivity. The quantitative bound (H3) uses a different mechanism. On the event of a return to a fixed hidden site, the posterior log probability carries a past–future interaction of definite size. Visits to the same site regenerate independent blocks. If the rate in (H13) were very small, the log probability would be nearly invariant through many returns, incompatible with orthogonality of the interactions at separated returns.

Fix a state \(o\), \(p=\pi_o>0\), \(s=\log(2/p)\), and use \(\mathbb P_*=\mathbb P(\,\cdot\mid H_0=o)\). Write \(\tau_j\) for the successive visit times of \(o\), indexed on both sides of \(\tau_0=0\). The cycles from just after one visit up to and including the next, with outputs at these times, are iid under \(\mathbb P_*\). This follows by factoring the probabilities of prescribed excursions on both sides of the fixed visit. Every cycle has mean length \(1/p\) by stationary recurrence. Set
\[
     v_j=\Pr\{H_j=o\mid Y_{\mathbb Z}\},\qquad
     L_j=\log v_{\tau_j}.
\]
The \(L_j\) have identical distributions under \(\mathbb P_*\). Since \(\mathbb P_*\{v_0<e^{-u}\}\le e^{-u}/p\), their \(L^2(\mathbb P_*)\) norms are at most \(Cs\).

### 5.1. A definite mixed component at every return

At the origin visit the two output halves \(S,Z\) are independent with respective densities \(g_o^-,g_o^+\le1/p\) relative to \(m\). By (H12),
\[
        L_0=\log p+\log g_o^-(S)+\log g_o^+(Z)-\log L(S,Z).
                                                                    \tag{H14}
\]
All these terms are square integrable under \(\mathbb P_*\), since \(x(\log x)^2\) is bounded on every bounded interval after filling its value at zero.

Let \(\mathcal C\) denote subtraction of the two one-sided conditional means and addition of the overall mean in the product of the two half laws. This is the orthogonal projection to the functions centered separately in each variable. The first three terms of (H14) disappear. For two independent copies of each half, the mixed difference
\[
  \Omega=\log L(S_1,Z_1)+\log L(S_2,Z_2)
                  -\log L(S_1,Z_2)-\log L(S_2,Z_1)
\]
has second moment \(4\|\mathcal C\log L\|_2^2\) by centering. If \(|\Omega|\le\eta\le1\), the two-by-two determinant of the corresponding \(L\) entries has magnitude at most \(C\eta\). The density of this fourfold sampling relative to independent draws from \(m\) is bounded by \(p^{-4}\). Thus (H11) gives probability at most \(1/2\) for \(\eta=\exp(-C_1s^2)\) with \(C_1\) large. It follows that \(\|\mathcal C\log L\|_2\ge c\eta\).

Use the \(b\) cycles just before and the \(b\) cycles just after visit \(j\), and let \(\mathcal W_j\) be the functions of those \(2b\) cycles with conditional mean zero given either block of \(b\) alone. For \(b=\lceil C_2 s^2\rceil\) with large enough \(C_2\),
\[
               \|\operatorname{proj}_{\mathcal W_j} L_j\|_2
                          \ge \sigma:=\exp(-C_3s^2).               \tag{H15}
\]
Indeed the two blocks contain at least \(b\) output symbols on each side. By the cylinder variation in §2, \(\log L\) is approximable uniformly to \(Ce^{-cb}\) by a function of those symbols. Its centered version lies in \(\mathcal W_j\). Centering is contractive and kills the first three terms of (H14), also when the conditioning variables are the full past and future cycles. Translation in the iid cycle sequence gives (H15) at every visit.

The subspaces \(\mathcal W_{2b},\mathcal W_{4b},\ldots\) are pairwise orthogonal by independence of disjoint cycle blocks. If \(\|L_j-L_0\|_2<\sigma/2\) at each of \(N\) such indices, Bessel gives \(N\sigma^2/4\le\|L_0\|_2^2\le C s^2\). Consequently for some \(1\le j\le\exp(C_4s^2)\),
\[
                       \|L_j-L_0\|_2\ge\sigma/2 .
\]
Truncate logarithms below at \(-M\), \(M=C_5s^2\). The \(L^2\) error per logarithm is at most \(\sqrt{2e^{-M}/p}\), by the tail bound above, so the truncated difference has norm at least \(\sigma/4\) for large \(C_5\). The truncated log is \(e^M\)-Lipschitz on \([0,1]\). Since probabilities differ by at most one, this proves
\[
           \mathbb E_*|v_{\tau_j}-v_0|\ge \exp(-C_6s^2).            \tag{H16}
\]

### 5.2. Conditional entropy controls variation through visits

Sample two conditionally independent hidden lifts \(H,H'\) of the same output. For each deterministic \(k\ge1\),
\[
 \Pr\{H_0=H'_0,\ H_k\ne H'_k\}\le k h_{\rm hid}.
\]
Condition on the output and the common starting site. The probability that two draws of the endpoint differ is at most its entropy, by \(1-\sum a_i^2\le-\sum a_i\log a_i\). The weights for the common starting site are squared posterior probabilities, at most the single posterior weights. The endpoint entropy is bounded by the conditional path entropy \(k h_{\rm hid}\). The same argument holds in reverse by §4.

It follows that
\[
 \mathbb E\left[{\bf1}_{\{H_0=H_k=o\}} |v_k-v_0|\right]
                           \le 2k h_{\rm hid}.
\]
Indeed given the output, \((v_0-v_k)_+\) is at most the probability that \(H'_0=o,H'_k\ne o\), and the opposite sign uses the reverse event. Summing through \(K_0\) and bounding later visits by \(\mathbb E_*\tau_j/K_0=j/(pK_0)\) gives
\[
       \mathbb E_*|v_{\tau_j}-v_0|
                   \le \frac{K_0(K_0+1)}p h_{\rm hid}
                                      +\frac{j}{pK_0}.
\]
Take \(K_0=\lceil\exp(C_7 s^2)\rceil\) large enough to make the last term less than half the lower bound in (H16). This proves (H3). All constants are properties of the target output. Only the single mass \(p\) enters from the realization.

## 6. Geometry and an actual singular distribution function

A placement application makes the lower bound uniform. Suppose the chain has unit-separated sites in \(\mathbb R^n\), jumps at most \(A\), and an upper gap \(\theta>0\) for its additive reversibilization, meaning \(\langle f,(I-P)f\rangle\ge\theta\operatorname{Var}_\pi f\) on real functions. Apply the inequality to the individually clipped coordinates of the placement. Their total variance is at most \(A^2/(2\theta)\) by the sum of the squared one-step differences. The same bound holds without clipping by Fatou on two independent stationary sites, using the pairwise formula for variance. A ball of radius \(A/\sqrt\theta\) about the barycenter therefore contains at least half the mass. Packing provides a site of mass at least
\[
              [\,2(1+2A/\sqrt\theta)^n\,]^{-1}.
\]
In particular
\[
       h_{\rm hid}\ge
       \exp\!\left[-C\big(1+n\log(1+2A/\sqrt\theta)\big)^2\right].
                                                                    \tag{H17}
\]
The full singular-value cutoff of [the mixed-time construction](construction.md) supplies such a gap at each fixed measured time. This conclusion needs no regularity of the hidden family as that time varies.

Suppose the out-degree is bounded by \(D\). By (H2), (H3) and the conditional chain rule, \(0<h_{\rm hid}\le\log D\), so \(D\ge2\). Assign each state's possible successors distinct digits among \(0,2,\ldots,2D-2\) in base \(2D\). Place the initial states in countably many disjoint closed subintervals of \([0,1]\), each isolated from all the others, for instance \([4^{-j},2\cdot4^{-j}]\), \(j\ge1\). Encode the successive digits by the affine image of their base-\(2D\) expansion in that interval. Within each initial state this is bi-Lipschitz up to fixed scale for the prefix metric with \(\gamma=\log(2D)\), by separation of the digits. For almost every output \(y\), the pushforward of the posterior path law is exact dimensional with
\[
                   \dim \mu_y=\frac{h_{\rm hid}}{\log(2D)}\in(0,1).
\]
It is non-atomic and supported on a Lebesgue-null countable union of deleted-digit carriers up to a possible limit point. Hence \(F_y(t)=\mu_y([0,t])\) is a continuous singular distribution function. The specified dimension belongs to its Stieltjes measure. The choice of ordering, digits and base is external, whereas the numerator is the conditional entropy of the given realization. Equation (H17) supplies a positive dimension floor at fixed geometry and gap.

For a reducible stationary chain apply the results in each positive-mass recurrent class. Its output law is the same target since the latter is ergodic, and conditioning on the output leaves the class probabilities unchanged. The dimensions may then vary by class, which is detectable already from the initial hidden state. The assertion of one common exact dimension is made for an irreducible class. The posterior estimate (H1) applies to the whole stationary mixture by its factorization (H12).
