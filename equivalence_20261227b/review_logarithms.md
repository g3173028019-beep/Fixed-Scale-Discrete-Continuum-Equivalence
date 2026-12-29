# Independent audit of the odd-power extension and logarithmic quadratic bound

28 December 2026. I checked Proposition DR and Lemma LQ in [the sparse-time review, Sections 2 and 6](review_sparse_times.md) against the underlying interpolation, one-step and support-dimension arguments.

**Verdict.** Both proofs pass. DR preserves the existing sites, masses, labels and reached isometry under a uniform two-step return floor. It allows the hidden negative spectrum of a reversible step. LQ gives a uniform bound on the number of distinct positive tuples for definite quadratic log graphs with a bounded-degree relation on each pair of coordinates. This suffices for the last sparsity implication in [CTF](compact_time_flat.md) and the rank argument of [CTJ](compact_time_jacobi.md). The latter gives the conclusion of [CTS](compact_time_shells.md) on its original geometric class by a different set of tests. I found no necessary repair.

## 1. DR and the measured action

In condition 2 of [DH](analytic_holding.md), pass to counting coordinates, write \(Ue=\alpha\) with \(\alpha_x=\sqrt{\pi_x}\), and take \(T=K_s\) on the reached space. All its eigenvalues \(r\) are positive. The map \(r\mapsto r^2\) is injective there, so passing to \(P^2,T^2\) leaves the row support bound on distinct reached energies unchanged. Multiplicities need no common bound. The closed neighborhood of the squared step is finite with a common bound, even when that step has more than one connected component. [DI1](degree_times_interval.md) uses only the reached intertwining, the symmetric nonnegative matrix and the uniform local node count. It does not require cutoff completeness or a simple constant eigenvalue for the squared step. In particular the possible merging of the hidden eigenvalue \(-1\) with \(1\) is harmless here.

The leading exponent \((N-3)/2\ge 3M+3\) leaves a positive margin above \(2M+2\). Thus as \(t\to N\), differentiation of \(z^{(t-3)/2}\) through order \(2M+2\) on \([0,1]\) gives convergence to the corresponding derivatives at \(N\) uniformly, including at zero. For example use the mean-value theorem in the exponent with \(\sup_{0<z\le1}z^\delta|\log z|<\infty\) for fixed \(\delta>0\). Taylor's integral formula at \(\beta^2\) then gives
\[
         |a_t|+|b_t|+\|g_t\|_{C^{2M}}\longrightarrow0 .
\]
The interpolation norm bound is independent of all reached spectral spacings. In particular \(Z_tU=Uf_t(T^2)\) even in degenerate eigenspaces. By the two identities of (DH1), the correction on either \(U\) or \(M_{g_i}U\) is respectively
\[
             U T^3 f_t(T^2),\qquad U T^3 f_t(T^2)A_i .
\]
The rightmost \(P\) acts before \(Z_t\) on the multiplied columns. Both products \(P^2 Z_t P\) and \(P Z_t P^2\) give the same displayed expressions there. This argument does not commute the two operators on hidden inputs. Since \(r^3 f_t(r^2)=r^t-r^N\) for \(r>0\), the resulting motion fixes \(\alpha\) and has the precise two propagated identities at time \(st\). Self-adjointness follows from the symmetrized correction. The common \(U\) allows arbitrary mixed positive-gap compositions.

## 2. Entrywise estimates and the closed cutoff

The interpolation part of (DR2) has powers of \(P^2\) through \(3M\). The two occurrences of \(L=P^2-\beta^2 I\) add at most two such powers, and the outside multipliers add three powers of \(P\). Taking entrywise absolute values is valid because \(P\) is entrywise nonnegative. Every resulting power is odd and at most \(6M+7\le N\). For \(j\) in that range the bound
\[
                 (P^N)_{xy}\ \ge\
         (P^j)_{xy}\,h_2^{(N-j)/2}
\]
holds by inserting returns at the destination. The diagonal of the square is unchanged by the counting-coordinate transformation. Thus on a single interval about \(N\) every positive old \(P^N\) entry stays at least half itself, and every zero stays zero. Transforming back gives stochasticity and detailed balance on precisely that support. If all positive moving probabilities have a common lower bound \(h\), every nonisolated vertex has a return of probability at least \(h^2\) by reversing one such edge. An isolated stochastic vertex holds with probability one. This verifies the stated sufficient condition for DR1 without a loop assumption.

