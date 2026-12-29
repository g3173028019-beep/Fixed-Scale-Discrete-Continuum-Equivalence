# Absolute continuity at the quadratic logarithmic scale

The finite-rank Gaussian identities force a sharp bound on the **total width** of a family of logarithmic windows. One signed direction and its opposite suffice. The argument uses the ratio of two consecutive translated heats. This ratio, after a bounded-rank correction, is a Hermitian matrix transformed by a scalar dilation modulo the same rank cost. Its spectrum has a uniformly bounded count per unit logarithmic interval. A weighted trace inequality then transports this count to the heat spectrum.

## 1. Result

Use [SC](focus_collapse.md) and [EW](end_windows.md). On a finite set \(S\) let \(D>0\) be the reached rank, \(e=e_1(S)\) the inner boundary size, \(B=E_F P|_F\) the Hermitian reached compression in counting coordinates. The step may have negative spectrum. All counts below include multiplicities. Write \(a=Q(\nu)>0\) for the exponent of one observed basis shift and \(q=e^{-2a}\).

**Theorem ED.** For any \(L\ge1\) and any union \(\mathcal I\) of \(L\) intervals of logarithms of nonzero absolute values with finite total length \(W\), one has
\[
      \#\{\lambda\in\sigma(B):\lambda\ne0,\quad
                             \log|\lambda|\in\mathcal I\}
                    \ \le\ C_a e\,(L+\sqrt W).                 \tag{ED1}
\]
The union may be chosen after seeing the spectrum, can contain singletons, and may use either endpoint convention. For overlapping windows one may first take their disjoint union. In particular the multiplicity of any single nonzero absolute value is \(O_a(e)\).

On the critical balls \(S=B_s(x)\) of SC, \(R\le s\le2R\), let \(b_R\) be arbitrary real centers. The nonzero spectral measures
\[
    \mu_R=\frac1D\sum_{\lambda\ne0}
                       \delta_{(-\log|\lambda|-b_R)/R^2}
\]
satisfy, on every finite union \(I\) of \(L\) bounded intervals,
\[
                       \mu_R(I)\le C\left(L/R+\sqrt{|I|}\right).
                                                               \tag{ED2}
\]
Every vague subsequential limit on the real line is absolutely continuous with density in weak \(L^2\), with a uniform weak \(L^2\) bound. This permits escape of mass to infinity. It excludes every singular component at finite rescaled logarithmic locations.

The bound (ED1) is on \(B\). The full principal matrix \(P_{SS}\) may have an additional spectrum on the hidden directions. Section 5 gives the corresponding retained count on that actual matrix without any assertion of absolute continuity for its unrestricted spectral measure.

## 2. An invertible Hermitian ratio

