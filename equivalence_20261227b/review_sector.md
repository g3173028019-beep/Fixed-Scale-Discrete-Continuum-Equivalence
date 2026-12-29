# Independent audit of the four-manifold sector and determinant transfer

**Verdict.** I found no blocking defect in [the sector proof](five_global_sector.md) or in its use between [the smooth-interface calculation](five_global_interface.md) and [G4](five_global_transfer_draft.md). In particular the \(O(K^3)\) bound is a **squared** trace norm in the spectral contour norm, the sector permits an exponent \(a=1.05\), and the subsequent interpolation loss is smaller than the propagated gain. The argument uses fixed physical reference time one for the smooth array after the variable-time covering step. It does not require a common microscopic transition at different step sizes.

I checked the scaled resolvents, the two distinct continuations, the approximation by late integer waits and the passages between the three notes. For the final spectral-cap statement the separate endpoint and free-prescription theorems are inputs. The present review does not independently reprove those two results.

## 1. Mass scaling and elimination of the exterior

In dimension four the interior metric \(g_I/z\) scales volume by \(z^{-2}\) and energy by \(z^{-1}\) for positive \(z\). Multiplying both forms by \(z^2\) therefore gives exactly the asserted mass and energy coefficients. The fixed underlying space for estimates can be \(L^2(I)\oplus L^2(E)\). Its norm need not be uniformly equivalent to the physical mass norm as \(z\to0\). The elimination calculation below keeps the distinction.

Write \(a_E^w=\mathfrak a_E-w\mathfrak m_E\), let \(H_E(w)b\) be the homogeneous exterior solution with trace \(b\), and \(D_E(w)f_E\) the zero-trace solution with right side \(\mathfrak m_E(f_E,\cdot)\). With an arbitrary trace extension \(J\), set
\[
 \begin{split}
      N_E(w)(b,c)&=a_E^w(H_E(w)b,Jc),\\
      B_E(w)(f_E,c)&=\mathfrak m_E(f_E,Jc)
                                  -a_E^w(D_E(w)f_E,Jc).
 \end{split}
\]
Both are independent of \(J\) by the zero-trace test equations. Each exterior component has nonempty boundary, giving a strictly positive first Dirichlet energy on this compact exterior. For \(T_E^2=1+|w|\), the Dirichlet inverse has a uniform dual-to-primal scale bound on the exterior spectral regions of the sector note. Indeed its exact spectral ratio is \((1+\lambda+|w|)/|\lambda-w|\), bounded on the rays by angular separation and on the small disk by the first Dirichlet gap. The weak form itself is uniformly bounded in these scales. The collar trace and extension maps between \(H^1_{T_E}\) and \(\mathcal B_{T_E}\) then give uniform bounds for \(H_E,N_E,B_E\). To see the powers directly, for \(q^2=T_E^2+|k|^2\) the extension of one Fourier coefficient by a cutoff times \(e^{-q t}\) has squared scale norm \(O(q)\) times the squared coefficient. The reverse trace inequality costs this same \(q\) on the boundary. Ordinary fixed chart constants suffice for both collars.

For the physical resolvent equation \((L_z-w)u=f\), first
\[
                 u_E=H_E(w)\operatorname{tr}u_I+D_E(w)f_E.
\]
Testing against a trace-matched pair and dividing by \(z\) gives the interior equation
\[
 \begin{split}
 \big(\mathfrak a_I-(w/z)\mathfrak m_I\big)(u_I,v)
       +z N_E(w)(\operatorname{tr}u_I,\operatorname{tr}v)
   =z^{-1}\mathfrak m_I(f_I,v)
                  +z B_E(w)(f_E,\operatorname{tr}v).
 \end{split}
\]
In the scaled equation \((L_z/z-s)u=f\), substitute \(w=zs\) and replace \(f\) by \(zf\). The exterior inhomogeneous solution now has factor \(z\), and the interior right side is \(\mathfrak m_I(f_I,v)+z^2 B_E(zs)(f_E,\operatorname{tr}v)\). In particular the boundary source on the interior side is quadratic in \(z\) after this substitution. At zero the resolvent uses the Neumann interior solution and the harmonic extension of its trace, ignoring \(f_E\). This is the asserted analytic limit of the scaled resolvent. The characteristic powers on the two sides would be different in another dimension.

