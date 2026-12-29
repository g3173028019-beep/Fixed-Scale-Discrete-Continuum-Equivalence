# H9. Every compact normal homogeneous quotient of effective dimension at most nine

## 1. Result

Use the all-order hypotheses and the integer \(e=\dim G/J\) of [H2A](hom_a2.md). The choice of separating quotient is intrinsic by [NH](../dimensions_20261227/duality_max_multiplicities.md). The original manifold may have any finite dimension. Its normal homogeneous action may have arbitrary connected compact group and disconnected stabilizer.

**Theorem H9.** If \(1\le e\le9\), then the least positive Euclidean placement dimension of a reversible comparison at fixed positive spacing, with all mixed strictly positive gaps, bounded observations and complete cutoffs, is exactly
\[
                              n_{\min}=e+1.
\]
One common positive semidefinite commuting family works on every prescribed compact positive time interval. The observation list may also be any single positive step or finite set of steps. The two alternatives of H2A, including the sharp growth-envelope criterion, hold. For any fixed \(e\) in this range the answer also holds on a single fully occupied lattice of the minimal dimension. The ordinary spacing and common jump cap do not require a continuum limit.

This extends [the earlier bound \(e\le4\)](../dimensions_20261227/duality_max_four.md). The proof gives a direct exhaustion of small isotropy projections. In particular it does not require a classification of all nonsimply connected homogeneous spaces or of the metrics on them. A [finite enumeration](hom_low_checks.py) accompanies the Lie algebra count.

## 2. Projection budgets

Remove the ineffective ideal from the acting Lie algebra on the separated quotient and use the orthogonal induced metric, as in Four. Pass to the covering by a torus and simply connected compact simple factors. It suffices to work with the connected inverse-image stabilizer, of Lie algebra \(\mathfrak h\), since one can descend through the finite Riemannian cover as in [SF](../dimensions_20261227/duality_max_frame.md). Write
\[
     \mathfrak g=\mathfrak z+\sum_i\mathfrak g_i,\quad
     \mathfrak h_i=\operatorname{pr}_i\mathfrak h,\quad
     c_i=\dim\mathfrak g_i-\dim\mathfrak h_i,
\]
where index \(0\) denotes the central torus when convenient. The simple ideals of \(\mathfrak h\) project to compact simple ideals of each nonzero projected image. The center projects into the centers there. For a simple ideal \(\mathfrak l\subset\mathfrak h\) write \(t_{\mathfrak l}\) for the number of ambient simple factors it meets. Dimensions give
\[
    e=\sum_i c_i+\sum_{\mathfrak l}
             (t_{\mathfrak l}-1)\dim\mathfrak l+c_{\rm tor},
                   \qquad c_{\rm tor}\ge0,                       \tag{H91}
\]
where the last term is the sum of dimensions of the projected centers minus the dimension of the original center, including projection to index zero. Every term is nonnegative. In particular a full projection to a simple factor must be shared, or the stabilizer contains an ideal of \(\mathfrak g\). Its cost is at least the entire dimension of that factor. Thus no full projection of dimension ten or larger occurs in the range of the theorem.

For a proper projection to a simple \(\mathfrak g_i\) there is no ineffective Lie algebra ideal in this one-factor homogeneous action. The isotropy is faithful on the tangent, so
\[
       \dim\mathfrak g_i\le c_i(c_i+1)/2,\qquad
       \operatorname{rank}\mathfrak h_i
              \le\min(\operatorname{rank}\mathfrak g_i,\lfloor c_i/2\rfloor).
                                                                    \tag{H92}
\]
This also gives \(\dim\mathfrak g_i\le45\). We work at the level of Lie algebras throughout. An occurrence of an isomorphic representation via a diagram automorphism is allowed, since we can relabel each simple acting ideal before branching and invariant metrics on it are unchanged.

## 3. All larger factors in this range

First handle \(A_1,A_2,B_2,A_3\) by [H2A and H2B](hom_a2.md). Their stated exceptions cannot occur. For the \(B_2\) principal \(A_1\) projection the deficit is seven, and sharing would add three. For an irreducible single \(A_1\) in \(A_3\) the deficit alone is twelve. For the tensor-product \(A_1+A_1\) in \(A_3\) the deficit is nine. A \(C_2\) inside \(A_3\) cannot be shared since sharing adds ten. Thus all these factors at once admit the required orthogonal arrays.

The remaining possibilities after (H92) and the compact simple dimension table are in the following list. Here \(z\) denotes a one-dimensional torus, each displayed number is the individual deficit \(c_i\), and candidates in the right column are dealt with below. The empty stabilizer projections already have deficit exceeding nine at these ranks.

