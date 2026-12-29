# CE5. An exact five-observation dimension formula at prescribed finite time lists

## 1. Statement

Retain the pure observation problem of [D3](../dcet2/dimension_regular.md) for arbitrary smooth dimension. The nonconstant observed eigenfunctions are \(f_1,\ldots,f_m\) and the complete cutoff is \(\Lambda\). Write \(\mathcal P\) for the reached pair space, \(H^+\) for its orthogonal complement to the observed band **within** \(\mathcal P\), and \(P_\lambda\) for the projection onto an energy in \(H^+\). Use the intrinsic quantities of D3:
\[
 \begin{split}
 w_\lambda^2&=\sum_{p,i=1}^m\|P_\lambda(f_pf_i)\|^2,\\
 B_{\lambda\mu}^2&=\sum_{p=1}^m\|P_\lambda M_{f_p}P_\mu\|_{\mathrm{HS}}^2,\qquad
 \mathcal D_n(v):\quad
     \#\{i:v_i>e^{-s}\}=O((1+s)^n)\quad(s\ge0).
 \end{split}                                                     \tag{CE5.1}
\]
The list \(w\) has no zero entries, since the energies included here are precisely those reached by some observed pair. The nonnegative scalar matrix \(B\) is symmetric.

**Theorem CE5.** Assume
\[
             B\text{ is bounded on }\ell^2,\qquad
           \mathcal D_n(w),\qquad
           \mathcal D_n((w_\lambda B_{\lambda\mu})_{\lambda,\mu}).
                                                                    \tag{CE5.2}
\]
Assume the finite-list large-mark construction of [CL](cubic_law.md) applies at the half-times of the prescribed finite list. In particular one may use (CL1), the completeness test of [CE](cubic_dual.md), or [CA](audit_cl.md) in the corresponding observed basis.

Then **at this prescribed list**, with no late-time proviso and no rank restriction, the five-observation comparison exists on the full lattice \(a\mathbb Z^n\) for any fixed \(a>0\). It has bounded marks of finite image, strictly positive masses, reversible positive semidefinite transitions with all loops and nearest-neighbor pairs, a positive floor on positive entries, exact spectral cutoffs and a common finite displacement bound.

Under the regularity condition (R5) of D3, for every \(n<r\) this criterion (CE5.2) is also necessary. Thus for prescribed finite lists of rational rank \(r\) admitting the conditional large-mark construction, the minimum truncated at \(r\) is **exactly**
\[
          \min\{r,\inf\{n\ge1:\text{(CE5.2) holds}\}\},
                              \qquad\inf\varnothing=\infty .      \tag{CE5.3}
\]
When \(m=1\) no large-mark qualification is needed. For an infinite square spectrum, the annihilator argument of CE proves the hypothesis at every finite list. For a finite square spectrum the finite positive cubature argument suffices directly and the minimum is one.

The proof below has two changes from D3. Directions of non-observed low energy need only a compression equation at order five, so their couplings to the high space can be placed solely in one private copy of each high eigenspace. The number of such copies placed together need not be bounded by any prescribed function of the low cutoff. We control their densities individually by the heat trace, with probabilities chosen after the large auxiliary cutoff. Repeated edge slots still have uniformly bounded occupancy in their own part of the construction.

## 2. The root and private copies

Let the large auxiliary cutoff be \(R\), retaining as low modes all \(0<1+\lambda<R\). Take bases adapted to \(\mathcal P\), using any orthonormal basis on each inactive part. Keep only the active high space
\[
                         H=\bigoplus_{1+\lambda\ge R} P_\lambda H^+ .
\]
Write \(H_{\rm pr}\) for its first block \(R\le1+\lambda<2R\), \(P_{\rm pr}\) for the projection to this block. Use the primary prescription of CL Section 7, with masks \(U_0=\cos\theta_0\,P_{\rm pr}\) and \(V_0=(I-U_0^2)^{1/2}\). The angle \(\theta_0>0\) is fixed sufficiently small. The cell mean motion of FE has positive floor on all sup neighbors and loops, stationary masses \(\pi_x=\pi_0\rho^{\|x\|_\infty}\), and \(\pi_0\) near one. Choose the initial angle and \(\pi_0\) as in CL Section 7.

