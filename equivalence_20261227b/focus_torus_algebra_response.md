# Polynomial frequency factors increase the compact-error threshold

This is a separate algebraic obstruction for proposals that recover an additional commuting Fourier response by a local operation. It concerns the first-phase compact-error problem at fixed positive step and fixed spacing. It has no spectral-sparsity hypothesis. The extra propagation identity below is an explicit sufficient condition for the stronger obstruction. It is not part of the basic record.

Use the Fourier conventions \(U(p)=e^{-Q(p)},\ X^w(p)=e^{2D(p,w)},\ T_v h(p)=h(p-v)\), \(m=3d+1\), and evaluation rows \(h_x=J^*(\mathbf1_x/\pi_x)\) of [the separator note](focus_torus_algebra.md). The upper counting argument uses a common degree bound on the physical graph. This follows in the Euclidean setting by positive separation and bounded jumps.

**Theorem RAP.** In every compact-error comparison with uniformly bounded degree as in [KF](../dimensions_20261227/kernel_freedom.md), for each finite set of distinct quadruples \((b,w,v,\alpha)\), with \(b\in\mathbb Z,\ w,v\in\mathbb Z^d,\ \alpha\in\mathbb N_0^d\), one can choose a single site \(x\) outside any prescribed finite set so that
\[
                       p^\alpha U^b X^w T_v h_x                \tag{R1}
\]
are linearly independent over \(\mathbb C\) as unrestricted sequences. Here \(p^\alpha=\prod p_i^{\alpha_i}\), including \(p_i^0=1\).

Suppose further that a real rational function \(F\) in the ordinary \(d\) frequency coordinates, with a denominator nonzero at every integer point, obeys for some integer \(k\ge0\) and fixed finite radius \(L\)
\[
          F(p) U^k h_y\in\operatorname{span}
                          \{h_z:z\in B_L(y)\}\qquad\text{for all }y .
                                                                 \tag{R2}
\]
If \(s\) of its integer translates are algebraically independent, then
\[
                          \sup_y |B_R(y)|\ge c R^{3d+1+s}
\]
for all sufficiently large \(R\). In particular if \(F\ne0\) tends to zero at infinity on the integer lattice, then \(s=d\) is available and \(n\ge4d+1\). For \(d=4\) this would require 17 dimensions. The same bound holds for the ordinary quadratic energy \(F=Q\) when (R2) holds. In the unbounded case (R2) is understood on sequences, or after the heat multiplier makes the operation bounded.

## 1. Finite patterns and the zero-displacement case

We recall why every prescribed finite translated pattern of frequencies can be made nonzero at one row, arbitrarily far in frequency. Write \(\chi_p\) for the character of the torus and \(g_\nu=J\chi_\nu\) for the signed phase representatives. Compactness gives
\[
            \|g_\nu J\chi_p-J\chi_{p+\nu}\|_2=o(1)
                                                \quad(|p|\to\infty)
\]
by weak convergence of the characters to zero. The phase-normalized version is valid too. Put \(Z_\nu(y)=g_\nu(y)/|g_\nu(y)|\), setting the value to one at zeros. For \(a=(J\chi_p)(y)\), \(b=(J\chi_{p+\nu})(y)\), the reverse edge uses \(\overline{g_\nu}\). Since
\[
  |1-|g_\nu||\,|a|
   \le \frac{|\bar g_\nu b-a|+|g_\nu|\,|b-g_\nu a|}{1+|g_\nu|},
\]
we get \(\|Z_\nu J\chi_p-J\chi_{p+\nu}\|_2=o(1)\). Telescoping along a fixed path now uses only modulus-one phases. For each endpoint displacement \(\eta\) the mass of sites missing \(p+\eta\) in the law \(\pi_y |(J\chi_p)(y)|^2\) tends to zero by the squared norm estimate for that path. Thus the whole prescribed list is present at one site. A fixed finite set of sites has mass tending to zero by the same weak convergence, and complex conjugation does not affect nonvanishing of row coefficients.

