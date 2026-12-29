# Independent review of the first derivative and square visibility

[LC](last_coeff.md) passes, including the polynomial truncation, stability under a full random block, the simultaneous almost-sure assertion and the product consequence with [LSQ](last_spacing.md). The calculation through (LC13) removes the dangerous high-mode reduced inverse exactly. The gap enters the later truncation and stability estimates. The given \(B^{-4}\) unit-direction lower bound has slack. In fact the same proof gives \(c B^{-11/4}\) on the lines in (LC2), as explained in §3 below.

## 1. Uniform estimates and the location of energy

The weighted normalization is \(\int\phi^2\rho\,d\sigma=1\), and the density need not integrate to one. All round and weighted \(L^2\) comparisons have uniform constants. For a cutoff of radius \(B^{-1/2}\) in stereographic coordinates, the three errors of the frozen-coefficient equation have respective sizes \(O(B^{3/2})\), \(O(B^{3/2})\), \(O(B)\) by smoothness of the potential, the global gradient energy and the second cutoff derivative. With \(s=|\xi|^2\) the Fourier integral in (LC5) is bounded by
\[
       \pi\int_{\mathbb R}\frac{ds}{1+(s-\mu V(x_0))^2/B^3}
                             =\pi^2 B^{3/2}.
\]
Its square root is \(O(B^{3/4})\). In the Cauchy–Schwarz partner the residual has been divided by \(B^{3/2}\), so that norm is \(O(1)\). Rescaling by \(B\) for the interior derivative estimate gains exactly one factor of \(B\). This verifies the two powers in (LC5).

Under the stated closeness of the low triple to round coordinates, strict Hessian sign in the caps and the gradient bound on their complement imply exactly one critical point in each cap. The points are antipodal by oddness. Uniform nondegeneracy gives \(|df|^2\gtrsim1-(p\cdot\omega)^2\) near them, and the exterior estimate is uniform by compactness and the small fixed ball.

The test with \(X=-z\nabla_0 z\) is valid in the actual metric \(g=\rho g_0\). On the round sphere its symmetric covariant derivative equals \(z^2g_0-dz\otimes dz\), positive definite in sufficiently small caps, with the estimate persisting under the \(C^1\) perturbation. For the sign of the integral, integration by parts gives
\[
 \int\langle\nabla_{\nabla\phi}X,\nabla\phi\rangle
      =\tfrac12\int(\operatorname{div}X)(|d\phi|^2-\mu\phi^2).
\]
Since \(L\phi^2=2\mu\phi^2-2|d\phi|^2\), this is \(-\tfrac14\int L(\operatorname{div}X)\phi^2\), uniformly bounded. If \(e\) denotes gradient energy off the caps, the same integral is at least \(c(\mu-e)-Ce\). Thus \(e\gtrsim\mu\) at high energy. The sign in the test by \(V_0\phi\) is positive in front of \(\tfrac12\int (LV_0)\phi^2\). The bounded error leaves \(\int V_0\phi^2\gtrsim1\). With \(d\mu_g=\rho\,d\sigma\) one obtains
\[
    I=\int V_0^3\phi^4\,d\mu_g
         \ge\frac{(\int V_0^{3/2}\phi^2\,d\mu_g)^2}{\int d\mu_g}
         \ge\frac{(\int V_0\phi^2\,d\mu_g)^3}{\int d\mu_g}.
\]
Here the last inequality uses the probability measure \(\phi^2d\mu_g\). This proves (LC7) without a spectral spacing assumption.

## 2. Cancellation and nonvanishing of the derivative

For \(h=\rho H\) the differentiated equation in the unperturbed metric is
\[
      (L-\mu)\dot\phi=\mu H\phi+\dot\mu\,\phi,\qquad
                  \langle\phi,\dot\phi\rangle
                            =-\tfrac12\langle H,\phi^2\rangle.
\]
The corresponding first-mode equations have \(\lambda,f\) in place of \(\mu,\phi\). Pairing the projected equations with the two reduced solutions gives exactly (LC8), including both negative normalization terms. Since the pole at \(\lambda\) is uniformly isolated in the odd sector, the low reduced inverse maps the unit \(L^2\) ball into a uniformly bounded \(H^2\) set. Moving this inverse to the test vector in the derivative term of \((L-\lambda)(f\phi)\) yields a pairing of \(\phi\) with a uniformly bounded \(H^1\) function \(h_1\). The estimate \(|\langle\phi,h_1\rangle|\le\mu^{-1/2}\|dh_1\|_2\) follows from the energy form. Multiplication by \(2/\mu\) gives \(O(B^{-3})\), and subtraction of \(cf/\mu\) is negligible since repeated applications of \(L\) to \(f^2\) have uniform fixed-order bounds. This proves (LC9).

