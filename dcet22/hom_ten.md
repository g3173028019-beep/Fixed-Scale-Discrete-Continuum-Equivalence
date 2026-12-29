# H10. The first missing case on compact normal homogeneous quotients

## 1. Reduction through dimension ten

Apply the real positive-gap protocol at all orders, including every finite time list and common compact positive intervals, to compact connected normal homogeneous spaces as in [H9](hom_low.md). The effective quotient determined by a complete nonconstant band has dimension \(e\). We prove the following reduction.

**Theorem H10.** At \(e=10\), the exact minimum is eleven, with the same compact-interval and graph growth alternatives as in H9, apart from at most one family of local homogeneous pairs up to covers:
\[
       \big(\operatorname{Spin}(5)\times SU(2)\big)/
                       \{(\iota(u),u):u\in SU(2)\},
                                                                  \tag{H10}
\]
where \(\iota\) is the principal \(A_1\) homomorphism, acting irreducibly on the five-dimensional orthogonal representation. The two simple factors carry arbitrary positive bi-invariant scales prior to quotient. The same exclusion list covers any disconnected stabilizer by retaining the possible finite quotients of (H10). The result is a reduction to one remaining family. It does not exclude the minimum eleven there. The general Fock bound and the cover constructions remain available in that family.

## 2. Additional Lie algebra tests

Keep only effective actions, using (H91)–(H92) of H9. For any individual deficit below ten the same enumeration applies. A full projection onto a simple factor of dimension at least ten now has only the possibility of a common \(B_2\) ideal in two copies of \(B_2\), with no other positive cost. Indeed the other factor must have zero deficit and admits the same simple ideal as an ideal. The quotient by this diagonal is the compact group of type \(B_2\) up to finite covers, with bi-invariant metric. One may equivalently use the spherical pair of the two factors and the orthogonal chains, giving exactly eleven. The same reasoning prevents any additional active projections or extra sharing in this case.

For old proper projections, a new sharing with an \(A_1\) requires deficit at most seven, and for a shared \(A_2\) at most two. Larger shared factors leave no positive deficit. The old larger-factor cases with deficit at most seven have a projected algebra \(A_2\), \(A_3\), \(G_2\) or \(B_3\), or are the small types in H2A–H2B. None can use these new shares outside H2A–H2B except a principal \(A_1\) at \(B_2\), of deficit seven. The other projection of that ideal must have zero deficit, hence be a whole \(A_1\). This is (H10). A tensor-product \(SO(4)\) at \(A_3\) costs nine already and both projections are unshared.

At individual deficit ten an ambient simple factor must have dimension at most 55. The new candidates above the smaller types are as follows, using \(z\) for a one-dimensional torus. These are just the sums of simple dimensions plus centers satisfying (H92) with \(c_i=10\), with the compact Lie algebra list now including \(F_4,B_5,C_5,A_6\). At this deficit the projected stabilizer is not coupled to any other simple or central factor, by (H91).

| Ambient | Numerical candidates |
|---|---|
| \(G_2\) | \(z+A_1\) |
| \(A_3\) | \(2z+A_1\) |
| \(B_3,C_3\) | \(z+B_2,\ A_1+A_2\) |
| \(A_4\) | \(G_2,\ z+A_1+B_2,\ 2A_1+A_2\) |
| \(D_4\) | \(A_1+A_3,\ A_2+B_2,\ z+A_1+G_2\) |
| \(B_4,C_4\) | none |
| \(A_5\) | \(z+A_4,\ B_2+A_3,\ z+A_1+B_3,\ z+A_1+C_3,\ z+B_2+G_2,\ A_1+A_2+G_2\) |
| \(D_5\) | \(A_5,\ B_3+G_2,\ C_3+G_2\) |
| \(A_6,F_4\) | none |
| \(B_5,C_5\) | \(D_5\) |

Only the \(G_2\) and \(B_3,C_3\) rows and a few classical vector stabilizers need consideration beyond H2B. At \(A_4\) each candidate exceeds five in the sum of the smallest defining complex dimensions. At \(D_4\) neither \(A_1+A_3\) nor \(A_2+B_2\) acts faithfully by an orthogonal eight-space. In the former case a joint tensor of dimensions \(2,4\) would be of complex type and unusable. Separate real actions could use at best \(3+6>8\). In the latter case a joint tensor already costs twelve, and separate real actions at least \(6+5\). The final candidate exceeds eight even in complex dimension. At \(A_5\) only \(z+A_4\) fits the sum bound and its action is the five-space plus a line, with the commuting circle. Use the standard \(U(5)\) branch. At \(D_5\) the \(A_5\) defining six requires also its dual to act orthogonally, while the next nontrivial irreducible already has size fifteen. Both remaining pairs exceed ten in complex dimension. At \(B_5\) use the vector stabilizer \(D_5\). At \(C_5\) the defining \(D_5\) ten is orthogonal and cannot itself carry an alternating form. These representation bounds use the same fundamental dimensions and degree-two checks as in H9.

