# Independent audit of the spectral and arithmetic costs

**Verdict.** [SC, SCQ and SCA](focus_collapse.md) pass. The high multiplicity in (SC9) is essential for the stated average cost, and the intermediate-minor expansion pays for the parameters of a row only \(O(k)\) times. The two different uses of the letter \(B\) are consistent. Section 5 below extends the result to ratios of polynomials in a fixed list of arbitrary complex parameters, with algebraic coefficients of unrestricted field degree and a cost in absolute logarithmic height. The same argument yields a volume-cost tradeoff beyond critical growth.

## 1. The forward word

Let \(a_j\) be the signed displacement just after letter \(j\), starting from zero. For the word of Section 5 the lists in application order are
\[
         1,\ldots,k,\qquad k-1,\ldots,-k,\qquad -k+1,\ldots,0 .
\]
They have lengths \(k,2k,k\), final displacement zero and signed sum
\[
          k(k+1)/2-k-k(k-1)/2=0 .
\]
The extrema \(\pm k\) occur once each. Each nonzero displacement strictly between them occurs twice. Therefore
\[
      M_k=\sum_{j=1}^{4k}a_j^2
           =2k^2+4\sum_{i=1}^{k-1}i^2
           =(4k^3+2k)/3 .
\]
The operator \(KT_{\pm\nu}\) acts by shifting first, so the heat factors at starting frequency \(p\) use \(p+a_j\nu\). The identity
\(\sum_j Q(p+a_j\nu)=4kQ(p)+M_kQ(\nu)\) includes all mixed terms of the quadratic form. The origin of the factor \(\eta^{M_k}\) is the entire word and no averaging over its permutations is used. As a finite check I separately accumulated the displacement lists for \(1\le k\le512\) and compared the shifted sums of squares at five integer starting points, giving 2,560 exact integer agreements. The general assertion follows from the displayed count.

## 2. Boundary errors and multiplicity

Let \(R_S\) denote restriction to \(S\) and \(B=P_{SS}\) the full finite compression in SCA. For any reached lift \(u\) of \(v\in F\), compare the two recursions on each letter. Inserting \(R_S^*R_S\) before the full step loses
\[
                 R_S P(I-R_S^*R_S) M_{\pm} u_j
\]
on a true intermediate input \(u_j\), with the identity in place of \(M_{\pm}\) for an idle. Each such vector is supported on the inner boundary of cardinality \(e\). Propagating each error by the remaining fixed compressed steps costs at most \(e\) dimensions. Hence the difference of the two \(4k\)-step words at the prescribed scalar has rank at most \(8ke\) on \(F\). No linear choice of a well-conditioned lift is needed, since the containing sum of error subspaces is fixed.

The subspace \(F_0\) from (SC2) has dimension at least \(D-2e\). There \(Bv=Pv\in F\), and \(B|_{F_0}\) is injective. Thus at \(z_0=\eta^{M_k}\) the matrix
\[
                    L(z)=(C_k-z B^{4k})B
\]
has kernel containing \(\ker B\) plus a disjoint subspace of dimension at least \(l=D-(8k+2)e\). The leading coefficient \(-B^{4k+1}\) has rank \(t=\operatorname{rank}B\) by self-adjointness. The common kernel bounds the rank of the whole pencil above by \(t\). In particular some \(t\)-minor is nonzero as a polynomial, and the rank of \(L(z_0)\) is at most \(t-l\). For every \(t\times t\) submatrix its columns at \(z_0\) span a space of dimension at most \(t-l\). In the determinant expansion about \(z_0\), any term with fewer than \(l\) linear increments retains more than \(t-l\) constant columns, so vanishes. This verifies the full multiplicity of (SC9), even if the kernel of \(B\) is large. Diagonal conjugation commutes with both phase matrices. One may choose the nonzero minor entirely in probability coordinates. Stationary masses enter none of its coefficients.

## 3. Row costs and field operations

