# A fixed product with a quantitative test in every large octave

A single smooth metric on the product of spheres can be chosen to have many visible square coefficients in every sufficiently large dyadic octave on the surface. There is no appeal to a typical spacing of Laplace eigenvalues. This makes the lower volume tests independent of the choice of good rational approximants to the times.

## 1. Main conclusions

Use the two identical conformal densities up to constant scaling, full cutoff 5 and the point-embedding band of [NR](next_ranks.md). The density can be chosen with finite norm \(\sum_\ell e^{\log^2(2+\ell)}\|P_\ell\rho\|_2\) on the sphere. Let \(r\ge1\) be the rational rank of an arbitrary nonempty finite list.

**Theorem NO.** There is a single such product with the conclusions of NR, for which every comparison through five with the hypotheses of NR, and every site \(o\), satisfy
\[
                   |B_D(o)|\ge c D^{r+1/3}
                         \quad\text{for all sufficiently large }D .    \tag{NO1}
\]
If \(r\ge2\), along arbitrarily large \(D\) one also has
\[
                            |B_D(o)|\ge c' D^{r+2/5}.           \tag{NO2}
\]
The radii for the latter may depend on two independent times. When the list contains an independent pair with an irrational ratio of finite irrationality exponent, (NO2) holds at **every** sufficiently large radius. More generally if there are \(a\) independent times such that the nonzero integer linear forms in these \(a\) times with coefficients of size at most \(T\) have absolute values at least \(e^{-C T^{a+1}}\) for every large integer \(T\), then
\[
                   |B_D(o)|\ge c''D^{\,r+a/(2a+1)}
                         \quad\text{for all sufficiently large }D .   \tag{NO3}
\]
In particular this applies with \(a=r\) for rationally independent algebraic times, by the elementary number field norm bound. Constants are permitted to depend on the comparison and list. The full cutoff gives the upper spectral gap at a listed step used in the stationary tail estimate. The proof does not imply optimality of the fractional exponents. It still gives the exact integer \(r+1\) independently of the arithmetic of the list. There is no single uniform jump bound over different lists in this assertion.

## 2. A perturbation in one packet

Use the small fixed ball of even conformal densities in [NG §2](next_review_gevery.md). Let \(B\) denote a large dyadic integer, \(J\) a sufficiently large fixed integer, \(k_i=B+Ji\), \(1\le i\le m_B=\lfloor B/(4J)\rfloor\) and \(I_i=(k_i^2-JB/4,k_i^2+JB/4)\). Denote by \(L_\rho=\rho^{-1} L_0\) the surface Laplacian and \(A_\rho=|df_\rho|^2_{\rho g_0}\), with \(f_\rho\) the real first positive eigenfunction for unnormalized round weight \(\rho\,d\sigma\). All densities have uniform lower and upper bounds, uniformly isolated first line, uniform bounds on every fixed smooth norm and a common patch on which \(A_\rho\) has a positive lower bound. The small ball is fixed before the construction.

Take a real cutoff \(0\le\psi\le1\), smooth, supported in \((-1,1)\), equal to one on \([-1/2,1/2]\). Write
\[
             G_\rho=\psi\left(\frac{L_\rho-k_i^2}{JB/4}\right).
\]
It acts on functions in the same ambient coordinates, with operator norm uniformly bounded in round \(L^2\) by equivalence of norms. We give two estimates on this operator to avoid requiring small unperturbed spectral coefficients relative to the perturbation amplitude.

