# FL. Local row spaces and the least possible norm of an exact extension

## 1. A local test for preserving placement dimension

Use any bounded-degree graph with a finite common upper bound on the number of real slots per vertex. In the fixed-list signed equations of [FSn](five_signed.md), combine the columns \(Q,d\) as a bounded operator
\[
            M=[Q,d]:H\oplus\mathbb R^{q}\to\mathcal K,
                \qquad \mathcal K=\bigoplus_x\mathcal K_x .
\]
Write \(Z\) for the columns of the measured pair products in \(H\), and put
\[
                    G_i=Q T_i[I,Z].
\]
We assume \(Q\) is isometric, \(Q^*d=Z\) and \(T_i\) are the commuting compact positive heats on this space. The columns \(d\) need not be in \(\operatorname{ran}Q\). Suppose at first there is at least one bounded self-adjoint finite-propagation \(A_i\) with \(A_iM=G_i\) for each listed \(i\).

A sequence of unit vectors \(v_j\in\mathcal K\) is called locally consistent with \(M\) when for every integer \(l>0\),
\[
       \lim_{j\to\infty}
       \sum_{x}\operatorname{dist}\big(v_j|_{B_l(x)},
               \operatorname{ran}(M|_{B_l(x)})\big)^2=0 .        \tag{FL1}
\]
Here \(M|_{B_l(x)}\) denotes restriction of its output rows. Every term is an ordinary distance to a finite-dimensional subspace, and the sum is bounded uniformly at each fixed \(l\) by the uniform volume of the \(l\)-balls. The sequence need not converge in norm. Let \(\Gamma_{\rm loc}\subset\mathbb R^k\) consist of the vectors \(\gamma\) for which such a sequence can also be chosen with
\[
                      \|(A_i-\gamma_i) v_j\|\longrightarrow0
                                      \qquad(1\le i\le k).
                                                                    \tag{FL2}
\]
The definition can use only finite-support \(v_j\). Conditions (FL1) and (FL2) are preserved if one replaces the \(j\)-th vector by a finitely supported unit vector within \(1/j\) of it.

**Theorem FL.** This compact set is independent of the bounded symmetric finite-propagation extensions used in (FL2). For every \(i\),
\[
        \inf_{S_i}\|S_i\|=
            \max_{\gamma\in\Gamma_{\rm loc}}|\gamma_i|
          = \sup_{(v_j)\ \text{satisfying (FL1)}}
                              \limsup_j |\langle v_j,A_i v_j\rangle| ,
                                                                    \tag{FL3}
\]
where \(S_i\) ranges over all real symmetric bounded finite-propagation solutions \(S_i M=G_i\), without a common imposed radius. All the infima can be approached simultaneously with a common finite bound on the jumps. The same applies to the upper and lower spectral endpoints separately. We assume \(M\ne0\) throughout.

For the prescribed finite list, the small-norm condition in FSn §6 is therefore equivalent to feasibility of the local row equations with **no quantitative norm estimate** and exponential smallness of this compact set on the auxiliary high tails. This result can remove the half-line cost in [FPn](five_pencil.md). In particular a sufficient condition is that every nonzero joint value in (FL2) already be a measured joint energy value of the chosen high tail. This condition neither limits the number of measured energies in an individual site row nor requires a gap between them.

## 2. The annihilating projection test

Let \(P_{x,l}\) be orthogonal projection onto the complement of the indicated row range within the finite ball, extended by zero to the rest of the graph. Define
\[
          D_l=\frac1{V(l)}\sum_x P_{x,l},\qquad
     V(l)=\sup_x |B_l(x)|.
\]
The locally finite sum is a positive contraction with propagation at most \(2l\). In form sense \(D_l M=0\), and (FL1) says \(\|D_l^{1/2}v_j\|\to0\) for every \(l\). A bounded finite-propagation operator \(C\) with \(CM=0\) satisfies
\[
                       \|Cv\|^2\le\|C\|^2 V(l)
                                        \langle v,D_l v\rangle          \tag{FL4}
\]
whenever its propagation is at most \(l\). In fact each row block annihilates the image of the restricted \(M\), so its norm on \(v\) is at most \(\|C\|\) times the distance in that block. Thus (FL1) is equivalent to \(\|C v_j\|\to0\) for every such \(C\), using also the allowed choice \(C=D_l\) and contraction. This proves extension independence of (FL2) and of the last expression in (FL3).

The right side of (FL3) is a lower bound on every extension norm by (FL4). For equality let \(H_l=(1/l)\sum_{p=1}^l D_p\), \(F_l=(I-H_l)^{l^3}\). The operators
\[
                             F_l A_i F_l                          \tag{FL5}
\]
are symmetric, have finite propagation and meet the exact equations. Indeed \(F_l M=M\) and \(F_l G_i=G_i\) since the target lies in \(\operatorname{ran}M\). If their norms along a subsequence approach a positive number \(\theta\), take unit test vectors \(u_l\) with absolute quadratic forms approaching \(\theta\) there. Then \(\|F_lu_l\|\) is bounded below, and the normalized vectors \(v_l=F_lu_l/\|F_lu_l\|\) satisfy (FL1) since for every fixed \(p\le l\)
\[
   \langle F_lu_l,D_p F_lu_l\rangle
           \le l\max_{0\le y\le1}y(1-y)^{2l^3}=O(l^{-2}).
\]
Their absolute quadratic forms of \(A_i\) have lower limit at least \(\theta\). This proves convergence of the norms of (FL5) to the last supremum. It works for all \(i\) simultaneously since the list is finite. For separate endpoints one can apply the same argument after shifting by a constant and subtracting that constant after filtering. This deals with endpoints on either side of zero.

