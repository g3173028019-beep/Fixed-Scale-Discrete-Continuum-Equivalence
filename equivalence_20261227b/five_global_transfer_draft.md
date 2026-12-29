# The genuine fifth array on every closed smooth four-manifold

## 1. Main assertion

**Theorem G4.** On any fixed closed connected smooth four-manifold \(X\), there is a residual set of smooth metrics, simultaneous over all \(\tau>0\), for which [GE](five_genuine_entropy.md) holds. In particular, for a normalized real first nonconstant eigenfunction \(f\), its reduced fifth array
\[
        \mathcal W_{ij}=\int f\,(e^{-i\tau L}f^2)(e^{-j\tau L}f^2),
                   \qquad i,j\in\mathbb N_{>0},                 \tag{G1}
\]
is outside the coordinatewise closure of reversible stationary line data of the form

 \[\mathbb E[G(X_{-i})^2 G(X_0)G(X_j)^2]\]

with fixed separation, jump bound, upper spectral gap and \(L^{5+\epsilon}\) probe bound, for any \(\epsilon>0\). Here \(L\) is the nonnegative Laplacian, integrals on closed manifolds use probability volume and \(i,j\) in the exponent are integer waiting times.

Combining G4 with [IE](five_global_endpoint.md) and [EP5](lead_endpoint.md), the common upper complementary spectral caps \(\theta<b\) admitting exact fitting on every finite list of the first-band record through five are exactly
\[
                   \theta\ge b_2,\qquad \theta>K_{5/2}^{\ell}(b)
\]
for any prescribed spectral floor \(\ell\in[-1,0]\), using the notation of IE. The same holds for arbitrarily accurate finite fitting. The probes are normalized eigenprobes and the family has common geometry, chosen for the specified step and cap. The lower bound applies to unbounded competitors with the tested words absolutely integrable. The upper construction uses bounded probes in each comparison.

The key point is to reach a flat Neumann slab without assuming that \(X\) carries a flat metric or a fibration. All changes of reference geometry below are for proving empty interior on the **smooth source side**. The microscopic spacing and the tested heat step are fixed in each excluded comparison.

## 2. The scales and the proof

Use the Fourier calculation [GEA, Sections 1–3](five_genuine_angular.md) with \(d=4\), \(m=3\), and the large integer \(K\) there. We need its cometric perturbations (X2), its \(n\asymp K^8\) output pairs and \(n\) chosen direction fields. The degree, energy filter and observation times will be specified anew. Write
\[
  R=\lfloor K^{7.9}\rfloor,\quad M=\lceil K^{5.4}\rceil,\quad
  z_K=K^{-3.1},\quad a=1.05,\quad
             R z_K^a\asymp K^{4.645},\quad M z_K K^2\asymp K^{4.3}.
                                                                    \tag{G2}
\]
We prove the following chain of bounds.

1. A hypothetical interior set of eligible smooth metrics forces every minor of size \(l=\lfloor n/3\rfloor\) of the Jacobian of the **raw time-one** array at waits \(M\le i,j\le 2M\) in the selected \(n\) directions to be at most \(\exp(-c R l)\), provided the directions have polynomial size in a fixed smooth norm.
2. On a product slab \(\Omega=\mathbb T^3\times[0,\pi]\) in \(X\) use the reference metric of (X2) multiplied by \(1/z\). Leave the exterior fixed. The argument in [the interface note](five_global_interface.md) transfers the minor bound to this discontinuous reference for \(z\) in a small fixed positive interval at a cost of only a factor \(O(\log K)\) in the exponent. It goes through smooth layers of inverse-polynomial thickness. This is where quantitative control of the removal of a layer is needed.
3. The sector and projection estimates in [the sector note](five_global_sector.md) permit continuation to \(z_K\le z\le2z_K\) at a further factor \(O(z_K^{-a})\). The loss still leaves an exponent per row of order \(K^{4.645}/\log K\). The same estimates continue two isolated low-energy contours all the way to \(z=0\), where they are exactly the Neumann contours on the slab.
4. At small real \(z\), polynomials using only waits \(M,\ldots,2M\) recover a prescribed compressed low-energy Jacobian to error \(\exp(-cK^{4.3})\). They are adapted to the actual nodes and held fixed when taking the differential. We transfer the small determinant of this compressed Jacobian analytically to \(z=0\). This last continuation uses the low projections only, with analytic cost \(\exp(O(K^4\log K))\) per row. At \(z=0\) the lower bound of GEA contradicts the result.

