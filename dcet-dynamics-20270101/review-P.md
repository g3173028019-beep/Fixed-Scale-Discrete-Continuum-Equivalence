# Phase reconstruction and the exact arithmetic condition for its metric bound

The reconstruction in [Theorem P](phase.md) checks out. The metric assertion admits a sharper criterion. For either of the stated profiles, the two-sided comparison (P3) holds **for every system** under the remaining hypotheses exactly when the irrational phase step has no exponentially accurate returns:
\[
       \frac1k\log\frac{1}{\|k\omega/(2\pi)\|_{\mathbb R/\mathbb Z}}
                       \longrightarrow0 .                         \tag{PR}
\]
This includes every irrational of finite Diophantine type and Lebesgue-almost every angle. The latter follows directly by summing the lengths of the events \(\|k\omega/(2\pi)\|<e^{-\epsilon k}\) for each positive rational \(\epsilon\). When (PR) fails, a single smooth map on a three-torus gives the counterexample below at any prescribed positive discount rate. This is a statement about (P3). Exact frequency inversion in P2 remains valid for every irrational step.

## 1. Checks on the inversion

Reflection of the real phase signal conjugates its Fourier coefficients before the finite Fourier expansion of the real channel values, so each record still has the same channel order relative to its maximizing frequency. Distinct time indices cannot collide up to a rational angular difference. Positivity makes the zero-index Fourier mode of the channel list strictly largest in modulus. The maxima therefore give the discount, ordering and relative phases, and the least common denominator across the initial vectors gives the common period. After division by each maximum the normalized coefficients are \(q d_l\), explaining the factor \(1/q\) on inversion. The vanishing normalized error contributes zero to every Cesàro mean.

