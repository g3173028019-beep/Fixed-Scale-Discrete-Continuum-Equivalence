# Quantitative visibility of every even eigenline on the conformal sphere

Use exactly the random series of [NO §3](next_octaves.md) and the spacing estimate [LSQ](last_spacing.md). No extra distribution of perturbations is needed. Take the original small near-round ball sufficiently small that the odd first eigenfunctions have uniformly regular nodal sets. This is possible by \(C^1\) continuity of the initial cluster and the uniform regularity of the normalized round linear coordinates. Use round probability \(d\sigma\), density \(\rho\), positive \(L_\rho=\rho^{-1}L_0\), and a normalized first odd eigenfunction \(f\).

**Theorem LG.** There is a fixed \(C<\infty\) such that almost surely, at every sufficiently large dyadic \(B\), every even eigenline of energy \(\mu\le 5B^2\) is simple in that sector and, for its normalized eigenfunction \(\phi\),
\[
                  |\langle f^2,\phi\rangle_\rho|
                               \ge \exp[-C(\log B)^4].             \tag{LG1}
\]
The estimate holds also in probability normalization. In particular a single density from NO has \(\asymp B^2\) visible even lines in \([B^2,2B^2]\) with the gaps of LSQ, at every sufficiently large dyadic scale.

The proof makes the identity argument in [NM §1](next_metric.md) quantitative through derivatives of order at most four. A high harmonic in a differentiated elliptic equation gains one inverse frequency in \(H^{-1}\). This separates the direct density derivative from all other terms even when the reduced resolvent grows as \(\exp(C\log^2 B)\).

## 1. A deterministic finite derivative test

Work with \(L^2(\rho\,d\sigma)\) normalization throughout the proof. Let
\[
                    P=\exp(42\log^2 B).
\]
Suppose a positive even eigenvalue \(\mu\le 6B^2\) is at distance at least \(P^{-1}\) from the rest of the even spectrum and is simple. Write \(\lambda\) for the energy of \(f\), uniformly isolated with fixed positive lower and upper bounds. All estimates use the uniform smooth bounds and density bounds of the given ball. They are uniform in this choice of \(\mu\). Put \(c=\int\rho f^2\phi\,d\sigma\), and use the reduced solutions
\[
 \begin{split}
  (L_0-\lambda\rho)u&=\rho(f\phi-cf),\qquad u\perp_\rho f,\\
  (L_0-\mu\rho)v&=\rho(f^2-c\phi),\qquad v\perp_\rho\phi .
 \end{split}                                                       \tag{LG2}
\]
The first equation is in the odd sector, the second in the even sector. Use continuous local signs. The equations and orthogonality constraints are differentiable to every finite order in smooth finite-dimensional directions, for example by the isolated projection and reduced inverse formulas.

**Lemma LG-A.** There are fixed exponents \(A_0,A_1\) such that, for large \(B\), either \(|c|\ge P^{-A_1}\), or at this density some real even round polynomial \(h\) of degree at most \(P^{A_0}\) and round \(L^2\) norm one satisfies
\[
              |\partial_h^j c|\ge P^{-A_1}
                                   \quad\text{for some }1\le j\le4.   \tag{LG3}
\]
Both exponents are independent of the density in the ball. The derivative is in the additive density coordinate.

### Bounds for the differentiated equations

Write \(z=(f,\phi,u,v)\). For an ordered tuple \(\mathbf g\) of directions denote its mixed derivative by \(\partial_{\mathbf g}\), including the function itself for the empty tuple. Below the low directions are even polynomials of degree at most \(D\ge1\), each of round \(L^2\) norm at most one. For tuples of length at most five,
\[
 \|\partial_{\mathbf g}z\|_{H^4}
        +|\partial_{\mathbf g}(\lambda,\mu,c)|\le (PD)^C .          \tag{LG4}
\]
If one additional direction \(h\) is a unit even harmonic of a single degree \(M>D\), then for total order at most five
\[
 \|\partial_{h,\mathbf g}z\|_{H^1}
        +|\partial_{h,\mathbf g}(\lambda,\mu,c)|
                                      \le (PD)^C/M .              \tag{LG5}
\]
The constant \(C\) may be increased finitely many times below. All Sobolev norms here use the fixed round metric.

