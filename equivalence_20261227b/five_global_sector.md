# Holomorphic reference on a four-dimensional slab

This note supplies the resolvent estimates for [G4](five_global_transfer_draft.md). The apparent degeneration of the volume must be handled separately on the two sides of the interface. All norms below use fixed reference metrics unless a scale is displayed.

## 1. Forms, restrictions and the exterior problem

Write \(I=\mathbb T^3\times[0,\pi]\), let \(E\) be the closed exterior, and identify the two copies of their common boundary \(\Sigma\). All components of \(E\) meet \(\Sigma\). The interior metric is the small deformation of [GEA, (X2)](five_genuine_angular.md), without the scale \(1/z\). At the origin of those deformation parameters its Neumann operator \(L_I^0\) is \(-\sum G_{ij}\partial_i\partial_j-\partial_y^2\). Our exterior metric is fixed, smooth, and product near the boundary. Use ordinary (not probability-normalized) energy and mass forms \(\mathfrak a_I,\mathfrak a_E,\mathfrak m_I,\mathfrak m_E\). The physical operator \(L_z\) is determined by
\[
           z\mathfrak a_I+z^2\mathfrak a_E,\qquad
                      \mathfrak m_I+z^2\mathfrak m_E
\]
on pairs in \(H^1(I)\oplus H^1(E)\) with common trace. For complex \(z\) the expressions below define continuation of the real operators or their matrix elements, and the test functions in weak equations can be conjugated when estimating norms. Pairings for analytic continuation are bilinear. The mass of 1 stays bounded away from zero for all sufficiently small \(|z|\).