## 2. Scaled Neumann rectangles

There are \(O(K^4)\) unperturbed modes in either cut window enlarged by a fixed fraction. Deleting around each one an interval of radius \(cK^{-2}\) costs at most \(O(cK^2)\) total length. The prescribed windows each have length \(K^2\), so a fixed small \(c>0\) permits both cuts. This also permits right vertical sides shifted by \(|\delta B|\le cK^{-2}/2\) at the price of halving the gap constant.

On a rectangle boundary put \(\lambda_{k,j}=k^{\mathsf T}Gk+j^2\) for \(k\in\mathbb Z^3,\ j\ge0\). In the interior norm \(\sum|\lambda_{k,j}-s||u_{k,j}|^2\), the free weak resolvent has norm one from dual to primal by diagonalization. This norm controls the ordinary \(H^1\) norm at a polynomial cost, since
\[
   \sup_{\lambda_{k,j}}\frac{1+\lambda_{k,j}+|s|}
                                  {|\lambda_{k,j}-s|}=O(K^4).
\]
The only small distances are of order at least \(K^{-2}\) on the right side, and the corresponding energies are \(O(K^2)\).

In the trace estimate the normal cosine factors have uniformly bounded endpoint values. Cauchy–Schwarz at each fixed horizontal frequency therefore gives the **supremum**, over \(k\), of
\[
       C\sqrt{1+|k|^2}\sum_{j\ge0}|\lambda_{k,j}-s|^{-1}
\]
as a squared norm bound to \(\mathcal B_1\). The two boundary components cost a constant factor. For \(|k|\le C_0 K\), take \(j_*\) minimizing \(|j^2-(\Re s-k^{\mathsf T}Gk)|\). The one nearest term costs \(O(K^2)\). For every other index
\[
      |\lambda_{k,j}-s|\ge \tfrac12|j^2-j_*^2|
                                    \ge \tfrac12|j-j_*| .
\]
The terms through a sufficiently large multiple of \(K\) therefore cost \(O(\log K)\) in addition to the nearest one. Beyond that range use the \(j^{-2}\) tail. For \(|k|>C_0K\) with \(C_0\) sufficiently large, comparison with \((|k|^2+j^2)^{-1}\) gives \(O(1/|k|)\) for the sum. Hence the supremum is \(O(K^3)\). In particular the dimension of the horizontal frequency set does not introduce an additional power in (S2).

On \(|z|\le4K^{-3.1}\) one has \(|zs|=O(K^{-1.1})\), so the exterior estimate uses the fixed small disk. The relative boundary perturbation in (S1) has norm \(O(K^{-0.1})\), using the two trace factors exactly once. An \(L^\infty\) perturbation of the interior energy and mass coefficients by \(\epsilon_K\) costs \(O(K^4\epsilon_K)\) in the same norm. A fixed inverse-polynomial parameter radius makes this \(o(1)\), since the angular Fourier counts and frequencies in [GEA](five_genuine_angular.md) are polynomial. The Neumann series works uniformly on both contours and on the shifted sides. Its bounds in fixed bulk spaces are polynomial. Uniform smallness is relative to the unperturbed interior contour norm, independent of the level multiplicities.

At \(z=0\) each unweighted contour projection on the fixed bulk direct sum has the form
\[
                 \begin{pmatrix}
                     \Pi_I&0\\H_E(0)\operatorname{tr}\Pi_I&0
                   \end{pmatrix},
\]
where \(\Pi_I\) is the deformed Neumann projection. This is an idempotent of precisely the interior rank. For real positive \(z\) the same contour gives the physical spectral projection under identification of the two bulk spaces with the physical \(L^2\). Norm continuity gives constant finite rank on the entire real segment, including the small real deformations. The absence of spectrum at all the shifted sides gives a genuine gap of order \(K^{-2}\) at each scaled cut. A fixed small contour at 1 and a rectangle enclosing 0 and 1 at the flat reference have the same argument with a fixed gap. These ranks, together with the constant and positivity of the real operator, identify the simple first branch. A fixed test supported inside the slab with nonzero cosine projection has nonzero squared bilinear mass after projection at zero. That mass stays separated from zero for uniformly small complex perturbations on the low chart. No division by the vanishing exterior mass enters the normalization.