To verify these estimates, on the parity complement of a simple line at energy \(e\) the reduced inverse of \(L_0-e\rho\) costs at most \(P^C\) from \(H^{-1}\) to \(H^1\). In the \(\rho\)-orthonormal eigenbasis with energies \(\nu\ne e\), the inverse coefficients are the right-side pairings divided by \(\nu-e\). The weighted \(H^1\) norm with squared weights \(1+\nu\) is uniformly equivalent to the round one by the energy form. The required cost is at most a constant times \(\sup_{\nu\ne e}(1+\nu)/|\nu-e|\). The inverse from \(H^2\) to \(H^4\) has polynomial cost as well, by applying the round elliptic estimate first at order zero and then at order two, using \(\|e\rho\|_{C^2}\le P^C\). The normalized original eigenfunctions have \(H^4\) norms at most \(P^C\) by the same estimates.

For an eigenfunction \(\xi\) of energy \(e\), differentiation of its equation at positive order gives
\[
 (L_0-e\rho)\partial_{\mathbf g}\xi
        =(\partial_{\mathbf g} e)\rho\xi+F_{\mathbf g}.
\]
Each term in \(F_{\mathbf g}\) uses lower derivatives of \(\xi,e\) and a density factor or one of the directions. Pair with \(\xi\) to obtain the energy derivative from \(F_{\mathbf g}\). The differentiated normalization fixes the parallel component of \(\partial_{\mathbf g}\xi\). The analogous differentiated constraints in (LG2) fix the parallel components of the two reduced solutions. Computing first the eigenfunctions and energies, then \(c\), then the reduced solutions gives (LG4) inductively by the \(H^4\) product bound and the polynomial bound on the \(H^4\) norms of the directions.

For (LG5) use the same induction with a single occurrence of \(h\). A term containing it explicitly has the form \(h b\) with \(\|b\|_{C^1}\le(PD)^C\), or the integral of such a product. Its \(H^{-1}\) norm is at most \(C\|b\|_{C^1}/M\), by duality and the round harmonic energy. Every other term contains one already estimated derivative with \(h\), times factors with (LG4), and uses the same inverse bound. This applies also to the scalar projections, normalization equations, the integrals defining \(c\) and the orthogonality constraints in (LG2). In particular the constants in (LG5) do not use any positive power of \(M\).

### From small derivatives of the coefficient to a pointwise identity with small error

Define
\[
 F=f^2\phi+2\lambda f u+\mu\phi v,\qquad T=f^2+\phi^2/2 .
\]
Differentiating \(c\), projecting the eigenfunction variations along and perpendicular to their normalized lines, and using (LG2) gives
\[
                    \partial_h c=\int h(F-cT)\,d\sigma .          \tag{LG6}
\]
Indeed the parallel components from normalization contribute
\(-c\int h(f^2+\phi^2/2)\,d\sigma\), and the two reduced components give the two terms in \(u,v\).

For a function \(Q\) of the density write
\[
  \mathcal J_k(D,Q)=
       \sup_{|\mathbf g|\le k}\|\partial_{\mathbf g}Q\|_2 ,
\]
with the low directions defined above and round \(L^2\) norm. For a scalar quantity use absolute value. If \(\mathcal J_4(M,c)\le\eta\), differentiating (LG6) in up to three low directions and testing against every round unit even polynomial through degree \(M>D\) gives
\[
              \mathcal J_3(D,F)\le (PD)^C(\eta+M^{-1}).           \tag{LG7}
\]
In fact the portion through degree \(M\) is controlled in norm by duality, with the \(cT\) terms bounded using (LG4). The remainder is bounded by \(C/M\) times the \(H^1\) norm from (LG4). The functions tested are even.

### Transferring three pointwise identities

On polynomials in \(z,\lambda,\mu\), use the formal derivation
\[
 Xf=\lambda f,\quad X\phi=\mu\phi,\quad
 Xu=\lambda u+f\phi,\quad Xv=\mu v+f^2,\qquad X\lambda=X\mu=0 .
\]
By the positive Laplacian chain rule the exact identity at every density is
\[
 L_0 Q=\rho XQ-\rho c (fQ_u+\phi Q_v)-
                   \sum_{a,b}Q_{ab}\langle dz_a,dz_b\rangle_{g_0}. \tag{LG8}
\]
The subscripts denote formal derivatives in the four variables \(z\). For \(Q=F,XF,X^2F\), \(1\le k\le3\), and **even** \(M>D\), we claim
\[
 \mathcal J_{k-1}(D,XQ)
    \le (PM)^C\mathcal J_k(M,Q)^{1/2}
                   +(PD)^C\big(M^{-1}+\mathcal J_4(M,c)\big).    \tag{LG9}
\]

