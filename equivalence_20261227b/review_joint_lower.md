# Independent review of the mixed-time lower bound in dimension four

**Verdict.** The construction of the manifold, the common-base quantifiers, the passage from five-letter data to a growing test family, and the rank contradiction in [Theorem J](five_joint.md) pass the audit. Conditional on the two analytic lemmas, the argument proves the asserted lower bound \(n\ge r+2\) and the stronger spatial bound (J12) for every fixed \(r\ge4\). Section 5 below records a quantitative version along the selected radii.

I checked the interfaces to [JW](five_joint_windows.md) and [the interpolation and filter estimates](five_joint_filters.md), including the size, compatibility, and order of their parameter choices. Their perturbation and determinant estimates are separate proof obligations. No assertion here relies on approximate numerical linear dependence.

## 1. The four-dimensional base and the reducing sector

The coordinate functions \(l_i\) in JW are smooth even functions of period \(2\pi\). Hence the diagonal coefficients in (J14) are globally smooth and strictly positive. With \(l=\sum_i l_i(x_i)\), the volume density and positive Laplacian are
\[
   (\det g)^{1/2}=(a_1a_2a_3)^{-1/2}e^{2l},\qquad
   \Delta_g=-\sum_{i=1}^3 a_i(\partial_i^2+2l_i'\partial_i)
                                      -e^{-4l}\partial_y^2 .
\]
The factors \(a_i\) in the density cancel on normalizing volume. On \(y\)-independent functions even in each \(x_i\), folding each circle to \([0,\pi]\) gives exactly the product of the three probability weights of JW. The restriction of the Laplacian is \(\sum_i a_i L_{l_i}\). The translations in \(y\) and the three separate reflections are isometries. Averaging over them is an orthogonal projection commuting with every heat step, so the sector is reducing even at an energy shared by a vector outside the sector. The smooth even circle description also explains the Neumann conditions at both endpoints of each interval.

The product \(F=f_1 f_2 f_3\) has norm one and positive eigenvalue \(\sum_i a_i\mu^{(i)}_1\). The square coefficient on each product mode is the product of three nonzero coefficients. Once the sector energy sums are simple, the positive powers of any one heat time applied to \(F^2\) are dense in that sector. For each fixed sector energy, choose a continuous function on \([0,1]\) equal to one at its multiplier and zero at the other multipliers and at zero. Such a function exists since each positive multiplier is isolated. Approximation by polynomials with their constant terms subtracted recovers the corresponding nonzero eigencomponent. This reasoning requires neither a lower bound on the coefficient nor simplicity in the full manifold spectrum.

The finite-band embedding claim follows by approximating the eight circle-coordinate functions together in \(C^1\). For each smooth function its spectral tails tend to zero in the graph norm of every power of \(1+\Delta_g\), so elliptic estimates and Sobolev embedding suffice. The original coordinate map has injective differential with a uniform positive lower singular-value bound on the compact domain. In finitely many small coordinate balls, project to a fixed tangent image in each ball. After shrinking the balls the derivative is uniformly close to a fixed invertible linear map there, giving a local lower Lipschitz bound on smaller convex coordinate balls for all sufficiently close \(C^1\) approximants. On the compact set of pairs outside these neighborhoods, the original image distance has a positive minimum. Thus a sufficiently close approximant still embeds. Including its finite span and \(F\) in a common complete cutoff preserves injectivity and immersion. Since the smooth metric and \(F\) can be fixed before \(r\), one may also use the same sufficiently large cutoff for all the indicated lists.

## 2. A single choice before all time ranks

First fix one triple of weights from JW with its unbounded sequence of successful \(N\)'s. The associated \(R=\lceil(\log N)^3\rceil\) are unbounded, and repetitions can be removed. Choose
\[
         2/3<\beta_-<\beta_+<3/4,\qquad L_0=128.
\]
The two strict margins ensure \(M/R\to\infty\) for the energy candidates, and \((R/E)^r/R\to\infty\) for every fixed \(r\ge4\), uniformly over \(E\in[R^{\beta_-},R^{\beta_+}]\). In detail the first ratio is bounded below by a constant times \(R^{3\beta_-/2-1}\), and the second by \(R^{r(1-\beta_+)-1}\).

For each sufficiently large \(R\) in this predetermined sequence, the event that at least half the base scales \(L_0^j\) are good has probability at least \(1/2\) over \(\mathbf a\in[1,2]^3\). This estimate uses no time list. Each tail union has measure at least \(1/2\), hence so does their intersection, the limsup. For distinct multi-indices the coefficient vector of their energy difference is nonzero by simplicity of each one-variable Neumann spectrum, so the coincidence equations form a countable union of proper hyperplanes. Removing them leaves a valid fixed \(\mathbf a\). In particular no intersection of countably many unrelated positive-measure good-scale events is being assumed.

For any **fixed** \(r\ge4\) now choose the time list of Theorem J. Eisenstein at two gives degree \(r\) for \(\theta=2^{1/r}\), so the \(r\) powers beginning at one are rationally independent. The constants in JI and the required thinning ratio may depend on this \(r\). Choose \(s\) with \(L_0^s\) at least the required ratio. For each good \(R\) one residue class of scale indices modulo \(s\) contains at least a fraction \(1/s\) of the good scales. Keeping that class leaves order \(\log R\) of them with sufficient mutual ratios. The interpolation estimates use just these separations, the prescribed scale interval and the individual energy spacings. They do not use a fixed phase of the geometric progression. The class may therefore change with \(R\). The construction supplies a single metric and probe for all \(r\ge4\), with the test sequence after any further restrictions, the comparison, and the constants allowed to depend on \(r\).

## 3. The measured vectors and the truncation radius

For nonempty mixed lists \(\alpha,\delta\), the pairing of the two atomic vectors \(P_\alpha g^2,P_\delta g^2\) uses the reversed \(\alpha\) followed by \(\delta\) as its central gap. In the four-letter record the outer gaps can be any fixed listed time. Removing their two known eigenvalues gives precisely this pairing. The positive powers from §1 give density on the smooth side. Thus the matching Gram matrices define \(U\) on the sector. Prefixing a letter to either list gives \(P_tU=UK_t\). Testing a fifth middle multiplication against every \(P_\delta g^2\) gives the third identity in (J15), since \(F K_\alpha F^2\) is in the same reducing sector. These are compression identities on that sector. Products of microscopic steps need not commute outside its image.

For a fixed site \(x\), let \(h_x=U^*(\mathbf1_x/\sqrt{\pi_x})\). At a site with finite neighborhood,
\[
                K_t h_x=\sum_y\sqrt{\pi_x/\pi_y}\,P_t(x,y)h_y .
\]
This follows by taking the adjoint in (J15) and using detailed balance. It proves \(X^\alpha E_D\subset E_{D+|\alpha|}\) for the commuting smooth tuple. If a ball about the chosen \(x_0\) is infinite, the limsup conclusion already holds. Otherwise these are finite-dimensional spaces throughout. The argument needs no uniform bound over other centers.

In (I4) all selected times are nonempty mixed sums. A separate microscopic spelling can be fixed for each sum. Equality on the reached vectors suffices, and their lengths do not enter the truncation radius. With \(C_2\) from (I4), the sup norm of \(b_j\) is bounded by \(e^{C_2R}\|g\|_\infty^3\). For the step with an upper gap let \(\delta<1\) be the norm of its lazification on \(1^\perp\). This norm is positive because the eigenprobe has positive multiplier. The exterior probability is at most \(\delta^{2D}/\pi_{x_0}\). It follows that
\[
       \|Y_j-Y_{j,D}\|
           \le \pi_{x_0}^{-1/2}\|g\|_\infty^3
                                \exp(C_2R)\delta^D .
\]
Taking \(D=\lceil AR\rceil\) with \(A|\log\delta|>C_2\) proves (J16) with a positive rate common to the growing family. For \(g\in L^{6+\epsilon}\), the products \(gP_\alpha g^2\) are uniformly bounded in \(L^p\) for \(p=2+\epsilon/3\) by Hölder and stationarity. The same choice works with \(A(1-2/p)|\log\delta|>C_2\).

The estimates (I4) and (J11) are compatible. The chosen nodes all have \(n_1\ge1\) and \(n_i\le2R^{\beta_+/2}\le R\) for large \(R\), so they belong to \(\mathcal V_R\). The vectors \(\Pi_{\mathcal V_R}v_j\) are orthonormal and may be chosen real since the filters and eigenbases are real. Restriction of \(J_h\) to this orthonormal family has least singular value at least \(\sigma_{\min}(J_h)\) and norm at most \(\|J_h\|\). Multiplication by \(F\) sends the part with \(n_1=0\) to first index one, absent from every output window. The remaining discarded columns have norm \(O(e^{-cR^2})\) even after multiplication and projection. Their combined operator norm is at most \(O(\sqrt{\ell}e^{-cR^2})\). It follows by the triangle inequality for upper and lower singular values that (J17) holds, uniformly in \(h\).

The energy interval for each \(\mathcal W_{h,N}\) has radius \(O(N^{5/4}+R^4)\). The first index contributes \(O(M_h h_N+h_N^2+1)\), using \(M_h=O(N)\), and the other two contribute \(O(R^4)\). The center separation is at least \(cN^{3/2}\), uniformly in the chosen \(\mathbf a\in[1,2]^3\). Thus the closed enclosing intervals are disjoint for sufficiently large \(N\). Projecting within the sector is valid even if the ambient Laplacian has degeneracies there.

## 4. The polynomial row calculation

Let \(M_D=\binom{D+r}{r}\). These are all monomials of total degree at most \(D\), including the identity. The commuting tuple \(X\) acts on the smooth sector, and the monomials represent distinct times by rational independence. The identity is used here as a linear operator on rows, with no zero observational gap. Choose a maximal family of rows for which the **whole list** of translates of each selected row is jointly independent. If its cardinality is \(b\), then
\[
             b M_D\le\dim E_{2D}\le |B_{2D}(x_0)|.
\]
This only needs maximality by inclusion. The family can change with \(D\). A dependence after adding any unselected row must have a nonzero coefficient polynomial on that row, since the old list was independent. Thus \(d_x(X)h_x\) is a combination of the selected rows with polynomial coefficients of degree at most \(D\). For a selected row use \(d_x=1\). If \(b=0\), every row has its own nonzero annihilating polynomial and the subsequent empty matrix is allowed.

Suppose \(b<\ell\) and \(|B_D|=O(R^{r+1}\log R)\), as in (J18). In the ordinary polynomial ring \(d=\prod_{x\in B_D}d_x\ne0\). Multiplying all the identities by the other factors gives the claimed matrix relation for the truncated \(Y_{j,D}\), whose coefficients in the row span are scalars. Its degrees are at most \(D|B_D|=O(R^{r+2}\log R)\). The count of monomials can be large but is polynomial in \(R\) because \(r\) is fixed.

If the matrix \(H\) has positive rank \(s\) over the rational function field, take \(s\) rows and \(s\) columns with a nonzero minor, and one more row. The signed maximal minors of this \((s+1)\)-by-\(s\) submatrix padded by zeros give a nonzero vector \(c\). Expanding determinants in the added column shows \(c^{\mathsf T}H=0\) in all columns, including those outside the selected minor. No denominator in a minor has been introduced. Its degree is at most \(bD|B_D|=O(R^{r+3}(\log R)^2)\). If \(H=0\), a constant coordinate vector works. Multiplying the relation for \(Y_{j,D}\) by \(c\) uses commutation only on the sector.

A nonzero polynomial of degree \(d_0\) becomes a nonzero real exponential sum with at most \(\binom{d_0+r}{r}\) terms when evaluated at the heat multipliers. Consequently it has at most that number minus one of distinct real zeros. This does not bound its values away from zero, which is unnecessary. The zero set of the vector \(c[\lambda]\) is contained in that of any one nonzero component. Together with the zeros of \(d[\lambda]\) this yields a polynomial number of exceptions. Off those points, division gives (J19).

For \(C_j=c_j[\lambda]\) and \(S=\sum_i C_i^2\), the derivative of \(C_j/\sqrt S\) has numerator \(2C'_j S-C_j S'\) over \(2S^{3/2}\). Differentiation multiplies each monomial by the negative of its time and does not enlarge its exponent vector. The numerator therefore has degree at most \(3\deg c\) in the heat multipliers. On the complementary intervals to its zeros and the exceptional set the normalized coordinate is monotone, or constant when the numerator vanishes identically. Each such interval contributes at most two to its variation. Summing over \(\ell=O(R\log R)\) coordinates gives the stated polynomial bound on the total Euclidean variation over all nonexceptional intervals. This controls all directions simultaneously even with poorly conditioned or rapidly varying unnormalized minors.

At most \(\operatorname{poly}(R)(1+e^{4\sqrt{\log N}})\) disjoint enclosing intervals contain an exception or have oscillation greater than \(e^{-4\sqrt{\log N}}\). This is \(o(N^{1/16})\). On any surviving interval take a unit vector \(u_0\) equal to the normalized direction at one point of that interval. For each energy in the window, (J19) allows subtraction of the appropriate direction \(u(\lambda)\). Orthogonality across energies gives
\[
       \|Y_D^{(h)}u_0\|^2
           \le \varepsilon_N^2\sum_j
                              \|\Pi_{\mathcal W_{h,N}}Y_{j,D}\|^2 .
\]
The omitted columns contribute a Hilbert–Schmidt norm at most \(C\sqrt\ell e^{-cR}\) by (J16). The two error terms divided by the least singular value in (J17) are bounded by
\[
         2\sqrt\ell\, e^{-2\sqrt{\log N}},\qquad
         C'\sqrt\ell\,e^{-cR+2(\log N)^2}.
\]
Both tend to zero. This is the desired contradiction with a unit test vector. In particular the loss from the growing number of columns has not been treated as a constant.

## 5. Quantitative consequence and the order of quantifiers

The argument gives the following useful sharpening, now included in Theorem J §7. For each fixed comparison and fixed center, for every sufficiently large \(N\) in the selected sequence,
\[
          |B_{2D}(x_0)|\ \ge\ \ell \binom{D+r}{r},
                        \qquad D=\lceil A R\rceil .
\]
Otherwise the offending subsequence itself gives \(b<\ell\) and \(|B_D|\le |B_{2D}|=O(R^{r+1}\log R)\), exactly the two hypotheses used in §4 of this review. This reasoning avoids any need to infer a polynomial upper bound outside that subsequence. If \(\ell\ge c_* R\log R\), then along these radii
\[
       \liminf_{\text{selected }N\to\infty}
         \frac{|B_{2D}(x_0)|}{(2D)^{r+1}\log(2+2D)}
             \ \ge\ \frac{c_*}{2^{r+1}r!\,A}.
\]
Here \(c_*\) is a filter count constant, unrelated to a heat-density bound. The start of the valid sequence can depend on the center and the comparison. The limsup over all integer radii obeys the same positive lower bound. This does not establish a liminf over arbitrary radii.

For a fixed complete band and time list one can pick one fixed listed step. The upper spectral bound on its nonconstant complement is bounded by the larger of its largest nonconstant band multiplier and its cutoff multiplier, both strictly below one. Thus the lazified norm bound, and hence \(A\), may be fixed for all such complete-band comparisons. The individual probe supremum and inverse point mass at the chosen center affect only the initial scale. Under just the scalar hypotheses there need be no common gap across models, so \(A\) may vary. Separation and bounded jumps in \(\mathbb R^n\) imply \(|B_t(x_0)|\le(1+2tJ/a)^n\) for jump bound \(J\), excluding all \(n\le r+1\) and proving (J13).

## 6. The almost-everywhere extension

I also checked the additional assertions in Theorem J §6. Keeping \(\delta\) explicit in the expected number of close energy pairs gives probability \(O(\delta)\) of failure at one scale. Averaging the bad fraction over scales introduces no independence assumption and bounds the probability of failure of the half-good condition by \(O(\delta)\). The limsup over the fixed JW sequence thus has measure at least \(1-C\delta\). Taking the **union** over \(\delta=2^{-j}\) gives full measure of parameters admitting some fixed \(\delta>0\), again after discarding the countable energy coincidences.

For the time list put \(d'=r-1\). The inequality \((1-\beta_+)(d'+1-\epsilon)>1\) is possible since \(\beta_+<1-1/r\). The periodized bump has absolute Fourier coefficient sum bounded independently of its width \(\delta_M\), by summing \(C\delta_M(1+|k|\delta_M)^{-2}\). For nonzero \(k\), the one-coordinate integral of the geometric mean bound \(\min(1,(2M\|k\alpha_i\|)^{-1})\) equals \((1+\log M)/M\). Applying the triangle inequality to the Fourier series before the supremum over translates and integrating over the product cube proves the expected deviation estimate. Markov's inequality gives \(O((\log M)^{d'}M^{-\epsilon})\), summable over dyadic \(M\). Borel–Cantelli therefore supplies the covering assertion at all sufficiently large dyadic sizes for almost every ratio vector.

The change of variables from the time list to \(\tau_1\) and the ratios has nonsingular Jacobian on the positive orthant, and rational dependencies form a countable union of null hyperplanes. For each such fixed list, take the dyadic mesh length \(M\asymp T\) with the sum of the other time contributions at most \(T/2\). The targets begin at \(5T/4\), so rounding the remaining multiple of \(\tau_1\) after the circle approximation gives a nonnegative integer. The error relative to \(T/R\) is \(O(RT^{-(d'+1-\epsilon)})=o(1)\), uniformly on the selected scale interval. The \(R\) evenly spaced target values are consequently separated after approximation and stay in \([T,2T]\). This validates the additional almost-everywhere quantifier. It does not replace the special list by every list of rational rank \(r\).

The rank bound is an obstruction for these particular smooth records, valid already for their scalar restriction. The theorem gives no generic assertion among all four-dimensional metrics and no attainment statement at \(r+2\). Its comparison with [FM4](five_mixed_active.md) uses a separate example on \(S^2\times S^2\).