For \(v=0\) it suffices to prove independence in any rectangular box
\[
                  p^\alpha U^b X^w,\qquad
          |b|\le B,\quad \|w\|_\infty\le B,\quad 0\le\alpha_i\le B.
\]
Choose \(a\in\mathbb Z^d\) with the numbers \(D(a,w)\) all distinct. The functions \(p^\alpha X^w\) are linearly independent on the integer lattice. For a dependence evaluate at any \(p_0+n a\), divide by the largest exponential and let integer \(n\to+\infty\). The corresponding polynomial in \(n\) must vanish identically. Removing that exponential and iterating proves that each polynomial coefficient vanishes at all \(p_0\), hence identically. This argument still works after removing any finite list of hyperplanes \(D(a,p)=c\), since each such line in the argument eventually avoids them.

Take a square invertible evaluation list for this last family with distinct \(D(a,p)\), choosing successive rows to increase rank and avoiding the previous hyperplanes. Translating the list by any fixed integer vector preserves invertibility by the binomial formula and column scaling. Make one such list per \(b\), translated by distinct large multiples of \(a\), ordered so their \(D(a,p)\) ranges are strictly decreasing as \(b\) increases. Denote the resulting combined finite set by \(S\). On the shifted set \(Na+S\), use the binomial change of columns to replace \((Na+p)^\alpha\) by \(p^\alpha\) and remove the scalar column factors from \(U^b X^w\). The remaining entries are
\[
                      e^{-2N bD(a,p)}p^\alpha U(p)^b X^w(p).
\]
In the determinant the largest exponential groups each \(b\) with its assigned list by the strict rearrangement inequality. Its coefficient is, up to sign, the product of the nonzero evaluation determinants times nonzero row scalars within these blocks. Thus the determinant is nonzero for every sufficiently large \(N\). The preceding finite-pattern argument proves the zero-displacement assertion uniformly against all coefficients of the dependence in this box.

## 2. Adjoining the ordinary coordinates in the shift proof

We use the difference-module argument of [KF-A, Sections 2–5](../dimensions_20261227/kernel_freedom.md), specifying the coefficient extension and why it preserves every hypothesis of that argument. Denote ordinary-coordinate multiplication by \(Z_i h(p)=p_i h(p)\) in this section. The \(Z_i\) commute with the \(X_i,U\), with shift rule
\[
                        T_v Z_i T_v^{-1}=Z_i-v_i .
\]
Here \(Z_i\) is separate from the normalized phase of Section 1.

Suppose (R1) fails at every row outside a finite set for a fixed test. Choose a smallest set of allowed coordinate shifts \(I\) giving a uniform bounded relation off some finite set, using boxes of the four indices in (R1). This means each such row has some nonzero relation over that one box, possibly with coefficients depending on the row. Section 1 excludes the empty set. Remove \(i\in I\) and write \(J_0=I\setminus\{i\}\). Choose a sequence of rows outside growing neighborhoods of the exceptions, with no bounded \(J_0\)-relation up to the sequence index. The neighborhoods are finite by bounded degree. In the ultrapower over a nonprincipal ultrafilter these rows give a vector \(h\) with no \(J_0\)-relation over the scalar ultrapower field \(\mathbb F\). For any fixed \(B>0\), \(U^Bh\) is a finite scalar combination of vectors with the same \(I\)-relation bound \(R_0\), by the row identity for \(U\), the degree bound and our choice of neighborhoods.

The coefficient algebra in KF, omitting \(U\) initially, now starts from
\[
           \mathbb F[Z_1,\ldots,Z_d,X_1^{\pm1},\ldots,X_d^{\pm1}]
\]
and adjoins the \(J_0\)-shifts by skew Laurent extension, using the affine translations above and (KF4). Add \(U\) by the same automorphism \(\tau\) as in KF, with \(\tau(Z_i)=Z_i\) for all \(i\). These formal algebras are domains with basis the indicated monomials. In the common-multiple argument add \(0\le\alpha_i\le t\) to the degree-\(t\) boxes of KF. Under multiplication on either side by any fixed finite support, the extra degrees grow by \(O(1)\) since translations preserve the total degree in each variable. The enlarged-to-original dimension ratio still tends to one. This proves both Ore conditions with and without \(U\), giving division rings \(D_1,D_0\) respectively.

