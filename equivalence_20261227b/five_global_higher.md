# Higher dimensions in the slab argument

**Theorem GH.** For each \(d\ge5\), [G4](five_global_transfer_draft.md) and its individual-record threshold hold on every fixed closed connected smooth \(d\)-manifold, simultaneously over the positive times. In combination with [G3](five_global_three.md) and G4 this covers all dimensions \(d\ge3\). The separate two-dimensional entropy question is not covered.

## 1. The exponents

Embed the two-sided collar of a \((d-1)\)-torus in a coordinate ball. Inductively, given \(\mathbb T^j\) as a compact two-sided hypersurface in \(\mathbb R^{j+1}\), regard it as codimension two in \(\mathbb R^{j+2}\). Its normal bundle is trivial and the boundary of a tube embeds \(\mathbb T^{j+1}\) as a two-sided hypersurface. Start with the circle. Use [GEA](five_genuine_angular.md) on the resulting slab with \(m=d-1\), retaining the \(n\asymp K^{2d}\) independent directions and row pairs. The two scaled energy cuts of G4 have gaps at least \(cK^{2-d}\) by counting \(O(K^d)\) levels in intervals of length comparable with \(K^2\). All ordinary low polynomials on the prescribed contours cost \(\exp(C K^d\log K)\) and the lower bound at the flat Neumann reference is \(\exp(-C n K^d\log K)\).

Use the interior scale \(g_I/z\) and fixed exterior. Take
\[
 \begin{split}
       &z_K=K^{-3.1},\qquad M=\lceil K^{d+1.5}\rceil,\qquad
                 R=\lfloor K^{d+3.5+1/(2d)}\rfloor,\\
       &E_*=K^{2+1/d},\qquad a=1+1/(20d).
 \end{split}
\]
In the initial cover, the node count \(O(E_*^{d/2})=O(K^{d+1/2})\) is \(o(M)\). The inequality \(M E_*\gg R\) gives the required interpolation accuracy on the raw array of time-one waits \(M,\ldots,2M\) from any one available time in a compact positive range. Here \(M\log K=o(R)\) and \(R=o(n)\). In the final comparison
\[
         R z_K^a\asymp K^{d+0.4+0.345/d}\gg
             M z_K K^2\asymp K^{d+0.4}\gg K^d\log K .
\]
All losses by fixed powers of \(\log K\) are absorbed by the strict inequalities.

The scaled mass and energy are
\[
       \mathfrak m_I+z^{d/2}\mathfrak m_E,\qquad
             z\mathfrak a_I+z^{d/2}\mathfrak a_E.
\]
The exterior parameter is the original physical \(w\). The last term of (S1) of [the sector proof](five_global_sector.md) has factor \(z^{d/2-1}\). The squared trace norm (S2) costs \(O(K^{d-1})\), because the normal sum at the isolated cut costs \(O(K^{d-2})\). Thus the relative bound on the small disk is
\[
                          O(K^{d-1-3.1(d/2-1)})=o(1).
\]
On fixed scaled contours about the first mode and the two lowest modes, use a fixed small \(z_0\). The physical heat sector argument still applies with \(\pi/(2a)<\theta<\psi<\pi/2\), on the branch positive on the real ray. In the low disk use the holomorphic coordinate \(\xi=\sqrt z\), including for odd \(d\). Then \(z^{d/2-1}=\xi^{d-2}\) and \(z^{d/2}=\xi^d\). Propagation at the end uses the interval \([1,\sqrt2]\) inside the disk of radius 2 in the rescaled coordinate \(\xi/\sqrt{z_K}\).

In the [interface proof](five_global_interface.md), replace the five numerical exponents \(20,21,22,23,24\) of the accuracy and contour parameters by \(A,A+1,A+2,A+3,A+4\) respectively, \(A=5d+10\). Thus errors \(e^{-K^A}\) still absorb the determinant costs since \(nR=o(K^A)\). The horizontal Fourier count in a cutoff \(N\) now costs \(O(N^{d-1})\) and the supremum estimate costs \(O(N^{(d-1)/2})\). These are fixed powers of \(K\) after the tangential cutoff is chosen. The remaining change to G4 is that \(H^1\) alone no longer supplies an \(L^4\) estimate. We give the supplementary estimates next.

