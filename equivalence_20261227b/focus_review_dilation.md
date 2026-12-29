# Review of RD, RD2 and the ambient counting bound TUV

I find the construction of [RD](focus_rank_dilation.md), the stated transfer proposition and quantitative bounds of [RD2](focus_rank_dilation_transfer.md), and the volume estimates of [TUV](focus_torus_upper_volume.md) valid with the qualifications below. There is one overbroad sentence following RD2 concerning transition intertwining. Its literal reading without label preservation is false. The proposition itself includes that hypothesis.

## 1. Three-dimensional dilation

### Active projections and the terminal right inverse

One may use a real eigenbasis of the centered band. Orthogonal changes of this basis leave \(\sum_p\Pi_{H_j}A^p\mathcal H\) unchanged. Round \(L_0\) up to a positive integer. On shells with \(E_j>1+\Lambda\), products with the unit contribute no new high direction. For a pair \(f_pf_l\), its projection onto \(H_j\) is \(\Pi_{H_j} A^p f_l\in W_j\), since \(f_l\in\mathcal H\). Projecting once more onto a single energy gives \(\Pi_\lambda W_j=Z_\lambda\). This verifies the seed condition, even with multiplicities and with \(W_j\) lacking spectral invariance. Symmetry also gives \(A^p_{jk}=\Pi_{W_j}A^p_{jk}\Pi_{W_k}\). The masks in (FE6) are scalar on each shell, so this statement passes to \(B^p_{jk}\). The vectors in (FE7) for active columns are scalar multiples of shell projections in \(W_j\), with zero first-shell residual on the unobserved columns. Omitting the inactive columns of this correction decreases the positive Gram form in (FE4). Smoothness on the finitely many band products and the separated-energy commutator estimate (FE2) on later shells give the uniform rapid bound (RD2). The full low eigenbasis is still used for the heat-density estimate.

For the path in [FS](four_sharp.md), substitute \(x_v=p_vy_v\) into the modified quadratic form. Successive differences give
\[
 p_{v+1}^2(y_v-y_{v+1})=\vartheta\sum_{u=0}^v p_u^2y_u,
 \qquad d=\vartheta+(y_{l_E-1}-y_{l_E})/y_{l_E}.
\]
As long as \(y\) is nonnegative it decreases from one. Summing the recurrence using this upper bound shows the total decrement through \(l_E\) is at most \(C\epsilon_2^{-2}l_E\rho^{-2l_E}e^{-\sigma_* E/2}\), which also precludes a first crossing of zero for large \(E\). Thus \(d\in[0,1]\) eventually. The normalization obeys
\[
  1\le F_i^{-2}=\sum_{v=0}^{l_E}p_v^2y_v^2
       \le 1+\epsilon_2^2\sum_{v\ge1}\rho^{2v}.
\]
The order of choices is consistent. The FS1 cardinality estimate uses the number of seeds, not their values. One fixes the length coefficient, then \(\rho\), then \(\epsilon_2\), then the initial cutoff.

At depth zero \(O_j\) is an isometry on the full shell, by the splitting weights and the orthogonal changes of frame. If \(P_{\rm term}\) denotes the terminal restriction, both \(O_jFz\) and \(O_jF^{-1}z\) lie in its retained slots for \(z\in W_j\), because the two seed lists are \(z\) and \(F^{-2}z\). Hence
\[
 R_j^*C_j z=F O_j^* P_{\rm term}^*P_{\rm term}O_jF^{-1} z=z .
\]
This computation uses no commutation of \(F\) with \(\Pi_{W_j}\). The seed estimate (F7) extends to all of \(W_j\) by using the bounded number of orthonormal basis vectors. The altered first-step ratio is common across every copy and spectral coordinate, so all frame locality statements remain true.

### Merging, contacts and budgets

For each orientation and each multiplier separately, \(\alpha\in\ell^2\) by the stated weight sum. The group rows of \(L_t\) are normalized, disjoint and contain \(\alpha\) in the range of \(L_t^*\). Thus \(L^*L\) fixes \(\alpha\otimes u\) for every slot vector \(u\). This proves both the Gram identity and intertwining in (RD6) directly. Compressing by \(L\) preserves positivity and the norm upper bound of each generator. It can destroy commutation away from the embedded subspace, as allowed in RD.

