# Branching chains with one transverse direction at each stage

The [transverse filtration TR](duality_max_transverse.md) also works **inside a branching chain**. The relevant homogeneous spaces at intermediate steps are the groups themselves, with left and right actions from different groups. This extends the sharp group and multiplicity-free quotient results to the simple types \(G_2\) and \(C_3\).

## 1. The diagonal branching space

For an inclusion \(K\subset G\) of connected compact groups, the homogeneous space
\[
                    (G\times K)/\operatorname{diag} K\simeq G
\]
has left \(G\) action and right inverse \(K\) action. Its fixed tensors
\[
            (V_\lambda\otimes W_\mu^*)^{K}
                                \cong\operatorname{Hom}_K(W_\mu,V_\lambda)
\]
are precisely the multiplicities in branching. A one-dimensional piece in a space of these fixed tensors selects one copy of the lower irreducible representation. Orthogonality of the pieces is Hilbert–Schmidt orthogonality of intertwiners. For irreducible \(W_\mu\), Schur's lemma then implies that distinct copies are orthogonal in \(V_\lambda\), and the maps may be normalized to isometries.

**Lemma SB1.** A branching step in [BR](duality_max_branching.md) or [MH, Section 7](duality_max_homogeneous.md) can be replaced by a step \(G\downarrow K\) at which the diagonal branching space above satisfies the rank condition of TR. Use its vanishing order as one additional label on that step. Any fixed finite number of such steps is allowed on either or both sides of a coefficient space.

**Proof.** Use the pieces of TR on the diagonal branching space. The pairs of top weights there are \((\lambda,\mu^*)\). Duality of a highest weight is a fixed linear operation, so the occurring triples \((\lambda,\mu,j)\) with order label \(j\) are closed under addition. The growth estimate in BR, Section 2, gives \(j\le C(1+\|\lambda\|+\|\mu\|)\). The norm of any occurring lower highest weight is bounded linearly by the top weight. For example a Cartan subalgebra of the smaller group lies in one of the larger, and every weight of the top representation belongs to the convex hull of its Weyl orbit. The latter bound follows by moving any testing functional to the dominant chamber, where the highest weight maximizes it. Thus each new label is \(O(1+\|\lambda\|)\).

For the change bound, suppose a product coupling \(T:V_{\lambda_1}\otimes V_{\lambda_2}\to V_{\lambda_3}\) has a nonzero component between chosen lower copies \(i_a:W_{\mu_a}\to V_{\lambda_a}\) for \(a=1,2,3\). Then \(S=i_3^*T(i_1\otimes i_2)\) is a nonzero \(K\)-intertwiner. On the invariant tensors viewed as maps, use the \(G\times K\)-intertwiner
\[
                         (X,Y)\longmapsto T(X\otimes Y)S^* .
\]
Its value at \(i_1,i_2\) pairs with \(i_3\) to give \(\operatorname{Tr}(SS^*)>0\). Thus condition 3 of BR, supplied here by TR, bounds the change of the two order labels when the first top and lower representations are fixed. A nonzero final product coefficient in a chain yields a succession of such nonzero couplings by restricting each preceding intertwiner to the three chosen lower copies. The same proof applies in a dual tensor factor.

The arrays, now including all these order labels, still add and have bounded changes under fixed observed multiplication. Their lines are orthogonal and exhaustive by successive restriction. The Weyl-counting argument in BR compresses their span to at most the effective dimension, and splitting real and imaginary coordinates allows arbitrary conjugation behavior of the filtration. This proves SB1. \(\square\)

## 2. A root test for a branching step

Suppose \(K\subset G\) has full rank \(l\) and use a common maximal torus. Choose a Borel \(\mathfrak b_G^+\) and the opposite induced Borel \(\mathfrak b_K^-\). Let \(m\) be the number of positive roots of \(G\) absent in \(K\). Suppose the missing roots span the real weight space and \(m\le l+1\). Then the branching space in SB1 satisfies the transverse condition.

To prove this, at a point \(x\in G\) the translated Borel tangent space for \(G\times K\) equals
\[
                        \mathfrak b_G^++\operatorname{Ad}_x\mathfrak b_K^- .
\]
At the identity the negative roots of \(K\) give independent directions modulo \(\mathfrak b_G^+\). Choose \(l\) missing independent positive roots \(\alpha_1,\ldots,\alpha_l\). Let \(X\) in the compact real Lie algebra have a nonzero component along each \(-\alpha_j\), with only the corresponding conjugate positive components added to make it real. At \(x=\exp(tX)\), the common Cartan columns have first derivative
\[
                      H\longmapsto [X,H]_{-\alpha_j}
                                     =\alpha_j(H)X_{-\alpha_j}.
\]
On the selected negative root coordinates this is invertible as a map from the Cartan subalgebra. More explicitly take the minor with rows all negative roots of \(K\) and the selected \(-\alpha_j\), and columns the negative root vectors of \(K\) and a Cartan basis. Its leading coefficient at order \(t^l\) is the nonzero Cartan determinant times the original negative-root determinant. Some fixed real \(t\) therefore makes the minor nonzero. The codimension of the resulting tangent space is at most \(m-l\le1\). This calculation proves the existence of a point for the order filtration. It does not vary the heat step or microscopic spacing.

## 3. Two further simple factors

* For compact \(G_2\), take the rank-two subgroup of the long roots, of type \(A_2\). The long roots form a closed root subsystem, hence the corresponding compact subalgebra integrates to a closed connected subgroup as the image of the simply connected compact \(SU(3)\). There are three missing positive short roots, spanning the plane. Thus the test applies with \(l=2,m=3\). Finish the chain by the ordinary type \(A_2\) restrictions, allowing a finite central covering if needed.
* For \(Sp(3)\) take the block subgroup \(Sp(2)\times Sp(1)\). In the standard root description of \(C_3\), the missing positive roots are \(e_1\pm e_3,e_2\pm e_3\). These four span three dimensions. The test applies with \(l=3,m=4\). Finish the chain using \(Sp(2)\cong\operatorname{Spin}(5)\) and \(Sp(1)\cong SU(2)\).

**Corollary SB2.** The sharp \(d+1\) threshold and simultaneous growth criterion of MH for multiplicity-free normal homogeneous spaces apply when the acting group has, up to finite cover, tori and simple factors of types \(A,B,D,C_3,G_2\). This includes any finite extension of the connected stabilizer in these cases by the covering comparison of SF. It includes compact groups of these types with bi-invariant metrics by using their left and right actions, and arbitrary finite right-stabilizer quotients of those compact groups by using the group as a finite cover. The same extension of the upper argument applies in IH for invariant metrics with scalar action on each irreducible summand and the size bounds there.

For example \(G_2\) itself, of real dimension fourteen, now has minimum Euclidean dimension fifteen for every separating complete band. This is smaller than the general ambient occupation bound. The test at a given branching step is sufficient. Its failure does not exclude a different basis or a sparse redundant frame.