For the largest \(X_i\)-exponent \(d_X\) on \(D_0\), additivity on products follows by the leading coefficient over the enlarged domain with \(X_i\) omitted. All \(Z\)-polynomials have \(d_X=0\) when nonzero. The map \(\tau\) still preserves \(d_X\) because \(i\notin J_0\). Conjugation \(\sigma\) by the removed shift preserves \(d_X\) on \(D_0\) as well, since \(Z_i\mapsto Z_i-1\) is an automorphism preserving nonvanishing and the other new variables are fixed. In the descending series division ring \(D_0((U^{-1};\tau))\), \(\sigma^j\) keeps every \(U\)-degree \(b\) and increases the \(X_i\)-degree of its nonzero coefficient by exactly \(jb\), as in (KF5).

Localizing at \(D_1\) preserves \(h\ne0\) by the absence of \(J_0\)-relations. Every bounded \(I\)-relation becomes a finite recurrence in the removed shift, with both nonzero extreme coefficients invertible and with \(|b|,|j|,|d_X(a_{jb})|\le R_0\) on its nonzero terms \(a_{jb} U^b T_i^j\). The latter bound holds with normal order \(U^b X^w Z^\alpha T_v\) as well, since moving \(T_v\) for \(v\) supported on \(J_0\) across \(U^b\) never changes the \(i\)-th central exponent. These are precisely the hypotheses of the formal series and normalized-degree argument (KF6)–(KF9). To recall its conclusion, the finite joint recurrence space maps to the bi-infinite series model of KF Section 3 with \(h\) having nonzero image. At each level the normalized degrees of the individual images grow above by at most \(C n+O(1)\), with \(C=2(R_0+R_0^3)+1\), and on an unbounded subsequence at the top level for \(h\) they are at least \(-C n-O(1)\). These bounds use only the displayed support bounds and the two degree rules for \(\tau,\sigma\). Since \(U^B\) raises the level by \(B\) and adds exactly \(Bn\) to the normalized degree, the finite scalar decomposition of \(U^Bh\) is impossible for \(B=2C+1\). This finishes the shift extension.

## 3. Growth from a local rational response

Write \(F_j(p)=F(p+v_j)\) for the \(s\) algebraically independent translates. The positive-word cone in [CE, Section 2](compact_equality.md) supplies, for a fixed sufficiently large common integer \(M\), the two operations
\[
             U^M T_{v_j},\qquad U^M X^{(M+k)v_j}T_{-v_j}
\]
up to nonzero scalar multiples. Indeed all shifts are bounded independently of \(M\) and all central exponents are \(O(M)\). Apply these two operations in the order listed with (R2) in between. The net operation is \(U^{2M+k}F_j(p)\) up to a nonzero scalar. The phase \(X^{(M+k)v_j}\) cancels the weight from \(U^{M+k}(p+v_j)\). Every one of these operations and the idle \(U^{2M+k}\) takes a row into a fixed-radius span, and their compositions have additive radius bounds.

First take all distinct monomials \(U^b X^w T_v\) in the positive cone of length at most \(R\), numbering at least \(cR^m\) by KF. Then apply \(R\) of the commuting new operations, including the idle as needed. This gives in the span of a ball of radius \(O(R)\) about \(x\) all vectors
\[
         \Big(\prod_{j=1}^s F_j^{\beta_j}\Big)
              U^{b+(2M+k)R}X^wT_v h_x,\qquad
                       \beta\in\mathbb N_0^s,\quad |\beta|_1\le R.
\]
Multiply everything on the left by a common polynomial denominator, nonzero at all integer points. For each fixed triple, a nontrivial combination of the cleared coefficients is a nonzero ordinary polynomial by algebraic independence. Their degrees are bounded in advance for this \(R\). The finite test (R1) therefore gives a single \(x\) at which this entire list is independent. Counting gives order \(R^{m+s}\) as claimed.

