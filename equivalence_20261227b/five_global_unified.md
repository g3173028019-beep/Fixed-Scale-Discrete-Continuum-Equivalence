# A simultaneous topological transfer and graph growth theorem in all dimensions above two

## 1. Conclusion

**Theorem GU.** Fix any closed connected smooth manifold of dimension \(d\ge3\). On a residual set of its smooth metrics, simultaneously for every positive heat time \(\tau\), let \(f\) be the normalized real first nonconstant eigenfunction. Any stationary reversible positive-mass countable chain matching the reduced fifth array
\[
          \int f\,(e^{-i\tau L}f^2)(e^{-j\tau L}f^2)
                    =\mathbb E[G(X_{-i})^2G(X_0)G(X_j)^2]
                        \qquad (i,j\text{ positive integers})
\]
with a gap below the unit and \(G\in L^{5+\epsilon}\) for some \(\epsilon>0\) must satisfy
\[
        \limsup_{R\to\infty}
          \frac{\log(V_x(R)+E_x(R))}{\log R}\ \ge\ \frac{2d}{d+2}
                                                    \quad\text{at every site }x .
                                                                    \tag{U1}
\]
The graph is the support of the step, \(V_x(R)\) counts sites of its graph ball, and \(E_x(R)\) counts undirected nonloop edges between those sites. For bounded degree the edge term can be dropped. The same proof excludes coordinatewise closures at any fixed common bounds on the root mass from below, gap from below, \(L^{5+\epsilon}\) norm from above and \(V_x(R)+E_x(R)\le C(1+R)^p\) for a fixed \(p<2d/(d+2)\). No eigenprobe relation on \(G\) is needed for this array exclusion.

A positively separated bounded-jump line has exponent at most one, giving impossibility. For the complete first-band problem with normalized eigenprobes, a fixed spectral floor \(\ell\in[-1,0]\) and an upper complementary cap \(\theta<b=e^{-\tau\lambda_1}\), the allowed caps for fitting each finite list of one fixed generic smooth record through five on such a line with common geometry are exactly
\[
                       \boxed{\theta\ge b_2,\quad
                                \theta>K_{5/2}^{\ell}(b)} .       \tag{U2}
\]
Here \(b_2=e^{-\tau\lambda_2}\). The same statement holds for arbitrarily accurate fitting on each finite list. The common geometry may be chosen for the given time and cap. Proof of (U2) is by [IE](five_global_endpoint.md) with the exclusion (U1) in place of GE, and [EP5](lead_endpoint.md) for sufficiency. Use the common residual square cyclicity from [EC](../dimensions_20261227/generic_cyclicity.md) so the smooth second line is occupied. The sufficiency does not require unbounded competitors, and the necessary part also applies when the candidates have integrable measured words without individual amplitude bounds.

## 2. Proof architecture

This version of the transfer uses a reciprocal scale on the two regions. It sharpens [G4](five_global_transfer_draft.md), [G3](five_global_three.md) and [GH](five_global_higher.md) to the exponent in (U1). The same interface approximation, angular Fourier determinant and operator interpolation estimates are used below with their parameters made explicit. The method does not apply at \(d=2\). The comparison always uses fixed positive spacing and a single given heat step.

Take any \(1\le p<2d/(d+2)\) and choose a small \(\delta>0\) satisfying
\[
      \delta<1,\qquad
               p\big(d+2+\delta+\delta/(2d)\big)<2d .
\]
Here \(\delta\) denotes a scale exponent and is distinct from the background Fourier perturbation in (X2) of [GEA](five_genuine_angular.md). Put
\[
   M=\lceil K^{d+\delta}\rceil,\quad E_*=K^{2+\delta/d},\quad
   R=\lfloor K^{d+2+\delta+\delta/(2d)}\rfloor,\quad
   z_K=K^{-2-\delta/2},\quad a=1+\delta/(12d).
\]
The \(n\asymp K^{2d}\) output pairs and directions are those of (X2)–(X7), using the horizontal and angular construction in the actual dimension \(d\). We have
\[
 E_*^{d/2}=o(M),\quad ME_*\gg R,\quad M\log K=o(R),\quad R^p=o(n),
\]
and, with strict power slack,
\[
 \frac{R z_K^a}{\log K}\gg M z_K K^2\asymp K^{d+\delta/2}
                                    \gg K^d\log K .               \tag{U3}
\]
For the first comparison of (U3) the exponent difference is
\(\delta/(2d)-(2+\delta/2)\delta/(12d)>\delta/(4d)\).

