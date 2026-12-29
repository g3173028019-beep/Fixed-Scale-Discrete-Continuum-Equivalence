# Independent audit of fixed exponential factors at irregular points

28 December 2026. I checked [IU](line_irregular_units.md) against the finite algebraic rank input of [L](lead_line.md) and the continued heat-vector argument in [O](line_analytic_ode.md), including the sector estimates needed for new operations on germs.

**Verdict.** The stated obstruction holds under the two listed local possibilities. I found no blocking error. The proof distinguishes absolute convergence for infinitely many energies from the Gevrey estimates for the finite list in a chosen minor. No uniform Gevrey constant in the energy is needed. It does not treat a higher pole of \(p\) with a simultaneous pole of \(r/p\).

## 1. Local hypotheses and uniqueness in a wide sector

With \(p=-t''/t'-\lambda t r/t'\), the identity
\[
         r=-(t'/t)(p+t''/t')/\lambda
\]
has the stated sign. The meromorphic logarithmic derivative \(t''/t'\) has at worst a simple pole. At an ordinary nonzero value of \(t\), even when \(t'\) vanishes, \(t'/t\) is holomorphic. A higher pole of \(p\) there therefore gives a holomorphic quotient \(r/p\). For the rational example, a finite pole of the squared gradient gives no singularity of the original equation in the \(t\) chart. At a nonzero finite zero of order \(e\), both \(p\) and \(r\) have order \(e\) as poles. At infinity in \(z=1/t\), growth by degree at least three gives \(r=O(|z|^{-1})\) and \(p=2/z+O(1)\). These include repeated zeros as asserted.

For the uniqueness assertion choose a closed sub-sector of opening \(\alpha\in(\pi,2\pi)\) containing a nonempty interval of the decay directions in its interior. On the logarithmic cover this can be treated as an ordinary geometric sector after a fixed rotation. Dividing by a fixed power of the variable and a constant makes its modulus at most one beyond a fixed inner circle. The sine-series formula for \(v_R\) has zero inner and side data, and its outer values equal the chosen bump. At each fixed interior point the first term is positive with order \(R^{-\pi/\alpha}\). The remaining terms are \(O(R^{-2\pi/\alpha})\) there by geometric summation. The subharmonic comparison applies to the logarithm even at its zeros. Thus its upper bound tends to minus infinity since \(1-\pi/\alpha>0\). This proves the claimed uniqueness with no assertion at the borderline opening \(\pi\).

## 2. The two sectorial solutions

The coordinate \(x=-c z^{-k}/k\) has derivative \(p_0=c z^{-k-1}\). Writing \(v=u_z\) gives \(u_x=v/p_0\), \(v_x=-b v-b h_\nu u\). Along \(x+tw\), the integrating factor of the second equation is \(\exp(\int w b)\). Its decay to zero for \(\Re w<0\) gives the **positive** sign in the first integral of (I7). The minus sign in the second follows from the prescribed limit \(u\to1\). For a fixed angular margin from the opposite ray, \(|x+tw|\ge c_\delta(|x|+t)\) and the argument stays between the initial and final arguments on the chosen lift. In particular all integrations stay in the local coordinate domain after increasing the lower radial threshold.

After substituting the first integral into the second, the inner estimate for \(s\ge t\) is
\[
    \int_t^s (|x|+l)^{-1-1/k}e^{-c_w(s-l)}\,dl
       \le (|x|+s)^{-1-1/k}
                \int_0^\infty (1+v)^{1+1/k}e^{-c_w v}\,dv.
\]
The remaining kernel has finite tail integral \(O((1+\nu)(|x|+t)^{-1/k})\). Ordered iteration yields the factorial denominators, proving existence and uniqueness in the bounded class for each fixed \(\nu\). Local uniform convergence of holomorphic integrals and their successive approximations gives holomorphy. Translating the ray origin along the ray agrees with translating the parameter in the unique solution, so differentiation along it gives the differential equation. The \(v\)-bound contains at most the extra \(1+\nu\) in (I6). The solutions obtained from different left-half-plane directions agree on the common negative-real ray by uniqueness there and therefore on the overlap. A finite collection of such choices covers any fixed strictly smaller sector of (I5).

For the fast solution put \(M=p^{-1}\exp(-\int p)\). Then
\[
   M'/M=-p-p'/p,\qquad (M''+pM')/M=2(p'/p)^2-p''/p .
\]
This verifies (I8). The latter correction has at most a double pole, while \(p_*=-p-2p'/p\) still has order \(k+1\) and opposite leading coefficient. Thus \(h_{*,\nu}\) is holomorphic with the required linear energy bound even at \(k=1\). On an overlap the Wronskian divided by \(\exp(-\int p)\) is
\[
  -\big(1+p'/p^2\big)S_\nu D_\nu
                    +(S_\nu D_\nu'-S_\nu' D_\nu)/p .
\]
For fixed energy this tends to \(-1\). Abel's identity makes it constant, so it is exactly \(-1\). In particular the inverse fundamental matrix at a fixed ordinary point divides by an energy-independent nonzero number. The stated overlap has opening \(2\pi-2\epsilon_0>\pi\) in \(x\), with directions where \(\Re x\) is a positive fraction of \(|x|\). On each fixed lift \(\int p=x+o(|x|)\) on smaller closed sectors, since lower Laurent powers and a possible logarithm are smaller. The fixed factor \(M\) is exponentially decreasing on that subinterval.

## 3. Asymptotic determinants

In \(u'+h_\nu u+z^{k+1}a_1u''=0\), the term at \(z^{n-1}\) has \(n u_n\) from the first derivative and second-derivative indices at most \(n-k\). For \(j\le n-k\), \(n!/j!\ge(j+1)^k\), so the displayed estimate on the factorial ratio follows from \(j(j-1)\le n(j+1)\). A geometric majorant for the two analytic coefficients then gives \(C B^n(n!)^{1/k}\) by induction, with \(B\) allowed to depend on the fixed energy. If \(U_n\) retains terms through degree \(n-1\), the residual vanishes through degree \(n-2\). On a fixed smaller disk the polynomial and its two derivatives have the same bound with a larger exponential base. Removing the factor \(z^{n-1}\) by the maximum principle adds only another fixed exponential factor.

The difference of the exact solution and the truncation has limiting value zero and bounded derivative along the normalizing ray for each fixed \(n,\nu\). Its forcing in the \(v\)-equation is \(-b\) times the residual, so the first integral in (I7) adds a term with the same power \((|x|+t)^{-(n-1)/k}\) up to constants. The next integration introduces the factor \((|x|+t)^{-1/k}\) by integrating a power of exponent \(-1-n/k\). Subsequent Volterra terms preserve this bound since that power is decreasing. This proves (I10), including the analogous estimate for the normalized fast solution.

For a finite determinant, product remainders are controlled by splitting the truncation indices and using \(j!(n-j)!\le n!\). If every formal coefficient cancels, \(n=\lfloor c_0 |z|^{-k}\rfloor\) with small fixed \(c_0\) yields exponential decay in \(|x|\), using \(n!\le n^n\). The wide-sector uniqueness test then forces the determinant to vanish identically. Consequently each fixed nonzero minor has a first nonzero term. Its modulus has a uniform lower bound by a fixed positive multiple of the corresponding power of \(|z|\) on smaller closed sectors. This argument does not apply a termwise Gevrey estimate to an infinite spectral sum.

## 4. Spectral summation and preservation of polynomial identities

A fixed path on the punctured curve costs \(C\exp(C\sqrt{1+\nu})\) up to a polynomial factor by the scaled ordinary differential system of O. For an irregular projection choose a point of the overlap with \(|x|\) sufficiently large to make the coefficient of \(\nu\) in (I6) arbitrarily small for both systems. The factor \(M\), its derivative and the inverse Wronskian at this point can be large, but are fixed independently of the energy. Continuing back to an ordinary point costs only another fixed path estimate. The projection does not depend on the chosen radius because it takes the two coefficients of a fixed fundamental pair. Thus for each fixed finite operation list the cost on a normalized eigenfunction is at most \(C_\epsilon e^{\epsilon\nu}\) for every prescribed \(\epsilon>0\). One chooses the radii and constants for that list before summing in \(\nu\). The bound need not hold uniformly over all lists.

For coefficients \(h_j\) of a preimage and energies \(\nu_j\), the majorant is
\[
 \sum_j |h_j|e^{-\tau\nu_j} C_\epsilon e^{\epsilon\nu_j}
 \le C_\epsilon\|h\|_2
                 \left(\sum_j e^{-2(\tau-\epsilon)\nu_j}\right)^{1/2}.
\]
This is finite for \(0<\epsilon<\tau\), counting multiplicities. It bounds ordinary continued values on compact sets and the two normalized sums on a sufficiently small closed sub-sector. The common factor \(M\) is removed only in estimating the normalized fast sum. At a terminal decomposition a polynomial relation becomes \(\sum P_i(t)S_i=-M\sum P_i(t)D_i\). Each coefficient is at most polynomially growing in \(|x|\) by meromorphicity of \(t\). The slow sum has polynomial growth and decays exponentially on the prescribed directions. A closed sub-sector can be chosen still wider than \(\pi\) and containing a nonempty interval of these directions. Section 1 forces the slow and hence also the fast relation to vanish identically. The projections therefore preserve the field relations by induction. Applying this argument to a zero germ also verifies independence of the projected representation from any prior expression of that germ.

The finite evaluation rank first holds on \(W=KE\) by clearing denominators in the field relations. Varying the endpoint within an ordinary chart removes simultaneous zeros of the polynomial coefficients in the determinant identity. The preceding norm estimate allows approximation of any \(L^2\) heat preimage by the dense row span \(E\). Passing the finite minors to the limit proves the rank bound on eigenfunctions. No algebraic rank bound for the closure itself is assumed.

## 5. Global meromorphic coefficients

A fixed maximal nonzero minor transports to every ordinary chart as a non-identically-zero analytic germ. Its Cramer coefficients work for each additional row, by maximality. Thus the coefficients are independent of the chosen transport path off isolated determinant zeros and define single-valued meromorphic functions on the punctured curve. At regular simple poles every projected entry remains a solution at its energy. The two-branch gauge of O applies with a common monodromy polynomial and a uniform radial polynomial order.

At an irregular puncture expand the chosen determinant by multilinearity in its rows, each of which is the sum of the two allowed projections. At least one projected determinant is non-identically zero. This selection is made entirely on the fixed basis columns before considering an additional eigenfunction. Dividing each selected fast row by the same nowhere-vanishing \(M\) leaves the coefficient equations unchanged, for the added column as well. The numerator minors are bounded on each smaller closed sector, with constants permitted to depend on the additional eigenfunction. The fixed denominator has the lower bound of Section 3. Hence the pole-order bound for the coefficients is independent of the additional eigenfunction. One turn in \(z\) corresponds to \(k\) turns, with orientation reversed, in \(x\). Finitely many lifted overlaps cover it, and the largest of their finitely many orders works on the full punctured disk. This justifies meromorphic extension there, including the absence of poles accumulating from the punctured region.

Compactness away from these punctures supplies a finite set of the remaining possible poles by fixed local minors. The uniformly pole-bounded meromorphic functions form a finite-dimensional space by principal parts and one ordinary value. Applying the coefficient identity to an ordinary, unprojected row gives the represented eigenfunctions on the initial strip in a fixed finite-dimensional span. Restriction is injective on finite eigenfunction sums by isolating each of their finitely many eigenvalues with polynomials in the local Laplacian and applying unique continuation. This contradicts the infinite-dimensional reached space. The conclusion of IU follows.

This is an analytic audit of IU. It uses the geometric rank lemma of L and the regular-point and simple-pole arguments of O. Cases at zeros or poles of \(t\) where the separated hypotheses fail require a separate argument.
