# Independent audit of the moving windows and growing row calculation

**Verdict.** I found no blocking defect in [Theorem MA](lead_mixed.md). The packets control the whole moving subspace, and the determinant transfer does not track individual singular vectors. The growing-column row argument still has polynomial complexity in the large parameter. I used [MV](mixed_volume.md), [VT](mixed_volume_transfer.md), the residual square cyclicity of [EC](../dimensions_20261227/generic_cyclicity.md) and the universal upper theorem [MD](mixed_device.md) as inputs. This review checks their interfaces with MA and the new arguments in MA, without duplicating the independent audit of the reference determinant in MV.

## 1. Global density perturbations

For the contravariant density \(A\), the conversion to the cometric has derivative
\[
 D\mathcal J_A(B)=(\det A)^{-1/(d-2)}
        \left(B-\frac{\operatorname{tr}(A^{-1}B)}{d-2}A\right).
\]
Inside the parentheses the map is the identity on the relative trace-free subspace and acts by \(-2/(d-2)\) on the span of \(A\). At each center the elementary tensors need to correspond to the same orthonormal coframe even if their normal directions differ. Choose the tangent coordinates on each hypersurface accordingly and propagate by the normal flow. A spare coordinate is available for every diagonal or off-diagonal elementary tensor when \(d\ge3\). Thus \(B_\nu\,dy_\nu=0\), \(|dy_\nu|_{g_0}=1\), and the differentiated cometrics span at the center. Spanning persists on smaller boxes. Along a smoothly convergent sequence of bases the normal flows and inverse coordinates have uniformly bounded derivatives at every fixed order on a finite slightly shrunken cover. The identity
\[
         |\alpha\odot\gamma|^2
             =\tfrac12\big(|\alpha|^2|\gamma|^2+
                                        \langle\alpha,\gamma\rangle^2\big)
\]
then proves (MA4) uniformly, taking account of the density law on overlaps.

The coefficient bound \(C_j\eta m_N N^j\) holds for the first-order terms of \(L_s-L_0\) as well as the principal terms. In a fixed atlas the derivative on the oscillation in the divergence contracts against \(B_\nu\,dy_\nu\), which vanishes tensorially. Derivatives of the transported density frame and cutoffs use only the unscaled smooth geometry. Multiplication by the inverse determinant factor keeps the estimate since each extra perturbation factor costs \(\eta m_N=o(1)\). The largest factor through \(a-1\) is
\[
                        \eta m_N N^{a-1}\le N^{-11/16}.
\]
For the elliptic estimates the commutator of \(j\) derivatives with the second-order terms needs coefficient derivatives through order \(j\) and input derivatives through order \(j+1\), absorbed by interpolation. The base order-two estimate has uniform constants by the first-derivative bounds. Iteration through \(j=a-1\) and the spectral bound for powers on the subspace through \(2R^2\) give the stated \(H^{a+1}\) estimates for \(v,L_s v,f_s,L_s f_s\). This is uniform over all unit vectors in the spectral space. No basis-size factor is required.

## 2. Output detection on the moving space

The mean-zero assumption gives \(\|dv\|_2^2\ge c>0\) by the uniform first energy. On the finitely many critical balls of radius \(R^{-B}\), the gradient mass is at most \(C R^{-Bd}\|dv\|_\infty^2\). One sufficiently large fixed \(B\) makes this smaller than half the total. Elsewhere the Morse estimate gives \(|df_s|\ge cR^{-B}\). With (MA4) and uniform volume comparison this proves (MA6). Complex singular values agree with those of the corresponding real maps.

The amplitudes \(T_\nu\) have polynomial \(C^4\) bounds. Integration of the double-frequency cosine by parts needs only one derivative of the amplitude and density. Differentiating the full packet gives
\[
 \|(L_s-\xi^2)(T_\nu\cos(\xi y_\nu))\|_2
     \le R^{O(1)}(1+\xi+\xi^2\eta m_N)\le N R^{O(1)} .
\]
The error multiplying \(\xi^2\) uses exact unit speed at the base. Consecutive squared centers have distance at least \(2N\lfloor\sqrt N\rfloor\), and the largest frequency is \(N+O(N^{9/16})\). The windows therefore remain disjoint and in the stated energy range after the endpoint adjustments. The spectral theorem gives the \(R^{O(1)}N^{-1/2}\) leakage bound into any different narrow window or different full group. Summing all errors costs at most \(R^{O(1)}N^{-7/16}\), smaller than every negative power of \(R\). Projecting to the narrow window of the largest amplitude gives the lower bound in (MA7) for each group. The upper bound uses only \(b\) internal terms and the same external leakage estimate. No orthogonality of amplitudes on overlapping charts is required.