For a real rational \(F\ne0\) tending to zero on the integer lattice at infinity, the gradients at integer points span \(\mathbb R^d\). Otherwise \(\partial_aF=0\) on that lattice for some nonzero real \(a\), hence identically as a rational function by clearing denominators. It follows that \(F(x+ta)=F(x)\) as rational functions for each fixed real \(t\), by differentiating the rational function of \(t\). Choose \(p_0\in\mathbb Z^d\) with \(F(p_0)\ne0\). There are integers \(n_j\to\infty\) and \(v_j\in\mathbb Z^d\) with \(v_j-n_j a\to0\), by taking differences of widely separated terms of a convergent subsequence in the torus. Translation invariance gives
\[
             F(p_0+v_j)=F(p_0+v_j-n_j a)\longrightarrow F(p_0),
\]
since both arguments are regular for large \(j\). This contradicts decay. Hence one can select \(d\) translates with nonsingular Jacobian at the origin. Their joint values contain an open set locally, which implies algebraic independence. For \(F=Q\) take translations by a basis and use positive definiteness for the Jacobian. This proves RAP. \(\square\)

## 4. One conditional application

Suppose the signed phase representative \(g\) is bounded, and let \(L=M_g J-JT\), \(T\) the corresponding unitary character shift. Since \(J^*M_g J=T\) by the positive-gap identity and dense heat range, the defect covariance is
\[
                   C=L^*L=J^*(M_{|g|^2}-I)J.
\]
It is compact, positive and nonzero. For nonvanishing, if \(L=0\) then conjugation gives the same for the opposite sign, which contradicts (G2) of [GAN](focus_torus_algebra_null.md). If the reached subspace reduces \(P(M_{|g|^2}-I)P\), its restriction identifies with \(U C U\). For example this reduction holds when \(P\) kills the whole orthogonal complement of the reached space. Thus if additionally \(C\) is diagonal in the characters with a rational function \(F(p)\) as diagonal, then (R2) holds with \(k=2,\ L=2\) by the adjoint row equation for this finite-propagation operator. Compactness gives decay and RAP forces \(n\ge 4d+1\). In dimension four this excludes all three candidate dimensions 13 through 15 for comparisons with both extra properties.

Neither Fourier diagonality with rational dependence nor reduction for a repeated same-time phase is inferred from the positive-gap comparison. RAP constrains this family of extra responses and leaves open the unrestricted sharp dimension.

## 5. Unconditional lower rank for residuals, even with growing propagation

There is a stronger conclusion when (R2) is not assumed. Let \(A=U^kF(p)\) with \(F\) and \(s\ge1\) as in RAP. Suppose \(m\le n<m+s\) and let the graph balls have uniform upper bound \(C(1+R)^n\). Fix \(k\) and \(F\).

**Theorem RAR.** There are \(c,\epsilon,C_0>0\) such that for every sufficiently large \(R\) one can choose a root \(x\), escaping any prescribed finite set, such that for **every** scalar matrix \(B\) of graph propagation at most
\[
                    L=\left\lfloor\epsilon R^{1-(n-m)/s}\right\rfloor
\]
the residual rows satisfy
\[
 \dim_{\mathbb C}\operatorname{span}\left\{
        A h_y-\sum_z B(y,z)h_z:\ y\in B_{C_0 R}(x)\right\}
                              \ \ge\ c R^m .                     \tag{R3}
\]
No sign, boundedness or stationarity is required of \(B\), and the matrix may be chosen after the root and scale. Thus the exact rank cost holds even for arbitrarily small residual amplitudes. For a nonzero decaying rational profile or for \(Q\) on a four-torus this gives the following table.