For densities \(\rho,\rho'\) in the ball and any smooth \(a\), one has
\[
         \|(G_{\rho'}-G_\rho)a\|_{2,\sigma}
               \le C B^{-1}\|\rho'-\rho\|_\infty\|L_\rho a\|_{2,\sigma}.
                                                                  \tag{NO4}
\]
Indeed write \(\psi\) by Fourier inversion. For the two exponential groups at argument \(t/(JB/4)\), differentiate the mixed product in its intermediate time on the common domain \(H^2\). Their norms on round \(L^2\) are uniformly bounded for all times, and \(L_{\rho'}-L_\rho=((\rho-\rho')/\rho') L_\rho\). The group for \(L_\rho\) commutes with that last \(L_\rho\). Integration over the time segment and then against \(|\widehat\psi(t)|\) gives the estimate since \(\int |t\widehat\psi(t)|\,dt<\infty\). The scalar energy shift has modulus one in this calculation. Also
\[
                         \|G_{\rho'}a\|_{2,\sigma}\le C B^{-1}\|a\|_{H^1},
                                                                  \tag{NO5}
\]
by the energy form, the spectral support and the uniform weight bounds.

For each background \(\rho_0\) and \(i\), choose a round \(L^2\) unit direction \(w\) in the even polynomials through degree \(B^2\), with \(\|w\|_\infty\le C\), such that
\[
                  \|G_{\rho_0} ((A_{\rho_0}/\rho_0)w)\|_{2,\sigma}
                          \ge c_0>0,\qquad \|w\|_{H^2}\le C B^2 .
                                                                  \tag{NO6}
\]
Use the normalized truncation of just one packet \(\chi\cos(k_i\phi)\) plus its antipodal reflection from NG. The phase has unit gradient for \(\rho_0 g_0\) on the patch, with uniform derivatives. The packet and its product with \(A_{\rho_0}/\rho_0\) have \(L^2\) norms bounded below by nonstationary integration of the double frequency. The \(L^2\) norm of \(L_{\rho_0}-k_i^2\) applied to the latter product is at most \(C B\) by the product rule. Its portion outside the middle half of \(I_i\) is at most \(C/J\) by spectral calculus. Choose \(J\) large before \(B\). The degree cutoff error is \(o(1)\) even in supremum by the projection estimate (NG4) applied to one packet. The \(H^2\) bound follows from differentiating twice before the round projection. This proves (NO6).

Put \(\epsilon_B=e^{-8\log^2 B}\). Take \(\rho_b=\rho_0+h\), with \(h\) any even polynomial of degree at most \(B^2\) and round \(L^2\) norm at most \(\epsilon_B\). Then for all \(|t|\le 2\epsilon_B\) with the densities in the ball and \(\rho'=\rho_b+t w\),
\[
 G_{\rho'}A_{\rho'}
  =G_{\rho_b}A_{\rho_b}-t G_{\rho_0}((A_{\rho_0}/\rho_0)w)
                                  +O_{L^2(d\sigma)}(|t|/B).
                                                                  \tag{NO7}
\]
Here all error constants are uniform. To verify this, the isolated eigenfunction variation as in (NG8) gives \(\|f_{\rho'}-f_{\rho_b}\|_{H^2}=O(|t|)\), choosing signs consistently. In fixed coordinates the squared gradients consequently differ by \(O(|t|)\) in \(H^1\) using the uniform \(C^2\) bounds. Expanding the factor \(1/\rho'\) contributes the displayed direct term with \(\rho_b\) in place of \(\rho_0\). The product errors have \(L^2\) norm \(O(t^2)\), and (NO5) on the gradient variation gains \(B^{-1}\). Replacing \(G_{\rho'} A_{\rho_b}\) by \(G_{\rho_b} A_{\rho_b}\) costs \(O(|t|/B)\) by (NO4). Finally in the direct term all variations from \(\rho_0\) cost \(O(B^{-2})\) before multiplication by \(t\). Indeed all fixed smooth norms of \(h,t w\) are smaller than every inverse polynomial in \(B\), by their degree and round norms. The variation of \(A/\rho\) in \(L^2\) follows already from the \(H^2\) eigenfunction bound, and the variation of \(G\) uses (NO4) on an \(H^2\) input of size \(O(B^2)\). These arguments also prove (NO7) for two points on one line in the ball of perturbations by taking the first as \(\rho_b\) and their signed difference as \(t w\).

## 3. One random choice good at all sufficiently large dyadic scales

Start from a fixed density in the interior of the ball, for instance a polynomial. At every dyadic \(B\ge B_0\), add an independent random element of the closed round \(L^2\) ball of radius \(\epsilon_B\) in the real even polynomials of degree at most \(B^2\), with normalized ordinary Euclidean volume. The series converges absolutely in the logarithmically weighted space because each term there has norm at most
\[
                  C B e^{\log^2(2+B^2)}\epsilon_B .
\]
Take \(B_0\) large enough that the entire support, and a small enlargement for (NO7), lie in the fixed ball. Write \(\rho\) for the sum including the starting density. Condition on all terms except the one at \(B\). Their sum is \(\rho_0\) above. For each \(i\) choose \(w\) from (NO6) for this background alone. On every line parallel to \(w\) in the remaining ball the set where
\[
                     \|G_\rho A_\rho\|_{2,\sigma}<\epsilon_B B^{-8}
\]
has diameter \(O(\epsilon_B B^{-8})\) by (NO6)–(NO7) applied between two bad points. The conditional probability of that failure is \(O(B^{-6})\). Indeed the dimension is \(O(B^4)\), and the quotient of volumes of a unit ball in dimension one less and the full unit ball is \(O(\sqrt{\dim})\), by integrating the central slices of width \(1/\sqrt{\dim}\). Fubini on parallel lines proves the assertion. The bound is uniform in the conditioning and uses no random choice of the direction itself.

There are \(O(B)\) packets. The sum of these failure probabilities over all large dyadic scales and packets is finite, so with probability one every sufficiently large dyadic scale succeeds in all its packets. Since \(G_\rho\) is supported on \(I_i\), the identity
\((L_\rho-2\lambda_f)f_\rho^2=-2A_\rho\) gives, returning to probability normalization,
\[
                 \|\mathbf1_{I_i}(L_\rho)f_\rho^2\|_2
                      \ge c\epsilon_B B^{-10}> e^{-9\log^2 B}
                                                              \tag{NO8}
\]
for every such \(B,i\). This argument permits the pre-existing square coefficients to be arbitrarily large or small. It is a finite-difference estimate, not a derivative estimate at an unperturbed analytic background only.

We justify that the simplicity and nonvanishing tests of NM §1 also hold almost surely for this law. In a neighborhood of any fixed density choose an energy above a desired finite even prefix and off its spectrum. The even spectral subspace below this energy has constant finite dimension there. In a ball about the density use analytic spectral projection onto a finite initial basis and Gram–Schmidt for a real analytic orthonormal frame in the varying weighted inner product. Analyticity along finite polynomial perturbations follows from the resolvent inverse series on a fixed contour for the generalized operator \(L_0-z\rho\), followed by the finite projection operations, including the simple odd first line. On this even subspace take the determinant of the coordinates of
\[
                  \Pi f_\rho^2,\ \ L_\rho\Pi f_\rho^2,\ \ldots,\
                                L_\rho^{k-1}\Pi f_\rho^2 ,
\]
where \(k\) is the subspace dimension. Its nonvanishing is exactly simplicity and square nonvanishing there by the ordinary Vandermonde identity. Equivalently one may use the Gram determinant, which avoids a choice of frame. The nonvanishing condition is dense on this neighborhood by the polynomial perturbations of NM §1 and [the smooth review](next_review_metric.md).

At any zero, a small perturbation by a finite even polynomial makes the determinant nonzero, by density, continuity and polynomial approximation. The line segment may be taken inside the neighborhood. Some finite-order directional derivative at the zero along that polynomial is therefore nonzero, by one-variable analyticity. It stays nonzero on a smaller open neighborhood by continuity of the contour formulas. The weighted space is separable and metrizable, so these neighborhoods admit a countable subcover of the zero set. For each neighborhood choose a single random degree block large enough to contain the witnessing polynomial. Condition on all other blocks and integrate on lines in this direction in the chosen block. On each line the zeros inside the neighborhood are isolated, hence have length zero. The conditional probability of the exceptional set there is zero. A countable cover by the original energy charts and a countable union over prefixes prove the assertion. This step uses full-dimensional absolutely continuous laws in the finite blocks. A Baire assertion alone would not have justified it.

Choose a single realization satisfying both families of tests. Use it on both spheres and choose the relative scaling off all sum resonances as in NR. These choices are made before the list. The proof uses random parameters only to prove existence of one deterministic smooth metric. No random perturbation is part of the comparison.

## 4. Quantitative use of several input times

On the second surface choose one even line \(\mu_i\) from each of the \(m_B\) windows of (NO8), with first-square coefficient of modulus at least \(cB^{-1}e^{-9\log^2 B}\), by Weyl counting. The fixed rescaling changes only the constants. These energies are \(O(B^2)\) and separated by at least \(c B\).

Let \(k=m_B\), and choose \(k\) positive sums of listed times \(s_j\le C T\) with separation at least \(e^{-C T^{a+1}}\), where \(T\asymp B^{1/a}\), using a positive integer \(a\le r\). Assume such sums for the moment. Put
\[
                W_B=\operatorname{span}\{e^{-s_j L_2}h^2\},
\]
where \(h\) is the first odd eigenfunction on the second sphere. The \(k\) columns have least singular value at least \(\exp(-C T B^2)\). Indeed project onto the chosen lines and use the normalized determinant comparison from [JI](five_joint_filters.md). Its cofactor bound for arbitrary ranges costs at most \(\exp(C T B^2)\) for the normalized determinant ratio, as the interlacing displacement sum is at most the whole energy range. Restoring the Vandermonde factors costs at most
\[
              (k-1)!\,\big(cB\,e^{-C T^{a+1}}\big)^{1-k}
                            \le \exp(C' T B^2).
\]
Here \(k\asymp B\asymp T^a\), and the losses on the square coefficients and matrix size are smaller. By converting to the coefficient one-norm, any unit vector of \(W_B\) can thus be formed at cost at most \(e^{C''T B^2}\). The mixed pair identity for \((f\otimes h)(1\otimes h)\), as in (NG10), gives
\[
 \|U|_{f\otimes W_B}\|_{2\to\infty}\le e^{C_1 T B^2},\qquad
  \|\mathbf1_{(B^4,\infty)}(L_2)|_{W_B}\| \le e^{-c B^4+C_1 T B^2}.
\]
The smallest positive time is bounded below by the least listed time. The restrictions just used are on an actual subspace of dimension \(k\), not on individual high eigenvectors with uncontrolled extraction constants.

Take \(D=\lceil C_2 T B^2\rceil\), where \(C_2\) is a sufficiently large model-dependent constant to absorb the stationary tail loss. Take a dyadic \(Q\) between \(B^{4r+6}\) and twice that value. Its test windows (NO8) have gaps much greater than \(B^4\), number \(\gg D^r\), and logarithmic amplitude loss \(O_r(\log^2 B)=o(D)\). Thus [NG §6](next_review_gevery.md) applies with the new space, comparing the translates of \(U^*\mathbf1_{B_D(o)} M_g U\) on \(f\otimes W_B\). Each projection to a high window in the first factor and energy up to \(B^4\) in the second acts, before the truncation, as a scaled near isometry. The truncation error is exponentially smaller than its scale. A dependence of the translated columns would contradict summation by parts across a window where the varying unit direction has variation \(o(1)\). Hence
\[
              |B_{2D}(o)|\ge k\binom{D+r}{r}
                                    \gtrsim D^{r+a/(2a+1)}.    \tag{NO9}
\]
The transported columns use only finite linear combinations and positive-gap operations on the given list. Spectral projections are smooth-side proof devices. The preservation of the cutoff follows from NR and does not require the auxiliary times to be among the observations.

## 5. Selection of sums and quantifiers

For (NO3) take integer coefficients in \([1,T]\) in the chosen \(a\) times, with \(T=\lceil B^{1/a}\rceil\). They give at least \(k\) sums. The lower bound on integer linear forms supplies the indicated gaps. Along the dyadic scales the resulting \(D\)'s have bounded consecutive ratios. Monotonicity of ball counts gives the estimate at every sufficiently large radius. Taking \(a=1\) always gives (NO1). Finite irrationality exponent of a pair ratio gives polynomial lower bounds on the nonzero linear forms, so \(a=2\) gives (NO2) at every sufficiently large radius in that case.

For a general irrational ratio \(\xi=t_2/t_1\), choose infinitely many reduced \(p/q\) with \(|\xi-p/q|\le q^{-2}\), by the elementary pigeonhole approximation and reduction to lowest terms. Take the largest dyadic \(B\le q^2/16\), so \(B>q^2/32\). With \(T=\lceil\sqrt B\rceil\), any nonzero difference of the chosen coefficient pairs gives a time difference at least \(t_1/(2q)\) for large \(q\). Indeed the second coefficient has modulus below \(q/2\), and if nonzero its product with \(p\) is nonzero modulo \(q\). The error in using \(p/q\) is at most \(1/(2q)\). When the second coefficient is zero the estimate is immediate. Thus the argument works at this unbounded sequence without arithmetic hypotheses and proves (NO2).

Finally, (NO8) implies (NR3) at arbitrarily large scales for each \(r\). For a large dyadic \(B\), each window of (NM2) lies within the center sweep up to \(5B/4\) in frequency and has room for at least one of the narrower (NO8) windows. This follows from \(1+4/10<(5/4)^2\) and \(B^{2-1/6}\gg B\). The fixed coefficient thresholds follow since \(\log^2 B=o(B^{\delta_r})\) for every \(r\). The upper and integer conclusions of NR therefore hold for this same metric. \(\square\)