## 3. The actual heat powers on a complex sector

Write \(\theta_0=\pi/(2a)\) with \(a=1.05\), and choose the fixed angles \(\theta_0<\theta<\psi<\pi/2\). These strict inequalities are compatible. On either physical ray \(\arg w=\pm\psi\), the distance of \(\arg(w/z)\) from the positive axis is at least \(\psi-\theta>0\), since \(\psi+\theta<\pi\). The rays start at \(|w|=c|z|\), so \(|w/z|\ge c\) and the zero mode creates no blowup in the interior scale dual estimate. On the right connecting arc \(|w/z|=c<1/4\), uniformly away from all free Neumann energies including zero. The exterior arc is below half the first Dirichlet energy after the choice of a fixed \(z_0\).

For \(T_I^2=1+|w/z|\), the interior free inverse in the scale norm is bounded by the supremum of \((1+\lambda+|w/z|)/|\lambda-w/z|\), uniform on this contour. The small coefficient perturbation is controlled in that same norm because \(T_I^2\ge |w/z|\). The trace into \(\mathcal B_{T_E}\) is uniformly bounded since \(T_E\le T_I\). The boundary perturbation therefore has relative norm \(O(|z|)\), with constants depending on the fixed angles but independent of the waiting index. The interior source has dual norm \(O(|z|^{-1}\|f_I\|_2+|z|\|f_E\|_2)\). Substituting the resulting trace into the exterior solution proves
\[
        \|(L_z-w)^{-1} f\|_{H^1(I)\oplus H^1(E)}
              \le C |z|^{-1}\|f\|_{L^2(I)\oplus L^2(E)}
\]
throughout the contour. This is stronger than an estimate obtained by multiplying the one-step heat norm repeatedly.

Indeed for a positive integer wait \(i\) the ray integral of the exponential modulus is bounded by
\[
          \int_{c|z|}^\infty e^{-i t\cos\psi}\,dt
                \le (i\cos\psi)^{-1}\le(\cos\psi)^{-1}.
\]
The index \(i\) in this display is real and positive. The small arc has positive real part and length \(O(|z|)\). The known constant projector is bounded separately in the fixed bulk norm, since the normalized mass of 1 uses a denominator bounded away from zero. On the positive real segment the spectral theorem places all positive spectrum inside the contour, with the stationary level excluded by the right arc. No negative or complex physical heat time is needed.

The modulus-dependent arc radius can be frozen locally. For a given \(z_*\ne0\), take a small neighborhood where the ratio \(|z|/|z_*|\) lies between \(1/2\) and 2. Both arc choices, the connecting annulus and the short ray extensions then have scaled radii between \(c/2\) and \(2c<1/2\), where the same inverse estimate holds. Contour deformation identifies the integrals. Thus the integral depends holomorphically on \(z\) in the open sector, with the stated growth estimates on closed subsectors. The same argument works with inverse-polynomial complex neighborhoods of each Fourier parameter. The estimate for the actual heat powers does not invoke the large scaled rectangles outside their own small disk.

On the fixed bulk pieces \(H^1\hookrightarrow L^4\) in dimension four. The input \(f_z^2\) is in \(L^2\) and a triple integral costs one \(L^2\) and two \(L^4\) norms. Together with the first-mode contour this gives at most \(K^C|z|^{-C}\) for each raw entry and selected first derivative, using a Cauchy circle in the direction variable. In particular there is no factor \(\exp(CM)\) in a raw entry for the long waits. Such a factor would be too large after propagation to \(z_K\).

## 4. Passing through the smooth layers

The construction of \(\mathbb T^3\times[0,\pi]\) in a four-manifold uses the boundary of a normal disk tube about an ordinary two-torus in a three-plane. Its two independent normal directions in the chart are the normal inside that plane and the fixed fourth direction. The slab therefore exists in an arbitrary coordinate ball. The exterior can be disconnected, since both exterior components have boundary and the global matching space is connected through the slab.

