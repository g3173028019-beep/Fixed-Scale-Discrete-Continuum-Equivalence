# A single faithful local Laurent presentation in all dimensions

The annular test in [FC, Section 2](focus_torus_lower_coordinates.md) detects a prescribed single vector at the critical dimension. Here the same shell argument and a maximal-rank test preserve **all** short relations and independences simultaneously with one scalar polynomial per site, also above that dimension. FC gives the additional feature of boundedly many anchors reconstructing the original vectors at the critical dimension.

## 1. The support bound

Use the twisted algebra \(\mathcal A\), symmetric homogeneous group norm, scalar field \(\mathbb F\) and fraction division ring \(\mathcal D\) of FC, with \(\mathbb F\) infinite. Write \(\mathcal A_r\) for the span of monomials \(A_g\) with \(|g|\le r\), and \(m=3d+1\). Let \(V\) be a nonzero finite-dimensional scalar subspace of a left \(\mathcal D\)-space. Put
\[
                 W=\mathcal A_r V,\qquad
                 N=\dim_{\mathbb F} W,\qquad r\ge1 .
\]

**Theorem FD.** For a sufficiently large constant \(C_d\) any radius
\[
                 s\ \ge\ C_d N/r^{m-1}                           \tag{D1}
\]
admits an injective scalar linear map \(\Phi:W\to\mathcal A_s\) satisfying
\[
              \Phi(A v)=A\Phi(v)
               \qquad(A\in\mathcal A_r,\ v\in V).                 \tag{D2}
\]
Before requiring injectivity the family of such linear tests can attain at any nonzero \(f\in W\) a space of values of codimension at most \(C'_d(s/r)^{m-1}N\) in \(\mathcal A_s\).

In the pointed comparison of [TAR](focus_torus_algebra.md), let \(S\) be a site set in a graph ball of radius \(r\) or a physical cube of side \(r\), and take \(V=\operatorname{span}_{\mathbb F}\{h_y:y\in S\}\) for the localized rows. Apply a common left multiplication by a pure heat power \(U^{M}\), \(M=O(r)\), converting all the monomials of \(\mathcal A_r\) to positive words up to scalars by (A1) of TAR. This invertible operation puts \(W\) into the span of rows in the \(O(r)\)-neighborhood of \(S\). Thus in placement dimension \(n\),
\[
               N\le C r^n,\qquad
               s=O(r^{n-m+1})\ \text{is sufficient}.              \tag{D3}
\]
For graph balls only the corresponding uniform graph growth bound is needed. The zero space admits the zero presentation.

In particular \(u_y=\Phi(h_y)\) satisfy
\[
       \sum_{y\in S} A_y u_y=0
          \quad\Longleftrightarrow\quad
       \sum_{y\in S} A_y h_y=0
      \qquad(A_y\in\mathcal A_r).                                \tag{D4}
\]
This preserves all reversible site equations whose stencil is contained in \(S\), for \(r\) at least the fixed letter radius. For any surviving root \(x\in S\), the normalized fractions \(u_yu_x^{-1}\) have a **single common right denominator of the same support bound**. On a four-torus the sufficient radii for \(n=13,14,15\) are \(O(r),O(r^2),O(r^3)\) respectively. The support size may grow with the ball. No hypothesis about sparsity or bounded degrees of any original denominators is needed.

## 2. The test and simultaneous injectivity

Since \(V\) contains a nonzero vector with \(\dim\mathcal A_r\) independent translates, \(N\ge c_d r^m\). Thus (D1) ensures \(s\ge 10r\) after increasing the constant. Let
\[
     E=\operatorname{span}_{\mathbb F}
                 \{ A_k^{-1} V:s-2r\le |k|\le s+2r\}.
\]
The inverse denotes the actual inverse including the twist scalar. The annular covering in FC, applied to the set of inverse exponents, gives \(O_d((s/r)^{m-1})\) left translates of the radius-\(r\) group ball. Each contributes dimension at most \(N\), so
\[
                  \dim E\le C'_d (s/r)^{m-1} N .                \tag{D5}
\]

Take all scalar linear functionals \(\lambda\) annihilating \(E\) on \(E+\sum_{|g|\le s}A_g^{-1}W\), and form
\[
                   \Phi_\lambda(f)=
                      \sum_{|g|\le s}\lambda(A_g^{-1} f)A_g
                         \qquad(f\in W).                         \tag{D6}
\]
For \(A_a\) with \(|a|\le r\), compare the coefficients at \(g=ak\) in (D2). The identity \(A_{ak}^{-1}A_a=c(a,k)A_k^{-1}\) follows from \(A_aA_k=c(a,k)A_{ak}\). If precisely one of \(g,k\) is in the truncation, \(k\) is in the stated shell by subadditivity of the norm, so the unmatched term vanishes. Thus every \(\Phi_\lambda\) obeys (D2).

For each nonzero \(f\in W\), the vectors \(A_g^{-1}f\), \(|g|\le s\), are independent since every nonzero element of \(\mathcal A\) acts invertibly in the division space. Consequently the evaluation map \(\lambda\mapsto\Phi_\lambda(f)\) has rank at least \(\dim\mathcal A_s-\dim E\), proving the codimension estimate. With \(C_d\) sufficiently large in (D1) this is at least \(N\), uniformly for all \(f\ne0\). Indeed \(\dim\mathcal A_s\ge c_d s^m\), while \(\dim E/s^m\le C'_d N/(s r^{m-1})\).

Choose a test \(\Phi_\lambda\) of maximum rank \(k\). If \(k<N\), take \(0\ne f\in\ker\Phi_\lambda\), then choose \(\Phi_\mu\) with \(\Phi_\mu(f)\notin\operatorname{im}\Phi_\lambda\) by the evaluation rank. Use \(k\) input vectors with independent \(\Phi_\lambda\)-images, then \(f\) as the last input. In a suitable \((k+1)\)-minor of \(\Phi_{\lambda+t\mu}\) the coefficient of \(t\) is nonzero by using \(\Phi_\mu(f)\) in the last column. Some \(t\) increases the rank since the field is infinite. This contradiction proves FD. \(\square\)

## 3. Scope

The presentation may change with the ball or the degree bound. It preserves locally all relations of the indicated radius, with no bound on the number of summands, and is faithful on their entire span. It need not agree with a preassigned global fraction functional on longer relations. Torsion discarded before the localization is not recovered. The confinement of all labels to one group ball does not bound the number of occupied projected positions, so [VH](focus_torus_currents_hidden.md) still imposes additional restrictions on these representatives.
