# Recognizing the canonical continuum from the word table

The last question can be posed on the discrete side alone. Given exact stationary word probabilities of a countable model, when do they agree with ordinary heat on a smooth closed connected manifold with a **locally injective** continuous readout? The following theorem is an intrinsic, generally infinite test. Its geometric part tests a specific metric space computed from the table. It does not search over proposed manifolds or over dictionary maps.

The alphabet is finite. Allow real linear combinations of letters and use the blank \(1\) by summing all letters. The data include all finite observations at one fixed tick. Take this as the unit of time. A word beginning with an observation at time zero is allowed to have any number of blanks first.

## 1. The canonical Hilbert space

Use formal real words acting on an empty vector \(\mathbf 1\), built by applying a letter symbol \(M_i\) or a forward step \(K\) on the left. To recover scalar expectations even when several letters have the same time, impose this test.

* For each finite ordered list of \(m\) letters, its probabilities at successive positive integer gaps \(n_i\) must extend to a table at nonnegative integer gaps. Separately in each gap, with every other integer gap fixed, the entries must be moments of a finite signed measure on \([0,1]\) with zero atom at zero. The extensions must respect the unit, blank, omission, and summation rules, including addition of gaps. Initial and terminal waits leave the expectation unchanged. The empty expectation is one.

The extension is unique if it exists. Two signed measures agreeing at all positive exponents differ only at zero by polynomial approximation. Restore missing zero entries one coordinate at a time. For an actual heat model the measures are spectral matrix elements, and injectivity of the positive heat step removes an atom at zero.

Use this table to evaluate the formal inner product of \(u,v\) by reversing the letters and steps of \(u\) and concatenating with \(v\), combining adjacent waits and putting zero between adjacent marks. Require a symmetric positive semidefinite form. On the quotient by its nullspace require the formal left operators to descend with
\[
        0\le M_i\le1,\qquad \sum_iM_i=1,\qquad
        0\le K\le1,\qquad K=K^*,\quad M_i=M_i^* .
\]
Use the Hilbert completion \(\mathcal H\). Require \(K\mathbf1=\mathbf1\), \(\ker K=0\) on the completion, and commutation among the \(M_i\). No commutation of \(M_i\) and \(K\) is required. Subscripts \(i\) here refer to actual likelihood letters.

## 2. Extracting the space

Use \(P_t=K^t\) by spectral calculus at **positive rational times**. Build the cone of finite positive sums of words applied to \(\mathbf1\) using these operators and nonnegative continuous functions of the commuting \(M_i\) on their joint spectrum. Polynomials with rational coefficients squared are enough as approximants to the functions by uniform approximation of square roots. Require every nonzero cone element \(v\) to have \(\langle\mathbf1,v\rangle>0\). Take the closure of
\[
             \left(\frac{P_t v}{\langle\mathbf1,v\rangle}\right)
                          _{t\in\mathbb Q_{>0}}
\]
in the product of the Hilbert norm topologies. Call it \(\mathcal C\), and require it compact. Its elements satisfy \(c_{s+t}=P_s c_t\). No short-time \(L^2\) limit is required.

Find a nonnegative integer \(d\) for which, for each **fixed** \(c\in\mathcal C\),
\[
      b(c)=\lim_{t\downarrow0}(8\pi t)^{d/2}\|c_t\|^2
\]
exists finitely, and its maximum \(V\) over \(\mathcal C\) is finite, positive and attained. Limits here and below are rational-time limits. There is at most one such integer by testing a maximizer. Form the set \(B=\{c:b(c)=V\}\). For \(c,e\in B\) set
\[
 \begin{split}
      k_t(c,e)&=\langle c_{t/2},e_{t/2}\rangle,\\
      D(c,e)^2&=\lim_{t\downarrow0}-4t\log k_t(c,e),\\
      f_i(c)&=\lim_{t\downarrow0}\langle c_t,M_i\mathbf1\rangle .
 \end{split}
\]
Require strictly positive \(k_t\), existing limits, a metric \(D\), and a continuous locally injective probability tuple \(f\).

