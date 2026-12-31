# A square-root selector for every normal homogeneous metric

**Theorem GS+.** Under the assumptions of [GS](general-selector.md), on \(E_m\) the constant projection agrees with a linear combination of allowed words whose maximal length is \(O(\sqrt m)\) and whose coefficient absolute sum is at most \(\exp(O(m^{3/2}))\). The statement holds for arbitrary invariant inner products defining the normal metric, including irrational relative scales on the simple factors. The implicit constants may depend on the fixed experiment.

The change to GS is to find a Weyl-transformed basis in a prefix of **constant length**. Its heat ratios then test each later step against the already verified part of the path. No list of long-path Casimir differences is required.

## 1. A bounded prefix

Use the notation and the two representation facts of [GS §1](general-selector.md). Take \(\tau_1,\ldots,\tau_r\) a basis of \(V\) of occurring highest weights and \(\tau=\sum_a\tau_a\). Form a prefix of \(1+\#\mathrm{wt}(\tau)\) designated steps of type \(\tau\), with just one copy each of \(\tau_1,\ldots,\tau_r\), in order, between consecutive designated steps. Write \(p\) for its length. Append \(b=\lceil\sqrt m\rceil\) copies of each basis type in successive runs. Use the fixed-type word operators of GS §1 with target labels \(\gamma_j=\sum_{\ell\le j}\xi_\ell\), where \(\xi_\ell\) is the step type. On the constant input these follow just the target path. With one heat at each gap and both ends, this preliminary word combination has length \(O(b)\), log cost \(O(b^3)\) and output on the unit of norm at least \(e^{-C b^3}\).

For a path of labels \(\lambda_j\) write \(\mu_j=\lambda_j-\lambda_{j-1}\), \(H_j=h(\lambda_j)\), \(H_j^0=h(\gamma_j)\). Apply (GS3) just on the prefix. Explicitly, for each pair of designated steps \(i<j\) with matching increments the ratio
\[
        \frac{H_jH_{i-1}}{H_{j-1}H_i}
          =\exp\left[-2\left\langle\mu_i,
                       \sum_{\ell=i}^{j-1}\mu_\ell\right\rangle\right]
\]
has only a fixed finite list of possible values. Kill all except the target by the corresponding binomials normalized at the target path. Pigeonholing supplies a matching pair. Equality of the pairing sum to its maximum then forces \(\mu_i=w\tau\) and every intervening \(\mu_\ell=w\xi_\ell\) for one Weyl element \(w\), by GS fact 2. Hence for some prefix gap beginning just after position \(q\),
\[
                     \mu_{q+a}=w\tau_a\quad(1\le a\le r).
\]
All these increments are differences of occurring labels, so \(wV=V\). Neither \(w\) nor \(q\) will be chosen in advance.

## 2. One test per possible wrong increment

Define the *normalized* variables and their successive ratios
\[
 Y_i=H_i/H_i^0,\qquad R_j=Y_{j-1}/Y_j .
\]
Fix a possible gap \(q\). Suppose it supplies the displayed basis and the same \(w\) has continued through step \(j-1\), where \(j>q+r\). Thus \(\lambda_{j-1}=\lambda_q+w(\gamma_{j-1}-\gamma_q)\). Put \(x=w^{-1}(\lambda_q+\rho)-(\gamma_q+\rho)\). Direct subtraction of the quadratic Casimirs gives
\[
       \log R_{q+a}=2\langle x,\tau_a\rangle .
\]
If the next increment is wrong then \(\mu_j=w\nu\) for some \(\nu\in\mathrm{wt}(\xi_j)\cap V\), \(\nu\ne\xi_j\), by Weyl invariance. For this choice
\[
 \begin{aligned}
   \log R_j&=2\langle x,\nu\rangle-\Delta_{j,\nu},\\
   \Delta_{j,\nu}
     &=2\langle\gamma_{j-1}+\rho,\xi_j-\nu\rangle
                                    +|\xi_j|^2-|\nu|^2 .
 \end{aligned}
\]
Crucially \(\Delta_{j,\nu}\ge c>0\) uniformly. The squared-norm difference is nonnegative, \(\gamma_{j-1}\) is dominant, and \(\xi_j-\nu\) is a nonzero nonnegative integral combination of simple roots. The pairing with \(\rho\) is strictly positive on each such root. In the purely toral case there are no wrong increments.

Write \(\nu=\sum_a c_a\tau_a\) with rational coefficients. This uses only the integral weight lattice, independently of the metric. A fixed positive integer \(N\) clears the denominators for all possibilities, since the set of types is fixed. Expand the Laurent monomial
\[
                  R_j^N\prod_a R_{q+a}^{-Nc_a}=Y^{u_+}/Y^{u_-}
\]
into its positive and negative parts. Both have uniformly bounded degree. On the hypothesized wrong continuation the ratio is exactly \(e^{-N\Delta_{j,\nu}}\). Insert the ordinary polynomial
\[
                \frac{Y^{u_+}-e^{-N\Delta_{j,\nu}}Y^{u_-}}
                     {1-e^{-N\Delta_{j,\nu}}}.                    \tag{S+}
\]
It kills this continuation and equals one on the target. Each \(Y_i\) is just an extra heat at position \(i\) times \(1/H_i^0\). The denominator is bounded away from zero, and \(1/H_i^0\le e^{C b^2}\).

Take (S+) for every possible prefix gap \(q\), every \(j>q+r\) and each listed wrong \(\nu\). There are \(O(b)\) factors altogether, costing \(O(b)\) extra heat steps and \(O(b^3)\) in log coefficient sum. For the gap actually supplied by §1 every first wrong step after it would be killed by its own factor. Consequently the **entire tail** follows one \(w\). There is no need to identify the successful gap or test the alignment of earlier positions.

## 3. Interpolation and closure

Use [GS §§2, 4](general-selector.md) once, on the tail beginning just after position \(p\). The shift is
\[
         x'=P_V[w^{-1}(\lambda_p+\rho)-(\gamma_p+\rho)].
\]
Since \(wV=V\), the shifted points lie on finitely many translates of \(\sum_a\mathbb Z\tau_a\) and have norm \(O(m)\) for inputs in \(E_m\). For the run starting at \(i=p+(a-1)b\), \(Y_{i+u}=Y_i e^{-2u\langle x',\tau_a\rangle}\). Thus the shifted-lattice polynomial of GS §2 with frequencies of size \(O(m)\) is realized, up to nonzero common factors, by \(O(m/b)=O(b)\) extra heat steps at log cost \(O(b^3)\), exactly as in (GS4). Its value on the target is one and all surviving shifts satisfy \(|x'|\le C\).

Now \(\gamma_p\) has bounded norm because the prefix has fixed length. Also \(w^{-1}\lambda_p\in V\). Hence \(|\lambda_p|\le C'\), and the bounded prefix increments imply \(|\lambda_0|\le C''\). It suffices to precompose with the **fixed** polynomial
\[
               \prod_{\substack{\lambda\in\Gamma\\0<|\lambda|\le C''}}
                  \frac{K-h(\lambda)I}{1-h(\lambda)}.
\]
No secondary selector is needed.

The resulting \(U\) kills \(E_m\ominus\mathbf1\) and retains \(\|U1\|\ge e^{-Cb^3}\). By the additive frequency estimate of [HP](homogeneous-precision.md), \(U^*U1\) lies in \(E_{C b}\subset E_m\) for sufficiently large \(m\). Thus \(U^*U/\|U1\|^2\) acts as the required projection there, and its real part suffices for real likelihood words. Reversing words preserves the exterior heat steps. The length is \(O(b)\) and the log coefficient cost \(O(b^3)\), also after expanding the blanks. Bounded smaller cutoffs use a fixed larger selector. This proves GS+.

In the critical determinant estimate of [GS §6](general-selector.md) the initial radius can therefore be taken of order \(H^{3/8}\) on every normal homogeneous quotient, with final radius of order \(H^{3/4}\). The precision exponents in (GS2) are unchanged. This argument is an upper bound on selector length and does not establish that square-root length is minimal.
