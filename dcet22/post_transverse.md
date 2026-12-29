# The sharp visible dimension when part of the manifold is unobserved

## 1. Result

Use [TR](../dcet21/lead_transverse.md). Let \(e\) be the maximum rank of the observed gradient algebra \(\mathcal A\) on the smooth manifold of dimension \(d\), and suppose the reached energy dimensions are bounded by one finite integer. Take \(u_1,\ldots,u_e\in\mathcal A\) with linearly independent differentials somewhere, and suppose on the regular set that
\[
                          b L u_i=c_i,\qquad b,c_i\in\mathcal A,
                   \qquad b\not\equiv0 .                         \tag{TV1}
\]
Use the same meaning of the global quotient identity as TR. This condition is automatic if the original letter tuple already has maximum differential rank \(e\), by selecting independent eigenletters. No global smooth quotient or metric on the space of fibers is assumed.

**Theorem TV.** In the two all-order high-rank regimes of [QS](uv_shift.md), under (TV1) the exact answer is
\[
  n_{\min}=
     \begin{cases}
       e+1,&\sup_\lambda\#\{\mu:\Pi_\mu A_p\Pi_\lambda\ne0
                                  \text{ for some }p\}<\infty,\\
       \infty,&\text{otherwise}.
     \end{cases}                                                \tag{TV2}
\]
For finite valence the uniform projected orbit dimension of [VH](uv_holonomic.md) satisfies \(D(k)\asymp(1+k)^e\). The positive comparison can use every time in a prescribed compact positive interval. On finite lists of rank \(r>e\) the finite answer remains exact. For infinite valence only \(n<r\) is excluded on a prescribed finite list.

TR already gives the equivalence of finiteness and the strict lower bound. We give a proof of the sharper upper exponent. There is a specific issue with applying QS in this setting. The ambient count of eigenmodes below frequency \(r\) can grow like \(r^d\), while the reached word count grows only like \(r^e\). A negligible ambient fraction need not be negligible in the measured space. We obtain the necessary order estimates within the measured space by multiplying by a controlled power of a fixed regularity determinant and then using ordinary Fourier series in transverse charts.

## 2. The algebra on a regular patch

Assume finite valence. Every finite differential word on a reached energy vector has finite spectral support, and their applied span on 1 is the full algebraic sum of reached levels, by positive-time interpolation. Every member of \(\mathcal A\) is such a finite spectral sum. By TR, on a regular patch with \(b\ne0\) the reached spectral vectors depend only on \(u\), and the cometric \(g^{ij}_{\rm tr}=\Gamma(u_i,u_j)\), the letters and the first-order coefficients \(Lu_i\) belong to a finite algebraic extension of \(\mathbb C(u)\). The local operator is
\[
           L=-g^{ij}_{\rm tr}\partial_i\partial_j
                                   + (Lu_i)\partial_i .
\]
Repeated indices are summed here. Derivatives of the algebraic coefficients are rational expressions in gradient products by (TR3). Thus all coefficients used below are fractions of globally smooth functions in \(\mathcal A\) on the locus of nonvanishing denominators. A polynomial identity among those global functions valid on one nonempty open patch holds globally by finite spectral support and unique continuation. In particular every nonzero denominator is nonzero almost everywhere.

Use the real differential word generators and their complexification \(R\) from [QV](uv_ore.md), acting on the reached finite spectral sums. Its action by transverse differential operators on one connected regular patch is faithful. A differential operator vanishing on the patch sends each reached vector under consideration to a finite spectral sum vanishing on the patch and hence to zero. Conversely the polynomials in \(u_i\) test all transverse jets there. The domain argument, order additivity, Ore construction and coefficient filtration of QV §§2–3 and [DQV §2](dual_audit_qv.md) therefore apply with \(e\) in place of \(d\). In particular \(R\) has growth \(\asymp k^{2e}\), and the symbol fraction field is algebraic over the rational cotangent field in \(2e\) variables and contains it.

We verify the adjoint convention despite the missing global quotient. For \(P\in R\) of transverse order \(l\), express the coordinate derivatives locally using the first-order fields \([L,u_i]\) and multiplication coefficients as in DQV. By commuting the coefficients leftward, each term uses at most \(l\) such fields. Multiply on the left by a common real nonzero denominator \(a\in\mathcal A\). Then \(aP\) agrees on the reached domain with an ambient word combination of smooth multiplications in \(\mathcal A\) on the left and at most \(l\) of these fields on the right. This holds globally by the faithfulness argument, including for complex coefficients by multiplying denominators by their conjugates. Taking adjoints on the reached finite spectral sums is legitimate since this domain is preserved by the words and their reversals. The principal symbol of the adjoint of each first-order field with convention \(-i\partial\mapsto\xi\) is the conjugate symbol, by its skew-adjointness. Reversal of the products shows the same for \(P^*a\) and, by division of leading symbols, for \(P^*\). Thus the involution respects transverse order and symbols.

