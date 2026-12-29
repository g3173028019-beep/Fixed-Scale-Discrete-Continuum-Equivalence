# Many simultaneous product tests in disjoint energy intervals

This is the continuum input for [the five-insertion lower bound](five_lower.md). The argument strengthens the one-tail perturbation of [CZ](../dimensions_20261227/curvature_tails.md). A single large Fourier component, even arbitrarily far out, does not give the needed assertion. We need a growing number of disjoint intervals, with the same finite list of input directions detected in each interval.

## 1. A residual property

Let \(Y\) be closed, connected and smooth of dimension \(d\ge2\), with positive Laplacian \(L=\Delta_g\) and probability volume. Use real normalized eigenfunctions \(\phi_i\) in order of increasing energy, starting with \(\phi_0=1\). Write
\[
 \gamma=\frac1{12d},\qquad \alpha=\frac{\gamma}{2},\qquad
 m_N=\lfloor N^\alpha\rfloor,\quad
 h_N=N^{2-\alpha}/10,\quad
 E_{j,N}=N^2+4jh_N,\quad
 I_{j,N}=(E_{j,N}-h_N,E_{j,N}+h_N)
 \quad(1\le j\le m_N).
\]
These intervals are contained in \([N^2,2N^2]\) with gaps at least \(2h_N\).

Fix any sequence \(\omega_N\to\infty\) with \(\omega_N>0\). One may take \(\omega_N=\log N\) for \(N\ge2\).

**Theorem FW.** On a residual set of smooth metrics the spectrum is simple. For every positive-index eigenfunction \(f=\phi_p\) and every finite nonempty set of distinct positive indices defining \(V=\operatorname{span}\{\phi_{i_1},\ldots,\phi_{i_l}\}\), there are arbitrarily large integers \(N\) such that
\[
    \inf_{\substack{v\in V\\ \|v\|_2=1}}
           \|\mathbf1_{I_{j,N}}(L)(fv)\|_2
          >N^{-\omega_N}\qquad (1\le j\le m_N).
                                                        \tag{FW1}
\]
This holds also residually inside any given smooth conformal class on a surface. The subsequence may depend on the metric and the finite list. The list may include \(f\). The residual set may depend on the prescribed sequence \(\omega_N\).

We impose one more version of (FW1) on the same residual set. For each \(l\ge1\) and compact interval \([s_0,s_1]\subset(0,\infty)\), take
\[
                 v=\sum_{j=1}^l c_j e^{-jsL} f^2,\qquad
                 \sum_j c_j^2=1,\qquad s_0\le s\le s_1 .
\]
The heat time in each summand is \(j s>0\). In (FW1) take the infimum over this entire family, with the stated coefficient normalization in place of the \(L^2\) normalization. It suffices to use intervals \([1/k,k]\) for positive integers \(k\).

In particular when \(\omega_N=\log N\), no nonzero product \(f v\) in this assertion can have a decreasing rearrangement of its absolute spectral coefficients bounded by \(C\exp(-c k^a)\) for any \(c,a>0\). Indeed there are \(m_N\) disjoint intervals with the displayed mass. By polynomial eigenvalue counting through \(2N^2\), each contains some coefficient of absolute value at least \(c_g N^{-d/2}\exp[-(\log N)^2]\|v\|_2\). Equivalently one may argue directly with the norm left after deleting the largest \(m_N-1\) coefficients.

## 2. Base metric and simultaneous tests

For fixed \(p,i_1,\ldots,i_l,N\), take simplicity through the greatest required index and the inequalities (FW1). This condition is open. Indeed one can keep, in each of the finitely many open intervals, just a closed subinterval with endpoints outside the spectrum and containing every interior eigenvalue at the metric in question. Its spectral projection varies continuously by a resolvent contour, as do the chosen finite lists up to signs. The least singular value on the finite input space therefore retains the strict lower bound.

To show the union over \(N\ge N_0\) dense, choose a base metric \(g\) in an arbitrary basic open neighborhood with simple spectrum and, for \(d=2\), satisfying the one-form implication (5) of [CP](../dimensions_20261227/curvature_surface.md). The same choice is possible in a prescribed surface conformal class. Use \(L\) for this base Laplacian. The required local tests are the following linear functionals on \(v\in V\), evaluated at points in coordinate boxes.

