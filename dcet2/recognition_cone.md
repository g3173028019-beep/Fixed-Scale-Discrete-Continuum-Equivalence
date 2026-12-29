# When the visible spectrum controls the whole step

Let \(P\) be a reversible stochastic step on countable positive atoms, expressed in counting coordinates. Thus its matrix is symmetric, entrywise nonnegative and contractive. Let \(\mathcal H\) be any closed reducing subspace containing the stationary vector, let \(\Pi\) be its orthogonal projection, and write \(K=P|_{\mathcal H}\). The reached space of an all-order record is the intended case. For a finite protocol the same statements apply to any known reducing subspace. Write \(s(A)=\sup\sigma_{\mathrm{ess}}(A)\) for the upper essential spectral edge on an infinite-dimensional Hilbert space.

**Theorem C2.** Suppose
\[
      \eta=\inf_{\substack{u\ge0\\\|u\|=1}}\|\Pi u\|^2>0 .
                                                               \tag{C2.1}
\]
Then on infinitely many atoms,
\[
            \|P\|_{\mathrm{ess}}=s(P)=s(K)=\|K\|_{\mathrm{ess}} .
                                                               \tag{C2.2}
\]
In particular a compact reached step forces a compact full step. More generally, if \(s(K)<\beta\) then a realization having exactly the finite observed projection on \([\beta,1]\) necessarily has a **uniform** complementary upper margin below \(\beta\). All quantities concern one fixed model. No uniformity across different models is assumed.

Conversely, if a full realization with \(s(K)<\beta\) has no uniform margin, there are nonnegative unit vectors supported arbitrarily far outside any fixed finite set with
\[
           \|(P-\beta)u_j\|\longrightarrow0,\qquad
                        \|\Pi u_j\|\longrightarrow0 .
                                                               \tag{C2.3}
\]
For the heat step on a closed manifold the reached step is compact. Therefore endpoint accumulation in an atomic comparison requires these almost unobserved nonnegative vectors or, equivalently in this setting, arbitrarily remote nonnegative approximate eigenvectors at that endpoint.

**Proof.** For any bounded self-adjoint operator \(A\) on a separable Hilbert space, \(s(A)\) is the supremum of the limiting upper Rayleigh quotients on weakly null unit sequences. For the upper bound, discard the finite-dimensional spectral projection above \(s(A)+\epsilon\). For the reverse choose an orthonormal sequence in spectral windows narrowing to that edge. This also gives the analogous essential norm formula by taking absolute values of the quotients on a sequence approaching one of the extreme essential points.

On countably many atoms, passage to entrywise absolute value preserves weak convergence to zero for bounded sequences. The assertion follows by testing finite-support vectors and using uniform boundedness. Since
\[
                      |\langle x,Px\rangle|\le\langle |x|,P|x|\rangle ,
\]
we have \(\|P\|_{\rm ess}=s(P)\). Let \(u_j\) be the absolute values of a weakly null unit sequence attaining this edge. These are weakly null nonnegative approximate eigenvectors at \(s(P)\). Indeed, for each \(\epsilon>0\) their spectral mass above \(s(P)+\epsilon\) tends to zero by finite rank. The Rayleigh quotient tending to \(s(P)\) then forces the mass below \(s(P)-\delta\) to tend to zero for every \(\delta>0\), by first taking the upper limit and then \(\epsilon\downarrow0\). Boundedness of \(P\) gives the norm convergence.

Under (C2.1), \(\mathcal H\) is infinite-dimensional, since otherwise the projections of the coordinate vectors tend to zero. The normalized \(\Pi u_j\) are weakly null approximate eigenvectors of \(K\) at the same point by reduction. Thus \(s(K)\ge s(P)\). Both the essential norm and the upper essential edge on a reducing subspace are bounded by their full-space counterparts, proving (C2.2).