## 2. Supremum estimates in place of the fourth-power embedding

For a first mode \(f\) and filtered states \(U,V\), the square input satisfies \(\|f^2\|_2\le\|f\|_\infty\|f\|_2\), and
\[
                  \left|\int f U V\right|
                               \le\|f\|_\infty\|U\|_2\|V\|_2 .
\]
For complex mass forms one includes the supremum of the absolute density in the fixed norms and the reciprocal normalization. It suffices to bound the supremum norm of the first eigenfunction polynomially in \(K\) and, in the sector, \(1/|z|\). A holomorphic family in \(L^2\) locally bounded in \(L^\infty\) is holomorphic there on smaller disks. Indeed the \(L^2\) Cauchy coefficients on a circle of radius \(r\) have \(L^\infty\) bounds \(C r^{-j}\) by testing against \(L^2\) functions of \(L^1\) norm at most one. The series converges in \(L^\infty\). This works on polydisks too.

### Smooth paths

On the smooth interior neighborhood use the high Sobolev estimates of GE. On the smoothing path at \(h\asymp K^{-B}\), the coefficients in fixed coordinates are uniformly elliptic with all fixed finite-order derivatives bounded by fixed powers of \(K\). On a sufficiently small **fixed** complex path neighborhood the real part of the principal form stays uniformly positive, since only the coefficient supremum is needed for that assertion. Use the uniform weak-form spectral projections of the interface proof. Differentiating the equation then gives \(\|f\|_{H^j}\le K^{C_j}\) for each fixed \(j\). This follows by testing as in (I4), now in all coordinate directions. Differentiated principal coefficients in the commutators cost only polynomial factors and multiply gradients of lower-order derivatives. The mass term uses the \(L^2\) norm of the order-\(a\) derivative, available from the preceding \(H^1\) stage. Induct in nested fixed charts, taking \(j>d/2\). Thus smooth derivative losses affect only the size bound, without narrowing the path neighborhood.

### Uniform estimates through zero layer thickness

At the real endpoints the tangential calculation (I4) for the eigenfunction needs no \(L^4\) estimate, since the extra source is zero. For \(j_0>(d-1)/2\) on a fixed collar,
\[
                 \|v\|_\infty\le C\sum_{|\beta|\le j_0}
                                         \|\partial_x^\beta v\|_{H^1}.
\]
Indeed the normal \(H^1\) norm with values in horizontal \(H^{j_0}\) controls the normal supremum of those values, and use horizontal Sobolev embedding. To estimate derivatives of \(f^2\) through order \(j\) use (I3) for \(f\) through \(j+j_0\), placing one factor in \(L^\infty\). The fixed shift \(j_0\) changes only the constants. On smooth interior charts use all coordinate derivatives as above. Thus (I3) for resolvents with input \(f^2\) follows. Complex Fourier increments of sufficiently small inverse-polynomial radius preserve the required coercivity. This keeps the derivative estimates valid even when the thickness tends to zero.

### Restricted traces and analytical continuation in the layer width

In a real restricted layer, the supremum of the horizontal \(L^2\) norms of the first eigenfunction is bounded by its endpoint trace plus \(\sqrt h\) times the physical \(L^2\) norm of its normal derivative. The trace is controlled by the adjacent bulk \(H^1\) norm. The finite horizontal mode count gives polynomial supremum cost. For the complex layer parametrization the same conclusion follows directly from the trace term and the norm of the derivative of the extra variable in Section 4 of the interface proof. There is no division by \(h\).

On each fixed bulk piece the restricted first eigenfunction solves the interior equation against all zero-trace tests. The trace has at most the prescribed finite frequencies and its \(H^{1/2}\) norm is controlled by the bulk \(H^1\) norm. Extend it by a fixed normal cutoff times this finite Fourier sum at polynomial cost in every fixed Sobolev norm. Subtract the extension and use the Dirichlet elliptic estimate to bootstrap to an integer order above \(d/2\). Polynomial costs follow from the fixed smooth exterior estimate and from the flat interior estimate by absorbing small coefficient perturbations in the needed finitely many \(C^j\) norms. Choose the Fourier parameter radii sufficiently small before choosing layer thickness. The isolated eigenvalue remains bounded in the complex neighborhoods. At complex \(h\) the same bulk equation follows by analytic continuation of the zero-trace test identities from the real interval, using the bilinear eigenvalue obtained from the isolated projection. These estimates give polynomial supremum bounds for the restricted first eigenfunction.