For a hypothetical interior set of smooth metrics fitting the bounded class at some time in a compact positive range use the cover in [GEG](five_genuine_growth.md), anchored at the given root. At resolution \(e^{-cR}\) through waits \(O(M)\) its logarithmic size is \(O(R^{1+p})\). Apply the common-node interpolation in [GEA, Section 4](five_genuine_angular.md) to recover the raw time-one entries at every pair of delays from \(M\) to \(2M\). The node count is \(O(E_*^{d/2})\), so the grid cost is \(O(R^2)\) in the logarithm, absorbed in the existing bound. The coefficient and Lipschitz loss is at most \(\exp(O(M\log K))\) while the high tail is at most \(\exp(-c'M E_*)\). Thus the desired exponential covering radius persists with a smaller fixed constant. The inverse-function volume argument of [GE](five_genuine_entropy.md) forces every minor of size \(l=\lfloor n/3\rfloor\) of this Jacobian along \(n\) directions of polynomial size in a fixed \(C^k\) norm to be at most \(\exp(-c Rl)\), since \(R^p=o(n)\). This is the interior input of the slab argument.

## 3. Reciprocal scaling on the interior and exterior

Embed a two-sided \(\mathbb T^{d-1}\) collar in a coordinate ball by the tube induction of GH. Identify the slab with \(I=\mathbb T^{d-1}\times[0,\pi]\). Use the perturbed metric \(g_I\) of (X2) there, and an exterior metric \(g_E\) on the closed complement with collars exactly equal to the fixed flat product near both interfaces. The actual metrics inside and outside are
\[
                              g_I/z,\qquad z g_E
\]
for small positive \(z\). Multiplying the energy and mass forms by the common factor \(z^{d/2}\) gives
\[
                 z\mathfrak a_I+z^{d-1}\mathfrak a_E,\qquad
                     \mathfrak m_I+z^d\mathfrak m_E .           \tag{U4}
\]
In particular no fractional power occurs, even in odd dimension. For a physical spectral parameter \(w\), the two bulk equations have spectral parameters \(w/z\) and \(w z\). The eliminated interior form is
\[
            \mathfrak a_I-(w/z)\mathfrak m_I+
                z^{d-2}\operatorname{tr}^*N_E(w z)\operatorname{tr}. \tag{U5}
\]
The bulk source for the physical resolvent is \(f_I/z\) inside and \(z f_E\) outside. For the scaled resolvent at \(s=w/z\) the sources are \(f_I,z^2 f_E\). This determines the correct continuing boundary source in (U5) as in Section 1 of [the sector estimate](five_global_sector.md).

For the physical heat contour choose \(\pi/(2a)<\theta_0<\psi<\pi/2\). On \(|\arg z|\le\theta_0,\ \arg w=\pm\psi\), both \(w/z\) and \(w z\) have arguments at angular distance at least \(\psi-\theta_0>0\) from the positive axis, since \(\psi+\theta_0<\pi\). On the joining arc at physical radius \(c|z|\) the interior modulus is a fixed small constant off the first Neumann energies, and the exterior remains below the Dirichlet threshold in modulus. The scale of the exterior trace norm is \(\sqrt{1+|wz|}\le\sqrt{1+|w/z|}\). Thus the form perturbation through the boundary in (U5) costs \(O(|z|^{d-2})\) in this sector. The physical heat estimate is polynomial in \(1/|z|\), exactly as in Section 3 of the sector calculation. The argument uses the decay of the positive integer heat powers on the right-sector contours, which is uniform over the growing waits. For powers of a fixed inverse of \(|z|\) in the high Sobolev estimate of GH, the possible exterior dual-source loss is now \(|z|^{-(d-2)}\), still polynomial.

For the scaled low contours take the two cuts \(A,A'\) in G4 at distances at least \(c K^{2-d}\) from the Neumann levels, available by polynomial counting. At \(|z|\le4 z_K\) we have \(|wz|=|z^2s|=O(z_K^2 K^2)=o(1)\). The squared trace loss in (S2) of the sector calculation is \(O(K^{d-1})\), with \(O(K^{d-2})\) from the nearest normal denominator and \(O(K)\) from the horizontal weight. Therefore the entire relative boundary perturbation in (U5) costs at most
\[
         C K^{d-1} z_K^{d-2}
                     =O(K^{3-d-(d-2)\delta/2})=o(1)
\]
in every dimension \(d\ge3\). Inverse-polynomial Fourier parameters handle the remaining interior perturbations. The contour projections and their ranks continue at zero in \(z\) itself, with the exterior harmonic extension and the stated Neumann values on the interior. The fixed contours at the two lowest Neumann energies work independently of \(K\) for all small enough \(|z|\). The low weighted projections, first mode and first derivatives have the bounds of the sector proof with \(\exp(O(K^d\log K))\) cost.

## 4. Transfer of the raw estimate and final comparison

On a small fixed real interval of \(z\), the [interface proof](five_global_interface.md) uses the fixed flat product at the end of the smoothing cutoff, now multiplied by \(z\) in the exterior. Both limiting scale factors are uniformly positive there. The simple-branch construction works in dimension at least three. Its tangential estimates use the fixed \(d-1\) horizontal coordinates, with the changes in GH Section 2 in dimensions above four. At the finite Fourier approximation use the accuracy and contour exponents \(A_0,\ldots,A_0+4\) of GH with \(A_0=5d+10\), so \(lR=o(K^{A_0})\). All inverse-polynomial radius choices can be made before the thickness exponent is fixed. Thus the same propagation yields on that real interval the raw-minor bound \(\exp(-c Rl/\log K)\). The sector continuation in (U5) yields \(\exp(-c' Rl z_K^a/\log K)\) for \(z_K\le z\le2z_K\).

For completeness the higher-dimensional estimates required here only concern supremum bounds for the first mode and the product estimate when replacing this mode in the trilinear integral. In the smoothed path at polynomial thickness all fixed-order derivative estimates have polynomial costs. The physical layer limit uses the tangential first-mode estimates through the fixed extra number of orders greater than \((d-1)/2\) in (I3), with one derivative in the normal direction, giving the required supremum. Restricted traces are controlled by finite-frequency extension against the Dirichlet estimates of GH. In the complex sector use tangential flows preserving each interface and the scaled dual form estimates after (U5). These steps use no continuation of a high spectral projection at the exterior negative time.

The number of low actual nodes through \(A'\) is \(O(K^d)\), so the Hermite correction in G4 Section 5 has degree less than \(M\) and makes the same comparison between the scaled low Jacobian and that of the raw observations. Use cutoff widths \(c K^{2-d}\) in scaled energy. The log coefficient bound is \(M z(A+C K^{2-d})+O(K^d\log K)\). The two strict inequalities in (U3) give the required separation of scales. The transformed Jacobian is within \(\exp(-c K^{d+\delta/2})\) of rank at most \(l-1\), whereas the analytic low family costs \(\exp(O(K^d\log K))\) per row. Hence its full determinant, continued to zero and then to the complex Fourier parameter disks, has the Cauchy coefficient upper bound \(\exp(-c' n K^{d+\delta/2})\). The flat Neumann angular calculation (X7) gives the incompatible lower bound \(\exp(-C n K^d\log K)\) as explained in Section 3 of G4.

Thus there is no interior set fitting the bounded class at some time in the chosen compact range. Its preimage is relatively closed on the simple-first region. Countable choices of the bounds, exponent \(p<2d/(d+2)\), moment exponent above five and compact time interval suffice, as in GEG and GEA. Every possible violation at any one fixed site would be included in one of those classes. This proves GU. \(\square\)

The proof concerns individual records at arbitrary positive times, with a possible different comparison at each time. It makes no assumption of a common semigroup on an unobserved space.
