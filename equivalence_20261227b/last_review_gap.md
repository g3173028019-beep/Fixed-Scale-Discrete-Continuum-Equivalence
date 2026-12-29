# Independent audit of LSQ and LG

**Verdict.** I found no blocking error in [the reciprocal-gap proof LSQ](last_spacing.md) or [the fourth-derivative proof LG](last_gap.md), including its final conditional probability estimate. Both arguments use the law in [NO, Section 3](next_octaves.md) as stated. For the application in [LD](last_density.md) the coefficient bound through \(5B^2\) gives the stated range through \(10B^2\) by using the next dyadic parameter \(2B\). The constant in the exponent may increase.

There are two direct strengthenings. The last observation of LSQ yields an almost sure lower gap \(B^{-C}e^{-2\log^2 B}\) under the same law. The fourth-derivative argument gives simultaneous quantitative visibility of **all six products of two of the first three odd eigenfunctions** at every positive even eigenline. These include products of distinct functions, with the zero energy correctly excluded in that case.

## 1. Reciprocal spectral gaps

Write \(A=L_0^{-1/2}\) on the even orthogonal complement of the round constant and take \(A1=0\). In the notation of LSQ the form of \(K_\rho\) is exactly the squared distance of \(Au\) to constants in the \(\rho\)-weighted norm. This proves positivity and injectivity on the stated complement. If \(K_\rho u=\kappa u\), putting \(v=Au-\overline{\rho Au}/\bar\rho\) gives \(A\rho v=\kappa u\), with \(\rho v\) of round mean zero. Applying \(L_0^{1/2}\) yields \(\rho v=\kappa L_0 v\). Gradient normalization follows since \(L_0^{1/2}v=u\). In differentiating the form with the \(u_i\)'s fixed, both derivatives of the minimizing constants vanish by orthogonality to \(1\), giving precisely \(\int h v_i v_j\,d\sigma\). This checks the sign of the derivative and the subtraction of the mass-dependent constant.

Comparison with round Rayleigh quotients gives the requisite upper index \(O(B^2)\), including the next two indices, and \(\|v_j\|_2^2\gtrsim B^{-2}\) there. For \(q_1=v^2-w^2,\ q_2=2vw\) the sum of their squared norms is \(\|v^2+w^2\|_2^2\gtrsim B^{-4}\). The coefficients and equation give the asserted \(H^4\) bounds \(O(B^4)\) for \(v,w\), so the squared-product \(H^4\) norms are \(O(B^8)\). The degree \(B^4\) tail gain is \(O(B^{-16})\) in norm. Thus at least one of the \(O(B^8)\) basis directions has the required polynomial lower bound on one of the two derivatives in (LSQ2). The factor two in \(q_2\) is harmless.

For a line of admissible densities the operator derivatives of \(K_\rho\) to order two are polynomially bounded uniformly on that line. A single quadratic correction of size \(O(l\sup\|K''\|)\) makes every rank-\(l\) trace convex, hence also their supremum \(F_l\). Uniform Lipschitz bounds imply uniform bounds for the one-sided derivatives and their total variation after subtracting this correction. The second derivative measure of the corrected function is nonnegative, so its mass controls the integral of its classical density over the simple locus. The trace term in (LSQ3) plus the chosen correction is nonnegative pointwise there. The tail in (LSQ3) converges at every such point by the gap at the prefix cut and Bessel's inequality. The remaining summands all have the same positive sign. This verifies the off-diagonal bound even if some additional gap is arbitrarily small.