Let \(W_j\) denote the projected words of length through \(j\) on the unit, with \(n_j=\dim W_j\asymp(1+j)^e\) by TR. On a regular patch each is of differential cost \(O(1+j)\), using whole-level valence for each intervening projection. By the local algebraic degree, vanishing-order and Jensen arguments of QV §§3 and 6, valid in the transverse \(u\) variables alone, we have
\[
 W_j\subseteq\mathbf1_{[0,C(1+j)^2]}(L)L^2(M),\qquad
          \dim(\ker P\cap W_j)\le C_P(1+j)^{e-1}\quad(P\ne0).
                                                               \tag{TV3}
\]
For the first assertion use the maximum on regular complex polydisks and the local eigen-equation as in (QV5). For the second, use a point where a top pure derivative of \(P\) has nonzero coefficient after a linear coordinate change. The surviving Taylor indices have bounded exponent in one variable. The field norm bounds vanishing order by \(O(1+j)\) there. No global analytic atlas on the ambient manifold is needed.

Choose integers \(j\to\infty\) attaining the positive finite upper limit of \(n_j/j^e\) asymptotically. Then for each \(\eta>0\)
\[
             \limsup_j n_{j+\lceil\eta j\rceil}/n_j
                                      \le(1+\eta)^e,              \tag{TV4}
\]
and \(n_{j+l}/n_j\to1\) at fixed \(l\). The compressed word matrices therefore give the faithful representation modulo vanishing relative rank in QV §3. The derivation recurrence, energy-diagonal representation of the centralizer and commutativity of that centralizer in QV §4 apply verbatim. They use bounded multiplicity and finite valence in the reached spaces. They use no ambient Weyl count.

## 3. Most directions can be tested on a compact regular set

For every function \(a\in\mathcal A\) not identically zero, rescale to \(\|a\|_\infty\le1\). At fixed \(\epsilon>0\) there is a number \(\delta>0\) and a subspace \(Y_j\subset W_j\) of codimension at most \(\epsilon n_j\) such that
\[
       \|\mathbf1_{\{|a|<\delta\}}f\|_2\le e^{-j}\|f\|_2
                               \quad(f\in Y_j,\ j\text{ large}).   \tag{TV5}
\]
Here and below \(j\) runs along (TV4).