At a doubling from length \(s\) to \(2s\), the old center of an odd interval immediately before the change is \(M(a-1)s+16\), the next one \(M(a-1)s\). An even interval remains fixed at the change. The same bound of 16 holds per time increment within a stage. Common partner membership therefore controls every merged edge. Copy-zero changes to positive copies can occur only within a bounded distance of \(t\ge E_j\), by the FS frame changes, and positive copy-index jumps are bounded. At fixed \(t\), the intervals for positive copies in the first coordinate are disjoint as \(j\) increases, and the copy-zero coordinate is strictly increasing. In the second coordinate each parity has spacing \(2Ms>2t\) for \(t\ge H_0\). The perimeter index ranges once through the integers \(0,\ldots,2t\) before any slot omissions. These give bounded multiplicity in each orientation. When \(t=r<q\), \(v=c=0\) and \(E_j>q\), the raw coordinates are \(Mj+r,Mk,r\), or the exchanged version, so the two sides meet in the required tile after floors. Fixed further coarsening and translation preserve coincidence and bounded multiplicity. The group-start substitution costs at most a fixed factor since \(T\) is fixed. The additional path directions for rational rank \(r_*\ge2\) do not change this counting once \(t_0,v_2,\ldots,v_{r_*-1}\) are fixed.

In the main term, \(R_j^*C_j\) and its adjoint give the two shell projections needed to recover \(A^p_{jk}\) with the factor \(\langle w(j),w(k)\rangle\). The positive effects sum to \(CC^*/(1+\epsilon_1)^2\le I\) before the zero-valued deficit. The inequality controlling the scaled alphabet has strict slack since \(1+\delta/4<(1+2\delta)(1-\delta)\) for \(0<\delta<1/8\). Each contact contributes \(b^p_{jk}R_j^*X_{jk}R_k=D^p_{jk,\rm err}\) with no factor of two in either orientation. Its norm bound gives the positive two-point effects. The mask error on adjacent blocks tends to zero with \(W_0,T\), followed by a uniformly small dyadic tail from (RD8). Thus the leftover Gram amplitude is real and the sum of the component Grams is exactly \(I\). Testing first on finite shell inputs and using bounded operators suffices for the countable sum.

For a merged group at a far partner \(k_0>j+1\), use the tail of (RD8) with exponent \(2A\) before taking the square root. This pays the factor \(e^{C k_0}\) from inverse masses. If \(k_0\le j+1\), (RD2) pays that factor. The large fixed coarsening pays the \(E_j\) or \(v\) exponential costs. Thus (FE14) holds. The covariance modification from (RD4) gives
\[
 \sum_l H_l=(1-\delta)I+\delta I-G=I-G,\qquad
 r_0\sum_l (v_l)_p H_l=D_p.
\]
Independent auxiliary signs implement these second moments even if the \(H_l\) have no common eigenbasis. The full low and primary estimates and the unused-outcome padding of [FE](five_max.md) then apply. In particular a positive floor is uniform after the cutoff is fixed. On the shared band complement, the norm bound for a listed \(D^*D\) is strictly below its cutoff by multiplying the individual bounds. Each nonempty mixed gap kills the common pair residual. The listed steps need not commute on the hidden space. There is no assertion of equality for arbitrary additional insertions.

I reran [the finite diagnostic](focus_rank_dilation_checks.py). It counted 304,964 and 804,392 slots in the two orientations with multiplicity two in each, and maximum center increment 16. The Gram and intertwining residuals were \(1.2573\cdot10^{-14}\) and \(1.1341\cdot10^{-15}\) or smaller. This checks the particular merger and location samples, independently of the analytic estimates.

### Explicit four-torus example