On \(\mathcal V^\perp=(UV)^\perp\) the old spectrum is in \([-1,\beta]\) with zero projection at \(\beta\). For odd \(N\) the quotient
\[
       \frac{\beta^N-r^N}{\beta-r}
\]
extends to a strictly positive continuous function there, including \(r=\beta>0\). The scalar difference in DR vanishes at \(r=\beta\) because \(\beta^3 a_t=\beta^t-\beta^N\). Its derivative in \(r\) differs uniformly by \(o(1)\) from the derivative at \(t=N\), proving the claimed lower bound proportional to \(\beta-r\). The remaining symmetrized quadratic form on \(v\) equals the real part of
\[
              \langle LP^2v,Z_{g_t}^{(2)}LPv\rangle .
\]
For \(i=1,2\) the spectral theorem bounds \(\|LP^iv\|^2\) by \(4(1+\beta)\langle v,(\beta I-P)v\rangle\). This is exactly the scalar inequality \(|r|^{2i}(r^2-\beta^2)^2\le4(1+\beta)(\beta-r)\). The noncommuting correction is consequently \(o(1)\) relative to the old defect. The new positive defect has zero kernel, which excludes a new cutoff eigenvector and spectrum above the endpoint, allowing accumulation from below. A periodic mode at \(-1\) can persist. DR gives no general positive-semidefinite conclusion for that frame. Odd integer powers preserve the upper cutoff and the propagated identities in the further ray extension.

## 3. Elimination on the positive real line in LQ

It suffices to bound each projection \(z_i=t\). This point matters at a singular fiber, where arbitrarily many other coordinates could share one exceptional \(t\). Repeating the projection bound for all \(i\) bounds the product of the finite lists. The positive \(u\) is then determined uniquely. This also works for \(m=1\) when the only other coordinate is \(u\).

For each relation \(P_y(t,y)\) one may use a nonzero real or imaginary part on real points. Factoring off all \(t\)-only factors discards at most \(K\) distinct positive \(t\)'s for that relation. Pure powers of \(y\) do not vanish on the domain. If no nonconstant factor remains there are no more solutions outside the exceptional list. Passing to a square-free part cannot raise total degree. With the \(t\)-content removed, the primitive square-free polynomial is separable over \(\mathbb C(t)\) by characteristic zero and Gauss's lemma. For real coefficients conjugate factors can be retained together. Its leading coefficient, constant coefficient and discriminant are nonzero polynomials with degrees bounded in terms of \(K\), for example by the determinant formula for the resultant. A nonzero constant leading or trailing coefficient creates no exceptional values. Degree one in \(y\) entails no collision constraint beyond these coefficients.

On each remaining interval the number of positive roots is constant. At any point simple roots continue locally, they cannot pass through zero, escape to infinity at an interior point, or exchange order without collision. Listing them in increasing order gives global real analytic branches there. The number of excluded \(t\)'s, the number of intervals and the bound \(K^m\) on the number of branch tuples are uniform over all coefficient choices. Neither the physical sizes of the intervals nor distances between roots enter the counting argument.

## 4. Algebraic coefficient zeros and the Rolle induction

For chosen branches the finite tensor algebra in LQ has dimension \(D\le K^m\) over \(\mathbb C(t)\). It may have zero divisors because distinct choices of branches can be algebraically related. Independent monic division nevertheless gives a basis by the separate degree ranges, or equivalently by successive free extensions by one monic polynomial at a time. For a polynomial of fixed degree in \(t\) and the branch variables, multiplication in this basis has rational-function entries of bounded degree. The number of reductions and denominator factors is bounded in terms of that degree, \(m,K\). Taking a determinant of size \(D\) preserves the existence of such a bound.

Let the characteristic polynomial of this multiplication be \(X^h C(X)\) over \(\mathbb C(t)\) with \(C(0)\ne0\). Substitution into the field of meromorphic germs along the selected tuple is a homomorphism. If the evaluated polynomial \(F\) is a nonzero germ, Cayley–Hamilton gives \(F^h C(F)=0\) and hence \(C(F)=0\) in that field. In particular the case \(C=1\) cannot occur for this germ. After clearing denominators this equality holds on the whole connected analytic interval. Its constant coefficient is a **nonzero polynomial** in \(t\), so each zero of \(F\) belongs to its root set. This excludes a potential spurious determinant vanishing from unrelated tuples. It bounds distinct zeros even at roots of cleared denominators. Rational expressions follow by applying this argument separately to nonidentically zero numerator and denominator. Removable singularities present no additional difficulty, since one can include all denominator zeros in the exceptional list. The formula for implicit derivatives uses only the nonzero simple-root denominator \(\partial_yP_y\). Each fixed number of derivatives therefore has a controlled degree bound.

The derivative of \(\log u+Q(\log z)\) is
\[
     u'/u+\sum_i (\partial_i Q)(\log z)\,z_i'/z_i ,
\]
so there are at most \(m\) logarithmic terms with real rational branch coefficients of bounded degree. In (LQ2) an identically zero logarithmic coefficient is omitted. Otherwise removing the finitely many zeros of a selected coefficient permits division by it and differentiation. The selected logarithm contributes only an algebraic term and all other coefficients still have controlled degree. Any newly introduced denominator zeros can be cut out and counted separately as above. If the normalized derivative is identically zero on a piece, the quotient is a constant. A zero constant would make the original analytic function identically zero on the entire interval, excluded at this induction step. Otherwise apply the bound for one fewer logarithm and Rolle's theorem to any finite list of zeros in the piece. This also prevents an infinite sequence accumulating at an open endpoint. Summing over the bounded number of pieces and cut points keeps the estimate uniform. Distinct zeros are sufficient throughout. The proof claims no estimate on algebraic multiplicities.

