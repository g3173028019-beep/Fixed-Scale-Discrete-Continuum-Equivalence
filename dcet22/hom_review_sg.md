# HSG. Independent review of SG and the three-index criterion

**Verdict.** [SG](lead_sparse.md) and [ST](lead_three.md) are valid in their stated all-order free high-rank setting. Their positive conclusion concerns a sufficiently late common family. The one-point rank and uniformly bounded ranks of individual transition blocks enter the control of the feature graph. They do not by themselves bound the feature excess. This review checks the two-step test, cone insertion, formal relations, the two-entry circuit argument and its transfer to the local signed test. The [separate relation theorem](hom_relation.md) removes the dual-basis hypothesis in the gapped case using a quantitative condition on short relations.

## 1. Observed features and polarity

The outgoing singular directions and arbitrary orthonormal bases of each initial space \(F_B\) are interchangeable for the support **bound** at the price of a factor at most \(s\). No such invariance is needed for the numerical threshold three. For test 1, choose at most \(s\) witnessing vectors at the other energy whose images by \(B^*\) span \(F_B\). This is possible by surjectivity onto its range and the spanning hypothesis. A nonorthogonal neighbor \(F_{B'}\) must have some nonzero \(B'B^*\) on one of those vectors. At fixed starting energy and output energy there are at most the number of letters many distinct \(B'\). Thus the number of neighboring spaces, including any diagonal ones, is bounded. Even if one begins without a finiteness assertion at a fixed level, that level can have only finitely many distinct initial labels: otherwise a greedy independent subset of the bounded-degree graph would give arbitrarily many mutually orthogonal nonzero subspaces of the finite-dimensional level. Coloring gives the asserted polynomial bound on the number of labels by Weyl counting.

Under this overlap bound the polynomial graph estimate follows from [UG-B, Section 6](../dcet21/unbounded_new_gram.md) and [its audit](../dcet21/audit_ug.md). A direct way to avoid any basis-conditioning issue is to use the spanning version [SV](../dcet21/lead_spanning.md). A fixed number of multiplications, projections or generator steps sends any one feature into the sum of a uniformly bounded number of initial spaces, so V's differential bound holds. Each feature projection is a polynomial with zero constant term of degree at most \(s\) in \(B^*B\), on the energy in question. Per-source interpolation at each bounded-length prefix therefore works, whether or not different eigenvalues are close. The count of actual block paths, then [AM](../dcet2/audit_multiplicity.md), yields a polynomial-growth scalar graph in suitable bases. The change of bases at most multiplies the support bound by \(s\). The graph can be assumed connected because different components span reducing orthogonal subspaces, each basis component being nonzero, while the unit is cyclic and its space one-dimensional.

In (SG3), \(\sum\|A_pv\|^2\le C\|z(v)\|^2\) follows by the orthogonality of the targets for each letter at fixed input energy and the uniform block norm bound. The smooth sublevel estimate on one letter together with the polynomial spectral supremum bound gives its reverse control of \(\|v\|^2\) up to a polynomial factor as in UG §2. A maximal determinant subset in an orthogonal component supplies each dual pairing of modulus at most one, by determinant replacement. Each such dual pairing vanishes on all the remaining selected basis elements. Thus componentwise bounded excess indeed controls the dual support and (SG3) gives the required norm bound.

## 2. The cone and the formal cancellation

The identity for the Gram reserve is exact:
\[
  (I-\delta S)^2+\delta R(I-\delta R^*R)R^*
             = I-\delta S,\qquad S=RR^* .
\]
Applying \(I-\delta S\) to a support-bounded Parseval family enlarges each support only to the union of its Gram neighborhoods. The nonnegative diagonally dominant matrix in the other summand admits the stated pair and singleton factorization, also if some diagonal balances are zero.

For the dual-row insertion, a form \(B\) nonnegative on the indicated union of support subspaces is nonnegative on each span of \(h,v_j\), since the union of these two individual supports has cardinality at most \(k_0+l\). If \(B(h,h)>0\),
\[
   B(h,h)
     \le \sqrt{\langle h,G^{-1}h\rangle}
                     \sqrt{B(h,h)\operatorname{tr}(BG)}
\]
by the expansion of \(h\) in the proof. For \(B(h,h)=0\) the corresponding inequality of SG is immediate. With \(\|G^{-1}\|\le2\), the designated dual rows at the chosen scale therefore pair below the available amount against every dual test \(B\). Compactness of the trace-one section of the cone follows from finite dimensionality and the finite union of possible supports, each a closed linear constraint. Conic separation gives the exact insertion, with polynomial cardinality by finite-dimensional cone reduction. Its dual rows have scales bounded below exponentially in the corresponding energy. The bounded support and independence statements are unaffected by this common scalar at each energy.

At the normalized feature row \(\iota(j)\), the column of \(T^p-B^p\) equals the sum over \(i\) of the coefficients of (SG5) times \(\delta^{-1/2}a^p_{ij}\). The finite sums remain exact also on the diagonal. Decomposing every row at one energy into the distinguished scaled dual basis leaves zero **formal coefficients** after summation, as required. The negative term of (SG5) has to be decomposed as well. The growth estimate is uniform per energy and the number of terms there polynomial, since the dual coordinates have uniformly bounded arity.

## 3. Three active indices

For fixed \(i\), after removing its same-level Gram neighbors, every remaining column of the constraint matrix in ST has degree at most two. A conformal null vector of minimal support has one-dimensional restricted kernel: otherwise the current positive coordinates in the signed orthant can be perturbed to the first vanishing coordinate, without reaching zero identically. Thus it is a circuit in the linear matroid. Subtracting the largest possible conformal multiple decreases support each time. This proves the decomposition with no inverse singular-value estimate. Each coordinate's total absolute contribution over all pieces equals its original absolute value.

In a circuit with \(m>1\) columns and \(u\) active rows, the rank is \(m-1\), giving \(m-1\le u\). There are at most \(2m\) edges and at least \(2u\), since an active row needs at least two incidences. Thus at most two units of row degree above two remain. Delete those exceptional rows. Every surviving row still has degree two and every column degree at most two. Isolated columns can be placed at component boundaries. The orders of paths or cycles give at most two straddling surviving rows and there are at most two omitted rows. This proves \(|E_i|+4\) as stated. Completed circuits contribute only on \(E_i\). Rescaling and concatenating at most \(s\) lists for a basis change is harmless. In particular any exceptionally small nonzero coordinate affects a coefficient value, never a denominator in this construction.

In the coefficient-space repair the first collection of columns has outer sum
\[
  \tfrac12\big((I-\delta W W^*)^2+\delta W W^*
       +\delta W(I-\delta W^*W)W^*\big)=\tfrac12 I .
\]
After taking the extra \(1/\sqrt2\) factor on the second part, it has outer sum \(I/4\). The added \(I/2\) columns contribute the last \(I/4\). The entries of \(\tau D_0\) involve all partial sums but the physical directions have bounded supports, and the total normalization needed for diagonal dominance is inverse polynomial. Formal identities follow by telescoping, without recursively multiplying the inverse scales. In particular after reducing the formal feature \(w_i\) and every new coefficient column to the individual old coordinates, the residual is zero by \(\sum b_a b_a^*=I\). This is stronger than cancellation only after applying \(V\). No uncontrolled dependence among old frame coordinates survives.

The same reasoning gives ST2 under the stipulated bounded-straddle and cost conditions. Its exponential version uses a polynomial count of columns and relations. A polynomial number of terms of size \(e^{C\lambda}\), their bounded powers and the inverses of the retained scales together still cost \(e^{C'\lambda}\) with changed constants.

## 4. Final geometric interface

Only the feature rows require a bounded number of partners in the matrix \(B^p\). The potentially unbounded incidence in a column of \(T^p\) is resolved on the replicated grid. For a fixed original pair the signed row and column totals agree. Each placed column relation uses disjoint anchor sets for all its participants and a spare coordinate for permutations. The distributed row part uses a route through a neighboring feature anchor, at a fixed distance in its reserved coordinate. If a relation contributes to a pair with zero original entry, the distributed part is absent, so that no unproved bound on the direct displacement of that pair is needed. The estimates of [the geometric review](placement_review_sg.md) and [HF](../dcet21/hom_frame.md) then give exactly (SG6). On the product grid the identifiers keep the occupancy bounded also for physically zero rows. The unit column decays exponentially because it is supported on copies of finitely many original level-zero rows. Positive completion follows from the sufficient direction of [PP, Section 3](../dcet21/lead_pure.md), which requires no assumption on the spectral gaps. This completes the independent check.