For [FSI](four_sharp_inverse.md) with \(s=3\), the first half-period translation commutes with the quotient translations and preserves the metric because the log weights have period \(\pi\). It negates the unique first probe \(F\), while all spectral components of \(F^2\) are even. Thus the active odd part is exactly \(\mathbb RF\). The compressed multiplier sends \(F\) to \(F^2\) and an even active vector \(u\) to \(\langle u,F^2\rangle F\), so its rank is two. Above \(1+\lambda_F\) the shell rank is at most one. In fact for every cutoff \(R>1+\lambda_F\) and \(1+\mu\ge R\) one has the equality
\[
                     d_\mu(R)=\|\Pi_\mu F^2\|_2 .
\]
The normalized odd input is the only contributing low direction in (S1). The distinct even product sums in FSI give order \(E^{3/2}\) active energies. The lower bound in (I1) gives at least \(cu^3-O_R(1)\) entries above \(e^{-u}\), incompatible with (S2) at any fixed \(R\). Thus the example is genuinely outside [TS](mixed_two_sparse.md) and the linear count criterion. Its sharp spatial minimum at rational rank two is not established by this argument.

## 2. Transfer statements

The conditional-expectation calculation in Proposition RD2 is exact. Equality in the \(L^2\) contraction for \(JU_0=U_1\) gives equality of the two pullbacks on each vector. If only letters are matched initially, the same equality for every observed letter gives matching of pointwise products on the coupling. Intertwining on the specified forward translates then gives equality on the dense transported pair span. In this latter formulation the original pair must be in the transfer domain, as is automatic for bounded observed representatives. Positive unital contraction implies the second marginal by \(\|J^*1\|_2\le1\) and \(\langle J^*1,1\rangle=1\).

**Textual correction.** In the sentence following the proposition about exact intertwining of the full transitions, retain the premise that the transfer also matches the observed letters. Intertwining alone gives only the motion hypothesis. For example \(Ju=\int u\,d\pi_0\) as a constant function on the target is a positive unital stochastic contraction intertwining every pair of stationary transitions, yet it kills every centered nonzero letter. The claim about an enlargement preserving the old chain and labels is valid for a label-preserving intertwining transfer. For a deterministic factor preserving the full stationary chain law, the one-step and two-step compression identities imply this intertwining by expanding \(\|P_1J-JP_0\|^2\) on each vector and using self-adjointness. Merely prescribing the one-step compression requires additional justification.

The identity in (RD9) follows by expansion with \(V_1^*V_0=U_1^*JU_0\), and the essential-norm version follows from the quotient \(C^*\)-identity, applied on the Hilbert direct sum if necessary. In the specific [FS, Section 8](four_sharp.md) law, the high-high matrix of each centered label vanishes. Its unperturbed term contains the centered label times an independent sign product, and the tilt adds three signs, whose product has zero expectation even with repeated indices. All nonzero remaining rows or columns involve the finite low space. Thus (RD10) follows from \(\|M_f\|_{\rm ess}=\|f\|_\infty\) on the nonatomic smooth volume, provided the active space is the whole smooth space and the target matches the fifth record. The coupling supremum \(M_\gamma\) has correctly been kept separate from the smooth supremum.

For (RD11), [TE, Section 3](mixed_two_escape.md) supplies a good **subspace** of dimension \(\gtrsim X^2\) at \(D=\lfloor a X^2\rfloor\) with the indicated lower singular bound. An estimate merely on many individual eigenvectors would not suffice. Removing the finitely many low FS directions preserves this order of dimension. The remaining source images are supported in cells of radius \(O(1+X)\), and multiplication by the bounded \(g_1\) costs at most its sup norm. The variational singular-value estimate therefore follows. For any fixed \(p>2\) the target logarithmic lower bound \(\gtrsim X^2\) along large cuts conflicts with the source bound \(O(1+X)\). This uses the hypotheses of TE, in particular the gap at one step, the cyclic example and cubic growth at a fixed root. It does not exclude arbitrary nonlocal bounded \(L^2\) transfers.

## 3. Ambient counting in TUV

I checked the change of weights against [CI, Sections 3–5](compact_immersion.md) and the moving marks of [TUE](focus_torus_upper_euclidean.md). With
\[
 A(t)=\log(2+t)(\log\log(16+t))^{1+\theta},\quad
 L_k=B^k,\qquad H_k=L_k w_k ,
\]
the new \(w_k\) are summable and comparable to \(A(L_k)^{-1}\) for fixed parameters. The bound \(1\le w_k/w_{k+1}\le e^{1/100}\) yields \(H_{k-t}/H_k\le(e^{1/100}/B)^t\), \(H_{k+t}/H_k\le B^t\). Generator differences sum as \(O_B(\sum w_k)\); a single moving mark costs \(O_B(w_{k_i})\) on its own track and vanishes with its partner at a switch. The diagonal limit therefore exists along a subsequence after subtracting the origin value.