Choose a nonempty open set \(U\) where \(|a|\ge a_0>0\). The [spectral inequality of Burq and Moyano, Theorem 1, (1.6)](https://arxiv.org/pdf/1912.07402#page=3), applied to the fixed smooth compact ambient manifold, gives
\[
                    \|\mathbf1_U f\|_2\ge e^{-C_U j}\|f\|_2
                                            \qquad(f\in W_j)
\]
by (TV3) and the probability normalization. This is the only quantitative continuation input used here. For \(k=\lceil\eta j\rceil\), \(a^k W_j\) has dimension \(n_j\) by injectivity and belongs to \(W_{j+c k}\) for a fixed integer \(c\), by the commutator formula for \(a\). Take \(\eta>0\) so small that (TV4) gives \(n_{j+ck}\le(1+\epsilon)n_j\) eventually. The intersection \(Y_j=W_j\cap a^k W_j\) has the desired codimension. For \(f=a^k v\) in this intersection,
\[
        \|f\|_2\ge a_0^k e^{-C_U j}\|v\|_2,\qquad
        \|\mathbf1_{\{|a|<\delta\}}f\|_2\le\delta^k\|v\|_2 .
\]
Taking \(\delta<a_0 e^{-(C_U+2)/\eta}\) proves (TV5). The same assertion holds for \(W_{j+l}\) with any fixed \(l\) by (TV4). One can use a product for \(a\) to enforce any finite number of regularity conditions simultaneously, since nonzero gradient expressions are nonzero almost everywhere.

## 4. A singular value estimate in the visible dimension

Let \(P\) be a fixed nonzero word combination of transverse order \(m\). Its compression to \(W_j\) has all but \(\epsilon n_j\) singular values in
\[
                 [c_\epsilon j^m,\ C_\epsilon j^m]               \tag{TV6}
\]
for sufficiently large \(j\). Constants can depend on \(P\) and \(\epsilon\). By the fixed boundary estimate in Section 2 it suffices to work with the map before compressing the output.

For the upper estimate use the denominator \(a\) of Section 2 for which \(aP\) agrees on our domain with a global smooth ambient operator of order at most \(m\). Hence \(\|aP f\|\le C j^m\|f\|\) by (TV3) and elliptic regularity. Apply (TV5) on the fixed enlargement \(W_{j+l}\) containing the outputs, and restrict the inputs to the inverse image of its large subspace. The lost codimension is at most that of the output restriction. On the remaining inputs the bound for \(aP\) gives the required estimate since \(\|a v\|\ge(\delta/2)\|v\|\) on that subspace. This includes transverse order zero. All codimension losses may be made any prescribed small fraction by reducing the initial \(\epsilon\).

For the lower estimate take \(a\) in (TV5) to include the gradient Gram determinant, drift and coefficient denominators and the squared absolute numerator of one nonzero principal coefficient in the chosen transverse coordinates. All these factors can be taken in \(\mathcal A\). The local formula for \(P\) is obtained by the global quotient identities, so the **same** expression is valid on all regular sheets where these factors are nonzero. For the resulting compact set \(K=\{|a|\ge\delta\}\) take finitely many relatively compact product charts \((u,y)\) on a neighborhood of \(K\). On each, the restrictions of \(f\in W_j\) depend only on \(u\), the coordinates \(y\) ranging in a fixed box along the local fibers. Write these functions as \(f_\alpha(u)\), and write \(P_\alpha\) for the transverse expression. The coefficients are smooth with uniform local derivative bounds, and the principal polynomials \(p_{\alpha,x}(\xi)\) of degree \(m\) are nonzero throughout the closed smaller boxes in use. Work on boxes with interior margins so that smaller core boxes cover \(K\). Integrating in \(y\) gives an ordinary positive bounded density on each \(u\)-box, bounded below. Local coordinate derivatives are controlled by smooth ambient derivatives there. Consequently
\[
 \begin{split}
   &\sum_\alpha\|f_\alpha\|^2_{L^2(\mathrm{core})}
                     \ge c\,\|\mathbf1_K f\|^2,\\
   &\sum_\alpha\|f_\alpha\|^2_{H^l(\mathrm{box})}
                     \le C_l j^{2l}\|f\|^2 \quad(0\le l\le m+1),\\
   &\sum_\alpha\|P_\alpha f_\alpha\|^2_{L^2(\mathrm{box})}
                     \le C\|P f\|^2 .
 \end{split}                                                      \tag{TV7}
\]
The constants depend on the chosen compact set, which is fixed before the following small parameters.

Let \(B_j\) be a subspace with \(\|P f\|\le \gamma j^m\|f\|\) on it. Intersect with \(Y_j\) from (TV5). We count the dimension of this intersection by an injective list of Fourier coefficients in dimension \(e\). In each \(u\)-box take a mesh of cubes of small side \(\ell\) meeting the core. Attach translated smooth cutoffs \(\chi_\nu\) equal to one on each such cube, supported strictly within a concentric cube of side \(3\ell\), still in the box. Their overlap is bounded independently of \(\ell\). Regard \(g_\nu=\chi_\nu f_\alpha\) as functions on the corresponding periodic cubes with orthonormal Fourier coefficients. The index \(\nu\) includes the chart. Put \(x_\nu\) for the centers.

For a unit vector in \(B_j\cap Y_j\), (TV7) gives
\[
 \begin{split}
   &\sum_\nu\|g_\nu\|^2\ge c_0>0,\qquad
    j^{-2}\sum_\nu\|\nabla g_\nu\|^2\le C+O_\ell(j^{-1}),\\
   &\sum_\nu\|p_{\alpha,x_\nu}(-i\partial/j)g_\nu\|^2
                \le C(\gamma^2+\ell^2)+O_\ell(j^{-1}).
 \end{split}                                                      \tag{TV8}
\]
Here \(C,c_0\) do not depend on \(\ell,\gamma\) for \(0<\gamma<1\). In the last inequality compare the frozen principal part with \(j^{-m}\chi_\nu P_\alpha f_\alpha\). Top coefficients vary by \(O(\ell)\). Terms with derivatives on cutoffs and lower orders cost at least one inverse factor of \(j\) for fixed \(\ell\). Squaring and summing uses bounded overlap. For \(m=0\) the derivative terms are absent.

Keep only coefficients of \(g_\nu\) whose rescaled frequencies \(\xi=2\pi k/(3\ell j)\) satisfy
\[
              |\xi|\le A,\qquad |p_{\alpha,x_\nu}(\xi)|\le\theta.
\]
Choose \(A\) large so the high-frequency discard costs below \(c_0/4\) in squared norm by (TV8). On this fixed frequency ball the volume of the second sublevel set tends uniformly to zero with \(\theta\) over the compact family of nonzero principal polynomials. Indeed otherwise a convergent sequence of these polynomials would have a nonzero limit vanishing on a set of positive volume. For fixed \(\ell\) the limsup of the lattice count divided by \(j^e\) is bounded by the corresponding closed-set volume times \((3\ell/(2\pi))^e\), by outer approximation. The sum of \(\ell^e\) over cubes is bounded independently of \(\ell\). Choose \(\theta\) so the total retained count is at most an arbitrary small fraction of \(n_j\asymp j^e\) for all large \(j\). Then choose \(\ell\) and \(\gamma\) sufficiently small that the low-frequency discard costs below \(c_0/4\) by the last line of (TV8), dividing by \(\theta^2\). The order of choices is valid since the sublevel estimate was uniform and all mesh-dependent errors tend to zero with \(j\) for the fixed mesh.

Every unit vector in \(B_j\cap Y_j\) therefore has nonzero retained coefficients. Their number bounds its dimension. Adding back the small codimension lost in (TV5) proves the required lower singular estimate. Intersecting also with the kernel of the outgoing part of \(P\) changes dimensions by \(o(n_j)\). This proves (TV6). The estimate extends to every fixed nonzero fraction with its signed order by the product, inverse and rank-perturbation argument of [QS §3.1](uv_shift.md).

## 5. Application of the shift theorem

We list the interfaces to the earlier algebraic proof explicitly.

1. The transverse word algebra is a faithful scalar differential domain, closed under adjoint in the reached representation, with growth \(k^{2e}\), symbol fraction field of transcendence degree \(2e\) and ordinary commutator order drop. The local coefficient field is contained in its division ring by (TV1), the gradient commutator rule and division by nonzero multiplications. Thus the linear-cost denominator argument of [DQV §8](dual_audit_qv.md) applies.
2. On the sequence of Section 2, QV gives its rank representation and finite recurrences. The centralizer of \(L\) is commutative by the bounded-multiplicity proof there. All word and centralizer representatives have uniformly bounded numbers of entries per row and column modulo rank-negligible errors, by the given whole-energy valence and multiplicity bounds.
3. By (TV6) on this same sequence the sparse proof of QS §3.2 gives the order equality for the positive diagonal projection and one common ordering of all real residue norms. This is where the ambient-dimensional proof required replacement. No uniform limit of densities at a singular quotient point is used.
4. QS §§4–6 now give an integral lattice of shift labels of rank at most \(e\). Its degree derivations preserve the canonical transverse symplectic form because the symbol field is algebraic over the transverse cotangent field with the canonical bracket. They commute with the transverse Euler vector field, giving isotropy. The right dimension bound follows by counting labels in the finite generator list as in DQV8.
5. The finite Hankel specialization of [VH-F](uv_holonomic.md) and [DQV8](dual_audit_qv.md) uses bounded reached multiplicities and the actual finite projected words. The final multiplier obtained by repeated commutation on the patch acts on the reached domain as multiplication by its value on \(1\), globally. Indeed for any reached finite spectral vector \(v\) the difference of these two actions is zero on the patch. To see that this implies global equality without assuming closure of all reached spectral sums under multiplication, use (TV1). Every such \(v\) and every word output is a quotient in \(\mathcal A\) off the common zero set of finitely many denominators. Clearing them yields a gradient expression vanishing on the patch and thus globally. A nonzero such multiplier is injective on each reached eigenspace by the same argument. Consequently the exceptional parameter repair in VH works with the ambient adjoint and transverse commutators. Interpolating on the uniformly bounded number of possible energies at each step gives \(D(k)\le C(1+k)^e\).

The unit monomials in \(e\) independent coordinates give the matching lower exponent. The positive kernel and the placement argument of TR now give \(e+1\), as asserted. \(\square\)

The hypothesis (TV1) can fail for an algebra with hidden drift. No unrestricted assertion for \(e<d\) is intended. A separate [review of the order estimates and specialization](review_tv.md) accompanies this extension.
