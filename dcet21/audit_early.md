# AC5. Prescribed-time five-observation comparisons with ill-conditioned pair maps

**Audit.** [CE5](cubic_early.md) passes under its stated half-time large-mark hypothesis. Its high diagonal heat estimate does allow arbitrary finite private occupancy at the chosen cutoff. The unweighted trace of the entire repeated edge system need not be finite and is not used. The minimum formula in CE5 uses (R5) of [D3](../dcet2/dimension_regular.md). Section 4 below gives a refinement which removes the smallest singular value from that regularity hypothesis, while retaining an energy and gap comparison. We keep the mark hypothesis separate from the counting test throughout.

Use the same complete observed Laplace cutoff \(\Lambda\), centered real orthonormal letters \(f_1,\ldots,f_m\), and the same reached pair space \(\mathcal P\) with its observed subspace removed denoted by \(H^+\). Its reached energy spaces \(H_\lambda\), \(\lambda>\Lambda\), have dimension at most \(q=m^2\). The microscopic spacing is arbitrary and positive, and the finite jump bound can depend on the constructed model. Each finite nonempty list of positive times has rational rank \(r\). All specified gaps may be nonempty ordered compositions.

## 1. Which hypotheses and which cutoffs enter

The sufficiency argument requires the actual conditional law of [CL](cubic_law.md) at the **halves** of the prescribed times, including its core density lower bound, the zero action on the observed-pair residuals and on the auxiliary dual variables, the root values \(\pm M e_p\) with inverse-polynomial masses, and the moment adjustment for the primary variables. Availability of just the observed values somewhere in an abstract comparison would not by itself imply these properties. Sufficient hypotheses are CL1, the full sequence-space condition of [CE](cubic_dual.md), and the simultaneous assumptions of [CA](audit_cl.md) in its specified eigenbasis. The single-site strict covariance test CE2 for a number of letters does not alone assert that law. For one letter and infinite square spectrum the sequence-space condition holds on any fixed finite positive list of half-times by the earliest-time annihilator argument, which does not require the cubic moment to vanish.

In the auxiliary cutoff take the whole positive low eigenspace \(1+\lambda<R\), including directions outside \(\mathcal P\), for low-kernel positivity. One may take \(R\) avoiding the shifted spectrum. On each energy use an adapted orthonormal basis containing the active directions. It may be fixed once, so that all finite low vectors used for the conditional law are included eventually. Keep only active high modes for the supplementary channels. With these conventions the small root correction is obtained by choosing the core noise first, the root mass near one and mask angle small next. On unobserved active low indices the primary correction is the bounded multiplier matrix times the scalar \((\sqrt{\pi_0}\cos\theta_0)^{-1}-1\). The observed columns have rapidly decreasing high tails and there is no change for inactive low indices. The masked high matrix including the actual primary tuple has a fixed operator bound independent of the rare-mark amplitude since the primary variables vanish outside the core. The large value \(M\) for the two parts in CE5.8 may thus be chosen once before the final \(R\). Taking \(M\ge4m\sup_p\|D_p\|\) with a positive extra margin, and large enough for CL itself, suffices. The base cell gap is selected below the smallest required half-time spectral threshold in the finite list.

For active low columns not in the observed band, the secondary correction
\[
      z_{pi}=V_0^{-1}\big(h_{pi}-\sqrt{\pi_0}U_0R_{pi}\big)
\]
vanishes on \(R\le1+\lambda<2R\), so it has only the distant tail. The \(k\)-fold commutator of multiplication by \(f_p\) with \(L\) has order at most \(k\). On a low eigenfunction it has norm at most \(C_k(1+\lambda_i)^{k/2}\), by elliptic estimates. Projection to \(\mu\ge2R-1\) costs the inverse \(k\)-th power of \(\mu-\lambda_i\ge(1+\mu)/2\), up to an immaterial endpoint convention. The product is \(O_k((1+\mu)^{-k/2})\). Taking \(k\) arbitrarily large pays for the polynomial number of low indices and the spectral sum by the Weyl bound. For observed indices \(z_{pi}=V_0 h_{pi}\) and smoothness of the finitely many products gives the same rapid sum already from \(R\). This proves CE5.4. The energy multiplicity within the active pair space is bounded even when ambient multiplicities grow.

