# Five observations below the time rank force a density bound and a geometric symmetry

## 1. Statement

Let \(Y\) be a closed connected smooth Riemannian manifold with probability volume, nonnegative Laplacian \(L\), and complete finite band \(V\) through energy \(\Lambda\) containing nonconstants. Use a real orthonormal eigenbasis \(1,f_1,\ldots,f_m\) for \(V\), with \(F=(f_1,\ldots,f_m)\). Let
\[
 \mathcal P=\bigoplus_\lambda
      \operatorname{span}\{\Pi_\lambda(uv):u,v\in V\},
 \qquad P=\Pi_{\mathcal P}.
\]
Here \(\Pi_\lambda\) projects to the full energy eigenspace. For \(0<a<b\) write
\[
  E=\mathbf1_{[aR,bR]}(L),\quad N=\operatorname{rank}E,\quad
  P_E=PE,\quad \rho_R=\operatorname{rank}(P_E)/N .
\]
All counts include multiplicity. In dimension \(d\) the denominator grows as a positive constant times \(R^{d/2}\). Pair-product Gram matrices determine the numerator intrinsically from four observations. The full denominator refers to the specified smooth source.

Use the common mixed positive-gap protocol of [FM](../equivalence_20261227b/five_mixed_lower.md). The steps are reversible, the band identification is unital and isometric onto the entire prescribed cutoffs, and observed representatives are bounded. The sites have positive masses, fixed positive separation and bounded jumps in \(n\) Euclidean coordinates. Assume the finite list of positive times has rational rank \(r>n\). The same conclusions apply to infinitely many distinct times with a uniform jump bound.

**Theorem D1.** Suppose the unit-speed geodesic flow \(G^t\) is weakly mixing for normalized Liouville measure on \(S^*Y\). If there is a comparison through five observations, then
\[
                     \limsup_{R\to\infty}\rho_R\le\tfrac12.       \tag{D1}
\]
More precisely, for every subsequential limit \(\rho\) and every nonzero real function
\[
       h(\xi)=\sum_{j=1}^k c_j f_{p_j}(\pi G^{t_j}\xi)
                       \quad (t_j\in\mathbb R)
\]
one has
\[
          \rho\max h\le(1-\rho)(-\min h).                       \tag{D2}
\]
Here \(\pi:S^*Y\to Y\) is the base projection. The same bound for \(-h\) also holds. In particular, if these ratios \(\max h/(-\min h)\) are unbounded, the active pair count is \(o(R^{d/2})\) on every fixed-ratio shell. The auxiliary geodesic times add no observation times.

If \(\rho_R\to 1/2\) along any subsequence and \(F\) is a smooth embedding, there is a **free isometric involution** \(\sigma:Y\to Y\) with
\[
                            F\circ\sigma=-F .                    \tag{D3}
\]
In particular, when \(F\) embeds and this involution does not exist, every fixed-ratio shell has limsup strictly below \(1/2\) under the comparison hypothesis.

**Exact consequence at half density.** Suppose the embedding and mixing hypotheses hold and \(1/2\) is a subsequential limit on some fixed-ratio shell. For a fixed finite list and \(1\le n<r\), a comparison through five exists if and only if (D3) holds and
\[
   w_j^*\le C e^{-c j^{1/n}},\qquad
   w_\lambda^2=\sum_{p,q=1}^m\|\Pi_\lambda(f_p f_q)\|^2,         \tag{D4}
\]
where \(w_j^*\) are the nonincreasing positive weights over distinct energies, padded by zeros. The same equivalence holds for a prescribed nontrivial compact interval of positive times at any finite \(n\). The upper comparison has common commuting positive semidefinite steps on the whole lattice at any prescribed spacing.

There is no simplicity, cyclicity or bound on the full Laplace multiplicities in the theorem. The proof uses the spectral spread argument of [RBO §5](../equivalence_20261227b/end_rank_blocks.md) with the true pair space and its orthogonal complement. The complement controls both the constant \(1/2\) and the equality case.

## 2. Each site sees boundedly many energies

