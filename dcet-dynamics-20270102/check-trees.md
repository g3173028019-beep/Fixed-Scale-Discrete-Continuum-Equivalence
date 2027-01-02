# Sharp quartet outdegree for spherical heights and finite spectral product spaces

The protocol is the balanced quartet of [trees §§1–4](trees.md) at one fixed positive clock. A stationary unobserved root has two independent one-tick children, each with two independent outgoing observation programs. We count the maximum number of successors of a positive-mass site, allowing arbitrary stationary countable competitors. The constructions below are finite and may change with the tested depth. Reversibility is not imposed on the new upper bounds unless stated.

**Theorem TSQ.** On a product of \(d\) round spheres of arbitrary fixed dimensions, take on each factor the signed height \(x\) in one distinguished direction. Use the product of small positive paired alphabets spanning \(1,x\), or any probability alphabet spanning precisely the real multilinear functions of the \(d\) heights. Take up to \(m\) one-tick transitions on each arm, allowing a reading after every transition and allowing blanks. Write \(N=(m+1)^d\). For every fixed tick \(\tau>0\), the minimum possible maximal outdegree satisfies
\[
          N-O_{\tau,d,g}\big((1+m)^{d-1}\big)
                     \ \le\ D_{\min}(m)\ \le\ N
 \tag{TQ1}
\]
for sufficiently large \(m\). The upper bound is directed. For all sufficiently late fixed ticks the minimum is exactly \(N\) for every sufficiently large \(m\). For one height the lower bound is \(m+1-O_\tau(1)\) with Gaussian stationary tails for the deficit. The upper proof uses a general stationary-mixture principle in §1; the lower bounds are proved below. The same conclusions apply to full binary terminal-only trees of height \(h\ge3\) on replacing \(m\) by \(2^{h-2}\).

## 1. A stationary-mixture principle that avoids row splitting

We work first on a compact probability space with full support and a reversible heat step \(K\). Let \(V\) be a finite real space of continuous functions containing \(1\), invariant under heat, and suppose its product span \(W=\operatorname{span}(V V)\) is heat invariant. Use orthonormal eigenfunctions \(1,\phi_1,\ldots,\phi_n\) for \(V\) and \(\psi_1,\ldots,\psi_q\) for \(W\ominus V\), with respective nonconstant heat eigenvalues \(0<\lambda_i,\gamma_j<1\). Write \(\phi,\psi\) for the real coordinate columns, and \(\Lambda,\Gamma\) for the respective diagonal matrices. Here \(n\ge1\), and we treat \(q\ge1\). A branch family is computed in \(V\) if every function whose heat action is needed in the branch recursion belongs to \(V\). Its resulting conditional columns then lie in \(V\). This holds in the finite polynomial examples below.

Put
\[
        C_j=\int\phi\phi^\top\psi_j\,d\mu,\qquad
        H(z)=I+\sum_j\gamma_j z_j C_j .
\]
Use parameters \(z\in\mathbb R^q,\ B\in\mathbb R^{q\times n}\) in the closed box
\[
                      |z_j|\le1,\qquad |B_{ji}|\le\sqrt{2/n}.
\]
For each fixed parameter choose target **row moments** from a point \(x\) by
\[
          Q1=1,\qquad Q\phi=\Lambda\phi(x),\qquad
                        Q\psi=\Gamma(z+B\phi(x)).
 \tag{TQ2}
\]
For example the probability density
\[
          1+\sum_i\lambda_i\phi_i(x)\phi_i(y)
              +\sum_j\gamma_j(z+B\phi(x))_j\psi_j(y)
 \tag{TQ3}
\]
as a function of \(y\) has these moments whenever it is positive. These high moments are deliberately different from the original heat moments in an individual row.

**Lemma TMX.** Suppose the rows (TQ2) at every point and for all parameters in the box admit positive quadrature formulas on the underlying space with at most \(D\) nodes. Assume the node evaluations on \(V\) have rank \(n+1\). Then there is a finite stationary directed model with maximal outdegree at most \(D\) passing every balanced quartet with arms computed in \(V\), using the original likelihoods at its nodes. It suffices that the cubature hypotheses hold on any open set of parameters for which the convex-hull condition proved below holds. The rank requirement is automatic if the prescribed \(W\)-moments are represented by a strictly positive density as in (TQ3), since the second moments of every nonzero member of \(V\) are then positive.

**Proof.** First consider one ideal parameter, formally assuming a stationary law \(\pi\) for rows satisfying (TQ2). Stationarity gives
\[
       \mathbb E_\pi\phi=0,\quad
       \mathbb E_\pi\psi=\Gamma z,\quad
       \mathbb E_\pi\phi\phi^\top=H(z).
\]
The last identity follows by expanding each product in \(W\). With \(R=\Gamma^{-1}Q\psi\) one therefore has
\[
 \left(\mathbb E_\pi R,\ \mathbb E_\pi R\phi^\top,\
                           \mathbb E_\pi RR^\top\right)
                   =\big(z,\ BH(z),\ zz^\top+B H(z) B^\top\big).
 \tag{TQ4}
\]
The desired mixture of these data is \((0,0,I_q)\). This target lies strictly inside the convex hull of the right sides. Indeed let the parameters be independent uniform entries on the indicated intervals. The mean of \(H(z)\) is \(I_n\), each diagonal second moment of \(z\) is \(1/3\), and the row variances of \(B\) contribute \(n\cdot 2/(3n)=2/3\). Thus the expectation is the target. No nontrivial affine relation holds identically: first put \(B=0\), where the constant, linear and symmetric quadratic terms in \(z\) are independent. Next put \(z=0\) and use the linear entries of \(B\). A supporting hyperplane at the expectation would then give a nonzero polynomial of one sign with zero mean on a box of positive volume, impossible. Consequently finitely many choices of \((z,B)\) have a convex hull of data containing the target in its interior, by taking a small surrounding simplex inside the hull and decomposing its vertices.

For each of these finitely many parameters we can now use a **finite** chain instead of assuming ideal rows on a stationary continuum. At each fixed input \(x_0\), take its quadrature and hold the chosen nodes fixed while varying \(x\) in a small neighborhood. Use a nonsingular set of \(n+1\) evaluation columns to correct weights continuously so the low equations \(Q1=1,\ Q\phi=\Lambda\phi(x)\) hold exactly. Positivity persists. The corrected high equations can be made uniformly as close as desired to (TQ2), also after multiplying by \(\Gamma^{-1}\), since this finite matrix is fixed. Take finitely many such neighborhoods covering the compact input space. Their node union is a finite state set. At each state use one containing neighborhood's corrected row, on that same finite set, with at most \(D\) successors.