For the diagonal estimate the identity \(d=2F_j-F_{j-1}-F_{j+1}\) gives a bounded-variation representative of \(d'\). The continuous Lipschitz function \(\min(d,\delta)\) is a valid test against its distributional derivative. Its a.e. derivative is \(d'\mathbf1_{\{0<d<\delta\}}\) since \(d\ge0\) and a Lipschitz function has zero derivative almost everywhere on each of its level sets. The displayed integration-by-parts estimate follows, including the two endpoint terms. It controls the length where \(|d'|\ge B^{-C_3}\) and \(0<d<\delta\) without counting critical points.

The simple locus has full measure by NO. In the conditioning argument it suffices to say this for almost every conditioned background and almost every line, by Fubini. The countably many dyadic choices and finitely many basis directions at each scale permit simultaneous use of these statements. The estimate for the volume ratio is the unit-ball central slice quotient multiplied by the inverse radius, namely \(O(B^4e^{32\log^2 B})\) at the scale \(B^2\). All other losses are polynomial. With \(\delta=e^{-40\log^2 B}\) the probabilities are summable. Passing to energies divides by \(\kappa_i\kappa_j\), which is bounded above. The gap from the simple constant is uniformly positive. This verifies the slack in the exponent \(41\).

### A smaller block and its numerical exponent

The last paragraph of LSQ permits a smaller random block under exactly the same law. Indeed \(w_0=v^2+w^2\) satisfies
\[
   L_0 w_0=2\rho(\lambda_v v^2+\lambda_w w^2)
                           -2(|\nabla v|^2+|\nabla w|^2).
\]
Pairing with \(w_0\) gives
\[
   \|\nabla q_1\|_2^2+\|\nabla q_2\|_2^2
        =4\int w_0(|\nabla v|^2+|\nabla w|^2)\,d\sigma
        \le C B^2\|w_0\|_2^2.
\]
Thus the degree cut \(C'B\) retains at least half the total squared norm when \(C'\) is large. Choose the smallest dyadic \(Q\) with \(Q^2\ge C'B\). The ball of NO at \(Q\) contains all required directions. Its inverse radius is
\[
              e^{8\log^2 Q}\le B^{C_0} e^{2\log^2 B}
\]
because \(Q\le2\sqrt{C'B}\). The same line proof now gives a bound of \(B^{C_1} e^{2\log^2 B}\delta\) on the bad probability. Choosing \(\delta=B^{-C_1-3}e^{-2\log^2 B}\) and absorbing fixed constants when returning to energies yields the claimed improved lower bound. No optimality of the leading coefficient two is asserted.

## 2. The four derivatives in LG

The equations in (LG2) are solvable because the two right sides have zero pairings with their respective normalized lines. Odd and even resolvents are separate, so a collision across parities causes no singular denominator. Differentiation of \(\int\rho f^2\phi\,d\sigma\) gives the explicit density term and two reduced terms with positive coefficients \(2\lambda,\mu\). Weighted normalization imposes \(\langle f,\dot f\rangle_\rho=-\int h f^2\,d\sigma/2\) and the same rule for \(\phi\). Their contribution is exactly \(-c\int h(f^2+\phi^2/2)\,d\sigma\). This verifies (LG6) for the unnormalized weight, the coordinate appropriate to the random law.

For (LG4) the reduced inverse bound \(H^{-1}\to H^1\) follows from the quotient \((1+\nu)/|\nu-e|\) and uniform equivalence of the weighted energy norm. The higher \(H^4\) bound follows by applying the fixed round elliptic estimates twice, using the bounded \(C^2\) norm of \(\rho\). The direction norms of order four grow polynomially in the degree. The differentiated normalization and the two orthogonality conditions determine all missing parallel components. In particular the argument never divides by the unknown coefficient \(c\).

For (LG5) there is just one occurrence of the high harmonic. If it occurs explicitly, the equations in \(L_0-e\rho\) coordinates put no spatial derivatives on it. For a unit harmonic of degree \(M\),
\[
       |\langle hb,\psi\rangle|
            \le C M^{-1}\|b\psi\|_{H^1}
            \le C M^{-1}\|b\|_{C^1}\|\psi\|_{H^1}.
\]
Otherwise its occurrence is in one already differentiated scalar or \(H^1\) factor, multiplied by low factors with the \(H^4\) bounds. In particular terms from differentiating a normalization or an orthogonality constraint have the same gain. On a surface \(H^4\) embeds into \(C^1\) and is an algebra. No positive power of \(M\) enters the bound with \(D\) fixed.

In (LG7), testing the projected part by all unit even polynomials directly bounds its \(L^2\) norm. Testing separate basis coefficients and adding a dimension loss would be unnecessary. The complementary projection gains \(M^{-1}\) by the \(H^1\) estimate. In (LG9) the positive Laplacian chain rule has the negative Hessian term shown in (LG8). The metric inside that gradient pairing is the round one, so its density derivative vanishes. On differentiating in the high direction every gradient term carries at most one first spatial derivative on the high variation, and all other factors are controlled in \(C^1\). An unsmoothed factor \(h\) in the error involving \(c\) is multiplied by a low derivative of \(c\), including order zero. The remaining principal term is \(h\partial_{\mathbf g}(XQ)\). On the left side the \(L^2\) interpolation with \(L_0^2\) costs a fixed polynomial in \(PM\), times the square root of the available small norm. Averaging the squared bounds over a basis of the full degree \(M\) costs no further power because that basis has constant mean square one on round probability measure. Taking \(M\) even ensures the whole basis is admissible.

The order of choices in the estimates is valid. From \(D_j,b_j\) one first enlarges \(D_{j+1}\) to pay the \(M^{-1}\) term. One then chooses \(b_{j+1}\) to pay the square-root loss times the new polynomial. After the three choices take \(D_4\) for (LG7), then the common small coefficient tolerance. The successive conclusions are smallness of the third jet of \(F\), second jet of \(XF\), first jet of \(X^2 F\), and value of \(X^3F\). Here each jet includes all lower orders. Applying (LG10) uses no derivatives of the scalar energies, because \(X\) is the indicated formal derivation. Its coefficient is \(4\lambda^2\mu\) as stated, also when the numbers \(2\lambda,\mu\) coincide. The contradiction uses a uniform nodal strip bound and \(\|\phi\|_\infty^2\lesssim B^4\). A sufficiently small multiple of \(B^{-4}\) as strip width leaves half the weighted mass outside, giving \(\|f^2\phi\|_2\gtrsim B^{-8}\). Polarization of a symmetric multilinear form of order at most four costs an absolute factor and keeps all directions within the same degree cut.

## 3. The conditional probability bound in LG

The large dyadic \(Q\) is deterministic for each \(B\). The event of interest is the intersection of the gap event and failure of the coefficient bound. If one point of the conditional block satisfies the gap event, every relevant branch has an even gap of at least \(P^{-1}\) over the whole block for large \(B\). Indeed min–max moves energies of size \(O(B^2)\) by \(O(B^2Q^2\varepsilon_Q)=o(P^{-1})\). An adjacent energy able to collide with one of the \(5B^2\) tested branches must also lie below the \(10B^2\) cutoff at that good point, by the same relative bound. This establishes the uniform deterministic hypotheses without conditioning the remaining volume on the gap event.

The direction from LG-A at the center is in the random block. Bounding its variation through order five at degree \(Q^2=P^{O(1)}\) costs \(P^{C'}\varepsilon_Q=o(P^{-A_1})\), so a single derivative direction and a single order serve on every parallel chord of that ball, separately for each line. Real signs can be kept by overlap with the central eigenvector using the same estimate. If the center already has the large zeroth coefficient no chord estimate is needed. Otherwise the length of a bad subset is \(O((\varepsilon_Q^5 P^{A_1})^{1/j})\), \(1\le j\le4\), by separated divided differences. The \(Q^2/\varepsilon_Q\) slice cost therefore leaves at least the power \(\varepsilon_Q^{1/4}\). Summing \(O(B^2)\) branches is harmless. Bounds on the original measurable bad set for each conditional background do not require a measurable choice of test direction. The summability and Borel–Cantelli use no independence of the success events, which may share blocks. Renormalizing the volume multiplies the cubic coefficient by \(\sqrt{\int \rho\,d\sigma}\). This confirms all probability and normalization factors in (LG1).

## 4. Simultaneous visibility for distinct odd probes

**Corollary LG-M.** On the same probability law, the bound in (LG1) holds almost surely at all sufficiently large dyadic \(B\) for every product \(f_i f_j\), \(1\le i\le j\le3\), of the first three normalized odd eigenfunctions and every **positive** even eigenline through \(5B^2\). The constant line has zero coefficient when \(i\ne j\).

**Proof.** All three odd eigenvalues are separated simple lines in the fixed small ball, and their normalized eigenfunctions are uniformly \(C^1\)-close to round linear coordinates after an orthogonal change of coordinates. Thus the same nodal strip bound applies to each. For \(a=1,2,3\) put \(z_a=f_i,f_j,\phi\), respectively, and let \(e_a\) be their respective energies. Put \(D=z_1z_2z_3\), \(c=\int\rho D\,d\sigma\). On the parity space of \(z_a\) solve
\[
     (L_0-e_a\rho)u_a=\rho\left(\prod_{b\ne a}z_b-c z_a\right),
                  \qquad u_a\perp_\rho z_a .
\]
These equations work for repeated first indices as well. In (LG6) replace \(F,T\) by
\[
            F=D+\sum_{a=1}^3 e_a z_a u_a,\qquad
            T=\tfrac12\sum_{a=1}^3 z_a^2 .
\]
Use \(Xz_a=e_a z_a\), \(Xu_a=e_a u_a+\prod_{b\ne a}z_b\), \(Xe_a=0\). The three reduced equations give the same chain rule with error \(-\rho c\sum_a z_a Q_{u_a}\). Every polynomial tested starting from \(F\) is even. The Sobolev bounds, projections and jet recursion above use only a fixed number of normalized lines and reduced equations, with exactly the same parity and gap bounds. The final algebraic identity is
\[
              \prod_{a=1}^3(X-2e_a)F=4e_1e_2e_3 D .
\]
Indeed \(XD=(\sum e_a)D\) and \((X-2e_a)(z_a u_a)=D\). With \(s=\sum e_a\), the resulting scalar is
\(\prod_a(s-2e_a)+\sum_a e_a\prod_{b\ne a}(s-2e_b)=4e_1e_2e_3\).
Taking the union of the two odd nodal strips leaves at least half of the weighted mass of \(\phi\) outside for a sufficiently small fixed multiple of \(B^{-4}\), giving the same lower bound on \(\|D\|_2\). This proves the deterministic derivative alternative and the same conditional volume bound. Intersect six full-probability events to finish. \(\square\)

For the product in [LD](last_density.md), the relative energy scaling can also be chosen so that all distinct even-even sums through \(O(B^2)\) have gaps \(\ge B^{-C}e^{-2\log^2 B}\) for all large dyadic \(B\). Fix one surface with the strengthened spacing estimate of Section 1. Vary the second energy scale \(a\) in a small fixed interval about one where the cutoff is unchanged. For distinct pairs of even indices the sum difference is \(\mu_i-\mu_{i'}+a(\mu_j-\mu_{j'})\). When \(j=j'\) the surface gap suffices. Otherwise its slope has absolute value at least \(B^{-C_0}e^{-2\log^2 B}\) through the required surface cut. Testing the smaller threshold \(B^{-C_0-11}e^{-2\log^2 B}\) excludes an interval of length at most \(2B^{-11}\) for each of \(O(B^8)\) quadruples. The dyadic bad measures are summable. Almost every such scale therefore works, and the countably many exact sum resonances of the other active sectors can also be avoided. The even-even coefficients for products of two odd-odd band letters factor into the two LG-M coefficients when both outgoing even energies are positive. This conclusion is independent of the later time list.