* In dimension two use \(T_g(f,v)=\langle df,dv\rangle_g\). If this vanishes everywhere, CP gives \((Lf)dv+(Lv)df=0\). Pairing with \(df\) gives \(Lv=0\) wherever \(df\ne0\), hence everywhere. A vector of \(V\) with this property is zero.
* In dimensions at least three put \(A=\sqrt{\det g}\,g^{-1}\), \(J(A)=(\det A)^{-1/(d-2)}A=g^{-1}\) in coordinates. Use
\[
       T_g(f,v)=DJ_A(B):(df\odot dv)
\]
for each ordinary symmetric coordinate basis matrix \(B\). Here \(\odot\) includes the factor \(1/2\). Each \(B\) has a zero column \(p'\). The derivative is invertible since \(J\) is a smooth diffeomorphism of positive matrices. If all tests vanish, \(df\odot dv=0\), whence \(dv=0\) wherever \(df\ne0\), and \(v=0\).

In either case the regular set of \(f\) is dense by unique continuation. A positive-energy eigenfunction constant on an open set would vanish there. For the heat family choose the base metric also satisfying [EC](../dimensions_20261227/generic_cyclicity.md). No such \(v\) is constant, since a polynomial \(\sum c_i t^i\) would have to vanish at infinitely many distinct positive multipliers of eigenlines occurring in \(f^2\). The one-form implication of CP applies to the whole heat family. Thus some point test detects each member in either version. By compactness of the parameters choose finitely many point tests with a uniform positive lower bound on the maximum of their absolute values. Their points can be perturbed to be distinct. Choose disjoint open boxes, one around each point, and \(c>0\) such that for each parameter choice some test has one sign and absolute value at least \(2c\) throughout its box. For surfaces choose any coordinate \(p'\) per test. In higher dimensions choose the zero column of its \(B\). In all formulas \(p'\) may depend on the box.

## 3. Perturbation at many frequencies

Take an integer \(m>d/2+6\) larger than every differentiability order used to specify the neighborhood. Set \(\epsilon=N^{-m+1/2}\). In each test box choose \(m_N\) disjoint balls of radius \(N^{-\gamma}\), one for each interval, with closures inside a fixed smaller box. This is possible by \(\alpha<\gamma\), even with centers on a short line. For a given ball with center \(x_j\) use a fixed nonzero nonnegative smooth cutoff \(\chi\) supported in the unit ball and put
\[
  \chi_j(x)=\chi(N^\gamma(x-x_j)),\qquad
  k_j=\sqrt{E_{j,N}/g^{p'p'}(x_j)},\qquad
  \eta_j(x)=\epsilon\chi_j(x)\cos(k_j x^{p'}).
\]
The wave numbers are comparable with \(N\) and need not be integral. Define \(g_N=(1+\eta_j)^{-1}g\) on each such ball for \(d=2\). For \(d\ge3\) use \(g_N^{-1}=J(A+\eta_j B)\) there. Keep \(g\) elsewhere and write \(L_N=\Delta_{g_N}\).

The metrics belong to the given neighborhood for large \(N\). All coefficients of \(L_N\) converge to those of \(L\) in \(C^{m-1}\). For the surface this follows from \(L_N=(1+\eta_j)L\). For higher dimensions, in the divergence formula for \(L_N\) the derivative of the fast cosine in \(\partial_a(\eta_j B^{ab})\) vanishes. The derivative of the cutoff costs \(N^\gamma\), so the first-order coefficient difference has \(C^{m-1}\) norm \(O(\epsilon N^{m-1+\gamma})=o(1)\). Disjoint supports give uniform bounds over all balls. We will also use that the second-order coefficient difference has supremum norm \(O(\epsilon)\), the first-order difference \(O(\epsilon N^\gamma)\), and the relative volume difference \(O(\epsilon)\).

Write \(f_N,v_N\) for the moving eigenfunction and unit combinations from the moving list, with signs chosen consistently with the base metric. Eigenvalues in the fixed prefix converge by comparison of the energy and volume forms. Simplicity persists in that prefix. For \(0\le s\le m-1\), absorption of the coefficient errors in the fixed elliptic estimate gives
\[
   \|u\|_{H^{s+2}}\le C_s(\|L_Nu\|_{H^s}+\|u\|_2).
                                                        \tag{FW2}
\]
All Sobolev norms may be fixed background norms. Thus \(f_N,v_N,L_N f_N,L_Nv_N\) have bounded \(H^{m+1}\) norms uniformly in the unit coefficients. The individual eigenfunctions converge in \(C^1\) by compactness and simplicity. In particular the tests of Section 2, evaluated at the **base** metric on \(f_N,v_N\), retain one sign and absolute value at least \(c\) in some box for every unit coefficient vector.

For the heat family the same regularity follows by applying (FW2) repeatedly and using the uniform bound on every fixed power of \(L_N\) after heat time at least \(s_0\). If coefficients and times converge, the corresponding \(v_N\) converge in \(L^2\) to their base-metric values. Indeed truncate at a fixed energy off the base spectrum, use convergence of the finite spectral cluster, and then let the truncation rise using the uniform exponential tail. Compactness upgrades convergence to \(C^1\). This also gives continuity in the openness argument, with compactness of all the parameters. The remaining estimates work with either family.

## 4. A lower bound at each wave packet

For a unit combination \(v_N\) choose the box just obtained, and consider the ball of index \(j\) in that box. Put
\[
    w=N^{\gamma d/2}\chi_j\cos(k_jx^{p'}),\qquad H=f_Nv_N.
\]
For fixed \(s\ge0\) we have uniformly in these choices
\[
     \left|\int w u\,dx\right|\le C_s N^{-s}\|u\|_{H^s}.       \tag{FW3}
\]
Indeed the Fourier transform of \(w\) is a sum of translates to \(\pm k_j e_{p'}\) of a scaled Schwartz function of width \(N^\gamma\), with a phase from the center. Its \(L^2\) mass below a sufficiently small fixed multiple of \(N\) is \(O_M(N^{-M})\) for every \(M\). The remaining frequencies give (FW3) by the uniform \(L^2\) bound. Use a fixed chart cutoff on \(u\).

Pair the exact identity
\[
  L_N H=(L_N f_N)v_N+f_N(L_Nv_N)-2g_N^{-1}:(df_N\odot dv_N)
\]
with \(w\,dx\). The terms with \(g^{-1}\) in place of \(g_N^{-1}\), including both Laplacian terms on the right, total \(O(N^{-m})\) by (FW2)–(FW3) and Sobolev multiplication. The leading remaining term is
\[
    -2\epsilon N^{\gamma d/2}\int\chi_j^2\cos^2(k_jx^{p'})
                                    T_g(f_N,v_N)\,dx.
\]
Its absolute value is at least \(c'\epsilon N^{-\gamma d/2}\), since \(k_jN^{-\gamma}\to\infty\) uniformly and the test has fixed sign throughout this ball. The Taylor error is \(O(\epsilon^2 N^{-\gamma d/2})\). Since \(\gamma d/2=1/24\), the \(O(N^{-m})\) terms are negligible too. Thus
\[
         \left|\int w L_N H\,dx\right|
                       \ge c''\epsilon N^{-\gamma d/2}.         \tag{FW4}
\]

## 5. Localization in the moving spectral interval

Write \(W_N=w/(dV_{g_N}/dx)\) on the chart, extended by zero. Here and below volume may be normalized throughout. Define \(W\) similarly with \(g\). We claim, for \(I=I_{j,N}\),
\[
      \|(\mathbf1-\mathbf1_I(L_N))W_N\|_{2,g_N}
             \le C\epsilon N^\alpha+O_M(N^{-M})               \tag{FW5}
\]
for every fixed \(M\), with constants allowed to depend on \(M\). First \(\|W_N-W\|_{2,g_N}=O(\epsilon)\). For the fixed smooth operator, writing \(E=E_{j,N}\), one has
\[
               \|(L-E)^q W\|_2\le C_q N^{(2-\gamma)q}
\]
for each fixed integer \(q\). To see this conjugate each exponential separately and use the rescaled variable \(y=N^\gamma(x-x_j)\). On the support, the leading zeroth-order term \(k_j^2(g^{p'p'}(x)-g^{p'p'}(x_j))\) and its fixed-order \(y\)-derivatives are \(O(N^{2-\gamma})\). Other coefficients cost at most \(O(N^{1+\gamma}+N^{2\gamma}+N)\). Iteration on a fixed compact support in \(y\) gives the estimate. The inner interval \(I'=[E-h_N/2,E+h_N/2]\) therefore captures \(W\) up to \(O_M(N^{-M})\) for all \(M\), since \(2-\gamma<2-\alpha\).

To transfer this approximation, use the identity map between the two \(L^2\) norms, uniformly equivalent here. On \(\operatorname{ran}\mathbf1_{I'}(L)\) the \(H^1,H^2\) norms are \(O(N),O(N^2)\) times the \(L^2\) norm. Thus \(L_N-L\) on this subspace has operator norm \(O(\epsilon N^2)\) into \(L^2(g_N)\). For \(F=\mathbf1_{[E+h_N,\infty)}(L_N)\), the restriction \(X=F|_{\operatorname{ran}\mathbf1_{I'}(L)}\) satisfies
\[
       (L_N|_F)X-X(L|_{I'})=F(L_N-L)|_{I'}.
\]
Its norm is at most \(2/h_N\) times the norm of the right side. Indeed integrate the latter between \(\exp(-t L_N|_F)\) on the left and \(\exp(tL|_{I'})\) on the right for \(t\ge0\), gaining \(\exp(-t h_N/2)\). This identity follows by differentiating the analogous product containing \(X\), whose range is in the required domain. For the lower exterior projection reverse the signs. The two estimates prove (FW5). No spacing of individual Laplace eigenvalues is needed.

One must still control leakage from the low modes in (FW4). The factor \(N^\alpha\) in (FW5) prevents a direct estimate against all of \(L_N H\). Put \(D=N^{1/(m+3)}\), \(H_{\rm lo}=\mathbf1_{[0,D]}(L_N)H\). By (FW2) and the spectral theorem
\[
  \|L_N H_{\rm lo}\|_{H^{m+1}}\le C(1+D)^{m+3},\qquad
  \|\mathbf1_{(D,\infty)}(L_N)L_N H\|_2
                           \le C D^{-(m-1)/2}\le C N^{-1/4}.   \tag{FW6}
\]
For the first inequality iterate (FW2), bounding an odd last index by the next even derivative estimate at the bottom of the iteration. For the second, \(\|L_N^{(m+1)/2}H\|_2\) is uniformly bounded by the \(H^{m+1}\) product bound. For even \(m+1\), compose the differential operators, using coefficients through order \(m-1\). For odd \(m+1\), apply the energy form to the last integer power, using the same coefficient bound. The last inequality holds since \(m\ge5\).

The first estimate of (FW6) with (FW3) gives \(O(N^{-m})\) in the pairing (FW4). The part of energies above \(D\) and outside \(I\) gives at most
\[
             C N^{-1/4}(\epsilon N^\alpha+O_M(N^{-M}))
                          =o(\epsilon N^{-\gamma d/2})
\]
by (FW5), since \(\alpha+\gamma d/2<1/4\). Consequently the interval \(I\) alone contributes at least a fixed positive multiple of the right side of (FW4). Its contribution is at most \(C N^2\|\mathbf1_I(L_N)H\|_2\) by Cauchy–Schwarz. This proves simultaneously for all the intervals and unit input coefficients
\[
             \|\mathbf1_I(L_N)(f_N v_N)\|_2
                          \ge c_0\epsilon N^{-2-\gamma d/2}.
\]
For the fixed neighborhood this polynomial lower bound exceeds \(N^{-\omega_N}\) for all sufficiently large \(N\). This proves density. Countable intersection over initial thresholds and finite index lists, together with residual simplicity, proves FW. \(\square\)

The variable \(N\) tests spectral coefficients of a fixed metric in (FW1). The perturbations above prove density of that property. No family of changing microscopic spacings occurs.