The positive-gap Gram argument in [FM §2](../equivalence_20261227b/five_mixed_lower.md), applied to every pair of band letters, gives a common isometry \(U:\mathcal P\to\ell^2(X)\) in counting coordinates. With \(g_p\) the atomic label, \(\widehat P_t\) the symmetric counting matrix of a listed step and \(K_t=e^{-tL}\), one has
\[
     \widehat P_t U=UK_t,\qquad
     U^*M_{g_p}U=P M_{f_p}|_{\mathcal P}.                        \tag{D5}
\]
The latter identity only compresses multiplication. Indeed the two propagated pairs across the middle letter are dense in the pair space by positive-power polynomial approximation off multiplier zero. No equality of norms of their products is assumed.

Let \(u_x=U^*e_x\) for a site coordinate \(e_x\). A degree-\(k\) monomial in \(r\) independent listed heat operators takes \(u_x\) into the span of the rows of the radius-\(k\) support ball at \(x\). Uniform Euclidean packing bounds the dimension by \(C(1+k)^n\) at **every** \(x\). Choose a single integer \(k\) with \(\binom{k+r}r>C(1+k)^n\). The monomials through degree \(k\) give that many distinct times, including zero. At distinct energies the corresponding exponential matrices have maximal rank. A nonzero linear combination of \(j\) distinct exponentials has at most \(j-1\) real zeros, by factoring out one exponential and applying Rolle's theorem inductively. Consequently each \(u_x\) has components at at most \(K=C(1+k)^n\) distinct energies. For infinitely many times use arbitrarily many distinct single-step times and the uniform one-step packing bound.

