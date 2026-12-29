# HA. Audit of the block theorem and simultaneous positive lifts

**Verdict.** The sufficient criterion [HB](hom_blocks.md) and its applications [HC and HC2](hom_casimir.md) pass the mathematical audit under the indicated reducing-space and complete-band assumptions. The changes to the recursive products and the growth argument do preserve uniformity at unbounded multiplicities. HB can be strengthened. Positivity of the reached heat kernel at \(t_0\) alone suffices for positive semidefinite steps at all \(t\ge t_0\). One can also obtain order-decreasing steps in the quadratic-form sense, an affine positive lift on compact parameter sets, and a smooth family on the ray if one gives up the uniform transition floor across compact intervals. The linear jump growth is optimal among models having the positive floor and nearest-neighbor properties of the construction. Sections 6–9 give these additions.

## 1. Block profiles and a simpler growth hypothesis

For a family of arrows closed under adjoint let \(D_x(k)\) be the space of maps out of \(H_x\) in (HB1), with targets in the whole orthogonal sum. Define
\[
         a(k)=\sup_x\max_{v\in H_x}\dim D_x(k)v.
\]
The following dimension comparison eliminates both the operator count and the separate valence hypothesis in HB:
\[
      a(k)\le \sup_x\dim D_x(k)\le a(k)+a(k)^2 .                 \tag{HA1}
\]
The one-step number of distinct nonzero target blocks is at most \(a(1)\). Indeed for any finite list of such blocks select one nonzero map per block. A vector outside the finite union of their kernels sees linearly independent images. This also works for all nonzero endpoints through \(k\). In particular a finite \(a(1)\) implies that only finitely many words need be considered for any given starting block and length.

For the second bound fix \(x\), write \(D=D_x(k)\) and take \(v\) maximizing \(s=\dim Dv\). If \(B\in D\) kills \(v\), then \(\operatorname{ran}B\subseteq Dv\). In fact append \(B(v+t u)/t\) to a list \(B_i(v+t u)\) where the \(B_i v\) are a basis of \(Dv\). Dependence for \(t\ne0\) passes to \(t=0\). The basis vectors \(B_i v\) can be chosen as actual path images, each in a single target block. Evaluating \(B^*\) on them determines \(B\), and for each one the space of possible values has dimension at most \(a(k)\) by reversing the paths. Thus the evaluation kernel has dimension at most \(s a(k)\), proving (HA1). This is the block version of the maximal evaluation argument of [O7](../dcet2/orders_growth.md). The maximum is over arbitrary vectors in a single block. A bound only for particular frame vectors has not been used in its place.

For HB3 the filtration projections are block diagonal because each path ends in a single block. For \(T:H_x\to H_y\) the inequality in one direction on shell indices follows by appending \(T\) and that in the other by appending \(T^*\) to the other filtration. The complement of the union of the reachable shells contributes zero to the difference of the weighted columns. Different reachable endpoints provide independent operators by orthogonality of their ranges. Reversal bounds the starts at each endpoint as well. This proves that only polynomially many terms through shell \(J\) occur on either side.

In HB's notation the same-shell term of \(E_T\) is zero. On an adjacent diagonal \(i=j\pm1\) the difference of weights is at most \(2a e^{-aj}\). Summing squared norms first on orthogonal shells and then over sources bounds its action by \(2a\|T\|\|Z_x u\|\). At the truncation boundary the cost is \(C(1+J)^C e^{-aJ}\|T\|\|u\|\), absorbed at \(J=\lceil a^{-2}\rceil\) using \(X_x\ge I\). To check the normalization, the exact identity is
\[
       X_y^2 T-T X_x^2=Z_y^* E_T-E_{T^*}^* Z_x .
\]
Multiply on the right by \(X_x^{-1}\) to obtain the Sylvester equation. The integral of \(\min(\|X_y\|,1/(eu))e^{-u}\) over \(u>0\) is \(O(1+\log\|X_y\|)\). This proves the required relative bound without an estimate depending on a matrix size. The block Schur estimate then uses the uniform input and output valences. One need not route along formal paths on a graph of polynomial growth to obtain these profiles.

## 2. Filtration, ordinary Gram and correction

