# A common radial coordinate for a finite family of heat operators

## 1. Purpose and parameters

This is the finite-motion part of [the joint upper theorem](mixed_device.md). We use \(r\ge2\) positive half-generator times \(\sigma_1,\ldots,\sigma_r\) associated with the generating times \(2\sigma_1,\ldots,2\sigma_r\) and a high eigenbasis indexed by \(i\ge1\), with
\[
       \lambda_i\ge R-1,\qquad
       \lambda_i\ge c_0(R+\sqrt i),\qquad
       1\le q\le C_0R^2 .                                       \tag{D1}
\]
The final cutoff parameter \(R\) is large. In smooth dimension four these inequalities follow from Weyl counting. Fix a positive integer \(B\ge2\), independent of \(R\). Our auxiliary motions will be bounded, real and symmetric. Their squares will give positive semidefinite operators. They need only commute on the embedded inputs.

Write
\[
 \sigma_*=\min_a\sigma_a,\quad \eta=e^{-\sigma_*R/64},\qquad
 x_{a,i}=\eta^{-1}e^{-\sigma_a\lambda_i/2},\quad
 \rho_i=|x_i|,\quad\omega_i=x_i/\rho_i,\quad
 L_i=Bq+(B+1)i .                                                 \tag{D2}
\]
Thus \(0<\rho_i\le e^{-c(R+\sqrt i)}\) uniformly for large \(R\). The factor \(1/2\) in the exponent in (D2) is internal to the radial construction. Squaring the scaled radial motion gives \(\eta^2 x_{a,i}^2=e^{-\sigma_a\lambda_i}\), the multiplier at the half-generator time \(\sigma_a\). A separate adjoint product in Section 7 of MD recovers the listed times \(t=2\sum_a k_a\sigma_a\). Every finite device shares the same interior entries, including across widely different \(L_i\). It is only the boundary \(m=L_i\) of the \(i\)-th device that depends individually on \(x_i\).

The guiding feature is the separation between radial and angular coordinates. The multiplication operators by the \(r\) Euclidean coordinates are sparse on polynomials on the unit ball in a suitable basis. A radial atom supplies a measured state of mass close to one. The angular directions vanish to the order of their harmonic degree at that atom. The radial basis and the boundary corrections below quantify these facts.

## 2. A radial measure and all its weighted polynomial systems

Take small constants \(\alpha>0\), then \(0<\epsilon<1\), independent of \(R\). We specify their effect below. On \(\ell^2(\mathbb N_0)\) take the nonnegative form
\[
  \langle z,Jz\rangle=\tfrac14\sum_{j\ge1}(z_j-b_j z_{j-1})^2,
      \qquad p_0=1,\quad p_j=\epsilon e^{-\alpha\sqrt j}\ (j\ge1),
       \qquad b_j=p_j/p_{j-1}.
\]
It has norm at most one and kernel the span of \(p\). Every off-diagonal Jacobi entry is negative and nonzero. The first coordinate is cyclic by the three-term recurrence. Its spectral measure \(\mu\) is a probability measure on \([0,1]\) of infinite support, with mass \(1/\|p\|^2\) at zero.

For each integer \(\ell\ge0\), write \(P_k^\ell(t)\) for the real orthonormal polynomials in the measure \(t^\ell\,d\mu(t)\), with sign chosen positive at zero. All these measures have infinite support. The polynomial \(P_0^0\) is one, and \(P_k^0(0)=p_k\) since the normalized polynomials of degree \(k\) correspond to the coordinate vectors in this Jacobi basis. More explicitly, matching the three-term recurrence gives the eigenvector of \(J\) at zero with first entry one, which is \(p\).

Here are bounds uniform in \(\ell\). For \(m\ge0\) put
\[
             \delta_m=\frac{p_{m+1}^2}{4(m+1)^2}.
\]
If \(z\) is supported on indices through \(m\), write \(z_{m+1}=0\). Telescoping \(z_j/p_j\) from \(m+1\) and using \(p_j\le1,\ p_k\ge p_{m+1}\) for \(k\le m+1\) gives
\(\|z\|^2\le \delta_m^{-1}\langle z,Jz\rangle\). Consequently for any real polynomial \(P\) of degree at most \(m\),
\[
        \int t^{\ell+1} P^2\,d\mu\ \ge\
                       \delta_m\int t^\ell P^2\,d\mu.            \tag{D3}
\]
For \(\ell=0\) this follows by the spectral representation. For larger \(\ell\) the Rayleigh quotient only increases, by Cauchy–Schwarz for the successive moments of \(P^2\,d\mu\).

