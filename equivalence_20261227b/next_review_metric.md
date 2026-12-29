# Independent review of the smooth source and the lower bound in NM

**Verdict.** Sections 1–4 of [NM](next_metric.md) pass the review. The construction gives one fixed Gevrey-32 product metric and one complete embedding band. The active pair count has asymptotic density \(1/4\), and the lower argument excludes quadratic growth for every finite rank-two list without a floor, a commutation assumption or regularity of the unobserved eigenfunctions. This review does not certify the independent three-coordinate construction in Sections 5–6.

Two presentation refinements would help. First, impose the strict packet tests in probability normalization from the beginning, or with twice the displayed threshold before normalization. Either is dense by the existing bound. Second, the citation to [FM, Section 2](five_mixed_lower.md) uses its multilinear extension to all band pairs. Section 4 below spells out that extension because the first square is not cyclic on the ambient product.

## 1. Banach topology and the even-sector coefficients

The weighted harmonic norm is a complete \(\ell^1\) sum of finite-dimensional spaces, with dense even polynomial restrictions. In a two-rotation chart, differentiating a harmonic of degree \(\ell\) amounts to composing the two rotation group actions with powers of their generators. There is no loss from noncommutation of the two generators. Operator norms on this invariant harmonic space multiply. The evaluation norm is \(\sqrt{2\ell+1}\) for round probability measure. With \(t=\ell^{1/32}\), the relevant supremum is bounded by a constant to power \(k+1\) times \(\sup_{t\ge0}(1+t^{32k+16})e^{-t}\), hence by \(C^{k+1}(k!)^{32}\). This proves the Gevrey assertion and continuity into every fixed smooth norm.

At the round metric the first positive eigenspace is the odd coordinate triple. By parity, min–max and the spectral gap, its rank-three projection persists on a full neighborhood in the even Banach space. The images of the three round coordinates under this projection converge in \(C^1\) to the round coordinates by isolated-cluster projection and elliptic regularity. They remain a basis and still give a sphere embedding. Changing from this basis to normalized eigenfunctions is an invertible linear transformation of the target. The antipodal symmetry does not identify the embedded antipodes.

The parity-restricted first splitting form on a multiple level is \(-\lambda\int h\,u_i u_j\,d\sigma\). If every such form were scalar, the product and the difference of squares for two orthonormal members of that parity would be even continuous functions annihilated by every even polynomial. They would both vanish, contradicting normalization. Thus one can increase the number of distinct levels of any isolated finite cluster list by arbitrarily small even polynomial variations. Repeating finitely many times with smaller perturbations preserving existing gaps proves finite-prefix simplicity and gives the starting ball with the first three lines simple.

For the nonvanishing argument, the reduced equations are solvable in the indicated parity spaces because \(\int r f^2\phi=0\). Differentiation against \(h\) gives the stated function \(F\). For example, self-adjointness and the equation for \(u\) give
\[
             \int r f\phi\,\dot f\,d\sigma
                   =\lambda\int h f u\,d\sigma ,
\]
since \(u\perp f\). The term from \(\dot\phi\) has the same sign and coefficient \(\mu\). For a pointwise polynomial identity \(Q=0\), the positive Laplacian chain rule is
\[
     0=L_0 Q = r XQ-\sum_{a,b} Q_{ab}\langle dz_a,dz_b\rangle_{g_0}.
\]
Its differentiated terms apart from \(h XQ\) are compact as maps from even \(L^2\) to \(L^2\). Indeed each derivative of a reduced solution has an \(L^2\) right-hand side bounded by \(C\|h\|_2\), and the normalization and orthogonality equations fix the one-dimensional kernel parts by bounded functionals. The resulting \(H^2\) bound suffices by compact inclusion in \(H^1\). The argument is first on the polynomial directions at a fixed background. The bounds permit extension by density without requiring Banach-space differentiability in an arbitrary \(L^2\) neighborhood. A nonzero continuous multiplier cannot act compactly even with domain restricted to even functions, by disjoint normalized indicators paired across antipodal patches.

I checked the polynomial elimination explicitly. Put \(A=f^2\phi,\ B=fu,\ C=\phi v\). Then
\[
   XA=(2\lambda+\mu)A,\qquad
   XB=2\lambda B+A,\qquad XC=2\mu C+A .
\]
For \(F=A+2\lambda B+\mu C\), applying \((X-2\lambda)^2(X-2\mu)\) gives
\[
       [\mu^2(2\lambda-\mu)+2\lambda\mu(2\lambda-\mu)+\mu^3]A
                   =4\lambda^2\mu A .
\]
No nonresonance denominator occurs. Since \(\mu>0\), this contradicts nonvanishing of \(\phi\) somewhere and density of the nonzero set of \(f\), the latter also following from regular zeros near the round triple. The constant even line already has nonzero coefficient. Thus the required finite-prefix simplicity and nonvanishing sets are open dense.