The background \(B_s\) is bounded by \(R^{O(1)}\) in \(H^a\) since its base coefficients converge smoothly and its differentiated factors have \(H^a\) bounds. The expansion of \(L_s^{a/2}B_s\) uses coefficient derivatives only through \(a-2\). Relative to the main size \(\eta R^{-O(1)}\), the projected background and nonlinear remainder are respectively bounded by \(R^{O(1)}N^{-1/4}\) and \(R^{O(1)}N^{-a+3/8}\). Inverting the generator on the window gives the two-sided estimate \(\eta N^{-2}R^{\pm O(1)}\) for each unit input. The lower bound has negative logarithm at most \((a+7/4)\log N+O(\log R)=o(R^{1/2})\), and the condition number has logarithm \(O(\log R)=o(R^{1/4})\). Both inequalities in (MA3) are strict at sufficiently large \(R\).

## 3. Determinant transfer and the Baire argument

The coordinates of the packet line, cutoffs and phases are fixed at the base for that \(R\). The parameter \(s\) enters only as a scalar in the density perturbation. The change on \(|s|\le16\) is \(O(\eta m_N N^k)\) in the fixed chart norm \(C^k\). The complex conversion to cometrics is holomorphic on the required disk by the uniform positive determinant at the base. The full simple chart has a fixed margin, and no analytic continuation of the moving high projections is needed.

The same flat tests and coefficient vectors as at the MV approximant enter the determinant. With \(M\asymp R\log R,\ D_R=R(1+\log\log R)\), the determinant lower bound at \(s=0\) costs \(O(MD_R)\) in negative logarithm. The disk upper bound costs \(O(M\log R)\). The interval \([1,2]\) is fixed, so (VT1) retains the same order of the lower bound at some real \(s_R\) where (MA3) is already valid. The polynomial upper norm and the product of singular values give a fixed fraction of singular values bounded below by \(e^{-C D_R}\). The projection to the flat tests has uniformly bounded norm by Bessel and volume comparison, and the coefficient vectors are orthonormal. The count passes to the full input map. A direct perturbation argument on individual small singular values would be insufficient.

For any prescribed smooth neighborhood one first fixes the finitely many derivative orders needed to stay inside it and then chooses \(a\). The bases converge smoothly by (V2), and the packets tend to zero in the selected orders. A single fixed \(a\) need not yield convergence in every higher derivative, and the Baire argument does not require it. The determinant exponents and count thresholds can be fixed with slack uniformly on the MV neighborhood. Only the starting value of \(R\) may depend on \(a\) and the neighborhood.

At a successful integer \(R\) all endpoints and the input cut can be kept fixed under a sufficiently small further metric change. The finite spectral projections have locally constant ranks and continuous ranges. Singular values vary continuously by fixed-volume conjugation. The strict tests thus give open sets. The unions over \(R\) larger than any prescribed integer are dense, hence their intersection is residual. Intersecting with EC is legitimate. The tests preceding this intersection use canonical times, independently of the actual clock list. Each fixed list satisfying (VT2) works eventually along the resulting sequence. There is no uncountable intersection of residual metric sets.

## 4. Truncation and the growing columns

After VT3–VT4 take \(\ell=\lfloor cR\log R\rfloor\). The columns have mean zero by the coefficient cancellations and preservation of constants in interpolation. If \(V\) denotes the matrix of orthonormal columns and \(Q\) projects to \((0,B_R)\), all actual times are at least one and
\[
      \|(I-Q)V\|\le C\sqrt\ell\,e^{C_1 S_R-R^2},
                       \qquad S_R=R\log\log R .
\]
Thus the singular values of \(QV\) lie between \(\sqrt{1-\|(I-Q)V\|^2}\) and one. After multiplication by \(f\) the error remains negligible compared with \(e^{-R^{1/2}}\), proving (MA8) uniformly over windows from (MA3).

The pairing of \(P_\alpha g^2\) and \(P_\beta g^2\) follows from four observations, dividing by the two positive outside eigenvalue factors and reversing one of the two mixed lists in the central gap. Inserting another \(g\) between the two positive lists gives the fifth-order pairing. The positive powers of one smooth step applied to \(f^2\) span densely by EC and the constant coefficient. This proves the common isometry and both identities used in Section 4 of MA. No microscopic commutation off that image is needed.

