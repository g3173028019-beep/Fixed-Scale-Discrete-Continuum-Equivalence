# A scalar waiting test and stable recovery of gradient coordinates

The first result reduces the size of the finite hierarchy for exact placement. The second concerns precision at a single fixed heat step. It complements the [Taylor expansion argument](single-step.md) when the observed gradient algebra sees more dimensions than the observed letters alone.

## 1. A pair-state recursion for the scalar test

**Lemma JG.** In [Theorem 16](finite-test.md) one may keep only waiting rows \(k=0,\ldots,K\), replace the maximum minor test (40) by one nonnegative scalar inequality (JG1) below, and still use **all** future words through length \(j\) there. For fixed outer integers \(n,s,B,C,K\), the resulting hierarchy can be given with polynomially many real variables and polynomial equations and inequalities in the stage index \(j\), querying \(O(j)\) scalar probabilities of the target. This last assertion uses a shorter, still diverging, horizon for the separate target-matching tests.

Write \(P\) for the candidate stochastic matrix with row convention and \(E_{xa}=p_a(x)\) for its emission matrix. Let \(u(w)\) be the column of probabilities of string \(w\) conditional on the state **at** its first observation. With \(\odot\) denoting entrywise product compute
\[
  C_0=\mathbf1\mathbf1^\top,\qquad
  C_{\ell+1}=(EE^\top)\odot(PC_\ell P^\top),\qquad
  G_j=\sum_{\ell=0}^j2^{-\ell-1} C_\ell .
\]
Indeed \(u(aw)=\operatorname{diag}(E_{\cdot a})Pu(w)\), so \(C_\ell=\sum_{|w|=\ell}u(w)u(w)^\top\). This is a recursion on pairs of states of the proposed finite model. For each site \(x\) form \(R_x\) with rows \(e_x^\top P^{k+1}\), \(0\le k\le K\). The scalar inequality is
\[
                \sum_x\pi_x\det(R_x G_j R_x^\top)\le 2^{-j}.     \tag{JG1}
\]
The determinant is nonnegative and at most one by Hadamard's inequality. Each diagonal entry is a weighted sum of squared norms of probability vectors. The matrix is the Gram matrix of the first \(K+1\) waiting rows with the indicated positive word weights.

In the forward construction of Theorem 16, all paths entering (JG1) take at most \(K+j\) transitions. Enlarge \(C\) by a fixed amount depending on \(K\) and the original jump bound so the clamped boundary layer of this width has mass at most \(2^{-j}\) for all \(j\ge1\). The interior determinants vanish by the row energy bound. In the reverse construction, the auxiliary gap and tightness give an anchored limit just as in that theorem. At every positive-mass limiting site and every fixed finite set of future words, the determinant of the corresponding partial Gram matrix vanishes. Indeed it is bounded by the full determinant on sufficiently late stages, by positive semidefinite order and monotonicity of the determinant on that cone. For the partial matrix only a fixed neighborhood enters, so the bound passes to the limit.

Consequently the first \(K+1\) waiting rows are dependent on the dense span of all propagated future words. Equivalently the evaluation vector \(w_x\) obeys \(p_x(K_s)w_x=0\) for some nonzero real polynomial of degree at most \(K\), where \(K_s=e^{-s\Delta}\) is the continuum step. A nonzero energy component of \(w_x\) forces its heat multiplier to be a root. Distinct energies have distinct multipliers, proving exactly the bound of \(K\) energies needed for [CS](closure-review.md). Dependence coefficients may vary between sites. There is no need for any waiting row beyond the first \(K+1\).

For polynomial size take the target-matching horizon to be \(\lfloor\log_b(j+1)\rfloor\), where \(b\ge2\) is the alphabet size, keeping error \(2^{-j}\). The forward approximation already works for this horizon. Every fixed target word is eventually included, which is all the converse uses. The separate waiting recursion continues through length \(j\). Use the auxiliary-gap formulation of Theorem 16, writing its positive semidefinite matrix as \(UU^\top\). Permit zero masses at unused lattice sites in the box and impose stochasticity and detailed balance everywhere. No positive-mass site can move to a zero-mass site, and unused sites can be filled by holding. With \(M=(2Cj+1)^n\) potential sites, one can use \(O(jM^2+M^2)\) variables besides the \(O(jM)\) word-prefix variables. Products of matrices can be assigned intermediate variables. The number of scalar operations and constraints is polynomial in \(j\), since the determinants have the fixed size \(K+1\). This is a count of real feasibility data, with no claim of polynomial running time or a universal stopping index.

## 2. Following packets of nearly coincident energies at one time

Use [the depth theorem](spatial-extension.md), including (F1), \(d\) independent gradient coordinates and the fixed finite spanning readout. Fix one heat step \(K=e^{-t\Delta}\), \(t>0\). The following replaces the local separation assumption (F5) by a bound on the total size of the lists one must interpolate along a path. This allows arbitrarily close distinct energies in the same outgoing list.

Take \(m\) large and fix \(\gamma>0\) independently of \(m\). For each differential word of length \(\le m\) in \(\Delta\) and observed multipliers \(M_f\), build a finite tree on the smooth side. Start with \(v=1\). At each vertex the next operator is the next one to apply to its current vector \(v\).

* For \(M_f\), let \(S\) be the distinct energies in \(M_fv\). In their sorted list join consecutive energies whose gap is \(<e^{-\gamma m^2}\). The children are the nonzero projections of \(M_fv\) onto the resulting consecutive packets, one vector per packet.
* For \(\Delta\), let \(S\) be the energies in \(v\) and use the single child \(\Delta v\). Zero branches terminate.