For a low mode \(\phi_i\) in \(\mathcal P\), \(h_{pi}=\Pi_H(f_p\phi_i)\), set the primary third moment \(R_{pi}\) on \(H_{\rm pr}\) to \(U_0 h_{pi}/\sqrt{\pi_0}\) when \(i\) is observed and \(P_{\rm pr}h_{pi}/(\sqrt{\pi_0}\cos\theta_0)\) otherwise. For inactive low modes take the true primary entries, and use zero vectors for their secondary tests. These choices meet the small residual requirement of CL by boundedness of the multiplication operators, the small angle and the rapid high tails of the finitely many products \(f_pf_i\) with both members observed. For active low modes define
\[
                  z_{pi}=V_0^{-1}\big(h_{pi}-\sqrt{\pi_0}U_0 R_{pi}\big).
\]
For observed \(i\) one has \(z_{pi}=V_0 h_{pi}\). For other active low modes \(z_{pi}\) vanishes on the first high block, and is just the true column on the other high levels. In particular
\[
            \sum_{p,i}\sum_\lambda \|P_\lambda z_{pi}\|
                                      \le C_N R^{-N}\quad(N>0).
                                                                    \tag{CE5.4}
\]
Indeed the interior column estimates for these latter indices follow from the separated energy commutator argument (FE2) of [FE](../equivalence_20261227b/five_max.md), at energy ratio at least two. To recall that estimate, after \(k\) commutations of \(M_{f_p}\) with the Laplacian one obtains an operator of differential order at most \(k\). Its norm on an eigenfunction of energy \(\lambda_i\) is \(O_k((1+\lambda_i)^{k/2})\). Dividing by the \(k\)-th power of an energy gap comparable to the larger energy gives arbitrary power decay. Summing by Weyl counting and using the polynomial number of low indices proves the claim.

The target high tuple is
\[
                 B^p=V_0^{-1}(A_H^p-U_0 D_{\rm pr}^p U_0)V_0^{-1}.
\]
Write \(A_H^p=\Pi_H M_{f_p}|_H\). Here \(D_{\rm pr}^p=\mathbb E_\nu Y_p CC^\top\) is the actual primary compression, uniformly bounded independently of \(R\) and the chosen size of the rare marks since the primary variables vanish on the rare states. Therefore the residual tuple \(-V_0^{-1}U_0 D_{\rm pr}^p U_0V_0^{-1}\) is confined to \(H_{\rm pr}\) and uniformly bounded. No cone restriction on this residual is needed.

For every \(\lambda\) in \(H\) allocate a private copy of \(P_\lambda H\) with amplitude \(1/2\) in our isometry \(Q\). Also allocate a separate copy of the entire \(H_{\rm pr}\) with the same amplitude, to carry four times the primary residual tuple. For Gram balance take this second copy on all \(H\), with zero tuple outside \(H_{\rm pr}\). Put its nonprimary coordinates in the same private blocks as the first copies. Its primary coordinates stay together in a single nonroot cell. The private tuple here is zero, except for the indicated primary correction.

Assign secondary coefficient vectors \(d_{pi}\) as follows:
\[
     d_{pi}=
       \begin{cases}
           Q z_{pi}&i\text{ observed},\\
           2 z_{pi}\text{ on private first copies only}
                      &i\text{ active, unobserved},\\
           0&i\text{ inactive}.
       \end{cases}                                                \tag{CE5.5}
\]
The missing part of \(Q\) will have amplitude \(1/\sqrt2\) and will be described below. The scalar amplitudes multiplying each copy are independent of the energy. The resulting isometry satisfies \(Q^*d_{pi}=z_{pi}\) for active low indices. For unobserved active \(i\) this follows from the private first copies alone. A propagated identity on such a product is not among the five-letter requirements.

## 3. Placement without a uniform bound on the private count

For a fixed \(R\) let
\[
                         v_\mu=\sum_{p,i}\|P_\mu z_{pi}\|.
\]
The list \(v\) satisfies \(\mathcal D_n\), with a constant allowed to depend arbitrarily on \(R\). Indeed the observed terms are bounded by \(C w_\mu\). Each active unobserved low mode has a fixed energy \(\lambda\) in \(H^+\), so \(w_\lambda>0\) and the corresponding norms are bounded by \(C B_{\lambda\mu}\). For this fixed \(\lambda\), division of the weighted matrix count in (CE5.2) by its fixed positive weight gives the required test. A finite sum preserves it. There is no assertion of uniformity in \(\lambda\).

