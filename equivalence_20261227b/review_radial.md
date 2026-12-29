# Independent audit of the radial heat construction

**Finding.** The boundary equations, operator estimates, packet estimates and use in [MD](mixed_device.md) are valid in the revised [radial note](mixed_device_radial.md). I flagged a factor of two in the original time convention. The author corrected it by reserving \(\sigma_a\) for the half-generator times throughout both notes. I checked the revision below.

## 1. Jacobi estimates

The difference map \(z\mapsto(z_j-b_j z_{j-1})_{j\ge1}\) has norm at most 2 since \(0<b_j\le1\). Thus \(0\le J\le I\). The kernel consists exactly of the multiples of \(p\), with \(\sum p_j^2<\infty\). The entries \(-b_j/4\) on the first off-diagonal give cyclicity at the first coordinate. The spectral measure has the stated atom and infinite support. In the polynomial realization each coordinate is the orthonormal polynomial of its degree with value \(p_k>0\) at the atom, by the projection of that coordinate onto \(p/\|p\|\).

For a vector supported through \(m\), set \(z_{m+1}=0\). Then
\[
      z_j=-p_j\sum_{k=j+1}^{m+1}
                            (z_k-b_kz_{k-1})/p_k .
\]
Cauchy–Schwarz and summation give the factor \(4(m+1)^2/p_{m+1}^2\) in (D3). For \(P^2d\mu\) all successive moment quotients are increasing by Cauchy–Schwarz, so the same lower bound holds at every angular degree. Compression to polynomials through degree \(k-1\) identifies the roots of \(P_k^\ell\) with the corresponding Jacobi eigenvalues by the determinant recurrence. The bounds \([\delta_m,1]\) follow for \(k\le m+1\), and the norm characterization of evaluation gives (D4).