Let \(\rho<1\) be the norm of the lazy gapped step off constants. Its \(D\)-th power on \(\mathbf1_o/\pi_o\) has squared distance from one at most \(\rho^{2D}/\pi_o\), bounding the complementary stationary mass outside the union ball. Before \(U^*\) the column is bounded by \(e^{C_1S_R}\|g\|_\infty^3\). A fixed sufficiently large \(A\) in \(D=\lceil A S_R\rceil\) absorbs this in the exponential tail. For \(g\in L^{6+\delta}\) the \(L^{2+\delta/3}\) norm is bounded by \(e^{C_1S_R}\|g\|_{6+\delta}^3\) by contraction and Hölder. The positive exponent \(1/2-1/(2+\delta/3)\) on the complementary mass gives the same conclusion after increasing \(A\).

## 5. The polynomial relations and variation estimate

Suppose (MA9) holds at a successful large \(R\). Put \(m_D=\binom{D+r}{r}\), \(n_D=|B_D(o)|\). Then \(n_D<\ell m_D\), a polynomial bound in \(R\) for fixed \(r\). All translates of the rows of \(B_D(o)\) by monomials of degree at most \(D\) in the selected \(r\) smooth steps lie in the row span of \(B_{2D}(o)\). A maximal collection of bases with jointly independent translates has size \(b'\) satisfying \(b'm_D\le |B_{2D}(o)|<\ell m_D\).

Each other row has a polynomial relation of degree at most \(D\) involving it and the chosen bases, with nonzero polynomial multiplying that row by independence of the base translates. This includes \(b'=0\). Clearing all denominators gives a nonzero polynomial \(d_*\) and an \(\ell\times b'\) polynomial matrix \(H\) expressing the \(d_*\)-multiples of the truncated columns in the bases. Their degrees are at most \(Dn_D\). If \(t=\operatorname{rank}_{\mathbb R(X)} H>0\), choose a nonzero \(t\times t\) minor, one further row and the signed cofactors on the selected columns. The resulting nonzero vector \(c\) has \(c^\top H=0\) on every column by maximality of \(t\), and degree at most \(\ell D n_D\). Use a constant coordinate vector at rank zero. While the number of summands in an expanded determinant can be very large, the degree and hence the number of distinct monomials in the fixed \(r\) variables remain polynomial in \(R\).

At \(X_j=e^{-\tau_j\lambda}\), rational independence of the chosen times makes distinct monomials have distinct exponents. A nonzero polynomial thus gives a nonzero exponential polynomial with at most its number of terms minus one distinct real zeros. Delete the zeros of \(d_*\) and those of any one nonzero component of \(c\). For \(u=c/\|c\|\), a coordinate derivative has numerator
\[
                c_i'\sum_j c_j^2-c_i\sum_j c_jc_j'
\]
of degree at most \(3\ell D n_D\), because differentiation preserves degree in these exponentials. Its zero count is polynomial unless the numerator is identically zero, in which case the coordinate is constant on each interval. Each coordinate varies by at most two on each monotone piece. Summing over \(\ell\) coordinates gives polynomial total variation. No estimate of the coefficients or the reciprocal of an individual polynomial value enters this argument.

The \(m_N\) disjoint windows outnumber the polynomial exceptional count plus the variation bound times \(e^{2R^{1/4}}\), since \(\log m_N\sim R^{1/3}/16\). On a clean window let \(u_0\) be one fixed value of the energy-wise null direction for the truncated columns. With \(\varepsilon=e^{-2R^{1/4}}\), orthogonality over energies gives
\[
      \sigma_{\min}(Y^{(h)})\le\|Y^{(h)}u_0\|
          \le\varepsilon\|Y^{(h)}\|_{\rm HS}
                                 +O(\sqrt\ell\,e^{-c_1D}).
\]
Indeed at each energy subtract the exact truncated relation in direction \(u(\lambda)\). Its difference from the actual columns is bounded by the Hilbert–Schmidt norm of the truncation error. Dividing by the minimum singular value in (MA8), the resulting upper bound is
\[
           3\sqrt\ell\,e^{-R^{1/4}}
                    +O(\sqrt\ell\,e^{-c_1D+R^{1/2}})=o(1).
\]
This contradicts (MA9). Finally \(\ell m_D\gtrsim D^{r+1}\log D/\log\log D\). This yields (MA2) after allowing the factor two in the radius and forces \(n\ge r+2\) by packing. Together with MD it gives the claimed worst-case threshold in dimension four for \(r\ge3\). The argument does not give this bound for every metric or for rank two in dimension four.