## 2. Private count, edge count and entrywise positivity

Fix \(R\) provisionally. For each of its finitely many unobserved active low energies the number \(w_\lambda\) is positive. Dividing the corresponding count by that positive constant on this row is valid without any bound uniform in \(R\). Taking a finite sum of the rows gives the required count for \(v_\mu\) of CE5 §3. If the positive values are arranged in decreasing order, their bound is \(C_R e^{-c_R j^{1/n}}\). For \(K_R\) sufficiently large the multiplier \(e^{C_1(j/K_R)^{1/n}}\) is at most \(e^{c_R j^{1/n}/2}\). The resulting sequence is summably dominated at this fixed \(R\), so the weighted sum tends to its unweighted value as the integer \(K_R\) increases. This proves CE5.6, with no upper requirement on \(K_R\) from the decay estimate itself. The case of all zero entries is immediate. Assigning all zero entries separately costs at most one additional block at each nonroot cell. The resulting sum of absolute conditional coefficients after normalization by \(\sqrt{\pi_x}\) is rapidly small uniformly in \(R\), by CE5.4 and the fixed exponential rate of the inverse square-root cell weights. The estimate also includes the second copy of the primary block grouped together at one neighboring cell.

In the repeated edge system let \(h=(I-B/c_0)^{-1}w\), with the restricted matrix and vector on the high energies and \(c_0>\max(1,\|B\|)\). Since \(B\) has nonnegative entries, \(h\ge w>0\), \(Bh\le c_0 h\), and \(\|h\|_\infty\) is bounded by a fixed multiple of the original \(\ell^2\)-norm of \(w\). Hence \(\sum_{\mu\ne\lambda}r_{\lambda\mu}^2\le1/2\) and the product of the two edge amplitudes is \(B_{\lambda\mu}/(2c_0)\). Their squared observed coefficients are bounded by \(Cw_\lambda B_{\lambda\mu}\). The sorted envelope is therefore uniform in \(R\). Its geometric mean with the rapidly small high maximum still has a uniform stretched-exponential rate and rapidly small prefactor. Thus repeated edge occupancy may be fixed uniformly in \(R\), unlike private occupancy. This distinction is essential.

At a given cell the eigenvalues of the positive diagonal private step at half-time \(t\) contribute at most
\[
       2\sum_{1+\lambda\ge R}e^{-t\lambda}\dim H_\lambda
       \ \le\ 2e^{-t(R-1)/2}\operatorname{Tr}(e^{-tL/2}).
                                                               \tag{AC5.1}
\]
There are only two private copies per direction in the whole construction. The primary residual block at a neighbor is part of the second copy, not an additional unbounded repetition. The actual primary root action has its own ordinary trace bound. On the edge slots only the **per-cell** count is bounded, which still gives the required small per-cell diagonal sum. Taking the smallest preliminary time yields one exponentially decreasing bound for the finite list.

