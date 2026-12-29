# Identical complete first bands with every finite growth cost and infinity

The duality here is that of [UD1](duality.md), with both multiplication and the Laplacian of finite propagation as in [UD2](duality_dimension.md). The scalar dimension is the dimension of a separated Euclidean placement with one state per site. The more general cost \(n+\beta\) allows \(O((1+|s-o|/a)^\beta)\) states at site \(s\), as defined in UD2. This distinction matters for the upper bounds below.

**Theorem UD3.** In each dimension \(d\ge4\), there are real analytic metrics on one torus, all with the same normalized volume, the same complete cutoff through energy \(1\) and the same Laplace action on that cutoff as the unit square torus, with the following properties.

* One curved metric admits a nearest-neighbor fully local dual with scalar sites in precisely \(d\) Euclidean dimensions. For this metric every placement dimension \(1\le n\le d\) achieves the optimal cost with \(\beta=d-n\).
* For every integer \(k\ge0\) another such metric has minimum \(q_*(g)=d+k\). Even allowing arbitrary smooth embedding observables cannot reduce this value. Using the first band itself, the minimum is attained at every \(1\le n\le d\), with \(\beta=d+k-n\).
* Other such metrics have \(q_*(g)=\infty\), so even a polynomial number of states per site cannot give a fully local dual in finite placement dimension.

Here equality of the first band includes the space of functions, its actual Laplacian and all simultaneous moments of all orders. These low observables embed the manifold. In dimension four the possible minima for \(n+\beta\) are exactly \(4,5,\ldots,\infty\), even under this restriction. The finite examples with \(k>0\) prove the scalar lower bound \(n\ge d+k\), without giving a scalar upper bound in that case.

## 1. The common band and the curvature

Write \(\theta_1,\ldots,\theta_d\) for angles modulo \(2\pi\), \(t=\theta_4\), and \(e_j\) for the coordinate vectors. Choose \(0<\rho<1/2\). Let the cometric in these coordinates be
\[
      A=I+\rho(e_1v^\top+ve_1^\top),\qquad
      v=e_2\cos\psi(t)+e_3\sin\psi(t).
\]
Only the circle-valued pair of sine and cosine needs to be periodic. The eigenvalues of \(A\) are \(1-\rho,1+\rho,1,\ldots,1\). Its determinant \(1-\rho^2\) is constant. Normalized Riemannian volume is therefore Haar probability. Each column has divergence zero because the only variable is \(t\) and the fourth row is constant. Thus
\[
     \Delta_g=-\sum_i\partial_i^2
          -2\rho\,\partial_1(\cos\psi\,\partial_2+\sin\psi\,\partial_3).
                                                                    \tag{1}
\]
All the functions \(\cos\theta_j,\sin\theta_j\) have eigenvalue \(1\), and the constant has eigenvalue zero. On their joint orthogonal complement the flat Laplace energy is at least \(2\), so the energy for (1) is at least \(2(1-\rho)>1\). This proves completeness, including a common open gap above the first band. Normalized volume proves every stated static moment identity.