In the Christoffel–Darboux identity take absolute values. The two logarithmic derivatives at zero are bounded by \(m/\delta_m\) from the roots, and the Jacobi coefficient has modulus at most one. This yields
\[
       \sqrt{K_{k-1}^\ell}\le (2m/\delta_m)P_k^\ell(0).
\]
Adding the last coordinate gives (D5). At \(0\le t\le\delta_m/(2(m+1))\) the root product lies between \(1-kt/\delta_m\) and 1 after normalization at zero. Hence the numerator of (D6) is at most \(\sqrt{K_k^{\ell+1}}\), and its denominator at least \(P_k^\ell(0)/2\). This proves the uniform ratio estimate, including \(k'=k-1\) when present.

## 2. Angular and boundary equations

The spherical induction uses the weight \((1-t^2)^{j+(r-3)/2}\) because the lower harmonic factor occurs twice in the inner product. Restriction of polynomials through each degree and orthogonal differencing give the required harmonic spaces. Coordinate multiplication changes total harmonic degree by one in either direction. The lower indices have the same displacement bound by applying the recursion on the lower sphere. The normalized squared evaluation sum is the dimension by rotational invariance. Polarization bounds the coefficients of a degree-\(\ell\) solid harmonic by the supremum times \(r^\ell\ell^\ell/\ell!\), giving the required exponential bound.

In the radial measure \(t^{\ell+1}d\mu\) the inner products of \(P_k^\ell\) with test polynomials of degree \(<k-1\) vanish by moving the extra factor \(t\) into the test. Orthogonality in the new measure kills degrees above \(k\). This leaves exactly \(k,k-1\) for the upward angular action. Transpose symmetry gives the two downward possibilities. Only the \(k,\ell+1\) term leaves \(m=L\), with coefficient \(b_{L-\ell,\ell}\) of modulus at most one by Cauchy–Schwarz. These are polynomial identities, so evaluating away from the support causes no problem.

For clarity put \(C_\ell=C_{a,\ell}\) at one fixed coordinate. At the boundary the added row action equals
\[
\begin{split}
   d_{a,\ell}A_\ell Y_\ell
    +h_\ell A_{\ell-1} C_{\ell-1}Y_{\ell-1}
    +h_{\ell+1}A_{\ell+1} C_\ell^*Y_{\ell+1}
    &=D_\ell(\omega_aY_\ell-C_{\ell-1}Y_{\ell-1})
                +h_{\ell+1}A_{\ell+1}C_\ell^*Y_{\ell+1}\\
    &=b_{L-\ell,\ell}U_\ell C_\ell^*Y_{\ell+1}.
\end{split}
\]
The first backward term is omitted at zero and the last correction is absent at \(L\). At \(L\) the right side still contains the desired exterior evaluation. In particular the negative sign of \(h_\ell\) is necessary. No angular component is divided out. The ratios in (D9) use (D6) with \(k'=k\) and \(k'=k-1\), respectively. Their logarithmic cost beyond \(\rho_i\) is at most \(3\alpha\sqrt{L_i+1}+O(\log(2+L_i))+O_\epsilon(1)\). Taking \(\alpha\) sufficiently small first absorbs this uniformly. The backward induction gives
\[
     |D_\ell|\le(\varepsilon_i+2\varepsilon_i^3) A_\ell,\qquad
     |h_\ell|\le2\varepsilon_i^2,\qquad |d_{a,\ell}|\le2\varepsilon_i .
\]
The two shift strips have norm at most \(2\varepsilon_i^2\) each, so every corrected coordinate matrix has norm at most 2 for large \(R\).

## 3. Normalization, decay and time convention

At \(\ell=0\) the squared evaluation sum is between 1 and \(\sum_m p_m^2\). For \(\ell>0\) use (D4) at \(m=L_i\) and the uniform angular bound. The resulting geometric ratio \(\rho_i^2/\delta_{L_i}\) is exponentially small in \(R+\sqrt i\), uniformly after the stated choices. Multiplication by \(L_i+1=O(1+R^2+i)\) and summation of the angular polynomial factor preserve exponential smallness. Thus \(F_i^{-1}\) can be made uniformly close to one by fixing \(\alpha\), then decreasing \(\epsilon\), then increasing \(R\).

For degree \(b=\ell+2j\) the coefficient sum is bounded by
\[
 C_r^{\ell+1}\|p\|\,\delta_m^{-\ell/2}
                      {k\choose j}\delta_m^{-j}r^j .
\]
For \(b\ge1\) this gives (D11) after increasing the fixed constant. With the corrected convention, the generating times are \(2\sigma_a\) and a listed time is \(t=2\sum_a k_a\sigma_a\). Consequently
\[
 x_{a,i}=\eta^{-1}e^{-\sigma_a\lambda_i/2},\qquad
 \eta^2x_{a,i}^2=e^{-\sigma_a\lambda_i},\qquad
 s_{\mathbf a}=\tfrac12\sum_j a_j\sigma_j\ge b\sigma_*/2 .
\]
This is consistent with the dyadic scales \((\sigma_*/2)2^j\) in MD and the half-generator action \(K_{\sigma_a}\). The available exponent per degree in (D12) is at least
\[
             \sigma_*\lambda_i/8-\sigma_*R/64
                                  \ge3\sigma_*\lambda_i/32
\]
as \(\lambda_i\ge R/2\). The cost \(2\alpha\sqrt{L_i+1}\) and logarithmic terms of (D11) fit inside it. The norm after squaring is at most \(4\eta^2=4e^{-\sigma_*R/32}\). At the final product \(DU=D^*U=UK_{t/2}\) and \(D^*D\,U=UK_t\). This uses the common invariant image for all self-adjoint auxiliary steps and requires no commutation on the hidden space.

## 4. Compatibility with the row coordinate and localization

The terminal coordinate \(m=0\) has just its constant polynomial. The weighted effect construction in MD sums to \(I\) and has weighted sum \(F^{-1}B^pF^{-1}\), so the final map \(OF\) has exactly the requested compression. At \(m=L_i\) the last QR rotation of column \(i\) has already been performed. With the indicated schedule its latest possible time is \(Bq+(B+1)i\). The column is then isolated as a signed coordinate. A boundary correction does not spread across different input indices. On the remaining coordinates the extra copy of the orthogonal complement of the isometry's range makes the change of basis onto, including at depths where earlier paths have ended. Common interior recurrences give the identity or a single QR layer on the surviving row indices. Deleting one more ended coordinate changes the recentered displacement bound by at most one. Squaring only doubles the fixed bounds.

For the first-crossing argument of (MD4), to go from initial support through \(p\) to \(u>p\), the successive first crossings have strictly increasing column indices by the time formula. Thus \(m\ge Bq+(B+1)u-(B+2)p+1\), giving \(u-d(m)\le\lceil(B+2)p/(B+1)\rceil\). Applying this to the coordinate vectors and using \(L_i\ge m\) gives (MD6). For the Taylor packets with \(s_j\le s<2s_j\),
\[
             \tfrac32s_j-2|s-\tfrac32s_j|\ge s/4 .
\]
The residual bound \(2^{-K_j}e^{-s\lambda_i/4}\) is therefore valid, also for \(K_j=0\). The factor \(2^{-K_j}\) provides \(O(e^{-c y/\sqrt b})\). Equation (D12) controls the sum of all monomials at a fixed degree pointwise in the contributing input indices before taking the row norm. Together they give (MD5) by minimizing \(y/\sqrt b+b\sqrt{1+m+y}\). The term of degree zero is supported at \(u'=O(q)\), with amplitude controlled by \(p_m\). These facts suffice for the stated integration with the two-index fold. The same proof applies in MDh because \(L_i^{1/h}\le C(R+i^{1/h})\) and the growth bound and radial profile change together. The atom, scalar recurrence, angular shifts and boundary formulas are unaffected.

As a separate exact check I tested the boundary recursion in the zonal degree chain on \(S^2\), using the Legendre recurrence after canceling the common normalization. I took \(0\le L\le10\), directions with last component \(-1,-1/2,0,3/5,1\), \(A_j=64^{-j},\ U_j=A_j/32\), and signed exterior coefficients \((-1)^j(j+1)/(j+2)\). All 330 rational identities and amplitude bounds passed. This checks the algebra at the two boundary ends and at angular zeros. The infinite weighted-polynomial estimates and the embedding use the analytic argument above.