On the fixed positive \(z\)-interval \(J\), uniform ellipticity is available independently of layer thickness in the physical coordinates. The detour through simple first eigenvalues uses only variations supported away from the interfaces. The splitting identity in the density coordinate is sensitive to those variations in any smooth patch. A zero propagates across a smooth interface by extending the coefficients from the nonzero side: on the side on which the eigenfunction vanishes so does its weak gradient, and the original matching equation is exactly the weak equation for the extended coefficients. Standard local regularity and unique continuation then apply to that extended equation. This justifies the same rank-two splitting test on the compact piecewise path. The detour directions can be fixed by compactness. For smooth approximations, bounded low eigenvectors converge strongly in \(L^2\) along subsequences and weakly in \(H^1\). Against a fixed weak test function, a uniformly bounded almost-everywhere coefficient error times its gradient tends to zero strongly in \(L^2\). This proves spectral gap persistence without requiring smallness of the coefficient jump in supremum norm.

For \(K^{-B}\le h\le2K^{-B}\), the smooth endpoint may have large \(C^k\) norms, but they are polynomial in \(K\) for each fixed \(B,k\). In contrast the weak resolvent argument along the path only needs the bounded mass and energy coefficients and a uniform spectral gap. The complex path neighborhoods thus have a fixed radius independent of \(h,K\). The initial real interval of a priori smallness may have only length \(K^{-C_B}\). In a small fixed disk use \(j+1\) interpolation nodes in this interval. The polynomial part costs \((C K^{C_B})^j\), and the remainder is at most \(C2^{-j}\) times the larger-disk bound. Taking \(j\) a sufficiently small positive constant times \(lR/\log K\) leaves the initial estimate exponentially small and gives the bound of order \(\exp(-c lR/\log K)\) on the disk, since \(l\log K=o(lR/\log K)\). The subsequent fixed finite chain of disks loses only a constant in that last exponent.

The tangential approximation separates the choice of the large Fourier cutoff from the choice of \(B\). The layer cutoff is a function of the real normal parameter alone. Horizontal analytic strip width \(K^{-C}\) controls the horizontal derivatives by \(C^{j+1}j!K^{Cj}\), including at \(h=0\) in the almost-everywhere weak coefficients. In (I4) the \(L^2\) norm of the top horizontal derivative on the preceding collar is controlled by the preceding \(H^1\) derivative. This lets the eigenvalue and the frequency up to \(T_*=K^{24}\) enter only polynomially per order. The products in the differentiated source \(m f^2\) are controlled by two \(H^1\) estimates in \(L^4\) on slightly larger collars. The shrinking proof collars lose at most a power of \(1+j\) per order, so the bound \([CK^C(1+j)]^{C(1+j)}\) is consistent. With \(j=\lceil K^{23}\rceil\) the factor \((\sqrt3/K^P)^j\) dominates it by \(e^{-K^{22}}\) for a single sufficiently large \(P\). The removal of that tail uses a fixed normal cutoff in the combined physical collar. No inverse powers of the layer thickness enter.

The restricted form domain at positive thickness need only be dense in its own \(L^2\) closure. The min–max comparison and the trial first eigenfunction apply in that closure, and the weak resolvent on general inputs simply uses their mass functional. The first-mode gap converts the Rayleigh excess into \(O(e^{-K^{22}/2})\) error in energy norm. The uniform contour inverse, applied to the restricted trial error times the weak form of norm \(O(1+T_*)\), loses a polynomial factor. The high contour tail costs \(O(e^{-cK^{24}})\). Thus the value error \(e^{-K^{21}}\) is sufficient even for the selected first derivatives: real difference quotients of step \(e^{-2K^{20}}\) and polynomial second-derivative bounds cost
\[
                O(e^{-K^{21}+2K^{20}}+K^C e^{-2K^{20}})
                                            \le e^{-K^{20}}.
\]
The determinant error has only the additional \(\exp(O(l\log K))\) factor, harmless since \(lR=O(K^{15.9})\).