At fixed \(b,v,l\) the least admissible scale for \(D=\|\Delta T\|_\infty>0\) satisfies \(\delta_0/B^2<x=D/L_k^2\le9/20\). The coarser contributions in units \(c_kH_k\) sum to \(O(x\sum_{t\ge1}B^{-t})\), and the main-frame error is \(O(x/B^2)\). All finer ratios are bounded by those in CI. In particular the twice-finer projection in the ordinary case costs at most \(2.02 e^{1/25}r_p x/(9/20)<4.7 r_p x\), below the \(6r_p x\) lower estimate. In the exceptional case (CI5)–(CI7) give less than \(c_1 x/4\), and the adjacent term retains its orthogonality cancellation. The large-difference comparison uses the ordinary compact range and costs \(O(B^{-1})\) from all finer terms. The extra normals at \(k,k-1\) are orthogonal to the pointwise projecting tangent, with a change \(O(x)\) when the argument changes. Still finer marks cost at most \(2\epsilon e^{1/50}H_k/B^2\). A common mark at a coarser scale varies by \(O(\epsilon xH_k/B)\), while the larger of distinct static marks at \(j>k\) dominates the whole unmarked change by the lower ratio \(H_j/H_k\ge Be^{-1/100}\), after fixing \(\epsilon\) and then \(B\). Thus the argument gives (V4) and the additional lower bound \(c_BH_j\) for distinct static tracks including \(D=0\). Floors cost only an additive constant.

For each ambient ball, the \(O(r^{d+2})\) choices of \(b,v,l\) follow from bounded offsets and the retained integer coordinates. At each such triple at most two tracks can be moving by (E1). If several static tracks occur, the largest positive mark belongs to \(H_j\le C_0 r\). Hence at most \(1+N_H(C_0r)\) static tracks occur, allowing the possibility of a single larger outlying track. For each track, (V4) and the eventual increase of \(s/A(s)\) give \(\sqrt D\lesssim r A(r)\). Indeed \(A(CrA(r))/A(r)\to1\) for each fixed \(C>0\). This bounds the central count by \(C r^{2d}A(r)^{2d}\). Since \(H_k/\sqrt{L_k}\to\infty\), the sparse index choice implies \(1+N_H(C_0r)\lesssim(\log\log(16+r))^\theta\). Multiplying yields the exponent \(3d+2\) and the iterated-logarithm power \(2d+(2d+1)\theta<2d+\delta\).

For the complementary lower estimate of these particular coordinates, split
\[
         \sum_k H_k\min(1,D/L_k^2)
\]
at \(L_k\asymp\sqrt D\). Both sides are geometric up to constants by (V3), giving \(O_B(\sqrt D/A(\sqrt D))\). The same estimate covers any one normal mark. The horizontal box with \(T=0\) is reachable on track zero at cost \(O(cr)\), by changing \(b\) before \(v\). The central box of side comparable to \(c^2r^2 A(r)^2\) and all tracks with \(H_{k_i}\le cr\) therefore remain in the required ball for sufficiently small fixed \(c\). [TU, Section 6](focus_torus_upper.md) gives at least one atom over each location. The bounded splitting offsets and fixed rescaling preserve the estimate, and the track counts with the two constant factors differ by at most a fixed additive constant. This verifies the order claimed at the origin, including the track factor.

In dimension four the ambient counting exponent is thus **14** in this placement in **15** Euclidean coordinates. The logarithmic factors are essential to the stated upper and lower comparison for these coordinates. The exponent statement means an infimum over uniform polynomial powers. The construction supplies neither an exact \(O(r^{14})\) bound nor a placement in fourteen dimensions.

## Review boundary

This review verifies the new deductions and the input statements they use from FS, FE, TE, FSI, CI, TUE and TU. It uses the analytic inverse construction of FSI and the generic metric input (MA3) of TE as antecedent theorems. It does not rederive those antecedents or the full stochastic reservoir construction of TU.