The \(H^1\) error of the restricted first eigenfunction on the real family thus controls the \(L^2\) error in the input square. In the final trilinear comparison first discard the tails of the heat contours using the respective mode supremum bounds. For the term replacing just the first eigenfunction, use its \(L^2\) error times one full truncated heat vector in \(L^\infty\) and another in \(L^2\). The full truncated vector supremum costs only a polynomial, by (I3) at the fixed additional order \(j_0\) and ordinary interior estimates away from the collar, integrated over the truncated contour. For the remaining two terms use the restricted mode supremum and the ordinary \(L^2\) errors of the filtered vectors. The real error estimates and the derivative comparison therefore persist.

### Sector and small scaled disk

It remains to bound the first mode there. On a fixed scaled spectral circle around the first mode the scaled form inverse in the [sector proof](five_global_sector.md) acts also from the full dual of the matched \(H^1\) space to the primal space, with cost at most a fixed power of \(1/|z|\). Indeed a dual functional extends to the direct sum of the two bulk spaces at the same norm by Hahn–Banach. In the eliminated equations its two components can be used as separate bulk dual sources. For the exterior zero-trace problem divide the exterior component by \(z^{d/2-1}\) in the scaled form, solve and take the boundary residual against a trace extension. The boundary residual re-enters with the prefactor \(z^{d/2-1}\). On the fixed scaled circle both the exterior inverse and the interior Schur inverse are uniformly bounded. This gives the asserted polynomial loss without differentiating an interface coefficient in its normal direction.

Apply that inverse to a fixed smooth interior source used to select the first eigenfunction. Differentiate horizontally in the collar and in all directions on smaller charts away from the interface. More explicitly one can pull back the equation by the flow of any smooth vector field tangent to the interface. This flow preserves the matched domain. The derivative of the weak form is a bounded form on the same space, with coefficient bounds from smooth derivatives on the individual pieces and from the Jacobian of the flow. Higher derivatives up to any fixed order have polynomial bounds in \(K\). The inverse differentiation formula thus gives \(H^1\) bounds for the differentiated solution, polynomial in \(K,1/|z|\). For multiple vector fields use the composition of their flows in independent real parameters. The bounds can equivalently be obtained first on difference quotients, since both the domain and its dual are fixed. On the collar choose vector fields equal to each coordinate tangential derivative on an inner collar. This supplies the finite tangential order needed for the preceding supremum inequality. Use ordinary interior Sobolev embedding on the rest of the pieces. The scaled projection, and hence the normalized first mode, satisfy the same bounds. This is sufficient for the sector continuation.

Inside the scaled disk the possible negative powers of \(|z|\) in this last crude bound can be removed. The projection on the fixed smooth source and its normalization are holomorphic in the bulk \(H^1\) spaces at \(\xi=0\) by the direct scaled Schur formula with its regular source. On a circle of radius comparable with \(\sqrt{z_K}\) in \(\xi\), the supremum bound above costs a fixed power of \(K\). Its Cauchy integral gives the same order on a smaller disk still containing the needed real interval, by the \(L^2\) argument at the start of Section 2. Hence the filtered array is holomorphic there with cost \(\exp(O(K^d\log K))\). For the high-tail differential estimate at real \(z\asymp z_K\), the supremum bound on \(f\) and its first parameter derivative follows by the same argument and Cauchy in the Fourier parameter. These are the only supremum inputs needed.

## 3. Conclusion

All loss exponents in the interface and projection arguments now obey the strict inequalities of Section 1. The resulting upper bound on the squared low Jacobian coefficient has exponent \(-c n K^{d+0.4}\), whereas the Neumann lower bound has exponent \(-C n K^d\log K\). This contradiction proves GH by the same Baire argument as G4. \(\square\)