## 3. The remaining tests

Require the following on this **computed** space.

1. The distance space \((B,D)\) is a closed connected smooth Riemannian manifold of dimension \(d\), with its ordinary length distance and volume \(V\). The functions \(k_t\) are its heat kernels relative to normalized volume at positive rational times. For \(d=0\) use the one-point convention.
2. The span of \(c_t\) over all selected curves and positive rational times is dense in \(\mathcal H\). With \(\mu_B\) normalized volume, require
\[
 \langle c_s,M_i e_t\rangle
          =\int_B k_s(c,z) f_i(z) k_t(z,e)\,d\mu_B(z)
\]
for all selected \(c,e\), times \(s,t\) and marks. This checks multiplication on the state sections. In particular no replacement of a vector by a multiplication operator is inferred from its value at the unit.

**Theorem HR.** These conditions are necessary and sufficient for exact realization of the full stationary law by ordinary heat on a closed connected smooth manifold with a locally injective continuous observation. When they pass, every ordinary heat realization, even with a continuous observation lacking local injectivity, is a Riemannian submersion onto the extracted \(B\) with minimal fibers and the extracted likelihoods pulled back. For the latter assertion assume the passing tests above and the exact word equality. The submersion is unique. If a smooth observation is required, add smoothness of the extracted tuple.

**Necessity.** Apply [HI](canonical-base.md) to an existing model. Its base has the same law. Formal evaluation by functions on that base realizes the table and the Hilbert space is its closed word span by the Gram construction. This span is all of \(L^2(B,\mu_B)\). In fact the cone of HI gives every point mass in the weak closure, hence every heat-kernel section in the closed span. Passing from arbitrary positive times to rational ones makes no difference by strong continuity. Continuous functions of the marks act in the closed span by polynomial approximation. The joint spectrum is the entire compact marked image since the smooth model has full support.

Every probability on the base is in the weak closure of the normalized cone by taking finite mixtures of point masses. The map \(\sigma\mapsto(P_t\sigma)_{t>0}\) on rational times is continuous from the weak topology by continuity of the kernels and compactness. Thus \(\mathcal C\) consists precisely of these curves, and is compact. For fixed \(\sigma\), the half-step identity and the diagonal calculation of [HD](heat-return.md) give
\[
                      b(c)=\operatorname{vol}(B)
                                      \sum_z\sigma\{z\}^2 .
\]
Exactly the Dirac masses maximize this coefficient. Their pairings give the heat kernel, [Varadhan's formula](https://www.math.uni-bielefeld.de/~grigor/cornell-lect.pdf#page=6) gives the distance, and the heat approximation of a continuous function gives the tuple. Both remaining tests follow.

**Sufficiency.** Map \(c_s\) to the function \(k_s(c,\cdot)\) on the extracted manifold. This preserves inner products: the entrance law and self-adjointness give \(\langle c_s,e_t\rangle=k_{s+t}(c,e)\), which equals the inner product of the corresponding kernel sections by heat composition. Thus the map extends to a unitary by the span test and injectivity of heat on the extracted manifold. It carries \(\mathbf1\) to the constant since all sections have unit integral on both sides. It intertwines \(K\) by translation of the curves, and all \(M_i\) by the multiplication test. Every stationary word therefore agrees.

For completeness, under this identification every normalized word curve is the smoothing of the corresponding marked density. By compactness of probabilities on the extracted space, any selected curve is the smoothing of a weak limit of normalized positive word densities. Since its image is the actual heat section at the selected point, this limit is the point mass there, by letting time decrease to zero on continuous functions. Thus every point is accessible against every competitor by (HI1). The proof of HS gives the submersion and uniqueness. Smoothness descends through the finite local isometries in the necessary direction. \(\square\)

The geometric verification in §3 is a substantial part of the theorem. It rules out candidates with the right short-time exponent but an incompatible metric or heat kernel. The test compares exact data, with arbitrarily long stationary words at a fixed tick. It neither classifies singular immersion failures nor decides recognition by a finite algorithm. In particular it leaves the original microscopic spacing untouched.
