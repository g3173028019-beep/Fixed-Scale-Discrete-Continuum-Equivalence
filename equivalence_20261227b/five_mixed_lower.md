# Rational rank of the step times and a strict five-insertion obstruction

## 1. Results and protocol

Fix a closed connected smooth probability-volume manifold \(Y\), positive Laplacian \(L\), and a finite list \(\mathcal T\subset(0,\infty)\) of heat times of rational rank
\[
                       r=\dim_{\mathbb Q}\operatorname{span}_{\mathbb Q}\mathcal T .
\]
A common comparison means the same sites with positive probability masses, the same observed identification, and a reversible stochastic step \(P_t\) for each time \(t\). Every gap is a nonempty composition in this list, and all records through the indicated number of insertions are required. No commutation or semigroup law on unobserved vectors is assumed. A support ball \(B_R(x)\) uses the union of the graphs of the allowed steps.

**Theorem FM.** On a residual set of smooth metrics on any given closed connected manifold of dimension \(d\ge2\), the following hold simultaneously for all finite lists \(\mathcal T\) and all normalized real eigenfunctions \(f\) at positive energy. The residual assertion also holds in a fixed conformal class on a surface. Assume a common normalized atomic eigenprobe \(g\) with \(P_tg=e^{-t\lambda(f)}g\) and a spectral gap \(\sup\sigma(P_{t'}|_{1^\perp})<1\) for at least one step \(t'\).

* Through four insertions, if \(g\in L^{4+\varepsilon}\) for some \(\varepsilon>0\), then the support balls cannot satisfy \(|B_R(x_0)|=O((1+R)^s)\) for any \(s<r\).
* Through five insertions, if \(g\in L^{6+\varepsilon}\), then even \(|B_R(x_0)|=O((1+R)^r)\) is impossible.

Here \(x_0\) is any one fixed center. On a positively separated subset of \(\mathbb R^n\) with bounded jumps the respective lower bounds are \(n\ge r\) and \(n\ge r+1\). Both apply to every nontrivial complete-band comparison with bounded representatives, since the whole cutoff enforces a spectral gap and includes such a probe. The conclusions use neither a common point correspondence nor a limiting mesh. External time parameters need not obey a Diophantine condition.

For \(r=1\) the bounds are sharp, including for any commensurable finite list. Choose \(t_*>0\) with \(t/t_*\) a positive integer for each listed step. Use [CF](../dimensions_20261227/curvature_four.md) on a line or [FP](five_max_plane.md) on a plane at \(t_*\), and take the respective positive integer powers of their single step. Their matrices are positive semidefinite, so the cutoff is preserved by powering. Mixed observations reduce to the original integer-wait observations. The four-insertion comparison below critical dimension has the separate exact criterion [FTS](five_mixed_four.md).

The proof of the strict five-insertion obstruction has two new ingredients. At the critical growth exponent a bounded number of rows generate all rows of a large ball by rational functions of the selected heat steps, with quantitatively bounded degrees. This is a *local* assertion with scale-dependent generators and possible exceptional energies. The direction of the resulting cofactor vector has bounded total variation polynomial in the radius, even for arbitrarily close exponential rates. A relative spectral-window estimate then rules out the associated approximate dependence.

## 2. Reached vectors from mixed observations

Write \(K_t=e^{-tL}\). Choose any base time \(t_0\in\mathcal T\), and put
\[
               H=\overline{\operatorname{span}}\{K_{t_0}^j f^2:j\ge1\}.
\]
This subspace is the orthogonal sum of the lines spanned by the nonzero \(\Pi_\lambda f^2\), for the energy projections \(\Pi_\lambda\). Indeed positive-power moments determine the spectral coefficients away from multiplier zero by polynomial approximation, and heat has no mass at zero. In particular \(f^2\in H\) and \(H\) reduces every heat operator.

Take four-letter words with first and last gaps \(t_0\). Reversibility and the eigenprobe identities remove these two gaps at cost of a known scalar factor. Thus the Gram matrices of all vectors \(K_{s_1}\cdots K_{s_j}f^2\), \(j\ge1\), match those of \(P_{s_1}\cdots P_{s_j}g^2\). The central gap uses the reversed first list followed by the second list. This yields an isometry \(U:H\to L^2(\pi)\) with
\[
 P_tU=UK_t,\qquad U K_t f^2=P_t g^2,\qquad U^*g^2=f^2 .          \tag{M1}
\]
The last equality follows by taking \(U^*\) in the second and using injectivity on \(H\). At order five, when \(H=L^2(Y)\), the same pairing across the middle multiplication gives
\[
                   U^*(g P_{t_0}^{\,j}g^2)=f K_{t_0}^{\,j}f^2
                        \qquad(j\ge1).                           \tag{M2}
\]
This uses only the dense pair span for testing. No equality of norms of the multiplied vectors is inferred. The \(L^{6+\varepsilon}\) hypothesis gives \(gP_{t_0}^{\,j}g^2\in L^{2+\varepsilon/3}\) by Hölder and the Markov contraction inequality.

Write \(e_x=\mathbf1_x/\sqrt{\pi_x}\), \(h_x=U^*e_x\), and \(E_R=\operatorname{span}\{h_x:x\in B_R(x_0)\}\). By (M1),
\[
                     K_t E_R\subset E_{R+1}.                     \tag{M3}
\]
Infinite balls already violate the asserted growth. If \(P_{t'}\) has an upper gap, the lazy operator \(D=(I+P_{t'})/2\) has norm \(\delta<1\) on \(1^\perp\). Since \(D^R(\mathbf1_{x_0}/\pi_{x_0})\) is supported in the ball,
\[
         \pi(B_R(x_0)^c)\le\delta^{2R}/\pi_{x_0}.
\]
Consequently the projection \(y_R=U^*\mathbf1_{B_R} a\in E_R\) of any fixed \(a\in L^{2+\epsilon'}(\pi)\), \(\epsilon'>0\), approximates \(y=U^*a\) in norm with error \(O_a(e^{-c_a R})\). We apply this to \(g^2\) at order four and to finitely many of the vectors of (M2) at order five.

## 3. The lower exponent at order four

Take \(r\) rationally independent times \(t_1,\ldots,t_r\) from the list and let \(X=(K_{t_1},\ldots,K_{t_r})\). Denote by \(D_R=\binom{R+r}{r}\) the number of monomials of total degree at most \(R\). They give \(D_R\) distinct real times on applying them to a vector. On a vector supported on \(m\) distinct energies, possibly infinitely many, the rank of these translates equals \(\min(m,D_R)\). Indeed a nonzero linear combination of \(J\) real exponentials with different rates has at most \(J-1\) distinct real zeros, by factoring out one exponential and using Rolle's theorem inductively. This gives full rank on any square submatrix indexed by distinct energies and times.

Suppose the ball growth at \(x_0\) has exponent \(s<r\). For large \(R\) every \(v\in E_R\) has fewer than \(D_R\) distinct energies, since its monomial translates of degree through \(R\) are in \(E_{2R}\), of dimension \(O(R^s)\). In fact its support size is at most \(\dim E_{2R}\). The **union** of the supports of all vectors of \(E_R\) obeys the same bound, by taking a generic linear combination of a finite basis. In particular (M1) gives an approximation to \(f^2\) by \(O(R^s)\) energies with error \(O(e^{-cR})\).

This contradicts [FW](five_lower_windows.md) with \(v=f\), \(\omega_N=\log N\), and \(R=\lceil(\log N)^3\rceil\). Among \(\lfloor N^\alpha\rfloor\) disjoint windows at least one contains no approximating energy, yet has norm greater than \(e^{-(\log N)^2}\) for infinitely many \(N\). This proves the first assertion. The second assertion needs a sharper consequence of FW.

## 4. Relative windows for heat translates of the square

Use the parameters and the metric perturbation in [FW, Sections 2–5](five_lower_windows.md). For any fixed \(\ell\ge1\), a compact time interval \(J\subset(0,\infty)\), and a normalized positive-index eigenfunction \(f\), define
\[
 y_j(t)=f e^{-jtL} f^2\quad(1\le j\le\ell),\qquad
 Y_{h,N}(t):a\longmapsto
            \mathbf1_{I_{h,N}}(L)\sum_{j=1}^{\ell} a_j y_j(t).
\]
Let \(\sigma_{\min}\) be the least singular value on the full coefficient space \(\mathbb R^\ell\).

**Lemma FM1.** Residually, for arbitrarily large integers \(N\), there are at least \(m_N/2\) of the disjoint windows of FW, \(m_N=\lfloor N^\alpha\rfloor\), such that, for every \(t\in J\), on each of those windows
\[
 \sigma_{\min}(Y_{h,N}(t))> e^{-(\log N)^2},\qquad
         \|Y_{h,N}(t)\|<(\log N)\,\sigma_{\min}(Y_{h,N}(t)).      \tag{M4}
\]
The same statement holds in a given conformal class on a surface. The countably many assertions for positive indices, \(\ell\), and \(J=[1/k,k]\) hold on one residual set.

**Proof.** For openness one may choose smaller closed intervals with endpoints off the spectrum inside the windows and require both strict inequalities on these smaller intervals, uniformly on the compact parameter set. For the final use these chosen intervals themselves suffice. To obtain the stated version with the original windows, also require the endpoints of the original finite list to avoid the spectrum. This condition can be obtained at the end of the density argument by a small uniform rescaling after finding interior lower bounds, as detailed below.

For density, at the base metric take the same tests and finite number of boxes as in FW, uniformly in \(t\in J\) and all unit coefficient vectors. Use its \(m>d/2+6\), \(\epsilon=N^{-m+1/2}\), \(\gamma=1/(12d)\), \(\alpha=\gamma/2\). The proof of FW gives the quantitative bound
\[
       \sigma_{\min}(Y_{h,N}(t))\ \ge\ c_0\epsilon N^{-2-\gamma d/2}
                     =c_0 b_N                                  \tag{M5}
\]
on **every** window for the perturbed metric \(g_N\). The constant \(c_0>0\) is independent of \(N,h,t\). It suffices to bound the total squared size of these windows by \(C m_N b_N^2\), uniformly even after taking the time supremum in each window.

Indeed use the product identity in FW for \(H=f_N v_N\), \(v_N=e^{-jtL_N}f_N^2\), and split
\[
 \begin{split}
 L_N H&=A_N+E_N,\\
 A_N&=(L_N f_N)v_N+f_N L_N v_N-2g^{-1}:(df_N\odot dv_N),\\
 E_N&=-2(g_N^{-1}-g^{-1}):(df_N\odot dv_N).
 \end{split}
\]
Here \(g\) is the fixed base metric. The functions \(A_N\) are uniformly bounded in \(H^m\) by (FW2) and Sobolev multiplication, since the differentiated factors have \(H^m\) bounds. Hence \(\|L_N^{m/2} A_N\|_2\le C\), by composing the differential expressions, and using the energy form for an odd last derivative as in (FW6). This uses coefficients only through order \(m-1\), which are uniformly bounded. The high projection of \(A_N\) above \(N^2/2\) is thus \(O(N^{-m})\). The error \(E_N\) is \(O(\epsilon)\) pointwise and supported on a union of volume \(O(m_N N^{-\gamma d})\), since the number of boxes is fixed. The identical estimates hold for the time derivative, replacing \(v_N\) by \(-j L_N v_N\) with integer \(j\), because all the needed heat powers and elliptic bounds are uniform away from time zero. On dividing by energies at least \(N^2/2\), we obtain
\[
 \sup_{t\in J}
 \sum_{j=1}^\ell\|\mathbf1_{[N^2/2,\infty)}(L_N)
                    \partial_t^a y_j(t)\|^2
       \le C N^{-4}\big(N^{-2m}+\epsilon^2 m_N N^{-\gamma d}\big)
       \le C' m_N b_N^2,\qquad a=0,1.                            \tag{M6}
\]
The symbols \(y_j\) here refer to \(g_N\). The last inequality uses \(1-\gamma d>0\).

Apply the one-dimensional \(H^1(J)\) supremum estimate to each projected vector, then sum over disjoint windows and over \(j\). Formula (M6) gives
\[
              \sum_h\sup_{t\in J}\|Y_{h,N}(t)\|^2\le C''m_N b_N^2.
\]
For a singleton \(J\) simply omit the derivative and use (M6) directly. More than half the windows have supremum at most \(2\sqrt{C''} b_N\), so (M4) follows strictly from (M5) at large \(N\).

To arrange nonresonant endpoints, first retain compact inner spectral subintervals carrying (M5) at \(g_N\), which is possible since each window sees finitely many levels. Scale \(g_N\) by a constant arbitrarily close to one, avoiding the prescribed window endpoints. The retained lower bounds remain at least \(c_0 b_N/2\) for all \(t\in J\) by finite spectral continuity and compactness. The upper estimate (M6) still holds with a fixed factor because a constant rescaling just rescales heat times and energies, and the estimates above are valid on a slightly larger compact time interval and above any fixed positive multiple of \(N^2\). Normalized volume is unchanged. This proves density with the endpoint condition and gives openness by spectral continuity of the entire finite windows. The residual conclusion follows by countable intersection as in FW. \(\square\)

## 5. Finite-scale rational dependence of the rows

Suppose now that \(|B_R(x_0)|\le C(1+R)^r\). Retain \(E_R\), the independent times and \(X\) of Section 3. From the rows in \(B_R(x_0)\) select a maximal list \(v_1,\ldots,v_b\) whose collective translates \(X^\alpha v_a\), \(|\alpha|\le R\), are linearly independent. The number \(b\) may depend on \(R\), but
\[
                   bD_R\le\dim E_{2R}\le C(1+2R)^r
\]
gives an absolute bound \(b\le b_*\) for this model, independently of \(R\). No countable-module freeness is being assumed. For every unselected row \(h_x\) there is a nonzero polynomial \(d_x\) of degree at most \(R\), and polynomials \(N_{xa}\) of degrees at most \(R\), such that
\[
                   d_x(X)h_x=\sum_{a=1}^b N_{xa}(X)v_a .
\]
Indeed dependence on adding the row must have a nonzero coefficient polynomial on that row. For a selected row the same relation holds with \(d_x=1\). This also covers \(b=0\). Form the nonzero product \(D=\prod_x d_x\) over the ball. For any list of \(\ell=b_*+1\) vectors \(y_{j,R}\in E_R\) we obtain
\[
                D(X)y_{j,R}=\sum_{a=1}^b H_{ja}(X) v_a,          \tag{M7}
\]
with all degrees at most \(C'(1+R)^{r+1}\). All coefficients are real.

For a polynomial \(p\) use \(p[\lambda]=p(e^{-t_1\lambda},\ldots,e^{-t_r\lambda})\). This substitution is injective because the monomial rates are distinct. A nonzero polynomial of degree bounded by any fixed power of \(1+R\) has at most polynomially many distinct real zeros after substitution, by the same exponential interpolation argument as in Section 3. This estimate does not require lower bounds on differences between the rates.

Take a maximal nonzero minor of \(H\) over the polynomial ring, of size \(s\le b<\ell\). If \(s=0\) take the first coordinate vector \(c\). Otherwise adjoin one further row to those in the minor, keep the same \(s\) columns and take their signed vector of \(s\)-row minors, extended by zero on the other rows. This produces a nonzero polynomial vector \(c\) with \(c^{\mathsf T}H=0\) identically, by the vanishing of all minors of size \(s+1\). Consequently, outside at most polynomially many exceptional energies where \(D[\lambda]=0\) or \(c[\lambda]=0\), the unit vector
\[
                   u(\lambda)=c[\lambda]/\|c[\lambda]\|
\]
satisfies
\[
                       \sum_{j=1}^\ell u_j(\lambda)
                                      \Pi_\lambda y_{j,R}=0 .     \tag{M8}
\]

The total variation of this vector over the real line, summing the variations on the complementary intervals, is bounded by a fixed polynomial in \(1+R\). To see this write \(C_j=c_j[\lambda]\), \(S=\sum C_j^2\). Each derivative has numerator \(2C'_j S-C_j S'\) over \(2 S^{3/2}\). Differentiating an exponential polynomial preserves its rates and degree bound. Each nonidentically zero numerator has polynomially many zeros, by the total degree estimate and fixed number \(r\) of variables. Thus on polynomially many intervals each coordinate is monotone or constant. Its range is in \([-1,1]\), giving total variation at most twice the interval count per coordinate. Summing the coordinate variations bounds Euclidean variation. In fact the number of exceptions and this total variation are \(O((1+R)^{r(r+1)})\), since all polynomial degrees in this argument are \(O((1+R)^{r+1})\) with fixed \(r,\ell\). Importantly the estimates hold for arbitrary coefficient sizes and conditioning of the rows.

## 6. Exclusion at the critical exponent

Take the residual sets of [EC](../dimensions_20261227/generic_cyclicity.md) and Lemma FM1 for every finite list length and every compact time range \([1/k,k]\). The square is cyclic, so (M2) applies. For the length \(\ell=b_*+1\) of Section 5 and the chosen base time \(t_0\), use
\[
       a_j=g P_{t_0}^{\,j}g^2,\qquad y_j=f K_{t_0}^{\,j} f^2,\qquad
       y_{j,R}=U^*\mathbf1_{B_R}a_j.
\]
Then \(\|y_j-y_{j,R}\|\le C'e^{-c'R}\) with constants for the fixed finite list by Section 2. For the arbitrarily large \(N\) supplied by FM1 put \(R=\lceil(\log N)^3\rceil\). The exceptional energies and total variation of Section 5 are bounded by powers of \(\log N\). The number of windows in (M4) grows as a positive power of \(N\). Hence one such window \(I\) avoids every exception and has oscillation of \(u\) at most \(\delta_N=(\log N)^{-2}\). For example, the number of disjoint intervals of oscillation greater than \(\delta_N\) avoiding the exceptions is at most the total variation divided by \(\delta_N\).

Fix one unit vector \(u_0=u(\lambda_0)\) in that window. Let \(Y\) be the map with columns \(\mathbf1_I(L)y_j\), and \(Y_R\) the corresponding map for \(y_{j,R}\). Subtract (M8) separately on each energy and use orthogonality. We obtain
\[
 \|Y_R u_0\|\le\delta_N\|Y_R\|_{\rm HS},\qquad
 \sigma_{\min}(Y)\le\delta_N\sqrt\ell\,\|Y\|+C''e^{-c'R}.
\]
By (M4) the first term on the right is at most \(\sqrt\ell\,(\log N)^{-1}\sigma_{\min}(Y)\). The second is \(o(\sigma_{\min}(Y))\). This is impossible. The estimates used no arithmetic assumptions on the times except rational independence of the selected \(r\) times. All residual sets were chosen independently of the comparison and of its time list. This proves FM. \(\square\)

The relative-window argument also gives a different proof of the one-step line obstruction. In that case the incidence of a bounded set of polynomial row generators follows solely from linear ball growth. No fixed bound on separator sizes is required. The proof controls a polynomial number of exceptional levels at each radius, and uses exponentially small truncation error from the stationary gap. Neither a global rational basis of atomic rows nor fixed locations of their large coefficients have been used.