Take any stationary probability of this finite chain and discard its zero-mass states. All retained rows stay inside the retained set by stationarity. Its low mean is still zero, and for the **actual** \(R=\Gamma^{-1}Q\psi\), the uniform error bound gives data (TQ4) as close as desired to the ideal values. In detail \(\mathbb E_\pi\psi=\Gamma\mathbb E_\pi R\), so \(\mathbb E_\pi\phi\phi^\top=H(\mathbb E_\pi R)\) holds exactly; substituting \(R=z+B\phi+o(1)\) in its first two products with \(\phi,R\) proves the assertion. The estimates hold for arbitrary stationary probabilities of these finite chains. By the interior margin there are exact nonnegative mixture weights for the actual data with target \((0,0,I_q)\). Keep the finite chains disjoint and use this mixture as stationary law.

The low equations ensure exact branch recursion independently in every component. In the mixture the entries of \(Q\) on the basis \(1,\phi,\psi\) have precisely the means and Gram matrix of \(K\) on that basis by the three target identities, including \(\mathbb E\phi\phi^\top=I\). Every pair of branches has product in \(W\). The last step from root to either child therefore gives exactly the reference quartet inner products. No limit chain or rounding tolerance remains. This proves TMX. \(\square\)

## 2. Heights on spheres, circles and product Jacobi laws

Let \(x\) be a coordinate on the unit sphere \(S^k\), \(k\ge1\), with a fixed positive heat scale. In the variable \(x\in[-1,1]\) the pushforward probability has density proportional to \((1-x^2)^{(k-2)/2}\). The nonnegative eigenvalues in this subspace are \(\kappa j(j+k-1)\) on the orthonormal degree-\(j\) polynomials \(p_j\), \(\kappa>0\). Indeed the restricted Laplacian is \(\kappa((1-x^2)\partial_x^2-k x\partial_x)\), triangular by degree and symmetric. The eigenfunctions have at most polynomial sup growth by the full sphere spectral estimates. The projected heat kernel is continuous with strictly positive minimum for each fixed tick by averaging the sphere kernel on the latitudes. The argument below also works for other full-support interval probabilities with orthogonal polynomial eigenfunctions of polynomial sup growth, energies bounded below quadratically up to constants and continuous strictly positive kernel at the chosen tick.

For a probability alphabet spanning \(1,x\), the exact spaces of conditional columns for \(m\) steps are the polynomials \(V=\mathcal P_m\) of degree at most \(m\). The recurrence is \(W_{m+1}=K(W_m+xW_m)\), and heat is invertible on each finite space. Their products span \(W=\mathcal P_{2m}\). In the setup of TMX use \(n=q=m\). The density (TQ3) is strictly positive for all parameters once \(m\) is large: the low part converges uniformly to the strictly positive heat kernel, and the high correction is polynomially bounded in \(m\) times \(e^{-c_\tau m^2}\) by spectral growth. Each of these positive measures admits an \((m+1)\)-node rule through degree \(2m\). For instance take the \(m\) roots of its orthogonal polynomial against the measure times \(1-x\), together with \(1\). The roots are distinct and interior by the sign-change argument. Interpolation to degree \(m\), followed by division by \((1-x)\) times that polynomial, shows exactness through degree \(2m\). The squares of the cardinal polynomials show that all weights are positive. This proves the directed row upper bound \(m+1\) by TMX, without a product assumption on any competing likelihood law.

For a product of \(d\) such interval or sphere experiments with independent heat factors, tensor the finite Markov models. The box of polynomials with each degree \(\le m\) is the exact space of columns: the recurrence multiplies by the space of multilinear polynomials and applies the product heat. Pair-product Gram tests factor on elementary tensors, so the result holds by linearity for any probability alphabet spanning precisely that multilinear space. Thus the maximal row size is at most \((m+1)^d\). For the height-\(h\) terminal-only binary tree, the space on an outgoing subtree of depth \(j\) is the same polynomial box of radius \(2^{j-1}\), since the two child products span the doubled box and heat preserves every such box. Each smooth heat action through radius \(m=2^{h-2}\) is reproduced exactly by the constructed low equations. The final two root transitions use precisely (TQ4).

The minimum **site count**, optimized separately, has sharp order \((1+m)^d\). Indeed the pair-product Gram rank is \((2m+1)^d\) since the heat is injective. Conversely a product of Gaussian quadratures exact on the box through \(4m\) with \(2m+1\) points per coordinate realizes the bound exactly for all sufficiently large \(m\). On these nodes use the degree-\(2m\) box truncation of the heat kernel times the terminal weights. It is strictly positive by uniform convergence, has unit rows and is reversible with positive semidefinite spectrum. It is exact on the box through \(2m\) by degree-\(4m\) quadrature, which also integrates the two final products after root propagation. Thus the least site count is **exactly** \((2m+1)^d\); the row-minimizing construction need not have this count.

## 3. Arbitrary ticks for one height

Apply (TR4) of [trees](trees.md) on the reached polynomial space, with the heat and probability of the height. For each positive-mass site \(z\), the row moment matrix is compression of multiplication by a real smooth function \(g_z=K^{1/2} b_z\) with integral one. Write \(B=\|b_z\|_2\ge1\). Then \(B\le\pi_z^{-1/2}\) and the expectation of \(B^2\) is at most \(\operatorname{tr}K<\infty\). These bounds follow also by the Parseval argument on the finite span of the propagated pair products, independent of the number of tested columns.