Put the private blocks in decreasing order of \(v_\mu\) and place them in lattice cells in nondecreasing sup radius, omitting the root. Use up to \(K_R\) blocks in each such cell. Zero weights can be placed separately with at most one extra block per cell. For fixed \(R\), the sorted positive list satisfies \(v_j^*\le C_R e^{-c_R j^{1/n}}\). Thus for sufficiently large finite \(K_R\),
\[
       \sum_j e^{C_1(j/K_R)^{1/n}}v_j^*
                          \le 2\sum_j v_j^*                       \tag{CE5.6}
\]
for any fixed \(C_1\), by dominated convergence as \(K_R\to\infty\). The site radius is at most \(C_n(1+(j/K_R)^{1/n})\). Choose \(C_1\) to dominate the inverse square-root cost of the cell probability. From (CE5.4)–(CE5.6), the **sum over private slots** of the normalized absolute values of all coefficients \(d_{pi}/\sqrt{\pi_x}\) is \(O_N(R^{-N})\). This includes multiplicities within one energy since they are uniformly bounded. The extra primary correction block has the same bound by putting it at a fixed neighbor. The private count \(K_R\) can be arbitrarily large here.

On every private copy of energy \(\lambda\) take the scalar step \(e^{-t_a\lambda}\), with \(t_a\) the preliminary half-time. For each cell the sum of these entries, including the separate primary correction, is bounded above by
\[
                        2 \sum_{1+\lambda\ge R}
                                  e^{-t_a\lambda}\dim H_\lambda
                                  \le C e^{-cR},                 \tag{CE5.7}
\]
independently of \(K_R\). Here \(H_\lambda=P_\lambda H^+\). This trace estimate would fail in general for the infinitely many edge copies of one fixed high direction.



## 4. Controlled edge copies

For the remaining amplitude \(1/\sqrt2\), use the edge-block construction of D3 on the high list with matrix \(B_{\lambda\mu}\) restricted to the list. For clarity choose \(c_0>\max(1,\|B\|)\), use \(h=\sum_{j\ge0}c_0^{-j}B^j w\) on that list, and set
\[
        r_{\lambda\mu}^2=\frac{B_{\lambda\mu}h_\mu}{2c_0 h_\lambda}
                    \ (\mu\ne\lambda),\qquad
        r_{\lambda\lambda}^2=1-\sum_{\mu\ne\lambda}r_{\lambda\mu}^2 .
\]
We have \(h\ge w>0\), \(\|h\|_\infty\le C\) uniformly in \(R\) and \(r_{\lambda\lambda}^2\ge1/2\). Include a singleton block per energy with the latter amplitude and one two-energy block for each nonzero unordered off-diagonal entry with its two respective amplitudes. The map before the global scaling is an isometry. Assign on the diagonal block and the off-diagonal edge respectively the matrices
\[
     \frac{2 P_\lambda V_0^{-1} A_H^p V_0^{-1} P_\lambda}
          {r_{\lambda\lambda}^2},\qquad
     \frac{2 P_\lambda V_0^{-1} A_H^p V_0^{-1} P_\mu}
          {r_{\lambda\mu}r_{\mu\lambda}}
\]
with the transpose at the off-diagonal partner and zero diagonal there. The second norm is bounded uniformly by \(4c_0\|V_0^{-1}\|^2\) since \(r_{\lambda\mu}r_{\mu\lambda}=B_{\lambda\mu}/(2c_0)\). With the global factor included this realizes \(V_0^{-1} A_H^p V_0^{-1}\). Thus (CL8) holds exactly on combining all copies. Each slot acts under the step by the scalar heat factor of its own energy, so the intertwining is exact.

Only observed products contribute to (CE5.5) here. On each side of a pair the squared norm of each of their entries is bounded by
\[
                  w_\lambda^2 r_{\lambda\mu}^2
                                  \le C w_\lambda B_{\lambda\mu}.
\]
The singleton estimate is \(w_\lambda^2\). Thus the list of total coefficient bounds on the blocks satisfies \(\mathcal D_n\) with constants independent of \(R\), using the original global counts. Its maximum tends to zero faster than every inverse power of \(R\), since \(w\) has that decay on the high space. Use the geometric mean of the sorted exponential bound and this rapid maximum. Assign these blocks separately to lattice cells by decreasing size and increasing sup radius, with one fixed number of blocks per cell large enough to absorb the inverse square-root cost of cell probabilities. The sum of the resulting normalized absolute coefficients is \(O_N(R^{-N})\) by summability of the remaining exponential majorant. The slot count here is uniformly bounded, so (CE5.7) with different constants holds for this part as well.

## 5. Conditional density control with arbitrary private occupancy

