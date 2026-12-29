# Independent audit of the compact-error exponent \(3d+1\)

27 December 2026. I checked [KF](kernel_freedom.md), its use of [K-plus](kernel_lower.md), the normalization in (K11) of [K](kernel_sparse.md), and the relevant transfer of KF-A in [KM](kernel_mixed.md).

## Verdict

**I found no blocking mathematical error in KF-A or in the deduction \(n\ge3d+1\).** In particular the first four-torus phase pairs with compact multiplication defects require at least **13** Euclidean dimensions under a fixed positive separation and a finite jump bound. This is a lower bound. The abstract group-of-monomials example does not establish a stochastic realization at 13.

Two statement clarifications are advisable. Write \(t\in\mathbb N,\ t\ge1\) explicitly in KF2, since the word schedules use an integer parameter. Also spell out that \(L_s=M_{J\chi_s}J-JM_{\chi_s}\) is compact as an operator from the **whole reached continuum space** into the atomic space for each tested first phase. Compactness of its restriction to the finite observed input space alone would be automatic and would not imply KP2. With both signs in a lattice basis the reached space is all torus \(L^2\).

## 1. Ultrapower and Ore localization

I checked the algebra on unrestricted sequences. The proof does not assume that negative powers of the heat multiplier are bounded on the Hilbert space. For normal monomials the exact multiplication law including scalars is
\[
 (U^uX^wT_v)(U^aX^bT_c)
    = e^{-aQ(v)-2D(v,b)}U^{u+a}X^{w+b+av}T_{v+c}.
\]
In particular the sign in \(T_jUT_j^{-1}=e^{-Q(e_j)}X_jU\) and the inverse factor in \(\tau(T_j)=e^{Q(e_j)}X_j^{-1}T_j\) are correct. The shift automorphisms commute with one another by symmetry of \(D\). Successive skew Laurent extensions have no zero divisors, since the top nonzero coefficients multiply after applying an automorphism.

For the common multiples, left or right multiplication of the finite monomial box by a fixed Laurent polynomial enlarges the \(U,T\) radii by \(O(1)\), the \(X\) radii by \(O(m+1)\). The drift \(av\) above is linear in the varied exponent in either order. The enlarged dimension divided by the original one tends to one when the \(X\)-radii are \(m^2\). Both images have the original dimension by absence of zero divisors, so their intersection is nonzero. This verifies the left and right Ore conditions, including the version without \(U\).

The module orientation in the localization is correct. A common **left** multiple \(d=ca\) gives \(a^{-1}=d^{-1}c\), hence \(a^{-1}\mathcal A\subseteq d^{-1}\mathcal A\) as right modules. Each is free of rank one. Under these identifications the map into the larger copy is left multiplication by \(c\). Tensoring the directed union with the left module, the image of \(1\otimes h\) is zero precisely when some nonzero \(d\) has \(dh=0\). No assertion that arbitrary individual torsion elements admit inverses on the original sequence space is being used.

The minimal shift subset is used correctly. Since \(J_0\) is not uniformly dependent, choose rows free of all \(J_0\)-relations through increasing bounds. A finite nonzero operator over the ultrapower field would give a fixed finite monomial list and coefficients simultaneously not all zero on a large set. This is impossible by the choices of the rows. Conversely coefficients of a bounded relation can be normalized at one of finitely many positions on a large set. Their magnitudes need no uniform real bound. Thus \(h\) survives localization even though some \(y_\nu\) in KF3 might disappear.

The action \(c\otimes v\mapsto\sigma(c)\otimes T_i v\) respects the balanced tensor relations by \(T_i(a v)=\sigma(a)T_i v\). After localization the two extreme coefficients of any surviving row relation are invertible on the left. Forward and backward solution expresses the entire cyclic span in at most \(2R\) successive iterates. A one-term relation would force that row to be zero, which is harmless except for the explicitly surviving \(h\).

## 2. The two degrees and the formal recurrence

On \(\mathcal A_0\) the leading part in \(X_i\) is homogeneous under multiplication. Even if several monomials tie at the top, the product of the leading parts is nonzero by the domain property, so \(d_X(ab)=d_X(a)+d_X(b)\). Passing to left fractions by common left multiples gives a well-defined degree difference and the upper maximum inequality under addition. In particular no commutativity of coefficient division is being assumed.