| Ambient dimension | Allowed propagation for the attempted response | Minimum residual rank in the test ball |
|---|---:|---:|
| 13 | \(\epsilon R\) | \(cR^{13}\) |
| 14 | \(\epsilon R^{3/4}\) | \(cR^{13}\) |
| 15 | \(\epsilon R^{1/2}\) | \(cR^{13}\) |
| 16 | \(\epsilon R^{1/4}\) | \(cR^{13}\) |

**Proof.** Put \(\theta=(n-m)/s\in[0,1)\). For a large fixed \(D>1\) set \(K=\lceil D R^\theta\rceil\). Let \(B\) be any matrix of the stated propagation. Let \(\mathcal E\) be the span in (R3), with \(C_0=3\). Write \(\mathcal V_j=\operatorname{span}\{h_y:y\in B_j(x)\}\) for integer \(j\ge0\).

Take the \(s\) commuting multipliers \(G_i=U^{2M+k}F_i(p)\) of Section 3. Each multiplier is a scalar times \(W_i A W_i'\), where \(W_i,W_i'\) are fixed positive words. There is a common integer \(H\) bounding all the combined word lengths. For \(\mathcal E'=\sum_{i=1}^s W_i\mathcal E\) one has
\[
          G_i\mathcal V_j\subseteq
             \mathcal V_{j+L+H}+\mathcal E'
                 \qquad(1\le i\le s,\quad j+H\le 3R).
\]
This follows by applying the proposed local formula for \(A\) after \(W_i'\), then the exact local formula for \(W_i\).

Choose \(\epsilon\) so small, depending on \(D\), that \(K(L+H)\le R\) for all sufficiently large \(R\). Use only the \(s\) non-idle operations, allowing all product lengths up to \(K\). Iterating the inclusion and using their commutativity puts all such products applied to \(\mathcal V_R\) in the span
\[
                 \mathcal V_{2R}
                    +\sum_{\beta\in\mathbb N_0^s,\ |\beta|_1<K}
                          \Big(\prod_{i=1}^s G_i^{\beta_i}\Big)
                                  \mathcal E'.                  \tag{R4}
\]
The smooth test vectors are now
\[
       \Big(\prod_{i=1}^s F_i^{\beta_i}\Big)
                 U^{b+(2M+k)|\beta|_1}X^w T_v h_x
       \qquad(|\beta|_1\le K)
\]
for the positive cone of length at most \(R\). They are still independent at one root by (R1). Indeed group the terms by the **new** triple, including the displayed total exponent of \(U\). Within that group no two terms have the same \(\beta\), since it would recover the original \(b\) as well. Clearing the common polynomial denominator and using algebraic independence gives the same argument as before. The choice of \(x\) is independent of \(B\).

Thus, for constants independent of \(R,D,B\), the lower dimension and the upper dimension from (R4) give
\[
         c_1 R^m K^s\ \le\ C_1 R^n+C_2 K^s \dim\mathcal E .
\]
First fix \(D\) so large that \(C_1 R^n\le c_1 R^m K^s/2\), using \(K^s\ge D^s R^{n-m}\). Then fix \(\epsilon\) as above. This proves (R3). \(\square\)

In particular finite-rank errors in (R2) do not weaken its growth obstruction. There is also a version for the conditional application of Section 4. For bounded \(g\) write \(B_0=P(M_{|g|^2}-I)P\). If the covariance \(C\) there differs by finite rank from a nonzero decaying rational Fourier profile, then in \(n<4d+1\) the operator \(J^*B_0(I-JJ^*)\) must have infinite rank. In fact its values on the site vectors \(\mathbf1_y/\pi_y\) in the test balls have rank at least \(c R^m-O(1)\). To see this use \(J^*B_0 J=U C U\) and the finite propagation of \(B_0\) to compare (R3) for \(k=2\). Thus hidden dynamics can bypass the rational covariance obstruction only by contributing many independent off-diagonal directions.