If a finite band is complete but there is no upper complementary margin, the upper edge off the band is \(\beta\) without an eigenvalue there. This implies \(s(P)=\beta\), by spectral projections in arbitrarily narrow left neighborhoods. The above argument constructs nonnegative approximate eigenvectors. If \(s(K)<\beta\), their projections to \(\mathcal H\) converge to zero in norm, since a subsequence bounded away from zero would force \(s(K)\ge\beta\). Truncating each vector away from a growing finite set and renormalizing changes its norm by arbitrarily little by weak convergence. This gives (C2.3) and proves the margin assertion. Finite models have a uniform margin automatically. \(\square\)

**A concrete sufficient condition.** Suppose the reached subspace contains every indicator of a countable partition of the atoms, and every atom has conditional mass at least \(\eta_0>0\) within its piece. Then (C2.1) holds with \(\eta\ge\eta_0\). In counting coordinates project onto the normalized square-root mass vector on each piece. For \(u\ge0\) all cross terms of the squared inner product are nonnegative, and the diagonal terms sum to at least \(\eta_0\|u\|^2\). The condition is more general than actual identification of all individual atoms. In [I2](recognition_invisible.md), the source reached space contains singletons off \(H\) and level indicators inside \(H\), so this argument gives \(\eta\ge1/8\) there. Its visible essential edge equals the cutoff, as required for the counterexample.

## A quantitative count for bounded degree

**Theorem C3.** Assume (C2.1) and at most \(D<\infty\) nonzero entries per row, counting any holding probability. For \(t>0\) write \(N_A(t)\) for the dimension of the spectral projection of \(|A|\) on \([t,\infty)\). Define \(r_i=\|P e_i\|\) for the coordinate unit vectors. Then
\[
  \boxed{\quad
       N_P(\sqrt D\,t)
       \le \#\{i:r_i\ge t\}
       \le \frac{2D}{\eta}\,N_K\!\left(t\sqrt{\eta/2}\right) .
       \quad}                                                   \tag{C2.4}
\]
Moreover, without any degree bound, for each integer \(m\ge1\)
\[
                 \|P^m\|_{\mathrm{HS}}^2
                   \le\eta^{-1}\|K^m\|_{\mathrm{HS}}^2 .         \tag{C2.5}
\]
The reverse inequalities \(N_K(t)\le N_P(t)\) and \(\|K^m\|_{\rm HS}\le\|P^m\|_{\rm HS}\) always hold. At bounded degree the full step belongs to a given Schatten class of any positive order exactly when the reached step does.

**Proof.** For \(r_i\ge t\), put \(v_i=P e_i/r_i\). These unit vectors are nonnegative, so \(\|\Pi v_i\|\ge\sqrt\eta\). The component of \(\Pi v_i=K\Pi e_i/r_i\) on the spectral subspace of \(|K|\) below \(t\sqrt{\eta/2}\) has squared norm at most \(\eta/2\). Thus each \(v_i\) projects to squared norm at least \(\eta/2\) in the spectral window counted on the right of (C2.4). On the other hand, for any vector \(z\)
\[
  \sum_{r_i\ge t}|\langle z,v_i\rangle|^2
           \le\sum_{r_i\ge t}\sum_{j:P_{ji}\ne0}|z_j|^2\le D\|z\|^2 .
\]
Apply this bound to an orthonormal basis of that window. For the first inequality in (C2.4), on inputs supported where \(r_i<t\) the row Cauchy–Schwarz bound gives
\[
           \|Px\|^2\le D\sum_i r_i^2 |x_i|^2 < D t^2\|x\|^2
\]
for every nonzero such \(x\). The spectral subspace at or above \(\sqrt D\,t\) cannot have a nonzero vector there. For (C2.5), sum \(\eta\|P^m e_i\|^2\le\|\Pi P^m e_i\|^2=\|K^m\Pi e_i\|^2\) over all \(i\). Integration of the counting inequalities with weight \(p t^{p-1}\) proves the assertion for every Schatten exponent \(p>0\). \(\square\)

## Consequences at a heat step

Suppose \(N_K(t)\le C(1+\log(1/t))^{d/2}\) for \(0<t<1\), as for any reached restriction of a fixed heat step with the usual \(d\)-dimensional Weyl upper bound. Under the hypotheses of C3 the decreasing rearrangement of the column norms obeys
\[
                      r_j^\downarrow\le C' \exp(-c j^{2/d}).
                                                               \tag{C2.6}
\]
If the same counting estimate holds from below for \(K\), then the microscopic **full spectral counting exponent** equals \(d/2\). The geometric placement dimension is not determined by this exponent alone.