The automorphism \(\tau\) preserves \(d_X\) because the remaining shifts have indices \(j\ne i\). The same fact addresses a possible hidden degree loss when writing (KF6) as \(\sum_{j,u}a_{ju}U^uT^j\). A monomial \(U^u X^w T_v\) in \(a_j\) has \(v_i=0\), and moving \(U^u\) to the right changes \(w\) to \(w-uv\) up to scalar. Its \(i\)-th coordinate stays unchanged. Thus \(|d_X(a_{ju})|\le R\) for nonzero grouped coefficients even though other exponents can grow. This one sentence would make Section 4 clearer.

On \(\widehat D=D_0((U^{-1};\tau))\), conjugation by the removed shift sends \(U\) to \(c X_iU\). It is compatible with the twisted product. In detail, on \(D_0\) one has
\[
                   \sigma\tau=\operatorname{Ad}_{X_i}\tau\sigma
\]
by checking \(X_k,T_j\) and extending to fractions. Since \(\tau(X_i)=X_i\), the coefficient of \(\sigma^j(aU^r)\) equals \(\sigma^j(a)c_j^r X_i^{jr}\) for all signed \(j,r\). This proves the \(+jr\) drift of KF5. The series extension preserves the top \(U\)-degree. Products at any fixed exponent use finitely many coefficients of upper-bounded series.

For the cyclic subspace of \(h\), nonzero first and last coefficients of its minimal relation force at least two different slopes in the upper envelope of \(d_U(a_j)+js\) as \(s\) runs over the reals. A rational tie exists. The formal sequence space \(\mathcal E_s\) is closed under left scalars and under \(\Sigma^{\pm1}\), and has discrete levels in \(m^{-1}\mathbb Z\) for \(s=p/m\). A nonzero element has an actual highest occupied level. This last assertion would not follow from an arbitrary real bound without discreteness, but rationality supplies it here.