The function \(g_z(\cos\theta)\) is entire periodic in \(\theta\), with growth at most \(C_\tau B\,e^{C_\tau |\operatorname{Im}\theta|^2}\). Indeed each \(p_j(\cos\theta)\) is a trigonometric polynomial of degree \(j\) with polynomially bounded coefficients, and summing against the heat damping gives the estimate by Cauchy–Schwarz. At some real point the absolute value is at least one since the integral is one. Jensen's formula in a disk centered there of radius \(8\pi+\sqrt{\log B}\), counting full real periods in the half-radius disk, bounds the number of sign changes on \((-1,1)\) by \(C_\tau\sqrt{1+\log B}\). Multiply the linear factors at the sign changes into a real polynomial \(Q\), of that degree \(s\), and choose the sign so \(Q g_z\ge0\). For any nonzero polynomial \(v\) through degree \(m-s\), both \(v,Qv\) are tested and
\[
                         \int Q |v|^2 g_z\,d\mu>0 .
\]
Therefore the row rank, and in particular the number \(D(z)\) of successors, is at least \(m+1-s\). This proves
\[
       D(z)\ge m+1-C_\tau\sqrt{1+\log(1/\pi_z)},\qquad
       \pi\{D<m+1-s\}\le C_\tau e^{-c_\tau s^2}
 \tag{TQ5}
\]
for integer \(s\ge1\), by the second-moment estimate. Thus the expected positive deficit is uniformly bounded. These estimates apply to any directed competitor.

For every dimension and compact model used here, at a sufficiently late tick one has
\[
            \sum_{j\ne0} e^{-\tau\lambda_j(L)}
                                \|p_j\|_\infty <1,
 \tag{TQ6}
\]
using orthonormal eigenfunctions of the reached heat and the positive eigenvalues of its generator. The squared coefficients of \(h_z\) in (TR4) of [trees](trees.md) have expectations at most one by orthogonal projection. Hence \(\mathbb E\|g_z-1\|_\infty<1\), forcing at least one positive row weight \(g_z\) strictly positive everywhere. Its compression has full tested rank. This proves the exact late-tick maximal outdegree in TSQ.

## 4. Removing the logarithmic deficit in all product dimensions

**Theorem TQB.** For a product of \(d\) height intervals as in §2, or a flat \(d\)-torus with any positive definite constant cometric and the Fourier box of [TT](trees.md), write \(N\) for the dimension of the tested degree-\(m\) box. For all rows of every passing model,
\[
       (N-D(z))_+\le C (1+m)^{d-1}
                                  \sqrt{1+\log(1/\pi_z)} .
 \tag{TQ7}
\]
In fact
\[
 \begin{aligned}
   \pi\{N-D> s(1+m)^{d-1}\}&\le C e^{-c s^2},\\
   \mathbb E_\pi(N-D)_+&\le C(1+m)^{d-1}.
 \end{aligned}                                                       \tag{TQ8}
\]
Constants may depend on the fixed heat step and geometry but not on \(m\) or the competitor. The same proof allows any mixture of circle Fourier factors and spherical height factors with independent heat. In particular (TQ1) follows, and the deficit in (TR10) of TT improves from \(O(m^{d-1}\log m)\) to \(O(m^{d-1})\). For the original full torus binary trees the term \(h\) in the deficit of (TR13) can therefore be removed as well.

The point of the proof is to count how many orthogonal functions can escape a box by multiplying by the smooth row weight. Instead of discarding an entire inner layer of the input, estimate the *output* near each boundary face. The width permitted outside a face will depend on the remaining coordinates and is bounded only in angular average.

### 4.1. An angular logarithmic estimate

Work in angular coordinates on \(\mathbb T^d\) with normalized Haar \(d\theta\). An interval height is represented by \(x_i=\cos\theta_i\), using even functions in that coordinate, and a circle by its ordinary angle. The probability is \(\Omega(\theta)d\theta\), where
\[
      \Omega=\prod_i\omega_i,\qquad
      \omega_i(\theta_i)=c_i|\sin\theta_i|^{b_i},
                              \quad b_i\in\mathbb N_0.
\]
For a sphere of dimension \(k\) use \(b_i=k-1\); for a Fourier circle take \(b_i=0\). Constants normalize the individual measures. In particular \(\int|\log\omega_i|<\infty\). Denote the degree box by \(\mathcal P_m\); it consists of trigonometric polynomials of degree at most \(m\) in each coordinate, with the indicated evenness. All subsequent statements allow complexification.

Fix one site. Use the representation (TR4) with \(g=g_z\) and \(B=\|b_z\|_2\ge1\). In these coordinates the mean of \(g\) with weight \(\Omega\) is one. For constants \(C,c>0\),
\[
         |\widehat g(j)|\le C B e^{-c|j|_\infty^2},
                  \qquad j\in\mathbb Z^d .
 \tag{TQ9}
\]
Here the Fourier coefficients are ordinary unweighted ones. For height factors this follows by expanding in the polynomial eigenbasis: each factor of degree \(l\) has Fourier support through \(l\) and its unweighted coefficient sizes are at most its polynomial sup bound. To contribute at \(j\) requires a label of size at least \(|j|_\infty\). Cauchy–Schwarz against the Gaussian damping gives (TQ9). For a flat torus just use the lower quadratic bound on the energies. Thus \(g\) is entire periodic with supremum at most \(C B\) on all strips \(|\operatorname{Im}\theta_i|\le1\), after increasing \(C\).

We will use
\[
                      \int_{\mathbb T^d}\log^-|g|\,d\theta
                                       \le C(1+\log B),
                   \qquad \log^-s=\max(0,-\log s).
 \tag{TQ10}
\]
Here is an elementary proof. For a one-variable periodic holomorphic function \(G\) bounded by \(M\ge1\) on the unit strip and a real point \(t_0\) with \(G(t_0)\ne0\), one has
\[
                  \int\log^-|G(t)|\,dt
                         \le C(\log M+\log^-|G(t_0)|+1).
\]
The maximum principle on the cylinder bounded by heights \(\pm1/2\) gives a point of one of those two circles with modulus at least \(|G(t_0)|\). Apply the subharmonic boundary inequality in the cylinder from height zero to the corresponding height \(1\) or \(-1\). The harmonic measure density on the real boundary from the middle circle is bounded below uniformly by a positive constant. Indeed the strip Poisson density at distance one half is proportional to \(1/\cosh(\pi t)\), periodized. This gives the estimate, using \(\log(|G|+\epsilon)\) and passage to the limit at zeros. Now choose a real point where \(|g|\ge1\), possible by its weighted mean. Vary one coordinate at a time, keeping the remaining coordinates fixed at that point. Apply the one-variable estimate and integrate over the previously varied coordinates. The preceding finite integral ensures that the evaluation used at the next step is nonzero almost everywhere. This proves (TQ10).