| Ambient factor | Possible projections | Other numerical candidates |
|---|---|---|
| \(G_2\) | \(A_2\) (6), \(A_1+A_1\) (8) | |
| \(B_3=\mathfrak{so}(7)\) | \(G_2\) (7), \(A_3\) (6) | \(z+G_2\) (6), \(A_1+B_2\) (8) |
| \(C_3=\mathfrak{sp}(3)\) | \(A_1+B_2\) (8) | \(G_2\) (7), \(z+G_2\) (6), \(A_3\) (6) |
| \(A_4=\mathfrak{su}(5)\) | \(A_3\) (9), \(z+A_3\) (8) | \(z+G_2,\ A_1+G_2,\ A_2+A_2,\ z+z+G_2,\ A_1+A_1+B_2\) |
| \(D_4=\mathfrak{so}(8)\) | \(B_3\) (7) | \(C_3\) (7), \(B_2+B_2,\ A_1+A_1+G_2\) |
| \(B_4=\mathfrak{so}(9)\) | \(D_4\) (8) | \(G_2+G_2\) |
| \(C_4=\mathfrak{sp}(4)\) | | \(D_4\) (8), \(G_2+G_2\) |
| \(A_5=\mathfrak{su}(6)\) | | |
| \(D_5=\mathfrak{so}(10)\) | \(B_4\) (9) | \(C_4\) (9) |

