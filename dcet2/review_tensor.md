# Review of the tensor construction and the sharp regularity thresholds

**Verdict.** [UPT](upper_tensor.md), [UP](upper_profiles.md) and [U4+ §6](upper_four.md) pass. At \(d=4,r=2\) the ordinary-heat answer is sharp on all three specified bands, including a simultaneous family with no uniform norm bound. The larger-band answer is also sharp as a worst case over products of two closed surfaces. This last class has genuine product structure. The same universal claim on arbitrary smooth four-manifolds does not follow here.

For a nonempty family of ordinary-heat bounds \(Ue^{-sL}:L^2_{\rm pair}\to L^{2/(1-x)}\), with \(0<x\le1,\ s>0\) and the endpoint \(x=1\) meaning \(L^\infty\), the exact minima at this rank are

| Complete band on the selected product | \(\inf s/x>0\) | \(\inf s/x=0\) |
|---|---:|---:|
| 16 modes, through 5 | 3 | 4 |
| 17 modes, the next single line | 4 | 5 |
| 26 modes, through 7 | 4 | 5 |

For the two larger bands at rank two, all exponent families in dimensions \(n\ge4\) are classified. Dimension three is excluded unless every power is at least two and the infimum of \(s/x\) on the power-two requests is positive. When those two conditions hold, existence in dimension three remains open here, including for an empty family. Thus a single ordinary-heat requirement resolves the placement minimum, while an arbitrary stronger damping need not do so. Sections 4–5 below give a monotone-profile extension and a separate bound for fractional smoothing on the smaller band.

## 1. The algebra and locality of UPT

The high decomposition is by the largest **factor** energy in shifted units. Every tensor omitted from the low rectangle has total energy at least \(R-1\), and every tensor in the low or primary rectangles has energy \(O_{p,W}(R)\). Weyl counting and polynomial eigenfunction suprema supply the necessary uniform heat approximation and polynomial size bounds. A high index at least twice the lower maximum is separated in one factor, so the one-factor commutator estimate controls the full entry, including unbounded final shells. In (FE7) the unobserved low inputs have zero first-shell secondary term. On every later shell the ratio-two estimate applies. A uniform \(O_N(R^{-N})\) bound on the full secondary norm follows by summing squared estimates on dyadic subdivisions, with at most polynomially many levels on each. For observed inputs the fixed smooth pair products supply that bound directly.