## 2. Simultaneous packet perturbations

The analytic estimate (NM3) is used only at polynomial backgrounds. Multiplication by a fixed polynomial of degree \(d_0\) increases the harmonic degree by at most \(d_0\). Iterating the high-tail recurrence for \(f\) yields faster than exponential harmonic decay, enough for convergence in small complex rotation boxes. Positivity of \(r\) permits shrinking the boxes so that \(r^{-1}\) is holomorphic and bounded. The analytic expression for \(A\) uses the bilinear extension of the real gradient square. The bound on \(L_r^k A\) leads to a tail bounded by \(C(2C k^2/N^2)^k\), exponentially small for \(k\) a sufficiently small fixed multiple of \(N\).

The centers, localization width and oscillation frequency are compatible. In dimension two a bump of radius \(N^{-1/3}\) has \(L^2\) norm of order \(N^{-1/3}\) before the factor \(N^\beta\). The \(N^{1/6}\) centers separated by order \(N^{-1/6}\) fit on a fixed arc. Their mutual overlap and that with antipodal partners are exponentially small in \(N^{1/3}\). In the scaled tangent-projection coordinates the cosine frequency grows like \(N^{2/3}\), so the Gaussian weighted squared cosine has the required uniform positive lower bound. The argument of the Taylor polynomials is \(O(N)\) and the degree is \(O(N)\) with a sufficiently large fixed multiplier. The weighted displacement costs at most \(N^{O(1)}e^{-N^{1/16}+O(N^{1/32})}\). In particular the displacement can pass any prescribed neighborhood in the Banach topology.

The quasimode error is \(O(N^{5/3})\) versus interval half-width \(N^{11/6}/10\). Thus the leakage of the normalized test is \(O(N^{-1/6})\). The norm of the full packet sum is \(O(N^{-1/4})\), so the product error is \(O(N^{-5/12})=o(N^{-1/3})\). This leaves the positive signal in (NM5). No orthogonality of \(W_j\) to the odd sector is required. Its pairing is with an even function and the spectral projection preserves parity.