All roots of \(P_k^\ell\) for \(1\le k\le m+1\) lie in \([\delta_m,1]\). Indeed the roots are the eigenvalues of multiplication by \(t\) compressed to degrees less than \(k\), by the tridiagonal determinant recurrence. This also justifies the sign convention at zero. The squared norm of evaluation on degree through \(k\) is
\[
          K_k^\ell=\sum_{j=0}^k P_j^\ell(0)^2,\qquad
          K_k^{\ell+1}\le\delta_m^{-1}K_k^\ell
                           \quad(k\le m),                         \tag{D4}
\]
by (D3). In particular \(|P_k^\ell(0)|\le\|p\|\delta_m^{-\ell/2}\). We will need bounds on **ratios** across consecutive angular degrees. For \(1\le k\le m\), subtracting the three-term recurrences in two variables, summing and taking the diagonal at zero gives the Christoffel–Darboux identity
\[
 K_{k-1}^\ell =
    a_k^\ell\big((P_k^\ell)'(0) P_{k-1}^\ell(0)
                      -(P_{k-1}^\ell)'(0)P_k^\ell(0)\big)
\]
up to the immaterial orientation of the signed coefficient \(a_k^\ell\), whose absolute value is at most one. The logarithmic derivatives are bounded in modulus by \(m/\delta_m\) by the root estimate. Since \(|P_{k-1}^\ell(0)|\le\sqrt{K_{k-1}^\ell}\), it follows that
\[
                \sqrt{K_k^\ell}
                    \le (1+2m/\delta_m) P_k^\ell(0) .            \tag{D5}
\]
This holds also for \(k=0\). For \(0\le t\le\delta_m/(2(m+1))\), all degree-\(k\) evaluation ratios \(P_k^\ell(t)/P_k^\ell(0)\), \(k\le m\), lie in \([1/2,1]\) by multiplying the factors \(1-t/\xi\) over the roots \(\xi\). Combining (D4)–(D5), for such \(t\)
\[
  \frac{|P_{k'}^{\ell+1}(t)|}{P_k^\ell(t)}
         \le 2\delta_m^{-1/2}(1+2m/\delta_m)
                  \qquad (k'=k\ \text{or}\ k-1,\ 0\le k'\le k\le m).
                                                                    \tag{D6}
\]

## 3. The angular basis and the local matrices

Use uniform probability on the unit sphere of \(\mathbb R^r\). Take a real orthonormal system of spherical harmonics \(Y_{\ell,\nu}\) of degree \(\ell\) with \(Y_{0}=1\). We use coordinates on the labels
\[
       (\ell_r,\ell_{r-1},\ldots,\ell_2),\qquad
       \ell=\ell_r\ge\ell_{r-1}\ge\cdots\ge\ell_2\ge0 ,
\]
with at most two functions per label, and with coordinate multiplication changing every label by at most one. For \(r=2\) take the real sine and cosine basis. Inductively write \(\omega=(\sqrt{1-t^2}\,\xi,t)\) and multiply each harmonic of lower degree \(j=\ell_{r-1}\) in \(\xi\) by \((1-t^2)^{j/2}\) times a normalized orthogonal polynomial of degree \(\ell-j\) for weight \((1-t^2)^{j+(r-3)/2}\) on \([-1,1]\), including the constant normalization of the marginal. These functions form the degree-\(\ell\) harmonic subspace. Indeed their span through any given degree equals the sphere restrictions of polynomials through that degree, by decomposing into harmonic components in the first \(r-1\) variables. The orthogonal difference from the preceding degree consists of the pure harmonics, by the homogeneous harmonic decomposition. Multiplication by a coordinate changes the top degree by \(\pm1\), by parity, degree and self-adjointness. In each lower coordinate the induction hypothesis applies to multiplication by a coordinate of \(\xi\), or the index is unchanged when multiplying by \(t\). This proves the displacement and multiplicity assertions.

Write \(Y_\ell(\omega)\) for the column of all degree-\(\ell\) values. For each coordinate \(a\) let \(C_{a,\ell}\) be the matrix from degree \(\ell\) to degree \(\ell+1\) of multiplication by \(\omega_a\). It has norm at most one, and
\[
        \omega_a Y_\ell=C_{a,\ell}^*Y_{\ell+1}
                                  +C_{a,\ell-1}Y_{\ell-1}.      \tag{D7}
\]
Omit absent terms. The sum of the squares of all values at degree \(\ell\) is the dimension of that space, by orthogonal invariance and normalization. It is polynomially bounded in \(\ell+1\). The solid harmonic
\[
                  H_{\ell,\nu}(x)=|x|^\ell Y_{\ell,\nu}(x/|x|)
\]
has coefficient absolute sum at most \(C_r^{\ell+1}\). For example the polarization formula for its symmetric \(\ell\)-linear form bounds its values on unit coordinate vectors by \(\ell^\ell/\ell!\) times its supremum on the sphere. Summing over ordered coordinate lists proves the estimate.

Define a rotation-invariant measure on the ball by taking \(t=|x|^2\) of law \(\mu\) and independent uniform angle. Its orthonormal polynomial basis is
\[
               P_k^\ell(|x|^2) H_{\ell,\nu}(x),
                   \qquad m=k+\ell,\quad k,\ell\ge0.             \tag{D8}
\]
Orthogonality follows by separation. The harmonic decomposition gives all polynomials and they are dense on this compactly supported measure. For \(\ell=0\) there is one angular slot, with the usual value at zero. For \(\ell>0\) the solid harmonic vanishes there.

Let \(J_a\) be the matrices of coordinate multiplication in (D8). They are symmetric contractions. The coordinate \(m=k+\ell\) is the radial index used for geometry. At a row \((k,\ell)\) the nonzero neighboring degrees are among
\[
              (k,\ell+1),\ (k-1,\ell+1),\
                             (k,\ell-1),\ (k+1,\ell-1).
\]
In fact \(P_k^\ell\) in measure \(t^{\ell+1}d\mu\) expands only at degrees \(k,k-1\), by polynomial degree and orthogonality against \(t\) times the lower polynomials. The downward statement follows by symmetry. Thus every movement has \(|\Delta m|\le1\), every angular label moves by at most one, and the only outward neighbor of a boundary row \(m=L\) is \((k,\ell+1)\). Its coefficient block is \(b_{k,\ell} C_{a,\ell}^*\) in the row equation, where
\[
         b_{k,\ell}=\int P_k^\ell P_k^{\ell+1} t^{\ell+1}\,d\mu,
                             \qquad |b_{k,\ell}|\le1 .
\]
Evaluation of these polynomial identities at any \(x\) is exact, including when \(x\) is outside the support of the measure.

## 4. Exact corrections on the last radial level

For each input \(i\), restrict the matrices to \(0\le m\le L=L_i\). The vector of evaluations of (D8) at \(x_i\) satisfies all the eigenvalue equations at inner levels. We restore the missing equations at \(m=L\) by a bounded symmetric change there, using the **same angular displacement**.

Write \(\rho=\rho_i,\ \omega=\omega_i,\ t=\rho^2\). At the boundary put
\[
      A_\ell=\rho^\ell P_{L-\ell}^\ell(t),\qquad
      U_\ell=\rho^{\ell+1}P_{L-\ell}^{\ell+1}(t)
                               \qquad(0\le\ell\le L).
\]
The boundary vector is \(A_\ell Y_\ell(\omega)\). The omitted term at angular degree \(\ell\) in the \(a\)-th equation is \(b_{L-\ell,\ell} U_\ell C_{a,\ell}^* Y_{\ell+1}(\omega)\). The crucial estimates are
\[
                  A_\ell>0,\qquad
          |U_\ell|/A_\ell,\quad A_{\ell+1}/A_\ell
                       \ \le \varepsilon_i=e^{-c'(R+\sqrt i)}     \tag{D9}
\]
where the second ratio only occurs for \(\ell<L\). Indeed \(L_i\le C(R^2+i)\), and for \(m\le L_i\)
\[
             \log\delta_m^{-1}\le
                2\alpha\sqrt{m+1}+2\log(m+1)+\log(4/\epsilon^2).
\]
Choose \(\alpha\) sufficiently small, depending on the fixed constants in (D1)–(D2). After any fixed choice of \(\epsilon>0\), sufficiently large \(R\) gives \(t\le\delta_{L_i}/(2(L_i+1))\). The right side of (D6) multiplied by \(\rho_i\) is then bounded by \(\varepsilon_i\), since \(\rho_i\le e^{-c(R+\sqrt i)}\). We may decrease \(\alpha\) further before fixing \(\epsilon\).

Add at degree \(\ell\) a scalar diagonal \(d_{a,\ell}\), and between \(\ell-1\) and \(\ell\) the block \(h_\ell C_{a,\ell-1}\) and its transpose. Compute from \(\ell=L\) down to zero
\[
 \begin{split}
    D_\ell&= b_{L-\ell,\ell}U_\ell-h_{\ell+1}A_{\ell+1},\\
    d_{a,\ell}&=\omega_a D_\ell/A_\ell,\qquad
    h_\ell=-D_\ell/A_{\ell-1}\quad(\ell\ge1),
 \end{split}                                                       \tag{D10}
\]
taking the second term in \(D_L\) to be zero. Equation (D7) proves that these entries give precisely the missing term at every angular degree. No division by any angular value is made. From (D9), induction gives \(|D_\ell|\le2\varepsilon_i A_\ell\), \(|h_\ell|\le2\varepsilon_i^2\), \(|d_{a,\ell}|\le2\varepsilon_i\) for large \(R\). The correction norm is at most \(2\varepsilon_i+4\varepsilon_i^2\), by bounding the two neighboring strips separately.

Call the resulting symmetric matrix \(J_{a,i}\). Then
\[
          \|J_{a,i}\|\le2,\qquad
          J_{a,i} e(x_i)=x_{a,i} e(x_i),
\]
where \(e(x_i)\) is the common finite evaluation vector through \(m=L_i\). We make no commutation claim on its orthogonal complement.

## 5. Normalization and coefficient estimates

The slot \(k=\ell=0\) of \(e(x_i)\) equals one. Write \(F_i=\|e(x_i)\|^{-1}\). Uniformly in all inputs for large cutoff, \(F_i\le1\) and \(F_i\) can be made arbitrarily close to one by decreasing \(\epsilon\) and then increasing \(R\). Indeed the part of degree \(\ell=0\) has squared norm at most
\[
                       \sum_{m\ge0}p_m^2=
                           1+\epsilon^2\sum_{m\ge1} e^{-2\alpha\sqrt m}
\]
by the root estimate. For each \(m\le L_i\) and \(\ell>0\), (D4) and the angular dimension bound give squared norm at most
\[
           C_r(1+\ell)^r \|p\|^2(\rho_i^2/\delta_{L_i})^\ell .
\]
These terms summed over \(m,\ell\) are exponentially small in \(R+\sqrt i\), since \(L_i=O(R^2+i)\). In particular the terminal factors are known before any choice of output isometry.

We record a stronger bound for later use. Write the polynomial of any slot at \((m,\ell,\nu)\) as \(\sum_{\bf a} c_{\bf a} x^{\bf a}\), and put \(b=|{\bf a}|\) for ordinary total degree. Its constant term is zero except for \(\ell=0\), where it is \(p_m\). Its remaining degrees satisfy \(b\ge\max(1,\ell)\). For each of these degrees
\[
          \sum_{|{\bf a}|=b}|c_{\bf a}|
                     \le \big[C_r(1+m)\delta_m^{-1}\big]^b .    \tag{D11}
\]
Indeed the coefficient at order \(j\) in \(P_k^\ell\) is bounded by \(P_k^\ell(0)\binom{k}{j}\delta_m^{-j}\) by its roots. Use \(P_k^\ell(0)\le\|p\|\delta_m^{-\ell/2}\), the solid harmonic bound, and the absolute coefficient sum \(r^j\) of \((\sum x_i^2)^j\). Here \(b=\ell+2j\), and \(\|p\|\le2\) can be imposed before choosing \(R\).

In particular, putting \(s_{\bf a}=\tfrac12\sum_j a_j\sigma_j\), we can choose \(\alpha\) at the outset so small that for all \(m\le L_i\), \(b\ge1\),
\[
           \sum_{|{\bf a}|=b}|c_{\bf a}|\,
               \eta^{-b} e^{-s_{\bf a}\lambda_i/4}
                          \le e^{-c_1 b(R+\sqrt i)} .           \tag{D12}
\]
To check the order of choices, \(s_{\bf a}\ge b\sigma_*/2\), and for \(R\) large we have \(\lambda_i\ge R/2\). Thus \(\sigma_*\lambda_i/8-\sigma_*R/64\ge3\sigma_*\lambda_i/32\). The logarithm per degree in (D11) is at most \(2\alpha\sqrt{L_i+1}+O(\log(2+L_i))+O_\epsilon(1)\). The first term has arbitrarily small coefficient relative to \(R+\sqrt i\), by shrinking \(\alpha\), and the rest are negligible for sufficiently large \(R\). This proves (D12) even with the reduced exponential factor \(1/4\). The unused part of the exponential will give a uniform approximation estimate in the [joint upper proof](mixed_device.md).