For \(T\ge1\), use the scale norm \(\|u\|_{1,T}^2=\|\nabla u\|_2^2+T^2\|u\|_2^2\). Write \(\mathcal B_T\) for the boundary space with squared norm
\[
           \sum_{k\in\mathbb Z^3}(T^2+|k|^2)^{1/2}
                                    |\widehat b(k)|^2
\]
summed over both boundary components. The trace and extension bounds \(H^1_T\to\mathcal B_T\) and back are uniform. On a fixed collar the one-dimensional estimate at \(q=(T^2+|k|^2)^{1/2}\) is \(q|v(0)|^2\le C\int(|v'|^2+q^2|v|^2)\), obtained by averaging the fundamental theorem of calculus over an interval of length comparable with \(1/q\). For extension use \(e^{-qt}\) times a fixed cutoff in that collar. Metric equivalence only costs fixed constants.

Use \(w\) for the physical spectral parameter. For \(|\arg w|\ge\psi>0\) or \(|w|\) below half the first exterior Dirichlet energy, put \(T_E=(1+|w|)^{1/2}\). The exterior Dirichlet inverse of \(\mathfrak a_E-w\mathfrak m_E\) is bounded from the dual zero-trace scale space to the zero-trace scale space at \(T_E\), by the spectral theorem and \(\sup_{\lambda\in\sigma_D}(1+|w|+\lambda)/|\lambda-w|\le C_\psi\). Use a trace extension followed by this inverse to solve the homogeneous equation with boundary \(b\). Its \(H^1_{T_E}\) norm is bounded by \(C_\psi\|b\|_{\mathcal B_{T_E}}\). Pair the solution against a trace extension to define the exterior Dirichlet-to-Neumann form \(N_E(w)\). It is independent of the extension and bounded by \(C_\psi\) between \(\mathcal B_{T_E}\) and its dual. The same argument gives the inhomogeneous solution and boundary functional for a source in the scale dual. These maps are holomorphic off the Dirichlet spectrum. One may use a fixed extension locally for holomorphy and the scaled one for the norm estimate.

For the physical resolvent on an \(L^2\) input \(f=(f_I,f_E)\), solve in the exterior with source \(f_E\) and the interior trace. Elimination leaves, after division by \(z\), the interior form
\[
        \mathfrak a_I-(w/z)\mathfrak m_I+
                           z\,\operatorname{tr}^*N_E(w)\operatorname{tr}. \tag{S1}
\]
The source is the interior pairing of \(f_I/z\), with \(z\) times the boundary functional of the zero-trace inhomogeneous exterior solution, using the opposite sign on moving that term to the right. This follows by decomposing a global test into its interior part, an exterior trace extension and a zero-trace exterior test. For the resolvent of the scaled operator \(L_z/z\) at \(s\) take \(w=zs\) and replace the physical source by \(zf\). The interior source is now \(f_I\), the exterior source \(z f_E\). This last formulation is regular at zero.

## 2. The small disk and two Neumann contours

Choose \(A,A'\) as in Section 3 of G4. For either cut \(B\) use the boundary of the rectangle \([-1,B]+i[-1,1]\) in the \(s\) plane. For each \(s\) there equip the interior form domain with the squared norm
\[
           \sum_{\lambda\in\sigma(L_I^0)}
                           |\lambda-s|\,|u_\lambda|^2 ,
\]
using the complete orthonormal Fourier–Neumann basis and counting multiplicities. This norm and the fixed \(H^1\) norm are equivalent with at most polynomial costs by the gaps at the cuts. The inverse of the unperturbed interior form has norm one from this dual to this norm. The squared trace bound from this norm to \(\mathcal B_1\) is at most
\[
       C\sup_k\sqrt{1+|k|^2}
           \sum_{j\ge0}\frac1{|k^{\mathsf T}G k+j^2-s|}\le C K^3. \tag{S2}
\]
Indeed each normal cosine has uniformly bounded endpoint values. For \(|k|\le C' K\), the closest normal energy costs \(O(K^2)\), and all other terms through \(O(K)\) cost \(O(\log K)\) by separation of the integer squares. The remaining tail sums by comparison with \(j^{-2}\). For \(|k|\gg K\) the sum is \(O(|k|^{-1})\) by direct integral comparison. This estimate uses full separation only in the normal direction.

For \(|z|\le4 K^{-3.1}\) we have \(|zs|=O(K^{-1.1})\). The exterior inverse and boundary map are bounded at fixed scale and analytic. The last term in (S1) costs at most \(C|z|K^3=o(1)\) by (S2). The small cometric perturbations cost a polynomial in \(K\) times their \(L^\infty\) coefficient change, since the approximating forms are in divergence form. All Fourier parameters have polynomial frequencies and number of modes. Choose their common inverse-power radius small enough to make this change negligible, uniformly also for complex perturbations. The Neumann series therefore gives an analytic scaled resolvent through \(z=0\) on both contours, with norms \(L^2(I)\oplus L^2(E)\to H^1(I)\oplus H^1(E)\) polynomial in \(K\). The same estimate holds on the two nearby vertical sides with cuts shifted by \(|\delta B|\le c' K^{-2}\), for sufficiently small \(c'\), by exactly the same proof.

At zero this continued resolvent takes \(f_I\) to the Neumann interior solution and the exterior harmonic extension of its trace, independently of \(f_E\). The contour projections at zero are therefore idempotent with rank equal to the selected Neumann multiplicities. For positive real \(z\) they are ordinary spectral projections on the space of bulk functions, identified with the direct sum of the two fixed \(L^2\) spaces for each such \(z\). Norm continuity on this fixed space gives the same ranks for all \(0\le z\le4K^{-3.1}\) and the small real deformations. There are \(O(K^4)\) modes through either scaled energy cut and no spectrum in the stated neighborhoods of the cuts.

The same argument on fixed scaled circles around 0 and 1, and a fixed rectangle containing just these two Neumann levels, works for \(|z|\le z_0\) with \(z_0>0\) sufficiently small independent of \(K\). For real inputs the first positive eigenvalue is simple, near 1 in scaled energy. Project a fixed smooth function supported in the interior with nonzero first cosine coefficient, then divide by its bilinear norm in the normalized mass. At zero this gives the normalized Neumann eigenfunction. The norm is bounded away from zero on the smaller complex chart by uniform smallness of the perturbations. This defines \(f_z\) analytically. In (G4), polynomial weighting on the low contour and Cauchy estimates in the Fourier directions give magnitude \(\exp(O(K^4\log K))\) per entry and per first derivative. Indeed the contour resolvents have polynomial cost, and in dimension four the continuous embedding \(H^1\subset L^4\) on the two fixed pieces gives the \(L^2\) bound for the input square and bounds the final triple integral by Hölder. Only the interior contributes to normalized integrations at \(z=0\).

## 3. A sector for the actual heat powers

Choose \(\pi/(2a)<\theta<\psi<\pi/2\) for \(a=1.05\). Take \(0<|z|<z_0,\ |\arg z|\le\theta\). For the physical heat contour use the rays of arguments \(\pm\psi\) outside radius \(c|z|\), joined by the right circular arc through positive real part at that radius. Choose \(0<c<1/4\). The arc excludes the zero mode, whose projection is added separately. Put \(T_I=(1+|w/z|)^{1/2}\). On the rays the distance of the argument of \(w/z\) from the positive axis is bounded below by \(\psi-\theta\). On the arc it has modulus \(c\), uniformly off the Neumann energies. Thus the interior resolvent of \(L_I^0-w/z\) is bounded from the scale dual at \(T_I\) to its scale space, by the same spectral estimate as in Section 1. The interior deformation has small relative form norm there. Since \(T_E\le T_I\) when \(|z|\le1\), the last term of (S1) has relative norm at most \(C|z|\) by the boundary trace bound at \(T_I\). The exterior estimate applies on both rays and the arc by shrinking \(z_0\) once. The two inverses therefore give a physical resolvent \(L^2\to H^1\) of norm \(O(|z|^{-1})\), uniformly on this contour. This bound follows directly from (S1) and the norm of the interior source, then from the exterior estimate with the resulting trace.

For every integer \(i\ge1\), the contour integral with weight \(\exp(-i w)\), with \(i\) the positive integer index, is bounded by \(C|z|^{-1}\) since the rays have strictly positive cosine. It represents the nonconstant heat on real positive \(z\), by the spectral theorem and the location of the first mode. The added constant projection is an analytic bounded map from the bulk spaces by the normalized mass formula. The resulting operators extend holomorphically throughout the sector. Although the arc radius for the estimate uses \(|z|\), near each point one can hold that radius fixed by contour deformation in a smaller annulus satisfying the same bounds. This gives the asserted local holomorphy. These statements apply also for the small complex Fourier parameters, by the same Neumann estimates. Thus each raw array entry and each of its selected first derivatives have size at most \(K^C|z|^{-C}\), with common fixed \(C\), by the Sobolev product estimates and a Cauchy circle in the direction parameter. In particular the powers as large as \(2M\) do not cost \(\exp(CM)\) on this sector.

## 4. Propagation into the small disk

Suppose the \(l\)-minors of the raw derivative array are bounded by \(\exp(-c lR/\log K)\) on a fixed positive real subinterval of \((0,z_0)\), uniformly in the two small real Fourier parameters. Use the squared determinant of each minor, multiplied by a sufficiently large integral power \(z^{C'l}\), to remove the possible growth at zero. Their bound throughout the sector is now \(\exp(O(l\log K))\) by the entry estimate and polynomial size of the minors. Propagate the small bound to the compact arc of radius \(r_*<z_0\), angles \(|\arg z|\le\pi/(2a)<\theta\), by the fixed-disk interpolation of GE Section 6, using overlapping disks. This costs only a fixed factor in its exponent. In the enclosed angular sector use the harmonic function \(\Re((z/r_*)^a)\), which is zero on the radial sides and lies in \([0,1]\) on the arc. The maximum principle applied to the log modulus minus its global upper bound plus a small fixed multiple of \(lR/\log K\) times that harmonic function gives a nonpositive upper bound inside. This follows also by first excluding a small disk at the vertex, using the uniform upper bound there and letting the small disk shrink.

Undoing the normalization and taking square roots gives, for \(z_K\le z\le2z_K\),
\[
               |\text{minor}|\le
                  \exp(-c' l K^{4.645}/\log K).
\]
The terms \(O(l\log K)\) are absorbed by \(R z_K^a/\log K\). This establishes the sector transfer used by G4.