For an infinite connected model let \(\pi\) denote its stationary masses. There is a nonempty finite set \(F\) such that
\[
       \pi_x\le C'' \exp\!\left(-c'\operatorname{dist}(x,F)^{1+2/d}\right)
                   \qquad\text{at every vertex }x .              \tag{C2.7}
\]
Here distance counts support edges. In particular at \(d=4\) the exponent is \(3/2\). To prove this, choose \(F\) containing a maximal-mass vertex and all \(i\) with \(\sqrt D\,r_i\ge1/2\). This is finite by (C2.6). Writing \(u_x=\sqrt{\pi_x}\), stationarity and Cauchy–Schwarz give
\[
                u_x\le\sqrt D\,r_x\max_{y:P_{xy}>0}u_y .
\]
Outside \(F\), choose a maximizing neighbor. The amplitudes at least double until \(F\) is reached, which must happen after finitely many distinct vertices. For a path of length \(m\), the resulting product of the \(m\) factors is bounded above by \(\prod_{j=1}^m\sqrt D\,r_j^\downarrow\). Use (C2.6) and \(\sum_{j\le m}j^{2/d}\ge c_d m^{1+2/d}\), absorbing the linear term in the exponent into the constants. Since \(m\ge\operatorname{dist}(x,F)\), this proves (C2.7).

In particular an infinite model with a fixed positive lower bound on every nonzero transition, or a uniform positive holding probability, cannot satisfy (C2.1) when the reached heat is compact. Under either assumption the diagonal or a neighboring symmetric counting entry stays bounded away from zero in every column. These models can still realize the prescribed words. The consequence concerns their necessary loss of positive-vector norm under projection onto the reached space.

## Sharpness without a degree bound

**Theorem C4.** The exponent two in the unrestricted Hilbert–Schmidt transfer is sharp. There is a countably atomic stochastic model with all entries strictly positive, injective positive semidefinite compact step \(P\), one nonconstant observed eigenfunction and the full cutoff, such that (C2.1) holds with \(\eta\ge1/324\). Its reached restriction \(K\) is in every Schatten class of positive order, while \(P\) belongs to none of order below two. Thus the degree hypothesis in C3 cannot simply be dropped for such conclusions.

**Step 1.** Work first in counting coordinates on one root and finite blocks indexed by \(j\ge1\). Give the root mass \(3/4\), block \(j\) mass \(m_j=2^{-j-2}\), uniformly distributed on the signs \(\{-1,1\}^{q_j}\) with \(q_j=2^{j^2+1}\). Write \(N_j=2^{q_j}\), let \(\Omega\) denote the positive square-root probability vector, and let \(D_j\) be the span of the quadratic characters \(x_a x_b\), \(a<b\), on this block, zero elsewhere. Its orthogonal projection is
\[
       E_j(x,y)=\frac{(x\cdot y)^2-q_j}{2N_j}
                         \ge -\frac{q_j}{2N_j}.
\]
Put \(\mathcal D=\bigoplus_j D_j,\ \mathcal H_0=\mathcal D^\perp\). The root vector and \(\Omega\) belong to \(\mathcal H_0\).

Each nonzero vector in a \(D_j\) has both its positive and negative parts of norm at least \(1/18\) times its norm. Indeed with uniform probability on a sign cube, any polynomial \(f=\sum_A c_A\prod_{i\in A}x_i\) satisfies
\[
                  \|f\|_4^2\le \sum_A 3^{|A|}c_A^2 .
\]
For induction write \(f=g+x_q h\). Its fourth moment is at most \(\|g\|_4^4+6\|g\|_4^2\|h\|_4^2+\|h\|_4^4\) by averaging the last sign and using Cauchy–Schwarz, so its squared fourth norm is at most \(\|g\|_4^2+3\|h\|_4^2\). This proves the inequality. For a homogeneous quadratic, Hölder gives \(\|f\|_1\ge\|f\|_2^3/\|f\|_4^2\ge\|f\|_2/9\), and each sign part has half the first norm because the mean is zero. Passing to counting coordinates does not change the norm ratios. The same conclusion holds on the orthogonal sum since the blocks are disjoint. For any nonnegative unit vector, its absolute inner product with a unit vector of \(\mathcal D\) is at most \(\sqrt{1-1/324}\), by the bound on both sign parts. This proves (C2.1) for the projection on \(\mathcal H_0\).

**Step 2.** Choose an orthonormal basis \(v_n\) of \(\mathcal H_0\ominus\mathbb R\Omega\) such that each vector has a nonzero root entry and finite \(C_n=\sup_i |v_n(i)|/\Omega_i\). Here is a construction. Take \(w_1\) to be the normalized projection of the root vector orthogonal to \(\Omega\). For \(w_2,w_3,\ldots\) take a basis of its remaining complement inside this subspace, formed of finite-support vectors. These exist since the latter space consists of tail vectors orthogonal to the block quadratic spaces and to the tail of \(\Omega\). Truncate to finitely many whole blocks and correct the residual inner product by a constant on the first block, which tends to zero in norm as the truncation grows. Gram–Schmidt on a countable dense set gives the required basis. Starting with \(a_1=w_1\), set
\[
         v_n=(a_n+w_{n+1})/\sqrt2,\qquad
         a_{n+1}=(a_n-w_{n+1})/\sqrt2 .
\]
Every \(v_n\) has the two desired properties. The successive orthogonal transformations give orthonormality, and the coefficient of each fixed \(w_i\) on the residual \(a_n\) tends to zero, proving completeness.

Choose strictly decreasing positive \(\lambda_n\le 2^{-n-4}/(1+C_n^2)\). Define
\[
 K_0=\Omega\Omega^T+\sum_{n\ge1}\lambda_n v_n v_n^T,\qquad
 P_0=K_0+\sum_{j\ge1}\frac{m_j}{q_j} E_j .
\]
The entries of \(K_0\) are at least \((3/4)\Omega_i\Omega_l\) by the chosen coefficient bounds. The only negative contribution allowed by the last sum at any pair of slots is at worst \(-\Omega_i\Omega_l/2\), by the explicit formula for \(E_j\). Thus \(P_0\) is strictly positive entrywise, fixes \(\Omega\), and is an injective positive semidefinite contraction. It is compact since all listed eigenvalues except the stationary one decrease to zero with finite multiplicities. The conjugation by \(\Omega\) gives the stochastic step. On \(\mathcal H_0\) it lies in all positive-order Schatten classes. On \(\mathcal D\), for every \(0<p<2\), the Schatten sum diverges because
\[
      \sum_j \frac{q_j(q_j-1)}{2}\left(\frac{m_j}{q_j}\right)^p
                              =\infty .
\]

**Step 3.** Split the root into two equal signs as in [Theorem J](recognition.md), with antisymmetric multiplier \(1/2\). The root holding probability before splitting is at least \((3/4)^2>1/2\), so every resulting entry is strictly positive. Use the normalized sign function \(f\) there as the sole nonconstant probe, with cutoff \(1/4\). All other nonconstant eigenvalues are below the cutoff by construction. The full model is still injective and positive semidefinite.

The reached space is the lift of \(\mathcal H_0\) together with the sign line. Indeed the sign is reached and \(P f^2\) supplies the step applied to a nonzero multiple of the root vector. The root vector itself is in the reached space, since that space reduces the step and the latter is injective. Its cyclic span under \(P_0\) contains \(\Omega\) and all \(v_n\) by their nonzero root entries and distinct eigenvalues on \(\mathcal H_0\). For this assertion spectral projections may be taken on the reducing subspace \(\mathcal H_0\). Conversely every \(D_j\) is orthogonal to the unit and reducing for both the step and observed multiplication, which vanishes on its support. The positive-vector bound from Step 1 is unchanged because the discarded subspace is unchanged on the other blocks. This proves C4. \(\square\)