In \(B_3\) the action of \(A_1+A_2\) cannot fit a real seven-space by the minimum separate dimensions \(3+6\) and the complex type of the \(2\)-by-\(3\) tensor. In \(C_3\) it cannot act symplectically on six: the joint tensor has complex type, and a separate \(A_2\) needs the defining three and its dual before allocating any \(A_1\) action. For \(z+B_2\) in \(B_3\) the only possibility is the orthogonal five and two real trivial directions for \(B_2\), the latter rotated by the circle. Use the terminal symmetric pair \(SO(7)/(SO(5)\times SO(2))\) or its connected lifts. The symmetric pair property follows by conjugating with the block sign change. For \(z+B_2\) in \(C_3\) use the symplectic four and two trivial complex directions, with a circle in the commuting \(Sp(1)\) on the latter. Apply the codimension-one \(C_3\downarrow C_2+A_1\) branch of [SB2](../dimensions_20261227/duality_max_strong_branching.md) and the remaining \(A_1\) weight lines. In the orthogonal symmetric pair one may avoid any external sphericality theorem by the following direct argument. The Borel flag dimension of \(B_3\) is nine. The available Lie algebra \(B_2+z\) has dimension eleven. For a generic full isotropic flag the projection to the flag tangent space has full rank by the usual symmetric-pair argument of the next section.

## 3. The two rank-two flag cases

For completeness, the symmetric-pair input used here is elementary. For a compact symmetric pair take a maximal abelian subspace \(\mathfrak a\) of the minus part. Its centralizer in the minus part is itself. Extend it by a Cartan in its plus centralizer to a Cartan of the whole algebra. Indeed any element commuting with this sum has minus projection in \(\mathfrak a\) and plus projection in the chosen Cartan. Choose positive roots with nonzero restriction to \(\mathfrak a\) first by the sign at a generic element of \(\mathfrak a\), and order the rest arbitrarily. The involution exchanges positive and negative roots of nonzero restriction. Thus the projection of the full plus algebra onto the positive root spaces modulo the negative Borel contains each such space, by adding a root vector to its image. Root spaces trivial on \(\mathfrak a\) are already in the complexified plus part by maximality. This proves the claimed full rank and multiplicity one by [TR](../dimensions_20261227/duality_max_transverse.md).

In \(G_2\), a \(z+A_1\) projection has maximal rank, so it consists of the Cartan plus one pair of opposite root spaces. Choose any standard root basis with positive roots and use \(\mathfrak b^-\) on the full flag. We instead branch to a larger subgroup first, so as to have at least five independent tangent directions. The direct orbit argument for codimension one on the six-dimensional flag does not apply to the full stabilizer.

There are two root lengths.

* If \(A_1\) is long, use the long-root \(A_2\) subgroup. It contains this Cartan and the given root pair. Apply the \(G_2\downarrow A_2\) branch of SB2 and use \(A_2\downarrow U(2)\), with the usual harmless central isogenies.
* If \(A_1\) is short, the \(A_1\) with commuting orthogonal long \(A_1\) gives a maximal-rank \(A_1+A_1\) subgroup. At the step \(G_2\downarrow A_1+A_1\) retain only the trivial short lower type. The available lower Lie algebra is the whole short \(A_1\) and the Borel of the long \(A_1\), of total dimension five. Repeat the minor of H9 §4 with the same positive components \(\alpha,3\alpha+2\beta\) in the infinitesimal conjugation. The Cartan columns supply those pivots, the two positive root columns \(\beta,2\alpha+\beta\) supply the original two, and the negative short column \(-(2\alpha+\beta)\) gives \(\alpha+\beta\). These are five independent rows. Thus [H2B, Section 6](hom_a2.md) gives an orthogonal resolution indexed by the lower long type and a single order. Finish by imposing the weight-zero condition for its circle.

This treats all new projections. The orthogonal-array proof, Weyl count, sparse positive extension and lower bound of H9 now prove H10. \(\square\)

**Further family.** The short-root calculation also works when a connected \(G_2\) projection contains an unshared short \(A_1\) and the remaining projected isotropy is any subgroup in the commuting long \(A_1\), possibly shared across other factors. The identical statement with long and short exchanged follows by using the other negative column of H9. When the only remaining groups are among H2A, each such \(G_2\) may therefore be coupled into their residual \(A_1\) factors. The \(G_2\) subgroup may be taken on the finite cover, with compatible central constraints.
