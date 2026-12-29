# A set-valued propagation rule for a critical placement

Work with the Fourier row operations of [KF](../dimensions_20261227/kernel_freedom.md) and the right-invariant group \(\Gamma\) of [CE](compact_equality.md). Put \(m=3d+1\). For \(d=4\) the endpoint is \(m=13\). Assume a compact-error comparison in dimension \(m\), and use roots for which the translates by distinct forward labels are independent over increasing ranges, as in KF. Pass to the pointed system over the ultrapower field \(\mathbb F\) there. Each vertex is at bounded graph distance from the root sequence, the bound depending on the vertex. Packing constants are inherited, since each fixed-radius ball has bounded cardinality and can be enumerated before taking the ultrapower. Finite relative positions have standard parts in \(\mathbb R^m\), preserving separation and the jump bound.

Let \(\mathcal A\) be the twisted Laurent algebra with basis \(A_g\) and multiplication \(A_g A_l=c(g,l)A_{gl}\), \(c(g,l)\ne0\). Its product law is
\[
                  (b,v,w)(b',v',w')=(b+b',v+v',w+w'+b'v).
\]
It has a fraction division ring \(\mathcal D\) as in KF. The root vector survives localization and the span of the localized rows has bounded finite rank over \(\mathcal D\). Choose a left-linear functional to \(\mathcal D\) taking the root to 1. Denote its values on the rows by \(a_y\). The actual letter equations, in the notation \(s_i=(1,i,i)\), \(i=0,\pm e_j\), give
\[
                        A_{s_i} a_y \in
                   \operatorname{span}_{\mathbb F}
                              \{a_z:z\in B_1(y)\}.              \tag{PV1}
\]
No assumption on how many monomials occur in a fraction has been made.

Order \(\Gamma\) lexicographically by \(b,v,w\). This is a bi-invariant order since the only correction in the group law is determined by the earlier coordinates. A nonzero twisted polynomial \(P\) has a greatest exponent \(\nu(P)\), with \(\nu(PQ)=\nu(P)\nu(Q)\). For a right fraction \(PQ^{-1}\) use \(\nu(P)\nu(Q)^{-1}\). Common right denominators give independence of this choice and the rule that the leading value of a sum lies below the larger value in case of cancellation and equals it when the two values differ.


For the product of fractions choose nonzero \(X,Y\) with \(QX=RY\) in \((PQ^{-1})(RS^{-1})\). The answer is \(PX(SY)^{-1}\), giving the asserted product rule also over the division ring. All leading coefficients lie in the central ground field after a fixed denominator is cleared.

For any nonempty finite physical set \(B\), put
\[
       V(B)=\operatorname{span}_{\mathbb F}\{a_y:y\in B\},
            \qquad L(B)=\{\nu(v):0\ne v\in V(B)\}.
\]
Choose a common right denominator for its finitely many generators. Ordinary elimination on the finite union of monomial supports shows that
\[
          |L(B)|=\dim_{\mathbb F} V(B)\le |B|,\qquad
          s_i L(B)\subseteq L(B_1(B)).                          \tag{PV2}
\]
Indeed the possible greatest exponents are exactly the pivot columns in descending echelon form, translated by the inverse leading exponent of the common denominator. The second assertion comes directly from (PV1). The set map \(L\) is monotone under inclusion and finite unions of the sets of values are contained in the value set of the union. The reverse inclusion need not hold.

**Proposition PV.** There is an absolute constant \(C_*\) depending on the comparison's packing bounds and \(d\) such that for every \(y\) and \(R\ge1\), the values \(L(B_R(y))\) lie in at most \(C_*\) group balls of radius \(C_*R\). The same holds if \(B_R\) uses Euclidean radius in units of the jump bound, intersected with the pointed vertex set.

Indeed take values separated by more than \(2LR\), with \(L\) an upper bound on the right-invariant lengths of the individual group letters. Left multiplication by each distinct forward product of at most \(R\) letters gives disjoint sets of values for these choices. Each set has size \(\gtrsim R^m\) by (CE5) and cancellation. They lie in \(L(B_{2R}(y))\) by (PV2). Packing gives the matching upper bound for the latter. A maximal separated subset proves the assertion. The same argument applies to the union of any finite collection of local spans inside the given physical ball.