Take up to \(k-1\) low derivatives and one derivative in a single unit harmonic \(h\) of degree \(M\). In the derivative of \(\rho XQ\) isolate \(h\,\partial_{\mathbf g}(XQ)\). Its other terms are derivatives of \(\rho\,\partial_h(XQ)\) in the low directions. They cost \(O((PD)^C/M)\) in \(L^2\) by (LG5). The entire differentiated gradient sum has the same bound. In each product only one factor can contain the high derivative, with at most one spatial derivative on that factor, while all remaining factors are bounded in \(C^1\) by (LG4). In the term \(\rho c(fQ_u+\phi Q_v)\) an explicit \(h\) can occur without smoothing only with a low derivative of \(c\), possibly \(c\) itself. The terms are bounded by \((PD)^C(M^{-1}+\mathcal J_4(M,c))\) using the unit \(L^2\) norm of \(h\).

On the left of (LG8), with \(W=\partial_{h,\mathbf g}Q\), use
\[
       \|L_0 W\|_2^2=\langle W,L_0^2W\rangle
                         \le \mathcal J_k(M,Q)(PM)^C
\]
by (LG4) now at degree \(M\). These estimates bound \(\|h\,\partial_{\mathbf g}(XQ)\|_2\) by the right side of (LG9). Square and average over any real orthonormal basis of the degree \(M\) harmonics. Their mean square is identically one by rotation invariance and round probability normalization. This gives (LG9), with no dimension loss.

### Choice of scales and contradiction

Take \(D_0=1\) and \(b_0=100\). Successively for \(j=0,1,2\) choose even \(D_{j+1}\) equal to a sufficiently large fixed power of \(P\) rounded upwards to an even integer, and then a sufficiently large fixed exponent \(b_{j+1}>b_j\), so that
\[
    (PD_j)^C D_{j+1}^{-1}<P^{-b_j}/4,\qquad
    (PD_{j+1})^C P^{-b_{j+1}/2}<P^{-b_j}/4 .
\]
Choose a still larger even \(D_4\) making
\((PD_3)^C D_4^{-1}<P^{-b_3}/4\).
All choices are possible with powers independent of the eigenline and of \(B\). Finally take \(\eta=P^{-b_4}\) so small that every term with \(\eta\) under (LG7) or (LG9) is below the corresponding quarter budget. If \(\mathcal J_4(D_4,c)\le\eta\), (LG7) and then (LG9) three times give
\[
                  \mathcal J_j(D_j,X^{3-j}F)\le P^{-b_j}
                                            \quad(0\le j\le3).
\]
But as a formal polynomial identity
\[
              (X-2\lambda)^2(X-2\mu)F=4\lambda^2\mu f^2\phi .   \tag{LG10}
\]
For example \(X(fu)=2\lambda fu+f^2\phi\) and \(X(\phi v)=2\mu\phi v+f^2\phi\). Expansion gives coefficient
\(\mu^2(2\lambda-\mu)+2\lambda\mu(2\lambda-\mu)+\mu^3=4\lambda^2\mu\).

The left side of (LG10) now has norm at most \(C(1+B^2)^3P^{-100}\). The right side has norm at least \(c_0 B^{-8}\). Indeed \(\|\phi\|_\infty\le C B^2\) by the equation and the surface \(H^2\) bound, and \(\sigma\{|f|\le t\}\le C t\) uniformly for small \(t\) by regularity of the nodal curve. For \(t=c_1B^{-4}\) with \(c_1\) sufficiently small, at least half the normalized mass of \(\phi\) lies where \(|f|\ge t\). Both positive energies are bounded below. This contradiction proves that some mixed derivative of order at most four exceeds \(\eta\) in modulus. The real polarization formula for the symmetric derivative converts this to an equal-direction test with only an absolute loss, by using signed sums of at most four unit directions and normalizing. Increasing the two fixed exponents to absorb rounding and constants proves (LG3). \(\square\)

## 2. Using a later independent block of the same law