Set \(N=|S|\), \(H=\sum_{y\in S}h_y\). It suffices to treat \(H<\infty\), and \(H\ge N\). Write the pencil as
\[
 [I\ I]\ \operatorname{diag}(C_k,B^{4k})\
               \binom{I}{-zI}\ B .
\]
Use \(4k\) successive layers of \(\operatorname{diag}(B,B)\) and \(4k\) layers of \(\operatorname{diag}(D_\pm,I)\) in the middle block in the required order. Apply Cauchy–Binet successively at the chosen minor size \(t\). Each intermediate index set has at most \(2^{2N}\) choices. Each elementary minor uses distinct rows, so its nonzero permutation terms number at most \((1+\Delta)^{2N}\), also for the rectangular outside factors when \(\Delta\ge1\). Each site occurs at most twice per double transition layer, once per phase layer and once in the last \(B\). Hence **at most \(12k+1\) parameter occurrences at any one site per term** suffice. Counting the signs and the rectangular factors changes lengths by \(O(kN)\). This gives \(O(kH)\) total parameter length and at most \(\exp(O(kH))\) terms after parameter substitution. Taking any coefficient in \(z\) cannot increase those bounds. Counting arbitrary separate walks for each determinant entry would lose the distinct-row bound.

For the transcendental case take the regular representation of the finite field extension over a rational function field with \(\eta\) among its variables. A common polynomial denominator for the fixed generators raised to a sufficiently large integer \(O(kH)\) clears every coefficient of every matrix entry. The degree in **all** the transcendence variables is \(O(kH)\), since multiplication adds degrees and addition takes an upper bound by the largest degree. At least one entry is nonzero by faithfulness. The monic divisor \((z-\eta^{M_k})^l\) survives the representation since \(\eta\) acts by scalars. Monic division in \(z\) works over the polynomial coefficient ring itself, and its remainder must vanish since the division over the fraction field has zero remainder. Now regard the nonzero entry as a polynomial in \(\eta\) with coefficients in the integral domain generated by the other variables and \(z\). Degrees in \(\eta\) add exactly, giving \(lM_k\le CkH\).

When \(\eta\) is algebraic, the same argument is over \(\mathbb Q(\eta)\). The monic divisor is independent of the transcendence variables, so **every** coefficient extracted in those variables remains divisible by it. Fixed denominator and matrix coefficient lists suffice for all polynomial operations. Under each embedding the sum of absolute coefficients of a fixed numerator matrix is bounded by a constant. Its products have at worst exponential coefficient growth in their length, with a fixed matrix-size loss per factor. Thus one fixed integer to an \(O(kH)\) power clears the algebraic denominators, and all conjugate sizes are at most \(\exp(O(kH))\). Choose any nonzero coefficient polynomial \(p_0(z)\) after these clearings. Its degree is at most \(t\), and removing the largest power of \(z\) dividing it retains the multiplicity at \(z_0\ne0\). The nonzero constant coefficient then has absolute value at least \(\exp(-O(kH))\) by the nonzero integer norm in the **fixed** number field. On the unit circle the polynomial bound is \((t+1)\exp(O(kH))=\exp(O(kH))\). The quotient by \(((z-z_0)/(1-z_0 z))^l\) has a removable singularity at \(z_0\) and the same boundary modulus. Evaluating the maximum bound at zero gives
\[
          lM_k\log(1/\eta)\le O(kH).
\]
Both branches yield \(H\ge c l k^2\). The choice \(k=\lfloor c_1 R\rfloor\) made sufficiently small for (SC5) also gives \(l\gtrsim R^m\) on the same balls. The coefficients of this bound may depend on the fixed step and phase as well as the alphabet and geometric constants. No Diophantine assertion about arbitrary transcendental numbers is required.

## 4. Earlier spectral steps

The range of \(R_S J\) is finite dimensional, so \(H=J^*|_F\) in Section 2 of SC is injective. The two discarded blocks of \(P|_F\) have rank at most \(e\) each. For the interior block this follows from the discrepancy supported on the inner boundary before projection off \(F\). For the exterior block it follows because only input coordinates at that boundary can contribute. This proves the needed \(F_0\) and the exact identities on it. The isometric subspace of \(A\) contains \(BF_0\cap A^{-1}(BF_0)\), where the inverse image means preimage of a subspace. Its codimension is at most \(4e\). An arbitrary unitary extension on the orthogonal complement gives the ranks \(6e,6e,2e\) in (SC3).