At a fixed energy the dimension of the pair space is at most \(q=\dim\operatorname{Sym}^2 V\). Fix any energy-adapted orthonormal basis of \(\mathcal P\). Every row of \(U\) has at most \(Kq\) nonzero entries in that basis. The entrywise absolute matrix \(|U|\) defines a bounded operator of norm at most \(\sqrt{Kq}\), since rowwise Cauchy–Schwarz costs \(Kq\) and each column has squared norm one. Thus each measured multiplier in (D5) has a bounded entrywise absolute matrix dominated by
\[
                       \|g_p\|_\infty |U|^* |U|.                 \tag{D6}
\]
In particular the entrywise absolute sum on the active shell is at most \(C'N\). These conclusions use no dynamical assumption on the smooth geodesic flow.

## 3. Suppression of the active-to-active block

Choose a complete orthonormal Laplace eigenbasis adapted to \(\mathcal P\) and its orthogonal complement. Put \(W(t)=e^{-it\sqrt L}\), \(f=f_p\) and \(F_f(t)=W(-t)M_f W(t)\). In this section \(\mu\) denotes normalized Liouville measure. The standard inputs, as used in [RBO](../equivalence_20261227b/end_rank_blocks.md), are [fixed-time Egorov](https://sites.math.northwestern.edu/~zelditch/Eigenfunction.pdf#page=194) and [quantum ergodicity](https://sites.math.northwestern.edu/~zelditch/Eigenfunction.pdf#page=198). A finite product of the \(F_f(t)\) is an order-zero operator with principal symbol the corresponding product of \(f\circ\pi\circ G^t\). The mean squared deviation of its eigenbasis diagonal from the Liouville mean of its symbol tends to zero on the shell. This follows from the cumulative version by nonnegativity and Weyl counting. The basis may be chosen inside multiple eigenspaces. All times in these assertions are fixed before the high-energy limit.

For each basis vector \(\phi_i\) of energy \(\lambda_i\), one has
\[
  C_i(t)=\langle\phi_i,F_f(t) M_f\phi_i\rangle
    =\sum_j |\langle\phi_j,f\phi_i\rangle|^2
                  e^{it(\sqrt{\lambda_i}-\sqrt{\lambda_j})}.
\]
Take the average of \(|C_i(t)|^2\) over all \(N\) shell inputs. It tends to \(\left|\int (f\circ\pi\circ G^t)(f\circ\pi)\,d\mu\right|^2\). Integrate with the triangular probability density \((1-|t|/T)_+/T\). Its Fourier transform is nonnegative and equals one at zero, so this integral dominates the shell average of \(\sum_j|\langle\phi_j,f\phi_i\rangle|^4\), also when energies repeat. The integrand is uniformly bounded. First pass to large \(R\) at fixed \(T\), then to large \(T\). Weak mixing and the zero mean of \(f\) give
\[
        N^{-1}\sum_{i\in E}\sum_j |\langle\phi_j,f\phi_i\rangle|^4
                               \longrightarrow0 .                \tag{D7}
\]
For the active-active entries, the sum of absolute values is \(O(N)\) by (D6). Hölder interpolation between this estimate and (D7) gives
\[
          \|P_E M_f P_E\|_{\rm HS}^2=o(N).
\]
This holds unchanged for \(F_f(t)\) because \(P_E\) commutes with \(W(t)\). For every \(h\) of (D2), write \(H\) for the same real linear combination of the operators \(F_f(t)\). We have proved
\[
                  \|P_E H P_E\|_{\rm HS}=o(\sqrt N).            \tag{D8}
\]

## 4. The density inequality

Pass to a sequence with \(\rho_R\to\rho\). For every fixed real polynomial \(b\), quantum ergodicity and Cauchy–Schwarz on an arbitrary subset of the adapted basis give
\[
 \frac{\operatorname{Tr}(E b(H))}{N}\longrightarrow\int b(h)\,d\mu,
 \qquad
 \frac{\operatorname{Tr}(P_E b(H))}{N}\longrightarrow\rho\int b(h)\,d\mu.
                                                                  \tag{D9}
\]
Both also hold for continuous \(b\) on a fixed compact interval containing the operator and symbol ranges by uniform approximation.

In normalized traces one may omit an intervening \(E\) in a product of these fixed operators between shell projections. To check this, for any polynomial \(A\) in \(H\), \([L,A]\) is bounded from \(H^1\) to \(L^2\). This follows for each \(F_f(t)\) by unitary conjugation of the first-order commutator and hence for products. For an eigenfunction in the interior shell \([(a+\varepsilon)R,(b-\varepsilon)R]\), the exterior \(L^2\) norm after \(A\) is \(O_A((\varepsilon\sqrt R)^{-1})\), since \((L-\lambda_i)A\phi_i=[L,A]\phi_i\) and the exterior spectrum has distance at least \(\varepsilon R\) from \(\lambda_i\). On the omitted boundary shells use the operator norm and Weyl counting. Letting \(\varepsilon\) decrease after \(R\) grows yields \(\|(I-E)AE\|_{\rm HS}=o(\sqrt N)\). Uniform approximation extends the conclusion to continuous functions of \(H\). Hilbert–Schmidt Cauchy–Schwarz gives the asserted trace errors.

Set \(D=P_E-\rho E\). For continuous real \(b\) one obtains
\[
\begin{split}
 N^{-1}\operatorname{Tr}(D^2 b(H))&\longrightarrow
             \rho(1-\rho)\int b(h)\,d\mu,\\
 N^{-1}\operatorname{Tr}(D H D b(H))&\longrightarrow
             -\rho^2\int h\, b(h)\,d\mu .                       \tag{D10}
\end{split}
\]
Indeed the term with \(P_E H P_E\) disappears by (D8), the two mixed terms each contribute \(-\rho^2\int h b(h)\), and the full term contributes \(+\rho^2\int h b(h)\).

Take \(b\ge0\) and write \(m_h=\min h,\ M_h=\max h\). The second trace in (D10) lies between \(m_h\) and \(M_h\) times the first, up to \(o(N)\) before normalization. For example the upper error is at most \(\|b(H)\|\operatorname{Tr}(D^2(H-M_h)_+)=o(N)\) by the first line of (D10). The lower estimate uses \((m_h-H)_+\). This argument controls any operator spectrum outside the symbol range. For \(\rho>0\) we conclude
\[
 (1-\rho)m_h\le -\rho h(\xi)\le(1-\rho)M_h
                           \qquad(\xi\in S^*Y),
\]
by choosing nonnegative continuous tests supported near any proposed violating value and using full support of \(\mu\). The assertion is immediate for \(\rho=0\). This proves (D2). As \(h\) is nonzero and centered, applying the two inequalities at its positive maximum and negative minimum gives (D1).

## 5. Equality forces an isometric involution

Suppose \(\rho=1/2\). Then \(D^2=E/4\) exactly. Taking \(b(s)=s^2\) in the first line of (D10) and \(b(s)=s\) in the second gives
\[
 N^{-1}\|D H+H D\|_{\rm HS}^2
     =2N^{-1}\operatorname{Tr}(D^2H^2+D H D H)\longrightarrow0 .
\]
Successive multiplication by the bounded \(H\) gives \(\|DH^j+H^jD\|_{\rm HS}=o(\sqrt N)\) for each odd \(j\). Taking the trace after multiplying by \(D\), and using \(D^2=E/4\), shows \(\int h^j\,d\mu=0\). Each such \(h\) has a bounded, sign-symmetric probability law by polynomial approximation. Considering all real linear combinations proves the simultaneous sign symmetry of the joint law of
\[
            (F(\pi G^{t_1}\xi),\ldots,F(\pi G^{t_k}\xi))
\]
for every finite time tuple. For instance polarize all odd powers and use density of polynomials on a compact box.

The image of each of these maps is its law's support by compactness and full support of Liouville measure. At time zero this gives \(F(Y)=-F(Y)\). As \(F\) embeds, \(\sigma=F^{-1}(-F)\) is a smooth involution. For a unit geodesic \(\gamma\), every finite selection of points on \(\sigma\circ\gamma\) is attained at the same times by some unit geodesic. The corresponding closed sets of initial data have the finite intersection property in \(S^*Y\), hence a single unit geodesic realizes all the times. In particular \(d\sigma\) preserves every unit tangent norm. Polarization proves that \(\sigma\) is an isometry.

Every fixed point lies in \(F^{-1}(0)\), so there is at most one. To exclude one, choose a linear map \(A:\mathbb R^m\to\mathbb R^d\) for which zero is a regular value of \(AF\). At the putative fixed point the derivative is invertible for almost all \(A\) since \(F\) immerses. Off that point variation of \(A\) is onto at every nonzero \(F(y)\), so the incidence manifold and Sard's theorem give the simultaneous regularity. The number of zeros is even, by the mod-two degree of a smooth map from a closed manifold to \(\mathbb R^d\) whose image misses a point. All zeros away from the fixed point occur in pairs by (D3). This rules out the last fixed point.

## 6. The endpoint test at the prescribed times

Necessity of (D4) is [FTS](../equivalence_20261227b/five_mixed_four.md), or follows by truncating the bounded pair products to a ball and using the finite spectral supports in §2. To prove sufficiency assume (D3) and (D4). All centered band letters are odd under the isometry, hence every continuum word with five centered letters is zero. The four-letter construction of FTS on any compact interval of positive times admits the same symmetry. Choose the remaining low eigenfunctions of definite parity and replace each cubature point by its two-point orbit with equally divided mass. Give every low auxiliary variable the parity of its corresponding mode. Leave the common auxiliary sign and the additional high signs unchanged. In (T3) of FTS the observed auxiliary pair variables are even, so the tilt is invariant. Each low label transforms with its eigenfunction's parity, and the stochastic densities are invariant under simultaneous action on the two sites. Consequently every word with five centered atomic letters vanishes as well. A word containing a unit reduces by stationarity or composition to at most four letters. This verifies the full protocol through five, with all cutoffs and the placement properties of FTS.

The sign-symmetry construction by itself needs neither the density nor the mixing hypothesis. Those hypotheses turn the symmetry into a necessary condition at the stated endpoint. No limiting operation on the placement or assignment of continuum points to atomic sites occurs. \(\square\)