At output level \(t+H\), a term of \(U\)-degree \(u\) at shift \(j\) uses input level \(t'=t+H-u-js\ge t\). Only the maximizing leading terms involve new unknowns. All other contributions at fixed \(t,n\) are finite because the input has a common upper level bound. For each maximizing index the translation \(n\mapsto n+j\) maps the output progression bijectively onto \(K_t\), and two such indices differ by a multiple of \(m\). The coefficient operation is the composition of the automorphism and right monomial factor in KF5, then \(\tau^u\), then left multiplication by the leading coefficient. Each is additive and bijective on \(D_0\). No scalar commutation or linearity of the resulting difference polynomial over \(D_1\) is required.

For a tie, choosing an initial block of \((j_{\max}-j_{\min})/m\) values and solving forward and backward by the extreme operations works at every integer of that progression. For a unique maximizer each entry is solved separately. Descending by \(1/m\) makes each output level final once solved. There is no convergence issue because only upper-bounded formal series are required at any one index. With zero right side a nonzero initial block at the top produces a nonzero solution. The proof of surjectivity and the kernel-at-a-tie assertion are therefore sound.

The homomorphism on the cyclic basis respects the final dependence by construction. Extending across any remaining cyclic generator modulo the current invariant span uses an inhomogeneous equation with that generator's relation polynomial. Surjectivity at the **same** \(s\) solves it. Invertibility of the quotient shift makes the relative cyclic basis valid in both directions. The map need not be injective and only the image of \(h\) must be nonzero.

## 3. Slope control, intercepts and the contradiction

The slope is initially obtained using the minimal relation over \(D_1\), which need not have uniformly small coefficients. Uniformity is then recovered from the **original** bounded relation of the nonzero image \(\Phi(h)\). A unique maximizer \(u+js\) in that relation would annihilate a nonzero top coefficient by one invertible operation. Two maximizing pairs have distinct \(j\)'s, so \(|s|\le2R\). This removes a possible circularity in the slope argument.

I recalculated KF9 as follows. At the input \(n+j,t'\), the integer \(U\)-exponent is \(k=t'+s(n+j)\). The actual \(X_i\)-degree after applying one term is \(d_X(Y_{n+j,t'})+jk+d_X(a_{ju})\). The intervening \(\tau^u\) has no effect on it. Adding \(tn+sn^2/2\) gives
\[
 \begin{aligned}
       &d_X(Y_{n+j,t'})+jk+d_X(a_{ju})+tn+sn^2/2\\
       &\qquad = W_Y(n+j,t')+d_X(a_{ju})+sj^2/2-(t'-t)n .
 \end{aligned}
\]
This verifies the sign of the last term and the factor \(1/2\). The bounded part has magnitude at most \(R+R^3=:C_0\). The comparison uses the rule that one strictly largest degree cannot cancel. It does not assume equality of degree after adding tied terms.

For the upper bound, at nonnegative \(n\) the extra term \(-(t'-t)n\) cannot increase the degree. Choose the largest maximizing \(j_+\). The same-level competitors are at least one index earlier, so a slope \(C=2C_0+1\) absorbs the maximal loss of \(2C_0\). Earlier levels already solved in the downward induction may come from indices later by at most \(2R\). Enlarging the **intercept** by \(2CR+2C_0\) relative to the finitely many relevant higher-level intercepts absorbs them. For each fixed level the number of levels from the top is finite, and the bounded initial portion with possibly negative indices only changes the intercept. This proves the first part of KF8 with a single slope, without any uniform claim on those intercepts.

At the top level there are no higher contributions. At every nonzero coefficient use the least maximizing shift \(j_-\) to make it the earliest term in its recurrence. Some later nonzero coefficient must have normalized degree no smaller than the current degree minus \(2C_0\). All these comparisons have \(t'=t\), even at negative starting indices. Repetition advances by at least one index per comparison. Hence arbitrarily far along the positive progression the lower bound \(-Cn-C'_Y\) holds. No lower bound is asserted at every positive index.

Finally, choose \(B=2C+1\) from \(R\) alone. This fixed \(B\) can be used **before** taking the span in KF3 and extending the map \(\Phi\). Left multiplication by \(U^B\) applies only \(\tau^B\) to each coefficient and moves the level from \(t_0\) to \(t_0+B\). It increases the normalized degree by \(Bn\). The difference between the lower slope \(B-C\) and the upper slope \(C\) is one. The right side has only finitely many terms with degree-zero scalars in the ultrapower field, so any dependence of its intercepts on \(\Phi,B,\nu\) is harmless. They are fixed when \(n\) is sent to infinity on the selected progression. In contrast, mere finiteness of the number of neighbors separately at each site would not give a common finite number of summands in the ultrapower. The stated common bound is genuinely used.

## 4. From compact errors to the graph bound

For the full signed character family, conjugation and linear combinations preserve compactness of the errors. The normalization in K11 follows by applying \((|G_s|+I)^{-1}\) to the identity for \((|G_s|^2-I)u_p\). Both coefficient norms in that calculation are at most one. The error for one normalized step is bounded by twice the forward defect norm plus the reverse one. Compactness sends these norms to zero along the orthonormal characters escaping to infinity. Telescoping **fixed** finitely many paths gives KP2. At sites missing any shifted frequency the sum of squared differences already pays \(w_x|u_p(x)|^2\), and the mass of every fixed finite set under these weights tends to zero by orthonormality. Thus each prescribed finite translated pattern appears on one row off any chosen finite set for sufficiently large starting translation. There is no quantitative uniform rate of compactness needed here.

For the pure Laurent obstruction, choose one integer ray separating all \(D(v_*,w)\) in the fixed box of \(w\)'s. At consecutive points \((m+k)v_*\) the determinant is a Laurent polynomial in \(e^{-2m Q(v_*)}\) after nonzero individual scalings. The least power pairs descending \(u\)'s with ascending \(k\)'s, including signed \(u\). Within a tied \(u\)-block the coefficient is a Vandermonde in the distinct positive \(e^{2D(v_*,w)}\) multiplied by nonzero factors. This verifies the extension of K-plus to all bounded signed monomials. The sign change in \(X\) relative to K-plus merely inverts the Vandermonde nodes. The exceptional-site version of KF-A is valid since the fixed \(m\)-neighborhoods of a finite set are finite under bounded degree.

Starting the spatial word at \(p-v\) gives the heat exponent
\[
     -N Q(p)+2D(p,Nv-S)-NQ(v)+2D(v,S)-\sum_\ell Q(v_\ell)
\]
with \(v_\ell\) the pre-letter displacements. This establishes the \(X^{Nv-S}\) sign in KF1. There are \(t+1\) choices of idle length, \((2t^2+1)^d\) zero-endpoint sums, and \(V_d(t)\) terminal displacements with zero additional sum. Their triples are distinct and fit in \((2d+6)t+1\) steps. KF-A gives independence on a **single row for each finite family**. It does not give one site for all \(t\), nor does the ball proof require one.
 
The resulting cardinality grows as \((4^d/d!)t^{3d+1}\). At \(d=4\) this is \((32/3)t^{13}\) at graph radii \(14t+1\). Packing an \(a\)-separated Euclidean set with a fixed jump bound \(L\) gives \((1+2L(14t+1)/a)^n\), excluding every \(n<13\). The use of the supremum over sites is essential. There is no proof here of such growth from a single preassigned root.

## 5. Additional checks in KM and at the endpoint

The main bound under compactness of every pair does not depend on KM. I checked the parts of KM transferring the algebra to a stabilized prime. Annihilators are radical by componentwise multiplication. For each independent set of \(m\) generators, localization at its polynomial field leaves a finite-dimensional algebra of uniformly bounded dimension on any row that survives, using the uniform dependence on adjoining one more generator. The remaining variables and their inverses satisfy bounded-degree relations with nonzero extreme coefficients there. The number of maximal primes is bounded by the dimension. Translates may change degrees, but translating the prime back preserves its transcendence degree and the number of possibilities. The argument needs no uniform bounds on the transformed polynomial degrees.

When \(S\ne0\), a nonzero \(v\in S\) gives a transcendental \(X^v\) modulo the prime, since its shifts give infinitely many different scalar multiples satisfying the same proposed polynomial. The block Vandermonde of KM1 then separates the groups of monomials. It is important that the coefficient field \(F_0\) be fixed by the stabilizer. This follows from \(D(S,L)=0\). The images of the independent stabilizer shifts in the complementary lattice are rationally independent because \(S\cap L=0\). A rational functional taking value one on the removed shift and zero on the others gives the required \(d_X\). Its maximum on exponents is additive on products since the product of two leading homogeneous parts is nonzero in the skew Laurent domain. The initial degree bound in KF8 must be enlarged by the fixed norm of this functional, as stated in KM. The formal levels still use the integer \(U\)-exponents, so the use of a rational weight on the other variables causes no new progression issue.

In the transverse count \(T_v U^N X^w T_a\) has exponent \(w+Nv\), so the required sum \(Na-w\) is independent of the transverse shift. A single small constant bounds the prescribed lattice coordinates because the basis vectors are fixed. Localization at \(\sigma_v\mathfrak p\) kills the other selected families by disjointness of the translated finite occurrence sets. For compactness on \(r\) independent exponent coordinates modulo \(L_\Gamma\), KP2 gives \(m\ge r+1\) and the resulting \(d+2r+1\) specializes to the KF exponent when \(r=d\). I did not independently audit the optional quantitative density assertion KM3 beyond its basic compatibility with this rank argument.

In KF10 the bound on the dimension over the fraction ring uses finitely many independent rows at a time. Any finite set has a common distance bound on one large set of indices. Distinct monomials applied to these rows are independent over the scalar ultrapower field, by grouping coefficients in the division ring and using the formal monomial basis. This transfers back to actual sites for each fixed finite list. Taking the leading coefficient of KF2 gives the factor \(C(2d+6)^{3d+1}d!/4^d\) stated there.

## 6. Verification boundary

I reran the author's finite diagnostics. They reproduced the 532, 3159 and 1458 word counts, 6160 degree identities and the stated Vandermonde and Rolle checks. Independently I tested the exact scalar and exponent multiplication law in dimension four on \(D(v,w)=v\cdot w+(\sum v_i)(\sum w_i)\). Rational arithmetic on 4,700 signed monomial cases verified the crossed automorphism identity, \(d_X\) preservation under \(\tau\), the \(jr\) shift and KF9 with arbitrary lower contributions on the rational progression. A second check produced 1,880 bilateral transitions of \(\Sigma^m Y=U^pY\), over 47 signed reduced fractions \(p/m\) including zero. The computed normalized top degree agreed with \(W(n)=W(0)-pn/2\) on the progression \(m\mathbb Z\). These finite examples do not prove Ore localization, the ultrapower argument or recurrence solvability for arbitrary division-ring coefficients. Those were reviewed algebraically above. This is an independent internal audit, not a formal proof-assistant verification or a literature priority determination.
