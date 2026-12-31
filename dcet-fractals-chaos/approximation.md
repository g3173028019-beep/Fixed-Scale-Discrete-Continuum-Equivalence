# A sharp precision exponent for finite reversible models

Use the full first band of the square torus or round sphere and the positive finite readout of [Theorem 9](precision.md). Each observation is made at step \(t>0\), fixed throughout. Allow a blank symbol with likelihood one at any time, so gaps of any positive integer length are included.

**Error criterion.** Require absolute error at most \(\delta\) for every next-symbol probability after every finite past, every finite word probability, and every normalized overlap (18). All strings can be arbitrarily long. We use the same \(\epsilon\) in the affine likelihoods as in Theorem 9. The model must have well-defined positive probabilities for the readout. This is one choice of approximate equivalence derived from exact DCET. Absolute errors for the readout leave open relative errors of arbitrarily rare long words and errors on products deconvolved with exponentially large coefficients.

Let \(s(\delta)\) be the least number of sites. Require the discrete band isometry and actions, the complete upper cutoff, reversibility and positive stationary masses exactly. The spacing is fixed. The jump cap for these finite approximants may depend on accuracy. In the lower bound even an arbitrary finite-state hidden Markov model for the readout suffices.

**Theorem 10.** For \(L=\log(1/\delta)\), with \(V\) as in (19),
\[
  1\ \le\ \liminf_{\delta\downarrow0}
       \frac{s(\delta)}{V(L/(2t))^{d/3}}
    \ \le\ \limsup_{\delta\downarrow0}
       \frac{s(\delta)}{V(L/(2t))^{d/3}}\ \le\ 2^d .               \tag{22}
\]
The lower bound already holds for absolute errors on single word probabilities alone, even when blanks are excluded. The upper bound admits strictly positive transitions and positive semidefinite steps. On the circle the ratio tends to one. For placement in \(n\) coordinates the least diameter divided by spacing in this problem has order \(L^{d/(3n)}\). On the four-torus the number of sites has order \(L^{4/3}\), whereas an exact all-order model must be infinite.

## 1. A rank test at the relevant scale

Take all axes in Theorem 9 with \(tC_j\le (1-\eta)L/2\), \(0<\eta<1\). The proof of (21) represents each **unit** axis by a linear combination of unnormalized word states \(p(w)v_w\) with coefficient sum at most
\[
              \exp((1-\eta)L/2+O(L^{1/3})).
\]
Use the expansion before normalizing. On the sphere one uses the rotation average or a finite convex representation on the finite-dimensional space of words of that length. By (18) the corresponding pairings are linear combinations of joint word probabilities with one central blank, which can be summed over the fixed alphabet. The cross matrix at the cut of any \(s\)-state hidden Markov model has rank at most \(s\), by conditioning on the central state. Thus an approximation with word error \(\delta\) gives a matrix of rank at most \(s\) within \(O(\exp(-\eta L+O(L^{1/3})))\) entrywise of the identity of the retained size. Its operator error tends to zero since that size is polynomial in \(L\). This proves the lower bound.

## 2. Positive finite construction

Set \(S=(1+\eta)L/2\). Keep the axes with \(t C_j\le S\), retaining conjugate pairs on the torus and whole harmonic degrees on the sphere. Let \(K_S\) be the spectral truncation of \(K\) to these axes, viewed first as a continuous kernel. All sufficiently large cutoffs give common bounds \(0<m\le K,K_S\le M<\infty\) by strict heat positivity and uniform convergence of the spectral expansions. On the sphere this convergence follows from the addition formula and polynomial multiplicities. On the torus it follows from Gaussian summability.