The combined matrix \(D_p\) of the high tuple in a given secondary cell has a uniform bound on its **absolute row sums** up to a fixed polynomial in \(R\). More precisely it is the direct sum of zeros, uniformly bounded blocks of bounded size, and possibly one polynomial-size primary correction of bounded norm. Hence the operator norm bound required in CL is uniform. The only new issue is the entry estimate for the stochastic matrix. CL Section 6 used polynomial slot count to control the norms of all conditional labels at once. Here we need only their separate suprema, which we now bound without any factor depending on \(K_R\).

Write \(d_{pi,x}=(d_{pi})_x/\sqrt{\pi_x}\), and \(F_c=\sum_{p,i} d_{pi,x} h_{pi}\) as in CL6. By Sections 3–4 the sum of the absolute entries of all \(d_{pi,x}\) is \(O_N(R^{-N})\) uniformly over cells. Thus the same is true of \(\|F_c\|_1\) at each outcome, since the \(h_{pi}\) are polynomially bounded. The matrices \(G_c=\mathbb E F_c F_c^\top\) and \(H'_p=\mathbb E Y_p F_c F_c^\top\) have entrywise absolute sum \(O_N(R^{-N})\). The contribution of these terms to conditional covariance and third moments can be separated from the direct-sum multipliers. Use the rare roots \(\pm M e_p\) with
\[
                    E_{p,\pm}
                      =\frac{I}{4m}\pm\frac{D_p}{2M}
                       +\frac{I}{4m}-\frac{G_c}{2m}
                                     \mp\frac{H'_p}{2M}.         \tag{CE5.8}
\]
Choose \(M\) sufficiently large once that the first two terms together are positive with lower bound \(I/(8m)\). The last three terms are a scalar matrix plus a matrix with maximum absolute row sum \(O_N(R^{-N})\), and also have lower bound \(I/(8m)\) for large \(R\). Use **independent sign vectors for the two parts** of each \(E_{p,\pm}\) in CL. The first square root is block diagonal on the same direct sums, with absolute row sums bounded polynomially by Cauchy–Schwarz on each block. The second square root has uniformly bounded absolute row sums by the binomial series in the maximum absolute row-sum norm after removal of the scalar. Both bounds are independent of \(K_R\).

The rare-root indicators have at most polynomial normalization cost as in CL. Therefore each individual high conditional label is bounded by a polynomial in \(R\), uniformly in all slots and independently of \(K_R\). By (CE5.7) the total negative entry correction from the high step at any two conditional outcomes is at most \(C R^C e^{-cR}\), including division by the fixed positive symmetric mean holding entry. There are no intercell high entries. The core density, with its inverse-polynomial lower bound, dominates this correction. At the root the original primary estimate is unaffected. All signs use only finitely many independent copies for the chosen \(R\), padded to the maximum over cells, although the number may now grow very quickly with \(R\).

Consequently CL Section 7 gives a reversible stochastic comparison with the complete cutoffs. For active unobserved low modes use the compression identity \(Q^*d_{pi}=z_{pi}\) from (CE5.5) at the middle letter. For actual observed products one has exactly \(d_{pi}=Qz_{pi}\), giving the stronger propagated identity at either outer pair. There is no sign or algebraic assumption on the product at an instantaneous gap. Squaring the preliminary half-time steps gives the final positive semidefinite transitions. This proves sufficiency in CE5.

Necessity at \(n<r\) under regularity is exactly D3 Sections 2 and 4. If \((R5)\) holds, the weighted sequence \(a_\lambda B_{\lambda\mu}\) in the necessary test controls \(w_\lambda B_{\lambda\mu}\) up to a fixed power and constant. Thus (CE5.3) follows. For the scalar finite-square case, use a finite spectral cutoff containing the pair space, large enough for the truncated heat kernels on the fixed list to be strictly positive, and a positive cubature making those modes orthonormal and reproducing all middle multiplier tensors. This finite stochastic comparison preserves every positive-gap word through five by the pair Gram argument and fits on a line. This concludes the proof. \(\square\)

## 6. Scope

The statement extends D3 to specified finite lists under the indicated large-mark law. Bounds on the number of sites or on the ratio of jump radius to separation would require analyzing \(K_R\) and the finite auxiliary laws. The proof does not supply a universal early-time criterion when the coefficient test fails or a common law for a continuum of times. In particular the count \(\mathcal D_n(w)\) may already fail for every \(n\) in the dense examples of the unrestricted rank-two problem.