For local continuation the faster profile \(w_m=\exp(-m/\log(e+m))\) gives a log-convex moment majorant \(M_j=1+\sum m^j w_m\) with \(M_j^{1/j}\le Cj\log(e+j)\) for \(j\ge1\), by maximizing \(m^j\sqrt{w_m}\) and summing the other factor. The [Denjoy–Carleman criterion](https://mathweb.tifr.res.in/Documents/Publications/Lectures/tifr15.pdf#page=122) thus applies. The continuity of the error in (P2) identifies the actual function with its Fourier representative.

For normalized exact records modulo rotations and reflections, the first two maximizing phases exclude every nonidentity symmetry. Compactness then forces minimizing phase changes of close pairs to be near the identity. The nonzero common \(q\)-th Fourier coefficient, before normalization, controls the remaining gain and small phase offset. The uniform bound on the phase derivative controls their removal. This argument uses no arithmetic rate. The squared geometric-sum estimate in P4 gives the stated lower bound under its original bounded-type hypothesis.

## 2. Subexponential interpolation proves sufficiency of (PR)

Keep the notation of P4. Set \(\alpha=q\omega/(2\pi)\), so (PR) holds for \(\alpha\) as well, and \(z_n=e^{2\pi i n\alpha}\), \(0\le n\le N\). The Lagrange polynomials
\[
      L_n(z)=\prod_{\substack{0\le j\le N\\j\ne n}}
                        \frac{z-z_j}{z_n-z_j}
\]
have coefficient \(\ell^1\)-norm at most \(\exp(o(N))\), uniformly in \(n\).

To prove this, for fixed \(0<\epsilon<1\) replace \(\log|z-z_j|\) by \(\log\max(\epsilon,|z-z_j|)\) on the unit circle. The averages converge uniformly in \(z\) to the circle integral, even with one term omitted. This follows by uniform trigonometric approximation and the geometric-sum formula for each nonconstant mode of this translated continuous function. The integral decreases to zero as \(\epsilon\downarrow0\), since \(\int_0^1\log|1-e^{2\pi ix}|\,dx=0\). This bounds the numerator from above on the unit circle.

For the denominator take \(K\in[1,N]\) minimizing \(\|K\alpha\|\). Then \(K\to\infty\), and within each block of \(K\) consecutive indices the points have separation at least \(c/K\). Indeed for \(1\le j<K\) and nearest integers \(p_j,p_K\), the determinant \(Kp_j-jp_K\) is nonzero, since equality would give a smaller distance for \(j\). Thus \(1\le K\|j\alpha\|+j\|K\alpha\|\le 2K\|j\alpha\|\). Consequently
\[
   \#\{j\ne n:|z_n-z_j|<t\}\le C(Nt+N/K),
\]
and the count is zero below \(c\|K\alpha\|\). The cost per \(N\) of removing truncation is at most
\[
  C\epsilon+\frac{C}{K}\log\frac{1}{\|K\alpha\|},
\]
by integrating the count against \(dt/(Nt)\). The second term vanishes by (PR). This proves the uniform lower bound \(\exp(-o(N))\) for the denominator, hence a uniform circle sup bound \(\exp(o(N))\) for \(L_n\). Parseval and Cauchy–Schwarz cost only \(\sqrt{N+1}\) for the coefficient norm.

The divided Fourier data of P4 in one channel now have the form \(u_s=\sum_{n=0}^N b_n z_n^s+O(D^2)\), \(0\le s\le N\), with \(D=D_a(x,y)\) and \(N=\lceil2a^{-1}\log(1/D)\rceil+1\). Applying the coefficient vector of \(L_n\) recovers \(b_n\) up to \(e^{o(N)}O(D^2)\). Some channel and index have \(|b_n|\ge cD\). Thus a divided datum has size at least \(D e^{-o(N)}\). Restoring the weight for \(m\le q(N+1)\) loses only another \(e^{-o(N)}\) for either profile. This gives the lower bound of (P3) for every positive exponent loss. Its upper bound and the normalization argument remain unchanged.

## 3. An exponentially good return defeats (P3)

Suppose \(\|K\omega/(2\pi)\|\le e^{-cK}\) on an unbounded sequence of integers, \(c>0\). Fix \(\lambda=e^{-a}\) and \(L>e^a\). Use three circle coordinates \(z,y,x\) of period one. Let \(C_i\), \(i=0,1,2\), be the disjoint compact first-digit pieces of the base-four Cantor set using digits \(0,1,2\). Choose a smooth \(\sigma(z,y)\) which on these three pieces takes respectively the values
\[
               L,\qquad -L e^{-(\log L-a)/y},\qquad 0
\]
for small positive \(y\). Use the smooth flat extension at \(y=0\), a cutoff in \(y\) and disjoint smooth plateaus in \(z\). Let \(\tau(x)\) be smooth real periodic and equal to the signed coordinate \(x\) near zero. Take the fixed smooth map
\[
                T(z,y,x)=(4z,\ y,\ \sigma(z,y)\tau(x))\pmod1 .
\]
Use a smooth bi-Lipschitz embedding into the simplex, with first channel constant, disjoint channel ranges, and dependence exactly affine in \(x\) with constant nonzero vector slope near zero. For example take a product of two standard plane circle embeddings and a third smooth plane circle with a straight coordinate segment near zero. This last embedding is obtained from \((\sin(2\pi x)/(2\pi),1-\cos(2\pi x))\) by a smooth cutoff replacement by \((x,0)\) on a tiny arc, a small \(C^1\) perturbation. Scale the product into the sum-zero subspace with first coordinate fixed and add a strictly positive simplex center with distinct entries.

For each large return \(K\), use common initial \(y=1/K\) and \(z\) with digits \(0^{K-1}1\,0^{K-1}2\,0^\infty\). Compare the initial \(x\)-values zero and \(B\lambda^K L^{1-K}\), with fixed small \(B>0\). All iterates stay within the straight segment. Their differences for \(0\le i<K\) satisfy
\[
       x_i=B\lambda^K L^{i-K+1},\qquad x_{K+i}=-\lambda^{-K}x_i ,
       \qquad x_j=0\quad(j\ge2K).
\]
Thus for the flat torus metric \(D=B\lambda^{2K-1}\), attained at \(K-1\) and \(2K-1\), and \(\sum_{i<K}\lambda^i |x_i|\le C D\). The response difference is a sum of two opposite discounted copies of the same packet. Each term contains the difference of a fixed smooth phase function at arguments separated by \(K\omega\), because the sensor slope in the third coordinate is constant. The sup norm is at most \(C'D e^{-cK}\). This contradicts the lower bound in (P3) for \(0<\epsilon<\min(1,c/(2a))\). Normalization and the quotient cannot restore the bound, since the original norms stay away from zero and the identity phase change is admissible. This proves necessity for the uniform-over-systems assertion.