Finally the layer parametrization \(\operatorname{tr}u+h\xi(t)\), \(\xi(0)=0\), and exterior correction \(h\mathcal E\xi(1)\) are bijective on the restricted form domain for real \(h>0\). The product of the two scaled normal derivatives cancels the sole inverse thickness after division of the extra test equations by \(h\). At zero the resulting matrix is lower triangular. The upper block is the restricted bulk inverse problem, the lower diagonal is coercive in the derivative norm, and the lower-left map costs only a polynomial in \(N=K^P\) and \(T_*\). Endpoint evaluation is bounded in that norm. All other coefficient increments are \(O(|h|K^{C'})\) by complex analyticity at fixed real layer coordinate. Hence the inverse exists on a disk \(K^{-C''}\) before the final choice \(B>C''+2\). The same reasoning works for the inhomogeneous mass right sides. The layer integral carries a factor \(h\), so the bulk entries at zero are the required restricted zero-thickness ones. Rescaling by \(K^B h\) leaves a fixed propagation geometry. The real approximation estimate at both ends now proves (I2) for the original transmission family.

## 5. Sector propagation with the shrinking radius

Take a raw \(l\)-minor \(m(z)\). The bound of Section 3 gives \(|m(z)|\le l!(K^C |z|^{-C})^l\), so for one fixed sufficiently large integer \(d_0\), the holomorphic function \(F(z)=z^{d_0 l}m(z)^2\) has upper log modulus \(U=C' l\log K\) throughout the sector. The square also eliminates any ambiguity in local signs of the normalized eigenfunction. On the fixed real subinterval from (I2), \(\log|F|\le-c lR/\log K\). The compact arc of radius \(r_*\) and angles \(|\arg z|\le\theta_0\) lies strictly inside the holomorphy sector. Finitely many disk interpolation steps, all with fixed radii and overlaps, yield \(\log|F|\le U-c' lR/\log K\) there. The exponent loss does not depend on \(K\), the minor, or the allowed real background parameters.

For the remaining approach to zero the harmonic function is
\[
                    H(z)=(|z|/r_*)^a\cos(a\arg z).
\]
It is nonnegative in the smaller sector, zero on the sides and bounded by one on the arc. The subharmonic function \(\log|F|-U+(c'lR/\log K)H\) is thus nonpositive on these boundary pieces. On an inner circular boundary of radius \(\epsilon\) its positive part is at most \((c'lR/\log K)(\epsilon/r_*)^a\). Taking the limit in the auxiliary radius for each fixed \(K\) proves the desired bound in the punctured sector. For real \(z_K\le z\le2z_K\) this gives, after square root and undoing the prefactor,
\[
             \log|m(z)|\le C''l\log K-
                                 c''lR z_K^a/\log K .
\]
The sign of the harmonic term and its exponent both matter. Here \(Rz_K^a\asymp K^{7.9-3.1(1.05)}=K^{4.645}\), so the first term is negligible. The sector propagation is only for the actual positive heat powers. The subsequent crossing to \(z=0\) uses the scaled low contours, for which the coefficient and derivative bounds on the whole disk are \(\exp(CK^4\log K)\) per entry.

## 6. Checking the powers and all final losses

The following inequalities give the required strict margins without relying on rounding of the displayed exponents:

| Step | Powers of \(K\) in the comparison |
|---|---|
| Raw cover with unknown time | \(E_*^2=K^{5.1}\ll M\asymp K^{5.4}\), \(ME_*\asymp K^{7.95}\gg R\asymp K^{7.9}\) |
| Entropy contradiction | \(R^2\asymp K^{15.8}\ll lR\asymp K^{15.9}\), \(l\asymp n\asymp K^8\) |
| Layer approximation | \(lR\ll K^{20}\), with \(T_*=K^{24}\) and derivative order \(\lceil K^{23}\rceil\) |
| Neumann contour perturbation | \(z_K K^3=K^{-0.1}\), \(z_K A'=O(K^{-1.1})\) |
| Gain per small singular value | \(K^{4.645}/\log K\gg M z_K K^2\asymp K^{4.3}\gg K^4\log K\) |
| Final complex coefficients | \(nK^{4.3}\gg nK^4\log K\gg n\log K\) |

For the raw cover, the common node list of length \(O(K^{5.1})\) and one time parameter have grid cost \(\exp(O(K^{5.1}R))\), below the original line cover cost. The interpolation uses the multiplier powers \(t^{i/\tau-r_0}\) with \(i\ge M,\ r_0=\lfloor M/(2\tau_+)\rfloor\). Their exponents exceed the required node derivative orders by a fixed multiple of \(M\) for large \(K\). Thus there is no derivative singularity at zero, and the coefficient and Lipschitz costs \(\exp(O(M\log K))\) are absorbed. This validates the transfer of the variable-time hypothesis to the fixed time-one array before the analytic path argument.

For the small positive scales, an exterior power of order \(l\) has operator norm bounded by the largest absolute minor times the square root of the product of the two numbers of \(l\)-subsets. These numbers cost \(\exp(O(l\log K))\) since there are polynomially many rows and columns. Its norm is the product of the first \(l\) singular values, at least the \(l\)-th singular value to power \(l\). Thus the propagated minor estimate gives (G4) with the claimed per-value exponent.

I checked the frozen interpolation in Section 5 of G4. The two actual scaled cut gaps have width \(\gg K^{-2}\). In the multiplier variable the gap near \(A\) has width \(\gg zK^{-2}\), since \(zA'=o(1)\), still inverse polynomial. One may choose the smoothing cutoff entirely within a fixed fraction of the gap. On its support the inverse multiplier power costs at most \(\exp(Mz(A+CK^{-2}))\), without a larger constant multiplying \(A\) in this principal exponent. Differentiation up to \(J=O(K^4)\) contributes at most \(\exp(CK^4\log K)\) by the binomial cutoff, the logarithm chart and the polynomial bound. The divided-difference simplex formula and Newton factors therefore give (G5), uniformly under collisions. The degree of \(q_i\) is less than \(M\) for large \(K\), so \(t^M q_i\) uses exactly the admissible range of raw times.

At each fixed real metric, match value and first derivative at every distinct node through \(A'\). The low difference on the disjoint circles has zero residue even after a single differentiation in the metric, since a resolvent of a self-adjoint operator has a simple pole at an eigenvalue of any multiplicity. Differentiating the weak inverse and mass right side gives at worst a double pole. The filters are kept fixed for this differentiation. No inverse spacing of two actual adjacent levels *within* a group enters. On the high rays from \(zA'\), the initial gap is of order at least \(zK^{-2}\), and the growing imaginary part controls the subsequent distance. With \(z\asymp K^{-3.1}\) the cost of using fixed bulk norms instead of physical form norms is at most polynomial. The contour integral of each heat power and its first derivative then costs at most a polynomial times \(e^{-MzA'}\). Multiplying by (G5) leaves an exponent
\[
             -Mz(A'-A-CK^{-2})+O(K^4\log K)
                                      \le -cK^{4.3}.
\]
This proves the operator estimate (G6). Applying it to the input \(f_z^2\), its first variations and the triple product costs at most \(\exp(O(K^4\log K))\) times a polynomial, by the earlier fixed-piece Sobolev estimates. Thus the low Jacobian differs by an exponentially small error from the frozen linear transform of the raw Jacobian. The norm of that transform is at most \(\exp(O(K^{4.3}))\), which the gain \(K^{4.645}/\log K\) absorbs.

Consequently all but \(l-1\) singular values of the low Jacobian are at most \(\exp(-cK^{4.3})\), and the other values cost \(\exp(O(K^4\log K))\) each. The determinant bound is therefore \(\exp(-c'nK^{4.3})\). On rescaling \(z/z_K\), the disk radius 4, the interval \([1,2]\) and the point zero are fixed. The propagation in this variable and in the two rescaled background parameters costs only fixed factors in the exponent. At \(z=0\) the projected exterior extensions drop out of the mass pairing. The Neumann cosine modes on \([0,\pi]\) have the same normalized integrals as the even angular modes on the doubled circle, and the horizontal inversion symmetry remains intact. In the isolated reference calculation the scaled polynomial with its spectral cut matches the desired jets at low levels and has zero jets on the high part. Thus the coefficient test of [GEA, (X5)–(X7)](five_genuine_angular.md) applies. The inverse-polynomial radii cost \(\exp(O(n\log K))\) in extracting the bidegree \((4n,2n)\). The resulting upper bound is incompatible with the reference lower bound \(\exp(-CnK^4\log K)\).

This audit is analytic. The three small-parameter arguments have different roles. The layer thickness removes a transmission interface at fixed positive \(z\), the sector propagates actual heat estimates to small positive \(z\), and the disk continues only the low scaled projections through zero. The loss estimates rely on keeping those roles distinct.
