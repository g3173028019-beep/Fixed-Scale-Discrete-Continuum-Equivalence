# Independent review of the all-octave theorem NO

[Theorem NO](next_octaves.md) passes the review in the common comparison class of [NR](next_ranks.md). In particular the logarithmic Banach norm, the uniform finite-difference expansion and the conditional probability argument support one fixed density with all sufficiently large dyadic tests. The almost-sure even-sector simplicity and square nonvanishing conclusion uses the full-dimensional laws in the polynomial blocks and is justified independently of the Baire conclusion. The determinant and arithmetic estimates give the indicated exponents.

For a stand-alone version I would state explicitly that the compared steps have the complete cutoffs of NR, or retain an upper gap at one listed step. Boundedness of the observed representatives alone does not supply the stationary tail estimate used in §4. Also the statement at the end of §4 about positive-gap operations concerns the columns transported using the observations. The spectral projections and frequency cutoffs are smooth-side tests on those columns, with no claim that arbitrary spectral projections are finite heat polynomials.

## 1. Logarithmic topology and choice of directions

On the real even degree-\(\le B^2\) space let \(D_B\) denote its dimension. Each degree has dimension \(2\ell+1\), so \(D_B=O(B^4)\). For any vector \(v\) there, Cauchy–Schwarz in the list of degrees gives
\[
             \|v\|_{\log}
                  \le C B e^{\log^2(2+B^2)}\|v\|_{2,\sigma}.
\]
At norm radius \(\epsilon_B=e^{-8\log^2 B}\), this is \(\exp(-4\log^2B+O(\log B))\). It is summable on the dyadic sequence. The entire support of the series can therefore be placed in any prescribed small neighborhood of the initial density, including when one adds the fixed enlargement used in (NO7). For each fixed derivative order the corresponding norm is bounded by \(C_s B^{C_s}\epsilon_B\) on a block, by the rotation estimates of [NM §1](next_metric.md). The log-weighted norm embeds continuously in every such smooth norm, has dense finite even harmonic sums and is separable as a countable \(\ell^1\)-sum of finite-dimensional spaces.

The small ball and phase chart of [NG §2](next_review_gevery.md) can be chosen before any random block. On a common smaller patch, the needed eikonal phases exist with uniformly bounded derivatives of the fixed orders in the proof. The antipodal reflection of that patch is disjoint. For a single packet \(v\) and \(D=A_{\rho_0}/\rho_0\), nonstationary integration gives uniform lower bounds for the norms of \(v\) and \(Dv\). The eikonal equation cancels the quadratic term in \((L_{\rho_0}-k_i^2)Dv\), leaving \(O(B)\) in weighted \(L^2\). Outside the middle half of \(I_i\) the spectral distance is at least \(JB/8\), so the loss there is \(O(1/J)\). Since \(k_i\le5B/4\) uniformly, this choice of \(J\) is independent of \(B\) and the background within the ball. The round truncation is harmless. In fact for any fixed \(s\ge2\) its tail in supremum norm is at most
\[
                 C_s B^{2s}\sum_{\ell>B^2}\ell^{1/2-2s}
                              \le C'_s B^{3-2s}.
\]
The round projection is contractive in the round spectral \(H^2\) norm, and the original single packet has \(H^2\) norm \(O(B^2)\). Thus the normalized truncated direction in (NO6) has the required supremum and \(H^2\) bounds as well as the positive lower test.

## 2. The finite difference on a conditioned block