The correction to the high-high multiplier between distinct shells has coefficient
\[
                \frac{1-\cos(\theta_q-\theta_{q'})}
                     {\sin\theta_q\sin\theta_{q'}} .
\]
Each shell splits into at most \(p\) disjoint rectangles by the first coordinate reaching its lower threshold. The \(O(W^{-2})\) neighbor correction therefore gives total tensor coefficient cost \(O(1/W)\). For two nonneighboring rectangles a factor distinguished by the higher rectangle is separated from its lower partner, and the corresponding block norm decays faster than every power of \(R^{-1}\), by Hilbert–Schmidt summation in that factor. The remaining factors are bounded. The order of choices, first \(W\) and then \(R\), gives the small **sum** of projective costs in (UP3) even with the infinite last shell. Only finitely many copies are needed, independently of \(R\) after \(W\) is fixed.

The finite alphabet argument works on a nonrectangular complete band. The centered factor lists consist of distinct eigenletters occurring among the tensor eigenletters. A tuple from the exact factor hulls produces a point of the measured convex hull by independent mixtures and projection onto the retained product entries. The latter hull has zero in its interior by centered orthonormality and full support. Small enlargements therefore stay within the allowed common margin. A factor with no centered letter contributes the unit. The main copy realizes the exact tensor multiplier after its weight and the terminal factor are canceled. For each paired correction, the two isometries in a factor have cross Gram \(C_{\ell,j}\). Matching equal product row numbers yields the tensor \(C_\ell\). Both orientations together give exactly \(\kappa F^2 w_\ell(C_\ell+C_\ell^*)/2\). In particular no factor of two or adjoint is missing. The residual weight is nonnegative by \(F^{-2}=S^r\le S_0^r\). These terminal tuples have the required admissible alphabet after a rotation within each matched pair of slots.

The prescribed local lists have \(O(R)\) entries per factor because each factor has at most linear spectral count, the shell thresholds are finite in number, and the band is fixed. The simultaneous choice of coordinates for the paired maps is essential to preserve their cross Gram. Layers used later can differ because those maps interact only at equal terminal positions. Gram–Schmidt on successive image spans gives the finite column bounds even if some prescribed lists have dependencies. For the adjacent elimination, a reversal between columns \(i<i'\) entails a lower row difference at least \((B_0+2)(i'-i)\). Thus the reversed operations have disjoint row pairs. Finite truncation at any layer justifies the infinite schedule, since the lowest possible time in column \(i\) is at least \(2i+1\). The resulting signed coordinate isolation is permanent.

On high tensors \(\lambda_I\ge c(R+\sum_j i_j)\). The path length \(C_0(\lceil R\rceil+\sum_j i_j)\) is bounded above and below on this index scale, so even a sublinear factor count causes no final-edge loss. Choose the profile exponent sufficiently small after the support constants, then choose its positive-depth amplitude and finally \(R\). The last-edge correction of [NM §5](../equivalence_20261227b/next_metric.md) gives the identical terminal coefficient and exponentially small error used in (UP1). The unmeasured complement is \((OH)^\perp\) in the **whole** row target of each copy. It includes the directions of omitted low tensors. At each depth tuple the excluded columns have already been isolated, so keeping the complement and the active columns gives a unitary map onto the surviving rows. Terminal and penultimate exceptions occur only at isolated input coordinates. Every common interlayer block is a restriction of a tensor of successive orthogonal changes, or an identity at unchanged maximum depth. The initially commuting positive semidefinite path motions undergo the same conjugation. Neither locality nor commutation requires the letters' multiplication matrices themselves to commute after compression.

## 2. The fold and individual transported eigenvectors

For the step \(h\to h+1\) of UF, sorting is sup-distance nonexpanding and multiplies a fiber count by at most \(h!\). In (UP6) the derivative in the largest coordinate is bounded because \(ds/dx_h=s^{-h}/(h+1)\) and \(y_i\le s\). For the last output use \(\sum_i x_i s^{i-1-h}\) and \(x_i\le s^{h+1}\). The formulas extend continuously across all linear-wave corners. Integer flooring preserves bounded displacement. For the multiplicity estimate the final coordinate gives \(s^h+O_h(s^{h-1})\), hence confines \(s\) to a bounded-length interval. On each branch and for large \(s\) the derivative of \(s^h T(s)\) has magnitude at least \(s^h/2\). One output bin therefore restricts \(s^{h+1}=x_h\) to boundedly many integers. With \(x_h\) fixed the downward induction in the last mixed coordinate localizes each \(y_i\) to boundedly many branches. The wave in coordinate \(x_i\) then has slope of exact magnitude one. The bounded region near zero is finite. Composition telescopes the exponents and preserves the finite multiplicity constants.

Since the same raw addresses are kept together, all matched rows are in a single cell after grouping. For the cross inputs, the leading term has row index at most \(CR+v\) in each factor. The error has an exponent linear in \(R+\sum w_j+v\), so it remains summable after dividing by the square root of the cell mass. The multiplicity loss is polynomial in \(R\). This yields the uniform estimate for every prescribed input, including those indexed by the growing auxiliary low rectangle. The adjustment in the root law is still a first-shell submatrix of the same bounded product multiplier. The low laws, covariance correction, strict positivity and entire cutoffs therefore follow from [FE §§7–8](../equivalence_20261227b/five_max.md).

For an individual high tensor, the row bound in (UP7) costs at most \(C\exp(C'((\lambda_I/M_R)^\beta+v/M_R))\) in probability normalization. Here \(C'\) is independent of \(R\) and of the tensor index. The exact slice norm is bounded by \(C e^{-\alpha v}\), with \(O_r((1+v)^{r-1})\) depth tuples at maximum \(v\). Their sum is bounded after choosing \(R\) large. The finitely many low and primary components and the polynomial conditional label bounds only change the prefactor of the chosen model. Taking \(C'M_R^{-\beta}\le\varepsilon\) gives (UP1). One chooses a model for the requested \(\varepsilon\). The argument does not supply a single model for all \(\varepsilon>0\).

## 3. The seventeenth mode and lower bounds at every large energy

At the round metric the unordered products of degree-two harmonics span restrictions of homogeneous quartics by the monomial identities in U4+. Both dimensions are fifteen. The restrictions are injective by homogeneity, giving arbitrary first splitting forms by the mass variation. A simple first even branch near \(x^2-y^2\) is Morse because that quadratic has three distinct principal values. The small perturbation choosing a simple odd cluster preserves this open property. The UW construction can begin in that smaller neighborhood. The product scale \(\sigma>1\) selects the first-factor even line first, and the strict gaps place it after all sixteen original letters and before every remaining line. It can simultaneously obey the full-measure scale conditions of U4.

The scalar inequality (U410) applies on a closed manifold. Write \(H\ge1\) for the polynomial \(C^2\) bound on a unit, mean-zero real spectral input. Outside critical balls of radius \(\epsilon\) the Morse gradient has norm at least \(c\epsilon\), so ascent reaches the balls in time \(O(\epsilon^{-2})\). The continuous image of the input is an interval of diameter at least one, covered by the finitely many intervals of radius \(H\epsilon+C\epsilon^{-2}\|\langle dg,dv\rangle\|_\infty\) around the critical values of the input. With \(\epsilon=c'/H\) and small \(c'\), the supremum of this contraction is at least \(c''H^{-2}\). Its Lipschitz bound \(O(H)\) gives a ball of radius \(c'''H^{-3}\) supporting half that value. In dimension \(d\) the norm lower bound is thus \(\gtrsim H^{-2-3d/2}\). In the application \(d=2\), and the background/final metric contraction changes by the uniformly bounded positive conformal ratio. A complex input is handled using its larger real or imaginary part.

In [UW §4](upper_windows.md) take \(M=B^\delta\) and decrease \(\delta>0\) so each needed polynomial loss, including the new scalar one, is bounded by \(B^{1/128}\). The cosine squared-norm error \(O(B^{-1}(1+M)^C)\) is negligible relative to \(B^{-2/128}\). The packet errors after division by \(a_B\) are \(O(B^{-1/2+1/16}(1+M)^C)\) or smaller, hence negligible relative to \(B^{-1/128}\). The packet upper bound and division by energies of order \(B^2\) give precisely (U411) with ratio \(O(B^{1/64})\). This is a one-letter estimate. The full stack of five letters is unnecessary here.

For (UPR4) the input excludes the first-factor constant strip. Each other factor is cut jointly at energy \(X\), so the input slices satisfy (U411) at the first stage \(B\ge X^{C_0}\) for \(C_0\delta>1\), including any fixed first-factor scaling after increasing the onset. The shift of output intervals is at most \(X\), negligible against the window gaps. Also \(\log B\le K C_0\log X\). The choices \(3C_0/64>Hr\) and then sufficiently large \(a\) work uniformly for every \(1\le D\le X^H\). On the right singular subspace of the small exterior singular values the truncation error is an operator-norm error. The exponential-polynomial argument of [U4 §3](upper_four.md) gives the count with one copy, since \(D^r/B^{1/16}=o(B^{-1/64})\). Only the compressed smooth multiplication on the even tensor sector is used.

The exclusion of \(n\le r\) uses arbitrarily many independent translates of the centered square tensor. All odd subproducts occur because the cutoff is complete and contains the full odd product. For any fixed number of translates their bounded-representative cost is finite, and truncation of their smooth tails to energy \(D^2\) costs \(O(e^{-cD^2})\) with a constant depending on that number. Thus one can take that number arbitrarily large before taking \(D\) large. This excludes \(O(D^r)\) graph growth at any fixed center.

For \(n>r\) set \(D=\lfloor c_\theta X^{p/(n-r)}\rfloor\). Packing and the translate count bound the number of small singular values by \(O(D^{n-r})\), at most \(\theta N_X/2\) for a sufficiently small fixed \(c_\theta\). Any family of orthonormal eigenvectors with individual exterior norms below the tightened threshold has operator norm on its span at most \(\sqrt{N_X}\) times this threshold. The extra logarithmic-square exponent absorbs that factor. The omitted constant strip is \(o(N_X)\) even at \(p=1\). This proves (UPR5). With \(1/q=(1-x)/2\), Hölder costs \(\pi(B_D^c)^{x/2}\) on the exterior, including at \(x=1\). Hence (UPR6) has constants independent of \(x\). The good eigenvectors can be chosen independently of the requested family. One first fixes a comparison and a positive proportion, and then applies the large-\(X\) estimate separately to each fixed member of the family. Only afterward is an infimum taken. This order supplies the strict positive common bound at equality without uniformity of the individual operator norms.

For sufficiency the full isometry of UPT restricts to the forced pair isometry by the propagated Gram identity. Interpolation of each eigenvector between norm one in \(L^2\) and (UP1) multiplies the exponential coefficient by \(x\). Boundedness follows by square summation against the smooth spectral counting function. The same isometry works for all requested triples after one choice of \(\varepsilon\) below the endpoint margin, even for an uncountable family.

## 4. Extension to general monotone damping

For a family \(\mathcal F\) of pairs \((x,\omega)\), take \(0<x\le1\) and any nondecreasing function \(\omega:[0,\infty)\to[0,\infty]\). Write \(e^{-\infty}=0\), \(q(x)=2/(1-x)\) with \(q(1)=\infty\), and define
\[
  \mathfrak c_\gamma(\mathcal F)=
       \inf_{(x,\omega)\in\mathcal F}\;
           \liminf_{X\to\infty}\frac{\omega(X)}{x X^\gamma}.
                                                               \tag{RT1}
\]
The infimum of the empty family is \(+\infty\). Request boundedness of \(U e^{-\omega(L)}:L^2_{\rm pair}\to L^{q(x)}\) separately for each member, on one common realization of the original mixed words. All large-\(X\) limits concern the smooth spectral variable.

**Proposition RT.** On the examples in UP with \(p\) surface factors and at every \(n\ge r+p\), there is a common comparison with these properties if and only if
\[
                         \mathfrak c_{p/(n-r)}(\mathcal F)>0.     \tag{RT2}
\]
Necessity holds for \(n>r\), and sufficiency for \(n\ge r+p\) holds on every product in UPT. In particular this is an exact worst-case criterion in that range. The order of infimum and lower limit in (RT1) is part of the assertion.

Indeed, on a good eigenvector of energy at most \(X\), a bound \(C_{x,\omega}\) for the requested operator gives
\[
       \log\|U\phi\|_{q(x)}\le \omega(X)+\log(1+C_{x,\omega}).
\]
This applies whenever \(\omega(X)<\infty\), and a function reaching infinity is automatically admissible at large \(X\) in (RT1). Use (UPR6) at **every** sufficiently large \(X\), divide by \(xX^{p/(n-r)}\) and take a lower limit for this fixed member. The resulting positive lower bound is independent of the member. Conversely choose \(\varepsilon>0\) with \(4\varepsilon<\mathfrak c_{p/(n-r)}\). For each fixed \((x,\omega)\), eventually \(\omega(\lambda)\ge 2\varepsilon x\lambda^{p/(n-r)}\). The onset may vary with the member. Interpolation of (UP1) and square summation now give boundedness. The finite low portion has finite norm since the UPT comparison sends each eigenvector to a bounded function. This proves RT. \(\square\)

For \(\omega(\lambda)=s\lambda^\alpha\), the individual lower limit in (RT1) is zero, \(s/x\), or \(+\infty\) according as \(\alpha<\gamma,\ \alpha=\gamma,\ \alpha>\gamma\). This gives exactly (UPR2), including the strict endpoint infimum. In the monotone formulation, for example, \(\lambda^\gamma/\log(2+\lambda)\) fails at \(\gamma\), while \(\lambda^\gamma\log(2+\lambda)\) succeeds even with arbitrarily small positive scalar prefactors, each fixed before taking its lower limit.

At \(d=4,r=2\) on either larger band let \(k\) be the least integer \(n\ge3\) with \(\mathfrak c_{2/(n-2)}(\mathcal F)>0\), or infinity if absent. Then the minimum is \(k\) when \(4\le k\le\infty\). If \(k=3\) the presently established alternatives are three and four. To see the last upper bound, positive \(\mathfrak c_\gamma\) implies \(\mathfrak c_{\gamma'}=+\infty\) for every \(0<\gamma'<\gamma\). The gap at \(k=3\) is exactly where the tensor upper bound would need to operate below \(r+p\).

## 5. The smaller band and a one-dimension bound beyond ordinary heat

On \(V_5\) the strip \(f\otimes\mathbf1_{[0,X]}(L_2)\mathcal E\) has dimension \(\asymp X\). The upper energy on this strip is \(X+\lambda_f\). In UP §3 take \(D=\lfloor c X^{1/(n-r)}\rfloor\) at any \(n>r\), and the first-factor target scale \(Y=X^{C_0}\) with \(C_0\) sufficiently large. The surface Weyl bound gives \(\gtrsim\sqrt Y\) lines separated by more than \(2X\), each with coefficient at least \(e^{-C\log^2 X}\), and \(\sqrt Y\gg D^r\). The scalar version of the argument in §3 gives a positive fraction of the strip with
\[
          \log\|U\phi\|_{q(x)}
                     \ge c' x X^{1/(n-r)}-C'\log^2 X .
\]
For monotone damping use the strip cutoff \(X-\lambda_f\) to place the total energy through \(X\). This proves the necessary test \(\mathfrak c_{1/(n-r)}>0\).

A separate counting bound uses the full pair space. There are \(\asymp X^2\) orthonormal active eigenvectors through \(X\). For any isometric images of such a family in the atomic space, Bessel's inequality on the sites gives
\[
           \sum_{\lambda_\phi\le X}\|\mathbf1_{B_D(o)}U\phi\|_2^2
                                              \le |B_D(o)|.
\]
Take \(D=\lfloor c X^{2/n}\rfloor\) with \(c>0\) small. Packing bounds the right side by less than one quarter of the family size, so at least half the family has exterior norm at least \(1/\sqrt 2\). The exponential stationary tail and Hölder give the further necessary test \(\mathfrak c_{2/n}>0\). No multiplier compression was needed for this counting bound.

For sufficiency use UT on the two factor rows and \(r-1\) depths, as in UP §3. At \(r=1\) the layer-zero first-heat basis alone works, with no auxiliary paths and terminal coefficient one. At any \(n\ge r+1\) fold the two **divided** row coordinates into \(n-r+1\) coordinates by UF, leaving the depths as they were. A terminal multiplier changes only coordinates already in the same prefix tile, so both addresses after division are identical before the fold. The first-heat bandwidth and the successive frame displacements incur only a fixed displacement after folding. The proof of (UP7) and its individual eigenfunction estimate therefore gives the exponent \(2/(n-r+1)\) on the pair space. Interpolation as in §4 proves sufficiency.

In summary, at every \(n>r\) on \(V_5\),
\[
   \mathfrak c_{\,2/(n-r+1)}>0
      \quad\Longrightarrow\quad\text{existence}
      \quad\Longrightarrow\quad
   \mathfrak c_{\,\max\{2/n,\,1/(n-r)\}}>0 .                    \tag{RT3}
\]
At \(r=2\), let \(k\ge3\) be the least integer passing the right-hand test. No finite placement exists if no \(k\) passes. For finite \(k\) the minimum is either \(k\) or \(k+1\), because the sufficient exponent at \(k+1\) is \(2/k\). At \(k=3\) both tests at three coincide, so this case is sharp as well. For ordinary heat the \(k=4\) case has sufficient exponent \(2/3<1\), which proves the first row of the opening table in the zero-infimum case. For general fractional powers the tests can differ, for example at \(n=4,r=2\) with a single power between \(1/2\) and \(2/3\). No equality of the two exponents is asserted in that range.