To reproduce the numerical list, the irreducible compact types through dimension 45 have dimensions \(n^2-1\) for \(\mathfrak{su}(n)\), \(n(n-1)/2\) for \(\mathfrak{so}(n)\), \(m(2m+1)\) for \(\mathfrak{sp}(m)\), and 14 for \(G_2\), identifying the usual low-rank coincidences and omitting nonsimple orthogonal algebras. This follows immediately by counting roots in the [Dynkin classification](https://ocw.mit.edu/courses/18-755-lie-groups-and-lie-algebras-ii-spring-2024/mit18_755_s24_lec_full.pdf#page=123). For each ambient dimension and rank form all sums of smaller simple dimensions and copies of \(z\) with rank at most four, retaining exactly the candidates of (H92) with \(c_i\le9\).

For transparency here are the small-representation checks used to reject and position the remaining projections. All are up to equivalence and duality.

* The defining complex dimensions needed are two for \(A_1\), three for \(A_2\), four for \(B_2\) or \(A_3\), six and eight for \(C_3,C_4\), seven and nine for \(B_3,B_4\), eight for \(D_4\), and seven for \(G_2\). The stated dimensions are the least dimensions of nontrivial complex irreducibles. Among complex modules of \(B_2\) through dimension seven the only nontrivial irreducibles are its quaternionic four and its orthogonal five. At \(A_3\) through dimension seven these are the two dual fours and the orthogonal six. At \(B_3\) through eight they are the orthogonal seven and spin eight. At \(B_4\) through ten there is just the defining nine. At \(D_4\) through nine there are three eights, equivalent up to triality. At \(C_3,C_4\) through eight and ten respectively there is just the quaternionic defining representation. The seven of \(G_2\) is orthogonal, with the [short roots and the zero weight](https://web.math.princeton.edu/~sm7928/G2CohArt.pdf#page=10).
* These short lists may be checked by the Weyl dimension product, monotone in each Dynkin coefficient. For type \(A\), the fundamental dimensions are the binomial coefficients. The exterior square of the defining four has its symmetric wedge pairing. For symplectic type the fundamental dimensions are \(\binom{2l}{j}-\binom{2l}{j-2}\) for \(1\le j\le l\), the first quaternionic. For \(B,D\) the corresponding nonspin entries are exterior powers and spin dimensions are \(2^l\) or \(2^{l-1}\). The diagram of \(D_4\) permutes its three outer entries, so the three eights have the same orthogonal type. The \(G_2\) dimensions follow from the two-variable product in the diagnostic. To exclude higher weights it suffices to check the sums of two fundamental weights. The [exact rational diagnostic](hom_low_checks.py) makes those counts explicit.
* A single quaternionic complex summand cannot have odd multiplicity in a real representation. Its equivariant antilinear symmetry has negative square, and on the multiplicity factor a real structure would require a compensating quaternionic symmetry and thus even dimension. Distinct nonzero simple ideals need at least the sum of their least nontrivial complex dimensions, since each irreducible in a direct-sum action is a tensor product and \(\prod n_i\ge\sum n_i\) when there are at least two nontrivial factors of sizes \(\ge2\). A real irreducible orthogonal summand of odd dimension with multiplicity one has no commuting infinitesimal skew motions.

For \(B_3\) the pair \(z+G_2\) fails by the centralizer of the seven. For \(A_1+B_2\) a joint tensor needs eight complex dimensions, while a direct sum needs a real five plus at least three real dimensions, or two quaternionic fours. For \(C_3\) no \(G_2\) fits the complex six, and \(A_3\) would give either the orthogonal six, not symplectic, or a four with no dual. The \(C_2+A_1\) acts by the two standard symplectic blocks. In \(A_4\) each rejected pair or triple exceeds five in the sum bound. An \(A_3\) acts on a four with a trivial line. Its commuting circle is forced if present. For \(D_4,B_4\) and \(D_5\) the symplectic alternatives fail by quaternionic type and the larger mixed alternatives by dimension. In the borderline pair \(B_2+B_2\) at \(D_4\), both defining complex fours would occur once as inequivalent quaternionic summands, impossible in a real eight-space. In \(C_4\) each \(D_4\) eight is orthogonal and cannot carry the required alternating form.

The \(A_3\) inside \(B_3\) uses the real six plus one, hence is a vector stabilizer. The \(D_4\) inside \(B_4\) and \(B_4\) inside \(D_5\) are vector stabilizers for the same reason. A \(B_3\) inside \(D_4\) can use the real seven plus one or the irreducible eight. In the latter case triality takes a vector stabilizer to just such a subgroup: the half-spin representation of \(\operatorname{Spin}(8)\) restricts to the spin eight of the vector stabilizer, as follows from its weights or the classical spin branching. Since the irreducible eight is unique and orthogonal, a conjugacy in \(O(8)\) suffices to identify the projection. Thus this case too has a standard chain after an automorphism.


## 4. Final branching and the \(G_2\) cases

Every listed proper projection for a factor larger than \(A_3\) has deficit at least six. There is room for at most one such factor. Of its possible projected simple ideals none can be shared: sharing a three-dimensional ideal would require deficit at most six and the two possibilities at deficit six have no such ideal. Larger simple ideals already cost at least eight. Connected central directions can still occur in \(A_4\) with projection \(z+A_3\), and in that case first retain only \(SU(4)\)-invariants after the standard \(SU(5)\downarrow U(4)\) restriction. The surviving lower highest weights are determinant characters. Remaining torus constraints are imposed together as in H2A. For \(A_3\) alone at \(A_4\) use the identical rule without an extra central constraint.

The left chains of the remaining factors use ordinary classical branching, or [SB2](../dimensions_20261227/duality_max_strong_branching.md) for \(G_2,C_3\). On the right, vector stabilizers use ordinary multiplicity-free branching. For \(C_3\downarrow C_2+A_1\) the calculation in SB2 has codimension one and is enough even without invoking a symmetric-space theorem. The following calculations account for the remaining possibilities. They all use the complexifications of the compact algebras.

* At \(B_3\downarrow G_2\), the spin eight has a fixed vector by the only possible nontrivial decomposition \(7+1\). The restriction is nontrivial since the spin representation has injective differential. Its highest weight \(\omega_3\) in \(B_3\) touches six positive roots, since the complementary \(A_2\) has three. Thus \(1+6=7\) saturates [HF1](../equivalence_20261227b/homogeneous_exact.md), giving multiplicity one for every occurring weight.
* For \(G_2\downarrow A_2\) the seven has a fixed vector, since an orthogonal representation of \(\mathfrak{su}(3)\) of dimension seven must complexify as \(3+\bar3+1\) when nontrivial. The smallest \(G_2\) fundamental weight touches five positive roots. Again \(1+5=6\) saturates HF1.
* For \(G_2\downarrow A_1+A_1\) use the full-span test of [TR](../dimensions_20261227/duality_max_transverse.md). This maximal-rank pair has an orthogonal long and short simple root of its own subsystem. Indeed the common Cartan splits the subalgebra into ambient root spaces and the two roots must be orthogonal by commutation. The \(G_2\) root lists put them, up to Weyl conjugacy, at \(\beta\) and \(\delta=2\alpha+\beta\), where \(\alpha\) is short and \(\beta\) long in the standard \(G_2\) ordering. Modulo the opposite full Borel the positive subgroup-root columns give these two pivots. The four remaining positive roots are \(\alpha,\alpha+\beta,3\alpha+\beta,3\alpha+2\beta\). Take \(X\) with positive root components at \(\alpha\) and \(3\alpha+2\beta\) and their compact conjugates. Under \(\operatorname{Ad}_{\exp(tX)}\), the two Cartan columns supply these two positive pivots at first order. The negative columns for \(\beta,\delta\) reach \(3\alpha+\beta,\alpha+\beta\), respectively, by bracketing with the \(3\alpha+2\beta\) component. They contribute to no other missing positive rows from the remaining components of \(X\). Each indicated bracket is nonzero, so the corresponding leading coefficient of the full minor is nonzero. Thus the codimension is zero and TR gives multiplicity one.

The right invariant-vector spaces have now been resolved on the cover in every case. If two or more other ambient factors occur, their remaining common centers and simple ideals are treated together by H2A–H2B. All arrays have the addition, growth and coupling properties used in [H2A, Section 4](hom_a2.md). Applying that argument and NH proves H9. \(\square\)

**Where the proof stops.** At effective dimension ten a full \(B_2\) projection shared between two \(B_2\) factors is possible. If it is just that one coupling, the quotient is already a group case with an induced bi-invariant scale. A more serious issue appears when a principal \(A_1\) in \(B_2\) couples to a second factor: the deficit seven plus the sharing cost three just fits, and the terminal order-one proof with an invariant lower weight no longer applies directly. The theorem makes no negative assertion for such spaces.