For a nonzero \(p\in\mathcal P_m\) one has the coarse estimate
\[
                 \|p\|_{L^2(\Omega)}
                          \le e^{C(m+1+\log B)}\|gp\|_{L^2(\Omega)} .
 \tag{TQ11}
\]
Indeed a trigonometric polynomial \(P\) of degree \(m\) has
\(\int\log |P|\ge \log\max|P|-2m\log2\).
Multiply by the unit-modulus monomial clearing negative powers, factor the polynomial, and use the circle mean of \(\log|z-a|\), namely \(\log^+|a|\), on each root. Iterate the one-variable bound as in (TQ10), starting at a point of maximum modulus of \(p\). Jensen applied in Haar measure to \(|g p|^2\Omega\), using (TQ10) and integrability of \(\log\Omega\), proves (TQ11).

### 4.2. A one-sided frequency estimate on each slice

Fix a coordinate \(i\), write \(\theta=(t,y)\) separating this coordinate, and let
\[
                M_i(y)=\int_{\mathbb T}\log^-|g(t,y)|\,dt ,
\]
using normalized circle measure. This is finite almost everywhere. Put \(u=gp,\ p\in\mathcal P_m\), and in this subsection use the one-variable norm with weight \(\omega_i\) at fixed \(y\). For \(0\le j\le2m\),
\[
           |\widehat p_y(m-j)|,\ |\widehat p_y(-m+j)|
                   \le C\,2^j e^{C M_i(y)}\|u(\cdot,y)\|_2 .
 \tag{TQ12}
\]
Both Fourier coefficients are unweighted in \(t\). To prove it, take the ordinary analytic polynomial with boundary values \(e^{imt}p(t,y)\). At a point of radius \(1/2\) its log modulus is at most the Poisson average of the log modulus on the unit circle. The latter boundary logarithm is
\[
        \log\big(|u|\sqrt{\omega_i}\big)-\log|g|-\tfrac12\log\omega_i .
\]
The circle Poisson density at radius \(1/2\) is uniformly bounded. Jensen or Cauchy–Schwarz bounds the first average above by \(\log\|u\|_2+C\); the remaining two are bounded above by \(C M_i(y)+C\). Cauchy's coefficient estimate gives the second inequality in (TQ12). Use \(p(-t,y)\) and the reflected weight and \(g\) for the first. The assertion on a zero slice polynomial is immediate.

