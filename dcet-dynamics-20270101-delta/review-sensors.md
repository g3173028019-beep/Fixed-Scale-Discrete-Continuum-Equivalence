# Recovering the clock and testing it in one fixed dimension

## C1. Review of the unknown-clock and open-patch inverse

I find no blocking issue in [B1–B6](sensors.md). I checked the operator and localization steps against January I and J and the wave theorem cited in B4. I have not rechecked the separate open-arc arguments referenced by B7.

* A positive limiting step eigenvalue causes no extra eigenspace at the limit. The distinct step values supply the Laplace projections by bounded Borel calculus. The quantile comparison works above the two zero atoms. Even at an upper endpoint atom the distribution is strictly below the selected interior rank just to the left and identically one to the right.
* Rescaling the metric changes neither the measurable coordinate algebra nor its fibers, by real linearity and polarization, even with rational combinations in the generating list.
* The pullback of a patch cutoff has compact support inside the resolved open set on the second side. Form pairing against an arbitrary eigenfunction therefore requires no boundary term. [Laurent–Léautaud, Theorem 3.24](https://arxiv.org/pdf/2307.02155#page=38) applies to the sine wave after density conjugation. Vanishing on the strict double cone implies vanishing of its initial velocity there by continuity into \(L^2\). The resulting projections are transported as full multiplication projections when both reached spaces are full. The alternative analytic argument uses ellipticity of \(\partial_s^2-L\) with the nonnegative Laplacian convention and does not need analytic sensors.
* B5's truncations should use a common initial segment of the ordered union, preserving every earlier coefficient cancellation. Strong convergence and the tail bound survive a finite accumulation point. The localized rank identity in B6 follows by injectivity on the finite analytic range, taking adjoints, and injectivity again.

The smooth case with a proper reached space on the competitor remains open. The intrinsic reconstruction below concerns the full minimal realization.

## C2. Explicit reconstruction from the Gram operators

Assume the law has a realization resolving an open patch as in B4. Neither the patch nor the energy labels are supplied. Write \(W,1,K,M_p\) for the recovered tuple. Let \(P_j\) be the step spectral projections in decreasing order of eigenvalue, starting at zero, and \(N_j=\sum_{i\le j}\operatorname{rank}P_i\). In the resolved realization \(W=L^2(X)\) by B4.

**Dimension and initial energy assignment.** For \(0<u<1\) let \(j_n(u)\) be the lower quantile index of the probabilities \(\|P_j e^{inM_p}1\|^2\). Then
\[
 d=\lim_{u\uparrow1}\limsup_{n\to\infty}
       \frac{\log N_{j_n(u)}}{\log n},\qquad
 A=\sum_{j\ge1} N_j^{2/d}P_j .
\]
The quantile energy is asymptotic to a positive multiple of \(n^2\) for all \(u\) sufficiently close to one by B2. The elliptic Weyl law with multiplicities gives \(N_j\sim C_X\lambda_j^{d/2}\), also with a smooth density by conjugation. Thus the eigenvalues of \(A\) are asymptotic to those of \(L_*=C_X^{2/d}L\). Its smooth vectors and form domain coincide with those of \(L_*\).

**Recovering multipliers.** For any known multiplication operator by a real smooth \(h\), recover the bounded multiplier \(G(h,h)=M_{\Gamma_*(h,h)}\) by
\[
 \langle v,G(h,h)v\rangle=
 \lim_{n\to\infty}n^{-2}\|A^{1/2} e^{in M_h}v\|^2
\]
on smooth vectors, by the asymptotic form estimate of B3. Polarize in \(v,h\). Starting at \(M_p\) supplies the coordinate multiplication algebra \(\mathcal B\) closed under bounded measurable functional calculus. Let \(D=\overline{\mathcal B1}\). A smooth vector \(w\in D\) supplies its own multiplier in \(\mathcal B\), the unique operator there sending \(1\) to \(w\), since it is bounded in the realization.

**Exact energies, including the first.** For a real unit vector \(e\in P_jW\), choose smooth cylinder functions \(\chi,h\) of the recovered coordinates with
\[
 M_\chi W\subset D,\quad \chi=1\ \text{near the support of }h,
 \qquad \langle e,h\rangle\ne0 .
\]
The neighborhood condition may be imposed in the finite coordinate space. A point in the patch where \(e\ne0\) exists by unique continuation. By compactness and the singleton fiber, a finite coordinate cylinder about its image has preimage inside a strict sign region within the patch. Take nested cutoffs there. All functions supported there are coordinate measurable. Rational rectangles and a countable list of nested cutoffs suffice. The inclusion in \(D\) can be tested on a countable dense family. Now \(\chi e\) supplies its multiplier, so the exact eigenvalue is
\[
       \lambda_j^*=\frac{\langle1,G(\chi e,h)1\rangle}{\langle e,h\rangle}.
\]
Indeed the numerator is the form pairing of \(e,h\) for \(L_*\).

**Recovering measurable sets.** Take all rational open cylinders \(V\) with \(M_{1_V}W\subset D\). For each positive rational \(r\) take the projection onto the closed span of the sine waves in B4 with \(|t|<r\) and velocities in \(M_{1_V}W\), using the recovered \(L_*\). These are multiplication by indicators of metric neighborhoods. The countable algebra of sets so produced generates the entire Borel algebra. It includes neighborhoods of cylinders shrinking to each point of a countable dense subset of the patch. Distances to those points are uniform limits of distances to the cylinders and distinguish all points by B4. The corresponding map into a countable product is a topological embedding. No identification of which cylinders come from the patch is needed.

A proposed decreasing positive clock sequence \(b_j\), \(b_0=1\), is Markov on this minimal geometry **if and only if** for every pair \(E,F\) in this countable algebra,
\[
          \sum_j b_j\langle P_j1_E,P_j1_F\rangle\ge0 .           \tag{C1}
\]
Cauchy–Schwarz gives absolute convergence. Nonnegative simple functions from this algebra are dense in the nonnegative cone. This proves sufficiency by boundedness and the fixed unit. These are exact-data tests and limits, with no stability claim.

## C3. Universal clocks are detected on a single topological type

Let \(k:[0,\infty)\to[0,1]\) be nonincreasing with \(k(0)=1\). No continuity is assumed. For **any one fixed** \(d\ge2\), the following conditions are equivalent.

1. \(k(L)\) preserves positivity on every closed connected weighted Riemannian manifold.
2. It preserves positivity for every smooth metric on the ordinary **unweighted** \(d\)-torus.
3. It preserves positivity on every smooth weighted circle.
4. There is a probability \(\nu\) on \([0,1]\) with
\[
             k(s)=\int x^s\,d\nu(x)\quad(s>0).                  \tag{C2}
\]

The endpoints represent the projection to constants and the identity. Positive strict decrease holds precisely when \(\nu((0,1))>0\). Thus dimension four alone suffices, without changing topology. The geometry varies. The proof uses auxiliary approximations to test a universal property, with no change in the observation tick in C2 above.

**From circles to paths.** Condition 4 implies 1 by heat averaging, and 1 implies 2. On a circle in a resistance coordinate \(z\), the measure and form are proportional to \(\rho(z)\,dz\) and \(\int |u'|^2dz\) with the same overall normalization. This represents any smooth weighted circle, by reparametrizing arclength \(s\) with \(dz=ds/w(s)\) for density \(w\), so \(\rho=w^2\). The unweighted warped torus with metric
\[
        \rho(z)\,dz^2+\rho(z)^{1/(d-1)}g_{\rm flat}
\]
on a circle times a flat \((d-1)\)-torus has volume element proportional to \(\rho(z)\,dz\) times fiber volume. Fiber-constant functions reduce the Laplacian by translation invariance and have exactly this form and measure. Thus 2 implies 3.

Assume 3. Then \(k\) preserves positivity for every finite weighted path Laplacian whose positive eigenvalues are continuity points of \(k\). To see this, place the vertices around a circle with consecutive intervals of lengths reciprocal to the edge conductances, and close the path by an additional interval of length \(1/\eta\), \(\eta>0\). Use smooth strictly positive densities converging weakly to the sum of the path's vertex masses, with fixed total mass. For fixed \(\eta\) the limiting form on \(N\) vertex values is the weighted cycle form including the closing conductance \(\eta\), since linear interpolation minimizes energy on each interval.

Here are details ensuring a discontinuous clock causes no difficulty. The first \(N\) eigenvalues converge to the finite form eigenvalues, counting the constant. The upper bounds follow by testing the piecewise linear interpolants and applying min–max. For the reverse identification extract a uniformly convergent subsequence of the corresponding normalized eigenfunctions, weakly convergent in \(H^1\). Their \(L^2\) bounds for the varying mass control at least one point value each, and the fixed energy bounds give uniform control and equicontinuity by Cauchy–Schwarz. The limiting functions are orthonormal on the vertices by weak convergence of masses. Testing their weak equations by all fixed \(H^1\) functions shows they are linear on each intervening interval and satisfy the finite equations. There are \(N\) orthonormal limits, proving the assertion. For every fixed continuous test function the spectral tail beyond these modes tends to zero in norm, by subtracting the first \(N\) squared coefficients from the convergent total squared norm.

To remove the closing edge, let \(\eta\downarrow0\) along a sequence and at each stage approximate closely enough that the first \(N\) eigenvalues and the coefficient vectors against the nonnegative vertex hat functions approximate those of some cycle eigenbasis to error tending to zero, with negligible tails. Existence follows from the subsequential compactness just proved for each fixed circle. The finite cycle eigenbases converge along a subsequence to a path eigenbasis by finite-dimensional compactness. Hence the clock pairings of the hats converge to the finite path pairings by continuity at each positive **path** eigenvalue and boundedness on the tails. The zero eigenvalue stays exactly zero. This proves the claim without continuity at any auxiliary cycle eigenvalue.

**From paths to divided differences.** Take any distinct positive continuity points \(s_1<\cdots<s_N\). There exists a positive definite symmetric tridiagonal matrix \(J\) with strictly negative neighboring entries and these eigenvalues. Orthogonalize the monomials for a positive measure supported on the \(N\) points. Multiplication by the variable is tridiagonal by degree and symmetry, with positive adjacent entries by leading coefficients. Change alternating signs. For \(h=J^{-1}e_1\) every entry is positive, for instance by the convergent series in \(I-J/R\) for \(R>s_N\) and connectedness. The matrix
\[
                 \operatorname{diag}(h)J\operatorname{diag}(h)
\]
has negative neighboring entries and row sums \(h_1e_1\). Thus it is the path energy matrix with vertex masses \(h_i^2\), plus a killing term of strength \(h_1\) at the first vertex. Attach an extra vertex of mass \(M\) by that conductance. In orthonormal mass coordinates the enlarged Laplacian tends to \(0\oplus J\) as \(M\to\infty\). We may multiply all edge weights by factors tending to one to keep all finite positive eigenvalues off the countable discontinuity set. Hence \(k(J)\) is entrywise nonnegative by the path result.

Interpolate \(k\) at the \(s_i\) by a polynomial of degree at most \(N-1\). In its matrix value the corner \((1,N)\) receives only the top power, times the product of neighboring entries. Therefore
\[
                   (-1)^{N-1} k[s_1,\ldots,s_N]\ge0 .           \tag{C3}
\]
This is the elementary tridiagonal matrix method underlying positivity-preserver arguments, related to [Bharali–Holtz](https://arxiv.org/abs/math/0511325). By taking continuity points from the right, (C3) holds at every positive distinct tuple for the right-limit function. Its second differences give convexity, hence continuity on the positive axis. Monotonicity squeezes \(k\) itself to that continuous function there.

**The endpoint and the representing law.** For every \(m\ge1\) the sequence \(a_j=k(j/m!)\) has all alternating forward differences nonnegative, using (C3) on equidistant points, then the right limit at zero. Replacing that right limit by \(k(0)=1\) can only increase the alternating differences based at zero. Thus \(a_j\) are moments of a probability on \([0,1]\). For completeness give the linear functional \(\ell(x^j)=a_j\) the Bernstein weights \(\ell(\binom{n}{i}x^i(1-x)^{n-i})\) at \(i/n\). They are nonnegative and sum to one. The moments converge to \(a_j\) since Bernstein polynomials of each fixed monomial converge coefficientwise, by the binomial falling-factorial moments. A weak limit gives the probability. Push it forward by \(x\mapsto x^{m!}\). Any weak accumulation point as \(m\to\infty\) now represents \(k\) on all positive rationals and hence on the positive axis by continuity. This proves 4.

## C4. Which sequences extend, and when off-spectrum values are determined

On the extracted distinct energies \(0=\lambda_0^*<\lambda_1^*<\cdots\), take \(b_0=1\) and positive strictly decreasing \(b_j\). There is a universally admissible decreasing extension if and only if, for every finite real list \(c_j\),
\[
        \sum_j c_j x^{\lambda_j^*}\ge0 \text{ on }[0,1]
          \quad\Longrightarrow\quad
        \sum_j c_j b_j\ge0 ,                                   \tag{C4}
\]
with zeroth power one everywhere. Necessity is (C2). For sufficiency, each finite initial vector belongs to the compact convex hull of the corresponding power curve by affine separation. Probabilities realizing these initial vectors have a weak accumulation point realizing the entire sequence. C3 then applies. The criterion is invariant under a common rescaling of the positive energies by reparametrizing \(x\).

This is stricter than (C1). On any one fixed connected smooth compact source, take a positive-time heat step and increase its first positive-energy multiplier by a sufficiently small amount. The kernel remains positive by the strictly positive minimum of the heat kernel and boundedness of the finite-rank perturbation kernel. The step is still decreasing, positive and unital, but the first log-multiplier now lies above the chord from zero to the second positive energy. This violates the log-convexity in (C2) implied by Hölder's inequality.

The distinct energies identify **every** universally admissible clock on the entire positive axis if and only if
\[
                        \sum_{j\ge1}1/\lambda_j^*=\infty .
\]
This is the [Müntz–Szász criterion](https://www.cecm.sfu.ca/~pborwein/PAPERS/P65.pdf) applied to the power curve. In the nondense case a nonzero signed annihilating measure has zero mass. Normalize its positive and negative parts to probabilities and mix each equally with the same atom at \(1/2\), enforcing positivity and strict decrease. They agree on every measured energy but differ on some integer power by ordinary polynomial density. Thus nonuniqueness occurs for some clocks, without asserting it for every sequence.

Even within dimension four both outcomes occur. On a flat rectangular four-torus with rationally independent inverse squared side lengths, frequency multiplicities are bounded by \(16\) because equality of energies forces equality of the four squared frequencies individually. Weyl counting gives divergence. On the unit round four-sphere the distinct energies \(j(j+3)\) from spherical harmonics give convergence. The same inverse design can therefore determine a universal clock completely in one four-dimensional geometry and fail to do so in another.