The recursive \(F_k\)'s split by blocks, including when an eigenspace is divided into many blocks. The projections onto raw differences commute with scalar block multipliers. Adding every source block below the energy threshold and its descendants through \(k\) steps costs at most the prefix dimension times the supremum of \(\dim D_x(k)\). This is (HB5). Adjoint closure implies that the projected letters are exactly tridiagonal in the raw level, and no vector at level \(k\) has energy below \(Rk\). The operator \(V_s\) of HB3 can mix raw levels inside one block. It is \(V_s C_\alpha\), in this order, that has input in a uniformly short raw interval. The cubature is on its finite-dimensional image, which is smooth as it belongs to a finite sum of spectral blocks. Its rank is bounded by the dimension of its input. The number of such cubatures associated to each raw block piece is uniformly bounded by the incidences of the two profiles.

Take \(\delta\le1/2\) so that \(1/(1-\delta)\le1+2\delta\). The initial amplitudes \(\sqrt{1-\delta}\) and the corresponding inflated tuples produce ordinary Gram \((1-\delta)I\) and the stated weighted Gram. For the rotation parameters \(u_j=\cos b_j,\ v_j=\sin b_j\), the deviation of the target factor from one is
\[
                   \frac{1-\cos(b_j-b_k)}{v_jv_k}.
\]
Only neighboring levels of \(A_p\) matter here, and the denominator is bounded below. The diagonal averaging by the \(C_\alpha\) contracts the HB3 error in norm. Its support in the level variable has width at most \(2N\) on either side. Thus the residual of each letter has at most \((4N+1)\Delta\) incident pairs per level-block space. The desired norm bound is achievable since \(O(N^{-2})\) is smaller than a prescribed fixed multiple of \(1/(4N+1)\) for large \(N\), and only then does one choose \(\eta\) small.

The off-diagonal residual on two subspaces is the symmetric block with off-diagonal entries \(T,T^*\), of norm \(\|T\|\), and can be corrected by its full orthonormal eigenbasis. Including the zero-eigenvalue directions makes the ordinary expenditure a scalar times the identity on those two spaces. The total is at most \(\delta I/8\), so after right multiplication by \(V_0\) and adjoining the head the diagonal slack is at least \((7\delta/8)\sin^2\vartheta\). A pair of levels differing by \(2N\) need only have ratio at most \(1+2N\). These initial rows have diagonal total ordinary Gram and need no reserved off-diagonal filling at that greater ratio. Only the network rows introduced later need the ratio-four restriction. The number of separated seeds for each initial row is bounded independently of \(R\), even when a block has very high multiplicity.

## 3. The local recursive network at a fixed source

The input modification to [O6](../dcet2/orders_network.md) is legitimate. Scale the physical letters, leaving the formal identity unscaled. For each fixed length budget and source, choose a basis from actual nonempty words maximizing the absolute determinant in coordinates on their span. A nonempty word has expansion coefficients bounded by one by column replacement. Retain the empty product as formally independent even if a nonempty word acts as the identity on the given block. Every terminal operator is one actual word, since a child terminates in one word and so does the completed expansion stored by its parent. At any boundary the determinant estimate therefore acts on a single word. The products of absolute sums from simultaneous unfinished expansions grow by at most \(\prod_h (2L_h)^C\), a fixed power of \(L\) since the logarithms double.

Because output blocks are orthogonal, the expansion of a nonzero old product on \(H_x\to H_y\) uses only basis words with this same target \(y\). Partial sums of its expansion retain that target. The next child can therefore run on \(H_y\), even while the old product is being split. Before the old labels are erased the full new basis number is already available. Either label then determines \(y\) given \(x\). The child acts on the left of each partial sum. A product that vanishes upon composition can retain its nominal terminal block until the next expansion, when its expansion may be omitted. No missing term arises from such an omission. The directions with all identity letters have a unique empty terminal code. They are needed to descend to the raw Riesz rows.

For the outer split the state value must be \(C_t\Pi_I v\), with the input restriction before applying \(C_t\). The last split transfers the raw scalar onto the edge and leaves \(C_t e_j\) alone. The new raw index specifies the same initial block of this network through all remaining erasures. Thus the current target block really is known at each vertex without recoding its path history. In particular the directed factor at a vertex with current block \(y\) is \(D_L^{-1}\exp(-(s-s_0)\lambda_y)\). Its exponent uses the current block, not the original one.