The slice Fourier coefficients of \(g\) are bounded by \(C B e^{-c k^2}\), uniformly in \(y\), by summing (TQ9). Convolution with (TQ12) gives for \(l\ge1\)
\[
          |\widehat u_y(\pm(m+l))|
             \le C B e^{C M_i(y)-c' l^2}\|u(\cdot,y)\|_2 ,
\]
since \(\sum_{j\ge0}2^j e^{-c(l+j)^2}\le C e^{-c' l^2}\). Denote by \(P_{i,s}\) the orthogonal projection in this **weighted** coordinate to degree at most \(s\). The ordinary Fourier truncation is an admissible competitor for the projection error, also in the even case, so summation gives
\[
       \|(I-P_{i,m+l})u(\cdot,y)\|_2
               \le C B e^{C M_i(y)-c'' l^2}\|u(\cdot,y)\|_2 .
\]
Choose the integer
\[
                  l_i(y)=\left\lceil C_*
                               \sqrt{1+\log B+M_i(y)}\right\rceil .
\]
With \(C_*\) fixed sufficiently large this makes the last multiplier at most \(1/(4\sqrt d)\), and
\[
                         \int l_i(y)\,dy\le C\sqrt{1+\log B}
 \tag{TQ13}
\]
in the other coordinates' **unweighted** Haar measure by (TQ10).

### 4.3. Boundary counting by Bessel's inequality

Let \(\mathcal N\subset\mathcal P_m\) be the kernel of the compressed multiplication by \(g\), that is the set of \(p\) for which \(gp\perp\mathcal P_m\) in the probability norm. Let \(u_j=g p_j\), \(1\le j\le k\), be an orthonormal basis of \(g\mathcal N\), so \(k=\dim\mathcal N\) by (TQ10). If \(\log B>(1+m)^2\), the desired bound \(k\le C(1+m)^{d-1}\sqrt{1+\log B}\) is trivial by the dimension of the box. Otherwise choose \(L=\lceil C_0(1+m)\rceil\), with \(C_0\) a sufficiently large fixed constant, and let \(P_{-i,L}\) project to degree at most \(L\) in all coordinates other than \(i\). Uniformly for each \(u_j\),
\[
                       \|(I-P_{-i,L})u_j\|\le 1/(4\sqrt d).
 \tag{TQ14}
\]
In fact truncate \(g\) itself in the other coordinates at \(L-m\), and multiply by \(p_j\). This gives an admissible competitor and the error is at most \(C B e^{-c(L-m)^2}\|p_j\|\) by (TQ9). Now use the coarse estimate (TQ11) and \(\log B\le(1+m)^2\).

Let \(R_i\) denote the orthogonal projection acting slice by slice as \(P_{i,m+l_i(y)}-P_{i,m}\). The coordinate projections with *fixed* cutoffs commute and their product is the box projection. Thus each unit \(u_j\perp\mathcal P_m\) satisfies
\[
       1\le\sum_i\|(I-P_{i,m})u_j\|^2,\qquad
       \sum_i\|R_i u_j\|^2\ge 1-1/16 .
\]
The second inequality follows from the small outer error in §4.2 after integrating in \(y\). By (TQ14) and the triangle inequality in the direct sum,
\[
             \tfrac14 k
                \le \sum_i\sum_{j=1}^k\|R_i P_{-i,L}u_j\|^2
                \le \sum_i\|R_i P_{-i,L}\|_{\rm HS}^2 .
 \tag{TQ15}
\]
In particular there is no commutation assertion involving the variable widths \(l_i(y)\).

Compute the last Hilbert–Schmidt norm using a product orthonormal basis, writing \(K_{-i,L}(y,y)\) for the diagonal reproducing kernel of the finite box on the other coordinates. The squared norm is at most
\[
           2\int l_i(y) K_{-i,L}(y,y)\Omega_{-i}(y)\,dy .
\]
Indeed at \(y\) the single-coordinate projection has rank \(l_i(y)\) on an even coordinate or \(2l_i(y)\) on a full circle. The weighted kernel diagonal obeys
\[
               K_{-i,L}(y,y)\Omega_{-i}(y)
                                  \le C(1+L)^{d-1}.
\]
To see this without any endpoint asymptotics take a polynomial \(p\) of this box with unit weighted norm. The function \(|p|^2\prod_{j\ne i} c_j\sin^{b_j} y_j\) is an ordinary trigonometric polynomial, even when some exponents are odd. Its Haar \(L^1\) norm is one, so its supremum is at most the number of its Fourier coefficients, \(O((1+L)^{d-1})\). Taking absolute values and the supremum over \(p\) proves the bound. For \(d=1\) the omitted product is one.

Equations (TQ13)–(TQ15) prove the uniform nullity bound
\[
               k\le C (1+m)^{d-1}\sqrt{1+\log B}.
 \tag{TQ16}
\]
Since \(D(z)\ge N-k\), the bounds \(B\le\pi_z^{-1/2}\) and \(\mathbb E B^2\le\operatorname{tr}K\) yield (TQ7)–(TQ8). This proves TQB and the remaining claims of TSQ. \(\square\)

## 5. Full spherical observations and compact homogeneous spaces

The face estimate has an invariant analogue using a single periodic isometry and averaging under a transitive group. In particular one can bound the deficit for the **full** eigenspaces on a round sphere, rather than only for a height coordinate. The dimension of the observation window now grows as \(m^d\) on one \(d\)-sphere.

**Theorem TQS.** On the round \(S^d\) take a finite positive alphabet spanning the restrictions of the linear coordinates and the unit. With \(m\)-tick arms write
\[
   N_m=\binom{m+d}{d}+\binom{m+d-1}{d}
             =\dim\bigoplus_{l=0}^m\mathcal H_l(S^d).
\]
Then (TQ7) and (TQ8) hold with \(N=N_m\) for this one-clock quartet. In particular the mean positive rank deficit and the maximal-row deficit are bounded by \(C(1+m)^{d-1}\). At sufficiently late fixed clocks the maximal row lower bound is exactly \(N_m\). For arbitrary ticks, a finite stationary directed model with at most \(N_{2m}\) neighbors per row exists for all sufficiently large \(m\). Thus the row order is sharp, without a claim of an exact leading coefficient for the spherical upper bound. For full binary trees take \(m=2^{h-2}\) as before.

The same conclusions apply to any compact connected homogeneous probability space with reversible heat and the following properties. A compact transitive Lie group \(G\) acts isometrically. A periodic subgroup \(R_t\), \(t\bmod 2\pi\), and orthogonal finite-dimensional invariant blocks \(\mathcal H_l\), \(l\ge0\), are specified. The blocks decompose into complex irreducible \(G\)-spaces and are closed under conjugation as whole blocks. In each irreducible copy the absolute \(R_t\)-frequencies are at most \(l\), and some unit vector has frequency \(l\) or \(-l\). The dimensions satisfy \(\dim\mathcal H_l\le C(1+l)^{d-1}\) and the window size is \(\asymp(1+m)^d\). Heat preserves the blocks, has a positive energy gap and a continuous strictly positive kernel, has energies at least \(c l^2-C\) there, and normalized block vectors have polynomial sup bounds. All blocks are smooth. The product of windows of sizes \(m,m'\) is contained in the window at \(m+m'\), and the tested branch columns span the indicated window. For the upper bound the branch recursion must use only inputs in that window, with the high complement in the doubled window separated spectrally by the stated energy estimate.

For the sphere the period subgroup rotates the first two coordinates. The normalized power of \(x_1+i x_2\) is a highest harmonic of the required frequency. The spherical harmonics are irreducible under rotations for \(d\ge2\), or one can see this directly by averaging any nonzero invariant subspace about an axis at which a function is nonzero. The resulting nonzero zonal harmonic spans the one-dimensional space of harmonics invariant under that axis stabilizer, by the radial polynomial equation. Its rotates span the whole harmonic space since the reproducing sections are zonal. For \(d=1\) use the two complex characters. The sum of squared values of an orthonormal basis of a harmonic space is constant by rotation invariance, so the sup bound follows from its dimension. The product law and the exact arm recursion follow by ordinary polynomial degree, harmonic decomposition and invertibility of heat on each window. On the round real projective space the same result holds with even degrees \(l\le 2m\) and a spanning quadratic alphabet, using the same rotations and even harmonics.

### 5.1. A logarithmic moment on a homogeneous space

For \(g=K^{1/2} b\) with \(\int g=1,\ \|b\|_2=B\), one has
\[
                         \int \log^-|g|\,d\mu\le C(1+\log B).
 \tag{TQ17}
\]
For the general compact-group statement we require the polynomial block vectors to extend along a finite product of periodic one-parameter rotations covering the space, with at most \(C(1+l)\) Fourier degree in each parameter. This is immediate on the stated spheres and their projective quotients, by taking successive planar rotations. It also follows if every periodic subgroup in a fixed finite collection spanning the group Lie algebra has the same linear degree bound.

Indeed choose a point \(x_0\) with \(|g(x_0)|\ge1\). For a connected acting group, finitely many periods whose infinitesimal generators span its Lie algebra give a product-of-rotations map from a parameter torus to the group whose differential is surjective at the origin. The image contains a neighborhood of identity, and a fixed finite number of products of that neighborhood covers the compact connected group. Thus by repeating the list, every target has a regular preimage. Pushforward of Haar parameter measure then dominates a fixed positive multiple of Haar group measure by a finite covering of submersion boxes. Projecting to the homogeneous space gives the same domination with constant independent of \(x_0\). If necessary take the identity component, which is transitive by connectedness. On a sphere the listed coordinate-plane rotations give such a map. Pulled back to the parameter torus, \(g\) has value at least one in absolute value at the origin and is bounded on fixed complex strips by \(C B\), by the finite Fourier degrees and Gaussian damping. The proof of (TQ10) applies. This proves (TQ17).

The same rotation argument with the maximum point of a window polynomial \(p\) shows \(\int\log^-|p/\|p\|_\infty|\,d\mu\le C(1+m)\) by the root-factorization estimate in §4.1. Together with (TQ17) and Jensen this gives
\[
                          \|p\|_2\le e^{C(1+m+\log B)}\|gp\|_2 .
 \tag{TQ18}
\]
This coarse estimate will be used only to cut off the very high tail.

### 5.2. Counting the escaping directions by highest frequencies

Write \(V_m=\bigoplus_{l\le m}\mathcal H_l\) and let \(\mathcal U\) be the space of outputs \(u=g p\), \(p\in V_m\), orthogonal to \(V_m\). Its dimension is the nullity in the quartet rank test by (TQ18). As before suppose \(\log B\le(1+m)^2\); otherwise the result is immediate. Formula (TQ18) and truncation of \(g\) at label \(\lceil C_0(1+m)\rceil-m\) show that each unit \(u\in\mathcal U\) has at most half its squared norm beyond \(V_{\lceil C_0(1+m)\rceil}\). Indeed the omitted tail of \(g\) has sup norm at most \(CB e^{-c(C_0-1)^2(1+m)^2}\), and the retained part times \(p\) stays in that window.

Choose any irreducible copy in \(\mathcal H_l\) for \(l=m+s,\ s\ge1\), and a normalized vector \(e\) there transforming under \(R_t\) by \(e^{\pm ilt}\). For \(a\in G\) write \(e_a(x)=e(a^{-1}x)\) and \(R^a_t=aR_t a^{-1}\). Let
\[
        M_a(x)=\int_{\mathbb T}\log^-|g(R^a_t x)|\,dt .
\]
On each orbit \(p(R^a_t x)\) is trigonometric of degree at most \(m\), and \(g(R^a_t x)\) has Fourier coefficients bounded by \(C B e^{-c j^2}\) independently of \(a,x\). The frequency test of §4.2, with unweighted parameter \(t\), gives
\[
 \left|\int_{\mathbb T} u(R^a_t x)e^{\mp i l t}\,dt\right|
      \le \min(1,C B e^{C M_a(x)-c s^2})
                    \left(\int_{\mathbb T}|u(R^a_t x)|^2dt\right)^{1/2}.
\]
The minimum uses ordinary Cauchy–Schwarz for the first bound. Apply it inside \(\langle u,e_a\rangle\), using the transformation law of \(e_a\) and invariance of the measure. Taking the supremum over unit \(u\in\mathcal U\) and applying Cauchy–Schwarz in \(x\) gives
\[
       \|\Pi_{\mathcal U}e_a\|^2
           \le\int |e_a(x)|^2\min(1,C B e^{C M_a(x)-c s^2})^2\,d\mu(x).
\]
The right side is bounded by one. It is also bounded after group averaging by \(C(1+\log B)/s^2\). Indeed where \(\log(C B)+C M_a(x)\le c s^2/2\) the minimum is exponentially small. Else bound by \(2(\log(C B)+C M_a(x))/(c s^2)\) with \(C\) enlarged to be at least one. The essential cancellation is
\[
 \begin{aligned}
        \int_G\int |e_a|^2 M_a\,d\mu\,da
             &=\int_G\int |e_a|^2\log^-|g|\,d\mu\,da\\
             &=\int\log^-|g|\,d\mu.
 \end{aligned}
\]
The modulus \(|e_a|\) is constant along its own rotation orbits, and its square averages to one by transitivity and normalization. Thus there is no loss from exceptional or nearly vanishing slices and no need for a sup-norm bound on individual highest-weight functions in this averaging step.

The group average of the rank-one projection on \(e_a\) is the orthogonal projection onto that irreducible copy divided by its dimension, by irreducibility and its trace. Summing over copies therefore gives
\[
      \operatorname{tr}(\Pi_{\mathcal U}\Pi_{\mathcal H_{m+s}})
         \le C(1+m+s)^{d-1}
                              \min(1,C(1+\log B)/s^2).
\]
Sum through the coarse cutoff above. At least half the dimension of \(\mathcal U\) is counted since all its vectors miss \(V_m\). The sum of the minima is \(O(\sqrt{1+\log B})\), yielding (TQ16) in this setting, hence (TQ7) and (TQ8).

For the upper bound use TMX with low space \(V_m\) and high complement in \(V_{2m}\). The proof works unchanged with a heat-invariant **superspace** of the product span. The positive densities (TQ3) exist for all sufficiently large \(m\) by polynomial growth of the basis sup norms and box sizes and the high energy tail. A row cubature with at most \(\dim V_{2m}\) nodes exists by convex hull reduction with the constant coordinate. This completes TQS. \(\square\)

## 6. Exact full row rank from low-noise spectral readout at any fixed clock

The late-tick sufficient condition (TQ6) is unnecessary if one has a sufficiently accurate one-step readout. We state exactly what data this requires. Unlike a terminal-only full tree at fixed height, the protocol here includes the ordinary two-reading calibration. Ordinary \(m\)-step arms with all blanks and \(m\ge2\) supply it automatically.

Let \(1,\phi_j\) be a real orthonormal eigenbasis of a compact heat law with continuous strictly positive kernel \(k_\tau\) in probability measure \(\mu\), positive nonconstant energies \(E_j\), and \(\sum_j e^{-\tau E_j}\|\phi_j\|_\infty<\infty\). Write \(\lambda_j=e^{-\tau E_j}\) and \(k_*=\min k_\tau>0\). Suppose each of finitely many low coordinates has a real one-letter estimator:
\[
              \phi_j(x)=\sum_a c_{ja} F_a(x),\qquad
    \epsilon_j^2=\sum_a\int F_a(x)(c_{ja}-\phi_j(x))^2\,d\mu(x),
                          \qquad j\in J .
 \tag{TQ19}
\]
The \(F_a\) are the actual likelihoods. Use the balanced quartet with any finite arm family of span dimension \(N\), including the blank, a single letter at waits one and two, and a two-letter record on consecutive ticks. Include all their marginals and independent choices on different arms.

**Theorem TQA.** Every passing countable stationary model, even directed, satisfies
\[
 \pi\{D<N\}\le
 \frac{2}{k_*}\left(
     \sum_{j\in J}\lambda_j\|\phi_j\|_\infty\epsilon_j+
     \sum_{j\notin J}\lambda_j\|\phi_j\|_\infty\right).
 \tag{TQ20}
\]
In particular, if the right side is below one, some positive-mass row has the full tested rank, independently of the remaining arm programs. This criterion concerns accuracy of actual raw observations in the smooth model. It does not require the site likelihoods to be evaluations or convex combinations of smooth likelihoods.

**Proof.** Denote the hidden likelihoods by \(\widetilde F_a\) and put \(f_j=\sum_a c_{ja}\widetilde F_a\). Write \(u_j=P f_j/\lambda_j\). The two one-reading conditional columns \(K\phi_j/\lambda_j\), \(K^2\phi_j/\lambda_j^2\) are both \(\phi_j\). Their hidden versions agree by the two-arm Gram equalities, hence \(P u_j=\lambda_j u_j\) and \(\|u_j\|_2=1\). The consecutive-reading test and stationarity give
\[
                 \langle f_j,u_j\rangle_\pi
                       =\lambda_j^{-1}\langle f_j,P f_j\rangle_\pi=1 .
\]
This uses no microscopic adjoint hypothesis. With \(m_a=\int F_a\,d\mu\), Jensen and agreement of the letter means give
\[
       \|f_j-u_j\|_2^2=\|f_j\|_2^2-1
          \le\sum_a m_a c_{ja}^2-1=\epsilon_j^2 .
\]
Take the actual positive posterior probabilities \(\eta_a=F_a\mu/m_a\) on the smooth space, ignoring zero-mass letters. Write \(b_{ja}=\int\phi_j\,d\eta_a\), and set \(\eta_z=\sum_a\widetilde F_a(z)\eta_a\). Once more by Jensen,
\[
     \mathbb E_\pi\left|f_j(z)-\int\phi_j\,d\eta_z\right|^2
                       \le\sum_a m_a(c_{ja}-b_{ja})^2
                       \le\epsilon_j^2 .
\]
The mean of the probabilities \(\eta_z\) is \(\mu\); thus \(\mathbb E_\pi|\int\phi_j\,d\eta_z|^2\le1\) also for high modes.

Use \(h_z,g_z=Kh_z\) from (TR4). On each low mode \(\langle h_z,\phi_j\rangle=u_j(z)\), by the blank-times-\(\phi_j\) entry in that formula and \(P u_j=\lambda_j u_j\). For every other mode the expectation of the squared coefficient of \(h_z\) is at most one, since the corresponding orthogonal projection is contractive. The mean sup distance of \(g_z\) to the positive function \(y\mapsto\int k_\tau(x,y)d\eta_z(x)\) is therefore bounded by the numerator on the right in (TQ20). If the distance is less than \(k_*\), the row weight is strictly positive. Its compression has rank \(N\), proving (TQ20) by Markov's inequality. \(\square\)

**A general source of such alphabets.** On every compact smooth heat example and fixed \(\tau>0\), choose \(J\) so the indicated tail is arbitrarily small. The joint range of the finitely many \(\phi_j\)'s is compact in a Euclidean box. A rectangular grid of mesh \(\delta\) and ordinary multilinear barycentric weights give continuous likelihoods \(F_a\) on the box, with \(\phi_j\) represented by the \(j\)-th coordinates of the grid vertices and \(\epsilon_j\le\delta\). If smooth probabilities are desired use one-variable Bernstein polynomials after each affine rescaling to the unit interval, with product probabilities and variance \(O(1/L)\) at degree \(L\). Mixing the probabilities slightly with their vector of means makes them strictly positive, preserving the estimator identities by dividing the centered estimator coefficients by the retained proportion. Thus the upper bound in (TQ20) can be made arbitrarily small **uniformly over the rest of the tested arms** by a single fixed finite readout choice.

### 6.1. Exact outdegree and site minima for every tick above any prescribed positive threshold

Fix **any** \(\tau_0>0\). On each of the following product experiments there exists one finite strictly positive smooth alphabet, with a fixed sufficiently large integer \(L\), for which the displayed minima hold at every individual \(\tau\ge\tau_0\) and every \(m\ge2\). Models may depend on both parameters. These are separate optima over stationary countable models for the \(m\)-step quartet.

| Smooth space and readout | Least maximal outdegree | Least total sites |
|---|---:|---:|
| Product of \(d\) sphere heights, degree \(L\) per height | \((Lm+1)^d\) | \((2Lm+1)^d\) |
| Rectangular flat \(d\)-torus, box radius \(L\) | \((2Lm+1)^d\) | \((4Lm+1)^d\) |

One may mix the factors, multiplying the corresponding one-dimensional entries. The site-count optima are reversible. The torus row optimum is also reversible. This statement uses ordinary \(m\)-step arms with blanks. It also applies to a terminal tree with the corresponding tested window and the indicated calibration tests included, provided the upper construction realizes all additional inputs used there.

**Height construction.** For \(x\in[-1,1]\), use probabilities of \(Y\sim\operatorname{Bin}(L,(1+x)/2)\). Their span is all polynomials through \(L\). Each fixed polynomial coordinate \(\phi(x)=\sum_{s=0}^j a_s((1+x)/2)^s\) has the exact estimator
\[
                  \sum_{s=0}^j a_s
                       \frac{(Y)_{\underline s}}{(L)_{\underline s}},
                \qquad L\ge j .
\]
For fixed \(j\) the ratios differ from \((Y/L)^s\) by \(O_j(1/L)\) uniformly. Thus the mean-square error is \(O_\phi(1/L)\) by the conditional variance of \(Y/L\). These estimates also hold for fixed tensor products by independence and uniform boundedness of the estimators.

**Fourier construction.** On each angle use \(J_L\ge 2L+1\) equally spaced \(\theta_a\) and
\[
          F_a(x)=J_L^{-1}\sum_{|j|\le L}
                         (1-|j|/(L+1))e^{ij(x-\theta_a)}.
\]
These are the nonnegative Fejér probabilities, summing to one by the grid orthogonality. They span the whole Fourier space through \(L\). The complex estimator \(e^{ij\theta_a}/(1-|j|/(L+1))\) is unbiased for \(e^{ijx}\) on that box, with mean-square error \((1-|j|/(L+1))^{-2}-1\). Pass to real normalized sines and cosines and take products to obtain (TQ19) with errors tending to zero for each fixed finite list.

In both constructions replace the final product probabilities by a mixture with their vector of means of weight \(1/(L+1)\). This preserves the full span, makes the probabilities strictly positive, and still gives vanishing errors on any fixed finite list as in §6. For all \(\tau\ge\tau_0\) the kernel minimum is at least the minimum at \(\tau_0\) by the Markov property and every nonconstant heat multiplier is smaller or equal. Take a fixed sufficiently large finite low list and then \(L\) sufficiently large for (TQ20) to give a full-rank row. The exact branch windows have box radius \(Lm\), since products of these coordinate spaces span the sums of their degree boxes and heat acts invertibly. The product span has radius \(2Lm\), giving the displayed site lower bounds.

For the upper bounds repeat TMX and the Gaussian site cubatures of §2 at radius \(Lm\) on height factors, and the finite grid mixtures and single grids of [trees §§7–8](trees.md) at that radius on Fourier factors. Every positivity condition there holds uniformly for all radii at least \(2L\) once \(L\) is large enough, by the fixed minimum at \(\tau_0\) and its Gaussian high-frequency bounds. The construction of the exact mixture weights only needs an interior margin at each individual finite radius and clock, not a uniform lower bound on it. This proves the table. In particular at every prescribed clock there are smooth fixed-alphabet examples in observed dimension four with an **exact** degree formula, even when the small-tick heat kernel has large high Fourier mass. This does not settle exactness at small ticks for the original degree-one alphabet in TT.

## 7. Additional site bound for an odd number of terminal readings

For the arbitrary integer-wait torus protocol of [trees §9.1](trees.md) with \(L=2m+1\) terminal readings and Fourier box of radius one, the following improves the face estimate:
\[
             |S|\ \ge\ L^d+\frac{L^d-(L-2)^d}{2}
                          =(L+1)^d-O_d(L^{d-2})
                \qquad (m\ge1).
 \tag{TQ21}
\]
In particular the entire surface-order term of the single-grid upper bound is necessary, in all dimensions. For \(d=1\) the value is exactly \(L+1\) once that grid is positive.

Indeed take the isometry \(J\) of the radius-\(m\) frequency box from the two-arm Gram test. Each coordinate character \(e_i\) is available from a one-terminal conditional column by the reciprocal one-tick scalar. Let \(S_i\) be the forward shift truncated to the box in direction \(i\). The three-arm test with sizes \(m,m,1\) gives \(J^*D_iJ=S_i\), where \(D_i\) is diagonal multiplication by the corresponding complex hidden conditional column. Choose real \(c_i\) with \(c_i^2=3^i\) and set \(D=\sum c_i D_i,\ T=J^* D J\). Then \(D\) is normal and \(S_i\) commutes with \(S_j^*\) for \(i\ne j\). Thus
\[
        TT^*-T^*T=\sum_i c_i^2(\Pi_{k_i=m}-\Pi_{k_i=-m}).
\]
Every boundary vector has a nonzero diagonal value by dominance of the highest power of three present. Exactly half these values are positive by inversion \(k\mapsto-k\). For \(Q=I-JJ^*\), normality implies
\[
          \|QDJv\|^2-\|QD^*Jv\|^2
                                      =\langle v,(TT^*-T^*T)v\rangle .
\]
Thus \(QDJ\) is injective on that positive half of the boundary, proving (TQ21). No joint spectral structure of the diagonal hidden letters beyond their being multiplication operators is needed.

## 8. Audit of the original proofs

I checked the finite rank, spectral and circle arguments in [trees](trees.md) and the passages that connect path depth to genuine branching.

* In (TR1) stationarity moves the two-arm marginal to an ordinary conditional Gram matrix at a child, and independence between children gives the second moments of the row matrices. Thus the transfer of all linear dependencies via squared error works without microscopic reversibility. The trace inequalities and Bessel bound in (TR2) have the displayed orientation. The Parseval identity in (TR4) gives the uniform second moment after half-step regularization, including on a proper closed reached space.
* For (TR3), the wave series \(\sin(t\sqrt L)K/\sqrt L\) is entire in operator norm by Gaussian spectral damping. If a heat image is zero on an open set, every local differential power vanishes there, so approximate wave controllability makes the vector zero. The localization argument requires injectivity only on the original window. The larger first-product window may lose dimension in localization without hurting the bound. In (TR16), maximal-rank derivative rows form a closed first-order system on the selected patch, which indeed implies injectivity of formal Taylor series on the finite span there.
* For (TR5), compactness of heat-smoothed bounded balls and nonflatness give uniform sublevel exponents using a finite cover by directional charts. A nonzero derivative of each individual \(g\) exists at each point since the mean-one heat evolution is analytic through zero by the prior smoothing. The commutator order grows at most by one and the spectral difference across the trimmed window is at least \(R^{1+\eta}\) for large \(R\). These estimates give the stated rank, including the approximation version using actual conditional columns.
* On the circle the signed product of half-angle sine factors has integer frequencies because the number of sign changes is even. It gives the required strict pairing even if the original weight has additional touching zeros. In the finite upper argument the high-frequency squared coefficient targets are interior to a simplex in all \(m\) higher coordinates. Perturbing the fixed-endpoint rules preserves exact low moments after reweighting and permits exact high-square matching by adjusting only mixture weights. No individual perturbed class must itself have the exact higher moments.
* For TT and TB, the labels at radii \(m,2m\) give the arm rank and pair-product rank respectively. Terminal height \(h\) uses \(m=2^{h-2}\) since two branching levels are used to identify the quartet. The site lower bound and upper bound on the maximal row size concern separate optimization problems. The exponent in (TR13) is consistent; the present §4 removes its extra logarithmic factor.
* For the analytic scalar in TF, the largest discrepant high frequency argument must include all indices above the chosen block, which the proof does. A mismatch cannot be canceled by the bounded number of lower-frequency inputs. The unordered pairs of the chosen frequencies have distinct growth rates by their base-three digits. This also distinguishes identical marked subsets with different internal waiting times. The reconstruction by the common path matrix retains the designated root before pruning other unary vertices.
* The half-step projection in TU has a uniform positive lower bound because the discarded kernel is bounded by the product of the residual half-kernel norms. The directed refinement routes all incoming offers of size at most \(2\epsilon\) across cells of size at least \(\epsilon\), so its factor three is sound. TMX uses a different argument only for the invariant finite product setting. The finite-state criterion in §13 uses a finite-dimensional reducing arm space, so injectivity does allow recovering the products before their first positive heat wait. The sign-symmetric two-site mixtures and the ten-state packets in §§14–15 have the stated third moments: for the ten-state chain only the center contributes to the all-distinct triple and its contribution is \(p_1p_2p_3/D\); repeated-index multiplicities in the basis expansion are distinct from the three internal slots.

The audit found no repair needed to the original qualitative four-leaf obstruction. The improvement of the row estimate does not prove that the original degree-one circle or torus optimum must attain the full tested rank at every small tick.