## 3. Joint eigenvalues of the consistent part

Here is an explicit argument for the middle quantity in (FL3). Use the Hilbert-space ultrapower of \(\mathcal K\) over a free ultrafilter on \(\mathbb N\). Equivalently take bounded vector sequences modulo those with zero ultralimit of norms, with inner product the ultralimit of the inner products. The only subspace needed is
\[
                     \mathcal V=\bigcap_{l\ge1}\ker D_l^\omega .
\]
For \(C\) as in (FL4) the operator \(C^\omega\) vanishes on \(\mathcal V\). Each \(A_i^\omega\) preserves this closed subspace. Indeed \(D_l A_i M=D_l G_i=0\), so \(D_l^\omega A_i^\omega\) vanishes on it. The restrictions there are self-adjoint. Their commutators vanish there as well since \([A_i,A_j]M=0\) follows from \(A_i Q=Q T_i\) and \(A_i d=Q T_i Z\). The restricted subspace is nonzero because it contains the constant sequences from \(\operatorname{ran} M\).

The joint spectrum of these commuting restrictions equals \(\Gamma_{\rm loc}\). A sequence in the definition supplies a common eigenvector there. Conversely every point of the joint spectrum can be approximated by joint unit test vectors in \(\mathcal V\), by the joint spectral theorem. For the vector with simultaneous errors at most \(1/j\), choose one representative entry with norm within \(1/j\) of one, errors at most \(2/j\) and \(\|D_l v\|\le1/j\) for all \(l\le j\). These finitely many requirements hold on a set in the ultrafilter. Normalize and approximate by finite support as needed, proving (FL1)–(FL2). Thus the set is compact. The operator norm on \(\mathcal V\) is the largest absolute coordinate there, and is the supremum of absolute quadratic forms of its unit vectors. Passing to subsequences realizing the ordinary limsup and using the same finite extraction in the other direction proves (FL3). \(\square\)

One can separate the measured action from the extra spectrum. The closed range of \(M\) is the orthogonal sum of \(\operatorname{ran}Q\) and the finite-dimensional span of the pair discrepancies \(d-QZ\). On this range the spectrum is the closure of the measured values plus zero if a discrepancy is nonzero. Any other joint value can be witnessed by a sequence tending weakly to zero, unless an actual common eigenvector orthogonal to this range is locally consistent. Indeed a weak limit of a bounded sequence satisfying (FL1)–(FL2) has both properties exactly by weak continuity of the operators. This last alternative is real. An infinite system of local row equations can leave nonzero square-summable solutions outside the global measured range.

## 4. A test with only row variables

For completeness the feasibility of bounded finite-propagation extensions and the consistent spectrum can be tested without supplying a transition matrix. For a chosen radius \(l\) write \(m_x,g_{i,x}\) for the row operators of \(M,G_i\). For every finitely supported family of tests \(\xi_x\) of the same shape as \(m_x\), impose for a finite constant \(C_0\)
\[
 \left|\sum_x\operatorname{tr}(\xi_x g_{i,x}^*)\right|
 \le C_0\left[
       \sum_x\|\operatorname{sym}(\xi_xm_x^*)\|_*
     + \sum_{x<y,\ d(x,y)\le l}\|\xi_xm_y^*+m_x\xi_y^*\|_*
         \right].                                                 \tag{FL6}
\]
The norm on the right is the sum of singular values. Every term is a finite-square or rectangular matrix, and only edges meeting the finite support contribute. The row tests can be restricted to columns in finite measured spectral sums and the auxiliary pair columns by density. Maximizing independent diagonal and unordered-edge blocks of operator norm at most one gives exactly the displayed support function. Thus (FL6) is necessary and sufficient for the required action on every finite test list by finite-dimensional separation. Compactness of the product of closed finite-dimensional matrix balls supplies one consistent choice, bounded on all slots by the uniform degree bound. The same argument applies to each time independently.

When the test passes, to compute (FL2) at output \(x\) it suffices to use the matrix
\[
                      g_{i,x}\,(M|_{B_l(x)})^\dagger
\]
on the indicated neighborhood. It is the action fixed on the restricted row range and zero on its orthogonal complement, so its norm is bounded by the norm of a row block of any feasible extension. Its assembly is a bounded operator by bounded overlap. Its difference from any feasible symmetric extension annihilates \(M\), hence vanishes on the consistent sequences by (FL4). Thus (FL1), (FL2) with the displayed local matrix, and (FL6) involve only the row data and ordinary finite matrices. There is no independent spectral search on the complement. Applying [FSph](five_sphere.md) after (FL5) works even if the radii needed for these tests grow arbitrarily quickly with the high cutoff, since one can group every such finite radius into one neighboring-cell step without a restriction on the resulting finite occupancy.