Throughout the proof write \(Y\equiv Z\) if their difference has rank at most \(C e\), where the constant may increase in a fixed finite sequence of operations. We will use this notation only in identities of bounded length, with constants independent of all spectral cutoffs, eigenvalue sizes, window locations and the parameters \(h,t\) used below. Sums and products respect this notation by telescoping, as do adjoints and inverses of invertible matrices. Rational functions of fixed bounded degree without poles on the relevant spectra respect it by the same rule. If \(Y,Z\) are bounded by an absolute constant and \(Y\equiv Z\), then \(|\operatorname{tr}(Y-Z)|\le C'e\) by the rank bound. We never bound the norms of intermediate inverses in these formal substitutions.

By (SC3) there is a unitary \(V\) such that the translates
\[
          B_+=V B V^{-1},\qquad B_-=V^{-1} B V
\]
pairwise commute with one another and \(B\) modulo \(\equiv\), and
\[
                          B_+ B_-\equiv q B^2 .                  \tag{ED3}
\]
Indeed \(H=J^*|_F\) is injective and intertwines \(B,V,V^{-1}\) up to ranks \(2e,6e,6e\) with \(K,T,T^{-1}\). The smooth heat and its two translates commute exactly, with their product in (ED3) given by the quadratic identity \(Q(p+\nu)+Q(p-\nu)=2Q(p)+2a\). Telescoping the fixed words, then using injectivity of \(H\), proves the finite rank claims.

The kernel of \(B\) has dimension at most \(2e\) by SC. Temporarily replace \(B\) by \(B+\Pi_{\ker B}\) and both translates by the corresponding unitary conjugates. Keep the notation \(B,B_\pm\) for these invertible matrices. They still satisfy all the rank identities just given. Define \(X_0=B_+B^{-1}\). Since \([B_+,B]\equiv0\), one has \(X_0^*\equiv X_0\). Replace \(X_0\) by its Hermitian part and then add the projection onto the kernel of that part. The result \(X\) is invertible Hermitian and \(X\equiv X_0\); the kernel correction has rank \(O(e)\) since \(X_0\) was invertible.

All of \(X,B,B_+,B_-\) commute pairwise modulo \(\equiv\). Moreover
\[
 \begin{split}
          B_+&\equiv X B,\qquad B_-\equiv q X^{-1}B,\\
          V^{-1}X V&\equiv B B_-^{-1}\equiv q^{-1}X .
 \end{split}                                                     \tag{ED4}
\]
The first line uses (ED3) and invertibility. The second follows by conjugating \(X_0\) and using the first line. Thus the same formulas hold in the opposite direction with \(V\) replaced by \(V^{-1}\), \(X\) by \(X'=q X^{-1}\), and \(B_+,B_-\) interchanged. In particular \(V X' V^{-1}\equiv q^{-1}X'\).

The conjugacy in (ED4) implies that at most \(C e\) absolute eigenvalues of \(X\) occur in \((q t,t]\) for every \(t>0\). Indeed the singular counts above \(t\) for \(V^{-1}XV\) and \(q^{-1}X\) differ by at most the perturbation rank, by restricting to the kernel of the perturbation in the singular-value variational principle. Subtracting gives precisely this interval count. In particular for \(h\ge2\),
\[
          \operatorname{rank}\mathbf1_{[q/h,h]}(|X|)
                                        \le C_a e(1+\log h).     \tag{ED5}
\]
Enlarge by one interval at an endpoint if needed.

## 3. A weighted transport inequality

For real arguments define
\[
      f_t(x)=\frac{x^2}{x^2+t^2},\qquad
      g_h(x)=f_h(x)^2,\qquad
      r_h(x)=\frac{h^2x^2}{(x^2+h^2)^2},
                 \qquad t>0,\ h\ge2.
\]
All three functions take values in \([0,1]\). We shall prove
\[
      \operatorname{tr}\!\left[g_h(X)
                           \big(f_{t/h}(B)-f_t(B)\big)\right]
                                                \le C_a e .      \tag{ED6}
\]
The left side is nonnegative as the trace of a product of positive matrices. Its bound is independent of \(h\). This independence permits charging a whole family of windows only once for the central region in (ED5).

First, for either \(g=f_h\) or \(g=g_h\),
\[
                 V^{-1}g(X)V\equiv g(q^{-1}X).
\]
The matrices are positive contractions. The trace of the positive difference \(g(q^{-1}X)-g(X)\) is \(O(e)\) by unitary invariance and the rank estimate. It follows also that the trace norm of \(V^{-1}g(X)V-g(X)\) is \(O(e)\), by the triangle inequality through \(g(q^{-1}X)\). Further, pointwise
\[
 f_h(q^{-1}x)-f_h(x)
   =\frac{(1-q^2)h^2x^2}{(x^2+q^2h^2)(x^2+h^2)}
                    \ge (1-q^2) r_h(x).
\]
Consequently
\[
                  \operatorname{tr} r_h(X)\le C_a e .           \tag{ED7}
\]

Put \(G=g_h(X)\), \(F=f_t(B_+)\), \(E=f_{t/h}(B)\). By the trace norm estimate and \(F=V f_t(B)V^{-1}\),
\[
                |\operatorname{tr}G(F-f_t(B))|\le C e .        \tag{ED8}
\]
Use the exact expansion
\[
             G(F-E)=G F(I-E)-G(I-F)E .                          \tag{ED9}
\]
The two terms have different useful bounds.

First, \(G F(I-E)\) agrees modulo \(\equiv\) with a positive contraction. To see this, each factor is \(D_j^*D_j\) for a rational contraction in its own Hermitian argument. For \(G\) use \(f_h(X)\); for \(F\) use \(B_+(B_++\mathrm i t I)^{-1}\); for \(I-E\) use \(t(hB+\mathrm i t I)^{-1}\). These rational contractions and their adjoints commute pairwise modulo \(\equiv\) by the bounded-degree commutator rule. Thus the product agrees modulo \(\equiv\) with \((D_1D_2D_3)^*(D_1D_2D_3)\). In particular its real trace part is at least \(-C e\).

Second, the following fixed-degree identity uses the square in \(g_h\):
\[
                  G(I-F)E\equiv r_h(X)\,F(I-E).                 \tag{ED10}
\]
For a direct check, commute factors modulo the rank error, keeping the common invertible denominators \((X^2+h^2 I)^2,\ B_+^2+t^2 I,\ h^2B^2+t^2 I\). The numerator on the left is \(X^4 t^2 h^2 B^2\); that on the right is \(h^2 X^2 B_+^2 t^2\). They agree modulo \(\equiv\) by \(B_+^2\equiv X^2B^2\). Both original products are contractions regardless of intermediate denominators. The trace on the right has absolute value at most \(\operatorname{tr}r_h(X)\) since \(F(I-E)\) is a contraction. By (ED7), the absolute trace on the left is \(O_a(e)\).

Taking real trace parts in (ED9) now gives \(\operatorname{tr}G(E-F)\le C_a e\). Equation (ED8) proves (ED6). The same proof works with \(X'=qX^{-1}\) and the opposite shift, with identical bounds.

## 4. Summing windows and passing to measures

For \(|x|\in[t/h,t]\),
\[
          f_{t/h}(x)-f_t(x)\ge\frac{h^2-1}{2(h^2+1)}
                                                \ge\frac3{10}.
\]
Indeed the minimum on this interval occurs at the two endpoints, by differentiating in \(x^2\). The difference is nonnegative everywhere. For the absolute spectral projection \(\Pi_{[t/h,t]}\) of \(B\), (ED6) gives
\[
      \operatorname{tr}\big((g_h(X)+g_h(qX^{-1}))\Pi_{[t/h,t]}\big)
                                                        \le C_a e .
\]
In logarithmic coordinates cover \(\mathcal I\) by at most \(L+W/\log h\) closed intervals of length \(\log h\), allowing one interval even for a singleton. The same weighted count for its spectral projection \(\Pi_\mathcal I\) is bounded by \(C_a e (L+W/\log h)\), by positivity and subadditivity. Off \([q/h,h]\) in absolute \(X\) spectrum, at least one of the two weights is at least \(1/4\). Therefore, by (ED5),
\[
      \operatorname{tr}\Pi_\mathcal I
            \le C_a e\left(1+\log h+L+\frac{W}{\log h}\right).
\]
This step uses only operator order in the \(X\) variable and trace pairing with \(\Pi_\mathcal I\), with no need for those spectral projections to commute. Take \(\log h=\max(1,\sqrt W)\). This proves (ED1) for the regularized \(B\). The original nonzero absolute spectrum is a sublist of that regularized spectrum, so the same inequality holds as stated.

On the critical balls \(e/D=O(1/R)\). Reversing and shifting the logarithmic coordinates and multiplying lengths by \(R^2\) gives (ED2). For a vague limit \(\mu\) on \(\mathbb R\), every finite union \(I\) of bounded open intervals satisfies \(\mu(I)\le C\sqrt{|I|}\) by the lower semicontinuity inequality on relatively compact open sets. Increase finite unions to arbitrary open sets and use outer regularity of Lebesgue measure to obtain
\[
                         \mu(E)\le C\sqrt{|E|}
                           \qquad\text{for every Borel set }E .
\]
Hence \(\mu\) has a density \(\rho\), and \(s|\{\rho>s\}|\le C\sqrt{|\{\rho>s\}|}\) gives \(|\{\rho>s\}|\le C^2/s^2\) for \(s>0\). This proves ED. \(\square\)

## 5. Actual compression and sharpness of the scale

By [SCF](focus_review_collapse.md), for any fixed small \(\eta>0\), on the critical balls at least \((1-\eta)D\) absolute eigenvalues of \(B\) are nonzero and at most \(\tau_R=e^{-c_\eta R^2}\) for all sufficiently large \(R\). This also follows directly from its proof before the transfer to the actual step. The \(O(e)\) possible zero eigenvalues are absorbed by initially taking a smaller \(\eta\). Consequently, for \(L\) forbidden logarithmic intervals of total length \(W\),
\[
 \#\{\lambda\in\sigma(P_{SS}):0<|\lambda|\le\tau_R,\quad
                           \log|\lambda|\notin\mathcal I\}
            \ge (1-\eta)D-C_a e(1+L+\sqrt W).                  \tag{ED11}
\]
Indeed (ED1) bounds the removed reached spectrum, and the comparison of \(P_{SS}\) with its two diagonal blocks in [EWA](end_windows.md) costs at most \(8(L+1)e\) on the complement. This gives a positive fraction outside any family with \(L\le cR\) and \(W\le c R^2\) for a sufficiently small fixed \(c>0\). It also leaves \((1-o(1))D\) as a lower count if \(\eta\) tends to zero sufficiently slowly, \(L=o(R)\) and \(W=o(R^2)\), with the small threshold adjusted accordingly.

The square-root term in (ED1) cannot be improved using just the single-direction finite intertwining identities of Section 2. Take an abstract \(N\)-dimensional space with basis numbered \(0,\ldots,N-1\), \(V\) the cyclic shift, \(B\) diagonal with entries \(e^{-a j^2}\), and \(H\) the inclusion onto those Fourier coordinates of \(\ell^2(\mathbb Z)\). Intertwining of \(B\) with the heat is exact. Each shift has only a single wraparound error under \(H\), so one may use \(e=1\) in the finite estimates. The count in \([-W,0]\) for \(0\le W<a(N-1)^2\) is \(\lfloor\sqrt{W/a}\rfloor+1\). At scale \(R=N\), the measures of \(-\log|\lambda|/N^2\) converge to the pushforward of uniform measure on \([0,1]\) by \(x\mapsto a x^2\), with density \(1/(2\sqrt{a y})\) on \((0,a)\). This density lies in weak \(L^2\) but not in \(L^2\). Translating the Fourier interval far out also shows why these identities alone do not imply tightness at the origin. This finite example is a sharpness check for the algebraic estimate, without a claim of realizing the full stochastic comparison.