Only step 1 uses the competitor or the variable time. No statement is made that a microscopic model realizes data on the auxiliary discontinuous reference.

## 3. Interior hypothesis and slab limit

Fix the line and compact time bounds of GEA. On a hypothetical smooth interior ball of metrics, take a slightly smaller neighborhood and a sufficiently large fixed smooth norm \(C^k\). The raw array \(\mathcal Y\) at time 1 and waits \(M\le i,j\le2M\) has a uniform cover by \(\exp(O(R^2))\) balls of radius \(\exp(-cR)\). Use GEA Section 4 with the energy cut \(K^{2.55}\) and remove the power \(\lfloor M/(2\tau_+)\rfloor\) at zero. The number of common nodes is \(O(K^{5.1})=o(M)\), interpolation costs \(\exp(O(M\log K))\), and the high energy tail has size \(\exp(-cM K^{2.55})\), with \(MK^{2.55}\gg R\). A grid of the nodes and one time has logarithmic cost \(O(K^{5.1}R)\). Thus GE Section 4 applies to all the indicated raw rows at once. For any list of \(n\) directions with \(C^k\) norm bounded by a fixed power of \(K\), fewer than \(l/2\) singular values of this Jacobian can exceed \(\exp(-c'R)\), since the inverse-function argument would otherwise give \(\exp(c'' Rl)\) required balls. All other costs per row are \(\exp(O(M+\log K))\). This proves the first bound in Section 2.

A standard two-torus in \(\mathbb R^3\) has trivial two-dimensional normal bundle in \(\mathbb R^4\). The boundary of a tube is \(\mathbb T^3\), with two-sided collar \(\Omega\) inside a coordinate ball of any closed four-manifold \(X\). Write \(E\) for its closed exterior. Use (X2) of GEA in \(\Omega\), with angular variable \(y\in[0,\pi]\), background parameters \(\alpha,\delta\) and individual direction \(v\). Use a fixed smooth exterior metric with matching product collars at the flat background. The scaled reference is \(g_I/z\) inside and \(g_E\) outside, with ordinary energy and mass forms after a common scaling
\[
                  z\mathfrak a_I+z^2\mathfrak a_E,\qquad
                        \mathfrak m_I+z^2\mathfrak m_E.
\]
Functions have matching traces, and the probability normalization uses the mass of 1. Take the parameters at most \(K^{-C}\) for a sufficiently large fixed \(C\).

Choose \(A\in[a_0K^2,(a_0+1)K^2]\), \(A'\in[(a_0+3)K^2,(a_0+4)K^2]\) at distance at least \(c K^{-2}\) from all Neumann reference energies, by counting \(O(K^4)\) eigenvalues there. The constant \(a_0\) is large enough for all low intermediate shifts of (X6). Use ordinary polynomials \(p_i\) in the scaled energy, interpolating 1 at the chosen energy and zero at the other distinct energies through \(A\), with two vanishing derivative orders everywhere. The degrees are \(O(K^4)\) and their bounds on \(|s|\le3(A'+1)\) are \(\exp(C K^4\log K)\) by the algebraic separation in GEA.

For the piecewise Laplacian \(L_z\), normalized first eigenfunction \(f_z\) and the selected \(n\) cross pairs, take
\[
  D_i=\mathbf1_{[0,A]}(L_z/z)p_i(L_z/z),\qquad
  \mathcal A_{ij}=\int f_z (D_i f_z^2)(D_j f_z^2).
\]
At the Neumann reference \(z=0\) the derivative and coefficient calculation is exactly (X5)–(X7). Even angular Fourier functions on the doubled circle restrict to the Neumann problem, and the perturbations preserve horizontal inversion symmetry. This accounts for the horizontal sign degeneracy. Products of the prescribed energy polynomials with the spectral cut have exactly the required jets at all unperturbed energies, including the zero jets above the cut. Thus the squared determinant of the \(\mathcal A\)-Jacobian at zero has the coefficient of \(\alpha^{4n}\delta^{2n}\) bounded below by \(\exp(-C n K^4\log K)\).

## 4. Transfer through the interface and down the sector

The detailed [interface proof](five_global_interface.md) starts by inserting a smooth layer of inverse-polynomial thickness between the two metrics on a fixed small positive interval of \(z\). It uses tangential Galerkin restriction on that layer and its traces. Tangential elliptic estimates, requiring no uniform bound on the normal derivatives of the coefficients, give negligible errors on selected first derivatives. In the finite tangential space the layer equation extends analytically to zero thickness after a change of variables and rescaling the extra test equations. The conclusion of that proof is
\[
          |\text{raw minor of size }l|
                      \le \exp(-c lR/\log K)
\]
for the discontinuous reference at real \(z\) in a fixed small positive interval, uniformly in the prescribed small real Fourier parameters. Its path and heat estimates use the weak form spaces and \(H^1\subset L^4\) in dimension four.

The [sector and projection proof](five_global_sector.md) gives the following consequences.

* For \(z_K\le z\le2z_K\) the raw minors have size at most \(\exp(-c l K^{4.645}/\log K)\).
* The scaled contours around \([0,A]\) and \([0,A']\) continue analytically through \(z=0\) on the disk \(|z|\le4z_K\). On positive real \(z\) their ranks are \(O(K^4)\), and both cuts have clear gaps of at least \(c K^{-2}\) in scaled energy. The crucial trace norm squared in the resolvent energy space is \(O(K^3)\), so \(z_K K^3=o(1)\).
* The low array \(\mathcal A\) of Section 3 and its selected first derivatives are holomorphic on this disk and in inverse-polynomial parameter disks about zero, with bounds \(\exp(CK^4\log K)\). At zero they coincide with the stated Neumann calculation.

These are separate continuations. The first uses positive heat powers on a sector, and the second uses only isolated contours in scaled energy. The excluded exterior heat at negative real \(z\) is never evaluated.

## 5. Recovering the low contours and their differentials at small real scale

Let \(\mathcal Y\) be the raw array at waits \(M,\ldots,2M\). All derivatives below use the chosen \(n\) directions at a fixed real metric of the small scaled family, \(z_K\le z\le2z_K\). The exterior power of order \(l\) of its Jacobian has norm bounded by the largest minor times \(\exp(O(l\log K))\), since its numbers of rows and columns are polynomial. Thus its \(l\)-th singular value is at most
\[
                      \exp(-c K^{4.645}/\log K).                 \tag{G4}
\]
We will transform the rows by a matrix of norm \(\exp(O(K^{4.3}))\) while approximating the desired low Jacobian. The strict inequality between these exponents is needed even after the determinant estimate available at the start.

### 5.1. A polynomial matching values and first derivatives

For the scaled energies \(s\le A'\) use the nodes \(t=\exp(-zs)\). For each of the selected output polynomials \(p_i\), define a new polynomial \(Q_i=t^M q_i(t)\) by Hermite interpolation, so that \(Q_i(e^{-zs})\) agrees to first derivative in \(s\) with \(p_i(s)\) at each actual spectral value below \(A\), and with zero at every other value through \(A'\). The nodes and polynomial coefficients are **frozen at the current metric before differentiation**. There are at most \(O(K^4)\) conditions for each \(i\), since only the distinct actual nodes with repetitions for derivative order one are needed. The degree of \(q_i\) is \(O(K^4)\), smaller than \(M\) for large \(K\).

The following bound is uniform in possible collisions within either group.
\[
             \|q_i\|_{\ell^1\ {\rm coeff}}
                \le\exp\big(M z(A+C K^{-2})+C K^4\log K\big).   \tag{G5}
\]
To check it, use a smooth interpolating function on \(e^{-zA'}\le t\le1\),
\[
                 t^{-M}p_i(-\log(t)/z)\chi(t).
\]
Here \(\chi=1\) above the multiplier interval corresponding to the gap about \(A\), and \(\chi=0\) below it. The interval length is at least an inverse polynomial. If \(J=O(K^4)\) is larger than the number of interpolation conditions, a \(C^J\) cutoff suffices. Use the rescaled normalized integral of \(x^J(1-x)^J\) on the unit interval. All derivatives through order \(J\) cost at most \(\exp(CJ\log K)\) by the binomial formula and the inverse-polynomial scaling, with constant values outside. On the retained support \(t^{-M}\) costs at most \(\exp(Mz(A+CK^{-2}))\), with its first \(J\) derivatives costing at most the extra \(\exp(CJ\log K)\). The composed polynomial has the same derivative bound up to the factor \(\exp(CK^4\log K)\), by the bounds of Section 3 and Cauchy on inverse-polynomial circles contained in the log chart. The divided-difference simplex formula and the Newton product bound from GEA, Section 4, prove (G5). No inverse spacing between two actual levels in the same group is used.

### 5.2. A derivative bound without internal spacings

Let \(D_i=\mathbf1_{[0,A]}(L_z/z)p_i(L_z/z)\). For the value and each selected first derivative at the metric in question,
\[
                  Q_i(e^{-L_z})-D_i
                  =O_{L^2\to H^1}\big(\exp(-cK^{4.3})\big).     \tag{G6}
\]
Use fixed bulk norms. On the portion of the difference through the cut \(A'\), both the value and derivative are zero. To see this, use separate disjoint circles for the finitely many distinct actual spectral values inside the two cuts. The difference of the two scalar functions vanishes to order at least two at the center of each. The resolvent has a simple pole there even for multiple eigenvalues, and its first derivative has pole order at most two by the inverse derivative formula on the fixed weak form domain. Thus every residue at order zero and one vanishes. This reasoning needs no bound on the radii of the individual circles.

For the remainder use the heat contour on the two rays \(w=z A'+t(1\pm i)\), \(t\ge0\), enclosing the physical levels above the outer cut. The unperturbed form resolvent between the dual and primal energy norms has polynomial cost by the spectral bound
\[
                  \sup_{\lambda\in\sigma(L_z)}
                     \frac{1+\lambda}{|\lambda-w|}\le K^C .
\]
Indeed the initial real gap is at least \(c z K^{-2}\), and at greater distances the imaginary part controls the intervening real shift. The physical metric, masses and energy norm in the fixed bulk spaces cost only polynomial factors in \(K\) at the present \(z\). The inverse derivative formula adds at most a polynomial in \(K,1+t\), since the form coefficients and their direction derivatives have such bounds. Thus integrating each heat power of \(Q_i\) costs at most a polynomial in \(K\) times \(\exp(-M z A')\). This contour also computes its first derivative on the high part, using a sufficiently small neighborhood with the cut still in a gap. Multiplying by (G5) proves (G6), since \(A'-A\ge2K^2\) and \(M z K^2\asymp K^{4.3}\).

Use (G6) and the analytic bounds of Section 4 on the low vectors and normalized first mode. The trilinear pairing in dimension four and its first variations then have the same exponentially small errors, after absorbing \(\exp(O(K^4\log K))\). The resulting Jacobian, with filters \(Q_i\) frozen, is a linear transform of the rows of the raw Jacobian, of norm at most \(\exp(O(K^{4.3}))\) by (G5) and polynomial dimensions. This estimate concerns the transform at the chosen point. It does not differentiate any choice of interpolation nodes or coefficients.

## 6. Conclusion

By (G4) and (G6), the Jacobian of \(\mathcal A\) at each small real \(z\) under consideration differs from a rank-\((l-1)\) matrix by at most \(\exp(-c K^{4.3})\) in operator norm. Its full norm is bounded by \(\exp(C K^4\log K)\) by Section 4. The product of its singular values, hence its absolute determinant, is at most \(\exp(-c' n K^{4.3})\). This holds uniformly over the small real background-parameter rectangle.

Now use only the low analytic family of Section 4. In the rescaled variable \(z/z_K\) the interval of smallness \([1,2]\), the point 0 and the disk of radius 4 are fixed. Propagate the small bound on the squared determinant to \(z=0\) by the fixed-geometry interpolation estimate of GE Section 6. Its analytic cost \(\exp(C n K^4\log K)\) is negligible at this scale. Propagate next in the two complex parameter disks after rescaling by their inverse-polynomial radii. Cauchy's estimate on the coefficient \(\alpha^{4n}\delta^{2n}\) then gives an upper bound \(\exp(-c''nK^{4.3})\), since the radius loss is only \(\exp(O(n\log K))\). This contradicts the coefficient lower bound in Section 3. The preimage for each bounded line class and compact time range therefore has empty interior in the open dense simple-first region. It is relatively closed by continuity and compactness of the time parameter. The countable exhaustion of GEA now proves G4. \(\square\)

The dimension-four argument uses the fixed \(H^1\) to \(L^4\) embedding for uniformly elliptic transmission forms, and the \(O(K^3)\) squared trace loss on the low Neumann cuts. It does not settle arbitrary three-dimensional topologies or the two-dimensional entropy problem.
