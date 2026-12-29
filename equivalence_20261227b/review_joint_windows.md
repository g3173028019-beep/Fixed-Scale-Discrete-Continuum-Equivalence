# Independent review of the weighted-circle windows and the joint lower bound

28 December 2026. I found no blocking error in [JW](five_joint_windows.md) or in its use in [Theorem J](five_joint.md). The construction uses a residual choice in an open set of **triples of even weight functions**, followed by the selection of three metric constants. The resulting four-manifold is an existence example. There is no genericity conclusion for the space of all four-dimensional metrics. The conclusion is \(n\ge r+2\) for the indicated time lists of rank \(r\ge4\) in this five-insertion protocol. No conclusion for arbitrary rationally independent lists of smaller rank follows from these windows.

## 1. Eigenpair variations in the weighted norm

The map \(u\mapsto\sqrt{w_l}u\) is unitary to Lebesgue \(L^2\). Its conjugated operator is \(-\partial_x^2+l''+(l')^2\). The boundary condition remains Neumann because an even smooth periodic \(l\) has \(l'(0)=l'(\pi)=0\). The same holds for the varying weights. A sufficiently small \(C^{12}\) ball gives a bounded uniformly small potential, positive lower and upper bounds for the density, separated eigenvalues by the variational bound, and uniform estimates (J3) by the Volterra formula. The first mode is close to the normalized flat cosine in \(C^2\), by the isolated first excited eigenvalue, the fixed positive sign at zero and the differential equation. The derivative is uniformly negative on compact interior subintervals away from the ends. Near the ends the nonzero endpoint second derivatives and the Neumann condition give the asserted linear lower bound for its modulus. The unique zero of the function in the interior is simple.

Direct differentiation gives
\[
       \dot w=2(h-\mathbb E_l h)w,\qquad
       \dot L=-2h'\partial_x,\qquad
       \dot\mu_n=2\int_0^\pi h\big((\phi_n')^2-\mu_n\phi_n^2\big)w\,dx .
\]
The constant part of \(\dot w/w\) drops out of the Rayleigh quotient. Thus the signs of (J4), including the diagonal part from normalization, agree with the stated convention. For a sum of \(m\) cosines at frequencies comparable to \(N\), all estimates in this section use only fixed-order derivative bounds on the weight. Write \(P(R)\) for fixed polynomial upper bounds which may increase between estimates.

For a Neumann test \(v\), the boundary term in integrating \(h'\phi_n'v w\) vanishes by \(\phi_n'=0\) at the two ends. A second integration against each cosine has vanishing sine boundary term and yields \(O(mP(R)\|v\|_{H^2}/N)\). Testing (J4) against the reduced resolvent on the perpendicular space is legitimate: the gap bounds the \(L^2\) norm and the conjugated differential equation bounds \(H^2\) with polynomial loss in \(R\). The diagonal normalization term has the same oscillatory gain. The differentiated flux is
\[
    \big[w(\dot\phi_n'+2h\phi_n')\big]'
      =-w(\mu_n\dot\phi_n+\dot\mu_n\phi_n+2\mu_n h\phi_n).
\]
It is the expression inside the derivative that vanishes at zero. In the integral of each cosine to a variable endpoint the remaining sine boundary term costs at most a constant times \(1/N\). This proves the supremum estimate of (J5) without requiring a small derivative of \(h\).

For a high output \(k\asymp N\), the source in the perpendicular equation has norm \(O(mN^2)\) and the reduced inverse has norm \(O(1/N)\), yielding \(\|\dot\phi_k\|_2=O(mN)\) including normalization. The identity
\[
       \langle G,h'\phi_k'\rangle
            =\mu_k\langle hG,\phi_k\rangle-\langle hG',\phi_k'\rangle
\]
uses Neumann integration on \(\phi_k\). In the derivative of the pairing the term \(-2\langle hG,\phi_k\rangle\) cancels the varying-density contribution, leaving the mean part \(O(mP(R)/N^2)\). The remaining terms involving \(L_lG,\dot\phi_k\) and \(h G',\phi_k'\) cost \(O(mP(R)/N)\) after division by \(\mu_k\). These are the bounds needed for (J6).

For \(G=f'\phi_n'\), both the even extension and the Neumann derivative condition follow from the two odd periodic factors. Its weighted squared-integrable derivatives through order two admit polynomial bounds. The low-factor variation is
\[
            \dot G=-4hG+O(mP(R)/N)
\]
in supremum norm by (J5). Together with (J6), the sign \(-2\) in the product rule gives **positive eight** in (J7). Before differentiation the product identity and \(|\langle G,\phi_k\rangle|\le\mu_k^{-1}\|L_l G\|\) give \(T_{kn}=O(P(R)/N^4)\). The derivative of its denominator costs \(O(mN^2)\) before division by the same denominator, so that part contributes \(O(mP(R)/N^4)\) to \(\dot T_{kn}\), smaller than the stated remainder.

## 2. Exact flat tests and the simultaneous low-frequency perturbation

At the flat weight put \(C_n=\cos(nx)\) and use normalized uniform measure on the half interval. For a perturbation \(h=C_s,\ s>0\), the variation of \(\phi_n/\sqrt2\), \(n>0\), has coefficient \(-2\mathbb E(C_s C_n^2)\) at \(n\). Its other terms are
\[
  \frac{sn}{|s-n|^2-n^2}C_{|s-n|}
               -\frac{sn}{(s+n)^2-n^2}C_{s+n},
\]
omitting a resonant term when its index equals \(n\). This formula also covers the constant term when \(s=n\). Substitution in the full derivative of the triple, including the density variation, gives
\[
  \frac{\partial_{C_{n+2}} c_n}{\sqrt2}=\frac{2}{n(2-n)}
                  \quad(n\ge1,\ n\ne2),\qquad
  \frac{\partial_{C_n} c_n}{\sqrt2}=\frac{4}{n^2-4}
                  \quad(n\ge3).
\]
The second identity independently checks the sign and leading magnitude predicted by (J7). I evaluated the triple products using exact rational sign counts for \(1\le n\le256\), with the stated exclusions. All 509 checks passed.

Uniform positivity in (J8) follows from (J3) and one further oscillatory estimate on \(\sqrt w(f')^2\). Its integral has a common positive lower bound by the derivative estimate on an interior interval. The finitely many lower coefficients can first be made nonzero simultaneously by a direction outside the finite union of derivative kernels at the flat weight. At each later density test take a fixed smooth center and \(M\) larger than the finitely many seminorm orders plus two. The \(R\)-frequency perturbation then tends to zero in all those seminorms. On every one-dimensional parameter segment with the other coefficients frozen, the relative bad length is \(O(k^2 R^{-5})\) by the uniform lower derivative. The union over three lists has relative measure \(O(R^{-2})\). No independence between the resulting square coefficients is needed. The finitely many already nonzero coefficients stay away from zero near the fixed center.

## 3. A common input dimension and uniform control of the windows

In \(I_j\) the intended difference frequency is \(a=k-M_j\). The other differences are at least a fixed multiple of \(\sqrt N\), and all sums are comparable to \(N\). Two integrations by parts of \(\sqrt w f'\phi_n'\) give \(O(P(R)/N)\) per unintended carrier. The endpoint derivative vanishes by even periodicity. The \(O(1/k)\) error of (J3) gives the same overall size as in (J9). The factor \(\sqrt{2/\pi}/2\) accounts for both normalization and the cosine product.

The operator lower bound requires excluding constants from the **first** input. For \(\|v\|_{2,w}=1\) in \(V_R\), the derivative has squared norm at least \(\mu_1\). By Cauchy–Schwarz and the eigenfunction estimates, \(\|v'\|_\infty=O((1+R)^{3/2})\). Removing the two endpoint intervals of length \(c(1+R)^{-3}\) with small \(c\) leaves at least half of that lower energy. The minimum of \(|f'|\) there is at least a fixed multiple of that length. This supplies a polynomial lower bound on \(\|\sqrt w f'v'\|_2\). Its cosine tail has norm \(O(P(R)/h_N)\), negligible on that scale. Parseval, including the single zero mode and repeated signed nonzero coefficients, preserves the bounds up to uniform factors. Replacing the denominator by \(k^{-2}\) costs \(O(m_NP(R)N^{-4})\) per entry. The larger aggregate remainder in (J10) is bounded by
\[
       \sqrt{R(2h_N+1)}\,m_NP(R)N^{-3}
                         = O(P_1(R)N^{-45/16}).
\]
It is smaller than \(N^{-2}\) times every inverse polynomial in \(R=\lceil(\log N)^3\rceil\). This verifies the lower estimate for the whole input sphere, simultaneously in all \(j\).

The background after the first perturbation has bounds polynomial in \(R\) at every fixed derivative order. For the extra perturbation \(s h\), \(|s|\le N^{-D}\), the sup norms of the first two derivatives of the conjugated potential are \(O(N^4)\), and the gap remains bounded below. Differentiating the normalized conjugated eigenpair once and twice gives the claimed \(O(N^4),O(N^8)\) bounds in \(L^2\). In the triple integral at least one conjugated eigenfunction is undifferentiated, so its \(O(N^2)\) supremum bound suffices together with two \(L^2\) estimates. Derivatives of \(w^{-1/2}\) cost at most a constant times \(m_N\) and \(m_N^2\). Thus \(O(N^{14})\) is a valid conservative second-derivative bound per entry. The matrix remainder relative to the leading \(N^{-D-2}\) is at most \(P_2(R)N^{-D+16+1/8}\), negligible for the stated \(D>20\). The same perturbation changes the low coefficients by less than their prescribed polynomial margin. Taking \(D\) large before fixing the number of background integrations by parts is legitimate, since all powers of \(L_l\) preserve smooth even functions at the endpoints. The original high entries therefore cannot cancel the imprinted derivative. The strict inequalities in (J2) follow by growth comparison in \(N\). The countable intersection of open dense unions is in the Fréchet topology of the triple of weights, fixing all three weights and a common unbounded sequence.

For the other two factors the simple zero of \(f_i\) replaces the endpoint loss in the estimate. A unit vector supported through degree \(R\) has polynomial supremum bound, and the output tail above \(R^2\) has norm \(O_a(R^{-2a})\) for any fixed \(a\) by the even smooth extension and ellipticity. The weights are now fixed. Taking tensor products proves (J11). A first input index zero is annihilated exactly after multiplication and projection, since it produces only the eigenfunction of index one there.

## 4. Use in the joint proof

The density of (J14) is proportional to \(\exp(2\sum_i l_i)\). Restriction of even functions to the half intervals gives precisely the three weighted norms, and the positive Laplacian on the indicated sector is \(\sum_i a_i L_{l_i}\). Its square coefficients for \(F\) are the products of the three \(c_n^{(i)}\)'s. Nonvanishing and simplicity **inside that sector** give cyclicity of the propagated squares. One may isolate each positive multiplier by polynomial approximation with zero constant term, since the multiplier is isolated from the remaining spectrum and from zero. Accumulation of other multipliers at zero and coincidences outside the sector cause no problem.

I checked the use of [JI and (I3)–(I4)](five_joint_filters.md). The selected nodes have indices from \(\sqrt E\) to \(2\sqrt E\), lying in \(\mathcal V_R\), so the known absolute coefficient cost is at most \(e^{3\sqrt R}\) upon inversion. The orthonormality needed for (J17) concerns only the projected inputs. Indices with \(n_1=0\) are killed by the exact first-factor identity above. The rest of the tail is bounded in the output operator norm by \(O(\sqrt\ell e^{-cR^2})\), even after multiplying by the fixed \(F\). This is negligible against \(e^{-2(\log N)^2}\). The spectral intervals used later are disjoint since the center separation has order \(N^{3/2}\) while their widths are \(O(N^{5/4}+R^4)\).

The four-letter mixed Gram argument and the five-letter pairing yield the identities (J15) without assuming global commutation of the microscopic steps. In particular the output \(F K_\alpha F^2\) lies inside the sector. Spatial truncation costs \(e^{C_2R}\) times an exponentially decreasing function of the physical radius, by lazifying a single step with an upper gap. Thus one fixed \(A\) in \(D=\lceil AR\rceil\) works for all filter columns. Under the assumed failure of (J12) the \(o(R\log R)\) count of independent rows in (J18) holds even for this possibly large \(A\). The vanishing vector of minors has polynomial degree and length in \(R\), for each fixed time rank. Distinct nonnegative exponent vectors give distinct times for the chosen list. Thus the exceptional zero count and summed coordinate variation after normalization are polynomially bounded by the real exponential-polynomial zero estimate. This argument does not require a numerical condition bound on the minors.

Finally, \(e^{4\sqrt{\log N}}\) times any polynomial in \(R\) is \(o(N^{1/16})\), so a window remains where that direction is defined and has oscillation at most \(e^{-4\sqrt{\log N}}\). The Hilbert–Schmidt loss is at most \(\sqrt{\ell}\) with \(\ell=O(R\log R)\), which the relative bound of (J17) absorbs. The absolute truncation error is negligible because \(e^{-cR}\) beats \(e^{-2(\log N)^2}\). These comparisons prove the claimed contradiction at each fixed center. For the simultaneous examples, thinning the fixed good progression by residue classes leaves a constant fraction depending only on the selected time rank and the required ratio of scales. This preserves the \(R\log R\) count. The finite arithmetic checks above concern the flat derivatives only. The proofs of the varying-weight bounds and the infinite subsequence use the estimates in Sections 1–3.