Choose positive cubature integrating every product of two retained functions times a band likelihood or the unit. On the sphere degree \(2l+1\) suffices for highest retained degree \(l\). On the torus take the sum of the retained frequency set with itself and with the set of allowed single increments. The convex hull theorem applied to a real basis including one gives at most the dimension of this space many nodes. See [Bayer and Teichmann on positive cubature](https://arxiv.org/abs/math/0502473). The number is at most
\[
                  (2^d+o(1))V(S/t)^{d/3}.
\]
For the torus the limiting body in (20) is convex, since every integrand is the square of a nonnegative convex function. Its doubled body with a bounded padding contains the required sumset up to a relative \(o(1)\) enlargement. On the circle the \(2l+2\) equally spaced nodes integrate through degree \(2l+1\), by a geometric series, yielding the improved constant one.

Use the cubature masses \(\pi_y\), the band values at the nodes and transition \(P(x,y)=K_S(x,y)\pi_y\). The retained functions are exactly orthonormal there. The transition has their exact heat eigenvalues and is zero on the remaining directions. This proves stationarity, reversibility, positive semidefiniteness and the entire upper cutoff for sufficiently large \(S\). Cubature exactly preserves the update on the retained space, since every product needed for the matrix of a likelihood is integrated. Thus every finite word law agrees with that of the continuous chain with kernel \(K_S\). Spatial placement of the abstract nodes can use any separated grid box with the chosen number of sites. Packing gives the reverse diameter bound.

## 3. One deleted middle propagation

Consider an arbitrary string of likelihoods and blanks propagated by any mixture of \(K\) and \(K_S\). Replace one intervening \(K\) by \(K_S\). Condition on the left and right subwords separately, with stationary initial distribution and reverse orientation on the right. Their normalized densities at the two ends of the intervening gap, **after** the respective adjacent likelihoods, are \(a,b\). If either subword is empty use one. The joint word probability divided by the product of the two subword probabilities equals \(\langle a,K b\rangle\) or \(\langle a,K_S b\rangle\), each in \([m,M]\).

For degree or frequency \(j\), write \(\lambda_j\) for its heat energy and \(l_j\) for its degree or \(\ell^1\)-length. The last-path argument of (21), with the final propagation absent, gives
\[
               |a_j|,\ |b_j|\ \le\
                  \exp[-t(C_j-\lambda_j)+O(1+l_j)] .
\]
Every retained propagation uses the same damping, while an omitted frequency contributes zero. The likelihood normalization is bounded below at every step, including blanks. The sphere bound follows on blocks as in Theorem 9. Consequently the change of **log** word probability is at most
\[
    m^{-1}\sum_{tC_j>S}
        \exp[-2tC_j+t\lambda_j+O(1+l_j)]
             \le \exp[-2S+O(S^{2/3}+\log S)].                      \tag{23}
\]
Here \(\lambda_j=O(1+C_j^{2/3})\), and polynomial counting absorbs multiplicities. The middle step is counted once. This establishes the factor two in the leading cutoff.

## 4. Uniformity over histories of arbitrary length

For any single choice of kernel in \([m,M]\), predictions from arbitrary initial probabilities forget the initial law exponentially when conditioned on a common suffix. Condition on all observations in that suffix. The transition to the next state, given the remaining suffix, has density proportional to \(K(x,y)h(y)\), where \(h\) is the current likelihood times the likelihood of the remaining future, with the same \(h\) for both initializations. It minorizes \((m/M)h(y)/\int h\). Each such transition contracts total variation by \(1-m/M\), whatever the initial distribution after conditioning. A final unobserved prediction step turns this into a uniform density bound by \(M\) times the total variation norm. Thus every predicted density changes in sup norm by \(O((1-m/M)^{k-1})\) if we forget everything before its most recent \(k\) symbols. The argument applies to both continuous kernels, with blanks allowed.

Choose \(k=C L\) rounded up with \(C\) large. The forgotten segment costs \(O(\delta^2)\) uniformly for next probabilities and normalized overlaps, since these are integrals against bounded likelihoods or probability densities. For lengths through \(2k+1\) telescope (23) and use the ratios (18) or the next-symbol ratio. The log error is \(O(k)\exp[-2S+O(S^{2/3}+\log S)]=o(\delta)\), and the ratios are uniformly bounded.

For single word probabilities, when there are \(j\) nonblank observations the probability is at most \((\max a)^j\), where \(\max a<1\) ranges over nonblank likelihoods. Across a run of blanks a gap of \(q\ge1\) steps uses \(K^q\) or \(K_S^q\), still in \([m,M]\) with omitted multipliers \(e^{-qt\lambda_i}\le e^{-t\lambda_i}\). The same estimate (23) applies once per gap, with the final-path bound for either direction since longer waits only improve damping. This bounds absolute error uniformly by \(O(\sup_j j(\max a)^j)\) times (23). Finally take \(\eta\) arbitrarily small in both bounds to obtain (22).
