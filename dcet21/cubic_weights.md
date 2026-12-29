# CW. Pair weights alone for the two-list construction

## 1. A counting test at every finite rank

Let \(V\) be the complete nonconstant heat band of a smooth closed connected manifold and \(f_p\) its centered real orthonormal eigenbasis. For every active energy \(\mu>\Lambda\) put
\[
                        w_\mu^2=\sum_{p,l}\|\Pi_\mu(f_pf_l)\|^2 .
\]
The active space is \(\mathcal P=\bigoplus_\mu\operatorname{span}\{\Pi_\mu(uv):u,v\in V\}\), with the lower energies included when speaking of the whole space. The weights are intrinsic to four observations. Fix a finite list of positive times of rank \(r\ge2\).

**Theorem CW.** Suppose
\[
           \#\{\mu:1+\mu\le T,\ w_\mu>e^{-T}\}\le C(1+T)
                                      \qquad(T\ge1).              \tag{CW1}
\]
Then \(r+1\) coordinates suffice through five for a scalar nonconstant probe. The same conclusion holds for any finite observed multiplicity under any one of the following assumptions.

1. The conditional law of [CL](cubic_law.md) applies at the half-generators of the time list, for instance under its independence hypothesis, the completeness criterion of [CE](cubic_dual.md) or the compatible relations of [CA](audit_cl.md).
2. Along some unbounded sequence of low cutoffs, the cross block of every centered multiplier on the active high space, between the two lists in Section 2 below, has operator norm tending to zero.
3. One has \(\mathcal D_1(w)\), meaning \(\#\{\mu:w_\mu>e^{-T}\}\le C(1+T)\) with no energy restriction.

The comparisons have the whole required cutoffs at every step, fixed positive spacing, bounded jumps on the full lattice, one stationary probability with positive masses, reversible positive semidefinite steps, finite observed label images, all loops and nearest neighbors and a uniform positive floor on nonzero entries. The steps commute on the full discrete space in the scalar case and under hypotheses 2 or 3. The argument works in every fixed smooth dimension.

The point of (CW1) is that the much larger list of weights of all observed-by-low products is absent. Compare [SP and SPm](../equivalence_20261227b/focus_rank_upper_split.md), where the count concerned those products through the growing low cutoff \(R\), with a polynomial allowance in \(R\). For the observed products alone, any such polynomial allowance on an unbounded sequence is equivalent to (CW1), by taking a single successful cutoff and including the finite initial part. Under hypothesis 3 no fifth compression test is needed to get the upper bound from the pair weights.

## 2. Proof

Use the low and primary prescriptions of FE as invoked by [SP Section 3](../equivalence_20261227b/focus_rank_upper_split.md). For case 1 use CL Section 7 in place of the ordinary completion. In every case take a basis adapted to \(\mathcal P\), retain every smooth low eigenfunction with \(1+\lambda<R\), and only active high spaces at \(1+\mu\ge R\). As in SP, inactive low inputs require no secondary moments and use unmodified primary entries. Write \(z_{pi}\) for the prescribed vectors from FE7 for active low inputs. They satisfy
\[
     \max_{p,i} \|z_{pi}\|=O_N(R^{-N})\quad(N>0),\qquad
           \|P_\mu z_{pi}\|\le w_\mu\quad(i\ \text{observed}).      \tag{CW2}
\]
Here \(P_\mu\) is the projection to the active energy block. The first bound uses the rapid smooth tails on fixed observed pairs, and for the remaining columns their exact cancellation at the first high shell followed by the separated-energy commutator estimate of [CE5 Section 2](cubic_early.md). The second uses \(z_{pi}=V_0\Pi_H(f_pf_i)\) with \(V_0\) the sine mask.

Partition the high energies into two lists, assigning the entire active space of each energy to its list:
\[
     \mathcal I_1=\{\mu:w_\mu>e^{-(1+\mu)}\},\qquad
     \mathcal I_2=\{\mu:w_\mu\le e^{-(1+\mu)}\}.
\]
Under hypothesis 3 use only the second list, putting every high energy there. By (CW1) the first list has count \(O(1+T)\) through shifted energy \(T\). The second has exponential rearranged decay, since \(w_\mu>e^{-T}\) there requires \(1+\mu<T\). This includes multiplicities on increasing constants because the active dimensions are at most \(\dim\operatorname{Sym}^2 V\).

Order the first list by energy and the second alternately by energy and decreasing weight as in SP3. For \(h=\max(1,\lceil d/2\rceil)\), the \(j\)-th basis coordinate in the first list has energy \(\ge c(R+j)\), and in the second list \(\ge c(R+j^{1/h})\) by Weyl's upper bound. For observed \(i\), restriction of \(z_{pi}\) to the tail on the second list after index \(j\) has norm \(O_N(R^{-N}e^{-cj})\) by (CW2) and the geometric mean with the full norm. No such claim is needed for unobserved \(i\).

Let \(q\) be the number of prescribed columns, enlarged to cover the two terminal seed lists below. It is polynomial in \(R\). Use \(r\) path directions on each input as in SP Sections 3–4, with a common length \(l_j=C_1 j+C_2(q+1)\). For the first list use
\[
              p_v=\epsilon P_R^{-1/2}e^{-\alpha v/P_R}
                              \quad(v\ge1),\qquad p_0=1 ,
\]
where \(P_R\ge q+1\) is polynomial. For the second list use
\[
              p_v=\epsilon e^{-\alpha v^{1/h}}\quad(v\ge1),
                              \qquad p_0=1.
\]
These profiles are on separate path systems. The recurrence estimate of [FMU Section 2](../equivalence_20261227b/five_mixed_upper.md) applies in any fixed dimension, since \(l_j^{1/h}\le C(R+j^{1/h})\) here by the low count \(q=O((1+R)^{d/2})\). The first list uses \(l_j/P_R\le C(1+j)\). Choose the length constants from the prefix requirements, then small \(\alpha\), then small \(\epsilon\). The terminal normalization \(F\) is an invertible diagonal contraction arbitrarily close to the identity. The path estimates and all small high motion norms are uniform at sufficiently large \(R\).

Use the terminal isometry \(O\) on the high inputs, so that the terminal part of the counted isometry \(Q\) is exactly \(O F\). For the scalar case take the paired contractions in SP-L. For case 2 take the small-cross prescription in SPm. For case 3 the single-list positive effects of FMU suffice. In case 1 take the weighted two-list realization of CLS, which allows arbitrary cross contractions and the modified primary target. In all cases \(O\) is a direct sum on the two lists, with the corresponding rows housed together if needed. Keep all two-by-two multiplier blocks local in those cells, without changing the underlying terminal isometry. They admit the required simultaneous effects by the cited constructions.

In each of these choices take coordinates adapted to the following prescribed seeds on the individual lists before taking images of the successive basis vectors:
\[
        F z_{pi}\quad (i\ \text{observed}),\qquad
        F^{-1} z_{pi}\quad(i\ \text{active unobserved}).
\]
There are only \(O(q)\) seeds. The support of their images is confined to \(Cq\) rows and column \(j\) is supported in \(C(q+j)\) rows by the successive-span argument. The constants do not depend on the seed entries or the diagonal factors. Thus the path lengths could be fixed before \(F\) was determined.

## 3. The asymmetric choice of the two product tests

In the normalized slot coordinates prescribe
\[
           d_{pi}=
             \begin{cases}
                 Qz_{pi} & i\ \text{observed},\\
                 J_{\rm term} O F^{-1} z_{pi}
                              &i\ \text{active unobserved},\\
                 0&i\ \text{inactive},
             \end{cases}                                         \tag{CW3}
\]
where \(J_{\rm term}\) includes the terminal coordinates in all slots. The exact compression is
\[
                 Q^*J_{\rm term} O F^{-1}
                          =F O^* O F^{-1}=I .
\]
Thus \(Q^*d_{pi}=z_{pi}\) on every required input. For the observed pair, \(d_{pi}=Qz_{pi}\) is the stronger identity needed to propagate its product. For all other required inputs (CW3) costs only the terminal seed prefix and its norm is rapidly small by (CW2).

The observed columns have exactly the two localization estimates of SP4. On the first list the leading profile part is supported through row \(Cq+v\) by the seed prefix and the adjacent rotations at maximum depth \(v\). Its profile decays as \(e^{-\alpha v/P_R}\). The path error decays exponentially in \(R+j/P_R\), and \(u,v\le C(q+j)\) on any contribution at row \(u\) from input \(j\). On the second list the tail of the observed input decays exponentially in \(j\), so this same bound on the contributing indices suffices for every slot. Group raw rows and the \(r\) path coordinates in cubes of side a sufficiently large multiple of \(P_R\). Place the grouped addresses away from the root as in SP. The coefficient norms divided by square roots of cell masses are \(O_N(R^{-N})\) for all \(N\), by the exponential estimates for observed columns, the bounded number of cells for unobserved seeds, and polynomial slot and seed counts. The motions have bounded displacement on the same lattice and exponentially small norms. In particular the hypotheses of the ordinary FE conditional law or of CL are met, with (CW3) in place of the stronger choice on unobserved low inputs.

Finally the fifth moment uses exactly the compression on the active pair space, by two propagated halves and the central insertion. It uses the stronger propagated identity solely on products of observed letters. This is why no tail assumption on unobserved columns remains. In the ordinary cases take the commuting positive generator steps and their integral products. In case 1 the half-generator construction and adjoint products of CL give positive semidefinite steps with the same full cutoffs. This proves CW. \(\square\)

For dense examples such as the 17-mode cutoff in [U4+](../dcet2/upper_four.md), the individual observed pairs already violate (CW1). The theorem neither asserts cubic feasibility there nor turns the sufficient joint count into a necessary condition.