For later use set \(I_\ell=\Delta_g^\ell\operatorname{Scal}_g\). Then
\[
   I_0=-C_\rho(\psi')^2,\qquad I_\ell=(-\partial_t^2)^\ell I_0,
   \qquad C_\rho=\frac{\rho^2}{2(1-\rho^2)}>0.                      \tag{2}
\]
Indeed the metric has the form \(dt^2+h(t)\) on the transverse flat torus, with \(\det h\) constant. Put \(S=h^{-1}h'/2\). In transverse indices the only nonzero Christoffel symbols, apart from symmetry, are \(\Gamma^t_{ij}=-h'_{ij}/2\) and \(\Gamma^i_{tj}=S^i_j\). Contracting gives
\[
  \operatorname{Scal}_g
     =-2(\operatorname{tr}S)'-(\operatorname{tr}S)^2-\operatorname{tr}(S^2).
\]
The trace vanishes. Restrict \(A\) to the transverse coordinates, so \(S=-A'h/2\). In the orthonormal coordinate frame \(e_1,v,w\), with \(w=-e_2\sin\psi+e_3\cos\psi\), the only nonzero entries of \(A'\) are the symmetric \(1,w\) pair \(\rho\psi'\). Also \(h_{11}=1/(1-\rho^2)\), \(h_{ww}=1\), \(h_{1w}=0\). This gives (2), the last operator identity following from (1).

For \(\psi(t)=t\) the metric has strictly negative scalar curvature. Use the usual Fourier basis on \(\mathbb Z^d\) with spacing \(a\). The root is frequency zero, and sine and cosine multipliers have jumps \(a\) along their coordinate axes. Equation (1) sends frequency \(m\) only to \(m\) and \(m\pm e_4\). Thus every generator and the Laplacian have propagation \(a\). The lower bound \(n\ge d\) for scalar sites is UD2. To obtain \(n\le d\), keep \(n-1\) indices and replace the remaining \(d-n+1\) indices by their sum of absolute values. There are \(O((1+r)^{d-n})\) channels over radius \(r\), and every unit jump remains bounded. This proves the first assertion.

## 2. A lower bound independent of the embedding

For any smooth embedding \(x\), work on an open patch where some \(d\) coordinate functions give a chart. Form the localization \(B_U\) from Section 3 of UD2, using \(D=\det(\Gamma(u_i,u_j))>0\). All \(I_\ell\) belong to this algebra on the patch. If \(q(x)<\infty\), every algebraically independent family in \(B_U\) has size at most \(q(x)\). One way to see this is the finite product of fields in UD2. An alternative is to take finitely many numerators from \(\mathcal A_x\) and the denominator \(D\), put all monomials of degree at most \(R\) in the fractions over a common power of \(D\), and use the graded leading-monomial bound of UD2b on the numerators of degree \(O(R)\).

Suppose \(s\) of the \(I_\ell\) are algebraically independent as analytic functions of \(t\). They remain independent on every open interval by analytic continuation. On a sufficiently small patch choose \(d-1\) of the embedding functions whose restrictions to \(t=\text{constant}\) have independent differentials along that slice. They jointly range over an open set on each nearby slice. Thus these \(d-1\) functions and the \(s\) invariants are algebraically independent. For a relation expanded in the \(d-1\) functions, each coefficient must vanish for every \(t\) in an interval. Independence of the invariants forces each coefficient polynomial to be zero. Consequently
\[
                            q(x)\ge d-1+s                            \tag{3}
\]
for **every** smooth embedding, including nonanalytic ones.

## 3. Every finite value

Use
\[
 z=\cos t,\qquad u=\varepsilon z+\sum_{j=1}^k c_j e^{b_jz},\qquad
 \cos\psi=\frac{1-u^2}{1+u^2},\qquad \sin\psi=\frac{2u}{1+u^2}.     \tag{4}
\]
Take nonzero real \(c_j\), arbitrarily small if desired, and choose the positive \(b_j\) rationally independent as specified below. All these formulas are real analytic on the torus. For the first-band embedding the field generated by all sine and cosine functions and the \(k\) exponentials has transcendence degree at most \(d+k\), since each angle contributes at most one independent function. The field is stable under angular derivatives, and (1) has coefficients in it. In particular it contains \(\mathcal A_x\), proving the upper bound. Here fields are taken in fractions of analytic functions, which form a domain on the connected manifold.

We prove that \(I_0,\ldots,I_k\) are independent. Let \(y_j=c_j e^{b_j z}\). The functions \(z,y_1,\ldots,y_k\) are algebraically independent. A polynomial relation would give a finite sum of distinct exponentials \(e^{(\alpha\cdot b)z}\) with polynomial coefficients, identically zero on the real line by continuation. Divide by the largest exponential and let \(z\) tend to positive infinity. Its nonzero polynomial coefficient could not tend to zero. This proves the assertion.

In the rational function field of these independent variables put
\[
 \delta=\partial_z+\sum_j b_j y_j\partial_{y_j},\qquad
 T=-(1-z^2)\delta^2+z\delta,\qquad u=\varepsilon z+\sum_j y_j .
\]
The invariants in (2) are \(-4C_\rho T^\ell F\) with
\[
                      F=\frac{(1-z^2)(\delta u)^2}{(1+u^2)^2}.
\]
The rational expressions have no denominator zero at real points. To test algebraic independence we may evaluate their formal Jacobian at \(z=z_0=1/2,\ y=0\), even though this point is not on the real parametrized curve. A nonsingular Jacobian there implies an open image in the independent variables and hence no nontrivial polynomial relation. Substitution back into the functions is injective by the preceding paragraph.

Write \(T_0=-(1-z^2)\partial_z^2+z\partial_z\). At this test point, for \(0\le\ell\le k\),
\[
 \begin{split}
 \partial_z(T^\ell F)&=\varepsilon^2 h_\ell+O(\varepsilon^4),\qquad
       h_\ell=\partial_z T_0^\ell(1-z^2)\big|_{z_0},\\
 \partial_{y_j}(T^\ell F)&=2\varepsilon\,p_\ell(b_j)+O(\varepsilon^3),\\
 p_\ell(b)&=e^{-bz_0}
   T_0^\ell\big((1-z^2)b e^{bz}\big)\big|_{z_0}.
 \end{split}                                                       \tag{5}
\]
To check the second line, take the coefficient of \(y_j\) before applying \(T^\ell\). On that coefficient \(\delta\) acts by \(\partial_z+b_j\). The denominator contributes only at cubic and higher order in \(\varepsilon\) to this coefficient. The first line is the constant term in all the \(y_j\), differentiated in \(z\).

Here \(h_0=-2z_0\ne0\). The polynomial \(p_\ell(b)\) has degree \(2\ell+1\) with nonzero leading coefficient \((-1)^\ell(1-z_0^2)^{\ell+1}\). Therefore the column vectors \(p(b)=(p_0(b),\ldots,p_k(b))^\top\), for \(b>0\), span \(\mathbb R^{k+1}\). Choose \(k\) of these to complete the nonzero column \(h\) to a basis. At each step one may exclude the countable rational span of previously chosen \(b\)'s, since the admissible positive choices contain a nonempty open set. By (5) the leading determinant coefficient at order \(\varepsilon^{k+2}\) is nonzero. Taking any sufficiently small nonzero \(\varepsilon\) proves independence, including the case \(k=0\). Equation (3) now gives \(q_*(g)=d+k\).

### Sharp placements through \(n=d\)

The general half-line construction of UD2 can here be separated by variables. On the circle in \(t\) use the differential algebra of the sine, cosine, the \(k\) exponentials in (4) and the two rational coefficients in (4), closed under \(\partial_t\). All functions are analytic, and its fraction field has transcendence degree \(k+1\). Indeed \(z,y_j\) are independent, the sine is algebraic over \(z\), and the field is closed under \(\partial_t\). Use the basis and denominator filtration of UD2, Section 4, restricted to this actual algebra. Include the multiplications by the two coefficients, sine and cosine, and \(-\partial_t^2\) in the finite list. The resulting orthogonal levels indexed by \(r\ge0\) have dimensions \(O((1+r)^k)\) and all these operators have bounded propagation in \(r\). Level zero may again be made one-dimensional.

Use the ordinary Fourier indices \(m\in\mathbb Z^{d-1}\) in the remaining angles. Place the product at \(a(m,r)\). Equation (1) is diagonal in \(m\) with a finite sum of the listed operators in \(r\), and the coordinate multiplications have bounded jumps. The root is the constant and the initial cutoff generators are cyclic. The union of the levels contains all trigonometric polynomials, a core for (1) on the compact torus. This gives \(n=d,\ \beta=k\). For smaller \(n\), keep \(n-1\) of the components of \(m\) and use the final index \(r+\sum|m_j|\) over the omitted components. At final index \(R\) the sum of all contributing dimensions is \(O((1+R)^{d-n+k})\). Jumps remain bounded, proving optimality for each \(1\le n\le d\).

## 4. Infinite cost with exactly the same complete cutoff

Fix any strip width \(\sigma>0\). Take the real Banach space of \(2\pi\)-periodic functions \(u\), holomorphic in \(|\operatorname{Im}t|<\sigma\), continuous on the closed strip, real on the real axis, with supremum norm. Retain the last two equations of (4) for \(\cos\psi,\sin\psi\) with this \(u(t)\). The metric is real analytic on the torus, even if the rational expressions have poles elsewhere in the strip. We show that on a countable intersection of open dense sets all the \(I_\ell\) are algebraically independent. On the real circle
\[
                 I_\ell=(-\partial_t^2)^\ell
                   \left[-4 C_\rho\,\frac{(u')^2}{(1+u^2)^2}\right].
\]

Fix \(K\ge0\) and total degree \(b\ge1\). Let \(N={b+K+1\choose K+1}\), and evaluate the \(N\) monomials of degree at most \(b\) in \(I_0,\ldots,I_K\) at \(N\) fixed distinct points. The determinant is a real analytic function of the jets through order \(2K+1\) at those points, continuous in the Banach norm by interior Cauchy estimates. It is nonzero for some jets. At each point choose \(u=0\) and \(u'>0\), giving any desired \(I_0<0\). For \(\ell\ge1\) the coefficient of \(u^{(2\ell+1)}\) in \(I_\ell\) is then \(-8C_\rho(-1)^\ell u'\ne0\). These odd derivatives successively prescribe the remaining entries. There are \(N\) target vectors in the open half-space of negative first coordinate with invertible monomial evaluation matrix, because point evaluations there span the dual of the polynomial space.

The map from the Banach space to the finite jets is onto. Hermite interpolation by a complex polynomial in \(e^{it}\), followed by taking the real part on the circle and its trigonometric polynomial extension, supplies a continuous linear right inverse on the real jet space. The determinant's nonzero locus is therefore open and dense. Baire's theorem applied to all \(K,b\) proves the claim. Equation (3) with arbitrarily large \(s\) finishes UD3.

## 5. Infinite cost on any smooth closed manifold

**Theorem UD4.** On every closed connected smooth manifold of dimension \(d\ge2\), a residual set of smooth metrics in each conformal class satisfies \(q_*(g)=\infty\). The same is true in the space of all smooth metrics in the \(C^\infty\) topology. In particular no polynomial number of states in root balls can suffice for a fully local dual of these metrics, whatever smooth embedding is chosen.

Write \(g=e^{2f}g_0\). The volume factor \(e^{df}\) and cometric factor \(e^{-2f}\) give the first equation directly by divergence. For the second use [Freire’s scalar curvature formula in the variable \(f\), p. 2](https://web.math.utk.edu/~afreire/teaching/m668s23/Conformal_change_formulas.pdf#page=2), replacing its \(\operatorname{div}\nabla\) by \(-\Delta_0\). In the positive Laplace convention these give
\[
 \begin{split}
  \Delta_g h &= e^{-2f}(\Delta_0 h-(d-2)\Gamma_0(f,h)),\\
  \operatorname{Scal}_g
      &=e^{-2f}\big(\operatorname{Scal}_0+2(d-1)\Delta_0 f
                                  -(d-1)(d-2)\Gamma_0(f,f)\big).
 \end{split}
\]
In any local coordinates \(I_\ell\) has order \(2\ell+2\) in \(f\) and the coefficient of its pure highest derivative \(\partial_1^{2\ell+2}f\) is
\[
           2(d-1)e^{-2(\ell+1)f}(-g_0^{11})^{\ell+1}\ne0.
\]
This follows inductively by applying the principal part of \(\Delta_g\). At each of finitely many distinct points the pure even derivatives therefore prescribe the vector of invariants successively, with all other jet coordinates fixed. The same finite monomial determinant as above is nonzero for some jets and real analytic in these finite jet variables. Smooth compactly supported bumps in disjoint charts supply a continuous linear right inverse for the jet map. Nonvanishing is open by finite-jet continuity and dense within every conformal class. It is also open and dense among all metrics, since the conformal perturbations can start at any metric. Baire's theorem proves algebraic independence of the entire list \(I_0,I_1,\ldots\) on \(M\) for these metrics.

If \(q(x)\) were finite, any \(q(x)+1\) of these invariants would satisfy a polynomial relation on each of the finitely many coordinate charts, by Section 2 above. The product of those nonzero polynomials would be a global nonzero relation. This contradiction proves UD4 without an analytic assumption.

## 6. What the first-band comparison detects

All the metrics in UD3 agree even on the distribution of the full first-band evaluation vector and on the action of the Laplacian on each first-band function. The distinction arises once the local generating multipliers and the generator itself must act correctly on the whole reached space. The first-band algebra is dense here. Formula (2) of UD2 recovers the cometric from the action on products. The lower bounds therefore apply even to a small generating space, provided the full operator action is retained. They do not follow from equality of compressed static band data alone and they concern no stochastic requirement on matrix entries. Uniform rescaling of all the metrics can enlarge their geometric length scale arbitrarily while keeping \(a>0\) fixed and changing the energy cutoff by the inverse squared length factor.

For instance, acting on \(e^{i(\theta_1+\theta_2)}\) gives the multiplier \(2+2\rho\cos\psi(t)\) on that product, while the analogous product with \(\theta_3\) gives \(2+2\rho\sin\psi(t)\). Thus generator action on just two products already distinguishes the variable coefficient in this family.

The [finite symbolic checks](duality_curvature_checks.py) evaluate the four-dimensional Christoffel contraction in (2), test nonzero determinant values from (5) for \(0\le k\le5\), and verify 1,296 Fourier double commutators in the nearest-neighbor example. The specialization to positive integer arguments in the determinant check tests its nonvanishing as a polynomial. Rational independence of the exponential parameters is imposed separately in the proof.