The factors \(3,-12,-8\) of (LC10) follow by expanding \((L-\mu)(\chi\phi^4)\) before taking out one factor of \(\phi\). This expression defines \(H\) across the nodal set with no division there. It is even. In (LC11), the weighted identity for the gradient is
\[
  3\|\chi\phi\,d\phi\|_2^2
       =\mu\int\chi^2\phi^4-\tfrac14\int L(\chi^2)\phi^4
                                  \le C\mu I .
\]
It follows by testing with \(\chi^2\phi^3\). The term with \(\chi\phi |d\phi|^2/\mu\) therefore costs \(O(B^{7/4-1}I^{1/2})\) by placing one gradient in supremum. For the cross term, \(|d\chi|^2\le C V_0^3\) gives \(O(B^{7/4-2}I^{1/2})\). The two terms with \(\phi^3\) cost \(O(B^{3/4}I^{1/2})\) and \(O(B^{-1/2})\) respectively. These imply (LC11).

For the central cancellation put \(W=\chi\phi^4\). The exact equality \(H\phi=(L-\mu)W/\mu\) gives
\[
 \begin{split}
   \langle H,f^2\phi\rangle&=\mu^{-1}\langle W,Lf^2\rangle
                                          -\langle W,f^2\rangle,\\
   \mu\langle H,\phi v\rangle&=\langle W,f^2\rangle
                                          -c\langle W,\phi\rangle .
 \end{split}
\]
No high inverse remains in the sum. Replacing \(u\) by \(f\phi/\mu\) in the low inverse term costs \(O(B^{-3+3/4}I^{1/2})\). The resulting leading term is \(\mu^{-1}\langle W,Lf^2-2\lambda f^2\rangle=-2\mu^{-1}\int\chi |df|^2\phi^4\). Its magnitude is at least \(cB^{-2}I\), whereas the normalized error from the low inverse is \(O(B^{-1/4}I^{-1/2})\) relative to this magnitude. The other displayed correction has absolute size \(O(B^{-4+3/2})=O(B^{-5/2})\). All terms with \(c\) now have polynomially bounded factors. This proves the strict negative derivative, including when the starting coefficient vanishes. The chosen sign convention for a line is local, and flipping \(\phi\) also flips the constructed direction. The magnitude conclusion is invariant.

## 3. Round polynomial truncation and the improved power