For a large starting level \(k\), a preceding terminal word on a level \(k_j\) vector has support in \([k_j-L,k_j+L]\), and \(L\le2k_j^{1/4}\) when \(k_j=k+O(k^{1/4})\). This proves the asserted induction on starts. During the next split all intermediate levels lie in \(k+O(k^{1/4})\) since each raw shift is at most one. On the resulting interval each nonempty scaled letter costs at most \(C\exp(s_0 R L^3/20-s_0 R k/2)\), which is at most \(\exp(-s_0 R k/4)\) after raising the fixed threshold. This absorbs the polynomial coefficient sum. The identity term alone has norm at most one. Consequently no division by an arbitrarily small starting coordinate is needed. Direct expansions in the bounded initial range involve only boundedly many raw levels of polynomial total dimension in \(R\). There the high heat already costs \(\exp(-s_0 R)\).


## 4. Growth, copies and the stochastic step

Here are my checks on the uniform ball bound. Count every state at one tick by the live code. Its selected operators may depend on the source, but the code also specifies that source until the old label can be dropped, when the new selected label already does. All event schedules can use the same padded lengths since the polynomial bounds are uniform. For an undirected walk of length \(r\) internal to one stage the possible ticks lie in one interval of length \(2r+1\). Among the child lengths \(\ell\) with \(\ell^{3/5}>8r\), all nonbase event ticks are divisible by the smallest of the associated powers of two. This power exceeds \(2r+1\), and different levels use distinct exact valuations. Thus there is at most one such event in total. Among the remaining levels the largest enclosing parent length \(P\) is \(O((1+r)^{10/3})\) up to the fixed base. Unless it is the whole network the next level gives \(P^{3/5}>8r\). Only boundedly many such blocks meet the time window. The digits surviving from any of them are counted by its live or terminal digit budget \(O(\log(2P))\). A death of a digit at those levels acts only on a digit born inside the same parent. This proves the \(O(\log(2+r))\) unfrozen digit bound, and the two outer tags contribute only a polynomial factor in \(R\).

Long-stage junctions do not allow arbitrary forgotten-code switches. Near a raw junction, the final window retains the same new raw index \(j\) and has erased the preceding start code, whereas the initial window of an outgoing stage freezes its whole start code. An excursion into it therefore returns to precisely the same boundary state. The possible preceding lengths lie in a fixed interval of powers of \(k_j\) and \(\log L_h\) doubles, so the number of lengths is bounded. Only the unique empty terminal label joins different incoming lengths, and a visit to a different length can be replaced by a stationary visit to that empty label. Counts reduce to terminal windows and then the attached initial windows. Seed junctions allow only sibling changes. Short stages have \(k\le C(1+r)^{40/3}\) up to a fixed threshold, by \(L>k^{1/8}\). Their total count is polynomial in \(R,1+r\), so considering the last short vertex and its neighbors suffices. This verifies (HB8) at arbitrary centers.

The assignment of scales after erasure is well-defined even when two states merged from starts of different levels. The new selected raw label is then fixed. Each network row contributes to the absolute row sums of the ordinary Gram at most \(\gamma^2\|u\|_1^2\) per tuple, polynomial before the factor \(\gamma^2\). Summing degree by degree and taking the exponent in \(\gamma\) sufficiently large gives the claimed arbitrarily small loss. The weighted Grams cancel by opposite signs. Off-diagonal defects can occur only **inside one block**, since every network direction is supported in a single block. In particular it is harmless to restrict off-diagonal filling rows to pairs in the same block. The unrestricted pair convention of HB simply uses zero on the extra places.

For [O2](../dcet2/orders_routing.md) the row of \(G_s\) attached to \(q\) is
\[
                      (T_sq,(A_p T_sq)_p,E_0^*T_sq).
\]
Here a row is identified with its representing vector. The first two groups can be expanded on the network with the scalar factors of Section 3, and the last is direct because raw levels are preserved by the heats. For the first head summand \(D_p\) is a true matrix. Its \(F\)-row is still confined to the bounded head and can be expanded directly. The second head summand gives the independent \(bI\) directions. Together with zero and positive tuples at the distinguished raw indices these form a Riesz basis with uniform bounds. The initial directions need their arbitrary tuples resolved into the fixed zero and positive list at the seed split. All subsequent identity edges can retain the chosen fixed tuple. In particular very small cubature or filling amplitudes are never inverted. The symmetric compatibility is \(F^*G_s=B^*T_s B\). The reflected two-grid construction of O2 and its terminal charge resolution use only this compatibility and the fixed trees. They apply independently to each parameter on the same copies.