All listed energies are \(O(m^2)\) by (F1). Write \(D_m\ge m\) for the maximum, also including the value \(m\), of \(\sum_{\rm path}|S|\) along any path of any of the trees. It suffices to use the differential words in one fixed expansion of the required gradient monomials through degree \(c_0m\), with \(c_0>0\) sufficiently small. The double commutator formula in [§3 of the depth theorem](spatial-extension.md) guarantees such expansions of length at most \(m\).

**Packet theorem.** For \(L=\log(1/\delta)\) and all large \(m\) with \(m^2D_m\le cL\), for a sufficiently small fixed \(c>0\),
\[
     N_{\rm lin}(\delta)\gtrsim m^d,\qquad
     \mathcal H(\delta)\gtrsim Lm^d,\qquad s(\delta)\gtrsim m^d . \tag{JG2}
\]
The site lower bound uses probabilities of words of length \(O(D_m)\). In particular \(D_m=O(m)\) gives the full gradient-rank exponents of (F2) at a single time, including when the direct letter rank is smaller than \(d\). More generally \(D_m=m^{1+o(1)}\) gives the logarithmic exponents \(d/3,1+d/3,d/3\) in (F2) by first taking any fixed power \(m=\lfloor L^{1/3-\eta}\rfloor\), \(\eta>0\) small.

**Proof.** At a multiplier node and for one child packet \(Q\), put \(x_\lambda=e^{-t\lambda}\), \(\lambda\in S\). We need a polynomial \(p\) of zero constant term, degree at most \(|S|\), taking the value \({\bf1}_{\lambda\in Q}\) at each \(x_\lambda\). At a Laplacian node we need \(p(x_\lambda)=\lambda\). Both tasks admit coefficient sum
\[
                         \le \exp(Cm^2 |S|).                     \tag{JG3}
\]
Indeed write \(p(x)=x q(x)\). For a multiplier node interpolate \(1/x\) on the selected packet and zero on the others. For a Laplacian node interpolate \(-t^{-1}\log(x)/x\) throughout. Every node is at least \(e^{-C_1m^2}\). On any consecutive sublist within one packet, the divided difference of order \(j\) is bounded by \(e^{C_2m^2(j+1)}\), by the derivative estimate on circles of radius half the minimum node and the one-dimensional mean-value formula for divided differences. For the logarithm use the branch real on the positive axis. This argument handles the entire Laplacian list. In the piecewise case a consecutive sublist meeting different packets has extreme nodes at distance at least \(e^{-C_3m^2}\), by the mean-value theorem for the heat multiplier and the partition rule. The divided-difference recursion, subtracting the two shorter values and dividing by this distance, gives the same type of bound by induction. Each monic Newton product has coefficient sum at most \(2^j\), proving (JG3). No small gap **inside** a packet is inverted.

Inductively each vertex vector already has one fixed linear combination of propagated words representing it. Apply \(p(K)M_f\) or \(p(K)\) to this **whole combination**. At a multiplier node this gives precisely the selected packet projection, even if the current vector contains many distinct input energies. At a Laplacian node it gives the exact derivative operator on that vector. The positive powers in \(p\) ensure strictly positive waits between adjacent observed letters, with the remaining steps realized by blanks. The list at a node is computed from its already selected smooth vector. No unknown input energy or hidden state is used to choose coefficients, and the whole tree expands into a single deterministic list of word coefficients before testing the hidden law.

Summing the leaves recovers the original differential word on \(1\) by linearity. Each path uses at most \(D_m\) heat steps. The number of leaves is at most \(2^{D_m}\), since a vertex spending \(b=|S|\ge1\) branches at most \(b\le 2^b\) ways. Thus (JG3), the fixed alphabet expansion, and the monomial and differential-word bounds of the depth theorem give a word expansion of each orthonormal gradient polynomial through degree \(c_0m\) at cost \(e^{O(m^2D_m)}\). These are exact expansions on the unit. The dimension, difference-body and cut-rank arguments of [the single-step proof, §3](single-step.md) now give (JG2).

**A sufficient local counting condition.** Suppose each observed multiplier sends an individual reached energy to at most \(B\) energies, uniformly over inputs. Let \(q_m\) bound the number of distinct energies of \(W_m\) in any interval of length \(e^{-\gamma m^2/2}\). Each packet above fits in such an interval for all large \(m\), since its diameter is at most \((\dim W_m)e^{-\gamma m^2}\) and the dimension is polynomial. After any multiplier the branch is therefore supported on at most \(q_m\) energies. A Laplacian step can only decrease this count. Hence \(|S|\le Bq_m\) at every node, enlarging \(B\) to include one, and
\[
                          D_m\le Bm q_m .
\]
Uniformly bounded counts in these exponentially short windows suffice. This allows pairs or bounded clusters of arbitrarily close energies. The tree criterion also permits large windows elsewhere if the actual paths do not repeatedly encounter large lists. Conversely (F5) makes every packet reached from the unit a singleton for a sufficiently large \(\gamma\), by induction, giving the earlier single-time result.

This proof addresses a failure of pathwise interpolation on individual energies. Interpolating only the total mass of a near cluster would be insufficient if the next operation silently chose different polynomials on its unresolved inputs. The next list here uses the output of the entire packet. Its size is charged to \(D_m\). No assertion that this cumulative cost is always linear follows from (F1) alone.