## 5. Why a constant analytic branch cannot occur

At a real base point in an admissible interval the positive roots and their real logarithms have holomorphic germs. A constant identity on a real interval would therefore be an identity of those germs. Delete \(0\) and all complex zeros of the selected coefficient and discriminant polynomials. Along any compact path in this punctured domain the algebraic roots are simple, finite and nonzero. They can be continued through the whole path and are permuted by a based loop. A loop of winding number one around zero exists by joining the base point to a sufficiently small circle avoiding the other punctures and returning along the same connecting path.

After a common positive number of turns all roots have returned to their original germs. The continued logarithms then differ from the originals by constants \(2\pi\mathrm i N_i\), with integers \(N_i\), and similarly for \(\log u\). The entry corresponding to \(z_1=t\) has nonzero winding, regardless of the other entries. Repeating the closed circuit adds the same increments each time because the underlying root germs return. If the original expression were constant, analytic continuation around \(j\) circuits would preserve that constant. Its value at the base point would be a polynomial in \(j\) with quadratic coefficient
\[
                       -4\pi^2 Q_2(N).
\]
This is nonzero for either sign of definite quadratic part. The contribution from \(\log u\) is at most linear in \(j\), and arbitrary linear and constant terms of \(Q\) cannot change the quadratic coefficient. This contradiction excludes a constant expression, including an identically zero one, on every chosen branch. Hence the derivative used in Section 4 is nonidentically zero. A final application of Rolle proves the required branch bound.

No quantitative lower bound on the eigenvalues of \(Q_2\) occurs in this argument. Definiteness is used only to exclude the identity. For example, the indefinite form \(x_1^2-x_2^2\) would permit the entire family \(z_1=z_2>0,\ u=1\) with degree-one pair relations. This illustrates why one cannot simply omit the hypothesis.

## 6. Specializations and their scope

**Flat quotient support.** If the parameter \(m\) in CTF is at most one, each pair of its basic Laurent variables fails independence through some finite degree on every row. Negating the definition places the degree bound **before** the row quantifier. There are finitely many pairs, so their maximum works simultaneously. For exponent absolute values at most \(R\), multiplying each pair relation by the product of the two variables to power \(R\) gives an ordinary nonzero polynomial of total degree at most \(4R\), and the positive coordinate domain preserves its zeros. With \(z_i=X_i(p)\) and \(u=U(p)\), write \(D(p,q)=p^\top A q\). Then
\[
                  \log z=2Ap,\qquad
                  -\log u=\tfrac14(\log z)^\top A^{-1}(\log z).
\]
LQ gives a uniform bound on the row support since the map from \(p\) is injective. Thus unbounded support forces the CTF parameter to be at least two, and (CTF2) yields growth at least order \(k^{r+3}\). This replaces the arithmetic input in that implication only. It gives no general higher-dimensional plane classification.

**Jacobi and curved shells.** In CTJ the active labels have basic coordinates \(z_i=\exp(2A_i m_i+B_i)\) and the active torus variables \(X'_j\). Set \(u=U\) for the total heat multiplier. The negative logarithm of \(u\) is the sum of the positive quadratic terms \((\log z_i)^2/(4A_i)\) and the positive torus form just computed, with a constant from \(-B_i^2/(4A_i)\) and the fixed complementary labels. The full log-coordinate map is injective on the active tuple. The linear terms \(B_i\) can have either sign. No gap or arithmetic restriction on scales is needed.

Failure of the specified evaluation-rank bound gives one nonzero relation for every pair, since each associated monomial rectangle has at least \((k^2+1)(k+1)\) entries. Substituting \(Z_i=z_i+z_i^{-1}\) is injective on the formal polynomial ring, as seen from the highest powers of the separate variables. Clearing the Laurent powers gives ordinary bivariate polynomials with total degrees at most \(4k^2\) for \(k\ge1\). The common filter is nonzero on the retained tuples, so it can be removed in this evaluation-rank test. LQ bounds the number of such tuples solely in terms of the fixed \(k\) and the number of active coordinates. This is enough because the slice sizes are unbounded at each fixed \(k\), and the prior deletion of low active labels costs only boundedly many tuples there. Angular eigenvalue multiplicities do not count as additional tuples. The purely toric slice argument of CTS Section 5 is unaffected.

The new elementary route to the **conclusion** of CTS goes through the quadratic-range CTJ filters. Applying LQ to the linear-range variables of CTS alone would give only a pair of independent variables, without by itself yielding its three powers of rank. This distinction preserves the degree budget in the one-time theorem.

This was a logical review of the arguments and their dependencies. I did not infer uniformity, completeness or zero-count results from numerical examples.