There are \(4k\) phase factors and two heat factors on the left of the Gaussian identity, and two further heat factors on the right. Telescoping costs at most \((24k+8)e\). The two preimage restrictions on the singular subspace cost at most \(2n_t\) independently of invertibility. The first norm bound is strict for a nonzero vector off the small subspace. Unitarity preserves that nonzero norm before the second use of \(B\). Thus the strict contradiction at \(t=q^{k^2/2}\) is justified. In passing to the full compression, the projection of its kernel onto \(F\) lies in \((BF_0)^\perp\) inside \(F\), by self-adjointness and the agreement on \(F_0\). This supplies the second loss of at most \(2e\) and yields \(D/2-(12k+8)e\) for nonzero singular values. For the Hermitian compression these are absolute eigenvalues with multiplicity.

The arithmetic bound in SCQ uses the lowest nonzero characteristic coefficient. Its absolute value is the product of the nonzero absolute eigenvalues. Clearing each row once suffices in the determinant. The principal-minor expansion for a conjugate coefficient has at most \(2^N\) principal sets and each determinant is bounded by the product of the corresponding row sums. These estimates justify both the rational and the fixed-number-field versions, including when the compression has a large nullity.

## 5. Extension to rational expressions and unbounded algebraic degrees

Fix a finite tuple \(\xi\) of arbitrary complex numbers. Allow each transition entry at a site \(y\), and both signed phase values there, to be given by
\[
                   A(\xi)/D(\xi),\qquad D(\xi)\ne0,
\]
where \(A,D\) are polynomials of degree at most \(h_y\ge1\) with algebraic coefficients. Only the at most \(\Delta\) supported transition entries need be represented. Let \(\mathcal C_y\) be the finite list of coefficients from all these representations at \(y\). Assume also that its absolute affine logarithmic height is at most \(h_y\). For a tuple \(\mathcal C\) of algebraic numbers this height is
\[
 h_{\rm aff}(\mathcal C)=
  \frac1{[L:\mathbb Q]}\sum_v [L_v:\mathbb Q_v]
                 \log\max(1,\max_{c\in\mathcal C}|c|_v),
\]
where \(L\) is any number field containing the tuple and the absolute values extend the ordinary real or \(p\)-adic ones. Equivalently take the archimedean sum over all complex embeddings, counting conjugates separately. At a finite place over \(p\), the logarithm of a nonzero element's absolute value times the local degree is minus its valuation times the log norm of the prime ideal. Factoring its principal fractional ideal and comparing with the archimedean norm gives the product formula. The normalized height is unchanged on enlarging \(L\), since the local degrees above each place add by the extension degree. There is **no uniform bound** on the algebraic degrees or on the field generated by the coefficients of the different sites.

**Claim.** The same lower bound (SC7) holds with these costs. In particular if all entries and signed phases are algebraic, one may take \(\xi\) empty and \(h_y\) equal to one plus the affine height of the site's joint list of values. The original SCA costs give the required representations for fixed \(\xi=\mathcal S\) by grouping products into monomials, with integer coefficients of log size at most \(h_y\).

**Proof.** Use the minor of Section 2 above. Take \(Q_y\) to be the product of all the denominators at \(y\). Multiply the minor by the nonzero common factor
\[
                      \prod_{y\in S} Q_y(\xi)^{12k+1}.
\]
The count of parameter occurrences in Section 3 shows that in every expanded term each occurrence may use its polynomial numerator times the complementary factors of \(Q_y\). Pad unused slots with \(Q_y\) itself. Before evaluation at \(\xi\) the resulting polynomial in the parameters has total degree \(O_\Delta(kH)\), where \(H=\sum_{y\in S}h_y\). It has at most \(\exp(O_{\Delta,\xi}(kH))\) expanded summands, each involving at most \(C_\Delta k\) coefficients from \(\mathcal C_y\) per site. Indeed the number of monomials of a degree-\(h_y\) polynomial in a fixed number of parameters is at most \((1+h_y)^{|\xi|}\), and the site occurs only \(O_\Delta(k)\) times. There is no summation over separate denominator choices for different determinant entries beyond this bound.

Use the fixed finitely generated field \(\overline{\mathbb Q}(\xi,\eta)\) over \(\overline{\mathbb Q}\). Choose a transcendence basis containing \(\eta\) if \(\eta\) is transcendental. Represent the finite extension over the corresponding rational function field by its regular representation. The algebraic coefficients of all rows act as scalars here. The matrices of the fixed generators have a fixed common polynomial denominator. After clearing it to an \(O(kH)\) power, all matrix entries have degree \(O(kH)\) in the basis variables, and some entry is nonzero. As in Section 3 the divisor survives. For transcendental \(\eta\), degree in that one variable gives the assertion immediately.