The logarithmic norm controls the high degree density supremum by the harmonic estimate \(\|P_\ell\rho\|_\infty\le\sqrt{2\ell+1}\|P_\ell\rho\|_2\). Taking one half of the logarithmic weight easily absorbs the power. For the recursion on \(T_n\), write the product as
\[
    \rho\,P_{>\lfloor n/2\rfloor}\phi+
     (P_{>\lfloor n/2\rfloor}\rho)P_{\le\lfloor n/2\rfloor}\phi+
     (P_{\le\lfloor n/2\rfloor}\rho)P_{\le\lfloor n/2\rfloor}\phi.
\]
The last term has degree at most \(n\). On the remaining output \(L_0^{-1}\) has norm \(O(n^{-2})\), giving the stated recursion. When \(n\ge B^8\), throughout the first \(\lfloor(\log_2 n)/2\rfloor\) halvings the current argument is at least \(\sqrt n/2\) for large \(n\), so the multiplier is at most \(C B^2/n\le C n^{-3/4}\le n^{-1/2}\). The density tails encountered there are \(O(e^{-c\log^2 n})\). They are summed with geometrically decreasing factors and the final unexpanded term is \(O(e^{-c'\log^2 n})\). For \(n\ge2B^8\) one may bound each degree-\(\ell\) term by \(T_{\ell-1}\), use the derivative estimate of order \((1+\ell)^{3/2}\), and sum with a smaller fixed exponent. This proves (LC14) uniformly.

In two dimensions multiplication by \(\rho\) cancels every inverse metric in the differentiated terms of the direction. Thus the truncation requires neither approximation of \(\rho^{-1}\) nor derivatives of the high-mode resolvent. Each round projection preserves reality and antipodal parity. The round tangent gradient of a degree-\(n\) polynomial has component degrees at most \(n+1\), and the paired gradient contraction preserves even parity. The displayed \(6n+10\) degree bound is safe. Substituting \(n=B^k\) with fixed \(k>9\) puts the degree well below the allowed \(B^{2k}\).

The error in supremum is \(C B^C e^{-c_5 k^2\log^2 B}\), with fixed \(c_5>0\). On an arbitrary unit supremum variation (LC8) costs at most \(C B^2/\Delta_\phi\), by the two reduced equations and the bounds \(\|\phi\|_2=1\), \(\|f\|_\infty=O(1)\). Hence choosing \(c_5 k^2>A_*+10\) makes the resulting derivative error smaller than every inverse power of \(B\). For simultaneous use with the stability bound below one can take \(c_5\le1\) and make this choice with \(A_*+1\) in place of \(A_*\), as already allowed in §5 of LC. This shows \(h_{\rm pol}\ne0\), justifying normalization.

The coarser estimate \(\|h_{\rm pol}\|_{2,\sigma}\le C B^{3/2}\) gives \(B^{-7/2}\) before relaxing to \(B^{-4}\). Keeping (LC11) instead yields
\[
 \left|D c_\phi\!\left[\frac{h_{\rm pol}}{\|h_{\rm pol}\|_{2,\sigma}}\right]\right|
     \ge \frac{c B^{-2}I}{C B^{3/4} I^{1/2}}
     \ge c' B^{-11/4}.
\]
The same truncation errors are negligible for this estimate, by (LC7). This improvement is optional and does not change the leading logarithmic exponent of the coefficient floor.

## 4. Stability and the probability on sections

Put \(d=B^{2k}\), \(\varepsilon=e^{-8k^2\log^2B}\). The supremum bound for a unit direction on the full polynomial space is \(O(d)\), by the projection kernel. Cauchy–Schwarz in degrees charges \(O(\sqrt d)\) in the logarithmic norm. Thus the log norm of each perturbation is at most
\[
 C B^k\exp(\log^2(2+d)-8k^2\log^2 B)
                  =\exp(-4k^2\log^2 B+O_k(\log B)).
\]
The min–max comparison of energy forms changes eigenvalues in any fixed enlargement of this energy range by at most \(C B^2 d\varepsilon\). This is negligible beside \(e^{-(A_*+1)\log^2 B}\). Neighboring indices at the cut may equally be included by round comparison. Indices at substantially larger energies remain far by multiplicative comparison. The one slightly larger background ball in §4 supplies the same uniform estimates throughout the perturbation block. A margin in the admissible neighborhood makes this assertion uniform over all perturbation directions.

The first and second differentiated equations require only the suprema of additive density directions, since they arise on the right of \(L_0\phi=\mu\rho\phi\). For one unit direction the bounds are \(|\dot\mu|=O(B^2)\), \(\|\dot\phi\|_2=O(B^2/\Delta_\phi)\), \(|\ddot\mu|=O(B^4/\Delta_\phi)\). Inverting on the orthogonal complement a second time and including the parallel term from the second derivative of the normalization gives \(\|\ddot\phi\|_2=O(B^4/\Delta_\phi^2)\). The low derivatives are uniformly bounded in \(H^2\), hence in supremum on the sphere. Polarization after separately normalizing each direction gives (LC15) with the product of their two suprema. Integrating along a segment from the center, the derivative in the fixed unit polynomial direction changes by at most
\[
 C B^{4+4k}
       \exp\big(-(8k^2-2(A_*+1))\log^2B\big)=o(B^{-4}).
\]
The projection remains simple throughout the block. Its real sign can be fixed by positive inner product with the starting line since the integrated first-derivative bound makes the line displacement \(o(1)\). This yields a genuinely single-signed derivative on every section.

The volume calculation at threshold \(\varepsilon B^{-M}\) now costs \(C\varepsilon B^{4-M}\) in length on each parallel line. The normalized slice ratio in real dimension \(O(d^2)\) is \(O(d/\varepsilon)\). Multiplying and summing over the \(O(B^2)\) possible even eigenlines gives
\[
                      C B^{6+2k-M}=O(B^{-6})
                       \qquad(M=2k+12).
\]
In particular a deterministic successful perturbation exists. The resulting lower bound is at least \(e^{-(8k^2+1)\log^2 B}\) for sufficiently large \(B\), since the lost exponent \(M\log B\) and any fixed normalization logarithm fit into \(\log^2 B\). Passing from normalization in \(\rho\,d\sigma\) to probability multiplies the coefficient by \(\sqrt{\int\rho\,d\sigma}\), uniformly bounded above and away from zero.

For the random assertion the selected dyadic block of [NO §3](next_octaves.md) is indeed \(B^k\), with degree \(B^{2k}\) and exactly the radius used here. The enlarged center energy interval and the relaxed center gap cover every index which could pass (LC2) after variation. A failure for a final qualifying index lies among finitely many center-index failures, even though the qualifying set is random. Conditional on the other blocks, the chosen directions are fixed within the section. Sectionwise bounds require no measurable choice of the optimizing directions. The actual failure event is measurable via the eigenvalue functions and the isolated spectral projections, independent of signs. The uniform conditional bound and Borel–Cantelli give the assertion simultaneously over all sufficiently large dyadic scales. No independence of the failure events is needed. A countable intersection over rational energy brackets and integer gap exponents would also cover each fixed real bracket and real \(A_*\) by enlargement.

## 5. Exponents for the product

For the joint conclusion one can take \(a=1,b=4,A_*=41\) on the probability-one event of [LSQ](last_spacing.md). An energy in \([B^2,4B^2]\) has distance at least \(6B^2\) from energies above \(10B^2\). Thus the spacing test includes every possible near neighbor. The even-sector Weyl count on the antipodal quotient is of order \(B^2\) in this octave. Successive dyadic octaves cover the positive high spectrum. The finitely many lower even coefficients are nonzero almost surely by NO. This proves the stated uniform logarithm-squared floor through \(5B^2\) and, with constants adjusted, through any fixed multiple of \(B^2\). It is stronger than the logarithm-to-the-fourth bound needed in [the density argument](last_density.md).

For one input time the smallest heat node is \(\ge e^{-CB^2}\), and the pairwise heat node gaps are \(\ge e^{-CB^2-A_*\log^2 B}\) up to a fixed factor. The extra factor of the smallest node for strictly positive powers and the reciprocal visible coefficients cost \(e^{O(B^2+\log^2 B)}\). Ordinary Lagrange denominators at \(k_B\asymp B^2\) nodes cost \(e^{O(k_B B^2)}=e^{O(B^4)}\). The second-factor truncation past \(B^6\) defeats that cost by the first positive wait. At \(D\asymp B^4\), the first-factor window count at the stated scale \(Q\) exceeds \(D^r\) by a growing factor, the window gaps dominate \(B^6\), and their log amplitude cost is \(O_r(\log^2B)=o(D)\). The translated-rank estimate of [NG §§5–6](next_review_gevery.md) then gives the \(r+1/2\) exponent. Successive dyadic scales have bounded ratio, so monotonicity gives every sufficiently large radius.

With \(a_0\) independent clocks, \(T\asymp B^{2/a_0}\) and \(k_B\asymp B^2\), the normalized determinant comparison costs \(e^{O(TB^2)}\). The gap and factorial losses have logarithm
\[
 O\big(k_B(T+\log^2 B+\log k_B)\big)=O(TB^2)
\]
for each fixed \(a_0\). Thus \(D\asymp B^{2+2/a_0}\) and \(k_B\asymp D^{a_0/(a_0+1)}\). The original output scale still works since \(D=O(B^4)\). For two arbitrary independent times, the rational approximation argument uses integer coefficients up to a small fixed multiple of the good denominator \(q\). A dyadic \(B\asymp q\) below that multiple supplies the required order \(B^2\) sums, with spacing \(\gtrsim q^{-1}\). This yields gain \(2/3\) along an unbounded sequence, without claiming uniform coverage for arbitrary irrational ratios. For a fixed rationally linearly independent list of algebraic numbers, clearing fixed denominators and taking a number field norm gives polynomial separation for all \(T\), more than the stated logarithmic requirement. The comparison constants and starting radii may depend on the list.

The checks above are analytic. The spacing theorem is used for the count of qualifying lines, whereas the derivative and probability bounds themselves are conditional only on the individual high-even gap.