The address lemma in [O7, Section 6](../dcet2/orders_growth.md) applies to the all-center count and the through-scale count. In its use of [P](../dcet2/placement.md), a bottom scale \(2^{C_5\log_2(2R)}\) absorbs the factor polynomial in \(R\) by taking the placement dimension strictly above the radius exponent. The floor map before injective expansion has uniform displacement and polynomial occupancy in \(R\). The private paths to the auxiliary orthant give addresses \(O(k^{1/100})\). Every comparable level along the two trees has radius at least \(c C_2 k^{1/20}\), so (O2.1) follows. At a scale switch the change in \(k^{1/20}\) is bounded since the change in \(k\) is \(O(k^{1/4})\). A parent of several siblings uses their smallest radius, so its outgoing terms have bounded drops. The directed factors supply \(\exp(-cR k^{3/8})\), while the cost of the two identity trees is at most \(\exp(C k^{1/4}\log(2Rk))\). Thus both absolute summability and exponential norm smallness in \(R\) follow.

In [O1](../dcet2/orders_replication.md) the compression of the copy space preserves the constant-copy vectors and all required \(D_p Q\) columns because ordinary \(D_p\)'s are scalar and the head has one common copy partition. Conditional means are averaged over the cells of each quotient address with the prescribed head mass \(d_0\). On a low input the normalized extra coefficient of multiplication is \(\sqrt{\nu_y}Jc_{pi}\) at the head. On a high input the low coefficient before propagation at that head is \(d_0^{-1}\langle h_{pi},v\rangle\). The averaging cancels precisely the factor \(d_0^{-1}\). On the extra channels the needed identity is \(S_s D_p Q=QT_s A_p\). This checks the propagated multiplication even on all high inputs. All conditional variables are fixed independently of the time. For the head the truncation of [D, Section 3](../equivalence_20261227b/degree.md) uses only polynomial dimension and the \(L^2\) norms of the participating smooth functions. The head need not have an energy upper bound. For the ordinary cells the low labels depend just on the same cubature and fixed noise. The varying convex combinations change only the extra labels. Hence the observed functions have finite image. A lower bound on the reached density and the summable absolute heat expansion are sufficient for the low term in (D23). The high term there is uniformly bounded by \(C R^C e^{-cR}\) since every allowed symmetric mean entry has a polynomial lower bound. The absolute spectral bound on the complement survives squaring and the integer powers used in HB. This verifies the stated stochastic step, exact cutoff and all mixed words.

## 5. Checking HC and HC2

The invariant probability on \(G/H\) is fixed by the subgroup actions. Their quadratic Casimirs are symmetric on the finite smooth sums. The equality with the actual Laplacian makes the smooth density of the invariant probability against the metric volume harmonic and hence constant. An isotypic projection for a larger group commutes with every element of a smaller one and therefore with each of its isotypic projections. Thus joint decomposition along the chain is legitimate and takes place in finite-dimensional initial isotypes. The finite band is a finite sum of joint blocks, so its full \(G\)-span is finite dimensional. Tensoring with this span gives uniformly bounded offsets by the two dominance inequalities, including the separately additive central weights. This argument needs neither a bound on internal multiplicities nor simple energy.