For algebraic \(\eta\), select a nonzero polynomial \(p_0(z)\) by extracting a coefficient in the transcendence variables and remove any initial power of \(z\). Put its coefficients, the row coefficients, \(\eta\), and the finitely many fixed algebraic matrix coefficients into one number field \(L\), which may depend on the ball. Write \(\mathcal C_*\) for the fixed coefficient list, including the common polynomial denominator. At every place \(v\) put \(M_v(\mathcal C)=\max(1,\max_{c\in\mathcal C}|c|_v)\). The coefficient expansion gives
\[
 \log M_v(\operatorname{coeff}p_0)
 \le C k H\big(\mathbf1_{v\mid\infty}+\log M_v(\mathcal C_*)\big)
                + C k\sum_y\log M_v(\mathcal C_y).
\]
The archimedean term pays for the number of summands, including the matrix products. At a finite place the ultrametric inequality needs no such term. This proves
\[
                    h_{\rm aff}(\operatorname{coeff}p_0)
                                 \le C' k H
\]
with no dependence on \([L:\mathbb Q]\).

Let \(a=p_0(0)\ne0\). For each embedding \(\sigma:L\to\mathbb C\) that fixes \(\eta\), use the disk argument on \(\sigma p_0\). The root still occurs with multiplicity at least \(l\). For every other embedding use the trivial coefficient bound. Thus
\[
 \log|\sigma a|
 \le \log M_\sigma(\operatorname{coeff}p_0)+\log(t+1)
       -\mathbf1_{\sigma\eta=\eta}\, lM_k\log(1/\eta).
\]
At finite places use \(\log|a|_v\le\log M_v(\operatorname{coeff}p_0)\). Exactly \([L:\mathbb Q(\eta)]\) embeddings fix \(\eta\). Summing by the product formula and dividing by \([L:\mathbb Q]\) gives
\[
     \frac{lM_k\log(1/\eta)}{[\mathbb Q(\eta):\mathbb Q]}
        \le h_{\rm aff}(\operatorname{coeff}p_0)+\log(t+1)
        \le C'' kH .
\]
Only the degree of the fixed multiplier \(\eta\) remains. This proves (SC7) also in the algebraic case. \(\square\)

In the special case of entirely algebraic site parameters and transcendental \(\eta\), the pencil already gives a contradiction whenever \(l>0\). A nonzero polynomial over algebraic numbers cannot have \(\eta^{M_k}\) as a root. More generally \(\eta\) must be algebraic over the field generated by the parameters in any single tested ball with \(l>0\).

## 6. A volume-cost tradeoff

The argument of SCA uses the local rank \(D\) and inner boundary count \(e\). On any finite set with \(D>0\), for the costs of SCA or Section 5, it gives
\[
                         H\ge c\,D^3/(1+e)^2 .                 \tag{RC}
\]
Indeed when \(D/(1+e)\) is sufficiently large, take \(k=\lfloor D/(32(1+e))\rfloor\), so \(l\ge D/2\) and \(k\gtrsim D/(1+e)\). Use \(H\ge c l k^2\). In the bounded-ratio case \(H\ge |S|\ge D\) gives the same estimate with a changed constant.

For bounded degree use KF to choose a root with \(D(B_R(x))\gtrsim R^m\). Some radius \(s\in[R,2R]\) has \(e_1(B_s(x))\le V(2R)/R\), by the shell sum. As \(V(2R)\gtrsim R^m\), (RC) implies
\[
  \sum_{y\in B_{2R}(x)}h_y\gtrsim \frac{R^{3m+2}}{V(2R)^2},
 \qquad
  \frac{1}{|B_{2R}(x)|}\sum_{y\in B_{2R}(x)}h_y
                    \gtrsim\frac{R^{3m+2}}{V(2R)^3}.
\]
For example \(V(R)=O(R^{m+\theta})\), \(0\le\theta<2/3\), forces average cost at least order \(R^{2-3\theta}\) on the resulting balls. The uniform volume bound of spatial dimension \(m+1\) alone does not force divergence by this estimate.