For the baseline leakage, differentiating \(e^{-tL'}\Pi'_j e^{tL_r}A_{\rm lo}\) gives the negative of the integrand in NM. The upper endpoint is zero because every tested energy exceeds \(N^2\), while \(A_{\rm lo}\) is supported through \(N^2/2\). The two weighted norms are uniformly equivalent. The factor \((L'-L_r)e^{tL_r}A_{\rm lo}\) uses only the sup norm of \(H_N/r'\) and the fixed norm of \(L_r A\), so integrating costs \(O(\varepsilon/N^2)\). For the moving first eigenfunction the fixed resolvent and normalization yield \(O(\varepsilon)\) in \(H^2\). Uniform \(C^2\) bounds for the two functions then give \(O(\varepsilon)\) in \(H^1\) for the unmultiplied gradient-square difference. Its high projection gains \(1/N\) by the energy form. The remaining error is \(O(\varepsilon^2)\) in \(L^2\), without differentiating the oscillatory factor. Both are negligible against \(\varepsilon N^{-1/3}\).

Since \(L'-2\lambda'\) has norm \(O(N^2)\) on the relevant window, the square projection is bounded below by \(c e^{-N^{1/16}}N^{-7/3}\). This is greater than \(2e^{-2N^{1/16}}\) for all sufficiently large \(N\). The open conditions can use subintervals whose endpoints miss the spectrum. Taking the intersection over all lower bounds on \(N\), together with the simple nonvanishing prefix conditions, gives a single density. If \(M=\int r\,d\sigma\), changing to probability normalization of both the eigenfunction and the measure multiplies the square-projection norm by \(\sqrt M\), uniformly close to one in this ball. Using the stronger threshold before the intersection removes even this fixed normalization issue.

## 3. Active Weyl count and point separation

Scaling the second metric by \(s^{-1}\) multiplies its energies by \(s\) and leaves the normalized probability measure unchanged. For two distinct pairs of active labels, equality of the two total energies either has no solution or excludes one value of \(s\). Indeed equality of the second coordinates' energies would force equal second labels, and then equality requires equal first labels. In each factor the active positive even levels lie above the first odd triple. It suffices to avoid these countably many forbidden scales. Unobserved ambient multiplicities at the same energies do not change the pair space.

The largest possible retained sum is bounded by \(2.1(1+1.01)<5\). Every level beyond the retained cluster in either factor is above \(0.99\cdot5.6>5\). Hence the complete cutoff is the stated tensor rectangle. It contains both triples of single-factor coordinates, so it embeds the product. In each factor the square of the first eigenfunction reaches the entire even space by isolated nonzero heat multipliers, while the unit products recover the odd triple. Tensor products of these generating pairs are themselves band pairs. Distinct active sums separate all their spectral coefficients, giving exactly \(H_1\otimes H_2\). In particular each active energy contributes one line and the first two counts in (NM1) actually agree at each cutoff.

The even-even space is precisely the pullback from the product of the two antipodal quotients. The covering has degree four and the metric descends, so the quotient's four-dimensional Weyl coefficient is one quarter of the ambient coefficient. Probability normalization does not rescale Laplace eigenvalues. The two finite-by-even strips contribute \(O(E)\) by two-dimensional Weyl counting, and the odd-by-odd corner is finite. This proves the asserted asymptotic independently of any simplicity of the full ambient Laplacian. Parity also gives (NM6) directly by taking the adjoint of the map from the three odd basis vectors to their smooth products.

## 4. Lower obstruction without whole-space cyclicity

For two observed eigenletters \(a,b\) write \(\tilde a,\tilde b\) for their common atomic representatives. Apply the four-letter identities to two arbitrary pairs of eigenletters, with fixed positive outer waits and a central gap formed by reversing one mixed word and concatenating the other. Removing the nonzero outer eigenvalue factors identifies the full Gram matrix of all positive pair translates. Thus
\[
                U K_\alpha(ab)=P_\alpha(\tilde a\,\tilde b)
\]
for each nonempty \(\alpha\), by one isometry on their closed span. Unit pairs show that this isometry agrees with the original band identification. It intertwines the steps on this span. The corresponding five-letter identities with a central letter \(g\) identify the multiplication compressed to that span, by boundedness and density. In particular the compression for \(f\otimes1\) is \(T_{1,1}\otimes I\). No claim of exact atomic equality before compression is required.

For \(v_i=f\otimes\psi_i\), the exposing band pair is \((f\otimes f_{2,1})(1\otimes f_{2,1})\). Its component at the selected active sum is a nonzero multiple of \(v_i\). For an isolated heat multiplier \(b\in(0,1)\) with that coefficient \(a\), the scalar filter in NM has zero constant term and coefficient sum at most \(|ab|^{-1}2^j\). The smooth positive spectrum away from \(b\) has a fixed positive distance from it, so the filter error is \(O_i(\rho_i^j)\) for some \(\rho_i<1\). The zero constant term transports this estimate without needing isolation in the hidden spectrum. The full cutoff gives the stationary upper gap used for exponential mass tails. Taking \(j\) a sufficiently small fixed multiple of \(D\) gives exponential exterior norm for each \(Uv_i\), uniform on the fixed finite list after adjusting constants.

For any fixed \(\ell\), the tensor output maps \(v_i\mapsto(\mathbf1_{I_j}(L_r)f^2)\otimes\psi_i\) have all singular values equal to \(h_j'\). The total-energy sets for distinct tests are ordered and disjoint eventually, since the second shifts form a fixed finite list. For \(D=\lfloor N^{1/14}\rfloor\),
\[
          \frac1{16}<\frac1{14},\qquad
          J=\binom{D+2}{2}=O(N^{1/7})=o(N^{1/6}).
\]
Consequently the localization error is negligible relative to every \(h_j'\), and there are many more windows than available monomials. With a putative quadratic volume bound choose \(\ell\) first so \(\ell J>|B_{2D}|\) eventually. This does not require a uniform tail bound as \(\ell\) increases.

The dependence of the translated columns gives the stated nonzero vector exponential polynomial because the two chosen times are independent. The exceptional zero count is at most \(J-1\) by one nonzero scalar component. For any finite ordered list of nonzero samples the Gaussian sign test bounds the sum of successive angles by \(\pi(J-1)\), hence also the sum of Euclidean changes in unit direction. No spacing assumption enters. On a surviving window the variation is \(O(J/(m_N-J))=o(1)\). For the energy-projected output maps \(A_k\) in order and the unit directions \(u_k\), one has \(A_k u_k=0\). Therefore
\[
          \left(\sum_k A_k\right)u_1
                 =\sum_l\left(\sum_{k>l}A_k\right)(u_l-u_{l+1}).
\]
Every tail sum is an orthogonal output restriction of the full test, of norm at most \(2h_j'\). The right side has norm \(o(h_j')\), contradicting the lower singular bound \(h_j'/2\). This proves the quadratic exclusion. The metric, its scale factor and the embedding band have already been fixed before any time list or comparison is chosen. Thus the lower result is simultaneous over all the specified time lists.