The exponential groups for \(L_\rho\) and \(L_{\rho'}\) are uniformly bounded on the common round \(L^2\) space for all real times by uniform equivalence of their weighted norms. Their common domain is \(H^2\). Duhamel's identity on that domain gives
\[
 \|(e^{iuL_{\rho'}}-e^{iuL_\rho})a\|_{2,\sigma}
       \le C|u|\|\rho'-\rho\|_\infty\|L_\rho a\|_{2,\sigma}
\]
because \(L_{\rho'}-L_\rho=((\rho-\rho')/\rho')L_\rho\). With \(u=4t/(JB)\) the scalar shift contributes only a phase. Fourier integration against the Schwartz transform of the cutoff proves (NO4), avoiding any estimate on moving sharp projections. On the support of \(G_{\rho'}\) the square root of energy is at least \(B\) for large \(B\), and the energy form is the fixed round Dirichlet form. This proves (NO5).

Here is the expansion with the relevant orders separated. Write \(b=\rho_b,\ b'=b+t w,\ Q_b=|df_b|_{g_0}^2\). The first line has a uniform gap. The difference of the two round eigen-equations, paired with \(f_b\), bounds the eigenvalue difference by \(O(|t|)\), since \(w\) is bounded and the normalizing inner product stays away from zero. The reduced inverse of \(L_0-\lambda_b b\) and normalization then give \(\|f_{b'}-f_b\|_{H^2}=O(|t|)\) in consistent signs. The constants are uniform on the small initial ball. The uniform \(C^2\) bounds imply \(\|Q_{b'}-Q_b\|_{H^1}=O(|t|)\). Expanding the density reciprocal gives
\[
 A_{b'}=A_b+b^{-1}(Q_{b'}-Q_b)-t\,w A_b/b
                                      +O_{L^2}(t^2).
\]
No derivative of the high-frequency direction is needed in the quadratic remainder. The \(H^1\) term after application of \(G_{b'}\) costs \(O(|t|/B)\) by (NO5). Replacing \(G_{b'} A_b\) by \(G_b A_b\) also costs \(O(|t|/B)\) since \(\|L_b A_b\|_{2,\sigma}\) is uniformly bounded. Finally \(\|b-\rho_0\|_\infty+\|b'-\rho_0\|_\infty\le C B^2\epsilon_B\) by the finite polynomial dimension. The variation of \(A_b/b\) in \(L^2\) costs \(O(B^2\epsilon_B)\); the variation of the cutoff on \((A_{\rho_0}/\rho_0)w\) costs \(O(B^3\epsilon_B)\) by (NO4) and the \(O(B^2)\) input norm in \(H^2\). Both are \(o(B^{-2})\) before the outside factor \(t\). This proves (NO7) uniformly for all \(|t|\le2\epsilon_B\), including arbitrarily close pairs on one line.

The important point for the probability argument is that the direct term uses the **same** vector \(G_{\rho_0}((A_{\rho_0}/\rho_0)w)\) for both points of each line segment. The reference \(\rho_0\) includes all blocks except the one being varied. The finite-difference error is proportional to the actual distance between the two points. A remainder merely bounded by a fixed power of the block radius, without this distance factor, would not give the same uniform conclusion for all short segments.

## 3. Conditioning and the almost-sure spectral properties

Condition on every block but the one at \(B\), and fix one packet. Its direction can be chosen separately on each conditioned section. For two bad points \(b,b+t w\), (NO6)–(NO7) imply
\[
        (c_0-C/B)|t|\le 2\epsilon_B B^{-8}.
\]
The bad set in each parallel line thus has one-dimensional measure \(O(\epsilon_B B^{-8})\). Its relative volume in the \(D_B\)-dimensional ball is at most
\[
       C B^{-8}\,
          \frac{\operatorname{vol}(\mathbb B^{D_B-1})}
               {\operatorname{vol}(\mathbb B^{D_B})}
                    \le C' B^{-8}\sqrt{D_B}=O(B^{-6}).
\]
This uses the projected area of the whole ball, without division by short chord lengths near its boundary. The original event is measurable by the continuity of the density sum, simple first line and spectral cutoff on smooth inputs. Since the bound applies to every section, no measurable choice of the witnessing directions is needed. Dependence of the events between scales causes no problem. The sum of the bounds \(O(B^{-5})\) after the packet union is finite on dyadic scales. Borel–Cantelli gives all packets at every sufficiently large octave almost surely.

The product equation has \((L_\rho-2\lambda_f) f_\rho^2=-2A_\rho\). Applying \(G_\rho\), with its weighted norm at most one and support in \(I_i\), bounds \(\|G_\rho A_\rho\|_{2,\sigma}\) by \(C B^2\|\mathbf1_{I_i}(L_\rho)f_\rho^2\|_{2,\rho}\). Conversion from \(\rho\,d\sigma\) to probability volume multiplies the square-projection norm by \((\int\rho\,d\sigma)^{1/2}\), bounded above and below. Thus the simultaneous lower estimates are \(c\epsilon_B B^{-10}>e^{-9\log^2 B}\) eventually, as asserted.

The proof of almost-sure simplicity and square nonvanishing is independent of that probability estimate. On a chart isolating a full finite prefix of the even spectrum, all contour inverses are taken in the even subspace. Multiplicities in the opposite parity are irrelevant. The resolvent \((L_0-z\rho)^{-1}\rho\) varies real analytically there by the inverse series on \(H^2\to L^2\). The spectral projection and \(L_\rho^a\Pi\) for every fixed finite \(a\) follow by the same contour with the factor \(z^a\). The simple odd first eigenvector has a local analytic choice of sign and normalization. Its square is independent of sign. The Gram determinant of the \(k\) specified columns in the weighted space is analytic in the density and nonzero exactly when the \(k\) eigenvalues of the even cluster are simple and each square coefficient is nonzero.

The polynomial variation proof of NM §1 applies directly in the logarithmic Banach space. Polynomial directions are dense both in that space and in even \(L^2\), and the reduced-equation estimates for nonvanishing use \(L^2\) bounds on those directions. This provides density of the nonzero determinant in each chart. At a zero, choose a good nearby density and approximate its displacement by a finite even polynomial while retaining the nonzero value. The segment can be taken inside a convex subchart. Analyticity then gives a finite directional derivative nonzero at the zero, and that same derivative remains nonzero in some neighborhood. Second countability gives a countable cover by such neighborhoods with fixed witnessing directions. In each, some dyadic block contains that direction, regardless of how small its positive radius is. Conditional on the other blocks, any zero on a parallel line in the neighborhood is isolated by the nonzero derivative. These sections are countable and have length zero, giving conditional probability zero. Countably many neighborhoods, charts and prefix lengths suffice. The argument proves an actual probability-one statement; it does not infer one from residuality.

## 4. Conditioning of the input heat columns

The ratio of normalized determinants used here follows from the recursion in [JI §1](five_joint_filters.md), although the numerical scales in the lemma's headline differ. For \(x_j=-s_j,\ y_i=\mu_i\), the cofactor ratio \(D_{k-1}(x_{\rm del},y_{\rm del})/D_k(x,y)\) is at most \(\exp(C T B^2)\). Indeed the omitted \(x\) multiplies a value of size \(O(B^2)\) in the interlacing integral. The \(\ell^1\) distance of every interlacing list from the chosen omitted-\(y\) list is at most the full range \(O(B^2)\), with Lipschitz cost \(O(T)\) on the logarithm of \(D_{k-1}\). The interlacing density integrates to one. This cost has no additional factor of \(k\).

Restoring the two Vandermonde products contributes at most
\[
                  (k-1)!(cB e^{-C T^{a+1}})^{1-k}.
\]
Its positive log is \(O(k\log k+kT^{a+1})=O(TB^2)\) because \(k\asymp B\asymp T^a\). Coefficient sizes \(c B^{-1}e^{-9\log^2 B}\), the matrix dimension and the conversion to coefficient one-norm all fit that budget. Hence the \(k\) chosen input columns are independent, with the stated one-norm inverse bound. Positive compositions transport the exposing pair \((f\otimes h)(1\otimes h)\), costing at most \(e^{\lambda_f\max_j s_j}\) to remove the first factor heat. The second-factor tail gains \(e^{-cB^4}\) because the sums are nonempty and the least listed time is strictly positive.

At \(D=\lceil C_2 T B^2\rceil\), the stationary tail beats the atomic input cost by taking one sufficiently large fixed \(C_2\). For dyadic \(Q\asymp B^{4r+6}\), the high packet gaps dominate \(B^4\), their number dominates \(D^r\), and \(\log^2 Q=o(D)\). The hypotheses of [NG §6](next_review_gevery.md) hold simultaneously. Its ordered-window argument gives \(k\binom{D+r}{r}\) independent translates. Since \(D\asymp B^{2+1/a}\), this yields (NO9) with gain \(a/(2a+1)\).

## 5. Arithmetic and quantifiers

With integer coefficients in \([1,T]\) on \(a\) rationally independent times, there are \(T^a\ge k\) available sums of size \(O(T)\). Their differences are exactly within the stated linear-form hypothesis. For algebraic times independent over \(\mathbb Q\), clear the denominators of the finitely many times by one fixed integer in their common number field. Every nonzero integer combination is then a nonzero algebraic integer with all conjugates \(O(T)\). Its norm gives a polynomial lower bound, sufficient for (NO3). A pair of finite irrationality exponent gives the corresponding polynomial lower bound directly.

For an arbitrary positive irrational ratio the reduced approximants with \(|\xi-p/q|\le q^{-2}\) have unbounded denominators. Choosing the largest dyadic \(B\le q^2/16\) gives \(q^2/32<B\le q^2/16\) and \(T=\lceil\sqrt B\rceil\). A nonzero second coefficient of a difference has absolute value below \(q/2\) for large \(q\), so its product with \(p\) is nonzero modulo \(q\). The approximation error is at most \(1/(2q)\), leaving at least \(t_1/(2q)\) after restoring the first time. A zero second coefficient gives the stronger bound \(t_1\). This proves the unconditional two-time subsequence result without a bounded-ratio assertion for successive approximants. For (NO1) and (NO3) all sufficiently large dyadic \(B\)'s are available, and the corresponding radii have bounded successive ratios, so ordinary monotonicity yields the all-large-radius lower bounds.

The random density and fixed relative rescaling are chosen before any list. All list-dependent arguments are deterministic after the simultaneous dyadic property is known. The narrower dyadic windows fit inside the (NM2) windows eventually since the former gaps are \(O(B)\), the latter widths are of order \(B^{11/6}\), and the swept energy range extends past \(1.4 B^2\). Hence the integer minimum and band assertions from NR persist for the same product.