For each dyadic \(B\), let \(\mathcal G_B\) be the event of simplicity and separation at least \(e^{-41\log^2 B}\) through even energy \(10B^2\), as in LSQ. Choose the dyadic
\[
      P^{A_0+1}\le Q<2P^{A_0+1},\qquad
                       \varepsilon_Q=e^{-8\log^2 Q}.
\]
Condition on all summands of the NO law except its block at scale \(Q\). The remaining variable is uniform in a Euclidean ball of radius \(\varepsilon_Q\) in the real even polynomials of degree at most \(Q^2\) with the round \(L^2\) norm. Denote its dimension by \(m=O(Q^4)\), and by \(\rho_*\) the density at its center. The whole ball has the uniform density and derivative bounds of NO.

We estimate the event of **both** \(\mathcal G_B\) and some small coefficient. If no element of the conditional ball has \(\mathcal G_B\), there is nothing to estimate. Otherwise the eigenvalue branches needed below are simple throughout the ball. In fact any two densities in it differ in supremum norm by \(O(Q^2\varepsilon_Q)\) by the round projection kernel bound. Min–max therefore changes each ordered eigenvalue of size \(O(B^2)\) by \(O(B^2 Q^2\varepsilon_Q)\), which is \(o(P^{-1})\). All indices which can occur through \(5B^2\) have central energy at most \(11B^2/2\), and these and their neighbors near a possible collision stay within the range tested by \(\mathcal G_B\). In particular every positive branch under consideration stays below \(6B^2\) and has even gap at least \(P^{-1}\) throughout the conditional ball. The number of these branches is \(O(B^2)\) by comparison with the round quadratic form. This reasoning does not condition the uniform volume on the gap event.

Apply LG-A at \(\rho_*\) to each such branch separately. If its coefficient is already at least \(P^{-A_1}\) in modulus, it remains at least \(P^{-A_1}/2\) throughout this ball. In the other case the direction \(h\) in (LG3) lies in the block and the selected derivative of order \(j\) stays at least \(P^{-A_1}/2\) in modulus throughout the ball. Indeed (LG4) applied through order five at \(D=Q^2=P^{O(1)}\) bounds the change by \(P^{C'}\varepsilon_Q=o(P^{-A_1})\). Signs can be continued over the ball by simple projections. Equivalently continue them along line segments from the center, using the uniform first derivative bound to keep the inner product with the central line nonzero.

For a \(C^j\) function of one real variable on an interval with \(|F^{(j)}|\ge d>0\), the length of \(\{|F|\le t\}\) is at most \(C_j(t/d)^{1/j}\). Indeed from a set of length \(a>0\) choose \(j+1\) points separated by \(a/(2j+2)\) by successive deletions. The divided difference at those points bounds a value of \(|F^{(j)}|\) by \(C_j t/a^j\). Apply this along lines parallel to \(h\) with \(t=\varepsilon_Q^5\). The quotient of the volume of the projected ball by the ball volume is at most \(C\sqrt m/\varepsilon_Q\) by the central-slice bound of NO. For each eigenline the conditional probability is therefore at most
\[
       \frac{C Q^2}{\varepsilon_Q}
                  \big(2\varepsilon_Q^5 P^{A_1}\big)^{1/j}
                   \le C Q^2 P^{A_1}\varepsilon_Q^{1/4}.
\]
The order-zero alternative has no bad points for large \(B\). The bound is uniform in the conditioning, and the chosen direction is held fixed on all the parallel lines for that eigenline. No measurable selection of directions is necessary, since this is a bound on the volume of the original measurable bad set for each fixed background.

Summing over \(O(B^2)\) indices gives a summable bound over dyadic \(B\) for the probability of \(\mathcal G_B\) together with a failed coefficient test. Borel–Cantelli and the eventual almost sure \(\mathcal G_B\) of LSQ prove the coefficient bound \(>\varepsilon_Q^5\) at all sufficiently large dyadic \(B\). This uses no independence of the success events between different scales. The constant even line has coefficient bounded below by a fixed positive number. Since \(\log Q=O(\log^2 B)\), this gives (LG1). Passing to probability normalization multiplies the coefficients by \((\int\rho\,d\sigma)^{1/2}\), which is bounded above and away from zero. The final count follows from the two-dimensional Weyl law on the antipodal quotient. \(\square\)

In particular the metric can be taken from the same probability-one event as the simultaneous octave tests in NO. The high harmonic used in the derivative test is a direction inside a much later random block. It is not an additional measured mode or an additional heat time.