For the cross correction \(F_c=\sum d_{pi,x}h_{pi}\), the sum of absolute coordinates is rapidly small for every outcome, so the absolute sums of the entries of both \(G_c\) and \(H'_p\) are rapidly small, using the uniform observed bound on the core. Split the covariance exactly as
\[
    E_{p,\pm}^{(1)}=\frac{I}{4m}\pm\frac{D_p}{2M},\qquad
    E_{p,\pm}^{(2)}=\frac{I}{4m}-\frac{G_c}{2m}\mp\frac{H'_p}{2M}.
\]
Each has lower bound \(I/(8m)\) for all sufficiently large \(R\). The first square root is a direct sum with each nontrivial block having bounded or polynomial dimension, so its maximum absolute row sum is polynomial by Cauchy–Schwarz. The second square root has bounded absolute row sums by the binomial series in the row-sum norm after factoring out \(1/(4m)\). Independent signs for these two roots add their covariance without cross effects. Their weighted signed differences give precisely \(D_p-H'_p\). The indicator normalization for the rare root costs only a fixed polynomial. Consequently **each individual label** has polynomial supremum with no factor from \(K_R\).

Between any two outcomes in one cell, the extra kernel entry in density coordinates has absolute value bounded by the product of two polynomial label bounds times the sum of diagonal high multipliers there, divided by the positive mean holding entry. By (AC5.1) and the edge estimate the quotient is exponentially small times a polynomial. There are no intercell high actions. Thus the common conditional density lower bound from CL dominates the correction, even if the number of signs required after fixing \(R\) is very large. The minimum conditional probability may be very small. A positive floor on every nonzero transition is still obtained because the conditional alphabet for that one \(R\) is finite, the padded sign list may be made uniform, and mean transitions have a fixed positive floor on their support.


## 3. The exact identities and dimension statement

The two private copies have squared amplitudes \(1/4,1/4\), and the normalized edge construction has squared amplitude \(1/2\). Hence the secondary map \(Q\) is isometric, and its compression of the cellwise matrices is \(B^p\) because the factor of four on the second-copy residual and of two on the edge matrices cancel those squared amplitudes. The heat assigned to each slot is scalar at its own energy. Even the grouped primary residual copy uses the separate energies on its diagonal, regardless of the off-diagonal entries of its multiplier.

Write \(\mathcal Qh=(U_0h,QV_0h)\) in primary and secondary counting coordinates. Then \(\mathcal Q^*\mathcal Q=I\). For each active low input the observed product's high channel vector is \(c_{pi}=(\sqrt{\pi_0}R_{pi},d_{pi})\), and the required identities are
\[
 \begin{aligned}
   \mathcal Q^*c_{pi}&=h_{pi} &&\text{for every active low input},\\
   c_{pi}&=\mathcal Qh_{pi} &&\text{for observed inputs},\\
   U_0D_{\rm pr}^pU_0+V_0Q^*D_pQV_0&=A_H^p .
 \end{aligned}
\]
For unobserved active inputs the factor two in the first private copy cancels the amplitude \(1/2\) upon compression. For observed inputs both components agree exactly since \(z_{pi}=V_0h_{pi}\). Thus the first identity suffices at the middle multiplication, while the second gives the stronger action required at an outer pair. No propagation identity for multiplication of an unobserved active low input is imposed at order five. For observed products the inactive low component is zero since each such smooth product belongs to the reached pair space. The remaining residual is killed by the conditional kernel and orthogonal to the high channels, hence killed by the full step. Low-low compression uses the full cubic moments. This proves the positive-gap Gram identities through five.

The ambient preliminary steps are self-adjoint. The conditional core motion kills all added high labels at every cell. Thus the high diagonal action is an orthogonal summand. Outside the prescribed low directions the tensor base action has norm bounded by the greater of the nonconstant cell norm and the conditional complementary norm. The former is chosen below the least cutoff of the half-times, and the latter is \(o(1)\). Any additional low mode outside the observed band is strictly below each half-time cutoff by the original complete-band gap. All assigned high multipliers are also strictly below those cutoffs. Squaring each half-time step separately preserves the null directions and compressions, gives the specified full action, and sends the absolute complementary norm below the final closed threshold. It also preserves positivity on all existing loops and neighbors since the preliminary step has positive holding. Full-lattice placement follows by grouping the common finite alphabet into fixed blocks as in [FE §8](../equivalence_20261227b/five_max.md).

Thus CE5.2 suffices at the **given** list, of any rank. The claim of necessity concerns only \(n<r\) and uses the separate conditioning hypothesis (R5) to pass from the weighted necessity bound of D3 to CE5.2. In particular CE5.3 computes the minimum truncated above at \(r\). If the count fails in every dimension smaller than \(r\), that result does not assert feasibility at \(r\). If the pair space is finite the cubature proof works on a line at all prescribed finite positive lists: use a large whole low cutoff with positive truncated kernels, an exact finite cubature for low orthonormality and every required middle insertion, and retain all active pair directions. The finite model has the entire observed cutoff. If the full-lattice conclusion is also requested in this case, take the product with a lattice cell chain having positive holds and all nearest neighbors and nonconstant norm below the least listed cutoff. Such a chain is supplied by FE. The conditional finite model has strictly positive transitions, so the finite alphabet can be placed as before.


## 4. A weaker regularity requirement in the criterion

The Frobenius weights \(w_\lambda\) charge a whole energy block by its largest pair amplitudes. Small directions inside the same block can be counted more precisely. Write
\[
         Z_\lambda:\mathbb R^{m^2}\to H_\lambda,\qquad
         Z_\lambda e_{pi}=P_\lambda(f_pf_i).
\]
The positive matrix \(Z_\lambda Z_\lambda^*\) on \(H_\lambda\) has distinct positive square-root eigenvalues indexed by \(j\), with spectral projections \(E_{\lambda j}\) onto the entire corresponding eigenspaces. Use indices \(\alpha=(\lambda,j)\), \(\lambda(\alpha)=\lambda\), and define
\[
 \begin{aligned}
    t_\alpha&=\|E_{\lambda j} Z_\lambda\|_{\rm HS},\\
    C_{\alpha\beta}
       &=\left(\sum_p\|E_\alpha M_{f_p}E_\beta\|_{\rm HS}^2\right)^{1/2},\\
     \delta_\lambda&=\min\{1,\inf_{\mu\ne\lambda}|\mu-\lambda|\},
                 \qquad a^0_\lambda=e^{-\lambda}\delta_\lambda .
 \end{aligned}                                                     \tag{AC5.2}
\]
The infimum is over other active energies of \(H^+\) and is infinite for an empty list. Each energy contributes at most \(q=m^2\) indices. There are no zero \(t_\alpha\). All quantities are intrinsic, with the entire eigenspace used for any repeated singular value. Left and right orthogonal changes of basis of the observed spaces preserve the tests.

**Theorem AC5.** Under the large-mark hypothesis at the indicated half-times, the sufficient conditions CE5.2 can be replaced by
\[
             C\text{ bounded on }\ell^2,\qquad
             \mathcal D_n(t),\qquad
             \mathcal D_n\big((t_\alpha C_{\alpha\beta})_{\alpha,\beta}\big).
                                                                    \tag{AC5.3}
\]
For a prescribed list of rank \(r>n\), the following are necessary without any large-mark hypothesis:
\[
             C\text{ bounded on }\ell^2,\qquad
             \mathcal D_n(t),\qquad
    \mathcal D_n\big((a^0_{\lambda(\alpha)}t_\alpha C_{\alpha\beta})_{\alpha,\beta}\big).
                                                                    \tag{AC5.4}
\]
The same necessity holds for infinitely many steps with a uniform jump bound. In particular if
\[
                     a^0_\lambda\ge c w_\lambda^A
                  \quad\text{for some }c,A>0,                      \tag{AC5.5}
\]
the sufficient and necessary tests agree. This regularity condition has **no smallest singular value**. Thus, for prescribed finite lists admitting the large-mark construction and satisfying (AC5.5), the minimum truncated above at rank \(r\) is
\[
        \min\left\{r,\inf\{n\in\mathbb N_{\ge1}:
                                  \text{(AC5.3) holds}\}\right\}.
\]
The sufficient test is potentially weaker than CE5.2: it need not charge a pair of tiny singular directions at the largest amplitude of their parent energy. No strict-separation example among smooth manifolds is needed for the implication.

**Proof of sufficiency.** Every energy splits into at most \(q\) orthogonal subspaces of dimension at most \(q\). Replace the energy blocks in CE5 by these finer blocks. The step and the two masks act by scalars on each refined block, even when two distinct blocks have the same energy. Their contributions to the private trace still sum to the original multiplicity. Low bases can be chosen in the same splitting. For the fixed auxiliary cutoff the unobserved active low partner now lies in some particular block \(\alpha\), and its outgoing projected norms are bounded by \(C_{\alpha\beta}\). Their counting property follows by division by \(t_\alpha>0\) on this fixed row, precisely as in Section 2. The observed partner estimates use \(t_\alpha\). At the first high block all secondary columns from nonobserved low partners still vanish. The commutator estimate for other blocks only uses the energy ratio. The parent-to-child split introduces at most a fixed factor in the rapid \(\ell^1\) sum.

Use \(C\) and \(t\) in the secondary edge weights and the same allocation of private and repeated blocks. Off-diagonal edges between two different refined blocks of the same energy are included as ordinary edges. Every compression formula is unchanged since the input projections are orthogonal and the action of the heat on each is scalar. In particular the estimate for the squared size on an edge is \(C' t_\alpha C_{\alpha\beta}\), with singleton bound \(t_\alpha^2\). The number of entries per edge remains uniformly bounded. The root moment correction uses the whole primary space as before. Thus all estimates in Sections 1–3 apply and prove sufficiency.

The first two tests in (AC5.3) agree with their unrefined versions. Indeed \(w_\lambda^2=\sum_{\alpha:\lambda(\alpha)=\lambda}t_\alpha^2\) and \(B_{\lambda\mu}^2=\sum_{\alpha,\beta:\lambda(\alpha)=\lambda,\lambda(\beta)=\mu}C_{\alpha\beta}^2\). Each parent has uniformly bounded cardinality, so counts for \(t\) and \(w\) agree up to constants. Also \(B\) is dominated entrywise by the sum over its refined block, and \(C\) by the pullback of \(B\), giving boundedness in either direction by the bounded norm of the parent-to-child duplication map. The last original test implies the refined one by the same bounded-count argument and termwise domination.

**Proof of necessity.** Use counting coordinates for a comparison and let \(Q:H^+\to\ell^2(X)\) be the isometry of the high pair space, \(u_{x,\lambda}=P_\lambda Q^*e_x\). Write \(c_{x,\alpha}=\|E_\alpha u_{x,\lambda(\alpha)}\|\). Let \(\nu_x\) be the positive stationary masses. The necessity proof of D3 gives a uniform bound \(K\) on the number of energies in any row. There are therefore at most \(qK\) nonzero \(c_{x,\alpha}\) per row. Isometry gives \(\sum_x c_{x,\alpha}^2=\operatorname{rank}E_\alpha\le q\). Put
\[
        X_{\alpha\beta}=\{x:c_{x,\alpha}c_{x,\beta}>0\},\qquad
                     b_{\alpha\beta}=\nu(X_{\alpha\beta})^{1/2}.
\]
The stationary exponential spatial tail and packing give \(\mathcal D_n((b_{\alpha\beta}))\): a radius \(O(1+s)\) about one fixed site leaves exterior mass below \(e^{-2s}\), and each site within it belongs to at most \(q^2K^2\) such sets. The first two tests already follow from D3. By fifth compression,
\[
        C_{\alpha\beta}\le C_g\sum_{x\in X_{\alpha\beta}}
                                      c_{x,\alpha}c_{x,\beta}.
\]

Use any one listed time \(s_0\) and the polynomial interpolation of [D3 §2](../dcet2/dimension_regular.md) on the distinct occupied energies of each individual row, including a factor zero at zero heat multiplier. The positive powers of the stochastic step preserve the pointwise bound \(C\sqrt{\nu_x}\) on the centered pair residuals in counting coordinates. Before dividing by any singular value the result is
\[
        \|Z_\lambda^*u_{x,\lambda}\|
                      \le C e^{s_0K\lambda}\delta_\lambda^{1-K}
                                                               \sqrt{\nu_x}.
\]
The left side squared is \(\sum_{\alpha:\lambda(\alpha)=\lambda}
              (t_\alpha^2/\operatorname{rank}E_\alpha)c_{x,\alpha}^2\).
Thus for some integer \(M\ge\max\{1,s_0 K,K\}\),
\[
          (a^0_{\lambda(\alpha)})^M t_\alpha c_{x,\alpha}
                                    \le C'\sqrt{\nu_x}.
\]
Apply this on the first factor of the preceding fifth-compression bound. Cauchy–Schwarz on the other factor gives
\[
             (a^0_{\lambda(\alpha)})^M t_\alpha C_{\alpha\beta}
                                      \le C'' b_{\alpha\beta}.
\]
Since \(t_\alpha C_{\alpha\beta}\) is uniformly bounded, this implies
\((a^0_{\lambda(\alpha)} t_\alpha C_{\alpha\beta})^M\le C''' b_{\alpha\beta}\), as required by power invariance of \(\mathcal D_n\). No interpolation among subspaces at equal energy is used.

Under (AC5.5), \(a^0_\lambda\ge c t_\alpha^A\) on every child. Boundedness of \(C_{\alpha\beta}\) therefore gives
\[
           (t_\alpha C_{\alpha\beta})^{A+1}
                   \le C_1 a^0_{\lambda(\alpha)} t_\alpha C_{\alpha\beta}.
\]
This proves equivalence, and the dimension formula follows by necessity below rank and the prescribed-time construction whenever the test passes. \(\square\)


## 5. Compact intervals, and an exact formula in measured directions

Assume in addition the hypotheses of [CE6](cubic_regular.md) on the prescribed compact positive time interval, using condition (A) on the parent matrix \(B\). The profiles lift to the child matrix \(C\) by taking the parent's profile on each child. Their row sizes stay unchanged, and column sizes grow by at most \(q\). Since \(C_{\alpha\beta}\le B_{\lambda(\alpha)\lambda(\beta)}\), the weighted residual matrix has operator norm at most \(q\) times that of the parent residual, by the same duplication argument. One can therefore work in CE6 with refined blocks and (AC5.3) in place of CE5.2. The primary filters depend only on energy and so are constant on all children of each parent. In particular a residual on different children of the same parent vanishes, since the profiles and angles agree. For the main block effects the underlying smooth subspaces are still orthogonal. All estimates of Sections 1–2 apply to these slots, and the ordinary positive effects in CE6 replace the rare marks. Thus for this interval class (AC5.5) gives the exact least dimension on every fixed infinite subset and the truncated minimum on each prescribed finite list, with no large-mark hypothesis.

There is also a basis-independent form of (AC5.3) avoiding the diagonalizations. Write \(A^p_{\lambda\mu}=P_\lambda M_{f_p}P_\mu\) and set
\[
      J_{\lambda\mu}=
         \left(\sum_p\|Z_\lambda^*A^p_{\lambda\mu}\|_{\rm HS}^2\right)^{1/2}.
\]
Then
\[
      J_{\lambda\mu}^2=
         \sum_{\alpha:\lambda(\alpha)=\lambda}
         \sum_{\beta:\lambda(\beta)=\mu}
                \frac{t_\alpha^2}{\operatorname{rank}E_\alpha}
                                        C_{\alpha\beta}^2.
\]
Indeed the squared Hilbert–Schmidt norm is the trace against \(Z_\lambda Z_\lambda^*\) on the output space, while the input columns can be partitioned over the orthogonal \(E_\beta\). The finite splitting bound gives equivalence of (AC5.3) to the test
\[
        B\text{ bounded on }\ell^2,\qquad
             \mathcal D_n(w),\qquad \mathcal D_n(J).
\]
Likewise (AC5.4) uses just the additional factor \(a^0_\lambda\) on each entry of \(J\). These quantities weight a multiplication block by the measured pair directions that actually couple to it. If \(J\) already bounds the effect of the conditioning loss through
\[
       a^0_\lambda\ge c J_{\lambda\mu}^A
                           \qquad(J_{\lambda\mu}>0)
\]
for some uniform \(c,A>0\), this last, possibly still weaker, regularity condition alone suffices for the necessary and sufficient tests to coincide. It imposes no requirement on uncoupled directions. Condition (AC5.5) implies it by \(J_{\lambda\mu}\le w_\lambda B_{\lambda\mu}\) and boundedness of the entries. The large-mark or interval hypothesis for the corresponding upper constructions remains in force.