For another reference on the separating central operators see [the Harish-Chandra theorem, Theorem 14.1(ii), (iii) and (v)](https://ocw.mit.edu/courses/18-757-representations-of-lie-groups-fall-2023/mit18_757_f23_lec14.pdf#page=1). The shift by \(\rho\) puts different dominant semisimple weights in distinct regular orbits. Together with the central torus, the finite family of separating operators used in HC suffices. A generic complex linear combination is injective on the countable list of joint labels. Interpolation is needed only on the bounded list of possible complex targets out of one real grouped source. The interpolating polynomial can be chosen once for that edge regardless of the input vector. Its scalar coefficients need not be bounded. Since intervening differential words are applied on finite smooth sums, no common domain problem enters. Moving the fields right differentiates only members of the finite \(G\)-span. Reordering the finite Lie algebra basis lowers length in each commutator remainder. This proves precisely the uniform path-operator count claimed in HC. The lower bound uses [NH](../dimensions_20261227/duality_max_multiplicities.md) on the effective evaluation quotient for a normal metric. It need not apply to the more general chain of HC2.


## 6. A common positive lift of independently varying block multipliers

The following generalization uses just the checked interfaces of HB. In particular it removes the half-time positivity condition.

**Theorem HA2.** Retain the smooth reducing space and block decomposition of HB, with \(a(k)\) in (HA1) polynomial. Choose \(s>0\), \(C_0\ge1\), \(\beta_*>0\) and \(c_*>0\). Let \(0\) label the constant block. Consider **all** real multiplier sequences \(b=(b_x)\) satisfying the following conditions.
\[
 \begin{split}
 b_0&=1,\qquad 0\le b_x\le \min(1,C_0 e^{-2s\lambda_x}),\\
 K_b&=\sum_x b_x\Pi_x,\qquad
        K_b(z,z')\ge c_* \quad(z,z'\in M).
 \end{split}                                                    \tag{HA2}
\]
The displayed kernel is that of the extension by zero on \(\mathcal H^\perp\). For each sequence to be used with a cutoff, suppose \(\beta_b\ge\beta_*\) and the spectral projection in \(\mathcal H\) for \([\beta_b,1]\) is precisely the prescribed band. A single model on a full lattice of some finite dimension, with one law, one unital isometry \(U\), finite-image letters, common bounded jumps and a positive floor on all allowed probabilities, works for the entire family. The operators \(P_b\) are reversible positive semidefinite stochastic steps with the required complete cutoffs. They satisfy
\[
 P_bU=UK_b,\qquad P_b M_{Uf_p}U=UK_b M_{f_p}|_{\mathcal H},\qquad
                  U^*M_{Uf_p}U=M_{f_p}|_{\mathcal H}.
                                                                  \tag{HA3}
\]
In addition \(b\mapsto P_b\) is linear on the weighted sequence space in which \(\sup_x |b_x|e^{2s\lambda_x}<\infty\), after removal of the normalizing and positivity constraints on the inputs. In the variables \(m_x=e^{2s\lambda_x}b_x\) it is a normal completely positive linear map from \(\ell^\infty(X)\) into bounded operators on the common stationary Hilbert space. Here complete positivity concerns the **operator order**. Stochasticity and entrywise nonnegativity are asserted on (HA2). The lift need not be multiplicative or have commuting images.

**Proof.** Take the working parameter of the high network to be \(s\), regardless of the reached kernel at this time. Use a basis adapted to the blocks, including on the measured band. An orthogonal change of observed eigenletters inside each repeated energy has no effect on the union of allowed edges or on the path spans. In choosing the constants in [D §§2–3](../equivalence_20261227b/degree.md) use the lower bound \(c_*\), the summable majorant \(C_0 e^{-2s\lambda_i}\|\phi_i\|_\infty^2\) and the cutoff lower bound \(\beta_*\). None of the conditional moment choices depend on the particular sequence \(b\). Choose \(R\) large with all the conclusions in HB for the signed step parameter \(s\).

For each high block \(x\), take
\[
           T^{[x]}=e^{-s\lambda_x}\Pi_x,\qquad
           G^{[x]}=QT^{[x]}B,\qquad B=Q^*F
\]
using HB's notation for the column operator \(B\). In HB's directed expressions for time \(s\), retain precisely the contributions of the current input block \(x\) to the row vector acted on by \(T_s\). Each network vertex is in a single such block. For initial or filling directions act separately on their seeds and retain the seeds in block \(x\). At a head use the raw block decomposition before the direct expansions. Every directed summand thus belongs to precisely one block after splitting. The total count at a scale over **all** \(x\) still obeys the same polynomial estimate. For each \(x\), \(F^*G^{[x]}=B^*T^{[x]}B\) is symmetric.

Apply O2 separately to these targets using the same geometry, copies and identity trees. In the proof of O2 each original directed term contributes an absolutely bounded amount to the sum of absolute entries of the final matrix, including its terminal corrections estimated before summing charges. In particular summing the estimates over \(x\) charges each directed term only once. By (HB9) the series converges with exponentially small bound. The common head compression preserves operator norms. Calling the resulting symmetric matrices \(S_x\), and continuing to use \(Q,D_p,J\) for the final copied data, we get
\[
 \begin{split}
    S_x Q &=Q T^{[x]},\qquad S_x J=QT^{[x]}E_0,\qquad
                  S_xD_pQ=QT^{[x]}A_p,\\
             &\hspace{15mm}\sum_{x\ {\rm high}}\|S_x\|\le e^{-cR}.
 \end{split}                                                       \tag{HA4}
\]
Every \(S_x\) has a fixed common displacement bound. No quotient by a small heat multiplier was needed to obtain this estimate.

Use the high matrix
\[
            Z_b=\sum_{x\ {\rm high}}m_x S_x^2 .
\]
It has twice the uniform displacement at most, is positive semidefinite for nonnegative \(m\), and has norm at most \(C_0e^{-2cR}\) on the specified family. By applying \(S_x Q=QT^{[x]}\) after each identity in (HA4), and using \(\Pi_x^2=\Pi_x\), one gets
\[
      Z_b[Q,J,(D_pQ)_p]=Q K_b|_H[I,E_0,(A_p)_p].
\]
The square occurs **before** the copy-space compression of O1. An arbitrary compression of \(S_x\) need not have square equal to the compression of \(S_x^2\). The copied columns that O1 needs are constant in the added copy space and therefore pass these directed equations through its compression.

Take the fixed quotient motion \(D\) of O1 with \(9\xi<\beta_*\), enlarging the allowed displacements to contain the support of every \(Z_b\). The motion on conditional means is \(b_0D\), on a low channel in \(H_x\) it is \(b_xD\), on normalized high coefficients the O1 compression of \(Z_b\) is used, and the remainder is zero. The low error in the density estimate is bounded by
\[
  12\epsilon C_0\sum_i e^{-2s\lambda_i}\|\phi_i\|_\infty^2
       + C_0\sum_{\lambda_i\ge R} e^{-2s\lambda_i}\|\phi_i\|_\infty^2.
\]
This can be made less than \(c_*/2\) by the initial choice of \(\epsilon\) and then \(R\). The high correction divided by the symmetric quotient entry is \(O(R^C e^{-2cR})<c_*/4\). Thus all allowed pairs have a common positive floor. The unit is fixed, all channels are positive semidefinite, and the complementary spectrum lies strictly below \(\beta_b\) for each designated input by the uniform quotient and high bounds and the exact low cutoff. The same conditional identities as in Section 4 prove (HA3). Each nonempty mixed gap therefore gives the correct records by induction. The linear extension is a sum of coordinate evaluations of \(m\) times positive semidefinite operators. The finitely many low terms and absolute convergence in operator norm of the high coefficient series imply normality. Applying the same formula to a positive matrix of input sequences gives a sum of tensor products of positive operators, proving complete positivity. \(\square\)

In particular if the reduced heat kernel at \(t_0\) has a positive minimum, take \(s=t_0/4\) and \(b_x=e^{-t\lambda_x}\) for \(t\in[t_0,T]\), with \(\beta_*=e^{-T\Lambda}\). All these steps are positive semidefinite. No positivity at \(t_0/2\) has been required. The model can be chosen simultaneously for any compact family of other positive block multipliers obeying (HA2) with the same constants.

**Independent variations.** For the heat at a single \(t_0\), independent sufficiently small relative perturbations in *all* high blocks \(\lambda_x>\Lambda\) preserve the hypotheses, leaving the observed band and the unit unchanged. Indeed the kernel change is bounded by the perturbation size times \(\sum_{\lambda_i>\Lambda}e^{-t_0\lambda_i}\|\phi_i\|_\infty^2\), and the next distinct reached energy gives a fixed cutoff margin. Thus the conclusion is not limited to a one-parameter heat curve. The same statement holds uniformly on a compact positive interval with the initial positive kernel assumption.


## 7. Decreasing positive steps and smooth dependence

**Theorem HA3.** Under HB with kernel positivity at the *given* \(t_0\), one common full-lattice construction on the whole ray has \(P_{t'}\preceq P_t\) for \(t'\ge t\), in addition to all the stated HB conclusions. On any prescribed bounded initial interval the family may be chosen completely monotone in quadratic-form order. Alternatively for the whole ray one can retain the order inequality, all exact identities and \(O(1+t)\) jumps, and arrange \(C^\infty\) dependence in operator norm at the expense of the uniform floor over compact intervals. At each individual time this smooth version still has a positive floor on its nonzero transitions.

**Proof.** Fix any \(T>t_0\). Use HA2 for the high coefficients \(m_x(t)=e^{-(t-2s)\lambda_x}\) with \(2s<t_0\). Choose the quotient \(D\) with
\(\theta=\|D|_{\mathbf1^\perp}\|<e^{-T\Lambda}/4\). Put \(D_t=D\) through \(T\). Beyond \(T\) use
\[
  w(t)=e^{-\Lambda(t-T)},\qquad
  N(t)=\max\left(1,\left\lceil\frac{\Lambda t+\log4}{-\log\theta}\right\rceil\right),
  \qquad D_t=w(t)D+(1-w(t))D^{N(t)} .
\]
If \(\theta=0\), use \(N=1\). Then \(D_t\) decreases in quadratic-form order, because on each spectral value in \([0,1]\) both the weight of the larger term and the smaller term decrease. Its norm off constants for \(t>T\) is less than \(e^{-t\Lambda}/2\). It still averages each quotient fiber before moving. In particular the conditional low coefficient formula on a high input is unchanged.

Use \(D_t\) and \(e^{-t\lambda_i}D_t\) on the mean and low channels respectively. Use the O1 compression of \(\sum_{x\ {\rm high}} m_x(t) S_x^2\) on the high channels, with no change to its support bound, and zero on the remainder. Each channel decreases in operator order, so the same holds for \(P_t\). On \([t_0,T]\) the motion on the quotient can in fact stay fixed on a neighborhood of the interval by choosing the parameter \(T\) slightly larger at the outset. The whole step there is a sum of positive operator coefficients times exponentials, including constants. Termwise differentiation in norm is valid to all orders since \(t_0>2s\) and \(\sum_x\|S_x\|^2<\infty\). Hence \((-1)^j\partial_t^j P_t\succeq0\) there.

The high correction for \(t>T\), compared with the symmetric mean entry on its support, has the extra factor at most
\[
                 e^{-R(t-t_0)}\, w(t)^{-1}\le1
\]
relative to the estimate at \(t_0\), since \(R>\Lambda\). The high complementary norm satisfies the same comparison with \(e^{-t\Lambda}\). Off the support of the original \(D\), all new entries have no high correction. The low approximation uses the same lower bound \(c_*\) at all times. Thus positivity and the cutoff pass to the entire ray. On compact intervals only bounded powers of \(D\) occur, and every strictly positive transition of a fixed power has a lower bound given by the corresponding power of the original floor. A point in the support outside that of \(D\) requires \(N(t)\ge2\). The strict initial choice of \(\theta\) keeps these times a fixed distance beyond \(T\), so the weight \(1-w(t)\) there stays bounded below as well. This verifies the compact floor property and \(O(1+t)\) jumps, without using powers of the whole atomic step.

For smooth dependence, use \(w(t)=\exp(-\Lambda h(t-T))\), where \(h\) is smooth, nondecreasing, zero through zero, has derivative at most one and agrees with \(x-c\) for \(x\ge1\), where \(0<c<1\). This can be obtained by integrating a smooth increasing cutoff from zero to one. Then
\(e^{-\Lambda(t-T)}\le w(t)\le e^\Lambda e^{-\Lambda(t-T)}\)
for \(t>T\). Choose \(\theta< e^{-\Lambda(T+1)}/4\). In the second summand replace the integer power by a convex interpolation of \(D^j,D^{j+1}\) when
\[
     j\le 1+(\Lambda t+\log 4)/(-\log\theta)<j+1.
\]
Use the value of a smooth increasing function on the fractional part which is zero and one respectively at the endpoints and flat there to every positive order. The smaller exponent \(j\) always suffices for the norm estimate. The resulting operators decrease by spectral calculus, have finite propagation \(O(1+t)\) and depend smoothly in norm. The original support domination still holds. At each individual time one has only finitely many fixed powers, each active with a fixed positive coefficient, so a floor exists at that time. This proves HA3. \(\square\)

In the compact-interval part the complete monotonicity can hold together with the floor and the jump bound on a prescribed interval of arbitrary length. The *choice* of model may depend on the interval.

## 8. Two sharp limitations on time regularity

Take any common model on infinitely many positive-mass sites in a separated finite-dimensional placement, with all \(t\ge t_0\) listed. Assume the upper spectral bound on the complement of the constant is \(\le e^{-\lambda_*t}\) for some \(\lambda_*>0\), as follows from a nonconstant complete band. Suppose the jump bound is finite at each \(t\). Then neither of the following is possible.

* All scalar entries are continuous on the ray and there is a positive floor on nonzero transitions on each compact subinterval.
* All scalar entries are real analytic on the open ray, even without a uniform support bound on compact subintervals.

For the first assertion each support indicator is locally constant by the floor, hence constant on the ray. This would give a single jump bound at all times. For the second assertion the closed sets on which all jumps have length at most \(j\), \(j\) a positive integer, cover any nondegenerate compact subinterval inside the open ray. One has interior by the Baire theorem. Analytic continuation then makes every entry of greater displacement vanish throughout the open ray. Both conclusions contradict [DL](../dcet2/review_dimension.md), whose distance argument only uses this upper bound and nonnegative entries. In the all-order framework infinite support itself follows from cyclicity of all powers of any nonconstant continuous observed function on a connected source.

There is also a quantitative obstruction to an exact semigroup law even when the time range is compact but contains arbitrarily deep subdivisions of a given positive time. On a true global semigroup of positive semidefinite steps with the same spectral gap and positive holding in each root, the root support must stay inside the original support along all powers up to its subdivision order. Since the root is connected by the gap, arbitrarily deep subdivisions force the fixed step to have arbitrarily many neighbors on an infinite state space. More simply, for any single \(t\) admitting \(P_t=P_{t/j}^{\,j}\), the support row at each site contains the entire \(j\)-ball of the root. Such a ball contains at least \(j+1\) sites by connectedness, local finiteness and infinite support. Thus a bounded-jump \(P_t\) excludes arbitrarily large \(j\). Positive semidefinite stochastic steps on positive masses have positive diagonals, by Cauchy–Schwarz and the row sums. This last observation concerns lists accumulating at zero, outside the fixed compact positive intervals of HB.

## 9. Sharp jump growth with a reference floor

Suppose a common family of reversible stochastic steps has positive masses and the same upper spectral bound off constants \(\beta_t=e^{-\lambda_*t}\). A reference graph on the sites may be defined by one reversible step or a fixed finite union. Require a common positive lower bound \(p\in(0,1)\) on all its positive transitions, with no lower bound on the other steps. Then
\[
           \pi_y\ge \pi_o\,p^r\qquad (y\in B_r^{\rm ref}(o))
\]
by detailed balance. Let \(J(t)\) denote the supremal displacement of a positive \(t\)-step. For any \(0<c<\lambda_*/|\log p|\) and all sufficiently large \(t\),
\[
         2J(t)\ \ge\
             \operatorname{diam}_{\rm Eucl}
                       B_{\lfloor ct\rfloor}^{\rm ref}(o).          \tag{HA5}
\]
Indeed for two sites \(y,z\) farther than \(2J(t)\), (DL1) implies \(2\le\beta_t(1/\pi_y+1/\pi_z)\). Within that reference ball the right side tends uniformly to zero. When the comparison step is also positive semidefinite, the factor two in (HA5) may be replaced by one. In symmetric counting coordinates the difference from the stationary rank-one projection has norm at most \(\beta_t\), and the stationary entry \(\sqrt{\pi_y\pi_z}\) exceeds \(\beta_t\) throughout the ball for large \(t\).

In particular for a full \(a\mathbb Z^n\) model with one reference step uniformly positive on all nearest-neighbor pairs, \(J(t)\gtrsim t\). Thus HA3 and HB have sharp linear growth in this class. Without the nearest-neighbor requirement, at every all-order reference step satisfying the floor, the independent-letter count of [CG](../dimensions_20261227/curvature_growth.md) and Euclidean packing imply \(J(t)\gtrsim t^{e/n}\) whenever \(e\) original letters are algebraically independent. This weaker conclusion uses only the original observation law, the reference floor and the placement dimension. It does not assume any regular lower bound on the sizes of Euclidean holes.
